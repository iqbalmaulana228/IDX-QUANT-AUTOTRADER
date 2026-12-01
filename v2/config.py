from enum import Enum
from pydantic import BaseModel, Field

class Mode(str, Enum):
    PAPER = "PAPER"
    LIVE = "LIVE"

class Trigger(str, Enum):
    MANUAL = "MANUAL"
    SIGNAL = "SIGNAL"
    SCHEDULE = "SCHEDULE"

class TradingConfig(BaseModel):
    mode: Mode = Mode.PAPER
    trigger: Trigger = Trigger.MANUAL
    strategy: str = "MOMENTUM"
    min_score: int = Field(75, ge=0, le=100)
    risk_per_trade_pct: float = Field(.5, gt=0, le=2)
    max_daily_loss_pct: float = Field(2.0, gt=0, le=5)
    max_positions: int = Field(3, ge=1, le=10)
    max_orders_per_day: int = Field(5, ge=1, le=30)
    max_position_pct: float = Field(20, gt=0, le=100)
    max_exposure_pct: float = Field(60, gt=0, le=100)
    cooldown_seconds: int = Field(900, ge=0, le=86400)
    paper_capital: float = Field(100_000_000, gt=0)
    live_enabled: bool = False

    def validate_exposure(self):
        if self.max_position_pct > self.max_exposure_pct:
            raise ValueError("Max position % must not exceed max portfolio exposure %")
