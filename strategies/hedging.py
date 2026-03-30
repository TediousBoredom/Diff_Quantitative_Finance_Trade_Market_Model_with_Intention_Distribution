import numpy as np
from typing import Dict
from .base_strategy import BaseStrategy, Signal


class HedgingStrategy(BaseStrategy):
    """对冲策略 - 风险对冲"""
    
    def __init__(self):
        super().__init__("HedgingStrategy", risk_limit=0.02)
        self.hedge_ratio = 0.5
    
    def generate_signal(self, market_data: Dict, intention_dist: Dict) -> Signal:
        """生成对冲信号"""
        price = market_data.get('price', 0)
        volatility = market_data.get('volatility', 0)
        atr = market_data.get('atr', 0)
        correlation = market_data.get('correlation', 0)
        
        hedge_dist = intention_dist.get('hedging', {})
        mean = hedge_dist.get('mean', 0)
        std = hedge_dist.get('std', 1)
        
        # 对冲信号：基于波动率和相关性
        hedge_signal = volatility * 0.6 + abs(correlation) * 0.4
        
        if hedge_signal > 0.5:
            action = 'sell'
            confidence = min(0.85, 0.5 + hedge_signal * 0.2)
            target_price = price * (1 - self.hedge_ratio * 0.02)
        elif hedge_signal < 0.2:
            action = 'buy'
            confidence = 0.6
            target_price = price * 1.01
        else:
            action = 'hold'
            confidence = 0.5
            target_price = price
        
        stop_loss = self.calculate_stop_loss(price, atr * 0.8)
        take_profit = self.calculate_take_profit(price, atr * 0.5)
        position_size = self.calculate_position_size(1.0, 0.015)
        
        return Signal(
            action=action,
            confidence=confidence,
            target_price=target_price,
            stop_loss=stop_loss,
            take_profit=take_profit,
            position_size=position_size
        )
