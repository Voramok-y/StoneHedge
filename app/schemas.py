from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime


class OptimizationRequest(BaseModel):
    max_crypto: float = Field(0.2, ge=0, le=1)
    amount_rub : float = Field(1_000_000, gt=0, description="Сумма инвестиций, ₽")


class OptimizationResponse(BaseModel):
    max_crypto: float
    weights: dict[str, float]
    return_year: float
    volatility_year: float
    sharpe: float
    inflation_year: float
    amount_rub: float
    allocation_rub: dict[str, float]
    usd_rate: float | None = None
    usd_rate_date: str | None = None
    crypto_usd: float | None = None


class RunOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    max_crypto: float
    w_mcftr: float
    w_rgbitr: float
    w_crypto_rub: float
    return_year: float
    volatility_year: float
    sharpe: float