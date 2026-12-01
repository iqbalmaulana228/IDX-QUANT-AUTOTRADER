# IDX QUANT AUTOTRADER 🇮🇩

Local-first quantitative research, stock screening, backtesting and **paper trading** for Indonesian equities (BEI). Research-first, no profit guarantees.

![Python](https://img.shields.io/badge/Python-3.12%2B-blue) ![FastAPI](https://img.shields.io/badge/API-FastAPI-009688) ![Mode](https://img.shields.io/badge/Execution-PAPER%20ONLY-orange)

## Features
- CSV and optional Yahoo Finance historical OHLCV ingestion; SQLite storage.
- Data validation; EMA20/50/200, RSI14, ATR14, relative volume, returns, resistance and traded value.
- Relative strength versus IHSG and simple market-regime filter.
- Momentum, Pullback and Breakout screening (rule-based hypotheses, not probabilities).
- Backtest: next-session-open entry, estimated fees/slippage, lot sizing, ATR exits, stop-first candle handling, equity curve and metrics.
- Risk-gated paper trading with persistent ledger.
- Daily automation, JSON reports and optional Telegram.
- Dashboard and REST API.

**Paper-only:** no real broker adapter or live order submission route.

## Windows quick start
1. Install Python 3.12+ (enable Add Python to PATH).
2. Extract project to a simple path such as `C:\\IDXQuant`.
3. Run `install.bat`, then `start.bat`.
4. Open http://127.0.0.1:8000.
5. Import/sync history from Data Center, include `IHSG` as benchmark where available.
6. Scan, backtest and review risk; use paper trading only.

See [Indonesian user guide](docs/USER_GUIDE_ID.md), [configuration](docs/CONFIGURATION.md), [API guide](docs/API_GUIDE.md).

## Commands
```powershell
install.bat
start.bat
test.bat
.venv\\Scripts\\python.exe -m app.cli import-csv --directory data/incoming
.venv\\Scripts\\python.exe -m app.cli sync-yahoo --symbols "BBCA,BBRI,TLKM,ASII,IHSG" --period 5y
.venv\\Scripts\\python.exe -m app.cli daily-cycle --symbols "BBCA,BBRI,TLKM,ASII,IHSG" --period 5y --strategy MOMENTUM
```

## Default paper risk settings
| Parameter | Default |
|---|---:|
| Capital | Rp100,000,000 |
| Risk per trade | 0.5% |
| Max positions | 3 |
| Max position size | 20% |
| Max exposure | 60% |
| Daily loss lock | 2% |
| Lot | 100 shares |
| Buy fee assumption | 0.15% |
| Sell fee assumption | 0.25% |
| Slippage | 10 bps/side |
| Max holding | 10 sessions |

These are assumptions, not broker tariffs. See docs/configuration.

## Data and model caveats
Yahoo/yfinance is a prototype historical-data adapter. Check terms and licensing. OHLCV does not model order book, spread, market impact, partial fills, queue priority, price limits, auction mechanics, suspensions or corporate actions adequately. The project does not currently provide a point-in-time full IDX universe or authoritative corporate-action feed. Validate out-of-sample and walk-forward, stress costs, and paper trade before considering live use.

## API
Swagger: http://127.0.0.1:8000/docs. Endpoint reference in [API guide](docs/API_GUIDE.md).

## Tests
```powershell
.venv\\Scripts\\python.exe -m pytest -q
```

Educational/research software, not financial advice. Simulated performance is not evidence of future performance. Choose a license before redistribution.
