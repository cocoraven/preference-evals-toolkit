import unittest

from preference_evals import coverage, exposure_counts, position_bias

A_SEATED_FIRST = (
    [("model_a", "model_b", "model_a")] * 120
    + [("model_a", "model_b", "model_b")] * 40
)
B_SEATED_FIRST = (
    [("model_b", "model_a", "model_b")] * 30
    + [("model_b", "model_a", "model_a")] * 10
)
RECORDS = A_SEATED_FIRST + B_SEATED_FIRST


def naive_rate(item):
    return sum(1 for _, _, w in RECORDS if w == item) / len(RECORDS)


def slot_rate(item, slot):
    seated = [r for r in RECORDS if r[slot] == item]
    return sum(1 for _, _, w in seated if w == item) / len(seated)


class ExposureExampleTest(unittest.TestCase):
    def test_naive_gap_is_pure_seating(self):
        self.assertAlmostEqual(naive_rate("model_a"), 0.650, places=9)
        self.assertAlmostEqual(naive_rate("model_b"), 0.350, places=9)

    def test_slot_conditional_rates_are_identical(self):
        for item in ("model_a", "model_b"):
            self.assertAlmostEqual(slot_rate(item, 0), 0.750, places=9)
            self.assertAlmostEqual(slot_rate(item, 1), 0.250, places=9)

    def test_position_bias_and_coverage(self):
        bias = position_bias(
            [{"winner_position": "A" if w == a else "B"} for a, _, w in RECORDS]
        )
        self.assertEqual(bias["n"], 200)
        self.assertAlmostEqual(bias["a_win_rate"], 0.750, places=9)
        pairs = [(a, b) for a, b, _ in RECORDS]
        self.assertEqual(exposure_counts(pairs), {"model_a": 200, "model_b": 200})
        cov = coverage(pairs, ["model_a", "model_b", "model_c", "model_d"])
        self.assertAlmostEqual(cov["fraction"], 0.500, places=9)
        self.assertEqual(cov["missing"], ["model_c", "model_d"])


if __name__ == "__main__":
    unittest.main()
