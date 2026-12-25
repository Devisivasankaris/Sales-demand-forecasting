import pandas as pd
import pytest

from forecasting import data
from forecasting.features import make_features
from forecasting.predict import forecast


@pytest.fixture
def sales(tmp_path):
    path = tmp_path / "sales.csv"
    data.generate(path)
    return data.load(path)


def test_features_use_only_past_values():
    row = make_features(pd.Series(range(60), dtype=float), pd.Timestamp("2025-03-02"))
    assert row["lag_2"] == -1 and row["mean_4"] == -1.5


def test_missing_week_is_rejected(sales):
    broken = sales.drop(sales.index[10]).reset_index()
    with pytest.raises(ValueError, match="consecutive"):
        data.validate(broken)


def test_forecast_shape_and_range(sales):
    past = pd.DataFrame({"model": "Seasonal naive", "actual": [10, 20], "forecast": [8, 24]})
    out = forecast(sales, past, "Seasonal naive", horizon=4)
    assert len(out) == 4
    assert (out.week > sales.index[-1]).all()
    assert (out.low <= out.high).all()
