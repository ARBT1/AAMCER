import json
import random
from collections import defaultdict
from typing import List, Dict, Any, Tuple, Set
import numpy as np


class MaterialTaskSplitter:
    """
    基于材料科学特性的任务划分策略类
    根据材料遗传工程中的「成分-工艺-性能」三元依赖关系动态划分子任务
    """
    
    def __init__(self, task_hierarchy: Dict[str, List[str]] = None):
        """
        初始化材料任务划分器
        
        Args:
            task_hierarchy: 任务层次结构字典，定义成分-工艺-性能的关系映射
        """
        self.task_hierarchy = task_hierarchy or self._get_default_hierarchy()
        self.relation_samples = defaultdict(list)
        self.task_dependencies = self._build_dependency_graph()
        
    def _get_default_hierarchy(self) -> Dict[str, List[str]]:
        """
        获取基于实际数据的材料科学任务层次结构
        优化后确保每个任务都有足够的数据量
        
        Returns:
            Dict[str, List[str]]: 基于实际数据的任务层次结构
        """
        return {
            "成分合金阶段": [
                "Con-Ele",      # 成分-元素关系 (325个)
                "Ele-Alloy",    # 元素-合金关系 (143个)
                "Alloy-Test_n"  # 合金-测试名关系 (260个)
            ],
            "参数工艺阶段": [
                "Par_n-Par_v",  # 参数名-参数值关系 (406个)
                "Test_n-Par_n", # 测试名-参数名关系 (78个)
                "Exp-Par_n"     # 实验-参数名关系 (11个)
            ],
            "测试性能阶段": [
                "Test_n-Test_v", # 测试名-测试值关系 (368个)
                "Test_n-Test_f", # 测试名-测试特征关系 (120个)
                "Test_n-Phase",  # 测试名-相关系 (42个)
                "Alloy-Exp",     # 合金-实验关系 (10个)
                "Phase-Test_v",  # 相-测试值关系 (6个) - 合并到此任务
                "Exp_r-Par_n"    # 实验结果-参数名关系 (2个) - 合并到此任务
            ]
        }
    
    def _build_dependency_graph(self) -> Dict[str, List[str]]:
        """
        构建任务依赖关系图
        
        Returns:
            Dict[str, List[str]]: 任务依赖关系图
        """
        dependencies = {
            "成分阶段": [],
            "工艺阶段": ["成分阶段"],
            "性能阶段": ["工艺阶段"],
            "综合阶段": ["成分阶段", "工艺阶段", "性能阶段"]
        }
        return dependencies
    
    def create_cross_stage_tasks(self, data_path: str, num_tasks: int = 5) -> List[List[Dict[str, Any]]]:
        """
        创建跨阶段任务划分策略
        每个任务都包含三个阶段（成分合金、参数工艺、测试性能）的数据
        
        Args:
            data_path: 数据文件路径
            num_tasks: 任务数量，默认5个
            
        Returns:
            List[List[Dict[str, Any]]]: 跨阶段任务划分的数据列表
        """
        print(f"开始跨阶段任务划分，目标任务数: {num_tasks}")
        
        # 加载数据
        with open(data_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # 按阶段分组数据
        stage_data = self._group_data_by_stages(data)
        
        # 创建跨阶段任务
        cross_stage_tasks = self._create_balanced_cross_stage_tasks(stage_data, num_tasks)
        
        # 验证任务质量
        self._validate_cross_stage_tasks(cross_stage_tasks)
        
        print(f"跨阶段任务划分完成，共生成 {len(cross_stage_tasks)} 个任务")
        return cross_stage_tasks
    
    def _group_data_by_stages(self, data: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
        """
        按三个阶段对数据进行分组
        
        Args:
            data: 原始数据
            
        Returns:
            Dict[str, List[Dict[str, Any]]]: 按阶段分组的数据
        """
        # 定义三个阶段的关系类型
        stage_relations = {
            "成分合金阶段": ["Con-Ele", "Ele-Alloy", "Alloy-Test_n"],
            "参数工艺阶段": ["Par_n-Par_v", "Test_n-Par_n", "Exp-Par_n"],
            "测试性能阶段": ["Test_n-Test_v", "Test_n-Test_f", "Test_n-Phase", 
                           "Alloy-Exp", "Phase-Test_v", "Exp_r-Par_n"]
        }
        
        stage_data = {stage: [] for stage in stage_relations.keys()}
        
        for item in data:
            if isinstance(item, dict):
                # 兼容不同的数据格式
                spo_list = item.get('spo_list', item.get('relation_list', []))
                
                if spo_list:
                    # 提取关系类型
                    relations_in_item = set()
                    for spo in spo_list:
                        if len(spo) >= 2:
                            relation = spo[1] if len(spo) > 1 else spo[0]
                            relations_in_item.add(relation)
                    
                    # 将样本分配到对应阶段
                    for stage, stage_rels in stage_relations.items():
                        if any(rel in relations_in_item for rel in stage_rels):
                            stage_data[stage].append(item)
        
        # 打印各阶段数据统计
        for stage, items in stage_data.items():
            print(f"{stage}: {len(items)} 个样本")
        
        return stage_data
    
    def _create_balanced_cross_stage_tasks(self, stage_data: Dict[str, List[Dict[str, Any]]], 
                                         num_tasks: int) -> List[List[Dict[str, Any]]]:
        """
        创建平衡的跨阶段任务
        
        Args:
            stage_data: 按阶段分组的数据
            num_tasks: 任务数量
            
        Returns:
            List[List[Dict[str, Any]]]: 平衡的跨阶段任务列表
        """
        tasks = [[] for _ in range(num_tasks)]
        
        # 为每个阶段计算每个任务应分配的样本数
        for stage_name, stage_samples in stage_data.items():
            if not stage_samples:
                continue
                
            # 打乱数据确保随机性
            shuffled_samples = stage_samples.copy()
            random.shuffle(shuffled_samples)
            
            # 计算每个任务的样本数量
            samples_per_task = len(shuffled_samples) // num_tasks
            remainder = len(shuffled_samples) % num_tasks
            
            start_idx = 0
            for task_idx in range(num_tasks):
                # 前remainder个任务多分配一个样本
                current_task_size = samples_per_task + (1 if task_idx < remainder else 0)
                end_idx = start_idx + current_task_size
                
                # 分配样本到当前任务
                task_samples = shuffled_samples[start_idx:end_idx]
                tasks[task_idx].extend(task_samples)
                
                start_idx = end_idx
                
                print(f"任务 {task_idx} - {stage_name}: 分配 {len(task_samples)} 个样本")
        
        # 打乱每个任务内的样本顺序
        for task in tasks:
            random.shuffle(task)
        
        return tasks
    
    def _validate_cross_stage_tasks(self, tasks: List[List[Dict[str, Any]]]) -> None:
        """
        验证跨阶段任务的质量
        
        Args:
            tasks: 跨阶段任务列表
        """
        print("\n=== 跨阶段任务验证 ===")
        
        for task_idx, task_data in enumerate(tasks):
            if not task_data:
                print(f"警告: 任务 {task_idx} 为空")
                continue
            
            # 统计每个任务中各阶段的关系类型
            stage_relations = {
                "成分合金": ["Con-Ele", "Ele-Alloy", "Alloy-Test_n"],
                "参数工艺": ["Par_n-Par_v", "Test_n-Par_n", "Exp-Par_n"],
                "测试性能": ["Test_n-Test_v", "Test_n-Test_f", "Test_n-Phase", 
                           "Alloy-Exp", "Phase-Test_v", "Exp_r-Par_n"]
            }
            
            stage_counts = {stage: 0 for stage in stage_relations.keys()}
            
            for item in task_data:
                spo_list = item.get('spo_list', item.get('relation_list', []))
                relations_in_item = set()
                
                for spo in spo_list:
                    if len(spo) >= 2:
                        relation = spo[1] if len(spo) > 1 else spo[0]
                        relations_in_item.add(relation)
                
                # 统计各阶段样本数
                for stage, stage_rels in stage_relations.items():
                    if any(rel in relations_in_item for rel in stage_rels):
                        stage_counts[stage] += 1
            
            print(f"任务 {task_idx} (总计 {len(task_data)} 样本):")
            for stage, count in stage_counts.items():
                percentage = (count / len(task_data)) * 100 if task_data else 0
                print(f"  {stage}: {count} 样本 ({percentage:.1f}%)")
            
            # 检查是否包含所有阶段
            missing_stages = [stage for stage, count in stage_counts.items() if count == 0]
            if missing_stages:
                print(f"  警告: 缺少阶段 {missing_stages}")
    
    def load_and_split_tasks(self, data_path: str) -> List[List[Dict[str, Any]]]:
        """
        加载数据并按任务层次结构划分（原有方法保持不变）
        
        Args:
            data_path: 数据文件路径
            
        Returns:
            List[List[Dict[str, Any]]]: 按任务划分的数据列表
        """
        try:
            with open(data_path, 'r', encoding='utf-8') as f:
                full_data = json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"数据文件 {data_path} 不存在")
        except json.JSONDecodeError:
            raise ValueError(f"数据文件 {data_path} 格式错误")
        
        # 建立关系->样本的映射
        self.relation_samples = defaultdict(list)
        for sample in full_data:
            if 'spo_list' in sample:  # 兼容不同的数据格式
                triples = sample['spo_list']
            elif 'triples' in sample:
                triples = sample['triples']
            else:
                continue
                
            for triple in triples:
                if isinstance(triple, dict) and 'relation' in triple:
                    relation = triple['relation']
                elif isinstance(triple, list) and len(triple) >= 2:
                    relation = triple[1]  # 假设关系在第二个位置
                else:
                    continue
                    
                self.relation_samples[relation].append(sample)
        
        # 按任务层次分组
        tasks = []
        for stage, relations in self.task_hierarchy.items():
            stage_data = []
            for rel in relations:
                stage_data.extend(self.relation_samples.get(rel, []))
            
            # 去重并打乱
            stage_data = self._deduplicate_samples(stage_data)
            random.shuffle(stage_data)
            tasks.append(stage_data)
            
            print(f"{stage}: {len(stage_data)} 个样本")
        
        return tasks
    
    def _deduplicate_samples(self, samples: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        去除重复样本
        
        Args:
            samples: 样本列表
            
        Returns:
            List[Dict[str, Any]]: 去重后的样本列表
        """
        seen = set()
        unique_samples = []
        
        for sample in samples:
            # 使用文本内容作为去重标识
            text_key = sample.get('text', '')
            if text_key not in seen:
                seen.add(text_key)
                unique_samples.append(sample)
        
        return unique_samples
    
    def get_task_statistics(self, tasks: List[List[Dict[str, Any]]]) -> Dict[str, Any]:
        """
        获取任务划分统计信息
        
        Args:
            tasks: 划分后的任务列表
            
        Returns:
            Dict[str, Any]: 统计信息
        """
        stats = {
            "总任务数": len(tasks),
            "各阶段样本数": {},
            "关系分布": dict(self.relation_samples),
            "任务依赖关系": self.task_dependencies
        }
        
        for i, (stage, task_data) in enumerate(zip(self.task_hierarchy.keys(), tasks)):
            stats["各阶段样本数"][stage] = len(task_data)
        
        return stats
    
    def validate_task_continuity(self, tasks: List[List[Dict[str, Any]]]) -> bool:
        """
        验证任务连续性和依赖关系
        
        Args:
            tasks: 划分后的任务列表
            
        Returns:
            bool: 是否满足连续性要求
        """
        # 检查每个阶段是否有足够的样本
        min_samples_per_stage = 10
        for i, task_data in enumerate(tasks):
            if len(task_data) < min_samples_per_stage:
                stage_name = list(self.task_hierarchy.keys())[i]
                print(f"警告: {stage_name} 样本数量不足 ({len(task_data)} < {min_samples_per_stage})")
                return False
        
        return True
    
    def adaptive_split_by_complexity(self, data: List[Dict[str, Any]], 
                                   complexity_threshold: float = 0.5) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
        """
        根据样本复杂度自适应划分任务
        
        Args:
            data: 输入数据
            complexity_threshold: 复杂度阈值
            
        Returns:
            Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]: 简单样本和复杂样本
        """
        simple_samples = []
        complex_samples = []
        
        for sample in data:
            complexity = self._calculate_sample_complexity(sample)
            if complexity < complexity_threshold:
                simple_samples.append(sample)
            else:
                complex_samples.append(sample)
        
        return simple_samples, complex_samples
    
    def _calculate_sample_complexity(self, sample: Dict[str, Any]) -> float:
        """
        计算样本复杂度
        
        Args:
            sample: 样本数据
            
        Returns:
            float: 复杂度分数 (0-1)
        """
        # 基于三元组数量、文本长度等因素计算复杂度
        text_length = len(sample.get('text', ''))
        
        if 'spo_list' in sample:
            triple_count = len(sample['spo_list'])
        elif 'triples' in sample:
            triple_count = len(sample['triples'])
        else:
            triple_count = 0
        
        # 归一化复杂度计算
        text_complexity = min(text_length / 200.0, 1.0)  # 假设200字符为标准长度
        triple_complexity = min(triple_count / 5.0, 1.0)  # 假设5个三元组为标准数量
        
        return (text_complexity + triple_complexity) / 2.0


def create_material_task_hierarchy() -> Dict[str, List[str]]:
    """
    创建材料科学专用的任务层次结构
    
    Returns:
        Dict[str, List[str]]: 材料科学任务层次结构
    """
    return {
        "成分识别阶段": [
            "Element-Comp",
            "Comp-Comp", 
            "Comp-Phase"
        ],
        "工艺参数阶段": [
            "Exp-Par_n",
            "Par_n-Par_v",
            "Exp-Par_v"
        ],
        "性能测试阶段": [
            "Test_n-Test_v",
            "Property-Metric"
        ],
        "关联分析阶段": [
            "Comp-Test_v",
            "Exp-Test_v",
            "Phase-Test_v"
        ]
    }


if __name__ == "__main__":
    # 测试代码
    splitter = MaterialTaskSplitter()
    
    # 示例：加载和划分任务
    try:
        tasks = splitter.load_and_split_tasks("./dataset/ASaIE/train_data.json")
        stats = splitter.get_task_statistics(tasks)
        
        print("任务划分统计:")
        for key, value in stats.items():
            print(f"{key}: {value}")
            
        # 验证任务连续性
        is_valid = splitter.validate_task_continuity(tasks)
        print(f"任务连续性验证: {'通过' if is_valid else '失败'}")
        
    except Exception as e:
        print(f"测试失败: {e}")