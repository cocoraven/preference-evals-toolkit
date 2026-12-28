"""Inverse-propensity weighting for logged preference data."""

def clip_propensity(p, lo=0.01, hi=0.99):
    return min(hi, max(lo, p))

def ipw_estimate(outcomes, propensities, clip=0.01):
    if len(outcomes) != len(propensities) or not outcomes:
        raise ValueError('equal non-empty inputs required')
    return sum(o / clip_propensity(p, clip) for o, p in zip(outcomes, propensities)) / len(outcomes)

def self_normalised_ipw(outcomes, propensities, clip=0.01):
    w = [1 / clip_propensity(p, clip) for p in propensities]
    return sum(o * wi for o, wi in zip(outcomes, w)) / sum(w)

def effective_sample_size(propensities, clip=0.01):
    w = [1 / clip_propensity(p, clip) for p in propensities]
    return sum(w) ** 2 / sum(wi ** 2 for wi in w) if w else 0.0
