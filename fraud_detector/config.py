"""Umumiy sozlamalar: model nomlari, tasodifiy urug' va papkalar."""
import os
from pathlib import Path

MODEL_NAMES = [
    "Logistic Regression",
    "Decision Tree",
    "Random Forest",
    "XGBoost",
    "LightGBM",
]

RANDOM_STATE = 42

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
DEFAULT_CSV = DATA_DIR / "creditcard.csv"
RESULTS_DIR = PROJECT_DIR / "results"


def get_output_dir(path=None):
    """Natijalar papkasi.

    Tartib: berilgan `path` -> FRAUD_OUTPUT_DIR muhit o'zgaruvchisi ->
    loyiha ichidagi `results/` papkasi.
    """
    out = Path(path or os.environ.get("FRAUD_OUTPUT_DIR") or RESULTS_DIR)
    out.mkdir(parents=True, exist_ok=True)
    return out
