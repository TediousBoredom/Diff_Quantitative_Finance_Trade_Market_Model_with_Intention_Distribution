from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Optional
import numpy as np
import torch

from data.multimodal_loader import MultimodalDataLoader
from data.causal_graph import CausalGraphBuilder
from strategies.profit_strategy import ProfitStrategy
from execution.executor import Executor
from world_model.causal_world_model import CausalWorldModel
from world_model.simulation_engine import SimulationEngine


app = FastAPI(title="DiffWorldFinance", version="1.0.0")

data_loader = MultimodalDataLoader()
causal_graph = CausalGraphBuilder()
causal_graph.build_temporal_causal_graph()
executor = Executor()
world_model = None
simulation_engine = None


class MarketDataRequest(BaseModel):
    """市场数据请求"""
    symbol: str
    price: float
    returns: float
    volatility: float
    volume: float
    bid_ask_spread: float
    order_flow: float
    atr: float
    correlation: Optional[float] = 0.0


class SignalResponse(BaseModel):
    """信号响应"""
    action: str
    confidence: float
    target_price: float
    stop_loss: float
    take_profit: float
    position_size: float


@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}


@app.post("/initialize")
async def initialize():
    """初始化系统"""
    global world_model, simulation_engine
    
    try:
        world_model = CausalWorldModel(input_dim=20, hidden_dim=128)
        initial_state = np.random.randn(20)
        simulation_engine = SimulationEngine(world_model, initial_state)
        
        return {"status": "initialized", "message": "System initialized successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate_signal")
async def generate_signal(market_data: MarketDataRequest):
    """生成交易信号"""
    try:
        data = {
            'symbol': market_data.symbol,
            'price': market_data.price,
            'returns': market_data.returns,
            'volatility': market_data.volatility,
            'volume': market_data.volume,
            'bid_ask_spread': market_data.bid_ask_spread,
            'order_flow': market_data.order_flow,
            'atr': market_data.atr,
            'correlation': market_data.correlation,
            'price_history': [market_data.price],
            'entry_price': market_data.price
        }
        
        if world_model is None:
            raise HTTPException(status_code=400, detail="System not initialized")
        
        state = np.array([
            market_data.price, market_data.returns, market_data.volatility,
            market_data.volume, market_data.bid_ask_spread, market_data.order_flow,
            market_data.atr, market_data.correlation
        ] + [0] * 12)
        
        intention_dists = world_model.get_intention_distributions(state)
        
        strategy = ProfitStrategy()
        signal = strategy.generate_signal(data, intention_dists)
        
        return SignalResponse(
            action=signal.action,
            confidence=signal.confidence,
            target_price=signal.target_price,
            stop_loss=signal.stop_loss,
            take_profit=signal.take_profit,
            position_size=signal.position_size
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/get_intention_distributions")
async def get_intention_distributions(market_data: MarketDataRequest):
    """获取目的性分布"""
    try:
        if world_model is None:
            raise HTTPException(status_code=400, detail="System not initialized")
        
        state = np.array([
            market_data.price, market_data.returns, market_data.volatility,
            market_data.volume, market_data.bid_ask_spread, market_data.order_flow,
            market_data.atr, market_data.correlation
        ] + [0] * 12)
        
        distributions = world_model.get_intention_distributions(state)
        
        result = {}
        for intention, dist in distributions.items():
            result[intention] = {
                'mean': float(dist['mean'][0]) if isinstance(dist['mean'], torch.Tensor) else float(dist['mean']),
                'std': float(dist['std'][0]) if isinstance(dist['std'], torch.Tensor) else float(dist['std'])
            }
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/causal_graph/nodes")
async def get_causal_graph_nodes():
    """获取因果图节点"""
    try:
        nodes = list(causal_graph.graph.nodes())
        return {"nodes": nodes}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/causal_graph/edges")
async def get_causal_graph_edges():
    """获取因果图边"""
    try:
        edges = []
        for u, v, data in causal_graph.graph.edges(data=True):
            edges.append({
                'source': u,
                'target': v,
                'weight': data.get('weight', 0),
                'lag': data.get('lag', 0)
            })
        return {"edges": edges}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/causal_graph/feedback_loops")
async def get_feedback_loops():
    """获取反馈循环"""
    try:
        loops = causal_graph.detect_feedback_loops()
        return {"feedback_loops": loops}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/simulate")
async def simulate(num_steps: int = 100, intention: str = "profit"):
    """运行模拟"""
    try:
        if simulation_engine is None:
            raise HTTPException(status_code=400, detail="System not initialized")
        
        trajectory = simulation_engine.run_episode(num_steps, intention)
        stats = simulation_engine.get_trajectory_statistics()
        
        return {
            "intention": intention,
            "num_steps": len(trajectory),
            "statistics": stats
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/executor/statistics")
async def get_executor_statistics():
    """获取执行器统计"""
    try:
        stats = executor.get_execution_statistics()
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/executor/trades")
async def get_trade_history():
    """获取交易历史"""
    try:
        return {"trades": executor.trade_history}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/data/multimodal")
async def get_multimodal_data(n_samples: int = 1000):
    """获取多模态数据"""
    try:
        data = data_loader.load_multimodal_data(n_samples)
        aligned = data_loader.align_modalities(data)
        
        return {
            "n_samples": n_samples,
            "aligned_features_shape": list(aligned.shape),
            "sample": aligned[:5].tolist()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
