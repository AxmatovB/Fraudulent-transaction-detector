"""Matnli xulosa: natijalar_xulosa.txt."""
from datetime import datetime
from pathlib import Path

import numpy as np


def save_summary_txt(res, y_test, winner):
    """Barcha natijalarni natijalar_xulosa.txt fayliga yozadi."""
    path = Path(res.out_dir) / "natijalar_xulosa.txt"
    n_test = len(y_test)
    n_test_fraud = int(np.asarray(y_test).sum())
    with open(path, 'w', encoding='utf-8') as f:
        f.write("=" * 78 + "\n")
        f.write("  FRAUD DETECTION TAHLILI NATIJALARI\n")
        f.write(f"  Sana: {datetime.now():%Y-%m-%d %H:%M:%S}\n")
        f.write("=" * 78 + "\n\n")
        f.write(f"Dataset   : {len(res.df):,} tranzaksiya  |  "
                f"Fraud: {int(res.df['Class'].sum()):,} ta\n")
        f.write(f"Test      : {n_test:,} tranzaksiya  |  Fraud: {n_test_fraud:,} ta\n")
        smote_txt = "ha (faqat train)" if getattr(res, 'smote_used', False) else "yo'q"
        f.write(f"SMOTE     : {smote_txt}\n")
        f.write("Threshold : 0.5\n\n")
        f.write("MODEL REYTINGI (ROC-AUC bo'yicha):\n")
        f.write("-" * 78 + "\n")
        f.write(f"  {'#':<3}{'Model':<22}{'ROC-AUC':>9}{'PR-AUC':>9}{'F1':>8}"
                f"{'Precision':>11}{'Recall':>8}{'Accuracy':>10}\n")
        ranked = sorted(res.all_metrics.items(),
                        key=lambda x: x[1]['roc_auc'], reverse=True)
        for i, (n, m) in enumerate(ranked, 1):
            f.write(f"  {i:<3}{n:<22}{m['roc_auc']:>9.4f}{m.get('pr_auc', float('nan')):>9.4f}"
                    f"{m['f1']:>8.4f}{m['precision']:>11.4f}{m['recall']:>8.4f}"
                    f"{m['accuracy']:>10.4f}\n")
        f.write(f"\nG'OLIB: {winner}\n")
        f.write("=" * 78 + "\n")
    return path
