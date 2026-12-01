# IDX Quant Autotrader V2 Control Plane

This is an isolated V2 implementation branch, not a replacement for the existing application.

## Safety and readiness
- Paper mode is the only executable order mode.
- Live mode is a **readiness/configuration gate**. The live adapter is intentionally non-executable until a broker adapter is implemented, reviewed, tested against broker sandbox, and explicitly enabled.
- Never place broker secrets in source control. Use environment variables or a secret manager.
- A real broker API and licensed market data provider have not been selected or integrated here.

## Quick start
Python 3.12+

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn v2.app:app --reload
```
Open http://127.0.0.1:8000

## API
- GET /api/status
- GET /api/config
- PUT /api/config
- POST /api/arm
- POST /api/start
- POST /api/pause
- POST /api/stop
- POST /api/emergency-stop
- GET /api/events

The controller validates trigger and risk config, arms the engine, and starts a background signal polling loop. In this scaffold, the loop emits simulated scanner events and only the paper adapter can create simulated fills. The signal source is a stub; wire it to the existing scanner and data provider after integration review.

## Trigger modes
- MANUAL: armed engine starts after explicit Start.
- SIGNAL: scanner events evaluated during run.
- SCHEDULE: currently represented as config only; scheduler integration is pending.

## Live readiness checklist
- Select broker and official API docs; confirm permissions, account types, order types, rate limits and terms.
- Implement and test broker adapter in sandbox only.
- Reconcile broker positions/orders and account balance before enable.
- Handle partial fills, rejection, cancel, retry, idempotency and timeouts.
- Validate price/quantity/lot, market hours, price limits, stale data, risk, duplicate signals and max exposure.
- Require explicit user confirmation and credential validation.
- Complete independent test, security review, audit logging, recovery and kill-switch drills.
- Do not treat this branch as production-ready live execution.
