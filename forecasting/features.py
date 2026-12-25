"""Features for one week, built only from earlier weeks."""


def make_features(history, date):
    last = history.iloc[-1]
    return {
        "week_of_year": int(date.isocalendar().week),
        "month": date.month,
        **{f"lag_{k}": history.iloc[-k] - last for k in (2, 4, 13, 52)},
        "mean_4": history.iloc[-4:].mean() - last,
        "mean_13": history.iloc[-13:].mean() - last,
    }
