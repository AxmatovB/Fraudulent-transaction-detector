"""Modellar: yaratish, baholash va g'olibni tanlash."""
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb
import lightgbm as lgb
from sklearn.metrics import (
    roc_auc_score, f1_score, precision_score, recall_score,
    accuracy_score, average_precision_score,
)

from .config import RANDOM_STATE


def get_model(name, y_fit, random_state=RANDOM_STATE):
    """Model obyektini qaytaradi.

    `y_fit` — model o'rgatiladigan y (SMOTE'dan keyingi yoki oldingi).
    Klass og'irligi shu y bo'yicha hisoblanadi: SMOTE ishlatilgan bo'lsa
    klasslar allaqachon teng, shuning uchun qo'shimcha og'irlik berilmaydi
    (aks holda fraud klassi ikki marta kuchaytirilib, noto'g'ri signallar
    ko'payadi).
    """
    y_fit = np.asarray(y_fit)
    n_pos = int((y_fit == 1).sum())
    n_neg = int((y_fit == 0).sum())
    balanced = n_pos > 0 and n_neg / n_pos < 1.5
    class_weight = None if balanced else "balanced"
    ratio = 1.0 if balanced else n_neg / max(n_pos, 1)

    if name == "Logistic Regression":
        # Kuchli regulyarizatsiya: C=0.01. scikit-learn 1.10+ da C o'rniga
        # alpha=1/C ishlatiladi, eski versiyalarda esa faqat C bor.
        reg = ({"alpha": 100.0} if "alpha" in LogisticRegression().get_params()
               else {"C": 0.01})
        return LogisticRegression(random_state=random_state, max_iter=1000,
                                  class_weight=class_weight, **reg)
    if name == "Decision Tree":
        return DecisionTreeClassifier(random_state=random_state, max_depth=10,
                                      class_weight=class_weight,
                                      min_samples_leaf=5)
    if name == "Random Forest":
        return RandomForestClassifier(random_state=random_state,
                                      n_estimators=100,
                                      class_weight=class_weight, n_jobs=-1,
                                      max_depth=12)
    if name == "XGBoost":
        return xgb.XGBClassifier(random_state=random_state, n_estimators=200,
                                 max_depth=6, learning_rate=0.1,
                                 scale_pos_weight=ratio,
                                 eval_metric="auc", verbosity=0, n_jobs=-1)
    if name == "LightGBM":
        return lgb.LGBMClassifier(random_state=random_state, n_estimators=200,
                                  max_depth=8, learning_rate=0.05,
                                  scale_pos_weight=ratio, verbosity=-1,
                                  n_jobs=-1)
    raise ValueError(f"Noma'lum model: {name}")


def evaluate(model, X_test, y_test):
    """Bashorat qiladi va metrikalarni qaytaradi (threshold = 0.5)."""
    pred = model.predict(X_test)
    proba = model.predict_proba(X_test)[:, 1]
    metrics = {
        "roc_auc":   roc_auc_score(y_test, proba),
        "pr_auc":    average_precision_score(y_test, proba),
        "f1":        f1_score(y_test, pred, zero_division=0),
        "precision": precision_score(y_test, pred, zero_division=0),
        "recall":    recall_score(y_test, pred, zero_division=0),
        "accuracy":  accuracy_score(y_test, pred),
        "model_obj": model,
    }
    return pred, proba, metrics


def pick_winner(all_metrics):
    """ROC-AUC bo'yicha eng yaxshi modelni tanlaydi."""
    return max(all_metrics, key=lambda n: all_metrics[n]["roc_auc"])
