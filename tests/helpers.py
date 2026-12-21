"""Testlar uchun sun'iy ma'lumot (haqiqiy dataset kerak emas)."""
import numpy as np
import pandas as pd

from fraud_detector.data import REQUIRED_COLUMNS


def make_fake_df(n=3000, fraud_rate=0.03, seed=0):
    """creditcard.csv ko'rinishidagi kichik sun'iy jadval."""
    rng = np.random.default_rng(seed)
    y = (rng.random(n) < fraud_rate).astype(int)
    data = {"Time": np.sort(rng.uniform(0, 172800, n))}
    for i in range(1, 29):
        data[f"V{i}"] = rng.normal(0, 1, n) + (y * 2.5 if i in (4, 11, 14) else 0)
    data["Amount"] = rng.exponential(80, n)
    data["Class"] = y
    return pd.DataFrame(data)[REQUIRED_COLUMNS]
