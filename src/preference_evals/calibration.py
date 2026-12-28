"""Calibration metrics for predicted preference probabilities."""
import math

def _check(p, y):
    if len(p) != len(y) or not p:
        raise ValueError('p and y must be non-empty and equal length')
    if any(not 0 <= v <= 1 for v in p) or any(v not in (0, 1) for v in y):
        raise ValueError('p in [0,1], y in {0,1}')

def brier_score(p, y):
    _check(p, y)
    return sum((a - b) ** 2 for a, b in zip(p, y)) / len(p)

def log_loss(p, y, eps=1e-15):
    _check(p, y)
    return -sum(b * math.log(max(a, eps)) + (1 - b) * math.log(max(1 - a, eps)) for a, b in zip(p, y)) / len(p)

def reliability_bins(p, y, n_bins=10):
    _check(p, y)
    bins = []
    for i in range(n_bins):
        lo, hi = i / n_bins, (i + 1) / n_bins
        idx = [j for j, v in enumerate(p) if lo <= v < hi or (i == n_bins - 1 and v == 1)]
        if idx:
            bins.append({'lo': lo, 'hi': hi, 'n': len(idx), 'mean_p': sum(p[j] for j in idx) / len(idx), 'rate': sum(y[j] for j in idx) / len(idx)})
    return bins

def expected_calibration_error(p, y, n_bins=10):
    return sum(b['n'] / len(p) * abs(b['mean_p'] - b['rate']) for b in reliability_bins(p, y, n_bins))
