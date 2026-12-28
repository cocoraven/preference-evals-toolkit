"""Drift flags movement, not causes (synthetic, deterministic).

Week 1, the reason tags on winning comparisons split price 50%,
quality 30%, speed 20%. Week 2 they split price 20%, quality 30%,
speed 50%. The population stability index between those two
distributions is 0.550, way past the usual 0.25 "major shift" rule of
thumb, and the headline win rate falls from 0.600 to 0.450 over
1,000 comparisons each week. A small wobble for contrast: 50/50 to
55/45 gives PSI 0.010, basically nothing.

Here is the catch. Those exact numbers arise if user taste changed,
and they also arise if the exposure policy started showing speed-led
items more often while taste stayed put. PSI and win-rate shift
cannot tell those two stories apart. Check whether the policy
changed before concluding that preference did. Run from the repo root
after ``pip install .``, or with ``PYTHONPATH=src``.
"""

from preference_evals import population_stability_index, win_rate_shift

WEEK_1_TAGS = [0.5, 0.3, 0.2]  # price, quality, speed
WEEK_2_TAGS = [0.2, 0.3, 0.5]
WEEK_1_WINS = [1] * 600 + [0] * 400
WEEK_2_WINS = [1] * 450 + [0] * 550


def main():
    shift = win_rate_shift(WEEK_1_WINS, WEEK_2_WINS)
    print(f"win rate week 1 {shift['before']:.3f}")
    print(f"win rate week 2 {shift['after']:.3f}")
    print(f"win rate shift {shift['shift']:+.3f}")
    print(f"reason-tag PSI {population_stability_index(WEEK_1_TAGS, WEEK_2_TAGS):.3f}")
    print(f"small-wobble PSI {population_stability_index([0.5, 0.5], [0.55, 0.45]):.3f}")
    print("same numbers if taste moved or if the exposure policy moved")


if __name__ == "__main__":
    main()
