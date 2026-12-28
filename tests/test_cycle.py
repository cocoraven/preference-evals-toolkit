import unittest

from preference_evals import (
    cycle_triads,
    expected_calibration_error,
    fit_bradley_terry,
    log_loss,
    win_probability,
)

DIRECTED_PAIRS = [("A", "B"), ("B", "C"), ("C", "A")]


def build_rows(per_pair=3000, win_rate=0.75):
    wins = int(per_pair * win_rate)
    rows = []
    for a, b in DIRECTED_PAIRS:
        rows += [(a, b, True)] * wins
        rows += [(a, b, False)] * (per_pair - wins)
    return rows


class CycleCalibrationTest(unittest.TestCase):
    def test_scalar_fit_predicts_coin_flips_on_a_cycle(self):
        rows = build_rows()
        pairs = [(a, b) if won else (b, a) for a, b, won in rows]
        strengths = fit_bradley_terry(pairs)
        for a, b in DIRECTED_PAIRS:
            self.assertAlmostEqual(win_probability(a, b, strengths), 0.5, places=6)
        p = [win_probability(a, b, strengths) for a, b, _ in rows]
        y = [1 if won else 0 for _, _, won in rows]
        self.assertAlmostEqual(expected_calibration_error(p, y), 0.25, places=6)
        self.assertAlmostEqual(log_loss(p, y), 0.693147, places=6)

    def test_cycle_is_flagged_as_cyclic_triad(self):
        self.assertEqual(cycle_triads(build_rows())["cyclic_share"], 1.0)


if __name__ == "__main__":
    unittest.main()
