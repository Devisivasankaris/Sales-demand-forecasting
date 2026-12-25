"""Forecast future weeks with a range based on past errors."""
import numpy as np
import pandas as pd

from .config import HORIZON
from .models import MODELS


def forecast(sales, results, model, horizon=HORIZON):
    dates = pd.date_range(sales.index[-1], periods=horizon + 1, freq=sales.index.freq)[1:]
    past = results[results.model == model]
    low, high = np.quantile(past.actual - past.forecast, [0.1, 0.9])
    values = MODELS[model](sales, dates)
    return pd.DataFrame({"week": dates, "forecast": values.round(),
                         "low": (values + low).round(), "high": (values + high).round()})
