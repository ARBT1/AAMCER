#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
材料科学关系抽取系统优化功能简化演示
不依赖外部模型，专门展示各个优化模块的功能

"""

import torch
import numpy as np
from datetime import datetime
import json
import logging
from typing import Dict, List, Any

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class SimplifiedDemo:
    """
    简化版演示类
    展示材料科学关系抽取的各个优化功能
    """
    
    def __init__(self):
        """
        初始化演示系统
        """
        self.demo_results = {}
        logger.info("简化演示系统初始化完成")
    
    def demo_task_splitting(self) -> Dict[str, Any]:
        """
        演示动态任务划分功能
        
        Returns:
            Dict[str, Any]: 任务划分结果
        """
        logger.info("=== 演示动态任务划分功能 ===")
        
        # 模拟材料科学数据
        sample_data = [
            {
                'text': '钢铁在1200°C高温热处理后具有500MPa的抗拉强度和良好的韧性',
                'spo_list': [
                    ('钢铁', '经过', '高温热处理'),
                    ('钢铁', '具有', '抗拉强度'),
                    ('钢铁', '具有', '韧性'),
                    ('高温热处理', '温度', '1200°C'),
                    ('抗拉强度', '数值', '500MPa')
                ],
                'complexity': 0.8  # 高复杂度
            },
            {
                'text': '铝合金通过冷轧工艺提高了表面硬度至HV200',
                'spo_list': [
                    ('铝合金', '经过', '冷轧工艺'),
                    ('铝合金', '提高', '表面硬度'),
                    ('表面硬度', '数值', 'HV200')
                ],
                'complexity': 0.6  # 中等复杂度
            },
            {
                'text': '碳纤维复合材料密度低',
                'spo_list': [
                    ('碳纤维复合材料', '具有', '低密度')
                ],
                'complexity': 0.3  # 低复杂度
            },
            {
                'text': '钛合金Ti-6Al-4V在航空发动机叶片中应用广泛，具有优异的高温性能',
                'spo_list': [
                    ('钛合金Ti-6Al-4V', '应用于', '航空发动机叶片'),
                    ('钛合金Ti-6Al-4V', '具有', '高温性能'),
                    ('高温性能', '评价', '优异')
                ],
                'complexity': 0.7  # 较高复杂度
            }
        ]
        
        # 模拟任务划分逻辑
        def split_by_complexity(data, threshold=0.5):
            high_complexity = [item for item in data if item['complexity'] > threshold]
            low_complexity = [item for item in data if item['complexity'] <= threshold]
            
            return {
                'high_complexity_tasks': {
                    'count': len(high_complexity),
                    'samples': high_complexity,
                    'avg_complexity': np.mean([item['complexity'] for item in high_complexity]) if high_complexity else 0
                },
                'low_complexity_tasks': {
                    'count': len(low_complexity),
                    'samples': low_complexity,
                    'avg_complexity': np.mean([item['complexity'] for item in low_complexity]) if low_complexity else 0
                }
            }
        
        # 执行任务划分
        task_hierarchy = split_by_complexity(sample_data, threshold=0.5)
        
        # 统计信息
        stats = {
            'total_samples': len(sample_data),
            'high_complexity_count': task_hierarchy['high_complexity_tasks']['count'],
            'low_complexity_count': task_hierarchy['low_complexity_tasks']['count'],
            'avg_spo_per_sample': np.mean([len(item['spo_list']) for item in sample_data]),
            'complexity_distribution': [item['complexity'] for item in sample_data]
        }
        
        logger.info(f"任务划分完成: 高复杂度任务 {stats['high_complexity_count']} 个，低复杂度任务 {stats['low_complexity_count']} 个")
        logger.info(f"平均每样本SPO数量: {stats['avg_spo_per_sample']:.2f}")
        
        return {
            'task_hierarchy': task_hierarchy,
            'statistics': stats,
            'feature': '基于成分-工艺-性能三元依赖关系的动态任务划分'
        }
    
    def demo_material_attention(self) -> Dict[str, Any]:
        """
        演示材料约束注意力功能
        
        Returns:
            Dict[str, Any]: 注意力机制结果
        """
        logger.info("=== 演示材料约束注意力功能 ===")
        
        # 模拟材料科学句子和约束
        sentences = [
            '钢铁在1200°C高温处理后强度提升至500MPa',
            '铝合金经过冷轧工艺表面硬度达到HV200',
            '碳纤维复合材料具有2.1g/cm³的密度'
        ]
        
        # 模拟约束检测
        def detect_constraints(sentence):
            constraints = {
                'process_constraints': [],
                'performance_constraints': [],
                'composition_constraints': []
            }
            
            # 工艺参数约束检测
            if '°C' in sentence:
                temp_match = [word for word in sentence.split() if '°C' in word]
                if temp_match:
                    constraints['process_constraints'].append({
                        'type': '温度参数',
                        'value': temp_match[0],
                        'constraint_weight': 0.8
                    })
            
            # 性能相关性约束检测
            performance_keywords = ['强度', '硬度', '密度', 'MPa', 'HV', 'g/cm³']
            for keyword in performance_keywords:
                if keyword in sentence:
                    constraints['performance_constraints'].append({
                        'type': '性能指标',
                        'keyword': keyword,
                        'constraint_weight': 0.9
                    })
            
            # 相组成约束检测
            material_keywords = ['钢铁', '铝合金', '碳纤维', '钛合金']
            for keyword in material_keywords:
                if keyword in sentence:
                    constraints['composition_constraints'].append({
                        'type': '材料成分',
                        'material': keyword,
                        'constraint_weight': 0.7
                    })
            
            return constraints
        
        # 对每个句子应用约束检测
        constraint_results = []
        for sentence in sentences:
            constraints = detect_constraints(sentence)
            
            # 计算约束强度
            total_constraints = (
                len(constraints['process_constraints']) +
                len(constraints['performance_constraints']) +
                len(constraints['composition_constraints'])
            )
            
            constraint_strength = min(total_constraints * 0.2, 1.0)
            
            constraint_results.append({
                'sentence': sentence,
                'constraints': constraints,
                'constraint_strength': constraint_strength,
                'total_constraints': total_constraints
            })
            
            logger.info(f"句子: {sentence[:30]}... 约束强度: {constraint_strength:.2f}")
        
        # 统计结果
        stats = {
            'total_sentences': len(sentences),
            'avg_constraint_strength': np.mean([r['constraint_strength'] for r in constraint_results]),
            'total_constraints_detected': sum([r['total_constraints'] for r in constraint_results]),
            'constraint_types': ['工艺参数约束', '性能相关性约束', '相组成约束']
        }
        
        logger.info(f"材料约束注意力分析完成，平均约束强度: {stats['avg_constraint_strength']:.3f}")
        
        return {
            'constraint_results': constraint_results,
            'statistics': stats,
            'feature': '领域增强的三元组感知模块(MCA)'
        }
    
    def demo_dynamic_ewc(self) -> Dict[str, Any]:
        """
        演示动态EWC功能
        
        Returns:
            Dict[str, Any]: EWC结果
        """
        logger.info("=== 演示动态EWC功能 ===")
        
        # 模拟实体类型和权重
        entity_types = ['成分', '工艺', '性能']
        entity_weights = {
            '成分': 1.5,  # 材料成分最重要
            '工艺': 1.2,  # 工艺参数次之
            '性能': 1.3   # 性能指标也很重要
        }
        
        # 模拟参数重要性计算
        def calculate_importance_weights(entity_type, frequency, fisher_info):
            base_weight = entity_weights.get(entity_type, 1.0)
            frequency_factor = min(frequency / 100.0, 1.0)  # 频率因子
            fisher_factor = min(fisher_info, 1.0)  # Fisher信息因子
            
            importance = base_weight * (0.4 * frequency_factor + 0.6 * fisher_factor)
            return importance
        
        # 模拟不同实体的参数重要性
        entity_examples = [
            {'type': '成分', 'name': '钢铁', 'frequency': 85, 'fisher_info': 0.92},
            {'type': '成分', 'name': '铝合金', 'frequency': 67, 'fisher_info': 0.88},
            {'type': '工艺', 'name': '热处理', 'frequency': 73, 'fisher_info': 0.85},
            {'type': '工艺', 'name': '冷轧', 'frequency': 45, 'fisher_info': 0.76},
            {'type': '性能', 'name': '强度', 'frequency': 91, 'fisher_info': 0.94},
            {'type': '性能', 'name': '硬度', 'frequency': 68, 'fisher_info': 0.82}
        ]
        
        # 计算每个实体的重要性权重
        importance_results = []
        for entity in entity_examples:
            importance = calculate_importance_weights(
                entity['type'], entity['frequency'], entity['fisher_info']
            )
            
            importance_results.append({
                'entity': entity['name'],
                'type': entity['type'],
                'importance_weight': importance,
                'frequency': entity['frequency'],
                'fisher_info': entity['fisher_info']
            })
            
            logger.info(f"实体 {entity['name']} ({entity['type']}) 重要性权重: {importance:.3f}")
        
        # 模拟EWC损失计算
        lambda_ewc = 1000.0
        total_ewc_loss = 0.0
        
        for result in importance_results:
            # 模拟参数变化
            param_change = np.random.normal(0, 0.1)  # 随机参数变化
            ewc_penalty = result['importance_weight'] * (param_change ** 2)
            total_ewc_loss += ewc_penalty
        
        total_ewc_loss *= lambda_ewc
        
        # 统计信息
        stats = {
            'lambda_ewc': lambda_ewc,
            'total_entities': len(importance_results),
            'avg_importance_weight': np.mean([r['importance_weight'] for r in importance_results]),
            'total_ewc_loss': total_ewc_loss,
            'entity_type_distribution': {
                entity_type: len([r for r in importance_results if r['type'] == entity_type])
                for entity_type in entity_types
            }
        }
        
        logger.info(f"动态EWC计算完成，总EWC损失: {total_ewc_loss:.6f}")
        
        return {
            'importance_results': importance_results,
            'statistics': stats,
            'feature': '动态重要性加权的EWC(Dyn-EWC)'
        }
    
    def demo_semantic_replay(self) -> Dict[str, Any]:
        """
        演示语义回放功能
        
        Returns:
            Dict[str, Any]: 语义回放结果
        """
        logger.info("=== 演示语义回放功能 ===")
        
        # 模拟样本数据
        samples = [
            {
                'text': '钛合金在航空发动机中应用广泛',
                'spo_list': [('钛合金', '应用于', '航空发动机')],
                'embedding': np.random.rand(768),  # 模拟嵌入向量
                'importance_score': 0.85
            },
            {
                'text': '不锈钢具有良好的耐腐蚀性能',
                'spo_list': [('不锈钢', '具有', '耐腐蚀性能')],
                'embedding': np.random.rand(768),
                'importance_score': 0.72
            },
            {
                'text': '碳钢经过淬火处理硬度显著提升',
                'spo_list': [('碳钢', '经过', '淬火处理'), ('碳钢', '提升', '硬度')],
                'embedding': np.random.rand(768),
                'importance_score': 0.91
            },
            {
                'text': '铝合金密度低重量轻适合航空应用',
                'spo_list': [('铝合金', '具有', '低密度'), ('铝合金', '适合', '航空应用')],
                'embedding': np.random.rand(768),
                'importance_score': 0.78
            },
            {
                'text': '陶瓷材料具有高硬度和脆性',
                'spo_list': [('陶瓷材料', '具有', '高硬度'), ('陶瓷材料', '具有', '脆性')],
                'embedding': np.random.rand(768),
                'importance_score': 0.66
            }
        ]
        
        # 模拟语义相似性计算
        def calculate_similarity(emb1, emb2):
            # 余弦相似度
            dot_product = np.dot(emb1, emb2)
            norm1 = np.linalg.norm(emb1)
            norm2 = np.linalg.norm(emb2)
            return dot_product / (norm1 * norm2)
        
        # 模拟多样化采样
        def diversified_sampling(samples, num_samples=3, diversity_threshold=0.8):
            if len(samples) <= num_samples:
                return samples
            
            # 按重要性排序
            sorted_samples = sorted(samples, key=lambda x: x['importance_score'], reverse=True)
            
            selected = [sorted_samples[0]]  # 选择最重要的样本
            
            for candidate in sorted_samples[1:]:
                if len(selected) >= num_samples:
                    break
                
                # 检查与已选样本的相似性
                is_diverse = True
                for selected_sample in selected:
                    similarity = calculate_similarity(
                        candidate['embedding'], 
                        selected_sample['embedding']
                    )
                    if similarity > diversity_threshold:
                        is_diverse = False
                        break
                
                if is_diverse:
                    selected.append(candidate)
            
            return selected
        
        # 执行多样化采样
        replay_samples = diversified_sampling(samples, num_samples=3, diversity_threshold=0.7)
        
        # 计算统计信息
        stats = {
            'total_samples': len(samples),
            'replay_samples_count': len(replay_samples),
            'avg_importance_score': np.mean([s['importance_score'] for s in samples]),
            'replay_avg_importance': np.mean([s['importance_score'] for s in replay_samples]),
            'diversity_threshold': 0.7,
            'buffer_utilization': len(replay_samples) / len(samples)
        }
        
        # 计算样本间相似性矩阵
        similarity_matrix = []
        for i, sample1 in enumerate(replay_samples):
            row = []
            for j, sample2 in enumerate(replay_samples):
                if i == j:
                    row.append(1.0)
                else:
                    sim = calculate_similarity(sample1['embedding'], sample2['embedding'])
                    row.append(sim)
            similarity_matrix.append(row)
        
        logger.info(f"语义回放采样完成，从 {len(samples)} 个样本中选择了 {len(replay_samples)} 个")
        logger.info(f"平均重要性分数: 原始 {stats['avg_importance_score']:.3f}, 回放 {stats['replay_avg_importance']:.3f}")
        
        return {
            'original_samples': len(samples),
            'replay_samples': [{
                'text': s['text'][:50] + '...' if len(s['text']) > 50 else s['text'],
                'spo_count': len(s['spo_list']),
                'importance_score': s['importance_score']
            } for s in replay_samples],
            'similarity_matrix': similarity_matrix,
            'statistics': stats,
            'feature': '语义导向的经验回放(Semantic Replay)'
        }
    
    def demo_enhanced_metrics(self) -> Dict[str, Any]:
        """
        演示增强评价指标功能
        
        Returns:
            Dict[str, Any]: 评价指标结果
        """
        logger.info("=== 演示增强评价指标功能 ===")
        
        # 模拟预测结果和真实标签
        test_cases = [
            {
                'sentence': '钢铁具有高强度',
                'predicted_spo': [('钢铁', '具有', '高强度')],
                'ground_truth_spo': [('钢铁', '具有', '高强度')],
                'match': True
            },
            {
                'sentence': '铝合金重量轻',
                'predicted_spo': [('铝合金', '具有', '轻重量')],
                'ground_truth_spo': [('铝合金', '具有', '低重量')],
                'match': False  # 预测不完全正确
            },
            {
                'sentence': '碳纤维强度高密度低',
                'predicted_spo': [('碳纤维', '具有', '高强度'), ('碳纤维', '具有', '低密度')],
                'ground_truth_spo': [('碳纤维', '具有', '高强度'), ('碳纤维', '具有', '低密度')],
                'match': True
            },
            {
                'sentence': '钛合金耐腐蚀',
                'predicted_spo': [('钛合金', '具有', '耐腐蚀性')],
                'ground_truth_spo': [('钛合金', '具有', '耐腐蚀性'), ('钛合金', '应用于', '航空')],
                'match': False  # 漏检了一个关系
            },
            {
                'sentence': '陶瓷材料硬度高但脆性大',
                'predicted_spo': [('陶瓷材料', '具有', '高硬度'), ('陶瓷材料', '具有', '脆性')],
                'ground_truth_spo': [('陶瓷材料', '具有', '高硬度'), ('陶瓷材料', '具有', '脆性')],
                'match': True
            }
        ]
        
        # 计算评价指标
        def calculate_metrics(test_cases):
            tp = 0  # 真正例
            fp = 0  # 假正例
            fn = 0  # 假负例
            
            for case in test_cases:
                predicted_set = set(case['predicted_spo'])
                ground_truth_set = set(case['ground_truth_spo'])
                
                # 计算交集、预测独有、真实独有
                intersection = predicted_set & ground_truth_set
                predicted_only = predicted_set - ground_truth_set
                ground_truth_only = ground_truth_set - predicted_set
                
                tp += len(intersection)
                fp += len(predicted_only)
                fn += len(ground_truth_only)
            
            # 计算精确率、召回率、F1分数
            precision = tp / (tp + fp) if (tp + fp) > 0 else 0
            recall = tp / (tp + fn) if (tp + fn) > 0 else 0
            f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
            
            return {
                'precision': precision,
                'recall': recall,
                'f1': f1,
                'tp': tp,
                'fp': fp,
                'fn': fn
            }
        
        # 计算三元组级别指标
        triplet_metrics = calculate_metrics(test_cases)
        
        # 计算句子级别准确率
        sentence_accuracy = sum(1 for case in test_cases if case['match']) / len(test_cases)
        
        # 按关系类型分组计算
        relation_types = ['具有', '应用于', '经过']
        relation_metrics = {}
        
        for rel_type in relation_types:
            rel_cases = []
            for case in test_cases:
                pred_rel = [spo for spo in case['predicted_spo'] if spo[1] == rel_type]
                gt_rel = [spo for spo in case['ground_truth_spo'] if spo[1] == rel_type]
                
                if pred_rel or gt_rel:
                    rel_cases.append({
                        'predicted_spo': pred_rel,
                        'ground_truth_spo': gt_rel
                    })
            
            if rel_cases:
                relation_metrics[rel_type] = calculate_metrics(rel_cases)
        
        # 计算宏平均
        if relation_metrics:
            macro_precision = np.mean([metrics['precision'] for metrics in relation_metrics.values()])
            macro_recall = np.mean([metrics['recall'] for metrics in relation_metrics.values()])
            macro_f1 = np.mean([metrics['f1'] for metrics in relation_metrics.values()])
        else:
            macro_precision = macro_recall = macro_f1 = 0
        
        # 汇总结果
        results = {
            'triplet_level': {
                'precision': triplet_metrics['precision'],
                'recall': triplet_metrics['recall'],
                'f1': triplet_metrics['f1']
            },
            'sentence_level': {
                'accuracy': sentence_accuracy
            },
            'macro_average': {
                'precision': macro_precision,
                'recall': macro_recall,
                'f1': macro_f1
            },
            'relation_specific': relation_metrics,
            'confusion_matrix': {
                'tp': triplet_metrics['tp'],
                'fp': triplet_metrics['fp'],
                'fn': triplet_metrics['fn']
            }
        }
        
        logger.info(f"评价指标计算完成:")
        logger.info(f"  三元组级别 - P: {triplet_metrics['precision']:.3f}, R: {triplet_metrics['recall']:.3f}, F1: {triplet_metrics['f1']:.3f}")
        logger.info(f"  句子级别准确率: {sentence_accuracy:.3f}")
        logger.info(f"  宏平均F1: {macro_f1:.3f}")
        
        return {
            'metrics': results,
            'test_cases_count': len(test_cases),
            'feature': '材料科学专用评价指标系统'
        }
    
    def run_complete_demo(self) -> Dict[str, Any]:
        """
        运行完整的功能演示
        
        Returns:
            Dict[str, Any]: 完整演示结果
        """
        logger.info("\n" + "="*80)
        logger.info("材料科学关系抽取系统优化功能演示")
        logger.info("Enhanced Material Science Relation Extraction System Demo")
        logger.info("="*80)
        
        demo_results = {}
        
        try:
            # 1. 动态任务划分演示
            demo_results['task_splitting'] = self.demo_task_splitting()
            
            # 2. 材料约束注意力演示
            demo_results['material_attention'] = self.demo_material_attention()
            
            # 3. 动态EWC演示
            demo_results['dynamic_ewc'] = self.demo_dynamic_ewc()
            
            # 4. 语义回放演示
            demo_results['semantic_replay'] = self.demo_semantic_replay()
            
            # 5. 增强评价指标演示
            demo_results['enhanced_metrics'] = self.demo_enhanced_metrics()
            
            # 汇总信息
            demo_results['summary'] = {
                'total_features_demonstrated': len(demo_results) - 1,  # 减去summary本身
                'demo_timestamp': datetime.now().isoformat(),
                'system_version': 'Enhanced Material RE System v1.0',
                'features': [
                    demo_results[key]['feature'] for key in demo_results.keys() 
                    if key != 'summary' and 'feature' in demo_results[key]
                ]
            }
            
            logger.info("\n" + "="*80)
            logger.info("演示完成！")
            logger.info(f"成功演示了 {demo_results['summary']['total_features_demonstrated']} 个优化功能")
            logger.info("="*80)
            
            return demo_results
            
        except Exception as e:
            logger.error(f"演示过程中出现错误: {e}")
            return {'error': str(e)}
    
    def save_results(self, results: Dict[str, Any]) -> str:
        """
        保存演示结果
        
        Args:
            results: 演示结果
            
        Returns:
            str: 保存文件路径
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"simple_demo_results_{timestamp}.json"
            
            # 转换numpy数组为列表以便JSON序列化
            def convert_numpy(obj):
                if isinstance(obj, np.ndarray):
                    return obj.tolist()
                elif isinstance(obj, np.float64):
                    return float(obj)
                elif isinstance(obj, np.int64):
                    return int(obj)
                elif isinstance(obj, dict):
                    return {k: convert_numpy(v) for k, v in obj.items()}
                elif isinstance(obj, list):
                    return [convert_numpy(item) for item in obj]
                else:
                    return obj
            
            serializable_results = convert_numpy(results)
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(serializable_results, f, ensure_ascii=False, indent=2)
            
            logger.info(f"演示结果已保存至: {filename}")
            return filename
            
        except Exception as e:
            logger.error(f"保存结果时出错: {e}")
            return ""


def main():
    """
    主函数
    """
    print("\n" + "="*80)
    print("材料科学关系抽取系统优化功能简化演示")
    print("Simplified Demo for Enhanced Material Science RE System")
    print("="*80)
    
    try:
        # 创建演示实例
        demo = SimplifiedDemo()
        
        # 运行完整演示
        results = demo.run_complete_demo()
        
        if 'error' not in results:
            # 保存结果
            results_file = demo.save_results(results)
            
            # 打印摘要
            print("\n" + "-"*60)
            print("演示结果摘要:")
            print("-"*60)
            
            summary = results.get('summary', {})
            print(f"系统版本: {summary.get('system_version', 'Unknown')}")
            print(f"演示时间: {summary.get('demo_timestamp', 'Unknown')}")
            print(f"演示功能数: {summary.get('total_features_demonstrated', 0)}")
            
            print("\n演示的优化功能:")
            for i, feature in enumerate(summary.get('features', []), 1):
                print(f"  {i}. {feature}")
            
            if results_file:
                print(f"\n详细结果文件: {results_file}")
            
            print("\n✅ 所有优化功能演示成功完成！")
            print("\n🎯 主要改进:")
            print("   • 智能任务划分 - 提升训练效率")
            print("   • 材料约束注意力 - 增强领域知识")
            print("   • 动态EWC - 防止灾难性遗忘")
            print("   • 语义回放 - 优化样本利用")
            print("   • 增强评价指标 - 全面性能评估")
        else:
            print(f"\n❌ 演示失败: {results['error']}")
    
    except Exception as e:
        print(f"\n❌ 程序运行出错: {e}")
        logger.error(f"主程序运行失败: {e}")
    
    print("\n" + "="*80)


if __name__ == "__main__":
    main()