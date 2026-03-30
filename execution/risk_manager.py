import numpy as np
from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class RiskMetrics:
    """风险指标"""
    var_95: float
    cvar_95: float
    sharpe_ratio: float
    max_drawdown: float
    volatility: float


class RiskManager:
    """风险管理器"""
    
    def __init__(self, max_position_size: float = 0.1, max_daily_loss: float = 0.02):
        self.max_position_size = max_position_size
        self.max_daily_loss = max_daily_loss
        self.daily_pnl = 0.0
        self.positions = {}
    
    def calculate_var(self, returns: np.ndarray, confidence: float = 0.95) -> float:
        """计算风险价值"""
        return np.percentile(returns, (1 - confidence) * 100)
    
    def calculate_cvar(self, returns: np.ndarray, confidence: float = 0.95) -> float:
        """计算条件风险价值"""
        var = self.calculate_var(returns, confidence)
        return np.mean(returns[returns <= var])
    
    def calculate_sharpe_ratio(self, returns: np.ndarray, risk_free_rate: float = 0.02) -> float:
        """计算夏普比率"""
        excess_returns = returns - risk_free_rate / 252
        return np.mean(excess_returns) / (np.std(excess_returns) + 1e-8) * np.sqrt(252)
    
    def calculate_max_drawdown(self, prices: np.ndarray) -> float:
        """计算最大回撤"""
        cumulative = np.cumprod(1 + np.diff(prices) / prices[:-1])
        running_max = np.maximum.accumulate(cumulative)
        drawdown = (cumulative - running_max) / running_max
        return np.min(drawdown)
    
    def calculate_volatility(self, returns: np.ndarray) -> float:
        """计算波动率"""
        return np.std(returns) * np.sqrt(252)
    
    def compute_risk_metrics(self, returns: np.ndarray, prices: np.ndarray) -> RiskMetrics:
        """计算风险指标"""
        return RiskMetrics(
            var_95=self.calculate_var(returns),
            cvar_95=self.calculate_cvar(returns),
            sharpe_ratio=self.calculate_sharpe_ratio(returns),
            max_drawdown=self.calculate_max_drawdown(prices),
            volatility=self.calculate_volatility(returns)
        )
    
    def check_position_limit(self, position_size: float) -> bool:
        """检查仓位限制"""
        return position_size <= self.max_position_size
    
    def check_daily_loss_limit(self, current_pnl: float) -> bool:
        """检查日损失限制"""
        return current_pnl >= -self.max_daily_loss
    
    def validate_trade(self, signal, account_balance: float) -> bool:
        """验证交易"""
        if not self.check_position_limit(signal.position_size):
            return False
        
        potential_loss = account_balance * signal.position_size * abs(signal.stop_loss - signal.target_price) / signal.target_price
        if self.daily_pnl - potential_loss < -self.max_daily_loss * account_balance:
            return False
        
        return True
    
    def update_daily_pnl(self, pnl: float):
        """更新日损益"""
        self.daily_pnl += pnl
    
    def reset_daily_pnl(self):
        """重置日损益"""
        self.daily_pnl = 0.0
