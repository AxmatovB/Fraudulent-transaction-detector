"""Tahlil hisobotlari: 10 ta grafik va matnli xulosa.

Har bir funksiya `res` obyektini oladi. Unda quyidagi atributlar bo'lishi kerak:
  res.df          — to'liq DataFrame
  res.all_metrics — {model_nomi: metrikalar lug'ati}
  res.out_dir     — natijalar papkasi
  res.smote_used  — SMOTE ishlatilganmi (bool)
"""
from .common import PLOT_FILES
from .eda import (
    plot_01_dataset_overview, plot_02_missing_distribution,
    plot_03_correlation, plot_04_smote,
)
from .evaluation import (
    plot_05_comparison, plot_06_roc, plot_07_cm, plot_08_importance,
    plot_09_winner_deep, plot_10_summary,
)
from .summary import save_summary_txt

__all__ = [
    "PLOT_FILES", "save_summary_txt",
    "plot_01_dataset_overview", "plot_02_missing_distribution",
    "plot_03_correlation", "plot_04_smote", "plot_05_comparison",
    "plot_06_roc", "plot_07_cm", "plot_08_importance",
    "plot_09_winner_deep", "plot_10_summary",
]
