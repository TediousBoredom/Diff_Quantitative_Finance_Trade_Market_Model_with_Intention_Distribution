import numpy as np
import networkx as nx
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass


@dataclass
class CausalEdge:
    """因果边"""
    source: str
    target: str
    strength: float
    lag: int
    direction: str


class CausalGraphBuilder:
    """因果图构建器"""
    
    def __init__(self):
        self.graph = nx.DiGraph()
        self.edges: List[CausalEdge] = []
    
    def add_node(self, node_id: str, modality: str, feature_name: str):
        """添加节点"""
        self.graph.add_node(node_id, modality=modality, feature=feature_name)
    
    def add_edge(self, source: str, target: str, strength: float, lag: int = 0):
        """添加因果边"""
        self.graph.add_edge(source, target, weight=strength, lag=lag)
        self.edges.append(CausalEdge(source, target, strength, lag, 'forward'))
    
    def build_temporal_causal_graph(self) -> nx.DiGraph:
        """构建时间因果图"""
        # 金融模态节点
        finance_nodes = ['price', 'returns', 'volatility', 'liquidity']
        for node in finance_nodes:
            self.add_node(f'finance_{node}', 'finance', node)
        
        # 交易模态节点
        trading_nodes = ['order_flow', 'volume', 'bid_ask_spread', 'rsi', 'macd']
        for node in trading_nodes:
            self.add_node(f'trading_{node}', 'trading', node)
        
        # 企业模态节点
        corporate_nodes = ['roe', 'debt_to_equity', 'current_ratio', 'industry_growth']
        for node in corporate_nodes:
            self.add_node(f'corporate_{node}', 'corporate', node)
        
        # 金融模态内部因果关系
        self.add_edge('finance_returns', 'finance_volatility', 0.8, lag=1)
        self.add_edge('finance_volatility', 'finance_liquidity', -0.6, lag=1)
        self.add_edge('finance_price', 'finance_returns', 1.0, lag=1)
        
        # 交易模态内部因果关系
        self.add_edge('trading_order_flow', 'trading_volume', 0.7, lag=0)
        self.add_edge('trading_volume', 'trading_bid_ask_spread', -0.5, lag=1)
        self.add_edge('trading_rsi', 'trading_macd', 0.6, lag=1)
        
        # 企业模态内部因果关系
        self.add_edge('corporate_roe', 'corporate_debt_to_equity', -0.4, lag=1)
        self.add_edge('corporate_industry_growth', 'corporate_roe', 0.5, lag=2)
        
        # 跨模态因果关系
        self.add_edge('trading_volume', 'finance_price', 0.8, lag=1)
        self.add_edge('trading_order_flow', 'finance_returns', 0.7, lag=0)
        self.add_edge('finance_volatility', 'trading_bid_ask_spread', 0.6, lag=1)
        self.add_edge('corporate_roe', 'finance_price', 0.5, lag=5)
        self.add_edge('corporate_industry_growth', 'trading_volume', 0.4, lag=3)
        
        return self.graph
    
    def get_causal_parents(self, node: str) -> List[str]:
        """获取节点的因果父节点"""
        return list(self.graph.predecessors(node))
    
    def get_causal_children(self, node: str) -> List[str]:
        """获取节点的因果子节点"""
        return list(self.graph.successors(node))
    
    def get_causal_path(self, source: str, target: str) -> Optional[List[str]]:
        """获取两个节点之间的因果路径"""
        try:
            return nx.shortest_path(self.graph, source, target)
        except nx.NetworkXNoPath:
            return None
    
    def compute_causal_strength(self, source: str, target: str) -> float:
        """计算两个节点之间的因果强度"""
        if self.graph.has_edge(source, target):
            return self.graph[source][target]['weight']
        
        # 计算间接因果强度
        paths = list(nx.all_simple_paths(self.graph, source, target))
        if not paths:
            return 0.0
        
        max_strength = 0.0
        for path in paths:
            strength = 1.0
            for i in range(len(path) - 1):
                if self.graph.has_edge(path[i], path[i+1]):
                    strength *= abs(self.graph[path[i]][path[i+1]]['weight'])
            max_strength = max(max_strength, strength)
        
        return max_strength
    
    def detect_feedback_loops(self) -> List[List[str]]:
        """检测反馈循环"""
        try:
            cycles = list(nx.simple_cycles(self.graph))
            return cycles
        except:
            return []
    
    def get_topological_order(self) -> List[str]:
        """获取拓扑排序"""
        try:
            return list(nx.topological_sort(self.graph))
        except nx.NetworkXError:
            return list(self.graph.nodes())
    
    def visualize_graph(self, save_path: Optional[str] = None):
        """可视化因果图"""
        try:
            import matplotlib.pyplot as plt
            
            pos = nx.spring_layout(self.graph, k=2, iterations=50)
            
            plt.figure(figsize=(14, 10))
            nx.draw_networkx_nodes(self.graph, pos, node_color='lightblue', node_size=1000)
            nx.draw_networkx_labels(self.graph, pos, font_size=8)
            nx.draw_networkx_edges(self.graph, pos, edge_color='gray', arrows=True, arrowsize=20)
            
            edge_labels = {(u, v): f"{d['weight']:.2f}" for u, v, d in self.graph.edges(data=True)}
            nx.draw_networkx_edge_labels(self.graph, pos, edge_labels, font_size=7)
            
            plt.title('Temporal Causal Graph')
            plt.axis('off')
            
            if save_path:
                plt.savefig(save_path, dpi=300, bbox_inches='tight')
            plt.show()
        except ImportError:
            print("Matplotlib not available for visualization")
