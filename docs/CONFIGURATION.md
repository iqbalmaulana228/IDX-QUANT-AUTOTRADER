# Konfigurasi

Environment variables (prefix IDXQUANT):

| Variable | Default | Description |
|---|---:|---|
| IDXQUANT_DB | data/idxquant.db | SQLite path |
| IDXQUANT_INITIAL_CAPITAL | 100000000 | Paper capital (IDR) |
| IDXQUANT_RISK_FRACTION | 0.005 | Risk budget per trade |
| IDXQUANT_MAX_POSITIONS | 3 | Open positions limit |
| IDXQUANT_MAX_POSITION_FRACTION | 0.20 | Position/equity ceiling |
| IDXQUANT_MAX_EXPOSURE_FRACTION | 0.60 | Total exposure ceiling |
| IDXQUANT_MAX_DAILY_LOSS_FRACTION | 0.02 | Daily lock |
| IDXQUANT_LOT_SIZE | 100 | Lot size |
| IDXQUANT_BUY_FEE_RATE | 0.0015 | Buy fee assumption |
| IDXQUANT_SELL_FEE_RATE | 0.0025 | Sell fee assumption |
| IDXQUANT_SLIPPAGE_BPS | 10 | Slippage basis points/side |
| IDXQUANT_MIN_HISTORY_BARS | 200 | Minimum bars |
| IDXQUANT_MIN_AVG_DAILY_VALUE | 1000000000 | Liquidity filter |
| IDXQUANT_MAX_HOLDING_DAYS | 10 | Time stop |
| IDXQUANT_SCANNER_MIN_SCORE | 60 | Scanner threshold |
| IDXQUANT_TELEGRAM_BOT_TOKEN | unset | Secret token |
| IDXQUANT_TELEGRAM_CHAT_ID | unset | Destination ID |

Temporary PowerShell session:
```powershell
$env:IDXQUANT_INITIAL_CAPITAL="50000000"
$env:IDXQUANT_RISK_FRACTION="0.005"
$env:IDXQUANT_MAX_POSITIONS="2"
```
Persist for future terminals:
```powershell
setx IDXQUANT_INITIAL_CAPITAL "50000000"
```
Open a new terminal after setx.

Fee/slippage are assumptions; replace with verified broker tariffs before research use. Avoid parameter optimization solely to fit historical results. Do not expose this local service publicly without authentication, access controls, TLS, monitoring and security review.
