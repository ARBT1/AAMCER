#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
跨阶段持续学习策略对比测试（简化版）
对比新的跨阶段策略与原有方法的效果

"""

import os
import sys
import json
import time
import logging
from datetime import datetime
from typing import Dict, List, Any, Tuple
import numpy as np
from collections import defaultdict

# 添加项目根目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from config.config import Configargs
    from enhanced_cross_stage_framework import EnhancedCrossStageFramework
    from real_dynamic_continual_learning import RealDynamicContinualLearningFramework
except ImportError as e:
    print(f"导入模块失败: {e}")
    sys.exit(1)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('cross_stage_comparison.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class CrossStageComparisonTester:
    """
    跨阶段持续学习策略对比测试器
    """
    
    def __init__(self, config: Configargs, data_path: str):
        """
        初始化对比测试器
        
        Args:
            config: 配置对象
            data_path: 数据文件路径
        """
        self.config = config
        self.data_path = data_path
        
        # 初始化两个框架
        self.enhanced_framework = EnhancedCrossStageFramework(
            config=config,
            replay_buffer_size=1000,
            buffer_ratio=0.3,
            model_name='./chinese_roberta_L-12_H-768'
        )
        
        self.original_framework = RealDynamicContinualLearningFramework(
            config=config,
            replay_buffer_size=1000,
            replay_ratio=0.3,
            model_name='./chinese_roberta_L-12_H-768'
        )
        
        # 测试结果存储
        self.comparison_results = {
            'enhanced_results': None,
            'original_results': None,
            'comparison_metrics': {},
            'test_info': {
                'start_time': None,
                'end_time': None,
                'data_path': data_path
            }
        }
    
    def run_enhanced_framework_test(self, num_tasks: int = 5, epochs_per_task: int = 3) -> Dict[str, Any]:
        """
        运行增强跨阶段框架测试
        
        Args:
            num_tasks: 任务数量
            epochs_per_task: 每个任务的训练轮数
            
        Returns:
            Dict[str, Any]: 测试结果
        """
        logger.info("开始测试增强跨阶段框架...")
        start_time = time.time()
        
        try:
            results = self.enhanced_framework.run_cross_stage_continual_learning(
                data_path=self.data_path,
                num_tasks=num_tasks,
                epochs_per_task=epochs_per_task
            )
            
            end_time = time.time()
            results['test_duration'] = end_time - start_time
            results['framework_type'] = 'Enhanced Cross-Stage'
            
            logger.info(f"增强框架测试完成，耗时: {end_time - start_time:.2f}秒")
            return results
            
        except Exception as e:
            logger.error(f"增强框架测试失败: {e}")
            return {'error': str(e), 'framework_type': 'Enhanced Cross-Stage'}
    
    def run_original_framework_test(self, num_tasks: int = 5, epochs_per_task: int = 3) -> Dict[str, Any]:
        """
        运行原始框架测试
        
        Args:
            num_tasks: 任务数量
            epochs_per_task: 每个任务的训练轮数
            
        Returns:
            Dict[str, Any]: 测试结果
        """
        logger.info("开始测试原始框架...")
        start_time = time.time()
        
        try:
            results = self.original_framework.run_continual_learning(
                data_path=self.data_path,
                use_cross_stage=False,  # 使用原始策略
                num_tasks=num_tasks,
                epochs_per_task=epochs_per_task
            )
            
            end_time = time.time()
            results['test_duration'] = end_time - start_time
            results['framework_type'] = 'Original'
            
            logger.info(f"原始框架测试完成，耗时: {end_time - start_time:.2f}秒")
            return results
            
        except Exception as e:
            logger.error(f"原始框架测试失败: {e}")
            return {'error': str(e), 'framework_type': 'Original'}
    
    def run_comparison_test(self, num_tasks: int = 5, epochs_per_task: int = 3) -> Dict[str, Any]:
        """
        运行对比测试
        
        Args:
            num_tasks: 任务数量
            epochs_per_task: 每个任务的训练轮数
            
        Returns:
            Dict[str, Any]: 对比测试结果
        """
        logger.info("开始跨阶段策略对比测试...")
        self.comparison_results['test_info']['start_time'] = datetime.now().isoformat()
        
        # 测试增强框架
        self.comparison_results['enhanced_results'] = self.run_enhanced_framework_test(
            num_tasks, epochs_per_task
        )
        
        # 测试原始框架
        self.comparison_results['original_results'] = self.run_original_framework_test(
            num_tasks, epochs_per_task
        )
        
        self.comparison_results['test_info']['end_time'] = datetime.now().isoformat()
        
        # 计算对比指标
        self.comparison_results['comparison_metrics'] = self._calculate_comparison_metrics()
        
        logger.info("对比测试完成")
        return self.comparison_results
    
    def _calculate_comparison_metrics(self) -> Dict[str, Any]:
        """
        计算对比指标
        
        Returns:
            Dict[str, Any]: 对比指标
        """
        enhanced = self.comparison_results['enhanced_results']
        original = self.comparison_results['original_results']
        
        if not enhanced or not original or 'error' in enhanced or 'error' in original:
            return {'error': '无法计算对比指标，测试结果不完整'}
        
        try:
            # 提取性能指标
            enhanced_perf = enhanced.get('performance_summary', {})
            original_perf = original.get('performance_summary', {})
            
            # 计算性能提升
            performance_comparison = {
                'accuracy_improvement': (
                    enhanced_perf.get('average_accuracy', 0) - 
                    original_perf.get('average_accuracy', 0)
                ),
                'f1_improvement': (
                    enhanced_perf.get('average_f1', 0) - 
                    original_perf.get('average_f1', 0)
                ),
                'precision_improvement': (
                    enhanced_perf.get('average_precision', 0) - 
                    original_perf.get('average_precision', 0)
                ),
                'recall_improvement': (
                    enhanced_perf.get('average_recall', 0) - 
                    original_perf.get('average_recall', 0)
                )
            }
            
            # 计算训练效率对比
            enhanced_training = enhanced.get('training_summary', {})
            original_training = original.get('training_summary', {})
            
            training_comparison = {
                'buffer_usage_ratio_enhanced': enhanced_training.get('buffer_usage_ratio', 0),
                'buffer_usage_ratio_original': original_training.get('buffer_usage_ratio', 0),
                'training_time_enhanced': enhanced.get('test_duration', 0),
                'training_time_original': original.get('test_duration', 0),
                'time_efficiency': (
                    original.get('test_duration', 1) / max(enhanced.get('test_duration', 1), 0.1)
                )
            }
            
            # 分析跨阶段效果
            cross_stage_analysis = enhanced.get('cross_stage_analysis', {})
            
            # 综合评估
            overall_assessment = self._assess_overall_improvement(
                performance_comparison, training_comparison, cross_stage_analysis
            )
            
            return {
                'performance_comparison': performance_comparison,
                'training_comparison': training_comparison,
                'cross_stage_analysis': cross_stage_analysis,
                'overall_assessment': overall_assessment
            }
            
        except Exception as e:
            logger.error(f"计算对比指标失败: {e}")
            return {'error': f'计算对比指标失败: {str(e)}'}
    
    def _assess_overall_improvement(self, performance_comp: Dict[str, float], 
                                  training_comp: Dict[str, float], 
                                  cross_stage_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """
        评估整体改进效果
        
        Args:
            performance_comp: 性能对比
            training_comp: 训练对比
            cross_stage_analysis: 跨阶段分析
            
        Returns:
            Dict[str, Any]: 整体评估结果
        """
        # 性能改进评分
        perf_score = 0
        if performance_comp['f1_improvement'] > 0.05:
            perf_score += 2
        elif performance_comp['f1_improvement'] > 0.02:
            perf_score += 1
        
        if performance_comp['accuracy_improvement'] > 0.05:
            perf_score += 2
        elif performance_comp['accuracy_improvement'] > 0.02:
            perf_score += 1
        
        # 训练效率评分
        efficiency_score = 0
        if training_comp['time_efficiency'] > 1.2:
            efficiency_score += 1
        elif training_comp['time_efficiency'] < 0.8:
            efficiency_score -= 1
        
        # 跨阶段效果评分
        cross_stage_score = 0
        benefits = cross_stage_analysis.get('cross_stage_benefits', {})
        if benefits.get('knowledge_transfer', False):
            cross_stage_score += 2
        if benefits.get('catastrophic_forgetting_mitigation', False):
            cross_stage_score += 2
        if benefits.get('overall_improvement', False):
            cross_stage_score += 1
        
        total_score = perf_score + efficiency_score + cross_stage_score
        
        # 生成评估结论
        if total_score >= 6:
            conclusion = "跨阶段策略显著优于原始方法"
            recommendation = "强烈推荐使用跨阶段策略"
        elif total_score >= 3:
            conclusion = "跨阶段策略有一定优势"
            recommendation = "建议使用跨阶段策略"
        elif total_score >= 0:
            conclusion = "跨阶段策略与原始方法相当"
            recommendation = "可以考虑使用跨阶段策略"
        else:
            conclusion = "跨阶段策略可能不如原始方法"
            recommendation = "需要进一步优化跨阶段策略"
        
        return {
            'performance_score': perf_score,
            'efficiency_score': efficiency_score,
            'cross_stage_score': cross_stage_score,
            'total_score': total_score,
            'conclusion': conclusion,
            'recommendation': recommendation,
            'key_improvements': self._identify_key_improvements(performance_comp, cross_stage_analysis)
        }
    
    def _identify_key_improvements(self, performance_comp: Dict[str, float], 
                                 cross_stage_analysis: Dict[str, Any]) -> List[str]:
        """
        识别关键改进点
        
        Args:
            performance_comp: 性能对比
            cross_stage_analysis: 跨阶段分析
            
        Returns:
            List[str]: 关键改进点列表
        """
        improvements = []
        
        if performance_comp['f1_improvement'] > 0.02:
            improvements.append(f"F1分数提升 {performance_comp['f1_improvement']:.3f}")
        
        if performance_comp['accuracy_improvement'] > 0.02:
            improvements.append(f"准确率提升 {performance_comp['accuracy_improvement']:.3f}")
        
        benefits = cross_stage_analysis.get('cross_stage_benefits', {})
        if benefits.get('knowledge_transfer', False):
            improvements.append("实现了有效的知识迁移")
        
        if benefits.get('catastrophic_forgetting_mitigation', False):
            improvements.append("缓解了灾难性遗忘问题")
        
        stability = cross_stage_analysis.get('performance_stability', {})
        if stability.get('f1_trend') == 'stable':
            improvements.append("性能更加稳定")
        
        return improvements
    
    def generate_comparison_report(self) -> str:
        """
        生成对比报告
        
        Returns:
            str: 报告内容
        """
        if not self.comparison_results['comparison_metrics']:
            return "对比测试尚未完成或失败"
        
        metrics = self.comparison_results['comparison_metrics']
        
        if 'error' in metrics:
            return f"生成报告失败: {metrics['error']}"
        
        # 构建报告
        report_lines = [
            "=" * 60,
            "跨阶段持续学习策略对比报告",
            "=" * 60,
            "",
            "## 测试概况",
            f"数据路径: {self.comparison_results['test_info']['data_path']}",
            f"开始时间: {self.comparison_results['test_info']['start_time']}",
            f"结束时间: {self.comparison_results['test_info']['end_time']}",
            "",
            "## 性能对比"
        ]
        
        perf_comp = metrics['performance_comparison']
        report_lines.extend([
            f"F1分数改进: {perf_comp['f1_improvement']:+.4f}",
            f"准确率改进: {perf_comp['accuracy_improvement']:+.4f}",
            f"精确率改进: {perf_comp['precision_improvement']:+.4f}",
            f"召回率改进: {perf_comp['recall_improvement']:+.4f}",
            ""
        ])
        
        # 训练效率对比
        train_comp = metrics['training_comparison']
        report_lines.extend([
            "## 训练效率对比",
            f"增强框架缓冲区使用率: {train_comp['buffer_usage_ratio_enhanced']:.3f}",
            f"原始框架缓冲区使用率: {train_comp['buffer_usage_ratio_original']:.3f}",
            f"训练时间效率比: {train_comp['time_efficiency']:.2f}",
            ""
        ])
        
        # 整体评估
        assessment = metrics['overall_assessment']
        report_lines.extend([
            "## 整体评估",
            f"结论: {assessment['conclusion']}",
            f"建议: {assessment['recommendation']}",
            f"总分: {assessment['total_score']}/10",
            "",
            "## 关键改进点"
        ])
        
        for improvement in assessment['key_improvements']:
            report_lines.append(f"- {improvement}")
        
        return "\n".join(report_lines)
    
    def save_comparison_results(self, output_path: str = None) -> str:
        """
        保存对比结果
        
        Args:
            output_path: 输出路径
            
        Returns:
            str: 保存的文件路径
        """
        if output_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = f"cross_stage_comparison_results_{timestamp}.json"
        
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(self.comparison_results, f, ensure_ascii=False, indent=2, default=str)
            
            logger.info(f"对比结果已保存到: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"保存对比结果失败: {e}")
            raise


def main():
    """
    主函数
    """
    try:
        # 检查数据文件
        data_path = "dataset/ASaIE/train_data.json"
        if not os.path.exists(data_path):
            logger.error(f"数据文件不存在: {data_path}")
            return
        
        # 加载配置
        config = Configargs()
        
        # 创建对比测试器
        tester = CrossStageComparisonTester(config, data_path)
        
        # 运行对比测试
        print("开始跨阶段策略对比测试...")
        results = tester.run_comparison_test(num_tasks=5, epochs_per_task=2)
        
        # 生成报告
        report = tester.generate_comparison_report()
        print("\n" + report)
        
        # 保存结果
        results_path = tester.save_comparison_results()
        
        print(f"\n=== 对比测试完成 ===")
        print(f"结果文件: {results_path}")
        
        # 显示关键结论
        if 'comparison_metrics' in results and 'overall_assessment' in results['comparison_metrics']:
            assessment = results['comparison_metrics']['overall_assessment']
            print(f"\n结论: {assessment['conclusion']}")
            print(f"建议: {assessment['recommendation']}")
        
    except Exception as e:
        logger.error(f"对比测试失败: {e}")
        raise


if __name__ == "__main__":
    main()