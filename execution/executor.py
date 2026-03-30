import numpy as np
from typing import Dict, List, Optional
from datetime import datetime
from .risk_manager import RiskManager
from .position_manager import PositionManager


class Executor:
    """执行引擎"""
    
    def __init__(self, initial_balance: float = 100000):
        self.initial_balance = initial_balance
        self.current_balance = initial_balance
        self.risk_manager = RiskManager()
        self.position_manager = PositionManager()
        self.trade_history = []
        self.execution_log = []
    
    def execute_signal(self, signal, market_data: Dict) -> bool:
        """执行交易信号"""
        symbol = market_data.get('symbol', 'UNKNOWN')
        current_price = market_data.get('price', 0)
        
        # 验证交易
        if not self.risk_manager.validate_trade(signal, self.current_balance):
            self.log_execution(f"Trade rejected: Risk limit exceeded for {symbol}")
            return False
        
        # 计算仓位大小
        position_size = signal.position_size * self.current_balance / current_price
        
        if signal.action == 'buy':
            return self._execute_buy(symbol, current_price, position_size, signal)
        elif signal.action == 'sell':
            return self._execute_sell(symbol, current_price, position_size, signal)
        else:
            return False
    
    def _execute_buy(self, symbol: str, price: float, quantity: float, signal) -> bool:
        """执行买入"""
        cost = price * quantity
        
        if cost > self.current_balance:
            self.log_execution(f"Buy rejected: Insufficient balance for {symbol}")
            return False
        
        success = self.position_manager.open_position(
            symbol=symbol,
            entry_price=price,
            quantity=quantity,
            strategy=signal.__class__.__name__,
            stop_loss=signal.stop_loss,
            take_profit=signal.take_profit
        )
        
        if success:
            self.current_balance -= cost
            trade = {
                'timestamp': datetime.now(),
                'action': 'buy',
                'symbol': symbol,
                'price': price,
                'quantity': quantity,
                'cost': cost
            }
            self.trade_history.append(trade)
            self.log_execution(f"Buy executed: {symbol} @ {price:.2f}, qty={quantity:.2f}")
        
        return success
    
    def _execute_sell(self, symbol: str, price: float, quantity: float, signal) -> bool:
        """执行卖出"""
        position = self.position_manager.close_position(symbol, price)
        
        if position is None:
            self.log_execution(f"Sell rejected: No position for {symbol}")
            return False
        
        proceeds = price * position.quantity
        self.current_balance += proceeds
        self.risk_manager.update_daily_pnl(position.pnl)
        
        trade = {
            'timestamp': datetime.now(),
            'action': 'sell',
            'symbol': symbol,
            'price': price,
            'quantity': position.quantity,
            'proceeds': proceeds,
            'pnl': position.pnl
        }
        self.trade_history.append(trade)
        self.log_execution(f"Sell executed: {symbol} @ {price:.2f}, pnl={position.pnl:.2f}")
        
        return True
    
    def update_market_data(self, market_data: Dict):
        """更新市场数据"""
        symbol = market_data.get('symbol', 'UNKNOWN')
        current_price = market_data.get('price', 0)
        
        self.position_manager.update_position(symbol, current_price)
        
        # 检查止损和止盈
        if self.position_manager.check_stop_loss(symbol):
            self.log_execution(f"Stop loss triggered for {symbol}")
        
        if self.position_manager.check_take_profit(symbol):
            self.log_execution(f"Take profit triggered for {symbol}")
    
    def get_portfolio_value(self) -> float:
        """获取投资组合价值"""
        open_positions_value = sum(
            p.current_price * p.quantity 
            for p in self.position_manager.positions.values()
        )
        return self.current_balance + open_positions_value
    
    def get_portfolio_return(self) -> float:
        """获取投资组合收益率"""
        portfolio_value = self.get_portfolio_value()
        return (portfolio_value - self.initial_balance) / self.initial_balance
    
    def get_execution_statistics(self) -> Dict:
        """获取执行统计"""
        buy_trades = [t for t in self.trade_history if t['action'] == 'buy']
        sell_trades = [t for t in self.trade_history if t['action'] == 'sell']
        
        return {
            'total_trades': len(self.trade_history),
            'buy_trades': len(buy_trades),
            'sell_trades': len(sell_trades),
            'portfolio_value': self.get_portfolio_value(),
            'portfolio_return': self.get_portfolio_return(),
            'current_balance': self.current_balance,
            'position_count': self.position_manager.get_position_count(),
            'total_pnl': self.position_manager.get_total_pnl()
        }
    
    def log_execution(self, message: str):
        """记录执行日志"""
        log_entry = {
            'timestamp': datetime.now(),
            'message': message
        }
        self.execution_log.append(log_entry)
