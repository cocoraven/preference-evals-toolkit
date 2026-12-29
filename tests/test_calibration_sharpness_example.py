import math
import unittest

from preference_evals import (
    brier_score,
    expected_calibration_error,
    log_loss,
    reliability_bins,
)

CONSTANT_GROUPS = [(0.600, 600, 1000)]
SHARP_GROUPS = [(0.900, 450, 500), (0.300, 150, 500)]


def expand(groups):
    p, y = [], []
    for prob, wins, n in groups:
        p += [prob] * n
        y += [1] * wins + [0] * (n - wins)
    return p, y


class CalibrationSharpnessExampleTest(unittest.TestCase):
    def test_both_perfectly_calibrated(self):
        for groups in (CONSTANT_GROUPS, SHARP_GROUPS):
            p, y = expand(groups)
            self.assertEqual(sum(y), 600)
            self.assertAlmostEqual(expected_calibration_error(p, y), 0.000, places=9)

    def test_proper_scores_separate_them(self):
        p, y = expand(CONSTANT_GROUPS)
        self.assertAlmostEqual(brier_score(p, y), 0.240, places=9)
        self.assertAlmostEqual(log_loss(p, y), 0.673, places=3)
        p, y = expand(SHARP_GROUPS)
        self.assertAlmostEqual(brier_score(p, y), 0.150, places=9)
        self.assertAlmostEqual(log_loss(p, y), 0.468, places=3)

    def test_sharpness_and_accuracy(self):
        p, y = expand(CONSTANT_GROUPS)
        mean = sum(p) / len(p)
        sd = math.sqrt(sum((v - mean) ** 2 for v in p) / len(p))
        self.assertAlmostEqual(sd, 0.000, places=9)
        acc = sum(1 for a, b in zip(p, y) if (a > 0.5) == bool(b)) / len(p)
        self.assertAlmostEqual(acc, 0.600, places=9)
        self.assertEqual(len(reliability_bins(p, y, n_bins=10)), 1)

        p, y = expand(SHARP_GROUPS)
        mean = sum(p) / len(p)
        sd = math.sqrt(sum((v - mean) ** 2 for v in p) / len(p))
        self.assertAlmostEqual(sd, 0.300, places=9)
        acc = sum(1 for a, b in zip(p, y) if (a > 0.5) == bool(b)) / len(p)
        self.assertAlmostEqual(acc, 0.800, places=9)
        self.assertEqual(len(reliability_bins(p, y, n_bins=10)), 2)


if __name__ == "__main__":
    unittest.main()
