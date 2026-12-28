"""Logged propensities, or it did not happen (synthetic, deterministic).

A logging policy shows pair type X 90% of the time and pair type Y 10%
of the time. X wins half its comparisons, Y wins 90% of its. In 1,000
logged events that is 900 X rows (450 wins) and 100 Y rows (90 wins),
so the naive logged win rate is 0.54. Under uniform pair selection the
true average is (0.5 + 0.9) / 2 = 0.70. Self-normalised IPW with the
logged propensities recovers 0.70 exactly, but the effective sample
size is only 360 of the 1,000 rows: debiasing is not free, and you
cannot do it at all if the propensity was never logged. Run from the
repo root after ``pip install .``, or with ``PYTHONPATH=src``.
"""

from preference_evals import effective_sample_size, self_normalised_ipw

# (rows, wins, logged propensity of that presentation)
STRATA = [(900, 450, 0.9), (100, 90, 0.1)]


def build_logged():
    outcomes, propensities = [], []
    for rows, wins, propensity in STRATA:
        outcomes += [1] * wins + [0] * (rows - wins)
        propensities += [propensity] * rows
    return outcomes, propensities


def main():
    outcomes, propensities = build_logged()
    naive = sum(outcomes) / len(outcomes)
    print(f"logged rows {len(outcomes)}")
    print(f"naive logged win rate {naive:.3f}")
    print(f"self-normalised IPW {self_normalised_ipw(outcomes, propensities):.3f}")
    print(f"uniform-selection truth {(0.5 + 0.9) / 2:.3f}")
    print(f"effective sample size {effective_sample_size(propensities):.0f} of {len(outcomes)}")


if __name__ == "__main__":
    main()
