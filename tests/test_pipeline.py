"""fraud_detector.pipeline: to'liq oynasiz tahlil sun'iy ma'lumotda."""
import tempfile
import unittest
from pathlib import Path

from fraud_detector.pipeline import run_analysis
from fraud_detector.reports import PLOT_FILES
from tests.helpers import make_fake_df


class TestPipeline(unittest.TestCase):
    def test_headless_run_end_to_end(self):
        with tempfile.TemporaryDirectory() as d:
            csv = Path(d) / "fake.csv"
            make_fake_df().to_csv(csv, index=False)
            out = Path(d) / "out"
            res = run_analysis(csv, out_dir=out, echo=lambda *a: None)
            self.assertEqual(len(res.all_metrics), 5)
            for m in res.all_metrics.values():
                self.assertGreater(m["roc_auc"], 0.8)
            for name in PLOT_FILES:
                self.assertTrue((out / name).exists(), name)
            self.assertTrue((out / "natijalar_xulosa.txt").exists())
            self.assertTrue((out / "metrics.json").exists())


if __name__ == "__main__":
    unittest.main()
