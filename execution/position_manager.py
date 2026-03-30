import numpy as np
from typing import Dict, List, Optional
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Position:
    """头寸"""
    symbol: str
    entry_price: float
    current_price: float
    quantity: float
    entry_time: datetime
    strategy: str
    stop_loss: float
    take_profit: float
    pnl: float = 0.0
    pnl_percent: float = 0.0
    
    def update_pnl(self, current_price: float):
        """更新损益"""
        self.current_price = current_price
        self.pnl = (current_price - self.entry_price) * self.quantity
        self.pnl_percent = (current_price - self.entry_price) / self.entry_price


class PositionManager:
    """仓位管理器"""
    
    def __init__(self, max_positions: int = 10):
        self.positions: Dict[str, Position] = {}
        self.max_positions = max_positions
        self.closed_positions: List[Position] = []
    
    def open_position(self, symbol: str, entry_price: float, quantity: float, 
                     strategy: str, stop_loss: float, take_profit: float) -> bool:
        """开仓"""
        if len(self.positions) >= self.max_positions:
            return False
        
        if symbol in self.positions:
            return False
        
        position = Position(
            symbol=symbol,
            entry_price=entry_price,
            current_price=entry_price,
            quantity=quantity,
            entry_time=datetime.now(),
            strategy=strategy,
            stop_loss=stop_loss,
            take_profit=take_profit
        )
        
        self.positions[symbol] = position
        return True
    
    def close_position(self, symbol: str, exit_price: float) -> Optional[Position]:
        """平仓"""
        if symbol not in self.positions:
            return None
        
        position = self.positions.pop(symbol)
        position.update_pnl(exit_price)
        self.closed_positions.append(position)
        return position
    
    def update_position(self, symbol: str, current_price: float):
        """更新仓位"""
        if symbol in self.positions:
            self.positions[symbol].update_pnl(current_price)
    
    def check_stop_loss(self, symbol: str) -> bool:
        """检查止损"""
        if symbol not in self.positions:
            return False
        
        position = self.positions[symbol]
        return position.current_price <= position.stop_loss
    
    def check_take_profit(self, symbol: str) -> bool:
        """检查止盈"""
        if symbol not in self.positions:
            return False
        
        position = self.positions[symbol]
        return position.current_price >= position.take_profit
    
    def get_total_pnl(self) -> float:
        """获取总损益"""
        open_pnl = sum(p.pnl for p in self.positions.values())
        closed_pnl = sum(p.pnl for p in self.closed_positions)
        return open_pnl + closed_pnl
    
    def get_position_count(self) -> int:
        """获取仓位数量"""
        return len(self.positions)
    
    def get_positions_by_strategy(self, strategy: str) -> List[Position]:
        """按策略获取仓位"""
        return [p for p in self.positions.values() if p.strategy == strategy]
    
    def get_position_statistics(self) -> Dict:
        """获取仓位统计"""
        if not self.positions and not self.closed_positions:
            return {}
        
        all_positions = list(self.positions.values()) + self.closed_positions
        pnls = [p.pnl for p in all_positions]
        
        return {
            'total_positions': len(all_positions),
            'open_positions': len(self.positions),
            'closed_positions': len(self.closed_positions),
            'total_pnl': sum(pnls),
            'avg_pnl': np.mean(pnls) if pnls else 0,
            'max_pnl': max(pnls) if pnls else 0,
            'min_pnl': min(pnls) if pnls else 0,
            'win_rate': len([p for p in all_positions if p.pnl > 0]) / len(all_positions) if all_positions else 0
        }
