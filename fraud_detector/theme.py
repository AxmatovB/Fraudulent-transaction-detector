"""Ko'rinish: ranglar (GitHub dark uslubi) va matplotlib sozlamalari.

GUI ham, grafiklar ham shu ranglardan foydalanadi.
"""
import matplotlib
matplotlib.use("Agg")  # grafiklar fayllarga chiziladi, oyna ochilmaydi
import matplotlib.pyplot as plt

BG_DARK      = "#0d1117"
BG_CARD      = "#161b22"
BG_BORDER    = "#30363d"
ACCENT_BLUE  = "#58a6ff"
ACCENT_GREEN = "#3fb950"
ACCENT_RED   = "#f85149"
ACCENT_YELL  = "#d29922"
ACCENT_PURP  = "#bc8cff"
TEXT_MAIN    = "#e6edf3"
TEXT_MUTED   = "#8b949e"
TEXT_WHITE   = "#ffffff"

MODEL_COLORS = {
    "Logistic Regression": "#58a6ff",
    "Decision Tree":       "#f0883e",
    "Random Forest":       "#3fb950",
    "XGBoost":             "#f85149",
    "LightGBM":            "#bc8cff",
}

plt.rcParams.update({
    'figure.facecolor': BG_CARD,
    'axes.facecolor':   BG_DARK,
    'axes.edgecolor':   BG_BORDER,
    'axes.labelcolor':  TEXT_MAIN,
    'text.color':       TEXT_MAIN,
    'xtick.color':      TEXT_MUTED,
    'ytick.color':      TEXT_MUTED,
    'grid.color':       '#21262d',
    'grid.alpha':       0.5,
    'legend.facecolor': BG_CARD,
    'legend.edgecolor': BG_BORDER,
})
