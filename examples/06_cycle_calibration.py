"""Reason compression reads as indifference (synthetic, deterministic).

A beats B, B beats C and C beats A, each in 75% of 3,000 comparisons.
No scalar strength per item can represent that cycle, so the
Bradley-Terry fit predicts a coin flip for every pair while the
observed win rate is 0.75. Run from the repo root after
``pip install .``, or with ``PYTHONPATH=src``.
"""

from preference_evals import (
    cycle_triads,
    expected_calibration_error,
    fit_bradley_terry,
    log_loss,
    win_probability,
)

DIRECTED_PAIRS = [("A", "B"), ("B", "C"), ("C", "A")]
PER_PAIR = 3000
WIN_RATE = 0.75


def build_rows():
    wins = int(PER_PAIR * WIN_RATE)
    rows = []
    for a, b in DIRECTED_PAIRS:
        rows += [(a, b, True)] * wins
        rows += [(a, b, False)] * (PER_PAIR - wins)
    return rows


def main():
    rows = build_rows()
    pairs = [(a, b) if won else (b, a) for a, b, won in rows]
    strengths = fit_bradley_terry(pairs)
    for a, b in DIRECTED_PAIRS:
        print(f"P({a} beats {b}) predicted {win_probability(a, b, strengths):.3f}, observed {WIN_RATE:.2f}")
    p = [win_probability(a, b, strengths) for a, b, _ in rows]
    y = [1 if won else 0 for _, _, won in rows]
    print(f"ECE {expected_calibration_error(p, y):.3f}")
    print(f"log loss {log_loss(p, y):.3f}")
    print(f"cyclic triad share {cycle_triads(rows)['cyclic_share']:.1f}")


if __name__ == "__main__":
    main()
