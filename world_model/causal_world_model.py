import numpy as np
import torch
from typing import Dict, List, Optional, Tuple
from data.causal_graph import CausalGraphBuilder
from models.diffusion_model import DiffusionModel
from models.causal_encoder import CausalEncoder
from models.intention_distribution import IntentionDistribution


class CausalWorldModel:
    """因果世界模型"""
    
    def __init__(self, input_dim: int = 20, hidden_dim: int = 128, device: str = 'cpu'):
        self.input_dim = input_dim
        self.hidden_dim = hidden_dim
        self.device = device
        
        self.causal_graph = CausalGraphBuilder()
        self.causal_graph.build_temporal_causal_graph()
        
        self.diffusion_model = DiffusionModel(input_dim, hidden_dim, device=device)
        self.causal_encoder = CausalEncoder(input_dim, hidden_dim)
        self.intention_distribution = IntentionDistribution(hidden_dim)
        
        self.state_history = []
        self.action_history = []
    
    def encode_state(self, state: np.ndarray, t: Optional[torch.Tensor] = None) -> torch.Tensor:
        """编码状态"""
        state_tensor = torch.from_numpy(state).float().to(self.device)
        if len(state_tensor.shape) == 1:
            state_tensor = state_tensor.unsqueeze(0)
        
        encoded = self.causal_encoder(state_tensor, t)
        return encoded
    
    def get_intention_distributions(self, state: np.ndarray) -> Dict:
        """获取目的性分布"""
        encoded_state = self.encode_state(state)
        distributions = self.intention_distribution(encoded_state)
        return distributions
    
    def sample_from_intention(self, state: np.ndarray, intention: str, num_samples: int = 1) -> np.ndarray:
        """从特定目的性分布采样"""
        state_tensor = torch.from_numpy(state).float().to(self.device)
        if len(state_tensor.shape) == 1:
            state_tensor = state_tensor.unsqueeze(0)
        
        samples = self.intention_distribution.sample_from_intention(intention, state_tensor, num_samples)
        return samples.detach().cpu().numpy()
    
    def predict_next_state(self, current_state: np.ndarray, action: np.ndarray) -> np.ndarray:
        """预测下一个状态"""
        state_tensor = torch.from_numpy(current_state).float().to(self.device)
        action_tensor = torch.from_numpy(action).float().to(self.device)
        
        if len(state_tensor.shape) == 1:
            state_tensor = state_tensor.unsqueeze(0)
        if len(action_tensor.shape) == 1:
            action_tensor = action_tensor.unsqueeze(0)
        
        combined = torch.cat([state_tensor, action_tensor], dim=-1)
        next_state = self.diffusion_model.sample(1)
        
        return next_state.detach().cpu().numpy()
    
    def compute_causal_effect(self, source_node: str, target_node: str) -> float:
        """计算因果效应"""
        return self.causal_graph.compute_causal_strength(source_node, target_node)
    
    def get_causal_path(self, source: str, target: str) -> Optional[List[str]]:
        """获取因果路径"""
        return self.causal_graph.get_causal_path(source, target)
    
    def detect_feedback_loops(self) -> List[List[str]]:
        """检测反馈循环"""
        return self.causal_graph.detect_feedback_loops()
    
    def record_state_action(self, state: np.ndarray, action: np.ndarray):
        """记录状态和行动"""
        self.state_history.append(state)
        self.action_history.append(action)
    
    def get_state_action_trajectory(self) -> Tuple[List[np.ndarray], List[np.ndarray]]:
        """获取状态-行动轨迹"""
        return self.state_history, self.action_history
    
    def explain_prediction(self, state: np.ndarray) -> Dict:
        """解释预测"""
        encoded_state = self.encode_state(state)
        causal_features = self.causal_encoder.extract_causal_features(encoded_state)
        
        return {
            'finance_contribution': float(torch.norm(causal_features['finance_features'])),
            'trading_contribution': float(torch.norm(causal_features['trading_features'])),
            'corporate_contribution': float(torch.norm(causal_features['corporate_features'])),
            'causal_strength': float(torch.norm(causal_features['combined_causal']))
        }
