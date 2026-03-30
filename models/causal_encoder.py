import torch
import torch.nn as nn
import numpy as np
from typing import Dict, List, Optional


class CausalEncoder(nn.Module):
    """因果编码器"""
    
    def __init__(self, input_dim: int, hidden_dim: int = 128, num_modalities: int = 3):
        super().__init__()
        self.input_dim = input_dim
        self.hidden_dim = hidden_dim
        self.num_modalities = num_modalities
        
        # 模态特定的编码器
        self.modality_encoders = nn.ModuleList([
            nn.Sequential(
                nn.Linear(input_dim // num_modalities, hidden_dim),
                nn.ReLU(),
                nn.Linear(hidden_dim, hidden_dim)
            )
            for _ in range(num_modalities)
        ])
        
        # 因果关系编码器
        self.causal_encoder = nn.Sequential(
            nn.Linear(hidden_dim * num_modalities, hidden_dim * 2),
            nn.ReLU(),
            nn.Linear(hidden_dim * 2, hidden_dim)
        )
        
        # 时间编码器
        self.temporal_encoder = nn.Sequential(
            nn.Linear(1, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim)
        )
    
    def encode_modalities(self, x: torch.Tensor) -> List[torch.Tensor]:
        """编码各个模态"""
        modality_dim = x.shape[-1] // self.num_modalities
        encoded = []
        
        for i, encoder in enumerate(self.modality_encoders):
            start_idx = i * modality_dim
            end_idx = (i + 1) * modality_dim
            modality_features = x[..., start_idx:end_idx]
            encoded.append(encoder(modality_features))
        
        return encoded
    
    def encode_causal_structure(self, encoded_modalities: List[torch.Tensor]) -> torch.Tensor:
        """编码因果结构"""
        concatenated = torch.cat(encoded_modalities, dim=-1)
        causal_encoding = self.causal_encoder(concatenated)
        return causal_encoding
    
    def encode_temporal_context(self, t: torch.Tensor) -> torch.Tensor:
        """编码时间上下文"""
        t_normalized = t.float().unsqueeze(-1) / 1000.0
        temporal_encoding = self.temporal_encoder(t_normalized)
        return temporal_encoding
    
    def forward(self, x: torch.Tensor, t: Optional[torch.Tensor] = None) -> torch.Tensor:
        """前向传播"""
        encoded_modalities = self.encode_modalities(x)
        causal_encoding = self.encode_causal_structure(encoded_modalities)
        
        if t is not None:
            temporal_encoding = self.encode_temporal_context(t)
            combined = causal_encoding + temporal_encoding
        else:
            combined = causal_encoding
        
        return combined
    
    def compute_causal_attention(self, x: torch.Tensor, causal_graph: Dict) -> torch.Tensor:
        """计算因果注意力"""
        encoded_modalities = self.encode_modalities(x)
        batch_size = x.shape[0]
        
        # 基于因果图的注意力权重
        attention_weights = torch.ones(batch_size, self.num_modalities) / self.num_modalities
        
        # 根据因果强度调整权重
        for i, modality_encoding in enumerate(encoded_modalities):
            modality_importance = torch.norm(modality_encoding, dim=-1)
            attention_weights[:, i] = modality_importance / (torch.sum(modality_importance) + 1e-8)
        
        return attention_weights
    
    def extract_causal_features(self, x: torch.Tensor) -> Dict[str, torch.Tensor]:
        """提取因果特征"""
        encoded_modalities = self.encode_modalities(x)
        
        return {
            'finance_features': encoded_modalities[0],
            'trading_features': encoded_modalities[1],
            'corporate_features': encoded_modalities[2],
            'combined_causal': self.encode_causal_structure(encoded_modalities)
        }
