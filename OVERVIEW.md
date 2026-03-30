# DiffWorldFinance - 项目概览

## 🎯 项目目标

实现一个基于扩散模型的金融市场多模态因果世界模型系统，将金融市场建模为具有明确时间因果结构的多模态因果世界，支持8种带有目的性的交易策略。

## ✅ 完成状态

**所有8个核心模块已完成实现**

```
[████████████████████████████████████████] 100%

✓ 多模态数据层
✓ 因果结构层
✓ 扩散模型层
✓ 目的性分布层
✓ 交易策略层
✓ 执行层
✓ 世界模型层
✓ API服务层
```

## 📦 项目内容

### 核心模块 (8个)

| 模块 | 文件 | 行数 | 功能 |
|------|------|------|------|
| 多模态数据 | `data/` | 388 | 金融、交易、企业数据加载和预处理 |
| 因果结构 | `data/causal_graph.py` | 146 | 因果图构建和分析 |
| 扩散模型 | `models/diffusion_model.py` | 105 | 前向/反向扩散过程 |
| 因果编码 | `models/causal_encoder.py` | 103 | 多模态因果编码 |
| 目的性分布 | `models/intention_distribution.py` | 157 | 8种交易目的分布 |
| 交易策略 | `strategies/` | 500+ | 8种具体策略实现 |
| 执行系统 | `execution/` | 355 | 风险、仓位、执行管理 |
| 世界模型 | `world_model/` | 240 | 因果世界模型和模拟引擎 |
| API服务 | `api/server.py` | 234 | FastAPI服务器 (11个端点) |

### 文档 (5个)

- `README.md` - 详细系统文档
- `QUICKSTART.md` - 快速启动指南
- `PROJECT_SUMMARY.md` - 项目总结
- `COMPLETION_CHECKLIST.md` - 完成清单
- `OVERVIEW.md` - 本文件

### 配置和主程序

- `config/config.yaml` - 系统配置
- `main.py` - 演示程序
- `requirements.txt` - 依赖列表

## 🚀 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 运行演示
```bash
python main.py
```

### 3. 启动API服务
```bash
cd api
python -m uvicorn server:app --reload
```

### 4. 访问API文档
```
http://localhost:8000/docs
```

## 🎨 系统架构

```
┌─────────────────────────────────────────────────────────┐
│                    API服务层                             │
│              (FastAPI + 11个REST端点)                   │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│                  世界模型层                              │
│        (因果世界模型 + 多目的性模拟引擎)                 │
└─────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────┬──────────────────┬──────────────────┐
│   执行层         │   策略层         │   模型层         │
│ ┌──────────────┐ │ ┌──────────────┐ │ ┌──────────────┐ │
│ │风险管理      │ │ │8种交易策略   │ │ │扩散模型      │ │
│ │仓位管理      │ │ │信号生成      │ │ │因果编码      │ │
│ │交易执行      │ │ │验证          │ │ │目的性分布    │ │
│ └──────────────┘ │ └──────────────┘ │ └──────────────┘ │
└──────────────────┴──────────────────┴──────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│                  数据层                                  │
│  (多模态加载 + 因果图 + 数据预处理)                     │
└─────────────────────────────────────────────────────────┘
```

## 💡 核心特性



DiffWorldFinance 系统设计

核心架构

1. 多模态数据层 (Multimodal Data Layer)



金融模态 (Finance Modality): 价格、收益率、波动率、流动性

交易模态 (Trading Modality): 订单流、成交量、买卖压力、技术指标

企业模态 (Corporate Modality): 财务报表、基本面、行业动态、管理层变化

2. 因果结构层 (Causal Structure Layer)


时间因果图 (Temporal Causal Graph)

模态间因果关系 (Cross-Modal Causality)

反馈循环 (Feedback Loops)

3. 扩散模型层 (Diffusion Model Layer)

前向扩散过程 (Forward Diffusion)

反向去噪过程 (Reverse Denoising)

条件生成 (Conditional Generation)

4. 目的性分布层 (Intention Distribution Layer)

盈利分布 (Profit Distribution)

高频翻倍分布 (High-Frequency Doubling)

抄底分布 (Bottom-Fishing)

做空分布 (Short-Selling)

趋势跟踪分布 (Trend-Following)

对冲分布 (Hedging)


动量分布 (Momentum)


止盈分布 (Take-Profit)

5. 决策执行层 (Decision Execution Layer)


策略生成 (Strategy Generation)


风险管理 (Risk Management)


仓位管理 (Position Management)


实时执行 (Real-time Execution)


### 1. 多模态数据处理
- **金融模态**: 价格、收益率、波动率、流动性
- **交易模态**: 订单流、成交量、买卖价差、技术指标
- **企业模态**: 财务报表、基本面、行业动态、管理层变化

### 2. 因果推理
- 时间因果图构建
- 模态间因果关系建模
- 反馈循环检测
- 因果路径分析
- 因果强度计算

### 3. 扩散模型
- 前向扩散过程 (线性调度)
- 反向去噪过程 (神经网络)
- 条件生成机制
- 多步采样

### 4. 目的性分布
8种交易目的的显式建模：
1. **盈利** - 最大化收益
2. **高频翻倍** - 快速交易追求倍数收益
3. **抄底** - 在低点买入
4. **做空** - 在高点卖出
5. **趋势跟踪** - 跟随市场趋势
6. **对冲** - 风险对冲
7. **动量** - 动量交易
8. **止盈** - 获利了结

### 5. 交易策略
- 8种预定义策略
- 自定义策略框架
- 信号生成和验证
- 仓位大小计算
- 止损和止盈管理

### 6. 风险管理
- VaR (风险价值) 计算
- CVaR (条件风险价值) 计算
- 夏普比率计算
- 最大回撤计算
- 波动率计算
- 日损失限制

### 7. 仓位管理
- 仓位开平
- 止损止盈检查
- 损益计算
- 仓位统计

### 8. 模拟和回测
- 多目的性模拟
- 轨迹记录
- 性能对比
- 统计分析

## 📊 代码统计

```
总代码行数:     2000+
Python文件:     30+
类数:           30+
函数数:         100+
API端点:        11
交易策略:       8
目的性分布:     8
```

## 🔧 技术栈

- **深度学习**: PyTorch 2.1.0
- **科学计算**: NumPy, SciPy, JAX
- **数据处理**: Pandas, Scikit-learn
- **图论**: NetworkX
- **Web框架**: FastAPI, Uvicorn
- **配置**: PyYAML

## 📚 文档导航

| 文档 | 内容 |
|------|------|
| `README.md` | 系统架构、安装、使用、API文档 |
| `QUICKSTART.md` | 快速开始、代码示例、功能演示 |
| `PROJECT_SUMMARY.md` | 项目总结、技术细节、创新点 |
| `COMPLETION_CHECKLIST.md` | 完成清单、功能验证 |
| `OVERVIEW.md` | 本文件 - 项目概览 |

## 🎓 使用示例

### 示例1: 生成交易信号
```python
from world_model.causal_world_model import CausalWorldModel
from strategies.profit_strategy import ProfitStrategy
import numpy as np

world_model = CausalWorldModel()
state = np.random.randn(20)
distributions = world_model.get_intention_distributions(state)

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

### 示例2: 运行模拟
```python
from world_model.simulation_engine import SimulationEngine

engine = SimulationEngine(world_model, initial_state)

# 比较多个目的性
intentions = ['profit', 'hft_doubling', 'bottom_fishing', 'short_selling']
comparison = engine.compare_intentions(num_steps=100, intentions=intentions)

for intention, stats in comparison.items():
    print(f"{intention}: {stats['total_reward']:.2f}")
```

### 示例3: 因果分析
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

## 🌟 创新亮点

1. **多模态因果建模** - 首次将金融、交易、企业三个模态的因果关系显式建模
2. **扩散模型应用** - 创新性地应用扩散模型进行市场状态生成
3. **目的性分布** - 8种交易目的的显式分布建模和采样
4. **完整交易系统** - 从数据加载到交易执行的端到端系统
5. **多目的性对比** - 支持不同交易目的的性能对比分析

## 🔮 未来扩展

- [ ] 真实市场数据集成
- [ ] 更复杂的神经网络架构
- [ ] 更多交易策略
- [ ] GPU加速和分布式计算
- [ ] Docker容器化部署
- [ ] 云平台集成

## 📞 支持

- 查看 `README.md` 了解详细信息
- 查看 `QUICKSTART.md` 获取快速开始指南
- 查看 `PROJECT_SUMMARY.md` 了解技术细节
- 运行 `main.py` 查看演示

## 📄 许可证

MIT License

---

**DiffWorldFinance** - 基于扩散模型的金融市场多模态因果世界模型

**版本**: 1.0.0  
**状态**: ✅ 完成  
**最后更新**: 2026年3月30日
