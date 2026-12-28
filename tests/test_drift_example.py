import unittest

from preference_evals import population_stability_index, win_rate_shift


class DriftExampleTest(unittest.TestCase):
    def test_reason_tag_psi_is_0_550(self):
        psi = population_stability_index([0.5, 0.3, 0.2], [0.2, 0.3, 0.5])
        self.assertAlmostEqual(psi, 0.549774439124493, places=9)

    def test_small_wobble_psi_is_0_010(self):
        psi = population_stability_index([0.5, 0.5], [0.55, 0.45])
        self.assertAlmostEqual(psi, 0.010033534773107564, places=9)

    def test_win_rate_shift_is_minus_0_150(self):
        shift = win_rate_shift([1] * 600 + [0] * 400, [1] * 450 + [0] * 550)
        self.assertAlmostEqual(shift["before"], 0.600, places=9)
        self.assertAlmostEqual(shift["after"], 0.450, places=9)
        self.assertAlmostEqual(shift["shift"], -0.150, places=9)


if __name__ == "__main__":
    unittest.main()
