import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from typing import Tuple, Optional


class DataPreprocessor:
    """数据预处理器"""
    
    def __init__(self, scaler_type: str = 'standard'):
        """
        初始化预处理器
        
        Args:
            scaler_type: 缩放器类型 ('standard' 或 'minmax')
        """
        if scaler_type == 'standard':
            self.scaler = StandardScaler()
        else:
            self.scaler = MinMaxScaler()
        self.scaler_type = scaler_type
    
    def normalize(self, data: np.ndarray) -> np.ndarray:
        """归一化数据"""
        if len(data.shape) == 1:
            data = data.reshape(-1, 1)
        return self.scaler.fit_transform(data)
    
    def denormalize(self, data: np.ndarray) -> np.ndarray:
        """反归一化数据"""
        return self.scaler.inverse_transform(data)
    
    def handle_missing_values(self, data: np.ndarray, method: str = 'forward_fill') -> np.ndarray:
        """处理缺失值"""
        if method == 'forward_fill':
            mask = np.isnan(data)
            idx = np.where(~mask, np.arange(mask.size), 0)
            np.maximum.accumulate(idx, axis=0, out=idx)
            data[mask] = data[idx[mask]]
        elif method == 'interpolate':
            for i in range(data.shape[1] if len(data.shape) > 1 else 1):
                col = data[:, i] if len(data.shape) > 1 else data
                mask = np.isnan(col)
                col[mask] = np.interp(np.flatnonzero(mask), np.flatnonzero(~mask), col[~mask])
        return data
    
    def remove_outliers(self, data: np.ndarray, n_std: float = 3.0) -> np.ndarray:
        """移除异常值"""
        mean = np.mean(data, axis=0)
        std = np.std(data, axis=0)
        mask = np.abs((data - mean) / (std + 1e-8)) < n_std
        data[~mask] = np.nan
        return self.handle_missing_values(data)
    
    def create_sequences(self, data: np.ndarray, seq_length: int) -> Tuple[np.ndarray, np.ndarray]:
        """创建时间序列"""
        X, y = [], []
        for i in range(len(data) - seq_length):
            X.append(data[i:i + seq_length])
            y.append(data[i + seq_length])
        return np.array(X), np.array(y)
    
    def compute_returns(self, prices: np.ndarray) -> np.ndarray:
        """计算收益率"""
        return np.diff(prices) / prices[:-1]
    
    def compute_log_returns(self, prices: np.ndarray) -> np.ndarray:
        """计算对数收益率"""
        return np.diff(np.log(prices))
    
    def compute_volatility(self, returns: np.ndarray, window: int = 20) -> np.ndarray:
        """计算波动率"""
        volatility = np.zeros_like(returns)
        for i in range(window, len(returns)):
            volatility[i] = np.std(returns[i-window:i])
        return volatility
    
    def compute_rolling_correlation(self, data1: np.ndarray, data2: np.ndarray, window: int = 20) -> np.ndarray:
        """计算滚动相关系数"""
        correlations = np.zeros(len(data1) - window)
        for i in range(window, len(data1)):
            correlations[i - window] = np.corrcoef(data1[i-window:i], data2[i-window:i])[0, 1]
        return correlations
    
    def augment_features(self, data: np.ndarray) -> np.ndarray:
        """增强特征"""
        augmented = [data]
        
        # 添加差分特征
        augmented.append(np.diff(data, axis=0, prepend=data[0:1]))
        
        # 添加移动平均特征
        for window in [5, 10, 20]:
            ma = np.convolve(data.flatten(), np.ones(window)/window, mode='same')
            augmented.append(ma.reshape(-1, 1) if len(data.shape) > 1 else ma)
        
        return np.concatenate(augmented, axis=1)
