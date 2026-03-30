import numpy as np
from typing import Dict
from .base_strategy import BaseStrategy, Signal


class ShortSellingStrategy(BaseStrategy):
    """做空策略 - 在高点卖出"""
    
    def __init__(self):
        super().__init__("ShortSellingStrategy", risk_limit=0.04)
        self.lookback_period = 50
    
    def generate_signal(self, market_data: Dict, intention_dist: Dict) -> Signal:
        """生成做空信号"""
        price = market_data.get('price', 0)
        returns = market_data.get('returns', 0)
        volatility = market_data.get('volatility', 0)
        atr = market_data.get('atr', 0)
        price_history = market_data.get('price_history', [price])
        
        short_dist = intention_dist.get('short_selling', {})
        mean = short_dist.get('mean', 0)
        std = short_dist.get('std', 1)
        
        # 计算相对高点
        recent_low = np.min(price_history[-self.lookback_period:]) if len(price_history) > 0 else price
        recent_high = np.max(price_history[-self.lookback_period:]) if len(price_history) > 0 else price
        price_range = recent_high - recent_low + 1e-8
        
        # 相对位置（0=低点，1=高点）
        relative_position = (price - recent_low) / price_range
        
        # 做空信号：价格接近高点且收益率为正
        if relative_position > 0.8 and returns > 0.01 and volatility > 0.01:
            action = 'sell'
            confidence = min(0.95, 0.6 + (relative_position - 0.8) * 5)
            target_price = recent_low * 1.05
        elif relative_position < 0.2 and returns < -0.01:
            action = 'buy'
            confidence = 0.6
            target_price = price * 1.02
        else:
            action = 'hold'
            confidence = 0.5
            target_price = price
        
        stop_loss = self.calculate_stop_loss(price, atr * 1.5)
        take_profit = self.calculate_take_profit(price, atr)
        position_size = self.calculate_position_size(1.0, 0.025)
        
        return Signal(
            action=action,
            confidence=confidence,
            target_price=target_price,
            stop_loss=stop_loss,
            take_profit=take_profit,
            position_size=position_size
        )
