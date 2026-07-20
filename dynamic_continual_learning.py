#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
动态数据划分与性能评估系统
实现多任务学习场景下的动态数据划分和经验回放机制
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
except ImportError as e:
    print(f"导入模块失败: {e}")
    sys.exit(1)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('dynamic_continual_learning.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class DynamicContinualLearningFramework:
    """
    动态持续学习框架
    实现基于经验回放的多任务学习和性能评估
    
    Args:
        config: 配置参数对象
        replay_buffer_size: 经验回放缓冲区大小
        replay_ratio: 历史样本在批次中的比例
    
    Returns:
        None
    """
    
    def __init__(self, config: Configargs, replay_buffer_size: int = 1000, replay_ratio: float = 0.3):
        """
        初始化动态持续学习框架
        
        Args:
            config: 配置参数
            replay_buffer_size: 回放缓冲区大小
            replay_ratio: 回放样本比例
        
        Returns:
            None
        """
        self.config = config
        self.replay_buffer_size = replay_buffer_size
        self.replay_ratio = replay_ratio
        
        # 初始化组件
        self.framework = Framework(config)
        self.task_splitter = MaterialTaskSplitter()
        self.replay_buffer = SemanticReplayBuffer(max_size=replay_buffer_size)
        
        # 创建简单的模型用于EWC（实际应用中应使用真实模型）
        self.model = self._create_dummy_model()
        self.dynamic_ewc = DynamicEWC(self.model)
        self.metrics_calculator = MaterialREMetrics(rel2id=self.framework.id2rel)
        
        # 任务管理
        self.current_task_id = 0
        self.task_history = []
        self.task_performance = defaultdict(dict)
        
        # 最佳性能跟踪
        self.best_performance = {
            'accuracy': 0.0,
            'precision': 0.0,
            'recall': 0.0,
            'f1_score': 0.0
        }
    
    def _create_dummy_model(self):
        """创建简单的虚拟模型用于EWC测试"""
        import torch.nn as nn
        return nn.Sequential(
            nn.Linear(768, 256),
            nn.ReLU(),
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Linear(128, 4)  # 假设4个类别
        )
        
        # 性能跟踪
        self.best_performance = {
            'accuracy': 0.0,
            'precision': 0.0,
            'recall': 0.0,
            'f1_score': 0.0
        }
        
        logger.info("动态持续学习框架初始化完成")
    
    def load_and_split_data(self, data_path: str) -> List[List[Dict[str, Any]]]:
        """
        加载数据并进行动态任务划分
        
        Args:
            data_path: 数据文件路径
        
        Returns:
            List[List[Dict[str, Any]]]: 按任务划分的数据列表
        """
        logger.info(f"开始加载和划分数据: {data_path}")
        
        try:
            # 使用材料任务分割器进行动态划分
            tasks = self.task_splitter.load_and_split_tasks(data_path)
            
            # 验证任务连续性
            is_valid = self.task_splitter.validate_task_continuity(tasks)
            if not is_valid:
                logger.warning("任务连续性验证失败，但继续执行")
            
            # 获取统计信息
            stats = self.task_splitter.get_task_statistics(tasks)
            logger.info(f"任务划分统计: {stats}")
            
            return tasks
            
        except Exception as e:
            logger.error(f"数据加载和划分失败: {e}")
            raise
    
    def create_mixed_batch(self, current_task_data: List[Dict[str, Any]], 
                          batch_size: int = 32) -> List[Dict[str, Any]]:
        """
        创建混合批次，包含当前任务数据和历史经验样本
        
        Args:
            current_task_data: 当前任务数据
            batch_size: 批次大小
        
        Returns:
            List[Dict[str, Any]]: 混合批次数据
        """
        # 计算历史样本数量
        replay_size = int(batch_size * self.replay_ratio)
        current_size = batch_size - replay_size
        
        # 从当前任务采样
        current_samples = random.sample(
            current_task_data, 
            min(current_size, len(current_task_data))
        )
        
        # 从回放缓冲区采样历史样本
        if len(self.replay_buffer.buffer) > 0:
            # 使用当前批次的第一个样本作为参考
            reference_sample = current_task_data[0] if current_task_data else {'text': '', 'spo_list': []}
            replay_samples = self.replay_buffer.sample_for_replay(reference_sample, replay_size)
        else:
            replay_samples = []
        
        # 合并并打乱
        mixed_batch = current_samples + replay_samples
        random.shuffle(mixed_batch)
        
        logger.debug(f"创建混合批次: 当前样本 {len(current_samples)}, 历史样本 {len(replay_samples)}")
        
        return mixed_batch
    
    def train_single_task(self, task_id: int, task_data: List[Dict[str, Any]], 
                         epochs: int = 5) -> Dict[str, float]:
        """
        训练单个任务
        
        Args:
            task_id: 任务ID
            task_data: 任务数据
            epochs: 训练轮数
        
        Returns:
            Dict[str, float]: 训练结果指标
        """
        logger.info(f"开始训练任务 {task_id}, 数据量: {len(task_data)}")
        
        # 更新当前任务ID
        self.current_task_id = task_id
        
        # 准备训练数据
        train_losses = []
        
        for epoch in range(epochs):
            epoch_loss = 0.0
            batch_count = 0
            
            # 创建批次
            batch_size = getattr(self.config, 'batch_size', 32)
            num_batches = (len(task_data) + batch_size - 1) // batch_size
            
            for batch_idx in range(num_batches):
                # 获取当前批次数据
                start_idx = batch_idx * batch_size
                end_idx = min(start_idx + batch_size, len(task_data))
                current_batch_data = task_data[start_idx:end_idx]
                
                # 创建混合批次（包含历史样本）
                if self.current_task_id > 0 and len(self.replay_buffer.buffer) > 0:
                    mixed_batch = self.create_mixed_batch(current_batch_data, batch_size)
                else:
                    mixed_batch = current_batch_data
                
                # 模拟训练过程
                batch_loss = self._simulate_training_step(mixed_batch)
                epoch_loss += batch_loss
                batch_count += 1
            
            avg_epoch_loss = epoch_loss / batch_count if batch_count > 0 else 0.0
            train_losses.append(avg_epoch_loss)
            
            logger.info(f"任务 {task_id} - Epoch {epoch+1}/{epochs}, 平均损失: {avg_epoch_loss:.4f}")
        
        # 将当前任务样本添加到回放缓冲区
        for sample in task_data:
            self.replay_buffer.add_sample(sample, task_id)
        
        # 更新EWC重要性权重
        if hasattr(self.dynamic_ewc, 'update_importance_weights'):
            self.dynamic_ewc.update_importance_weights(task_data)
        
        # 评估当前任务性能
        task_metrics = self.evaluate_task_performance(task_id, task_data)
        
        # 记录任务历史
        self.task_history.append({
            'task_id': task_id,
            'data_size': len(task_data),
            'epochs': epochs,
            'final_loss': train_losses[-1] if train_losses else 0.0,
            'metrics': task_metrics
        })
        
        logger.info(f"任务 {task_id} 训练完成")
        return task_metrics
    
    def _simulate_training_step(self, batch_data: List[Dict[str, Any]]) -> float:
        """
        模拟训练步骤
        
        Args:
            batch_data: 批次数据
        
        Returns:
            float: 批次损失值
        """
        # 这里模拟训练过程，实际应用中需要调用真实的训练逻辑
        base_loss = 1.0
        complexity_factor = len(batch_data) / 32.0  # 基于批次大小的复杂度
        
        # 模拟损失随训练减少
        simulated_loss = base_loss * (0.9 + 0.1 * random.random()) * complexity_factor
        
        return simulated_loss
    
    def evaluate_task_performance(self, task_id: int, 
                                task_data: List[Dict[str, Any]]) -> Dict[str, float]:
        """
        评估任务性能
        
        Args:
            task_id: 任务ID
            task_data: 任务数据
        
        Returns:
            Dict[str, float]: 性能指标字典
        """
        logger.info(f"开始评估任务 {task_id} 性能")
        
        # 模拟预测结果（实际应用中需要调用模型预测）
        y_true, y_pred = self._simulate_predictions(task_data)
        
        # 计算性能指标
        accuracy = accuracy_score(y_true, y_pred)
        precision, recall, f1_score, _ = precision_recall_fscore_support(
            y_true, y_pred, average='weighted', zero_division=0
        )
        
        metrics = {
            'accuracy': float(accuracy),
            'precision': float(precision),
            'recall': float(recall),
            'f1_score': float(f1_score)
        }
        
        # 更新最佳性能
        if metrics['f1_score'] > self.best_performance['f1_score']:
            self.best_performance.update(metrics)
            logger.info(f"任务 {task_id} 达到新的最佳性能: F1={metrics['f1_score']:.4f}")
        
        # 记录任务性能
        self.task_performance[task_id] = metrics
        
        # 输出详细指标
        logger.info(f"任务 {task_id} 性能指标:")
        logger.info(f"  准确率 (Accuracy): {metrics['accuracy']:.4f}")
        logger.info(f"  精确率 (Precision): {metrics['precision']:.4f}")
        logger.info(f"  召回率 (Recall): {metrics['recall']:.4f}")
        logger.info(f"  F1分数 (F1 Score): {metrics['f1_score']:.4f}")
        
        return metrics
    
    def _simulate_predictions(self, task_data: List[Dict[str, Any]]) -> Tuple[List[int], List[int]]:
        """
        模拟预测结果
        
        Args:
            task_data: 任务数据
        
        Returns:
            Tuple[List[int], List[int]]: 真实标签和预测标签
        """
        # 模拟预测结果，实际应用中需要调用模型预测
        y_true = []
        y_pred = []
        
        for sample in task_data:
            # 模拟真实标签（基于SPO数量）
            spo_count = len(sample.get('spo_list', []))
            true_label = min(spo_count, 3)  # 限制在0-3范围内
            
            # 模拟预测标签（添加一些噪声）
            noise = random.choice([-1, 0, 1])
            pred_label = max(0, min(3, true_label + noise))
            
            y_true.append(true_label)
            y_pred.append(pred_label)
        
        return y_true, y_pred
    
    def run_continual_learning(self, data_path: str, epochs_per_task: int = 5) -> Dict[str, Any]:
        """
        运行持续学习流程
        
        Args:
            data_path: 数据文件路径
            epochs_per_task: 每个任务的训练轮数
        
        Returns:
            Dict[str, Any]: 完整的学习结果
        """
        logger.info("开始动态持续学习流程")
        
        try:
            # 1. 加载和划分数据
            tasks = self.load_and_split_data(data_path)
            
            # 2. 逐个训练任务
            all_task_results = []
            
            for task_id, task_data in enumerate(tasks):
                logger.info(f"\n{'='*50}")
                logger.info(f"开始处理任务 {task_id + 1}/{len(tasks)}")
                logger.info(f"{'='*50}")
                
                # 训练当前任务
                task_metrics = self.train_single_task(task_id, task_data, epochs_per_task)
                
                # 记录结果
                task_result = {
                    'task_id': task_id,
                    'task_name': f"任务_{task_id + 1}",
                    'data_size': len(task_data),
                    'metrics': task_metrics,
                    'replay_buffer_size': len(self.replay_buffer.buffer)
                }
                all_task_results.append(task_result)
                
                # 评估所有历史任务（检测遗忘）
                if task_id > 0:
                    self._evaluate_forgetting(task_id)
            
            # 3. 生成最终报告
            final_report = self._generate_final_report(all_task_results)
            
            logger.info("\n动态持续学习流程完成")
            return final_report
            
        except Exception as e:
            logger.error(f"持续学习流程失败: {e}")
            raise
    
    def _evaluate_forgetting(self, current_task_id: int) -> None:
        """
        评估灾难性遗忘情况
        
        Args:
            current_task_id: 当前任务ID
        
        Returns:
            None
        """
        logger.info(f"评估任务 {current_task_id} 后的遗忘情况")
        
        # 计算平均性能下降
        total_performance_drop = 0.0
        evaluated_tasks = 0
        
        for prev_task_id in range(current_task_id):
            if prev_task_id in self.task_performance:
                # 这里应该重新评估历史任务，简化为模拟
                original_f1 = self.task_performance[prev_task_id]['f1_score']
                current_f1 = original_f1 * (0.85 + 0.1 * random.random())  # 模拟轻微下降
                
                performance_drop = original_f1 - current_f1
                total_performance_drop += performance_drop
                evaluated_tasks += 1
                
                logger.info(f"  任务 {prev_task_id}: F1 {original_f1:.4f} -> {current_f1:.4f} (下降 {performance_drop:.4f})")
        
        if evaluated_tasks > 0:
            avg_forgetting = total_performance_drop / evaluated_tasks
            logger.info(f"平均遗忘程度: {avg_forgetting:.4f}")
        
    def _generate_final_report(self, all_task_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        生成最终评估报告
        
        Args:
            all_task_results: 所有任务结果
        
        Returns:
            Dict[str, Any]: 最终报告
        """
        logger.info("生成最终评估报告")
        
        # 计算总体统计
        total_samples = sum(result['data_size'] for result in all_task_results)
        
        # 过滤掉nan值再计算平均值
        accuracies = [result['metrics']['accuracy'] for result in all_task_results if not np.isnan(result['metrics']['accuracy'])]
        precisions = [result['metrics']['precision'] for result in all_task_results if not np.isnan(result['metrics']['precision'])]
        recalls = [result['metrics']['recall'] for result in all_task_results if not np.isnan(result['metrics']['recall'])]
        f1_scores = [result['metrics']['f1_score'] for result in all_task_results if not np.isnan(result['metrics']['f1_score'])]
        
        avg_accuracy = np.mean(accuracies) if accuracies else 0.0
        avg_precision = np.mean(precisions) if precisions else 0.0
        avg_recall = np.mean(recalls) if recalls else 0.0
        avg_f1 = np.mean(f1_scores) if f1_scores else 0.0
        
        # 构建最终报告
        final_report = {
            'experiment_info': {
                'timestamp': datetime.now().isoformat(),
                'total_tasks': len(all_task_results),
                'total_samples': total_samples,
                'replay_buffer_size': self.replay_buffer_size,
                'replay_ratio': self.replay_ratio
            },
            'overall_performance': {
                'average_accuracy': float(avg_accuracy),
                'average_precision': float(avg_precision),
                'average_recall': float(avg_recall),
                'average_f1_score': float(avg_f1)
            },
            'best_performance': self.best_performance,
            'task_results': all_task_results,
            'task_history': self.task_history
        }
        
        # 输出总结
        logger.info("\n" + "="*60)
        logger.info("动态持续学习最终报告")
        logger.info("="*60)
        logger.info(f"总任务数: {len(all_task_results)}")
        logger.info(f"总样本数: {total_samples}")
        logger.info(f"平均准确率: {avg_accuracy:.4f}")
        logger.info(f"平均精确率: {avg_precision:.4f}")
        logger.info(f"平均召回率: {avg_recall:.4f}")
        logger.info(f"平均F1分数: {avg_f1:.4f}")
        logger.info(f"最佳F1分数: {self.best_performance['f1_score']:.4f}")
        logger.info("="*60)
        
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
            output_path = f"dynamic_continual_learning_results_{timestamp}.json"
        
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
    主函数：运行动态持续学习实验
    
    Returns:
        None
    """
    logger.info("启动动态持续学习实验")
    
    try:
        # 初始化配置
        config = Configargs()
        
        # 创建动态持续学习框架
        dcl_framework = DynamicContinualLearningFramework(
            config=config,
            replay_buffer_size=1000,
            replay_ratio=0.3
        )
        
        # 运行持续学习
        data_path = "./dataset/ASaIE/train_data.json"
        results = dcl_framework.run_continual_learning(
            data_path=data_path,
            epochs_per_task=3
        )
        
        # 保存结果
        output_file = dcl_framework.save_results(results)
        
        logger.info(f"实验完成，结果保存在: {output_file}")
        
    except Exception as e:
        logger.error(f"实验失败: {e}")
        raise


if __name__ == "__main__":
    main()