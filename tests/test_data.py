"""fraud_detector.data: o'qish, bo'lish va miqyoslash."""
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from fraud_detector.data import load_csv, split_and_scale
from tests.helpers import make_fake_df


class TestData(unittest.TestCase):
    def test_scaler_fit_only_on_train(self):
        df = make_fake_df()
        X_tr, X_te, y_tr, y_te, scalers = split_and_scale(df, test_size=0.25)
        raw_train = df.loc[X_tr.index, "Amount"]
        self.assertAlmostEqual(scalers["Amount"].mean_[0], raw_train.mean(), places=6)
        self.assertAlmostEqual(X_tr["Amount"].mean(), 0.0, places=6)
        # stratify: fraud ulushi taxminan bir xil
        self.assertAlmostEqual(y_tr.mean(), y_te.mean(), delta=0.01)

    def test_load_csv_rejects_wrong_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.csv"
            pd.DataFrame({"a": [1]}).to_csv(p, index=False)
            with self.assertRaises(ValueError):
                load_csv(p)


if __name__ == "__main__":
    unittest.main()
