import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass


@dataclass
class FinanceModality:
    """金融模态数据"""
    prices: np.ndarray
    returns: np.ndarray
    volatility: np.ndarray
    liquidity: np.ndarray
    timestamp: np.ndarray


@dataclass
class TradingModality:
    """交易模态数据"""
    order_flow: np.ndarray
    volume: np.ndarray
    bid_ask_spread: np.ndarray
    technical_indicators: Dict[str, np.ndarray]
    timestamp: np.ndarray


@dataclass
class CorporateModality:
    """企业模态数据"""
    financial_statements: Dict[str, float]
    fundamentals: Dict[str, float]
    industry_dynamics: Dict[str, float]
    management_changes: List[Dict]
    timestamp: np.ndarray


class MultimodalDataLoader:
    """多模态数据加载器"""
    
    def __init__(self, lookback_window: int = 252):
        self.lookback_window = lookback_window
        
    def generate_synthetic_finance_data(self, n_samples: int = 1000) -> FinanceModality:
        """生成合成金融数据"""
        timestamps = np.arange(n_samples)
        returns = np.random.normal(0.0005, 0.02, n_samples)
        prices = 100 * np.exp(np.cumsum(returns))
        volatility = pd.Series(returns).rolling(20).std().fillna(0.02).values
        liquidity = np.random.uniform(0.5, 1.0, n_samples)
        
        return FinanceModality(
            prices=prices,
            returns=returns,
            volatility=volatility,
            liquidity=liquidity,
            timestamp=timestamps
        )
    
    def generate_synthetic_trading_data(self, n_samples: int = 1000) -> TradingModality:
        """生成合成交易数据"""
        timestamps = np.arange(n_samples)
        order_flow = np.random.normal(0, 1000, n_samples)
        volume = np.random.exponential(1000000, n_samples)
        bid_ask_spread = np.random.exponential(0.01, n_samples)
        
        technical_indicators = {
            'rsi': np.random.uniform(30, 70, n_samples),
            'macd': np.random.normal(0, 0.5, n_samples),
            'bollinger_bands': np.random.normal(0, 1, n_samples),
            'atr': np.random.exponential(0.5, n_samples)
        }
        
        return TradingModality(
            order_flow=order_flow,
            volume=volume,
            bid_ask_spread=bid_ask_spread,
            technical_indicators=technical_indicators,
            timestamp=timestamps
        )
    
    def generate_synthetic_corporate_data(self, n_samples: int = 1000) -> CorporateModality:
        """生成合成企业数据"""
        timestamps = np.arange(n_samples)
        
        financial_statements = {
            'revenue': np.random.uniform(1e9, 5e9),
            'net_income': np.random.uniform(1e8, 1e9),
            'eps': np.random.uniform(1, 10),
            'pe_ratio': np.random.uniform(10, 30)
        }
        
        fundamentals = {
            'roe': np.random.uniform(0.05, 0.25),
            'debt_to_equity': np.random.uniform(0.1, 1.0),
            'current_ratio': np.random.uniform(1.0, 3.0),
            'asset_turnover': np.random.uniform(0.5, 2.0)
        }
        
        industry_dynamics = {
            'industry_growth': np.random.uniform(-0.1, 0.3),
            'market_share': np.random.uniform(0.01, 0.5),
            'competitive_position': np.random.uniform(0, 1)
        }
        
        management_changes = [
            {'date': i, 'type': 'ceo_change', 'impact': np.random.uniform(-0.1, 0.1)}
            for i in range(max(0, n_samples - 100), n_samples, 50)
        ]
        
        return CorporateModality(
            financial_statements=financial_statements,
            fundamentals=fundamentals,
            industry_dynamics=industry_dynamics,
            management_changes=management_changes,
            timestamp=timestamps
        )
    
    def load_multimodal_data(self, n_samples: int = 1000) -> Dict:
        """加载所有模态数据"""
        return {
            'finance': self.generate_synthetic_finance_data(n_samples),
            'trading': self.generate_synthetic_trading_data(n_samples),
            'corporate': self.generate_synthetic_corporate_data(n_samples)
        }
    
    def align_modalities(self, data: Dict) -> np.ndarray:
        """对齐多模态数据到统一时间轴"""
        finance = data['finance']
        trading = data['trading']
        corporate = data['corporate']
        
        min_len = min(len(finance.timestamp), len(trading.timestamp), len(corporate.timestamp))
        aligned_features = []
        
        for i in range(min_len):
            features = np.concatenate([
                [finance.prices[i], finance.returns[i], finance.volatility[i], finance.liquidity[i]],
                [trading.order_flow[i], trading.volume[i], trading.bid_ask_spread[i]],
                [trading.technical_indicators['rsi'][i], trading.technical_indicators['macd'][i]],
                list(corporate.fundamentals.values())
            ])
            aligned_features.append(features)
        
        return np.array(aligned_features)
