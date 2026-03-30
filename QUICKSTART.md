# DiffWorldFinance 快速启动指南

## 项目完成情况

✅ **所有8个核心模块已完成实现**

### 1. 多模态数据层 ✓
- `data/multimodal_loader.py` - 金融、交易、企业数据加载
- `data/data_preprocessor.py` - 数据预处理和特征工程
- `data/causal_graph.py` - 因果图构建和分析

### 2. 因果结构层 ✓
- 时间因果图构建
- 模态间因果关系建模
- 反馈循环检测
- 因果路径分析

### 3. 扩散模型层 ✓
- `models/diffusion_model.py` - 前向/反向扩散过程
- `models/causal_encoder.py` - 因果编码器
- 条件生成机制

### 4. 目的性分布层 ✓
- `models/intention_distribution.py` - 8种交易目的分布
- 盈利、高频翻倍、抄底、做空、趋势、对冲、动量、止盈

### 5. 交易策略层 ✓
- `strategies/base_strategy.py` - 基础策略框架
- 8种具体策略实现
- 信号生成和验证

### 6. 执行层 ✓
- `execution/risk_manager.py` - 风险管理系统
- `execution/position_manager.py` - 仓位管理系统
- `execution/executor.py` - 实时执行引擎

### 7. 世界模型层 ✓
- `world_model/causal_world_model.py` - 因果世界模型
- `world_model/simulation_engine.py` - 多目的性模拟引擎

### 8. API服务层 ✓
- `api/server.py` - FastAPI服务器
- 完整的REST API接口

## 快速开始

### 方式1：运行演示程序

```bash
# 安装依赖
pip install -r requirements.txt

# 运行主程序
python main.py
```

输出示例：
```
================================================================================
DiffWorldFinance - 基于扩散模型的金融市场多模态因果世界模型
================================================================================

[1] 加载多模态数据...
✓ 加载完成: (1000, 20)

[2] 构建因果结构...
✓ 因果图节点数: 13
✓ 因果图边数: 15
✓ 检测到反馈循环: 0

[3] 初始化因果世界模型...
✓ 世界模型初始化完成

[4] 测试目的性分布...
✓ 生成了 8 种目的性分布:
  - profit: mean=0.0234, std=0.9876
  - hft_doubling: mean=0.0156, std=0.8234
  ...

[5] 生成交易信号...
  盈利策略       -> buy   (confidence: 0.75)
  高频翻倍       -> hold  (confidence: 0.50)
  ...

[6] 运行多目的性模拟...
模拟结果对比:
目的性          总奖励       平均奖励       最大奖励
-------------------------------------------------
profit          45.2345      0.9047         2.3456
hft_doubling    52.1234      1.0424         3.2145
...

[7] 执行交易...
✓ 投资组合价值: $100500.00
✓ 投资组合收益: 0.50%
✓ 总交易数: 2
✓ 总损益: $500.00

[8] 因果分析...
✓ 交易量 -> 价格 的因果强度: 0.7234
✓ 订单流 -> 波动率 的因果路径: trading_order_flow -> trading_volume -> finance_price
```

### 方式2：启动API服务

```bash
# 安装依赖
pip install -r requirements.txt

# 启动API服务
cd api
python -m uvicorn server:app --reload --host 0.0.0.0 --port 8000
```

访问 http://localhost:8000/docs 查看交互式API文档

### 方式3：在Python中使用

```python
from data.multimodal_loader import MultimodalDataLoader
from world_model.causal_world_model import CausalWorldModel
from strategies.profit_strategy import ProfitStrategy
import numpy as np

# 加载数据
loader = MultimodalDataLoader()
data = loader.load_multimodal_data(n_samples=1000)

# 初始化世界模型
world_model = CausalWorldModel(input_dim=20, hidden_dim=128)

# 获取目的性分布
state = np.random.randn(20)
distributions = world_model.get_intention_distributions(state)

# 生成交易信号
market_data = {
    'price': 100.0,
    'returns': 0.01,
    'volatility': 0.02,
    'volume': 1000000,
    'bid_ask_spread': 0.01,
    'order_flow': 500,
    'atr': 1.5
}

strategy = ProfitStrategy()
signal = strategy.generate_signal(market_data, distributions)
print(f"Action: {signal.action}, Confidence: {signal.confidence}")
```

## 核心功能演示

### 1. 多模态数据加载
```python
from data.multimodal_loader import MultimodalDataLoader

loader = MultimodalDataLoader()
data = loader.load_multimodal_data(n_samples=1000)
# data包含: finance, trading, corporate 三种模态
aligned = loader.align_modalities(data)  # 对齐到统一时间轴
```

### 2. 因果图分析
```python
from data.causal_graph import CausalGraphBuilder

graph = CausalGraphBuilder()
graph.build_temporal_causal_graph()

# 获取因果强度
strength = graph.compute_causal_strength('trading_volume', 'finance_price')

# 获取因果路径
path = graph.get_causal_path('trading_order_flow', 'finance_volatility')

# 检测反馈循环
loops = graph.detect_feedback_loops()
```

### 3. 目的性分布采样
```python
from world_model.causal_world_model import CausalWorldModel
import numpy as np

world_model = CausalWorldModel()
state = np.random.randn(20)

# 从特定目的性分布采样
samples = world_model.sample_from_intention(state, 'profit', num_samples=10)

# 获取所有目的性分布
distributions = world_model.get_intention_distributions(state)
```

### 4. 交易策略生成
```python
from strategies.profit_strategy import ProfitStrategy
from strategies.hft_strategy import HFTStrategy
from strategies.bottom_fishing import BottomFishingStrategy
# ... 其他策略

strategies = [
    ProfitStrategy(),
    HFTStrategy(),
    BottomFishingStrategy(),
    # ... 等等
]

for strategy in strategies:
    signal = strategy.generate_signal(market_data, distributions)
    print(f"{strategy.name}: {signal.action}")
```

### 5. 模拟和回测
```python
from world_model.simulation_engine import SimulationEngine

engine = SimulationEngine(world_model, initial_state)

# 运行单个目的性的模拟
trajectory = engine.run_episode(num_steps=100, intention='profit')

# 比较多个目的性
intentions = ['profit', 'hft_doubling', 'bottom_fishing', 'short_selling']
comparison = engine.compare_intentions(num_steps=100, intentions=intentions)

for intention, stats in comparison.items():
    print(f"{intention}: total_reward={stats['total_reward']:.2f}")
```

### 6. 交易执行
```python
from execution.executor import Executor

executor = Executor(initial_balance=100000)

# 执行买入信号
executor.execute_signal(buy_signal, market_data)

# 更新市场数据
market_data['price'] = 101.0
executor.update_market_data(market_data)

# 执行卖出信号
executor.execute_signal(sell_signal, market_data)

# 获取统计
stats = executor.get_execution_statistics()
print(f"Portfolio Value: ${stats['portfolio_value']:.2f}")
print(f"Portfolio Return: {stats['portfolio_return']:.2%}")
```

## API 端点列表

| 方法 | 端点 | 描述 |
|------|------|------|
| GET | `/health` | 健康检查 |
| POST | `/initialize` | 初始化系统 |
| POST | `/generate_signal` | 生成交易信号 |
| POST | `/get_intention_distributions` | 获取目的性分布 |
| GET | `/causal_graph/nodes` | 获取因果图节点 |
| GET | `/causal_graph/edges` | 获取因果图边 |
| GET | `/causal_graph/feedback_loops` | 获取反馈循环 |
| POST | `/simulate` | 运行模拟 |
| GET | `/executor/statistics` | 获取执行统计 |
| GET | `/executor/trades` | 获取交易历史 |
| GET | `/data/multimodal` | 获取多模态数据 |

## 系统架构

```
DiffWorldFinance
├── 数据层 (Data Layer)
│   ├── 多模态加载器
│   ├── 因果图构建
│   └── 数据预处理
├── 模型层 (Model Layer)
│   ├── 扩散模型
│   ├── 因果编码器
│   └── 目的性分布
├── 策略层 (Strategy Layer)
│   ├── 基础策略框架
│   └── 8种具体策略
├── 执行层 (Execution Layer)
│   ├── 风险管理
│   ├── 仓位管理
│   └── 执行引擎
├── 世界模型层 (World Model Layer)
│   ├── 因果世界模型
│   └── 模拟引擎
└── API层 (API Layer)
    └── FastAPI服务器
```

## 配置文件

编辑 `config/config.yaml` 调整系统参数：

```yaml
model:
  input_dim: 20
  hidden_dim: 128
  num_steps: 1000
  device: cpu

strategy:
  risk_limit: 0.03
  max_position_size: 0.1
  max_daily_loss: 0.02

execution:
  initial_balance: 100000
  max_positions: 10
  slippage: 0.001
```

## 文件说明

| 文件 | 说明 |
|------|------|
| `main.py` | 主程序，演示系统完整功能 |
| `requirements.txt` | Python依赖列表 |
| `README.md` | 详细文档 |
| `QUICKSTART.md` | 本文件 |
| `config/config.yaml` | 系统配置文件 |

## 下一步

1. **自定义策略**: 继承 `BaseStrategy` 创建新策略
2. **扩展模型**: 在 `IntentionDistribution` 中添加新的目的性
3. **集成数据**: 连接真实市场数据源
4. **部署服务**: 使用Docker容器化部署API服务
5. **性能优化**: 使用GPU加速扩散模型推理

## 支持

如有问题，请查看 `README.md` 或提交Issue。
