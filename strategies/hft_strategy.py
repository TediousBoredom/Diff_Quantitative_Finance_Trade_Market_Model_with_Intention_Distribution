import numpy as np
from typing import Dict
from .base_strategy import BaseStrategy, Signal


class HFTStrategy(BaseStrategy):
    """高频翻倍策略 - 快速交易追求倍数收益"""
    
    def __init__(self):
        super().__init__("HFTStrategy", risk_limit=0.05)
        self.min_holding_period = 5
        self.max_holding_period = 60
    
    def generate_signal(self, market_data: Dict, intention_dist: Dict) -> Signal:
        """生成高频翻倍信号"""
        price = market_data.get('price', 0)
        volume = market_data.get('volume', 0)
        bid_ask_spread = market_data.get('bid_ask_spread', 0)
        order_flow = market_data.get('order_flow', 0)
        atr = market_data.get('atr', 0)
        
        hft_dist = intention_dist.get('hft_doubling', {})
        mean = hft_dist.get('mean', 0)
        std = hft_dist.get('std', 1)
        
        # 高频交易信号：基于订单流和成交量
        volume_signal = volume / (np.mean([1e6]) + 1e-8)
        order_flow_signal = order_flow / (np.std([1000]) + 1e-8)
        spread_penalty = bid_ask_spread * 100
        
        combined_signal = volume_signal * 0.4 + order_flow_signal * 0.4 - spread_penalty * 0.2
        
        if combined_signal > 0.3 and order_flow > 0:
            action = 'buy'
            confidence = min(0.9, 0.5 + combined_signal * 0.2)
            target_price = price * 1.02  # 2%目标
        elif combined_signal < -0.3 and order_flow < 0:
            action = 'sell'
            confidence = min(0.9, 0.5 + abs(combined_signal) * 0.2)
            target_price = price * 0.98
        else:
            action = 'hold'
            confidence = 0.5
            target_price = price
        
        stop_loss = self.calculate_stop_loss(price, atr * 0.5)
        take_profit = self.calculate_take_profit(price, atr * 0.5)
        position_size = self.calculate_position_size(1.0, 0.03)
        
        return Signal(
            action=action,
            confidence=confidence,
            target_price=target_price,
            stop_loss=stop_loss,
            take_profit=take_profit,
            position_size=position_size
        )
