"""A perfect headline ECE can be cancellation, not calibration.

Synthetic, deterministic, checkable by hand. The model predicts a
0.700 win probability for every one of 200 comparisons. Split by the
reason the winner won, the picture splits too: on 100 price-led pairs
the predicted side wins only 50, and on 100 quality-led pairs it wins
90. Each slice is miscalibrated by 0.200, in opposite directions.

Pool the slices and the errors cancel exactly. The observed win rate
is 140 of 200, which is 0.700, so headline ECE is 0.000. Even the
Brier score hides it: pooled Brier is 0.210, exactly the Brier of a
genuinely calibrated model that predicts 0.700 and wins 70 of 100.
The slice Briers, 0.290 and 0.130, are where the truth is sitting.

Calibration is a conditional claim. Report it by the slices your
logging kept, reason tags included, or opposite errors will happily
average into a clean bill of health. Run from the repo root after
``pip install .``, or with ``PYTHONPATH=src``.
"""

from preference_evals import brier_score, expected_calibration_error

PREDICTED = 0.7
PRICE_LED_WINS = [1] * 50 + [0] * 50
QUALITY_LED_WINS = [1] * 90 + [0] * 10
CALIBRATED_WINS = [1] * 70 + [0] * 30


def _report(label, wins):
    p = [PREDICTED] * len(wins)
    rate = sum(wins) / len(wins)
    print(f"{label} n {len(wins)} predicted {PREDICTED:.3f} observed {rate:.3f}")
    print(f"{label} ECE {expected_calibration_error(p, wins):.3f}")
    print(f"{label} Brier {brier_score(p, wins):.3f}")


def main():
    _report("price-led", PRICE_LED_WINS)
    _report("quality-led", QUALITY_LED_WINS)
    _report("pooled", PRICE_LED_WINS + QUALITY_LED_WINS)
    _report("genuinely calibrated", CALIBRATED_WINS)
    print("headline ECE 0.000 is two 0.200 errors cancelling, not calibration")


if __name__ == "__main__":
    main()
