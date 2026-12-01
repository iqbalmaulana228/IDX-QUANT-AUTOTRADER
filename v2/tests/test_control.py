import pytest
from controller import Controller, EngineState
from config import TradingConfig, Mode

def test_live_mode_blocked():
    c = Controller()
    cfg = TradingConfig(mode=Mode.LIVE)
    c.update_config(cfg)
    with pytest.raises(RuntimeError):
        c.arm()
    assert c.state == EngineState.DISARMED

def test_paper_arm():
    c = Controller()
    c.arm()
    assert c.state == EngineState.ARMED

def test_exposure_validation():
    c = Controller()
    cfg = TradingConfig(max_position_pct=80, max_exposure_pct=60)
    with pytest.raises(ValueError):
        c.update_config(cfg)

@pytest.mark.asyncio
async def test_start_pause_stop():
    c = Controller()
    c.arm()
    await c.start()
    assert c.state == EngineState.RUNNING
    c.pause()
    assert c.state == EngineState.PAUSED
    await c.stop()
    assert c.state == EngineState.STOPPED
