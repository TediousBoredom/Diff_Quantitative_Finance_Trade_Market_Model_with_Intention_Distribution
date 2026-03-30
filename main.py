#!/usr/bin/env python
"""
DiffWorldFinance 主程序
演示系统的完整功能
"""

import numpy as np
import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))

from data.multimodal_loader import MultimodalDataLoader
from data.causal_graph import CausalGraphBuilder
from data.data_preprocessor import DataPreprocessor
from models.diffusion_model import DiffusionModel
from models.intention_distribution import IntentionDistribution
from strategies.profit_strategy import ProfitStrategy
from strategies.hft_strategy import HFTStrategy
from strategies.bottom_fishing import BottomFishingStrategy
from strategies.short_selling import ShortSellingStrategy
from strategies.trend_following import TrendFollowingStrategy
from strategies.hedging import HedgingStrategy
from strategies.momentum import MomentumStrategy
from strategies.take_profit import TakeProfitStrategy
from execution.executor import Executor
from world_model.causal_world_model import CausalWorldModel
from world_model.simulation_engine import SimulationEngine


def main():
    """主函数"""
    print("=" * 80)
    print("DiffWorldFinance - 基于扩散模型的金融市场多模态因果世界模型")
    print("=" * 80)
    
    # 1. 加载多模态数据
    print("\n[1] 加载多模态数据...")
    loader = MultimodalDataLoader()
    data = loader.load_multimodal_data(n_samples=1000)
    aligned_data = loader.align_modalities(data)
    print(f"✓ 加载完成: {aligned_data.shape}")
    
    # 2. 构建因果图
    print("\n[2] 构建因果结构...")
    causal_graph = CausalGraphBuilder()
    causal_graph.build_temporal_causal_graph()
    print(f"✓ 因果图节点数: {len(causal_graph.graph.nodes())}")
    print(f"✓ 因果图边数: {len(causal_graph.graph.edges())}")
    
    # 检测反馈循环
    feedback_loops = causal_graph.detect_feedback_loops()
    print(f"✓ 检测到反馈循环: {len(feedback_loops)}")
    
    # 3. 初始化世界模型
    print("\n[3] 初始化因果世界模型...")
    world_model = CausalWorldModel(input_dim=20, hidden_dim=128)
    print("✓ 世界模型初始化完成")
    
    # 4. 测试目的性分布
    print("\n[4] 测试目的性分布...")
    test_state = aligned_data[0]
    distributions = world_model.get_intention_distributions(test_state)
    print(f"✓ 生成了 {len(distributions)} 种目的性分布:")
    for intention, dist in distributions.items():
        mean = dist['mean'][0] if hasattr(dist['mean'], '__getitem__') else dist['mean']
        std = dist['std'][0] if hasattr(dist['std'], '__getitem__') else dist['std']
        print(f"  - {intention}: mean={mean:.4f}, std={std:.4f}")
    
    # 5. 生成交易信号
    print("\n[5] 生成交易信号...")
    strategies = [
        ('盈利策略', ProfitStrategy()),
        ('高频翻倍', HFTStrategy()),
        ('抄底策略', BottomFishingStrategy()),
        ('做空策略', ShortSellingStrategy()),
        ('趋势跟踪', TrendFollowingStrategy()),
        ('对冲策略', HedgingStrategy()),
        ('动量策略', MomentumStrategy()),
        ('止盈策略', TakeProfitStrategy())
    ]
    
    market_data = {
        'symbol': 'TEST',
        'price': 100.0,
        'returns': 0.01,
        'volatility': 0.02,
        'volume': 1000000,
        'bid_ask_spread': 0.01,
        'order_flow': 500,
        'atr': 1.5,
        'correlation': 0.5,
        'price_history': [100.0],
        'entry_price': 100.0
    }
    
    for strategy_name, strategy in strategies:
        signal = strategy.generate_signal(market_data, distributions)
        print(f"  {strategy_name:12} -> {signal.action:5} (confidence: {signal.confidence:.2f})")
    
    # 6. 运行模拟
    print("\n[6] 运行多目的性模拟...")
    initial_state = aligned_data[0]
    simulation_engine = SimulationEngine(world_model, initial_state)
    
    intentions = ['profit', 'hft_doubling', 'bottom_fishing', 'short_selling', 
                  'trend_following', 'hedging', 'momentum', 'take_profit']
    
    comparison = simulation_engine.compare_intentions(num_steps=50, intentions=intentions)
    
    print("\n模拟结果对比:")
    print(f"{'目的性':<15} {'总奖励':<12} {'平均奖励':<12} {'最大奖励':<12}")
    print("-" * 51)
    for intention, stats in comparison.items():
        print(f"{intention:<15} {stats['total_reward']:<12.4f} {stats['avg_reward']:<12.4f} {stats['max_reward']:<12.4f}")
    
    # 7. 执行交易
    print("\n[7] 执行交易...")
    executor = Executor(initial_balance=100000)
    
    # 执行买入
    buy_signal = strategies[0][1].generate_signal(market_data, distributions)
    executor.execute_signal(buy_signal, market_data)
    
    # 更新市场数据
    market_data['price'] = 101.0
    executor.update_market_data(market_data)
    
    # 执行卖出
    sell_signal = strategies[0][1].generate_signal(market_data, distributions)
    executor.execute_signal(sell_signal, market_data)
    
    # 获取统计
    exec_stats = executor.get_execution_statistics()
    print(f"✓ 投资组合价值: ${exec_stats['portfolio_value']:.2f}")
    print(f"✓ 投资组合收益: {exec_stats['portfolio_return']:.2%}")
    print(f"✓ 总交易数: {exec_stats['total_trades']}")
    print(f"✓ 总损益: ${exec_stats['total_pnl']:.2f}")
    
    # 8. 因果分析
    print("\n[8] 因果分析...")
    causal_strength = world_model.compute_causal_effect('trading_volume', 'finance_price')
    print(f"✓ 交易量 -> 价格 的因果强度: {causal_strength:.4f}")
    
    causal_path = world_model.get_causal_path('trading_order_flow', 'finance_volatility')
    if causal_path:
        print(f"✓ 订单流 -> 波动率 的因果路径: {' -> '.join(causal_path)}")
    
    print("\n" + "=" * 80)
    print("演示完成！")
    print("=" * 80)


if __name__ == "__main__":
    main()
