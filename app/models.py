from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field


class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class Order(BaseModel):
    agent_name: str
    side: OrderSide
    size: float = Field(..., gt=0)
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class Candle(BaseModel):
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float


class NewsHeadline(BaseModel):
    headline: str = Field(..., min_length=3, max_length=280)


class MarketShock(BaseModel):
    headline: str
    sentiment_score: float = Field(..., ge=-1.0, le=1.0)
    volatility_multiplier: float = Field(..., ge=1.0)
    summary: str


class AgentMessage(BaseModel):
    agent_name: str
    stance: str
    rationale: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)