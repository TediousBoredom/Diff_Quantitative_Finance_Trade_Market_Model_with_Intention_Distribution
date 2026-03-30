import torch
import torch.nn as nn
import numpy as np
from typing import Tuple, Optional


class DiffusionModel(nn.Module):
    """扩散模型核心"""
    
    def __init__(self, input_dim: int, hidden_dim: int = 128, num_steps: int = 1000, device: str = 'cpu'):
        super().__init__()
        self.input_dim = input_dim
        self.hidden_dim = hidden_dim
        self.num_steps = num_steps
        self.device = device
        
        # 线性调度
        self.betas = torch.linspace(0.0001, 0.02, num_steps).to(device)
        self.alphas = 1.0 - self.betas
        self.alphas_cumprod = torch.cumprod(self.alphas, dim=0)
        self.alphas_cumprod_prev = torch.cat([torch.ones(1).to(device), self.alphas_cumprod[:-1]])
        
        # 前向扩散系数
        self.sqrt_alphas_cumprod = torch.sqrt(self.alphas_cumprod)
        self.sqrt_one_minus_alphas_cumprod = torch.sqrt(1.0 - self.alphas_cumprod)
        
        # 去噪网络
        self.denoise_net = nn.Sequential(
            nn.Linear(input_dim + 1, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, input_dim)
        )
    
    def forward_diffusion(self, x0: torch.Tensor, t: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        """前向扩散过程"""
        noise = torch.randn_like(x0)
        sqrt_alpha = self.sqrt_alphas_cumprod[t].view(-1, 1)
        sqrt_one_minus_alpha = self.sqrt_one_minus_alphas_cumprod[t].view(-1, 1)
        
        xt = sqrt_alpha * x0 + sqrt_one_minus_alpha * noise
        return xt, noise
    
    def reverse_diffusion(self, xt: torch.Tensor, t: torch.Tensor, condition: Optional[torch.Tensor] = None) -> torch.Tensor:
        """反向去噪过程"""
        t_embed = t.float().view(-1, 1) / self.num_steps
        
        if condition is not None:
            model_input = torch.cat([xt, t_embed], dim=1)
        else:
            model_input = torch.cat([xt, t_embed], dim=1)
        
        predicted_noise = self.denoise_net(model_input)
        return predicted_noise
    
    def sample(self, batch_size: int, condition: Optional[torch.Tensor] = None) -> torch.Tensor:
        """从模型采样"""
        xt = torch.randn(batch_size, self.input_dim).to(self.device)
        
        for t in reversed(range(self.num_steps)):
            t_tensor = torch.full((batch_size,), t, dtype=torch.long).to(self.device)
            
            predicted_noise = self.reverse_diffusion(xt, t_tensor, condition)
            
            alpha = self.alphas[t]
            alpha_cumprod = self.alphas_cumprod[t]
            alpha_cumprod_prev = self.alphas_cumprod_prev[t]
            
            beta = self.betas[t]
            variance = (1 - alpha_cumprod_prev) / (1 - alpha_cumprod) * beta
            
            if t > 0:
                noise = torch.randn_like(xt)
            else:
                noise = torch.zeros_like(xt)
            
            xt = (1 / torch.sqrt(alpha)) * (xt - (beta / torch.sqrt(1 - alpha_cumprod)) * predicted_noise) + torch.sqrt(variance) * noise
        
        return xt
    
    def conditional_sample(self, condition: torch.Tensor, num_samples: int = 1) -> torch.Tensor:
        """条件采样"""
        return self.sample(num_samples, condition)
    
    def compute_loss(self, x0: torch.Tensor, t: torch.Tensor) -> torch.Tensor:
        """计算损失函数"""
        xt, noise = self.forward_diffusion(x0, t)
        predicted_noise = self.reverse_diffusion(xt, t)
        loss = nn.MSELoss()(predicted_noise, noise)
        return loss
    
    def train_step(self, x0: torch.Tensor, optimizer: torch.optim.Optimizer) -> float:
        """训练步骤"""
        batch_size = x0.shape[0]
        t = torch.randint(0, self.num_steps, (batch_size,)).to(self.device)
        
        loss = self.compute_loss(x0, t)
        
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        return loss.item()
