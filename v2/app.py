from fastapi import FastAPI, HTTPException
from controller import Controller
from config import TradingConfig, Mode

app = FastAPI(title="IDX Quant Autotrader V2 Control", version="2.0.0")
control = Controller()

@app.get("/health")
def health():
    return {"ok": True, "live_execution": False}

@app.get("/api/status")
def status():
    return control.status()

@app.get("/api/config")
def get_config():
    return control.config.model_dump(mode="json")

@app.put("/api/config")
def set_config(payload: TradingConfig):
    try:
        control.update_config(payload)
        return control.config.model_dump(mode="json")
    except (RuntimeError, ValueError) as e:
        raise HTTPException(409, str(e))

@app.post("/api/arm")
def arm():
    try:
        control.arm()
        return control.status()
    except RuntimeError as e:
        raise HTTPException(409, str(e))

@app.post("/api/start")
async def start():
    try:
        await control.start()
        return control.status()
    except RuntimeError as e:
        raise HTTPException(409, str(e))

@app.post("/api/pause")
def pause():
    try:
        control.pause()
        return control.status()
    except RuntimeError as e:
        raise HTTPException(409, str(e))

@app.post("/api/resume")
def resume():
    try:
        control.resume()
        return control.status()
    except RuntimeError as e:
        raise HTTPException(409, str(e))

@app.post("/api/stop")
async def stop():
    await control.stop()
    return control.status()

@app.post("/api/emergency-stop")
async def emergency_stop():
    await control.emergency_stop()
    return control.status()

@app.get("/api/events")
def events():
    return control.events
