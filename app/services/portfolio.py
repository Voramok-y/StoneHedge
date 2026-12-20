import pandas as pd
import numpy as np
from pathlib import Path
from src import optimizer
from app.services.currency import get_usd_rate

DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"

def load_returns():
    df = pd.read_csv(
        DATA_DIR / "returns_assets_monthly.csv",
        parse_dates=['date'],
        index_col='date'
    )
    return df


def load_rf():
    df = pd.read_csv(
        DATA_DIR / "inflation_monthly.csv",
        parse_dates=['date'],
        index_col='date'
    )
    rf = float(df['inflation'].mean())
    return rf


def run_optimization(max_crypto : float, amount_rub: float = 1_000_000) -> dict:

    returns = load_returns()
    rf = load_rf()

    res = optimizer.optimize_portfolio(returns, rf, max_crypto)

    allocation_rub = {
        asset: round(weight * amount_rub, 2)
        for asset, weight in res["weights"].items()
    }

    currency = get_usd_rate()

    if currency is not None:
        usd_rate = currency["usd_rate"]
        usd_rate_date = currency["rate_date"]
        crypto_usd = round(allocation_rub["crypto_rub"] / usd_rate, 2)
    else:
        usd_rate = None
        usd_rate_date = None
        crypto_usd = None

    res['max_crypto'] = max_crypto
    res['return_year'] = (1 + res['return']) ** 12 - 1
    res['volatility_year'] = float(res['volatility'] * np.sqrt(12))
    res['inflation_year'] = (1 + rf) ** 12 -1
    res["amount_rub"] = amount_rub
    res["allocation_rub"] = allocation_rub
    res["usd_rate"] = usd_rate
    res["usd_rate_date"] = usd_rate_date
    res["crypto_usd"] = crypto_usd

    return res