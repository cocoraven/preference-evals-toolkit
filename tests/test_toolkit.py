import unittest
from preference_evals.bradley_terry import fit_bradley_terry, win_probability
from preference_evals.calibration import brier_score, expected_calibration_error
from preference_evals.drift import population_stability_index, win_rate_shift
from preference_evals.exposure import coverage, position_bias
from preference_evals.propensity import ipw_estimate

class ToolkitTests(unittest.TestCase):
    def test_calibration_perfect(self):
        assert brier_score([1.0, 0.0], [1, 0]) == 0.0
        assert expected_calibration_error([1.0, 0.0], [1, 0]) == 0.0

    def test_bradley_terry_orders_winner(self):
        s = fit_bradley_terry([('a', 'b')] * 8 + [('b', 'a')] * 2)
        assert s['a'] > s['b']
        assert win_probability('a', 'b', s) > 0.5

    def test_exposure_and_bias(self):
        assert coverage([('a', 'b')], ['a', 'b', 'c'])['missing'] == ['c']
        assert position_bias([{'winner_position': 'A'}, {'winner_position': 'B'}])['a_win_rate'] == 0.5

    def test_propensity_and_drift(self):
        assert ipw_estimate([1.0], [0.5]) == 2.0
        assert population_stability_index([0.5, 0.5], [0.5, 0.5]) == 0.0
        assert win_rate_shift([0, 1], [1, 1])['shift'] == 0.5

if __name__ == "__main__":
    unittest.main()
