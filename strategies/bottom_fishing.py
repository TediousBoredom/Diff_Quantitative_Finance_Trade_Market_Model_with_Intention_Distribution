import numpy as np
from typing import Dict
from .base_strategy import BaseStrategy, Signal


class BottomFishingStrategy(BaseStrategy):
    """抄底策略 - 在低点买入"""
    
    def __init__(self):
        super().__init__("BottomFishingStrategy", risk_limit=0.04)
        self.lookback_period = 50
    
    def generate_signal(self, market_data: Dict, intention_dist: Dict) -> Signal:
        """生成抄底信号"""
        price = market_data.get('price', 0)
        returns = market_data.get('returns', 0)
        volatility = market_data.get('volatility', 0)
        atr = market_data.get('atr', 0)
        price_history = market_data.get('price_history', [price])
        
        bottom_dist = intention_dist.get('bottom_fishing', {})
        mean = bottom_dist.get('mean', 0)
        std = bottom_dist.get('std', 1)
        
        # 计算相对低点
        recent_low = np.min(price_history[-self.lookback_period:]) if len(price_history) > 0 else price
        recent_high = np.max(price_history[-self.lookback_period:]) if len(price_history) > 0 else price
        price_range = recent_high - recent_low + 1e-8
        
        # 相对位置（0=低点，1=高点）
        relative_position = (price - recent_low) / price_range
        
        # 抄底信号：价格接近低点且收益率为负
        if relative_position < 0.2 and returns < -0.01 and volatility > 0.01:
            action = 'buy'
            confidence = min(0.95, 0.6 + (0.2 - relative_position) * 2)
            target_price = recent_high * 0.95
        elif relative_position > 0.8 and returns > 0.01:
            action = 'sell'
            confidence = 0.6
            target_price = price * 0.98
        else:
            action = 'hold'
            confidence = 0.5
            target_price = price
        
        stop_loss = self.calculate_stop_loss(price, atr)
        take_profit = self.calculate_take_profit(price, atr * 1.5)
        position_size = self.calculate_position_size(1.0, 0.025)
        
        return Signal(
            action=action,
            confidence=confidence,
            target_price=target_price,
            stop_loss=stop_loss,
            take_profit=take_profit,
            position_size=position_size
        )
