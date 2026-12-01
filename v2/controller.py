import asyncio
from datetime import datetime, timezone
from enum import Enum
from typing import Any

from config import TradingConfig, Mode, Trigger

class EngineState(str, Enum):
    DISARMED = "DISARMED"
    ARMED = "ARMED"
    RUNNING = "RUNNING"
    PAUSED = "PAUSED"
    STOPPED = "STOPPED"
    ERROR = "ERROR"

class Controller:
    def __init__(self):
        self.config = TradingConfig()
        self.state = EngineState.DISARMED
        self.events: list[dict[str, Any]] = []
        self._task = None
        self._stop = asyncio.Event()
        self._paused = asyncio.Event()
        self._paused.set()

    def event(self, kind, message, details=None):
        item = {"time": datetime.now(timezone.utc).isoformat(), "kind": kind, "message": message, "details": details or {}}
        self.events.insert(0, item)
        self.events = self.events[:500]
        return item

    def status(self):
        return {"state": self.state.value, "config": self.config.model_dump(mode="json"), "live_execution_available": False, "events_count": len(self.events)}

    def update_config(self, config):
        if self.state in (EngineState.RUNNING, EngineState.ARMED):
            raise RuntimeError("Stop or disarm the engine before changing configuration")
        config.validate_exposure()
        if config.mode == Mode.LIVE:
            config.live_enabled = False
        self.config = config
        self.event("CONFIG_UPDATED", "Trading configuration updated")

    def arm(self):
        if self.state not in (EngineState.DISARMED, EngineState.STOPPED, EngineState.PAUSED):
            raise RuntimeError(f"Cannot arm from {self.state.value}")
        if self.config.mode == Mode.LIVE:
            self.event("LIVE_BLOCKED", "Live execution is not implemented in this branch")
            raise RuntimeError("LIVE mode is readiness-only; real execution is disabled")
        self.state = EngineState.ARMED
        self.event("ARMED", "Paper engine armed")

    async def start(self):
        if self.state != EngineState.ARMED:
            raise RuntimeError("Arm the engine before Start")
        self.state = EngineState.RUNNING
        self._stop.clear()
        self._paused.set()
        self.event("STARTED", "Paper engine started")
        self._task = asyncio.create_task(self._loop())

    async def _loop(self):
        try:
            while not self._stop.is_set():
                await self._paused.wait()
                if self.config.trigger == Trigger.SIGNAL:
                    # Replace this stub with scanner output and validated market data.
                    self.event("SCAN", "Signal scan cycle completed; stub emits no orders")
                await asyncio.sleep(5)
        except asyncio.CancelledError:
            raise
        except Exception as e:
            self.state = EngineState.ERROR
            self.event("ENGINE_ERROR", "Engine loop error", {"error": str(e)})

    def pause(self):
        if self.state != EngineState.RUNNING:
            raise RuntimeError("Engine is not running")
        self._paused.clear()
        self.state = EngineState.PAUSED
        self.event("PAUSED", "Paused new activity; existing simulated positions are unchanged")

    def resume(self):
        if self.state != EngineState.PAUSED:
            raise RuntimeError("Engine is not paused")
        self._paused.set()
        self.state = EngineState.RUNNING
        self.event("RESUMED", "Engine resumed")

    async def stop(self):
        self._stop.set()
        self._paused.set()
        if self._task:
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                pass
            self._task = None
        self.state = EngineState.STOPPED
        self.event("STOPPED", "Engine stopped; positions are not liquidated")

    async def emergency_stop(self):
        await self.stop()
        self.event("EMERGENCY_STOP", "Entry automation stopped; no liquidation is attempted")
