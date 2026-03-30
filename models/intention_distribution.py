import torch
import torch.nn as nn
import numpy as np
from typing import Dict, Optional
from scipy.stats import norm


class IntentionDistribution(nn.Module):
    """目的性分布层 - 8种交易目的的分布建模"""
    
    def __init__(self, input_dim: int, hidden_dim: int = 128):
        super().__init__()
        self.input_dim = input_dim
        self.hidden_dim = hidden_dim
        
        # 8种交易目的的分布参数生成器
        self.intention_generators = nn.ModuleDict({
            'profit': self._create_distribution_generator(),
            'hft_doubling': self._create_distribution_generator(),
            'bottom_fishing': self._create_distribution_generator(),
            'short_selling': self._create_distribution_generator(),
            'trend_following': self._create_distribution_generator(),
            'hedging': self._create_distribution_generator(),
            'momentum': self._create_distribution_generator(),
            'take_profit': self._create_distribution_generator()
        })
    
    def _create_distribution_generator(self) -> nn.Sequential:
        """创建分布参数生成器"""
        return nn.Sequential(
            nn.Linear(self.input_dim, self.hidden_dim),
            nn.ReLU(),
            nn.Linear(self.hidden_dim, self.hidden_dim),
            nn.ReLU(),
            nn.Linear(self.hidden_dim, 2)  # 均值和标准差
        )
    
    def forward(self, x: torch.Tensor) -> Dict[str, torch.Tensor]:
        """前向传播 - 生成所有目的性分布"""
        distributions = {}
        
        for intention_name, generator in self.intention_generators.items():
            params = generator(x)
            mean = params[..., 0]
            log_std = params[..., 1]
            std = torch.exp(log_std)
            
            distributions[intention_name] = {
                'mean': mean,
                'std': std,
                'params': params
            }
        
        return distributions
    
    def sample_from_intention(self, intention_name: str, x: torch.Tensor, num_samples: int = 1) -> torch.Tensor:
        """从特定目的性分布采样"""
        distributions = self.forward(x)
        
        if intention_name not in distributions:
            raise ValueError(f"Unknown intention: {intention_name}")
        
        dist = distributions[intention_name]
        mean = dist['mean']
        std = dist['std']
        
        # 重参数化技巧采样
        samples = []
        for _ in range(num_samples):
            epsilon = torch.randn_like(mean)
            sample = mean + std * epsilon
            samples.append(sample)
        
        return torch.stack(samples, dim=1)
    
    def compute_intention_probability(self, x: torch.Tensor, action: torch.Tensor, intention_name: str) -> torch.Tensor:
        """计算给定行动在特定目的性分布下的概率"""
        distributions = self.forward(x)
        dist = distributions[intention_name]
        
        mean = dist['mean']
        std = dist['std']
        
        # 高斯分布的概率密度
        log_prob = -0.5 * ((action - mean) / std) ** 2 - torch.log(std) - 0.5 * np.log(2 * np.pi)
        return torch.exp(log_prob)
    
    def get_profit_distribution(self, x: torch.Tensor) -> Dict:
        """盈利分布 - 最大化收益"""
        distributions = self.forward(x)
        return distributions['profit']
    
    def get_hft_doubling_distribution(self, x: torch.Tensor) -> Dict:
        """高频翻倍分布 - 快速交易，追求倍数收益"""
        distributions = self.forward(x)
        return distributions['hft_doubling']
    
    def get_bottom_fishing_distribution(self, x: torch.Tensor) -> Dict:
        """抄底分布 - 在低点买入"""
        distributions = self.forward(x)
        return distributions['bottom_fishing']
    
    def get_short_selling_distribution(self, x: torch.Tensor) -> Dict:
        """做空分布 - 在高点卖出"""
        distributions = self.forward(x)
        return distributions['short_selling']
    
    def get_trend_following_distribution(self, x: torch.Tensor) -> Dict:
        """趋势跟踪分布 - 跟随市场趋势"""
        distributions = self.forward(x)
        return distributions['trend_following']
    
    def get_hedging_distribution(self, x: torch.Tensor) -> Dict:
        """对冲分布 - 风险对冲"""
        distributions = self.forward(x)
        return distributions['hedging']
    
    def get_momentum_distribution(self, x: torch.Tensor) -> Dict:
        """动量分布 - 动量交易"""
        distributions = self.forward(x)
        return distributions['momentum']
    
    def get_take_profit_distribution(self, x: torch.Tensor) -> Dict:
        """止盈分布 - 获利了结"""
        distributions = self.forward(x)
        return distributions['take_profit']
    
    def compute_intention_entropy(self, x: torch.Tensor) -> torch.Tensor:
        """计算目的性分布的熵"""
        distributions = self.forward(x)
        
        total_entropy = 0.0
        for intention_name, dist in distributions.items():
            std = dist['std']
            entropy = 0.5 * torch.log(2 * np.pi * np.e * std ** 2)
            total_entropy += entropy
        
        return total_entropy / len(distributions)
    
    def compute_intention_divergence(self, x1: torch.Tensor, x2: torch.Tensor) -> Dict[str, torch.Tensor]:
        """计算两个状态间的目的性分布KL散度"""
        dist1 = self.forward(x1)
        dist2 = self.forward(x2)
        
        divergences = {}
        for intention_name in dist1.keys():
            mean1 = dist1[intention_name]['mean']
            std1 = dist1[intention_name]['std']
            mean2 = dist2[intention_name]['mean']
            std2 = dist2[intention_name]['std']
            
            # KL散度
            kl = torch.log(std2 / std1) + (std1 ** 2 + (mean1 - mean2) ** 2) / (2 * std2 ** 2) - 0.5
            divergences[intention_name] = kl
        
        return divergences
