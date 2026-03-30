import numpy as np
from typing import Dict
from .base_strategy import BaseStrategy, Signal


class TrendFollowingStrategy(BaseStrategy):
    """趋势跟踪策略 - 跟随市场趋势"""
    
    def __init__(self):
        super().__init__("TrendFollowingStrategy", risk_limit=0.03)
        self.ma_short = 20
        self.ma_long = 50
    
    def generate_signal(self, market_data: Dict, intention_dist: Dict) -> Signal:
        """生成趋势跟踪信号"""
        price = market_data.get('price', 0)
        returns = market_data.get('returns', 0)
        atr = market_data.get('atr', 0)
        price_history = market_data.get('price_history', [price])
        
        trend_dist = intention_dist.get('trend_following', {})
        mean = trend_dist.get('mean', 0)
        std = trend_dist.get('std', 1)
        
        # 计算移动平均线
        if len(price_history) >= self.ma_long:
            ma_short = np.mean(price_history[-self.ma_short:])
            ma_long = np.mean(price_history[-self.ma_long:])
        else:
            ma_short = price
            ma_long = price
        
        # 趋势强度
        trend_strength = (ma_short - ma_long) / (ma_long + 1e-8)
        
        # 趋势跟踪信号
        if trend_strength > 0.01 and returns > 0:
            action = 'buy'
            confidence = min(0.9, 0.5 + trend_strength * 10)
            target_price = price * (1 + trend_strength * 2)
        elif trend_strength < -0.01 and returns < 0:
            action = 'sell'
            confidence = min(0.9, 0.5 + abs(trend_strength) * 10)
            target_price = price * (1 + trend_strength * 2)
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
