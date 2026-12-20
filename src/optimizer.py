import numpy as np
import pandas as pd
from scipy.optimize import minimize


def portfolio_metrics(weights, mu, cov):
    portfolio_return = weights @ mu

    portfolio_variance = weights @ cov @ weights

    portfolio_volatility = np.sqrt(portfolio_variance)

    return portfolio_return, portfolio_volatility


def negative_sharpe(weights, mu, cov, rf):
    portfolio_return, portfolio_volatility = portfolio_metrics(weights, mu, cov)

    sharpe = (portfolio_return - rf) / portfolio_volatility
    neg_sharpe = -sharpe

    return neg_sharpe


def optimize_portfolio(returns, rf, max_crypto):
    mu = returns.mean()
    cov = returns.cov()

    crypto_weight = min(max_crypto, 1 / 3)
    other_weight = (1 - crypto_weight) / 2

    initial_weights = np.array([
        other_weight,
        other_weight,
        crypto_weight
    ])

    bounds = (
        (0, 1),
        (0, 1),
        (0, max_crypto)
    )

    constraints = {
        'type': 'eq',
        'fun': lambda weights: np.sum(weights) - 1
    }

    result = minimize(
        negative_sharpe,
        initial_weights,
        args=(mu, cov, rf),
        method='SLSQP',
        bounds=bounds,
        constraints=constraints
    )

    if not result.success:
        raise RuntimeError("Portfolio optimization failed")

    optimal_weights = {}

    for asset, weight in zip(returns.columns, result.x):
        optimal_weights[asset] = float(weight)

    portfolio_return, portfolio_volatility = portfolio_metrics(result.x, mu, cov)

    sharpe = -result.fun

    return {
        "weights": optimal_weights,
        "return": float(portfolio_return),
        "volatility": float(portfolio_volatility),
        "sharpe": float(sharpe)
    }

