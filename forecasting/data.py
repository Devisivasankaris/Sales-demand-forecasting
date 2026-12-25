"""Create, load and validate the weekly sales series."""
import numpy as np
import pandas as pd

from .config import DATA_FILE, SEED


def generate(path=DATA_FILE):
    """Write synthetic weekly sales. Not real company data."""
    rng = np.random.default_rng(SEED)
    weeks = pd.date_range("2022-01-02", "2026-11-29", freq="W")
    t = np.arange(len(weeks))
    season = 90 * np.sin(2 * np.pi * (t - 10) / 52) + 160 * weeks.month.isin([10, 11])
    noise = np.zeros(len(t))
    for i in range(1, len(t)):
        noise[i] = 0.5 * noise[i - 1] + rng.normal(0, 35)
    units = (800 + 1.4 * t + season + noise).round().astype(int)
    path.parent.mkdir(exist_ok=True)
    pd.DataFrame({"week": weeks, "units": units}).to_csv(path, index=False)


def validate(df):
    """Return a weekly series, or raise ValueError explaining the problem."""
    if not {"week", "units"} <= set(df.columns):
        raise ValueError("The file needs 'week' and 'units' columns.")
    df = df.assign(week=pd.to_datetime(df.week)).sort_values("week")
    if df.week.duplicated().any():
        raise ValueError("Some weeks appear more than once.")
    if not (df.week.diff().dropna() == pd.Timedelta(days=7)).all():
        raise ValueError("Weeks must be consecutive, seven days apart.")
    if df.units.isna().any() or (df.units <= 0).any():
        raise ValueError("Units must be positive numbers.")
    if len(df) < 182:
        raise ValueError("At least 182 weeks of history are needed.")
    series = df.set_index("week").units.astype(float)
    return series.asfreq(f"W-{series.index[0].day_name()[:3].upper()}")


def load(path=DATA_FILE):
    return validate(pd.read_csv(path))
