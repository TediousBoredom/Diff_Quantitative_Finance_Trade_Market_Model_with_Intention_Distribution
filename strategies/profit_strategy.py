import numpy as np
from typing import Dict
from .base_strategy import BaseStrategy, Signal


class ProfitStrategy(BaseStrategy):
    """盈利策略 - 最大化收益"""
    
    def __init__(self):
        super().__init__("ProfitStrategy", risk_limit=0.03)
    
    def generate_signal(self, market_data: Dict, intention_dist: Dict) -> Signal:
        """生成盈利信号"""
        price = market_data.get('price', 0)
        returns = market_data.get('returns', 0)
        volatility = market_data.get('volatility', 0)
        atr = market_data.get('atr', 0)
        
        profit_dist = intention_dist.get('profit', {})
        mean = profit_dist.get('mean', 0)
        std = profit_dist.get('std', 1)
        
        # 基于收益率和波动率的信号
        expected_return = mean
        risk_adjusted_return = expected_return / (std + 1e-8)
        
        if risk_adjusted_return > 0.5 and returns > 0:
            action = 'buy'
            confidence = min(0.95, 0.5 + risk_adjusted_return * 0.1)
            target_price = price * (1 + expected_return)
        elif risk_adjusted_return < -0.5 and returns < 0:
            action = 'sell'
            confidence = min(0.95, 0.5 + abs(risk_adjusted_return) * 0.1)
            target_price = price * (1 + expected_return)
        else:
            action = 'hold'
            confidence = 0.5
            target_price = price
        
        stop_loss = self.calculate_stop_loss(price, atr)
        take_profit = self.calculate_take_profit(price, atr)
        position_size = self.calculate_position_size(1.0, 0.02)
        
        return Signal(
            action=action,
            confidence=confidence,
            target_price=target_price,
            stop_loss=stop_loss,
            take_profit=take_profit,
            position_size=position_size
        )
