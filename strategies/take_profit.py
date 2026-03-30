import numpy as np
from typing import Dict
from .base_strategy import BaseStrategy, Signal


class TakeProfitStrategy(BaseStrategy):
    """止盈策略 - 获利了结"""
    
    def __init__(self):
        super().__init__("TakeProfitStrategy", risk_limit=0.02)
        self.profit_target = 0.03
    
    def generate_signal(self, market_data: Dict, intention_dist: Dict) -> Signal:
        """生成止盈信号"""
        price = market_data.get('price', 0)
        entry_price = market_data.get('entry_price', price)
        returns = market_data.get('returns', 0)
        atr = market_data.get('atr', 0)
        
        tp_dist = intention_dist.get('take_profit', {})
        mean = tp_dist.get('mean', 0)
        std = tp_dist.get('std', 1)
        
        # 计算当前收益
        current_profit = (price - entry_price) / (entry_price + 1e-8)
        
        # 止盈信号
        if current_profit > self.profit_target:
            action = 'sell'
            confidence = min(0.95, 0.6 + current_profit * 5)
            target_price = price * 1.01
        elif current_profit < -0.02:
            # 止损
            action = 'sell'
            confidence = 0.8
            target_price = price * 0.99
        elif current_profit > 0.01 and returns > 0:
            # 部分止盈
            action = 'sell'
            confidence = 0.65
            target_price = price * 1.005
        else:
            action = 'hold'
            confidence = 0.5
            target_price = price
        
        stop_loss = self.calculate_stop_loss(price, atr)
        take_profit = self.calculate_take_profit(price, atr * 0.8)
        position_size = self.calculate_position_size(1.0, 0.02)
        
        return Signal(
            action=action,
            confidence=confidence,
            target_price=target_price,
            stop_loss=stop_loss,
            take_profit=take_profit,
            position_size=position_size
        )
