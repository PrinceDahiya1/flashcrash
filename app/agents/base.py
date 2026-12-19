from abc import ABC, abstractmethod
from typing import Optional
from app.models import AgentMessage, MarketShock, Order


class BaseTraderAgent(ABC):
    """Abstract interface for autonomous trading agents in the FlashCrash arena."""

    def __init__(self, name: str, starting_cash: float = 100_000.0) -> None:
        self.name = name
        self.cash = starting_cash
        self.inventory = 0.0

    @abstractmethod
    async def evaluate_market(self, current_price: float, price_history: list[float]) -> Optional[Order]:
        """Analyze current market state and optionally emit a buy/sell order."""

    @abstractmethod
    async def react_to_news(self, shock: MarketShock) -> AgentMessage:
        """Generate persona-specific reasoning in response to a breaking news shock."""