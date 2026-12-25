# Sales demand forecasting

Forecasts weekly unit sales one quarter ahead. The data is **synthetic**.

## Results

Average over four rolling 13-week backtests:

| Model | MAE | RMSE | MAPE |
| --- | --- | --- | --- |
| XGBoost | 51.8 | 68.6 | 4.5% |
| SARIMA | 52.5 | 68.0 | 4.7% |
| Seasonal naive (baseline) | 70.9 | 87.1 | 6.1% |

XGBoost and SARIMA are effectively tied, and both beat the baseline.

## Run it

    pip install -r requirements.txt
    python main.py
    python -m streamlit run app.py
    python -m pytest

## Structure

    forecasting/   data, features, models, backtests, prediction
    views/         dashboard pages
    tests/         automated tests
    main.py        runs the pipeline and saves reports
    app.py         dashboard entry point

## Limitations

- The model was chosen on the same backtests reported here, so live error may be higher.
- The likely range comes from past errors and is approximate.
- Prices, promotions and holidays are not included.
