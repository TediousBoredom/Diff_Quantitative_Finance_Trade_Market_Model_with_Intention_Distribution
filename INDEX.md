# DiffWorldFinance 文件索引

## 📑 快速导航

### 🎯 开始阅读
1. **OVERVIEW.md** ← 从这里开始！项目概览和快速导航
2. **QUICKSTART.md** ← 快速开始指南和代码示例
3. **README.md** ← 详细系统文档

### 📊 项目信息
- **PROJECT_SUMMARY.md** - 项目总结和技术细节
- **COMPLETION_CHECKLIST.md** - 完成清单和功能验证

---

## 📁 文件结构详解

### 数据层 (`data/`)
```
data/
├── __init__.py                 # 模块初始化
├── multimodal_loader.py        # 多模态数据加载 (145行)
│   ├── FinanceModality         # 金融模态数据结构
│   ├── TradingModality         # 交易模态数据结构
│   ├── CorporateModality       # 企业模态数据结构
│   └── MultimodalDataLoader    # 数据加载器
├── data_preprocessor.py        # 数据预处理 (97行)
│   └── DataPreprocessor        # 数据预处理工具
└── causal_graph.py             # 因果图构建 (146行)
    ├── CausalEdge             # 因果边数据结构
    └── CausalGraphBuilder     # 因果图构建器
```

**关键功能**:
- 生成合成金融、交易、企业数据
- 多模态对齐到统一时间轴
- 数据归一化、异常值处理
- 因果图构建和分析
- 反馈循环检测

### 模型层 (`models/`)
```
models/
├── __init__.py                 # 模块初始化
├── diffusion_model.py          # 扩散模型 (105行)
│   └── DiffusionModel          # PyTorch扩散模型
├── causal_encoder.py           # 因果编码器 (103行)
│   └── CausalEncoder           # 多模态因果编码器
└── intention_distribution.py   # 目的性分布 (157行)
    └── IntentionDistribution   # 8种目的性分布
```

**关键功能**:
- 前向/反向扩散过程
- 条件生成机制
- 多模态编码
- 8种目的性分布建模
- 采样和概率计算

### 策略层 (`strategies/`)
```
strategies/
├── __init__.py                 # 模块初始化
├── base_strategy.py            # 基础策略框架 (76行)
│   ├── Signal                  # 交易信号数据结构
│   └── BaseStrategy            # 基础策略类
├── profit_strategy.py          # 盈利策略 (52行)
├── hft_strategy.py             # 高频翻倍策略 (58行)
├── bottom_fishing.py           # 抄底策略 (59行)
├── short_selling.py            # 做空策略 (59行)
├── trend_following.py          # 趋势跟踪策略 (62行)
├── hedging.py                  # 对冲策略 (52行)
├── momentum.py                 # 动量策略 (56行)
└── take_profit.py              # 止盈策略 (59行)
```

**关键功能**:
- 8种具体策略实现
- 信号生成和验证
- 仓位大小计算
- 止损和止盈管理

### 执行层 (`execution/`)
```
execution/
├── __init__.py                 # 模块初始化
├── risk_manager.py             # 风险管理 (86行)
│   ├── RiskMetrics             # 风险指标数据结构
│   └── RiskManager             # 风险管理器
├── position_manager.py         # 仓位管理 (122行)
│   ├── Position                # 头寸数据结构
│   └── PositionManager         # 仓位管理器
└── executor.py                 # 交易执行 (147行)
    └── Executor                # 交易执行引擎
```

**关键功能**:
- VaR/CVaR计算
- 夏普比率、最大回撤计算
- 仓位开平管理
- 止损止盈检查
- 交易执行和统计

### 世界模型层 (`world_model/`)
```
world_model/
├── __init__.py                 # 模块初始化
├── causal_world_model.py       # 因果世界模型 (99行)
│   └── CausalWorldModel        # 因果世界模型
└── simulation_engine.py        # 模拟引擎 (141行)
    ├── SimulationStep          # 模拟步骤记录
    └── SimulationEngine        # 多目的性模拟引擎
```

**关键功能**:
- 状态编码和预测
- 目的性分布获取
- 条件采样
- 多目的性模拟
- 轨迹记录和分析

### API层 (`api/`)
```
api/
├── __init__.py                 # 模块初始化
└── server.py                   # FastAPI服务器 (234行)
    ├── MarketDataRequest       # 请求数据结构
    ├── SignalResponse          # 响应数据结构
    └── 11个API端点
```

**API端点**:
- `GET /health` - 健康检查
- `POST /initialize` - 系统初始化
- `POST /generate_signal` - 生成交易信号
- `POST /get_intention_distributions` - 获取目的性分布
- `GET /causal_graph/nodes` - 获取因果图节点
- `GET /causal_graph/edges` - 获取因果图边
- `GET /causal_graph/feedback_loops` - 获取反馈循环
- `POST /simulate` - 运行模拟
- `GET /executor/statistics` - 获取执行统计
- `GET /executor/trades` - 获取交易历史
- `GET /data/multimodal` - 获取多模态数据

### 配置和主程序
```
├── config/
│   └── config.yaml             # 系统配置文件
├── main.py                     # 演示程序 (157行)
├── requirements.txt            # Python依赖列表
└── [文档文件]
    ├── README.md               # 详细文档 (308行)
    ├── QUICKSTART.md           # 快速指南 (339行)
    ├── PROJECT_SUMMARY.md      # 项目总结 (314行)
    ├── COMPLETION_CHECKLIST.md # 完成清单 (287行)
    ├── OVERVIEW.md             # 项目概览 (287行)
    └── INDEX.md                # 本文件
```

---

## 🔍 按功能查找

### 我想...

#### 了解系统
- 📖 阅读 `OVERVIEW.md` - 项目概览
- 📖 阅读 `README.md` - 详细文档
- 📖 阅读 `PROJECT_SUMMARY.md` - 技术细节

#### 快速开始
- 🚀 查看 `QUICKSTART.md` - 快速启动指南
- 🚀 运行 `python main.py` - 演示程序
- 🚀 查看 `main.py` - 代码示例

#### 加载数据
- 📂 查看 `data/multimodal_loader.py`
- 📂 查看 `data/data_preprocessor.py`

#### 构建因果图
- 🔗 查看 `data/causal_graph.py`

#### 使用扩散模型
- 🧠 查看 `models/diffusion_model.py`
- 🧠 查看 `models/causal_encoder.py`

#### 获取目的性分布
- 📊 查看 `models/intention_distribution.py`

#### 生成交易信号
- 📈 查看 `strategies/` 目录
- 📈 查看 `strategies/base_strategy.py` - 基础框架

#### 管理风险
- ⚠️ 查看 `execution/risk_manager.py`

#### 管理仓位
- 💼 查看 `execution/position_manager.py`

#### 执行交易
- ⚡ 查看 `execution/executor.py`

#### 运行模拟
- 🎮 查看 `world_model/simulation_engine.py`

#### 使用API
- 🌐 查看 `api/server.py`
- 🌐 查看 `README.md` 的API部分

#### 配置系统
- ⚙️ 编辑 `config/config.yaml`

---

## 📊 代码统计

| 类别 | 数量 | 文件 |
|------|------|------|
| 数据层 | 388行 | 3个 |
| 模型层 | 365行 | 3个 |
| 策略层 | 500+行 | 9个 |
| 执行层 | 355行 | 3个 |
| 世界模型 | 240行 | 2个 |
| API层 | 234行 | 1个 |
| 主程序 | 157行 | 1个 |
| 文档 | 1500+行 | 5个 |
| **总计** | **2000+行** | **30+个** |

---

## 🎯 学习路径

### 初级 (了解系统)
1. 阅读 `OVERVIEW.md`
2. 阅读 `QUICKSTART.md`
3. 运行 `python main.py`

### 中级 (使用系统)
1. 阅读 `README.md`
2. 查看 `main.py` 代码
3. 尝试修改 `config/config.yaml`
4. 运行API服务

### 高级 (扩展系统)
1. 阅读 `PROJECT_SUMMARY.md`
2. 研究各个模块的源代码
3. 创建自定义策略
4. 集成真实数据

---

## 🔗 快速链接

### 文档
- [项目概览](OVERVIEW.md)
- [快速开始](QUICKSTART.md)
- [详细文档](README.md)
- [项目总结](PROJECT_SUMMARY.md)
- [完成清单](COMPLETION_CHECKLIST.md)

### 核心模块
- [数据层](data/)
- [模型层](models/)
- [策略层](strategies/)
- [执行层](execution/)
- [世界模型](world_model/)
- [API服务](api/)

### 配置和主程序
- [配置文件](config/config.yaml)
- [演示程序](main.py)
- [依赖列表](requirements.txt)

---

## 💡 常见问题

**Q: 从哪里开始？**
A: 从 `OVERVIEW.md` 开始，然后按照学习路径进行。

**Q: 如何运行演示？**
A: 运行 `python main.py`

**Q: 如何启动API服务？**
A: 运行 `cd api && python -m uvicorn server:app --reload`

**Q: 如何创建自定义策略？**
A: 继承 `strategies/base_strategy.py` 中的 `BaseStrategy` 类。

**Q: 如何集成真实数据？**
A: 修改 `data/multimodal_loader.py` 中的数据加载函数。

---

**DiffWorldFinance** - 基于扩散模型的金融市场多模态因果世界模型

**版本**: 1.0.0 | **状态**: ✅ 完成 | **最后更新**: 2026年3月30日
