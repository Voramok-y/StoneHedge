from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column
from app.db import Base


class OptimizationRun(Base):
    __tablename__ = "optimization_runs"

    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)

    max_crypto : Mapped[float]
    w_mcftr : Mapped[float]
    w_rgbitr : Mapped[float]
    w_crypto_rub : Mapped[float]
    return_year : Mapped[float]
    volatility_year : Mapped[float]
    sharpe : Mapped[float]