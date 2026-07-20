import torch
import numpy as np
from typing import Dict, List, Tuple, Any, Optional
import logging
from collections import defaultdict
import json
import os
from datetime import datetime

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MaterialREMetrics:
    """
    材料科学关系抽取评价指标计算类
    支持多种评价指标的计算，包括准确率、精确率、召回率、F1分数等
    """
    
    def __init__(self, rel2id: Dict[str, int], ignore_na_rel: bool = True):
        """
        初始化评价指标计算器
        
        Args:
            rel2id: 关系类型到ID的映射字典
            ignore_na_rel: 是否忽略NA关系（通常为负样本）
        """
        self.rel2id = rel2id
        self.id2rel = {v: k for k, v in rel2id.items()}
        self.ignore_na_rel = ignore_na_rel
        self.na_rel_id = rel2id.get('NA', -1) if ignore_na_rel else -1
        
        # 统计信息
        self.reset_stats()
        
        logger.info(f"评价指标计算器初始化完成，关系类型数: {len(rel2id)}")
    
    def reset_stats(self) -> None:
        """
        重置统计信息
        """
        self.total_predictions = 0
        self.correct_predictions = 0
        
        # 按关系类型统计
        self.relation_stats = defaultdict(lambda: {
            'tp': 0,  # True Positive
            'fp': 0,  # False Positive
            'fn': 0,  # False Negative
            'tn': 0   # True Negative
        })
        
        # 全局统计
        self.global_stats = {
            'tp': 0,
            'fp': 0,
            'fn': 0,
            'tn': 0
        }
        
        # 三元组级别统计
        self.triplet_stats = {
            'correct_triplets': 0,
            'predicted_triplets': 0,
            'gold_triplets': 0
        }
    
    def update_stats(self, predictions: torch.Tensor, targets: torch.Tensor, 
                    sentences: List[str] = None, tokens: List[List[str]] = None) -> None:
        """
        更新统计信息
        
        Args:
            predictions: 预测结果张量 [batch_size, num_rel, seq_len, seq_len]
            targets: 真实标签张量 [batch_size, num_rel, seq_len, seq_len]
            sentences: 原始句子列表（可选，用于详细分析）
            tokens: 分词结果列表（可选，用于详细分析）
        """
        try:
            batch_size = predictions.shape[0]
            
            for batch_idx in range(batch_size):
                pred_batch = predictions[batch_idx]  # [num_rel, seq_len, seq_len]
                target_batch = targets[batch_idx]    # [num_rel, seq_len, seq_len]
                
                # 提取三元组
                pred_triplets = self._extract_triplets(pred_batch)
                gold_triplets = self._extract_triplets(target_batch)
                
                # 更新三元组级别统计
                self._update_triplet_stats(pred_triplets, gold_triplets)
                
                # 更新关系级别统计
                self._update_relation_stats(pred_batch, target_batch)
                
                # 更新全局统计
                self._update_global_stats(pred_batch, target_batch)
            
            logger.debug(f"更新统计信息完成，批次大小: {batch_size}")
            
        except Exception as e:
            logger.error(f"更新统计信息时出错: {e}")
            raise
    
    def _extract_triplets(self, matrix: torch.Tensor) -> List[Tuple[int, int, int, int]]:
        """
        从关系矩阵中提取三元组
        
        Args:
            matrix: 关系矩阵 [num_rel, seq_len, seq_len]
            
        Returns:
            List[Tuple[int, int, int, int]]: 三元组列表 (sub_start, sub_end, obj_start, obj_end, rel_id)
        """
        triplets = []
        num_rel, seq_len, _ = matrix.shape
        
        for rel_id in range(num_rel):
            if rel_id == self.na_rel_id:
                continue
                
            rel_matrix = matrix[rel_id]  # [seq_len, seq_len]
            
            # 查找HB-TB标记（主体头-客体头）
            hb_tb_positions = torch.where(rel_matrix == 1)  # 假设1表示HB-TB
            
            for i in range(len(hb_tb_positions[0])):
                sub_start = hb_tb_positions[0][i].item()
                obj_start = hb_tb_positions[1][i].item()
                
                # 查找对应的HB-TE和HE-TE标记
                sub_end, obj_end = self._find_entity_ends(rel_matrix, sub_start, obj_start)
                
                if sub_end != -1 and obj_end != -1:
                    triplets.append((sub_start, sub_end, obj_start, obj_end, rel_id))
        
        return triplets
    
    def _find_entity_ends(self, rel_matrix: torch.Tensor, sub_start: int, obj_start: int) -> Tuple[int, int]:
        """
        查找实体的结束位置
        
        Args:
            rel_matrix: 关系矩阵
            sub_start: 主体起始位置
            obj_start: 客体起始位置
            
        Returns:
            Tuple[int, int]: 主体结束位置和客体结束位置
        """
        seq_len = rel_matrix.shape[0]
        sub_end = -1
        obj_end = -1
        
        # 查找HB-TE标记（主体头-客体尾）
        for j in range(obj_start, seq_len):
            if rel_matrix[sub_start][j] == 2:  # 假设2表示HB-TE
                obj_end = j
                break
        
        # 查找HE-TE标记（主体尾-客体尾）
        if obj_end != -1:
            for i in range(sub_start, seq_len):
                if rel_matrix[i][obj_end] == 3:  # 假设3表示HE-TE
                    sub_end = i
                    break
        
        return sub_end, obj_end
    
    def _update_triplet_stats(self, pred_triplets: List[Tuple], gold_triplets: List[Tuple]) -> None:
        """
        更新三元组级别统计
        
        Args:
            pred_triplets: 预测的三元组列表
            gold_triplets: 真实的三元组列表
        """
        pred_set = set(pred_triplets)
        gold_set = set(gold_triplets)
        
        correct_triplets = len(pred_set & gold_set)
        
        self.triplet_stats['correct_triplets'] += correct_triplets
        self.triplet_stats['predicted_triplets'] += len(pred_triplets)
        self.triplet_stats['gold_triplets'] += len(gold_triplets)
    
    def _update_relation_stats(self, pred_matrix: torch.Tensor, target_matrix: torch.Tensor) -> None:
        """
        更新关系级别统计
        
        Args:
            pred_matrix: 预测矩阵
            target_matrix: 真实标签矩阵
        """
        num_rel = pred_matrix.shape[0]
        
        for rel_id in range(num_rel):
            if rel_id == self.na_rel_id:
                continue
                
            pred_rel = (pred_matrix[rel_id] > 0).float()
            target_rel = (target_matrix[rel_id] > 0).float()
            
            tp = torch.sum(pred_rel * target_rel).item()
            fp = torch.sum(pred_rel * (1 - target_rel)).item()
            fn = torch.sum((1 - pred_rel) * target_rel).item()
            tn = torch.sum((1 - pred_rel) * (1 - target_rel)).item()
            
            self.relation_stats[rel_id]['tp'] += tp
            self.relation_stats[rel_id]['fp'] += fp
            self.relation_stats[rel_id]['fn'] += fn
            self.relation_stats[rel_id]['tn'] += tn
    
    def _update_global_stats(self, pred_matrix: torch.Tensor, target_matrix: torch.Tensor) -> None:
        """
        更新全局统计
        
        Args:
            pred_matrix: 预测矩阵
            target_matrix: 真实标签矩阵
        """
        # 将所有关系的预测结果合并
        pred_flat = (pred_matrix > 0).float().view(-1)
        target_flat = (target_matrix > 0).float().view(-1)
        
        tp = torch.sum(pred_flat * target_flat).item()
        fp = torch.sum(pred_flat * (1 - target_flat)).item()
        fn = torch.sum((1 - pred_flat) * target_flat).item()
        tn = torch.sum((1 - pred_flat) * (1 - target_flat)).item()
        
        self.global_stats['tp'] += tp
        self.global_stats['fp'] += fp
        self.global_stats['fn'] += fn
        self.global_stats['tn'] += tn
    
    def calculate_metrics(self) -> Dict[str, Any]:
        """
        计算各种评价指标
        
        Returns:
            Dict[str, Any]: 包含各种指标的字典
        """
        try:
            metrics = {}
            
            # 三元组级别指标
            triplet_precision = self._safe_divide(
                self.triplet_stats['correct_triplets'],
                self.triplet_stats['predicted_triplets']
            )
            triplet_recall = self._safe_divide(
                self.triplet_stats['correct_triplets'],
                self.triplet_stats['gold_triplets']
            )
            triplet_f1 = self._safe_divide(
                2 * triplet_precision * triplet_recall,
                triplet_precision + triplet_recall
            )
            
            metrics['triplet'] = {
                'precision': triplet_precision,
                'recall': triplet_recall,
                'f1': triplet_f1,
                'correct': self.triplet_stats['correct_triplets'],
                'predicted': self.triplet_stats['predicted_triplets'],
                'gold': self.triplet_stats['gold_triplets']
            }
            
            # 全局指标
            global_precision = self._safe_divide(
                self.global_stats['tp'],
                self.global_stats['tp'] + self.global_stats['fp']
            )
            global_recall = self._safe_divide(
                self.global_stats['tp'],
                self.global_stats['tp'] + self.global_stats['fn']
            )
            global_f1 = self._safe_divide(
                2 * global_precision * global_recall,
                global_precision + global_recall
            )
            global_accuracy = self._safe_divide(
                self.global_stats['tp'] + self.global_stats['tn'],
                sum(self.global_stats.values())
            )
            
            metrics['global'] = {
                'precision': global_precision,
                'recall': global_recall,
                'f1': global_f1,
                'accuracy': global_accuracy
            }
            
            # 按关系类型的指标
            relation_metrics = {}
            macro_precision_sum = 0
            macro_recall_sum = 0
            macro_f1_sum = 0
            valid_relations = 0
            
            for rel_id, stats in self.relation_stats.items():
                if rel_id == self.na_rel_id:
                    continue
                    
                precision = self._safe_divide(stats['tp'], stats['tp'] + stats['fp'])
                recall = self._safe_divide(stats['tp'], stats['tp'] + stats['fn'])
                f1 = self._safe_divide(2 * precision * recall, precision + recall)
                accuracy = self._safe_divide(
                    stats['tp'] + stats['tn'],
                    sum(stats.values())
                )
                
                rel_name = self.id2rel.get(rel_id, f"rel_{rel_id}")
                relation_metrics[rel_name] = {
                    'precision': precision,
                    'recall': recall,
                    'f1': f1,
                    'accuracy': accuracy,
                    'support': stats['tp'] + stats['fn']  # 真实正样本数
                }
                
                # 累加用于计算宏平均
                if stats['tp'] + stats['fn'] > 0:  # 只考虑有正样本的关系
                    macro_precision_sum += precision
                    macro_recall_sum += recall
                    macro_f1_sum += f1
                    valid_relations += 1
            
            metrics['relations'] = relation_metrics
            
            # 宏平均指标
            if valid_relations > 0:
                metrics['macro'] = {
                    'precision': macro_precision_sum / valid_relations,
                    'recall': macro_recall_sum / valid_relations,
                    'f1': macro_f1_sum / valid_relations
                }
            else:
                metrics['macro'] = {
                    'precision': 0.0,
                    'recall': 0.0,
                    'f1': 0.0
                }
            
            logger.info("评价指标计算完成")
            return metrics
            
        except Exception as e:
            logger.error(f"计算评价指标时出错: {e}")
            raise
    
    def _safe_divide(self, numerator: float, denominator: float) -> float:
        """
        安全除法，避免除零错误
        
        Args:
            numerator: 分子
            denominator: 分母
            
        Returns:
            float: 除法结果，分母为0时返回0.0
        """
        return numerator / denominator if denominator > 0 else 0.0
    
    def print_metrics(self, metrics: Dict[str, Any] = None) -> None:
        """
        打印评价指标
        
        Args:
            metrics: 指标字典，如果为None则重新计算
        """
        if metrics is None:
            metrics = self.calculate_metrics()
        
        print("\n" + "="*60)
        print("材料科学关系抽取评价结果")
        print("="*60)
        
        # 三元组级别指标
        triplet = metrics['triplet']
        print(f"\n【三元组级别指标】")
        print(f"精确率 (Precision): {triplet['precision']:.4f}")
        print(f"召回率 (Recall):    {triplet['recall']:.4f}")
        print(f"F1分数 (F1-Score):  {triplet['f1']:.4f}")
        print(f"正确预测: {triplet['correct']}, 总预测: {triplet['predicted']}, 真实总数: {triplet['gold']}")
        
        # 全局指标
        global_metrics = metrics['global']
        print(f"\n【全局指标】")
        print(f"准确率 (Accuracy):  {global_metrics['accuracy']:.4f}")
        print(f"精确率 (Precision): {global_metrics['precision']:.4f}")
        print(f"召回率 (Recall):    {global_metrics['recall']:.4f}")
        print(f"F1分数 (F1-Score):  {global_metrics['f1']:.4f}")
        
        # 宏平均指标
        macro = metrics['macro']
        print(f"\n【宏平均指标】")
        print(f"宏平均精确率: {macro['precision']:.4f}")
        print(f"宏平均召回率: {macro['recall']:.4f}")
        print(f"宏平均F1分数: {macro['f1']:.4f}")
        
        # 按关系类型的详细指标
        print(f"\n【各关系类型详细指标】")
        print(f"{'关系类型':<20} {'精确率':<10} {'召回率':<10} {'F1分数':<10} {'支持数':<8}")
        print("-" * 60)
        
        for rel_name, rel_metrics in metrics['relations'].items():
            print(f"{rel_name:<20} {rel_metrics['precision']:<10.4f} {rel_metrics['recall']:<10.4f} "
                  f"{rel_metrics['f1']:<10.4f} {rel_metrics['support']:<8}")
        
        print("="*60)
    
    def save_metrics(self, metrics: Dict[str, Any], save_path: str) -> None:
        """
        保存评价指标到文件
        
        Args:
            metrics: 指标字典
            save_path: 保存路径
        """
        try:
            # 添加时间戳和元信息
            output_data = {
                'timestamp': datetime.now().isoformat(),
                'total_relations': len(self.rel2id),
                'ignore_na_relation': self.ignore_na_rel,
                'metrics': metrics
            }
            
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            
            with open(save_path, 'w', encoding='utf-8') as f:
                json.dump(output_data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"评价指标已保存至: {save_path}")
            
        except Exception as e:
            logger.error(f"保存评价指标时出错: {e}")
            raise
    
    def get_best_threshold(self, predictions: torch.Tensor, targets: torch.Tensor, 
                          thresholds: List[float] = None) -> Tuple[float, Dict[str, float]]:
        """
        寻找最佳阈值
        
        Args:
            predictions: 预测概率张量
            targets: 真实标签张量
            thresholds: 候选阈值列表
            
        Returns:
            Tuple[float, Dict[str, float]]: 最佳阈值和对应的指标
        """
        if thresholds is None:
            thresholds = [i * 0.05 for i in range(1, 20)]  # 0.05 到 0.95
        
        best_threshold = 0.5
        best_f1 = 0.0
        best_metrics = {}
        
        for threshold in thresholds:
            # 临时重置统计
            original_stats = {
                'relation_stats': dict(self.relation_stats),
                'global_stats': dict(self.global_stats),
                'triplet_stats': dict(self.triplet_stats)
            }
            
            self.reset_stats()
            
            # 使用当前阈值进行预测
            binary_predictions = (predictions > threshold).float()
            self.update_stats(binary_predictions, targets)
            
            # 计算指标
            metrics = self.calculate_metrics()
            current_f1 = metrics['triplet']['f1']
            
            if current_f1 > best_f1:
                best_f1 = current_f1
                best_threshold = threshold
                best_metrics = metrics
            
            # 恢复原始统计
            self.relation_stats = original_stats['relation_stats']
            self.global_stats = original_stats['global_stats']
            self.triplet_stats = original_stats['triplet_stats']
        
        logger.info(f"最佳阈值: {best_threshold}, 对应F1分数: {best_f1:.4f}")
        return best_threshold, best_metrics


def test_metrics():
    """
    测试评价指标计算功能
    """
    print("测试材料科学关系抽取评价指标计算...")
    
    # 创建测试数据
    rel2id = {
        'NA': 0,
        '成分-性能': 1,
        '工艺-性能': 2,
        '成分-工艺': 3
    }
    
    # 初始化评价器
    metrics_calculator = MaterialREMetrics(rel2id)
    
    # 创建模拟数据
    batch_size, num_rel, seq_len = 2, 4, 10
    
    # 模拟预测结果
    predictions = torch.zeros(batch_size, num_rel, seq_len, seq_len)
    predictions[0, 1, 2, 5] = 1  # HB-TB
    predictions[0, 1, 2, 7] = 2  # HB-TE
    predictions[0, 1, 4, 7] = 3  # HE-TE
    
    # 模拟真实标签
    targets = torch.zeros(batch_size, num_rel, seq_len, seq_len)
    targets[0, 1, 2, 5] = 1
    targets[0, 1, 2, 7] = 2
    targets[0, 1, 4, 7] = 3
    
    # 更新统计信息
    metrics_calculator.update_stats(predictions, targets)
    
    # 计算并打印指标
    metrics = metrics_calculator.calculate_metrics()
    metrics_calculator.print_metrics(metrics)
    
    # 保存指标
    metrics_calculator.save_metrics(metrics, "test_metrics.json")
    
    print("\n测试完成！")


if __name__ == "__main__":
    test_metrics()