"""Each model takes a training series and future dates, and returns predictions."""
import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
from xgboost import XGBRegressor

from .config import SEED
from .features import make_features


def seasonal_naive(train, dates):
    return train.iloc[-52:-52 + len(dates)].to_numpy()


def sarima(train, dates):
    fit = SARIMAX(train, order=(1, 0, 0), seasonal_order=(0, 1, 0, 52), trend="c").fit(disp=False)
    return fit.forecast(len(dates)).to_numpy()


def xgboost(train, dates):
    # Predict the weekly change, so the trees can follow a rising trend
    X = pd.DataFrame([make_features(train.iloc[:i], train.index[i]) for i in range(52, len(train))])
    model = XGBRegressor(n_estimators=200, max_depth=3, learning_rate=0.03, random_state=SEED)
    model.fit(X, train.diff().iloc[52:])
    history = train.copy()
    for date in dates:  # each prediction feeds the next one
        step = model.predict(pd.DataFrame([make_features(history, date)]))[0]
        history.loc[date] = history.iloc[-1] + step
    return history.loc[dates].to_numpy()


MODELS = {"Seasonal naive": seasonal_naive, "SARIMA": sarima, "XGBoost": xgboost}
