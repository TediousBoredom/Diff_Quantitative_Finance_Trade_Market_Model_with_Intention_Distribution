import numpy as np
from abc import ABC, abstractmethod
from typing import Dict, Optional, Tuple
from dataclasses import dataclass


@dataclass
class Signal:
    """交易信号"""
    action: str  # 'buy', 'sell', 'hold'
    confidence: float
    target_price: float
    stop_loss: float
    take_profit: float
    position_size: float


class BaseStrategy(ABC):
    """基础策略类"""
    
    def __init__(self, name: str, risk_limit: float = 0.02):
        self.name = name
        self.risk_limit = risk_limit
        self.position = 0.0
        self.entry_price = 0.0
        self.signals_history = []
    
    @abstractmethod
    def generate_signal(self, market_data: Dict, intention_dist: Dict) -> Signal:
        """生成交易信号"""
        pass
    
    def calculate_position_size(self, account_balance: float, risk_amount: float) -> float:
        """计算仓位大小"""
        return min(risk_amount / account_balance, self.risk_limit)
    
    def calculate_stop_loss(self, entry_price: float, atr: float) -> float:
        """计算止损价格"""
        return entry_price - 2 * atr
    
    def calculate_take_profit(self, entry_price: float, atr: float) -> float:
        """计算止盈价格"""
        return entry_price + 3 * atr
    
    def validate_signal(self, signal: Signal) -> bool:
        """验证信号有效性"""
        if signal.confidence < 0.5:
            return False
        if signal.position_size <= 0 or signal.position_size > 1:
            return False
        if signal.stop_loss >= signal.entry_price:
            return False
        if signal.take_profit <= signal.entry_price:
            return False
        return True
    
    def record_signal(self, signal: Signal):
        """记录信号"""
        self.signals_history.append(signal)
    
    def get_signal_statistics(self) -> Dict:
        """获取信号统计"""
        if not self.signals_history:
            return {}
        
        buy_signals = [s for s in self.signals_history if s.action == 'buy']
        sell_signals = [s for s in self.signals_history if s.action == 'sell']
        
        return {
            'total_signals': len(self.signals_history),
            'buy_signals': len(buy_signals),
            'sell_signals': len(sell_signals),
            'avg_confidence': np.mean([s.confidence for s in self.signals_history]),
            'avg_position_size': np.mean([s.position_size for s in self.signals_history])
        }
