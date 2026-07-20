#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
真实动态持续学习框架
集成真实的神经网络训练流程，替代模拟训练
"""

import os
import sys
import json
import torch
import numpy as np
import logging
from datetime import datetime
from typing import Dict, List, Any, Tuple, Optional
from collections import defaultdict
import random
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, hamming_loss, jaccard_score
from torch.utils.data import DataLoader, Dataset
from transformers import AutoTokenizer, AutoModel
from torch.optim import AdamW
from torch import nn
import torch.nn.functional as F

# 添加项目路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 导入项目模块
try:
    from config.config import Configargs
    from framework.framework import Framework
    from utils.material_task_splitter import MaterialTaskSplitter
    from models.semantic_replay_buffer import SemanticReplayBuffer
    from models.dynamic_ewc import DynamicEWC
    from evaluation.metrics import MaterialREMetrics
    from integration.enhanced_framework import EnhancedMaterialFramework
    from utils.cross_stage_sampler import CrossStageSampler
except ImportError as e:
    print(f"导入模块失败: {e}")
    sys.exit(1)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('real_dynamic_continual_learning.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class MaterialREDataset(Dataset):
    """
    材料关系抽取数据集类 (PyTorch Dataset)
    
    负责将 JSON 格式的原始文献数据、三元组标签转化为可供 RoBERTa/BERT
    等预训练语言模型输入的 Tensor 张量（Input IDs, Attention Mask 和多标签分类向量）。
    
    Args:
        data: 包含 'text' 和 'spo_list' 等键的字典列表
        tokenizer: HuggingFace 的分词器实例
        max_length: 截断和填充的最大序列长度
        rel2id: 关系类型到数字 ID 的字典映射
    """
    
    def __init__(self, data: List[Dict], tokenizer, max_length: int = 512, rel2id: Dict[str, int] = None):
        self.data = data
        self.tokenizer = tokenizer
        self.max_length = max_length
        self.rel2id = rel2id or {}
        
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        """
        获取单个数据样本，执行分词和多标签向量化 (Multi-hot Encoding)。
        
        Args:
            idx: 数据索引
            
        Returns:
            Dict: 包含 input_ids, attention_mask, labels (BCE多标签张量) 的字典
        """
        item = self.data[idx]
        text = item['text']
        
        # 分词和编码
        encoding = self.tokenizer(
            text,
            truncation=True,
            padding='max_length',
            max_length=self.max_length,
            return_tensors='pt'
        )
        
        # 处理关系标签 - 支持多标签
        relations = []
        for spo in item.get('spo_list', []):
            if len(spo) >= 3:
                rel_name = spo[1]
                rel_id = self.rel2id.get(rel_name, 0)
                relations.append(rel_id)
        
        # 如果没有关系，使用默认标签
        if not relations:
            relations = [0]
        
        # 创建多标签向量
        num_relations = len(self.rel2id)
        multi_hot_labels = torch.zeros(num_relations, dtype=torch.float)
        for rel_id in relations:
            if 0 <= rel_id < num_relations:
                multi_hot_labels[rel_id] = 1.0
            
        return {
            'input_ids': encoding['input_ids'].squeeze(),
            'attention_mask': encoding['attention_mask'].squeeze(),
            'labels': multi_hot_labels,  # 多标签向量
            'text': text,
            'relations': relations
        }


class MaterialREModel(nn.Module):
    """
    材料关系抽取核心神经网络模型 (PyTorch nn.Module)
    
    使用预训练语言模型（如 BERT 或 RoBERTa）提取特征，
    接 Dropout 随后接线性层进行多标签分类 (Multi-label Classification)。
    
    Args:
        model_name: HuggingFace 预训练模型路径或名称
        num_relations: 要预测的关系类别总数
        dropout_rate: Dropout 层比率，用于防止过拟合
    """
    
    def __init__(self, model_name: str = 'bert-base-chinese', num_relations: int = 13, dropout_rate: float = 0.1):
        super(MaterialREModel, self).__init__()
        self.bert = AutoModel.from_pretrained(model_name)
        self.dropout = nn.Dropout(dropout_rate)
        self.classifier = nn.Linear(self.bert.config.hidden_size, num_relations)
        
    def forward(self, input_ids, attention_mask, labels=None):
        """
        前向传播函数。
        
        Args:
            input_ids: 文本的词片段 ID 张量 [batch_size, seq_len]
            attention_mask: 注意力掩码张量，忽略 pad 的部分 [batch_size, seq_len]
            labels: 真实多标签分类张量 [batch_size, num_relations]，仅在训练时提供
            
        Returns:
            Dict: 包含 'logits' (预测分数) 和 'loss' (如提供 labels，则计算 BCEWithLogitsLoss) 的字典
        """
        outputs = self.bert(input_ids=input_ids, attention_mask=attention_mask)
        
        # 处理不同版本的transformers输出格式
        if hasattr(outputs, 'pooler_output'):
            pooled_output = outputs.pooler_output
        else:
            # 如果是tuple格式，取第一个元素（last_hidden_state）的[CLS]位置
            pooled_output = outputs[0][:, 0, :]
        
        pooled_output = self.dropout(pooled_output)
        logits = self.classifier(pooled_output)
        
        loss = None
        if labels is not None:
            # 使用BCEWithLogitsLoss支持多标签分类
            loss_fct = nn.BCEWithLogitsLoss()
            loss = loss_fct(logits, labels)
            
        return {
            'logits': logits,
            'loss': loss
        }


class RealDynamicContinualLearningFramework:
    """
    真实动态持续学习框架的核心控制类。
    
    集成了预训练模型训练、基于动态任务划分的数据切分、基于 EWC (弹性权重巩固) 和
    语义经验回放缓冲区 (Semantic Replay Buffer) 的持续学习（抗灾难性遗忘）机制。
    
    Args:
        config: 全局配置对象 (Configargs 实例)
        replay_buffer_size: 语义回放缓冲区的最大样本容量
        replay_ratio: 每轮训练中回放旧数据的占比 (控制新旧数据的融合度)
        model_name: 预训练模型（BERT/RoBERTa）的路径或名称
        max_length: 模型输入序列的最大长度
        device: 模型运行的计算设备 (如 'cuda' 或 'cpu')
    """
    
    def __init__(self, config: Configargs, replay_buffer_size: int = 1000, 
                 replay_ratio: float = 0.3, model_name: str = 'bert-base-chinese',
                 max_length: int = 512, device: str = None):
        self.config = config
        self.replay_buffer_size = replay_buffer_size
        self.replay_ratio = replay_ratio
        self.model_name = model_name
        self.max_length = max_length
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        
        logger.info(f"使用设备: {self.device}")
        
        # 初始化增强框架
        self.framework = EnhancedMaterialFramework(config)
        self.task_splitter = MaterialTaskSplitter()
        self.replay_buffer = SemanticReplayBuffer(max_size=replay_buffer_size)
        self.cross_stage_sampler = CrossStageSampler(buffer_ratio=replay_ratio)
        
        # 初始化分词器和模型
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.rel2id = self._load_relation_mapping()
        self.id2rel = {v: k for k, v in self.rel2id.items()}
        self.num_relations = len(self.rel2id)
        
        # 初始化模型
        self.model = MaterialREModel(
            model_name=model_name,
            num_relations=self.num_relations
        ).to(self.device)
        
        # 初始化DynamicEWC（在创建self.model后）
        self.dynamic_ewc = DynamicEWC(
            model=self.model,
            lambda_base=1000.0
        )
        
        # 初始化优化器
        self.optimizer = AdamW(self.model.parameters(), lr=2e-5)
        
        # 初始化评估器
        self.metrics_calculator = MaterialREMetrics(rel2id=self.rel2id)
        
        # 存储任务历史和性能
        self.task_history = []
        self.best_performance = {
            'accuracy': 0.0,
            'precision': 0.0,
            'recall': 0.0,
            'f1_score': 0.0,
            'task_id': -1
        }
        
        logger.info(f"真实动态持续学习框架初始化完成")
        logger.info(f"关系类型数量: {self.num_relations}")
        logger.info(f"模型参数数量: {sum(p.numel() for p in self.model.parameters())}")
    
    def _load_relation_mapping(self) -> Dict[str, int]:
        """
        加载关系映射
        
        Returns:
            Dict[str, int]: 关系到ID的映射
        """
        try:
            schema_path = os.path.join('dataset', 'ASaIE', 'schema.json')
            with open(schema_path, 'r', encoding='utf-8') as f:
                schema = json.load(f)
            return schema[0]  # 第一个字典是关系到ID的映射
        except Exception as e:
            logger.warning(f"加载关系映射失败: {e}，使用默认映射")
            return {
                "Con-Ele": 0, "Ele-Alloy": 1, "Alloy-Exp": 2, "Exp_r-Par_n": 3,
                "Exp-Par_n": 4, "Par_n-Par_v": 5, "Alloy-Test_n": 6, "Test_n-Test_f": 7,
                "Test_n-Test_v": 8, "Test_n-Phase": 9, "Test_n-Par_n": 10, "Phase-Test_v": 11,
                "Exp-Exp_r": 12
            }
    
    def load_and_split_data(self, data_path: str, use_cross_stage: bool = False, 
                          num_tasks: int = 5, test_ratio: float = 0.2) -> Tuple[List[List[Dict[str, Any]]], List[List[Dict[str, Any]]]]:
        """
        加载并划分数据为多个任务的训练集和测试集
        
        Args:
            data_path: 数据文件路径
            use_cross_stage: 是否使用跨阶段任务划分策略
            num_tasks: 跨阶段任务数量（仅在use_cross_stage=True时有效）
            test_ratio: 测试集比例
            
        Returns:
            Tuple[List[List[Dict[str, Any]]], List[List[Dict[str, Any]]]]: (训练集任务列表, 测试集任务列表)
        """
        logger.info(f"加载数据: {data_path}")
        
        try:
            if use_cross_stage:
                # 使用跨阶段任务划分策略
                logger.info(f"使用跨阶段任务划分策略，目标任务数: {num_tasks}")
                task_data_list = self.task_splitter.create_cross_stage_tasks(data_path, num_tasks)
            else:
                # 使用原有的任务分割器
                logger.info("使用原有的阶段化任务划分策略")
                task_data_list = self.task_splitter.load_and_split_tasks(data_path)
            
            # 过滤掉空任务，避免NaN值，并分离训练集和测试集
            filtered_train_tasks = []
            filtered_test_tasks = []
            
            for i, task_data in enumerate(task_data_list):
                if len(task_data) > 0:  # 只保留有数据的任务
                    # 随机打乱数据
                    random.shuffle(task_data)
                    
                    # 计算测试集大小
                    test_size = max(1, int(len(task_data) * test_ratio))  # 至少保留1个样本作为测试
                    train_size = len(task_data) - test_size
                    
                    # 分离训练集和测试集
                    train_data = task_data[:train_size]
                    test_data = task_data[train_size:]
                    
                    filtered_train_tasks.append(train_data)
                    filtered_test_tasks.append(test_data)
                    
                    logger.info(f"任务 {len(filtered_train_tasks)-1}: 训练集 {len(train_data)} 条，测试集 {len(test_data)} 条")
                    
                    # 统计关系类型分布
                    relation_counts = defaultdict(int)
                    for sample in task_data:
                        if 'spo_list' in sample:
                            for spo in sample['spo_list']:
                                if len(spo) >= 2:
                                    relation = spo[1]
                                    relation_counts[relation] += 1
                    
                    logger.info(f"  关系类型分布: {dict(relation_counts)}")
                else:
                    logger.warning(f"跳过空任务 {i}")
            
            logger.info(f"数据划分完成，共 {len(filtered_train_tasks)} 个有效任务")
            
            return filtered_train_tasks, filtered_test_tasks
            
        except Exception as e:
            logger.error(f"加载数据失败: {e}")
            raise
    
    def create_dataloader(self, task_data: List[Dict[str, Any]], batch_size: int = 16, 
                         shuffle: bool = True) -> DataLoader:
        """
        创建数据加载器
        
        Args:
            task_data: 任务数据
            batch_size: 批次大小
            shuffle: 是否打乱数据
            
        Returns:
            DataLoader: 数据加载器
        """
        dataset = MaterialREDataset(
            data=task_data,
            tokenizer=self.tokenizer,
            max_length=self.max_length,
            rel2id=self.rel2id
        )
        
        return DataLoader(
            dataset,
            batch_size=batch_size,
            shuffle=shuffle,
            collate_fn=self._collate_fn
        )
    
    def _collate_fn(self, batch):
        """
        批次数据整理函数
        
        Args:
            batch: 批次数据
            
        Returns:
            Dict: 整理后的批次数据
        """
        input_ids = torch.stack([item['input_ids'] for item in batch])
        attention_mask = torch.stack([item['attention_mask'] for item in batch])
        labels = torch.stack([item['labels'] for item in batch])
        texts = [item['text'] for item in batch]
        
        return {
            'input_ids': input_ids,
            'attention_mask': attention_mask,
            'labels': labels,
            'texts': texts
        }
    
    def train_single_task(self, task_id: int, task_data: List[Dict[str, Any]], 
                         epochs: int = 3, batch_size: int = 16) -> Dict[str, float]:
        """
        训练单个任务，支持新数据和缓冲区数据的混合训练
        
        Args:
            task_id: 任务ID
            task_data: 任务数据
            epochs: 训练轮数
            batch_size: 批次大小
            
        Returns:
            Dict[str, float]: 训练结果
        """
        logger.info(f"开始训练任务 {task_id}，数据量: {len(task_data)}")
        
        if len(task_data) == 0:
            logger.warning(f"任务 {task_id} 数据为空，跳过训练")
            return {'loss': 0.0, 'samples': 0}
        
        # 获取混合训练数据（新数据 + 缓冲区数据）
        buffer_data = self.replay_buffer.get_all_samples() if hasattr(self.replay_buffer, 'get_all_samples') else []
        mixed_data = self.cross_stage_sampler.sample_mixed_data(
            new_task_data=task_data,
            buffer_data=buffer_data,
            batch_size=len(task_data)  # 使用任务数据量作为采样大小
        )
        
        logger.info(f"任务 {task_id} 混合训练数据量: {len(mixed_data)} (新数据: {len(task_data)}, 缓冲区数据: {len(mixed_data) - len(task_data)})")
        
        # 创建混合数据加载器
        dataloader = self.create_dataloader(mixed_data, batch_size=batch_size)
        
        # 设置模型为训练模式
        self.model.train()
        
        total_loss = 0.0
        num_batches = 0
        
        for epoch in range(epochs):
            epoch_loss = 0.0
            epoch_batches = 0
            
            for batch in dataloader:
                # 将数据移到设备
                input_ids = batch['input_ids'].to(self.device)
                attention_mask = batch['attention_mask'].to(self.device)
                labels = batch['labels'].to(self.device)
                
                # 前向传播
                outputs = self.model(
                    input_ids=input_ids,
                    attention_mask=attention_mask,
                    labels=labels
                )
                
                loss = outputs['loss']
                
                # 添加EWC正则项
                if hasattr(self.dynamic_ewc, 'calculate_ewc_penalty'):
                    ewc_loss = self.dynamic_ewc.calculate_ewc_penalty()
                    loss = loss + ewc_loss
                
                # 反向传播
                self.optimizer.zero_grad()
                loss.backward()
                self.optimizer.step()
                
                epoch_loss += loss.item()
                epoch_batches += 1
            
            avg_epoch_loss = epoch_loss / max(epoch_batches, 1)
            logger.info(f"任务 {task_id} - Epoch {epoch + 1}/{epochs}, 平均损失: {avg_epoch_loss:.4f}")
            
            total_loss += epoch_loss
            num_batches += epoch_batches
        
        # 将训练数据添加到回放缓冲区
        for item in task_data:
            self.replay_buffer.add_sample(item)
        
        avg_loss = total_loss / max(num_batches, 1)
        logger.info(f"任务 {task_id} 训练完成，平均损失: {avg_loss:.4f}")
        
        return {
            'loss': avg_loss,
            'samples': len(task_data),
            'mixed_samples': len(mixed_data)
        }
    
    def evaluate_task_performance(self, task_id: int, 
                                task_data: List[Dict[str, Any]]) -> Dict[str, float]:
        """
        评估任务性能
        
        Args:
            task_id: 任务ID
            task_data: 任务数据
            
        Returns:
            Dict[str, float]: 评估结果
        """
        logger.info(f"开始评估任务 {task_id} 性能")
        
        if len(task_data) == 0:
            logger.warning(f"任务 {task_id} 数据为空，返回默认指标")
            return {
                'hamming_loss': 1.0,
                'jaccard_score': 0.0,
                'precision': 0.0,
                'recall': 0.0,
                'f1_score': 0.0
            }
        
        # 设置模型为评估模式
        self.model.eval()
        
        all_predictions = []
        all_labels = []
        
        # 创建数据加载器
        dataloader = self.create_dataloader(task_data, batch_size=16, shuffle=False)
        
        with torch.no_grad():
            for batch in dataloader:
                input_ids = batch['input_ids'].to(self.device)
                attention_mask = batch['attention_mask'].to(self.device)
                labels = batch['labels'].to(self.device)
                
                outputs = self.model(
                    input_ids=input_ids,
                    attention_mask=attention_mask
                )
                
                # 多标签分类预测：使用sigmoid阈值
                predictions = torch.sigmoid(outputs['logits']) > 0.5
                
                all_predictions.extend(predictions.cpu().numpy())
                all_labels.extend(labels.cpu().numpy())
        
        # 转换为numpy数组，并确保为布尔类型以便进行位运算
        all_predictions = np.array(all_predictions, dtype=bool)
        all_labels = np.array(all_labels, dtype=bool)
        
        # 计算多标签分类指标
        from sklearn.metrics import hamming_loss, jaccard_score
        
        # Hamming Loss (越小越好)
        hamming = hamming_loss(all_labels, all_predictions)
        
        # Jaccard Score (多标签准确率)
        jaccard = jaccard_score(all_labels, all_predictions, average='samples', zero_division=0)
        
        # 计算每个样本的精确率、召回率和F1分数
        sample_precision = []
        sample_recall = []
        sample_f1 = []
        
        for i in range(len(all_labels)):
            true_labels = all_labels[i]
            pred_labels = all_predictions[i]

            # 计算交集和并集
            intersection = np.sum(true_labels & pred_labels)
            union = np.sum(true_labels | pred_labels)
            true_sum = np.sum(true_labels)
            pred_sum = np.sum(pred_labels)


            # 精确率
            precision = intersection / pred_sum if pred_sum > 0 else 0
            sample_precision.append(precision)
            
            # 召回率
            recall = intersection / true_sum if true_sum > 0 else 0
            sample_recall.append(recall)
            
            # F1分数
            f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
            sample_f1.append(f1)
        
        # 计算平均指标
        precision = np.mean(sample_precision)
        recall = np.mean(sample_recall)
        f1 = np.mean(sample_f1)
        
        metrics = {
            'hamming_loss': float(hamming),
            'jaccard_score': float(jaccard),
            'precision': float(precision),
            'recall': float(recall),
            'f1_score': float(f1),
        }
        
        # 检查是否达到最佳性能
        if metrics['f1_score'] > self.best_performance['f1_score']:
            self.best_performance.update(metrics)
            self.best_performance['task_id'] = task_id
            logger.info(f"任务 {task_id} 达到新的最佳性能: F1={metrics['f1_score']:.4f}")
        
        logger.info(f"任务 {task_id} 性能指标:")
        logger.info(f"  精确率 (Precision): {metrics['precision']:.4f}")
        logger.info(f"  召回率 (Recall): {metrics['recall']:.4f}")
        logger.info(f"  F1分数 (F1 Score): {metrics['f1_score']:.4f}")
        
        return metrics
    
    def evaluate_cumulative_performance(self, cumulative_test_data: List[Dict[str, Any]], 
                                      task_id: int) -> Dict[str, float]:
        """
        评估累积测试集性能
        
        Args:
            cumulative_test_data: 累积的测试数据（从任务0到当前任务的所有测试数据）
            task_id: 当前任务ID
            
        Returns:
            Dict[str, float]: 评估结果
        """
        logger.info(f"开始评估任务 {task_id} 的累积性能，累积测试数据量: {len(cumulative_test_data)}")
        
        if len(cumulative_test_data) == 0:
            logger.warning(f"任务 {task_id} 累积测试数据为空，返回默认指标")
            return {
                'hamming_loss': 1.0,
                'jaccard_score': 0.0,
                'precision': 0.0,
                'recall': 0.0,
                'f1_score': 0.0
            }
        
        # 设置模型为评估模式
        self.model.eval()
        
        all_predictions = []
        all_labels = []
        
        # 创建数据加载器
        dataloader = self.create_dataloader(cumulative_test_data, batch_size=16, shuffle=False)
        
        with torch.no_grad():
            for batch in dataloader:
                input_ids = batch['input_ids'].to(self.device)
                attention_mask = batch['attention_mask'].to(self.device)
                labels = batch['labels'].to(self.device)
                
                outputs = self.model(
                    input_ids=input_ids,
                    attention_mask=attention_mask
                )
                
                # 使用sigmoid进行多标签预测
                predictions = torch.sigmoid(outputs['logits']) > 0.5
                
                all_predictions.extend(predictions.cpu().numpy())
                all_labels.extend(labels.cpu().numpy())
        
        # 转换为numpy数组
        all_predictions = np.array(all_predictions)
        all_labels = np.array(all_labels)
        
        # 计算多标签分类指标
        hamming_loss_score = hamming_loss(all_labels, all_predictions)
        jaccard_score_value = jaccard_score(all_labels, all_predictions, average='samples', zero_division=0)
        
        # 计算样本级别的精确率、召回率、F1分数
        sample_precision = []
        sample_recall = []
        sample_f1 = []

        
        for i in range(len(all_labels)):
            y_true_sample = all_labels[i]
            y_pred_sample = all_predictions[i]


            # 计算样本级别的指标
            if np.sum(y_pred_sample) == 0 and np.sum(y_true_sample) == 0:
                # 如果预测和真实都为空，认为完全正确
                precision = 1.0
                recall = 1.0
                f1 = 1.0
            elif np.sum(y_pred_sample) == 0:
                # 如果预测为空但真实不为空
                precision = 0.0
                recall = 0.0
                f1 = 0.0
            elif np.sum(y_true_sample) == 0:
                # 如果真实为空但预测不为空
                precision = 0.0
                recall = 0.0
                f1 = 0.0
            else:
                # 正常情况
                intersection = np.sum(y_true_sample * y_pred_sample)
                precision = intersection / np.sum(y_pred_sample) if np.sum(y_pred_sample) > 0 else 0.0
                recall = intersection / np.sum(y_true_sample) if np.sum(y_true_sample) > 0 else 0.0
                f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0


            sample_precision.append(precision)
            sample_recall.append(recall)
            sample_f1.append(f1)
        
        # 计算平均指标
        avg_precision = np.mean(sample_precision)
        avg_recall = np.mean(sample_recall)
        avg_f1 = np.mean(sample_f1)

        metrics = {
            'hamming_loss': float(hamming_loss_score),
            'jaccard_score': float(jaccard_score_value),
            'precision': float(avg_precision),
            'recall': float(avg_recall),
            'f1_score': float(avg_f1),
        }
        
        logger.info(f"任务 {task_id} 累积性能评估完成: {metrics}")
        
        # 更新最佳性能记录
        if metrics['f1_score'] > self.best_performance['f1_score']:
            self.best_performance = metrics.copy()
            logger.info(f"发现新的最佳性能: F1={metrics['f1_score']:.4f}")
        
        return metrics
    
    def run_continual_learning(self, data_path: str, epochs_per_task: int = 3, 
                             use_cross_stage: bool = False, num_tasks: int = 5) -> Dict[str, Any]:
        """
        运行持续学习流程
        
        Args:
            data_path: 数据文件路径
            epochs_per_task: 每个任务的训练轮数
            use_cross_stage: 是否使用跨阶段任务划分
            num_tasks: 任务数量
            
        Returns:
            Dict[str, Any]: 实验结果
        """
        logger.info("开始真实动态持续学习流程")
        
        # 加载和划分数据，获取训练集和测试集
        train_task_data_list, test_task_data_list = self.load_and_split_data(
            data_path, use_cross_stage, num_tasks
        )
        
        all_task_results = []
        cumulative_test_data = []  # 累积测试数据
        
        for task_id, (train_data, test_data) in enumerate(zip(train_task_data_list, test_task_data_list)):
            logger.info(f"\n处理任务 {task_id}")
            logger.info(f"训练数据量: {len(train_data)}, 测试数据量: {len(test_data)}")
            
            # 训练任务
            train_result = self.train_single_task(
                task_id=task_id,
                task_data=train_data,
                epochs=epochs_per_task
            )
            
            # 将当前任务的测试数据添加到累积测试数据中
            cumulative_test_data.extend(test_data)
            
            # 使用累积测试数据进行评估
            cumulative_metrics = self.evaluate_cumulative_performance(
                cumulative_test_data, task_id
            )
            
            # 记录任务结果
            task_result = {
                'task_id': task_id,
                'train_data_size': len(train_data),
                'test_data_size': len(test_data),
                'cumulative_test_size': len(cumulative_test_data),
                'train_loss': train_result['loss'],
                'cumulative_metrics': cumulative_metrics
            }
            
            all_task_results.append(task_result)
            
            # 存储任务历史
            self.task_history.append({
                'task_id': task_id,
                'train_data_size': len(train_data),
                'test_data_size': len(test_data),
                'cumulative_test_size': len(cumulative_test_data),
                'performance': cumulative_metrics
            })
            
            logger.info(f"任务 {task_id} 训练完成，累积测试集大小: {len(cumulative_test_data)}")
        
        # 生成最终报告
        final_report = self._generate_final_report(all_task_results)
        
        logger.info("\n" + "=" * 60)
        logger.info("真实动态持续学习最终报告")
        logger.info("=" * 60)
        logger.info(f"总任务数: {final_report['experiment_info']['total_tasks']}")
        logger.info(f"总样本数: {final_report['experiment_info']['total_samples']}")
        logger.info(f"平均Hamming Loss: {final_report['overall_performance']['average_hamming_loss']:.4f}")
        logger.info(f"平均Jaccard Score: {final_report['overall_performance']['average_jaccard_score']:.4f}")
        logger.info(f"平均精确率: {final_report['overall_performance']['average_precision']:.4f}")
        logger.info(f"平均召回率: {final_report['overall_performance']['average_recall']:.4f}")
        logger.info(f"平均F1分数: {final_report['overall_performance']['average_f1_score']:.4f}")

        logger.info(f"最佳F1分数: {self.best_performance['f1_score']:.4f}")
        logger.info("=" * 60)
        logger.info("")
        
        return final_report
    
    def _generate_final_report(self, all_task_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        生成最终评估报告
        
        Args:
            all_task_results: 所有任务结果
        
        Returns:
            Dict[str, Any]: 最终报告
        """
        logger.info("生成最终评估报告")
        
        # 只计算有效任务的性能（训练数据量大于0的任务）
        valid_results = [result for result in all_task_results if result['train_data_size'] > 0]
        
        # 计算总体统计
        total_train_samples = sum(result['train_data_size'] for result in all_task_results)
        total_test_samples = sum(result['test_data_size'] for result in all_task_results)
        
        if not valid_results:
            logger.warning("没有有效的任务结果")
            avg_hamming_loss = 1.0
            avg_jaccard_score = 0.0
            avg_precision = 0.0
            avg_recall = 0.0
            avg_f1 = 0.0
        else:
            # 计算有效任务的平均性能（使用累积测试结果）
            all_hamming_losses = [result['cumulative_metrics']['hamming_loss'] for result in valid_results]
            all_jaccard_scores = [result['cumulative_metrics']['jaccard_score'] for result in valid_results]
            all_precisions = [result['cumulative_metrics']['precision'] for result in valid_results]
            all_recalls = [result['cumulative_metrics']['recall'] for result in valid_results]
            all_f1_scores = [result['cumulative_metrics']['f1_score'] for result in valid_results]


            avg_hamming_loss = np.mean(all_hamming_losses)
            avg_jaccard_score = np.mean(all_jaccard_scores)
            avg_precision = np.mean(all_precisions)
            avg_recall = np.mean(all_recalls)
            avg_f1 = np.mean(all_f1_scores)

        
        # 构建最终报告
        final_report = {
            'experiment_info': {
                'timestamp': datetime.now().isoformat(),
                'total_tasks': len(all_task_results),
                'total_samples': total_train_samples + total_test_samples,
                'total_train_samples': total_train_samples,
                'total_test_samples': total_test_samples,
                'valid_tasks': len(valid_results)
            },
            'overall_performance': {
                'average_hamming_loss': avg_hamming_loss,
                'average_jaccard_score': avg_jaccard_score,
                'average_precision': avg_precision,
                'average_recall': avg_recall,
                'average_f1_score': avg_f1,

            },
            'task_details': all_task_results,
            'best_performance': self.best_performance
        }
        
        return final_report
    
    def save_results(self, results: Dict[str, Any], output_path: str = None) -> str:
        """
        保存实验结果
        
        Args:
            results: 实验结果
            output_path: 输出路径
            
        Returns:
            str: 保存的文件路径
        """
        if output_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = f"real_dynamic_continual_learning_results_{timestamp}.json"
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(results, f, ensure_ascii=False, indent=2)
            
            logger.info(f"实验结果已保存到: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"保存结果失败: {e}")
            raise


def main():
    """
    主函数
    运行真实动态持续学习实验
    """
    try:
        # 初始化配置
        config = Configargs()
        
        # 创建真实动态持续学习框架
        framework = RealDynamicContinualLearningFramework( 
            config=config,  
            replay_buffer_size=1000,
            replay_ratio=0.3,
            model_name='./chinese_roberta_L-12_H-768',
            max_length=512
        )
        
        # 运行持续学习
        data_path = os.path.join('dataset', 'ASaIE', 'train_data.json')
        results = framework.run_continual_learning(
            data_path=data_path,
            epochs_per_task=config.epochs,  # 先训练一轮查看结果
            use_cross_stage=True,  # 使用跨阶段任务划分策略
            num_tasks=5  # 训练5个任务
        )
        
        # 保存结果
        output_file = framework.save_results(results)
        
        logger.info(f"实验完成，结果保存在: {output_file}")
        
        print("\n真实动态持续学习流程完成")
        print(f"实验结果已保存到: {output_file}")
        
    except Exception as e:
        logger.error(f"实验执行失败: {e}")
        raise


if __name__ == "__main__":
    main()