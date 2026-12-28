from preference_evals.calibration import brier_score, expected_calibration_error, reliability_bins

p = [0.9, 0.8, 0.6, 0.4, 0.2, 0.1]
y = [1, 1, 1, 0, 0, 0]
print('brier', brier_score(p, y))
print('ece', expected_calibration_error(p, y))
print(reliability_bins(p, y, n_bins=5))
