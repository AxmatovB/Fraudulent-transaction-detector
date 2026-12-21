"""fraud_detector.models: klass og'irligi to'g'ri berilishi."""
import unittest

import numpy as np

from fraud_detector.models import get_model


class TestModels(unittest.TestCase):
    def test_no_double_weighting_after_smote(self):
        balanced = np.array([0] * 100 + [1] * 100)
        imbalanced = np.array([0] * 990 + [1] * 10)
        self.assertIsNone(get_model("Random Forest", balanced).class_weight)
        self.assertEqual(get_model("Random Forest", imbalanced).class_weight, "balanced")
        self.assertEqual(get_model("XGBoost", balanced).get_params()["scale_pos_weight"], 1.0)
        self.assertAlmostEqual(get_model("XGBoost", imbalanced).get_params()["scale_pos_weight"], 99.0)


if __name__ == "__main__":
    unittest.main()
