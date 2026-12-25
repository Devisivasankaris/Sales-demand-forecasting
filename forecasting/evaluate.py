"""Rolling-origin backtests and error metrics."""
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error

from .config import FOLDS, HORIZON
from .models import MODELS


def backtest(sales, horizon=HORIZON, folds=FOLDS):
    rows = []
    for fold in range(folds, 0, -1):
        cut = len(sales) - fold * horizon
        train, test = sales.iloc[:cut], sales.iloc[cut:cut + horizon]
        for name, model in MODELS.items():
            rows += [(name, d, a, p) for d, a, p in zip(test.index, test, model(train, test.index))]
    return pd.DataFrame(rows, columns=["model", "week", "actual", "forecast"])


def score(results):
    return pd.DataFrame({name: {
        "MAE": mean_absolute_error(g.actual, g.forecast),
        "RMSE": np.sqrt(mean_squared_error(g.actual, g.forecast)),
        "MAPE %": 100 * np.mean(np.abs(g.actual - g.forecast) / g.actual),
    } for name, g in results.groupby("model")}).T.round(2).sort_values("MAE")
