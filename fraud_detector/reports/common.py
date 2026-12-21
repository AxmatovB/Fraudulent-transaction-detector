"""Hisobot fayllari uchun umumiy narsalar: fayl nomlari va saqlash."""
from pathlib import Path

import matplotlib.pyplot as plt

from ..theme import BG_DARK

# Galereya, pipeline va GUI shu ro'yxatdan foydalanadi
PLOT_FILES = [
    "01_dataset_overview.png",
    "02_missing_and_distribution.png",
    "03_correlation_heatmap.png",
    "04_smote_comparison.png",
    "05_all_models_comparison.png",
    "06_roc_curves.png",
    "07_confusion_matrices.png",
    "08_feature_importance.png",
    "09_winner_model_deep.png",
    "10_final_summary.png",
]


def _save_fig(res, fname):
    plt.savefig(Path(res.out_dir) / fname, dpi=150,
                bbox_inches='tight', facecolor=BG_DARK)
    plt.close('all')
