from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from app.engine.amm import AutomatedMarketMaker
from app.models import NewsHeadline

app = FastAPI(
    title="FlashCrash: Multi-Agent Market Arena",
    description="Real-time AI multi-agent trading simulator powered by FastAPI and WebSockets.",
    version="0.1.0-alpha",
)

market_maker = AutomatedMarketMaker()


@app.get("/health")
async def health_check() -> dict[str, str | float]:
    """Basic service health and current simulated market price."""
    return {
        "status": "active-development",
        "current_price": market_maker.current_price,
    }


@app.post("/api/news", status_code=202)
async def inject_news_headline(payload: NewsHeadline) -> dict[str, str]:
    """Endpoint stub for submitting custom breaking-news headlines to the LLM shock pipeline."""
    return {
        "status": "queued_stub",
        "headline": payload.headline,
        "detail": "LLM sentiment analysis and agent debate broadcast scheduled for Phase 4.",
    }


@app.websocket("/ws/market")
async def market_stream(websocket: WebSocket) -> None:
    """Persistent WebSocket stream for live candlestick ticks and multi-agent debate events."""
    await websocket.accept()
    try:
        await websocket.send_json(
            {
                "type": "connection_ack",
                "status": "connected",
                "current_price": market_maker.current_price,
            }
        )
        while True:
            _ = await websocket.receive_text()
    except WebSocketDisconnect:
        pass