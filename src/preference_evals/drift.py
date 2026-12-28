"""Drift diagnostics: population stability and win-rate shifts."""
import math

def population_stability_index(expected, actual, eps=1e-6):
    if len(expected) != len(actual):
        raise ValueError('equal lengths required')
    return sum((a - e) * math.log(max(a, eps) / max(e, eps)) for e, a in zip(expected, actual))

def win_rate_shift(before, after):
    """before/after: sequences of 0/1 outcomes."""
    if not before or not after:
        raise ValueError('non-empty inputs required')
    b, a = sum(before) / len(before), sum(after) / len(after)
    return {'before': b, 'after': a, 'shift': a - b}

def rolling_win_rate(outcomes, window=20):
    return [sum(outcomes[i:i + window]) / len(outcomes[i:i + window]) for i in range(0, len(outcomes), window)]
