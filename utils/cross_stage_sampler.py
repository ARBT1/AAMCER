import random
import numpy as np
from typing import List, Dict, Any, Tuple, Optional
from collections import defaultdict


class CrossStageSampler:
    """
    跨阶段数据采样器
    用于在持续学习过程中从新数据和缓冲区数据中进行平衡采样
    """
    
    def __init__(self, buffer_ratio: float = 0.3, min_buffer_samples: int = 10):
        """
        初始化跨阶段采样器
        
        Args:
            buffer_ratio: 缓冲区数据在训练批次中的比例
            min_buffer_samples: 最小缓冲区样本数
        """
        self.buffer_ratio = buffer_ratio
        self.min_buffer_samples = min_buffer_samples
        self.stage_relations = {
            "成分合金阶段": ["Con-Ele", "Ele-Alloy", "Alloy-Test_n"],
            "参数工艺阶段": ["Par_n-Par_v", "Test_n-Par_n", "Exp-Par_n"],
            "测试性能阶段": ["Test_n-Test_v", "Test_n-Test_f", "Test_n-Phase", 
                           "Alloy-Exp", "Phase-Test_v", "Exp_r-Par_n"]
        }
    
    def sample_mixed_data(self, 
                         new_task_data: List[Dict[str, Any]], 
                         buffer_data: List[Dict[str, Any]], 
                         batch_size: int = 32) -> List[Dict[str, Any]]:
        """
        从新任务数据和缓冲区数据中采样混合训练批次
        
        Args:
            new_task_data: 新任务的数据
            buffer_data: 缓冲区中的历史数据
            batch_size: 批次大小
            
        Returns:
            List[Dict[str, Any]]: 混合采样的训练数据
        """
        if not buffer_data or len(buffer_data) < self.min_buffer_samples:
            # 缓冲区数据不足，只使用新数据
            return self._sample_from_single_source(new_task_data, batch_size)
        
        # 计算缓冲区和新数据的采样数量
        buffer_samples_count = int(batch_size * self.buffer_ratio)
        new_samples_count = batch_size - buffer_samples_count
        
        # 确保不超过可用数据量
        buffer_samples_count = min(buffer_samples_count, len(buffer_data))
        new_samples_count = min(new_samples_count, len(new_task_data))
        
        # 从缓冲区采样
        buffer_samples = self._balanced_stage_sampling(buffer_data, buffer_samples_count)
        
        # 从新数据采样
        new_samples = self._balanced_stage_sampling(new_task_data, new_samples_count)
        
        # 合并并打乱
        mixed_samples = buffer_samples + new_samples
        random.shuffle(mixed_samples)
        
        return mixed_samples
    
    def _sample_from_single_source(self, data: List[Dict[str, Any]], 
                                  sample_size: int) -> List[Dict[str, Any]]:
        """
        从单一数据源采样
        
        Args:
            data: 数据源
            sample_size: 采样大小
            
        Returns:
            List[Dict[str, Any]]: 采样结果
        """
        if len(data) <= sample_size:
            return data.copy()
        
        return random.sample(data, sample_size)
    
    def _balanced_stage_sampling(self, data: List[Dict[str, Any]], 
                               sample_size: int) -> List[Dict[str, Any]]:
        """
        按阶段平衡采样
        
        Args:
            data: 待采样数据
            sample_size: 采样大小
            
        Returns:
            List[Dict[str, Any]]: 平衡采样结果
        """
        if len(data) <= sample_size:
            return data.copy()
        
        # 按阶段分组数据
        stage_data = self._group_data_by_stages(data)
        
        # 计算每个阶段的采样数量
        stage_sample_counts = self._calculate_stage_sample_counts(stage_data, sample_size)
        
        # 从每个阶段采样
        sampled_data = []
        for stage, stage_samples in stage_data.items():
            if stage in stage_sample_counts and stage_sample_counts[stage] > 0:
                count = min(stage_sample_counts[stage], len(stage_samples))
                sampled_data.extend(random.sample(stage_samples, count))
        
        # 如果采样不足，从剩余数据中补充
        if len(sampled_data) < sample_size:
            remaining_data = [item for item in data if item not in sampled_data]
            additional_count = sample_size - len(sampled_data)
            if remaining_data:
                additional_samples = random.sample(
                    remaining_data, 
                    min(additional_count, len(remaining_data))
                )
                sampled_data.extend(additional_samples)
        
        return sampled_data
    
    def _group_data_by_stages(self, data: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
        """
        按阶段对数据进行分组
        
        Args:
            data: 原始数据
            
        Returns:
            Dict[str, List[Dict[str, Any]]]: 按阶段分组的数据
        """
        stage_data = {stage: [] for stage in self.stage_relations.keys()}
        
        for item in data:
            if isinstance(item, dict):
                spo_list = item.get('spo_list', item.get('relation_list', []))
                
                if spo_list:
                    # 提取关系类型
                    relations_in_item = set()
                    for spo in spo_list:
                        if len(spo) >= 2:
                            relation = spo[1] if len(spo) > 1 else spo[0]
                            relations_in_item.add(relation)
                    
                    # 将样本分配到对应阶段
                    for stage, stage_rels in self.stage_relations.items():
                        if any(rel in relations_in_item for rel in stage_rels):
                            stage_data[stage].append(item)
                            break  # 避免重复分配
        
        return stage_data
    
    def _calculate_stage_sample_counts(self, stage_data: Dict[str, List[Dict[str, Any]]], 
                                     total_samples: int) -> Dict[str, int]:
        """
        计算每个阶段的采样数量
        
        Args:
            stage_data: 按阶段分组的数据
            total_samples: 总采样数量
            
        Returns:
            Dict[str, int]: 每个阶段的采样数量
        """
        # 计算每个阶段的数据量
        stage_counts = {stage: len(samples) for stage, samples in stage_data.items() if samples}
        
        if not stage_counts:
            return {}
        
        total_available = sum(stage_counts.values())
        
        # 按比例分配采样数量
        stage_sample_counts = {}
        allocated_samples = 0
        
        for stage, count in stage_counts.items():
            proportion = count / total_available
            sample_count = int(total_samples * proportion)
            stage_sample_counts[stage] = sample_count
            allocated_samples += sample_count
        
        # 处理余数
        remaining_samples = total_samples - allocated_samples
        if remaining_samples > 0:
            # 将余数分配给数据量最多的阶段
            sorted_stages = sorted(stage_counts.items(), key=lambda x: x[1], reverse=True)
            for i in range(remaining_samples):
                stage = sorted_stages[i % len(sorted_stages)][0]
                stage_sample_counts[stage] += 1
        
        return stage_sample_counts
    
    def create_training_batches(self, 
                              new_task_data: List[Dict[str, Any]], 
                              buffer_data: List[Dict[str, Any]], 
                              batch_size: int = 32, 
                              num_batches: Optional[int] = None) -> List[List[Dict[str, Any]]]:
        """
        创建训练批次
        
        Args:
            new_task_data: 新任务数据
            buffer_data: 缓冲区数据
            batch_size: 批次大小
            num_batches: 批次数量，如果为None则根据数据量自动计算
            
        Returns:
            List[List[Dict[str, Any]]]: 训练批次列表
        """
        if num_batches is None:
            # 根据新任务数据量计算批次数
            num_batches = max(1, len(new_task_data) // batch_size)
        
        batches = []
        for _ in range(num_batches):
            batch = self.sample_mixed_data(new_task_data, buffer_data, batch_size)
            batches.append(batch)
        
        return batches
    
    def get_sampling_statistics(self, 
                              new_task_data: List[Dict[str, Any]], 
                              buffer_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        获取采样统计信息
        
        Args:
            new_task_data: 新任务数据
            buffer_data: 缓冲区数据
            
        Returns:
            Dict[str, Any]: 采样统计信息
        """
        new_stage_data = self._group_data_by_stages(new_task_data)
        buffer_stage_data = self._group_data_by_stages(buffer_data)
        
        statistics = {
            "new_data_total": len(new_task_data),
            "buffer_data_total": len(buffer_data),
            "new_data_by_stage": {stage: len(samples) for stage, samples in new_stage_data.items()},
            "buffer_data_by_stage": {stage: len(samples) for stage, samples in buffer_stage_data.items()},
            "buffer_ratio": self.buffer_ratio,
            "min_buffer_samples": self.min_buffer_samples
        }
        
        return statistics