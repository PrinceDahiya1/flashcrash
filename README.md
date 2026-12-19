# FlashCrash: Multi-Agent Market Arena

> **Status: Active Development (Phase 1 — Core Architecture & API Scaffolding)**  
> This repository is currently in early active development. Core FastAPI routing, Pydantic schemas, and modular stubs for the Automated Market Maker, autonomous trading agents, and LLM sentiment pipeline are initialized.

**FlashCrash** is a real-time, interactive market simulation platform where autonomous AI trading personas react to live liquidity shifts and custom breaking-news headlines. Built on an asynchronous **FastAPI** and **WebSockets** backend, the engine pairs algorithmic market-making mathematics with **LLM-powered NLP sentiment analysis** to simulate flash crashes, volatility spikes, and multi-agent market debates in the browser.

---

## System Architecture

```text
[ User Breaking News Input ]
             │
             ▼ (POST /api/news)
┌──────────────────────────────────────────────────────────┐
│                 FastAPI Async Backend                    │
│                                                          │
│  ┌───────────────────────┐    ┌───────────────────────┐  │
│  │ LLM Sentiment Engine  │───>│  Multi-Agent Arena    │  │
│  │ (Headline -> Shock    │    │  • The Quant          │  │
│  │  Vector & Rationale)  │    │  • The Contrarian     │  │
│  └───────────────────────┘    │  • The Risk Manager   │  │
│              │                │  • Momentum YOLO Bot  │  │
│              ▼                └───────────┬───────────┘  │
│  ┌────────────────────────────────────────▼───────────┐  │
│  │       Automated Market Maker (AMM) Engine          │  │
│  │   Non-Linear Liquidity Curve & OHLC Aggregation    │  │
│  └────────────────────────┬───────────────────────────┘  │
└───────────────────────────┼──────────────────────────────┘
                            │ (WebSocket Stream: /ws/market)
                            ▼
          [ Live Browser Trading Floor Dashboard ]
   (Candlestick Chart • Agent Debate Feed • PnL Leaderboard)