# API guide

Swagger UI at http://127.0.0.1:8000/docs. Use Swagger's schema for current payload/response details.

| Method | Route | Purpose |
|---|---|---|
| GET | /health | Health/mode |
| GET | /api/overview | Overview |
| GET | /api/market/universe | Symbols |
| GET | /api/market/bars/{symbol} | OHLCV |
| POST | /api/market/bars | Import bars |
| POST | /api/market/yahoo/sync | History sync |
| GET | /api/signals | Scanner (strategy/minimum_score) |
| GET | /api/risk/size | Position sizing |
| GET | /api/paper/portfolio | Paper portfolio/ledger |
| POST | /api/paper/buy | Paper BUY |
| POST | /api/paper/sell/{symbol} | Paper SELL |
| POST | /api/paper/auto-trade | Scanner paper execution |
| POST | /api/paper/manage | Exit management |
| POST | /api/backtest | Backtest |
| GET | /api/backtest/history | Backtest records |
| GET | /api/system/config | Public configuration |
| POST | /api/telegram/test | Telegram test |

Examples:
```bash
curl http://127.0.0.1:8000/health
curl "http://127.0.0.1:8000/api/signals?strategy=MOMENTUM"
curl http://127.0.0.1:8000/api/paper/portfolio
```
Payload schemas may change; use the interactive Swagger docs' Try it out feature.

No live-broker routes exist.
