"""Ma'lumot bilan ishlash: CSV o'qish, train/test bo'lish, miqyoslash, SMOTE."""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE

from .config import RANDOM_STATE

REQUIRED_COLUMNS = ["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount", "Class"]
SCALED_COLUMNS = ("Time", "Amount")


def load_csv(path):
    """creditcard.csv ni o'qiydi va ustunlarni tekshiradi."""
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(
            "CSV faylda kerakli ustunlar yo'q: " + ", ".join(missing)
            + ". Kaggle'dagi creditcard.csv faylini tanlang.")
    return df


def split_and_scale(df, test_size=0.2, random_state=RANDOM_STATE):
    """X/y ga ajratadi, stratified train/test bo'ladi va Time, Amount ni
    miqyoslaydi.

    Scaler faqat TRAIN qismiga o'rgatiladi (fit), test qismiga esa faqat
    qo'llanadi (transform) — shunda test ma'lumoti o'rgatishga "sizmaydi".
    """
    X = df.drop("Class", axis=1).copy()
    y = df["Class"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y)
    X_train = X_train.copy()
    X_test = X_test.copy()
    scalers = {}
    for col in SCALED_COLUMNS:
        sc = StandardScaler()
        X_train[col] = sc.fit_transform(X_train[[col]]).ravel()
        X_test[col] = sc.transform(X_test[[col]]).ravel()
        scalers[col] = sc
    return X_train, X_test, y_train, y_test, scalers


def scale_input(X, scalers):
    """Yangi tranzaksiya(lar)ga o'sha scalerlarni qo'llaydi."""
    X = X.copy()
    for col, sc in scalers.items():
        X[col] = sc.transform(X[[col]]).ravel()
    return X


def apply_smote(X_train, y_train, random_state=RANDOM_STATE):
    """Faqat train to'plamiga SMOTE qo'llaydi."""
    return SMOTE(random_state=random_state).fit_resample(X_train, y_train)
