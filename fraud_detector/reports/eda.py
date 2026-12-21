"""Ma'lumotni o'rganish grafiklari (01–04): taqsimot, bo'sh qiymatlar, korrelyatsiya, SMOTE."""
import numpy as np
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns

from ..theme import (
    ACCENT_BLUE, ACCENT_GREEN, ACCENT_RED, TEXT_MAIN, TEXT_MUTED, TEXT_WHITE,
)
from .common import _save_fig


def plot_01_dataset_overview(res, df, n_normal, n_fraud, pct):
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    fig.suptitle("Dataset Umumiy Ko'rinishi — Credit Card Fraud Detection",
                 fontsize=14, fontweight='bold', y=1.01)

    # Donut
    ax = axes[0, 0]
    wedges, texts, at = ax.pie(
        [n_normal, n_fraud],
        labels=['Normal', 'Fraud'],
        colors=[ACCENT_BLUE, ACCENT_RED],
        autopct='%1.3f%%',
        startangle=90,
        wedgeprops=dict(width=0.55),
        textprops={'color': TEXT_MAIN, 'fontsize': 11}
    )
    at[0].set_color(TEXT_WHITE); at[1].set_color(TEXT_WHITE)
    ax.set_title(f"Klass Taqsimoti\n(Jami: {len(df):,} tranzaksiya)",
                 fontweight='bold')
    ax.text(0, 0, f"{pct:.3f}%\nFraud", ha='center', va='center',
            fontsize=12, color=ACCENT_RED, fontweight='bold')

    # Scatter
    ax = axes[0, 1]
    sample_n = df[df['Class']==0].sample(min(5000, n_normal), random_state=42)
    ax.scatter(sample_n['Time'], sample_n['Amount'],
               alpha=0.03, s=1, color=ACCENT_BLUE, label='Normal')
    ax.scatter(df[df['Class']==1]['Time'], df[df['Class']==1]['Amount'],
               alpha=0.4, s=8, color=ACCENT_RED, label=f'Fraud ({n_fraud})')
    ax.set_title("Vaqt vs To'lov Miqdori", fontweight='bold')
    ax.set_xlabel("Vaqt (soniya)"); ax.set_ylabel("Amount ($)")
    ax.legend(markerscale=5)

    # Histogram
    ax = axes[1, 0]
    ax.hist(df[df['Class']==0]['Amount'].clip(0, 1000),
            bins=50, alpha=0.7, color=ACCENT_BLUE,
            label='Normal', density=True)
    ax.hist(df[df['Class']==1]['Amount'].clip(0, 1000),
            bins=50, alpha=0.8, color=ACCENT_RED,
            label='Fraud', density=True)
    ax.set_title("Amount Taqsimoti (0–$1000)", fontweight='bold')
    ax.set_xlabel("Amount ($)"); ax.set_ylabel("Zichlik")
    ax.legend()

    # Boxplot
    ax = axes[1, 1]
    data_bp = [df[df['Class']==0]['Amount'].clip(0, 500),
               df[df['Class']==1]['Amount'].clip(0, 500)]
    bp = ax.boxplot(data_bp, tick_labels=['Normal', 'Fraud'],
                    patch_artist=True,
                    medianprops=dict(color=TEXT_WHITE, linewidth=2))
    bp['boxes'][0].set_facecolor(ACCENT_BLUE + '88')
    bp['boxes'][1].set_facecolor(ACCENT_RED + '88')
    ax.set_title("Amount Boxplot (0–$500)", fontweight='bold')
    ax.set_ylabel("Amount ($)")

    plt.tight_layout()
    _save_fig(res, "01_dataset_overview.png")

def plot_02_missing_distribution(res, df):
    fig = plt.figure(figsize=(18, 8))
    gs  = gridspec.GridSpec(2, 4, figure=fig, hspace=0.4, wspace=0.35)
    fig.suptitle("Missing Values va Asosiy O'zgaruvchilar Taqsimoti",
                 fontsize=13, fontweight='bold')

    # Missing values
    ax0 = fig.add_subplot(gs[:, 0])
    missing = df.isnull().sum()
    if missing.sum() == 0:
        ax0.barh(range(5), [0]*5, color=ACCENT_GREEN)
        ax0.set_yticks(range(5))
        ax0.set_yticklabels(['V1','V2','V3','Amount','Class'])
        ax0.set_title("Missing Values\n✓ Hech qanday yo'q!", fontweight='bold')
        ax0.text(0.5, 2.5, "0 ta\nBO'SH\nQIYMAT",
                 ha='center', va='center', fontsize=14,
                 color=ACCENT_GREEN, fontweight='bold',
                 transform=ax0.transAxes)
    else:
        top_miss = missing[missing>0].head(10)
        ax0.barh(range(len(top_miss)), top_miss.values, color=ACCENT_RED)
        ax0.set_yticks(range(len(top_miss)))
        ax0.set_yticklabels(top_miss.index)
        ax0.set_title("Missing Values", fontweight='bold')

    # V1-V6 taqsimoti
    for i, col in enumerate(['V1','V2','V3','V4','V5','V6']):
        if i < 3:
            ax = fig.add_subplot(gs[0, i+1])
        else:
            ax = fig.add_subplot(gs[1, i-3+1])

        ax.hist(df[df['Class']==0][col], bins=60, alpha=0.6,
                color=ACCENT_BLUE, density=True, label='Normal')
        ax.hist(df[df['Class']==1][col], bins=60, alpha=0.8,
                color=ACCENT_RED, density=True, label='Fraud')
        ax.set_title(f"{col} taqsimoti", fontweight='bold', fontsize=10)
        ax.set_xlabel(col); ax.set_ylabel("Zichlik")
        if i == 0:
            ax.legend(fontsize=8)

    _save_fig(res, "02_missing_and_distribution.png")

def plot_03_correlation(res, df):
    fig, ax = plt.subplots(figsize=(20, 16))
    cols = ['V1','V2','V3','V4','V5','V6','V7','V8','V9','V10',
            'V11','V12','V13','V14','Amount','Time','Class']
    corr = df[cols].corr()
    mask = np.zeros_like(corr, dtype=bool)
    mask[np.triu_indices_from(mask, k=1)] = True
    sns.heatmap(corr, ax=ax, cmap='RdBu_r', center=0,
                annot=True, fmt='.2f', annot_kws={'size': 7},
                linewidths=0.3, linecolor='#21262d',
                xticklabels=True, yticklabels=True)
    ax.set_title("Korrelyatsiya Xaritasi — V1-V14, Amount, Time, Class",
                 fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    _save_fig(res, "03_correlation_heatmap.png")

def plot_04_smote(res, X_before, y_before, X_after, y_after):
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    fig.suptitle("SMOTE — Imbalanced Dataset Muammosi va Yechimi",
                 fontsize=13, fontweight='bold')

    # Bar oldin/keyin
    ax = axes[0]
    cats = ['Normal', 'Fraud']
    before_vals = [(y_before==0).sum(), (y_before==1).sum()]
    after_vals  = [(y_after==0).sum(),  (y_after==1).sum()]
    x = np.arange(2)
    w = 0.3
    ax.bar(x-w/2, before_vals, w, color=[ACCENT_BLUE, ACCENT_RED],
           alpha=0.7, label='SMOTE Oldin')
    ax.bar(x+w/2, after_vals, w, color=[ACCENT_BLUE+'aa', ACCENT_GREEN],
           alpha=0.9, label='SMOTE Keyin')
    ax.set_xticks(x); ax.set_xticklabels(cats)
    ax.set_title("SMOTE Oldin/Keyin (sonlar)", fontweight='bold')
    ax.set_ylabel("Namunalar soni")
    ax.legend()
    for i, (bv, av) in enumerate(zip(before_vals, after_vals)):
        ax.text(i-w/2, bv+200, f'{bv:,}', ha='center', fontsize=8,
                color=TEXT_MUTED)
        ax.text(i+w/2, av+200, f'{av:,}', ha='center', fontsize=8,
                color=ACCENT_GREEN)

    # Foizda
    ax = axes[1]
    total_b = sum(before_vals)
    ax.pie([before_vals[0]/total_b, before_vals[1]/total_b],
           labels=['Normal', 'Fraud'], colors=[ACCENT_BLUE, ACCENT_RED],
           autopct='%1.2f%%', startangle=90,
           wedgeprops=dict(width=0.5),
           textprops={'color': TEXT_MAIN})
    ax.set_title("SMOTE Oldin\n(Imbalanced)", fontweight='bold')

    ax2 = axes[2]
    # PCA 2D visualization
    pca = PCA(n_components=2, random_state=42)
    sample_idx_n = np.where(y_before==0)[0][:500]
    sample_idx_f_real = np.where(y_before==1)[0]
    sample_idx_f_new  = np.where(y_after==1)[0][len(sample_idx_f_real):][:300]

    X_vis = np.vstack([
        X_before.values[sample_idx_n],
        X_before.values[sample_idx_f_real],
        X_after.values[sample_idx_f_new]
    ])
    y_vis = (
        ['normal']*len(sample_idx_n) +
        ['fraud_real']*len(sample_idx_f_real) +
        ['fraud_smote']*len(sample_idx_f_new)
    )
    X_2d = pca.fit_transform(X_vis)

    for label, color, marker, size, alpha, zorder in [
        ('normal',      ACCENT_BLUE,  'o', 4, 0.15, 1),
        ('fraud_real',  ACCENT_RED,   '*', 60, 0.9, 3),
        ('fraud_smote', ACCENT_GREEN, '^', 20, 0.6, 2),
    ]:
        idx = [i for i, l in enumerate(y_vis) if l == label]
        ax2.scatter(X_2d[idx, 0], X_2d[idx, 1],
                    c=color, marker=marker, s=size, alpha=alpha, zorder=zorder,
                    label={'normal': 'Normal', 'fraud_real': 'Haqiqiy Fraud',
                           'fraud_smote': 'SMOTE Fraud'}[label])
    ax2.set_title("2D PCA: Haqiqiy vs SMOTE Fraud", fontweight='bold')
    ax2.set_xlabel(f"PC1 ({pca.explained_variance_ratio_[0]*100:.1f}%)")
    ax2.set_ylabel(f"PC2 ({pca.explained_variance_ratio_[1]*100:.1f}%)")
    ax2.legend(fontsize=9)

    plt.tight_layout()
    _save_fig(res, "04_smote_comparison.png")
