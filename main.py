"""Run the whole pipeline: python main.py"""
import logging

from forecasting import config, data, evaluate, predict

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("forecasting")


def main():
    if not config.DATA_FILE.exists():
        log.info("Creating synthetic data")
        data.generate()
    sales = data.load()
    log.info("Backtesting on %d weeks", len(sales))
    results = evaluate.backtest(sales)
    table = evaluate.score(results)
    best = table.index[0]
    log.info("Best model: %s\n%s", best, table)
    config.REPORTS.mkdir(exist_ok=True)
    table.to_csv(config.REPORTS / "metrics.csv")
    results.to_csv(config.REPORTS / "backtest.csv", index=False)
    predict.forecast(sales, results, best).to_csv(config.REPORTS / "forecast.csv", index=False)
    log.info("Reports saved to %s", config.REPORTS)


if __name__ == "__main__":
    main()
