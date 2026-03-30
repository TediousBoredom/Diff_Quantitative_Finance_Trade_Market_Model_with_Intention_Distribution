# DiffWorldFinance

基于扩散模型的金融市场多模态因果世界模型

## 概述

DiffWorldFinance 是一个创新的金融市场建模系统，将金融市场建模为具有明确时间因果结构的多模态因果世界模型。系统集成了金融、交易市场、企业投资管理等多个模态，通过扩散模型建模市场多模态因果世界，并支持8种带有目的性的交易策略。

## 核心特性

### 1. 多模态数据层
- **金融模态**: 价格、收益率、波动率、流动性
- **交易模态**: 订单流、成交量、买卖价差、技术指标
- **企业模态**: 财务报表、基本面、行业动态、管理层变化

### 2. 因果结构层
- 时间因果图构建
- 模态间因果关系建模
- 反馈循环检测
- 因果路径分析

### 3. 扩散模型层
- 前向扩散过程
- 反向去噪过程
- 条件生成机制
- 多步采样

### 4. 目的性分布层
支持8种交易目的的分布建模：
- **盈利分布**: 最大化收益
- **高频翻倍分布**: 快速交易追求倍数收益
- **抄底分布**: 在低点买入
- **做空分布**: 在高点卖出
- **趋势跟踪分布**: 跟随市场趋势
- **对冲分布**: 风险对冲
- **动量分布**: 动量交易
- **止盈分布**: 获利了结

### 5. 决策执行层
- 8种交易策略实现
- 风险管理系统
- 仓位管理系统
- 实时执行引擎

### 6. 世界模型与模拟
- 因果世界模型
- 多目的性模拟引擎
- 反事实推理
- 轨迹分析

## 项目结构

```
DiffWorldFinance/
├── data/                          # 数据层
│   ├── multimodal_loader.py      # 多模态数据加载
│   ├── causal_graph.py           # 因果图构建
│   └── data_preprocessor.py      # 数据预处理
├── models/                        # 模型层
│   ├── diffusion_model.py        # 扩散模型核心
│   ├── causal_encoder.py         # 因果编码器
│   └── intention_distribution.py # 目的性分布
├── strategies/                    # 策略层
│   ├── base_strategy.py          # 基础策略类
│   ├── profit_strategy.py        # 盈利策略
│   ├── hft_strategy.py           # 高频翻倍
│   ├── bottom_fishing.py         # 抄底
│   ├── short_selling.py          # 做空
│   ├── trend_following.py        # 趋势
│   ├── hedging.py                # 对冲
│   ├── momentum.py               # 动量
│   └── take_profit.py            # 止盈
├── execution/                     # 执行层
│   ├── risk_manager.py           # 风险管理
│   ├── position_manager.py       # 仓位管理
│   └── executor.py               # 执行引擎
├── world_model/                   # 世界模型
│   ├── causal_world_model.py     # 因果世界模型
│   └── simulation_engine.py      # 模拟引擎
├── api/                           # API服务
│   └── server.py                 # FastAPI服务器
├── config/                        # 配置
│   └── config.yaml               # 系统配置
├── requirements.txt              # 依赖
└── README.md                     # 文档
```

## 安装

### 环境要求
- Python 3.10+
- CUDA 11.8+ (可选，用于GPU加速)

### 安装步骤

```bash
# 克隆仓库
git clone <repository-url>
cd DiffWorldFinance

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

## 快速开始

### 1. 初始化系统

```python
from data.multimodal_loader import MultimodalDataLoader
from data.causal_graph import CausalGraphBuilder
from world_model.causal_world_model import CausalWorldModel
from world_model.simulation_engine import SimulationEngine
import numpy as np

# 加载数据
loader = MultimodalDataLoader()
data = loader.load_multimodal_data(n_samples=1000)

# 构建因果图
causal_graph = CausalGraphBuilder()
causal_graph.build_temporal_causal_graph()

# 初始化世界模型
world_model = CausalWorldModel(input_dim=20, hidden_dim=128)
initial_state = np.random.randn(20)
simulation_engine = SimulationEngine(world_model, initial_state)
```

### 2. 生成交易信号

```python
from strategies.profit_strategy import ProfitStrategy

# 准备市场数据
market_data = {
    'price': 100.0,
    'returns': 0.01,
    'volatility': 0.02,
    'volume': 1000000,
    'bid_ask_spread': 0.01,
    'order_flow': 500,
    'atr': 1.5
}

# 获取目的性分布
state = np.array([100.0, 0.01, 0.02, 1000000, 0.01, 500, 1.5, 0.0] + [0]*12)
intention_dists = world_model.get_intention_distributions(state)

# 生成信号
strategy = ProfitStrategy()
signal = strategy.generate_signal(market_data, intention_dists)
print(f"Action: {signal.action}, Confidence: {signal.confidence}")
```

### 3. 运行模拟

```python
# 运行单个目的性的模拟
trajectory = simulation_engine.run_episode(num_steps=100, intention='profit')
stats = simulation_engine.get_trajectory_statistics()
print(f"Total Reward: {stats['total_reward']}")

# 比较多个目的性
intentions = ['profit', 'hft_doubling', 'bottom_fishing', 'short_selling']
comparison = simulation_engine.compare_intentions(num_steps=100, intentions=intentions)
for intention, stats in comparison.items():
    print(f"{intention}: {stats['total_reward']}")
```

### 4. 启动API服务

```bash
cd api
python -m uvicorn server:app --reload --host 0.0.0.0 --port 8000
```

访问 http://localhost:8000/docs 查看API文档

## API 端点

### 健康检查
```
GET /health
```

### 初始化系统
```
POST /initialize
```

### 生成交易信号
```
POST /generate_signal
Content-Type: application/json

{
  "symbol": "AAPL",
  "price": 150.0,
  "returns": 0.01,
  "volatility": 0.02,
  "volume": 1000000,
  "bid_ask_spread": 0.01,
  "order_flow": 500,
  "atr": 1.5
}
```

### 获取目的性分布
```
POST /get_intention_distributions
```

### 获取因果图
```
GET /causal_graph/nodes
GET /causal_graph/edges
GET /causal_graph/feedback_loops
```

### 运行模拟
```
POST /simulate?num_steps=100&intention=profit
```

### 获取执行统计
```
GET /executor/statistics
GET /executor/trades
```

## 核心算法

### 扩散模型
- 前向过程: 逐步添加高斯噪声
- 反向过程: 通过神经网络学习去噪
- 条件生成: 基于目的性分布的条件采样

### 因果推理
- 时间因果图: 建模模态间的因果关系
- 因果强度计算: 基于路径的间接因果效应
- 反馈循环检测: 使用拓扑排序识别循环

### 目的性分布
- 高斯分布参数化
- KL散度计算
- 重参数化采样

## 性能指标

系统支持以下性能指标：
- 夏普比率 (Sharpe Ratio)
- 最大回撤 (Maximum Drawdown)
- 风险价值 (Value at Risk)
- 条件风险价值 (Conditional Value at Risk)
- 胜率 (Win Rate)
- 总收益 (Total Return)

## 配置

编辑 `config/config.yaml` 调整系统参数：

```yaml
model:
  input_dim: 20
  hidden_dim: 128
  num_steps: 1000

strategy:
  risk_limit: 0.03
  max_position_size: 0.1
  max_daily_loss: 0.02
```

## 扩展

### 添加新策略

```python
from strategies.base_strategy import BaseStrategy, Signal

class CustomStrategy(BaseStrategy):
    def __init__(self):
        super().__init__("CustomStrategy", risk_limit=0.03)
    
    def generate_signal(self, market_data, intention_dist):
        # 实现自定义逻辑
        return Signal(...)
```

### 添加新的目的性分布

在 `IntentionDistribution` 中添加新的生成器和对应的方法。

## 许可证

MIT License

## 联系方式

如有问题或建议，请提交 Issue 或 Pull Request。
