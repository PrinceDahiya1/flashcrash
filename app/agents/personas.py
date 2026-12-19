from typing import Optional
from app.agents.base import BaseTraderAgent
from app.models import AgentMessage, MarketShock, Order


class QuantAgent(BaseTraderAgent):
    """Trades mean-reversion signals using rolling Z-scores."""

    def __init__(self) -> None:
        super().__init__(name="The Quant")

    async def evaluate_market(self, current_price: float, price_history: list[float]) -> Optional[Order]:
        raise NotImplementedError("Z-score mean-reversion logic scheduled for Phase 3.")

    async def react_to_news(self, shock: MarketShock) -> AgentMessage:
        raise NotImplementedError("Agent commentary generation scheduled for Phase 4.")


class ContrarianAgent(BaseTraderAgent):
    """Fades sudden volume spikes and overextended price moves."""

    def __init__(self) -> None:
        super().__init__(name="The Contrarian")

    async def evaluate_market(self, current_price: float, price_history: list[float]) -> Optional[Order]:
        raise NotImplementedError("Volume-fade strategy scheduled for Phase 3.")

    async def react_to_news(self, shock: MarketShock) -> AgentMessage:
        raise NotImplementedError("Agent commentary generation scheduled for Phase 4.")


class RiskManagerAgent(BaseTraderAgent):
    """Enforces strict drawdown limits and hedges tail-risk exposure."""

    def __init__(self) -> None:
        super().__init__(name="The Risk Manager")

    async def evaluate_market(self, current_price: float, price_history: list[float]) -> Optional[Order]:
        raise NotImplementedError("Drawdown-cap enforcement scheduled for Phase 3.")

    async def react_to_news(self, shock: MarketShock) -> AgentMessage:
        raise NotImplementedError("Agent commentary generation scheduled for Phase 4.")


class MomentumAgent(BaseTraderAgent):
    """Chases directional breakouts and amplifies high-volatility trends."""

    def __init__(self) -> None:
        super().__init__(name="Momentum YOLO Bot")

    async def evaluate_market(self, current_price: float, price_history: list[float]) -> Optional[Order]:
        raise NotImplementedError("Breakout-chasing strategy scheduled for Phase 3.")

    async def react_to_news(self, shock: MarketShock) -> AgentMessage:
        raise NotImplementedError("Agent commentary generation scheduled for Phase 4.")