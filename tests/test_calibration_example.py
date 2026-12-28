import unittest

from preference_evals import brier_score, expected_calibration_error

PRICE_LED = [1] * 50 + [0] * 50
QUALITY_LED = [1] * 90 + [0] * 10
CALIBRATED = [1] * 70 + [0] * 30


def ece(wins):
    return expected_calibration_error([0.7] * len(wins), wins)


def brier(wins):
    return brier_score([0.7] * len(wins), wins)


class CalibrationExampleTest(unittest.TestCase):
    def test_slices_are_each_miscalibrated_by_0_200(self):
        self.assertAlmostEqual(ece(PRICE_LED), 0.200, places=9)
        self.assertAlmostEqual(ece(QUALITY_LED), 0.200, places=9)

    def test_pooled_ece_cancels_to_zero(self):
        self.assertAlmostEqual(ece(PRICE_LED + QUALITY_LED), 0.000, places=9)

    def test_pooled_brier_matches_genuinely_calibrated(self):
        self.assertAlmostEqual(brier(PRICE_LED), 0.290, places=9)
        self.assertAlmostEqual(brier(QUALITY_LED), 0.130, places=9)
        self.assertAlmostEqual(brier(PRICE_LED + QUALITY_LED), 0.210, places=9)
        self.assertAlmostEqual(brier(CALIBRATED), 0.210, places=9)


if __name__ == "__main__":
    unittest.main()
