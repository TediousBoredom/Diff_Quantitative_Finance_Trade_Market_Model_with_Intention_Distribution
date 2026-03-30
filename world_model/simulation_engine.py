import numpy as np
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from .causal_world_model import CausalWorldModel


@dataclass
class SimulationStep:
    """模拟步骤"""
    step: int
    state: np.ndarray
    action: np.ndarray
    next_state: np.ndarray
    reward: float
    intention: str


class SimulationEngine:
    """模拟引擎"""
    
    def __init__(self, world_model: CausalWorldModel, initial_state: np.ndarray):
        self.world_model = world_model
        self.current_state = initial_state
        self.step_count = 0
        self.trajectory = []
    
    def step(self, action: np.ndarray, intention: str = 'profit') -> Tuple[np.ndarray, float, bool]:
        """执行一步模拟"""
        # 预测下一个状态
        next_state = self.world_model.predict_next_state(self.current_state, action)
        
        # 计算奖励
        reward = self._compute_reward(self.current_state, action, next_state, intention)
        
        # 记录步骤
        step_record = SimulationStep(
            step=self.step_count,
            state=self.current_state.copy(),
            action=action.copy(),
            next_state=next_state.copy(),
            reward=reward,
            intention=intention
        )
        self.trajectory.append(step_record)
        
        # 更新状态
        self.current_state = next_state
        self.step_count += 1
        
        # 检查是否完成
        done = self.step_count >= 1000
        
        return next_state, reward, done
    
    def _compute_reward(self, state: np.ndarray, action: np.ndarray, 
                       next_state: np.ndarray, intention: str) -> float:
        """计算奖励"""
        # 基于目的性的奖励函数
        price_change = next_state[0] - state[0] if len(next_state) > 0 else 0
        
        if intention == 'profit':
            reward = price_change * 100
        elif intention == 'hft_doubling':
            reward = price_change * 200 if abs(price_change) > 0.01 else -0.1
        elif intention == 'bottom_fishing':
            reward = -price_change * 50 if price_change < 0 else -0.1
        elif intention == 'short_selling':
            reward = -price_change * 50 if price_change > 0 else -0.1
        elif intention == 'trend_following':
            reward = price_change * 100 if abs(price_change) > 0.005 else -0.05
        elif intention == 'hedging':
            reward = -abs(price_change) * 50
        elif intention == 'momentum':
            reward = price_change * 150 if abs(price_change) > 0.01 else -0.1
        elif intention == 'take_profit':
            reward = price_change * 100 if price_change > 0 else -0.2
        else:
            reward = 0.0
        
        return reward
    
    def reset(self, initial_state: np.ndarray):
        """重置模拟"""
        self.current_state = initial_state
        self.step_count = 0
        self.trajectory = []
    
    def run_episode(self, num_steps: int, intention: str = 'profit') -> List[SimulationStep]:
        """运行一个完整的模拟回合"""
        for _ in range(num_steps):
            # 从目的性分布采样行动
            action = self.world_model.sample_from_intention(self.current_state, intention, 1)[0]
            
            # 执行步骤
            next_state, reward, done = self.step(action, intention)
            
            if done:
                break
        
        return self.trajectory
    
    def run_multi_intention_simulation(self, num_steps: int, intentions: List[str]) -> Dict[str, List[SimulationStep]]:
        """运行多目的性模拟"""
        results = {}
        
        for intention in intentions:
            self.reset(self.current_state)
            trajectory = self.run_episode(num_steps, intention)
            results[intention] = trajectory
        
        return results
    
    def get_trajectory_statistics(self) -> Dict:
        """获取轨迹统计"""
        if not self.trajectory:
            return {}
        
        rewards = [step.reward for step in self.trajectory]
        
        return {
            'total_steps': len(self.trajectory),
            'total_reward': sum(rewards),
            'avg_reward': np.mean(rewards),
            'max_reward': max(rewards),
            'min_reward': min(rewards),
            'std_reward': np.std(rewards)
        }
    
    def compare_intentions(self, num_steps: int, intentions: List[str]) -> Dict:
        """比较不同目的性的表现"""
        initial_state = self.current_state.copy()
        comparison = {}
        
        for intention in intentions:
            self.reset(initial_state)
            trajectory = self.run_episode(num_steps, intention)
            stats = self.get_trajectory_statistics()
            comparison[intention] = stats
        
        return comparison
