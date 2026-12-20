from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import OptimizationRun

def save_run(db : Session, result : dict) -> OptimizationRun:
    run = OptimizationRun(
        max_crypto=result['max_crypto'],
        w_mcftr=result["weights"]["mcftr"],
        w_rgbitr=result["weights"]["rgbitr"],
        w_crypto_rub=result["weights"]["crypto_rub"],
        return_year=result["return_year"],
        volatility_year=result["volatility_year"],
        sharpe=result["sharpe"],
        )
    db.add(run)
    db.commit()
    db.refresh(run)

    return(run)


def get_recent_runs(db : Session, limit : int = 20) -> list[OptimizationRun]:

    query = select(OptimizationRun).order_by(OptimizationRun.id.desc()).limit(limit)

    return list(db.scalars(query))