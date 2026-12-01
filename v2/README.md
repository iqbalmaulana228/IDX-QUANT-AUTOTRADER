# IDX Quant Autotrader V2 Control Plane

Isolated V2 control-plane scaffold on a feature branch, not a replacement for the original application.

## Safety and readiness
- Paper mode is the only executable order mode.
- Live mode is a readiness/configuration gate. No broker adapter or actual order submission is implemented.
- Never place broker secrets in source control; use environment variables or a secret manager.
- Broker and licensed market-data provider have not yet been selected or integrated.

## Quick start (Windows)
Python 3.12+

```powershell
cd v2
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app:app --reload
```
Open http://127.0.0.1:8000

## API
GET /api/status · GET /api/config · PUT /api/config · POST /api/arm · POST /api/start · POST /api/pause · POST /api/resume · POST /api/stop · POST /api/emergency-stop · GET /api/events

The controller validates configuration, arms the engine, and runs a background polling loop. The current signal source is a stub and does not generate trades. Integrate the existing scanner and feed only after review.

## Triggers
- MANUAL: explicit Start after arming.
- SIGNAL: loop polls placeholder scanner.
- SCHEDULE: config placeholder; scheduling is not implemented.

## Live readiness checklist
- Choose broker, official API documentation, permissions, account type, supported order types, limits and terms.
- Implement and test broker adapter against sandbox, not live account.
- Reconcile broker positions, orders and account balances.
- Handle partial fills, rejection, cancellation, retries, idempotency and timeouts.
- Validate price/quantity/lot, session, price bands, stale feed, risk, duplicate signals and exposure.
- Require explicit confirmation, credentials validation and independent security review.
- Test audit log, recovery, and kill-switch scenarios.
- Do not treat this branch as production-ready live execution.
