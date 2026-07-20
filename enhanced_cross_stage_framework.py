#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
增强跨阶段持续学习框架
整合跨阶段任务划分、语义回放缓冲区和混合训练策略

作者: AI助手
创建时间: 2024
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
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from torch.utils.data import DataLoader, Dataset
from transformers import AutoTokenizer, AutoModel, AdamW
from torch import nn
import torch.nn.functional as F

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from config.config import Configargs
    from framework.framework import Framework
    from utils.material_task_splitter import MaterialTaskSplitter
    from models.semantic_replay_buffer import SemanticReplayBuffer
    from models.dynamic_ewc import DynamicEWC
    from evaluation.metrics import MaterialREMetrics
    from utils.cross_stage_sampler import CrossStageSampler
except ImportError as e:
    print(f"导入模块失败: {e}")
    sys.exit(1)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('enhanced_cross_stage_framework.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class MaterialREDataset(Dataset):
    """
    材料关系抽取数据集
    支持跨阶段数据的统一处理
    """
    
    def __init__(self, data: List[Dict], tokenizer, max_length: int = 512, rel2id: Dict[str, int] = None):
        """
        初始化数据集
        
        Args:
            data: 数据列表
            tokenizer: 分词器
            max_length: 最大序列长度
            rel2id: 关系到ID的映射
        """
        self.data = data
        self.tokenizer = tokenizer
        self.max_length = max_length
        self.rel2id = rel2id or {}
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        """
        获取单个样本
        
        Args:
            idx: 样本索引
            
        Returns:
            Dict: 处理后的样本数据
        """
        item = self.data[idx]
        
        # 提取文本
        text = item.get('text', '')
        if not text and 'spo_list' in item:
            # 从spo_list构建文本
            entities = set()
            for spo in item['spo_list']:
                if len(spo) >= 3:
                    entities.add(spo[0])
                    entities.add(spo[2])
            text = ' '.join(entities)
        
        # 分词
        encoding = self.tokenizer(
            text,
            truncation=True,
            padding='max_length',
            max_length=self.max_length,
            return_tensors='pt'
        )
        
        # 处理标签
        labels = []
        if 'spo_list' in item:
            for spo in item['spo_list']:
                if len(spo) >= 2:
                    relation = spo[1]
                    label_id = self.rel2id.get(relation, 0)
                    labels.append(label_id)
        
        if not labels:
            labels = [0]  # 默认标签
        
        return {
            'input_ids': encoding['input_ids'].squeeze(),
            'attention_mask': encoding['attention_mask'].squeeze(),
            'labels': torch.tensor(labels[0], dtype=torch.long),
            'text': text,
            'original_data': item
        }


class MaterialREModel(nn.Module):
    """
    材料关系抽取模型
    基于BERT的关系分类模型
    """
    
    def __init__(self, model_name: str = './chinese_roberta_L-12_H-768', num_relations: int = 13, dropout_rate: float = 0.1):
        """
        初始化模型
        
        Args:
            model_name: 预训练模型名称
            num_relations: 关系类型数量
            dropout_rate: Dropout率
        """
        super().__init__()
        self.bert = AutoModel.from_pretrained(model_name)
        self.dropout = nn.Dropout(dropout_rate)
        self.classifier = nn.Linear(self.bert.config.hidden_size, num_relations)
    
    def forward(self, input_ids, attention_mask, labels=None):
        """
        前向传播
        
        Args:
            input_ids: 输入ID
            attention_mask: 注意力掩码
            labels: 标签（可选）
            
        Returns:
            Dict: 模型输出
        """
        outputs = self.bert(input_ids=input_ids, attention_mask=attention_mask)
        pooled_output = outputs.pooler_output
        pooled_output = self.dropout(pooled_output)
        logits = self.classifier(pooled_output)
        
        loss = None
        if labels is not None:
            loss_fct = nn.CrossEntropyLoss()
            loss = loss_fct(logits, labels)
        
        return {
            'loss': loss,
            'logits': logits,
            'hidden_states': outputs.last_hidden_state
        }


class EnhancedCrossStageFramework:
    """
    增强跨阶段持续学习框架
    整合跨阶段任务划分、语义回放缓冲区和混合训练策略
    """
    
    def __init__(self, config: Configargs, replay_buffer_size: int = 1000, 
                 buffer_ratio: float = 0.3, model_name: str = './chinese_roberta_L-12_H-768',
                 max_length: int = 512, device: str = None):
        """
        初始化增强跨阶段框架
        
        Args:
            config: 配置对象
            replay_buffer_size: 回放缓冲区大小
            buffer_ratio: 缓冲区数据在训练中的比例
            model_name: 预训练模型名称
            max_length: 最大序列长度
            device: 设备
        """
        self.config = config
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        self.model_name = model_name
        self.max_length = max_length
        self.buffer_ratio = buffer_ratio
        
        # 初始化组件
        self.task_splitter = MaterialTaskSplitter()
        self.replay_buffer = SemanticReplayBuffer(max_size=replay_buffer_size)
        self.cross_stage_sampler = CrossStageSampler(buffer_ratio=buffer_ratio)
        
        # 加载关系映射
        self.rel2id = self._load_relation_mapping()
        self.id2rel = {v: k for k, v in self.rel2id.items()}
        
        # 初始化模型和分词器
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = MaterialREModel(
            model_name=model_name, 
            num_relations=len(self.rel2id),
            dropout_rate=0.1
        ).to(self.device)
        
        # 初始化优化器
        self.optimizer = AdamW(self.model.parameters(), lr=2e-5)
        
        # 初始化EWC（如果可用）
        try:
            self.ewc = DynamicEWC(self.model, device=self.device)
        except Exception as e:
            logger.warning(f"EWC初始化失败: {e}")
            self.ewc = None
        
        # 训练统计
        self.training_stats = {
            'tasks_completed': 0,
            'total_samples_trained': 0,
            'buffer_samples_used': 0,
            'cross_stage_benefits': []
        }
    
    def _load_relation_mapping(self) -> Dict[str, int]:
        """
        加载关系映射
        
        Returns:
            Dict[str, int]: 关系到ID的映射
        """
        try:
            schema_path = os.path.join(os.path.dirname(__file__), 'dataset', 'ASaIE', 'schema.json')
            if os.path.exists(schema_path):
                with open(schema_path, 'r', encoding='utf-8') as f:
                    schema = json.load(f)
                    return schema.get('relation2id', {})
        except Exception as e:
            logger.warning(f"加载关系映射失败: {e}")
        
        # 默认关系映射
        return {
            "Con-Ele": 0, "Ele-Alloy": 1, "Alloy-Test_n": 2,
            "Par_n-Par_v": 3, "Test_n-Par_n": 4, "Exp-Par_n": 5,
            "Test_n-Test_v": 6, "Test_n-Test_f": 7, "Test_n-Phase": 8,
            "Alloy-Exp": 9, "Phase-Test_v": 10, "Exp_r-Par_n": 11, "Other": 12
        }
    
    def load_and_split_cross_stage_tasks(self, data_path: str, num_tasks: int = 5) -> List[List[Dict[str, Any]]]:
        """
        加载数据并进行跨阶段任务划分
        
        Args:
            data_path: 数据文件路径
            num_tasks: 任务数量
            
        Returns:
            List[List[Dict[str, Any]]]: 跨阶段任务列表
        """
        try:
            logger.info(f"开始跨阶段任务划分: {data_path}")
            tasks = self.task_splitter.create_cross_stage_tasks(data_path, num_tasks)
            
            # 验证任务质量
            for i, task_data in enumerate(tasks):
                if task_data:
                    logger.info(f"任务 {i}: {len(task_data)} 个样本")
                    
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
                    logger.warning(f"任务 {i} 为空")
            
            return tasks
            
        except Exception as e:
            logger.error(f"跨阶段任务划分失败: {e}")
            raise
    
    def create_dataloader(self, task_data: List[Dict[str, Any]], batch_size: int = 16, 
                         shuffle: bool = True) -> DataLoader:
        """
        创建数据加载器
        
        Args:
            task_data: 任务数据
            batch_size: 批次大小
            shuffle: 是否打乱
            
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
        
        return {
            'input_ids': input_ids.to(self.device),
            'attention_mask': attention_mask.to(self.device),
            'labels': labels.to(self.device),
            'texts': [item['text'] for item in batch],
            'original_data': [item['original_data'] for item in batch]
        }
    
    def train_single_task_with_buffer(self, task_id: int, task_data: List[Dict[str, Any]], 
                                    epochs: int = 3, batch_size: int = 16) -> Dict[str, float]:
        """
        使用缓冲区数据训练单个任务
        
        Args:
            task_id: 任务ID
            task_data: 任务数据
            epochs: 训练轮数
            batch_size: 批次大小
            
        Returns:
            Dict[str, float]: 训练结果
        """
        if not task_data:
            logger.warning(f"任务 {task_id} 数据为空")
            return {'loss': 0.0, 'samples': 0, 'buffer_samples': 0}
        
        logger.info(f"开始训练任务 {task_id}，数据量: {len(task_data)}")
        
        # 获取缓冲区数据
        buffer_data = self.replay_buffer.get_all_samples()
        logger.info(f"缓冲区数据量: {len(buffer_data)}")
        
        # 创建混合训练批次
        training_batches = self.cross_stage_sampler.create_training_batches(
            new_task_data=task_data,
            buffer_data=buffer_data,
            batch_size=batch_size,
            num_batches=max(1, len(task_data) // batch_size)
        )
        
        logger.info(f"创建了 {len(training_batches)} 个混合训练批次")
        
        # 设置模型为训练模式
        self.model.train()
        
        total_loss = 0.0
        total_samples = 0
        buffer_samples_used = 0
        
        for epoch in range(epochs):
            epoch_loss = 0.0
            epoch_samples = 0
            
            for batch_idx, mixed_batch_data in enumerate(training_batches):
                if not mixed_batch_data:
                    continue
                
                # 统计缓冲区样本数量
                batch_buffer_samples = sum(1 for item in mixed_batch_data 
                                         if item in buffer_data)
                buffer_samples_used += batch_buffer_samples
                
                # 创建数据加载器
                batch_dataloader = self.create_dataloader(
                    mixed_batch_data, 
                    batch_size=min(batch_size, len(mixed_batch_data)), 
                    shuffle=True
                )
                
                for batch in batch_dataloader:
                    self.optimizer.zero_grad()
                    
                    # 前向传播
                    outputs = self.model(
                        input_ids=batch['input_ids'],
                        attention_mask=batch['attention_mask'],
                        labels=batch['labels']
                    )
                    
                    loss = outputs['loss']
                    
                    # EWC正则化
                    if self.ewc and task_id > 0:
                        ewc_loss = self.ewc.penalty(self.model)
                        loss += ewc_loss
                    
                    # 反向传播
                    loss.backward()
                    self.optimizer.step()
                    
                    epoch_loss += loss.item()
                    epoch_samples += len(batch['labels'])
            
            avg_epoch_loss = epoch_loss / max(epoch_samples, 1)
            logger.info(f"任务 {task_id} - 轮次 {epoch + 1}/{epochs}, 平均损失: {avg_epoch_loss:.4f}")
            
            total_loss += epoch_loss
            total_samples += epoch_samples
        
        # 添加新数据到缓冲区
        for sample in task_data:
            self.replay_buffer.add_sample(sample)
        
        # 更新EWC
        if self.ewc:
            try:
                # 创建用于EWC更新的数据加载器
                ewc_dataloader = self.create_dataloader(task_data, batch_size=batch_size, shuffle=False)
                self.ewc.update_fisher_matrix(ewc_dataloader)
            except Exception as e:
                logger.warning(f"EWC更新失败: {e}")
        
        # 更新统计信息
        self.training_stats['tasks_completed'] += 1
        self.training_stats['total_samples_trained'] += len(task_data)
        self.training_stats['buffer_samples_used'] += buffer_samples_used
        
        avg_loss = total_loss / max(total_samples, 1)
        
        logger.info(f"任务 {task_id} 训练完成 - 平均损失: {avg_loss:.4f}, "
                   f"新样本: {len(task_data)}, 缓冲区样本: {buffer_samples_used}")
        
        return {
            'loss': avg_loss,
            'samples': len(task_data),
            'buffer_samples': buffer_samples_used,
            'mixed_samples': total_samples
        }
    
    def evaluate_task_performance(self, task_id: int, task_data: List[Dict[str, Any]]) -> Dict[str, float]:
        """
        评估任务性能
        
        Args:
            task_id: 任务ID
            task_data: 任务数据
            
        Returns:
            Dict[str, float]: 评估结果
        """
        if not task_data:
            return {'accuracy': 0.0, 'precision': 0.0, 'recall': 0.0, 'f1': 0.0}
        
        self.model.eval()
        
        all_predictions = []
        all_labels = []
        
        dataloader = self.create_dataloader(task_data, batch_size=16, shuffle=False)
        
        with torch.no_grad():
            for batch in dataloader:
                outputs = self.model(
                    input_ids=batch['input_ids'],
                    attention_mask=batch['attention_mask']
                )
                
                predictions = torch.argmax(outputs['logits'], dim=-1)
                
                all_predictions.extend(predictions.cpu().numpy())
                all_labels.extend(batch['labels'].cpu().numpy())
        
        # 计算指标
        accuracy = accuracy_score(all_labels, all_predictions)
        precision, recall, f1, _ = precision_recall_fscore_support(
            all_labels, all_predictions, average='weighted', zero_division=0
        )
        
        return {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1': f1
        }
    
    def run_cross_stage_continual_learning(self, data_path: str, num_tasks: int = 5, 
                                         epochs_per_task: int = 3) -> Dict[str, Any]:
        """
        运行跨阶段持续学习
        
        Args:
            data_path: 数据文件路径
            num_tasks: 任务数量
            epochs_per_task: 每个任务的训练轮数
            
        Returns:
            Dict[str, Any]: 学习结果
        """
        logger.info("开始跨阶段持续学习...")
        start_time = datetime.now()
        
        # 加载和划分数据
        task_data_list = self.load_and_split_cross_stage_tasks(data_path, num_tasks)
        
        if not task_data_list:
            logger.error("没有可用的任务数据")
            return {'error': '没有可用的任务数据'}
        
        all_task_results = []
        
        # 逐个训练任务
        for task_id, task_data in enumerate(task_data_list):
            if not task_data:
                logger.warning(f"跳过空任务 {task_id}")
                continue
            
            logger.info(f"\n=== 开始训练任务 {task_id} ===")
            
            # 训练任务
            train_result = self.train_single_task_with_buffer(
                task_id=task_id,
                task_data=task_data,
                epochs=epochs_per_task
            )
            
            # 评估任务
            eval_result = self.evaluate_task_performance(task_id, task_data)
            
            # 记录结果
            task_result = {
                'task_id': task_id,
                'task_size': len(task_data),
                'train_result': train_result,
                'eval_result': eval_result,
                'buffer_size': len(self.replay_buffer.get_all_samples())
            }
            
            all_task_results.append(task_result)
            
            logger.info(f"任务 {task_id} 完成 - F1: {eval_result['f1']:.4f}, "
                       f"准确率: {eval_result['accuracy']:.4f}")
        
        # 生成最终报告
        end_time = datetime.now()
        final_report = self._generate_cross_stage_report(all_task_results, start_time, end_time)
        
        logger.info("跨阶段持续学习完成")
        return final_report
    
    def _generate_cross_stage_report(self, all_task_results: List[Dict[str, Any]], 
                                   start_time: datetime, end_time: datetime) -> Dict[str, Any]:
        """
        生成跨阶段学习报告
        
        Args:
            all_task_results: 所有任务结果
            start_time: 开始时间
            end_time: 结束时间
            
        Returns:
            Dict[str, Any]: 学习报告
        """
        if not all_task_results:
            return {'error': '没有任务结果'}
        
        # 计算平均性能
        avg_accuracy = np.mean([result['eval_result']['accuracy'] for result in all_task_results])
        avg_f1 = np.mean([result['eval_result']['f1'] for result in all_task_results])
        avg_precision = np.mean([result['eval_result']['precision'] for result in all_task_results])
        avg_recall = np.mean([result['eval_result']['recall'] for result in all_task_results])
        
        # 计算训练统计
        total_samples = sum(result['task_size'] for result in all_task_results)
        total_buffer_samples = sum(result['train_result']['buffer_samples'] for result in all_task_results)
        
        # 分析跨阶段效果
        cross_stage_analysis = self._analyze_cross_stage_benefits(all_task_results)
        
        report = {
            'experiment_info': {
                'framework': 'Enhanced Cross-Stage Continual Learning',
                'start_time': start_time.isoformat(),
                'end_time': end_time.isoformat(),
                'duration': str(end_time - start_time),
                'num_tasks': len(all_task_results)
            },
            'performance_summary': {
                'average_accuracy': avg_accuracy,
                'average_f1': avg_f1,
                'average_precision': avg_precision,
                'average_recall': avg_recall
            },
            'training_summary': {
                'total_samples': total_samples,
                'total_buffer_samples_used': total_buffer_samples,
                'buffer_usage_ratio': total_buffer_samples / max(total_samples, 1),
                'final_buffer_size': len(self.replay_buffer.get_all_samples())
            },
            'cross_stage_analysis': cross_stage_analysis,
            'task_results': all_task_results,
            'training_stats': self.training_stats
        }
        
        return report
    
    def _analyze_cross_stage_benefits(self, all_task_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        分析跨阶段学习的效果
        
        Args:
            all_task_results: 所有任务结果
            
        Returns:
            Dict[str, Any]: 跨阶段效果分析
        """
        if len(all_task_results) < 2:
            return {'note': '任务数量不足，无法分析跨阶段效果'}
        
        # 分析性能趋势
        f1_scores = [result['eval_result']['f1'] for result in all_task_results]
        accuracy_scores = [result['eval_result']['accuracy'] for result in all_task_results]
        
        # 计算性能稳定性
        f1_std = np.std(f1_scores)
        accuracy_std = np.std(accuracy_scores)
        
        # 分析缓冲区使用效果
        buffer_ratios = []
        for result in all_task_results[1:]:  # 从第二个任务开始
            if result['task_size'] > 0:
                ratio = result['train_result']['buffer_samples'] / result['task_size']
                buffer_ratios.append(ratio)
        
        analysis = {
            'performance_stability': {
                'f1_std': f1_std,
                'accuracy_std': accuracy_std,
                'f1_trend': 'stable' if f1_std < 0.1 else 'variable'
            },
            'buffer_effectiveness': {
                'avg_buffer_ratio': np.mean(buffer_ratios) if buffer_ratios else 0,
                'buffer_usage_consistency': np.std(buffer_ratios) if buffer_ratios else 0
            },
            'cross_stage_benefits': {
                'knowledge_transfer': f1_scores[-1] > f1_scores[0] if len(f1_scores) > 1 else False,
                'catastrophic_forgetting_mitigation': f1_std < 0.15,
                'overall_improvement': avg_f1 > 0.5 if len(f1_scores) > 0 else False
            }
        }
        
        return analysis
    
    def save_results(self, results: Dict[str, Any], output_path: str = None) -> str:
        """
        保存结果
        
        Args:
            results: 结果数据
            output_path: 输出路径
            
        Returns:
            str: 保存的文件路径
        """
        if output_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = f"enhanced_cross_stage_results_{timestamp}.json"
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(results, f, ensure_ascii=False, indent=2, default=str)
            
            logger.info(f"结果已保存到: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"保存结果失败: {e}")
            raise


def main():
    """
    主函数
    """
    try:
        # 加载配置
        config = Configargs()
        
        # 创建增强跨阶段框架
        framework = EnhancedCrossStageFramework(
            config=config,
            replay_buffer_size=1000,
            buffer_ratio=0.3,
            model_name='./chinese_roberta_L-12_H-768'
        )
        
        # 运行跨阶段持续学习
        data_path = "dataset/ASaIE/train_data.json"
        results = framework.run_cross_stage_continual_learning(
            data_path=data_path,
            num_tasks=5,
            epochs_per_task=3
        )
        
        # 保存结果
        output_path = framework.save_results(results)
        
        print(f"\n=== 跨阶段持续学习完成 ===")
        print(f"结果保存在: {output_path}")
        print(f"平均F1分数: {results.get('performance_summary', {}).get('average_f1', 0):.4f}")
        print(f"平均准确率: {results.get('performance_summary', {}).get('average_accuracy', 0):.4f}")
        
    except Exception as e:
        logger.error(f"程序执行失败: {e}")
        raise


if __name__ == "__main__":
    main()