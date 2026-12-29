"""Perfect ECE, zero information: calibration is not sharpness.

Synthetic, deterministic, checkable by hand. Two predictors grade the
same 1,000 preference comparisons, of which the first-listed item wins
600, a base rate of 0.600.

The constant predictor says 0.600 for every pair. It is perfectly
calibrated by construction: predicted 0.600, observed 0.600, ECE
0.000. It also never distinguishes one pair from another. Its
prediction variance is 0, its Brier score is 0.240, its log loss is
0.673, and thresholding at 0.5 calls every pair a win for accuracy
0.600, which is just the base rate wearing a costume.

The sharp predictor splits the same 1,000 pairs in half. On 500 pairs
it says 0.900 and the first item wins 450. On the other 500 it says
0.300 and the first item wins 150. Same 600 wins overall, same ECE
0.000, but now the predictions carry information: Brier 0.150, log
loss 0.468, prediction standard deviation 0.300, and threshold
accuracy 0.800.

ECE alone cannot tell these two apart. A model can ace calibration by
refusing to have an opinion, which is exactly what a reward model
trained on compressed, policy-selected labels learns to do. Report
ECE next to a proper scoring rule (Brier or log loss) and the spread
of the predictions themselves, or the safest model wins your eval.
Run from the repo root after ``pip install .``, or with
``PYTHONPATH=src``.
"""

import math

from preference_evals import (
    brier_score,
    expected_calibration_error,
    log_loss,
    reliability_bins,
)

# (predicted probability, wins, n) per group. Both predictors face the
# same 600 wins in 1,000 comparisons.
CONSTANT_GROUPS = [(0.600, 600, 1000)]
SHARP_GROUPS = [(0.900, 450, 500), (0.300, 150, 500)]


def expand(groups):
    p, y = [], []
    for prob, wins, n in groups:
        p += [prob] * n
        y += [1] * wins + [0] * (n - wins)
    return p, y


def prediction_sd(p):
    mean = sum(p) / len(p)
    return math.sqrt(sum((v - mean) ** 2 for v in p) / len(p))


def threshold_accuracy(p, y):
    return sum(1 for a, b in zip(p, y) if (a > 0.5) == bool(b)) / len(p)


def report(name, groups):
    p, y = expand(groups)
    print(f"{name}: base rate {sum(y)}/{len(y)} = {sum(y) / len(y):.3f}")
    for b in reliability_bins(p, y, n_bins=10):
        print(f"  bin n {b['n']} mean_p {b['mean_p']:.3f} rate {b['rate']:.3f}")
    print(f"  ECE {expected_calibration_error(p, y):.3f}")
    print(f"  Brier {brier_score(p, y):.3f} log loss {log_loss(p, y):.3f}")
    print(f"  prediction sd {prediction_sd(p):.3f}")
    print(f"  threshold accuracy {threshold_accuracy(p, y):.3f}")


def main():
    report("constant predictor", CONSTANT_GROUPS)
    report("sharp predictor", SHARP_GROUPS)
    print("same ECE 0.000, one predictor knows nothing, the other separates pairs")


if __name__ == "__main__":
    main()
