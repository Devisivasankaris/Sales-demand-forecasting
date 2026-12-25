from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "weekly_sales.csv"
REPORTS = ROOT / "reports"
HORIZON = 13
FOLDS = 4
SEED = 42
