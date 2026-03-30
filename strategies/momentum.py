import numpy as np
from typing import Dict
from .base_strategy import BaseStrategy, Signal


class MomentumStrategy(BaseStrategy):
    """动量策略 - 动量交易"""
    
    def __init__(self):
        super().__init__("MomentumStrategy", risk_limit=0.035)
        self.momentum_period = 20
    
    def generate_signal(self, market_data: Dict, intention_dist: Dict) -> Signal:
        """生成动量信号"""
        price = market_data.get('price', 0)
        returns = market_data.get('returns', 0)
        atr = market_data.get('atr', 0)
        price_history = market_data.get('price_history', [price])
        
        momentum_dist = intention_dist.get('momentum', {})
        mean = momentum_dist.get('mean', 0)
        std = momentum_dist.get('std', 1)
        
        # 计算动量
        if len(price_history) >= self.momentum_period:
            momentum = (price - price_history[-self.momentum_period]) / price_history[-self.momentum_period]
        else:
            momentum = returns
        
        # 动量信号
        if momentum > 0.02 and returns > 0:
            action = 'buy'
            confidence = min(0.9, 0.5 + momentum * 10)
            target_price = price * (1 + momentum * 1.5)
        elif momentum < -0.02 and returns < 0:
            action = 'sell'
            confidence = min(0.9, 0.5 + abs(momentum) * 10)
            target_price = price * (1 + momentum * 1.5)
        else:
            action = 'hold'
            confidence = 0.5
            target_price = price
        
        stop_loss = self.calculate_stop_loss(price, atr)
        take_profit = self.calculate_take_profit(price, atr * 1.2)
        position_size = self.calculate_position_size(1.0, 0.025)
        
        return Signal(
            action=action,
            confidence=confidence,
            target_price=target_price,
            stop_loss=stop_loss,
            take_profit=take_profit,
            position_size=position_size
        )
