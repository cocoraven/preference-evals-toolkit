"""Judge-bias scorecard. Synthetic, deterministic, no new data.

Runs the four judge audits in this folder (07 to 10) and puts them on
one page. In every audit the answers are equal quality by construction,
so the controlled A win rate is 0.500. What changes is only the naive
headline a careless eval would report:

  position     single order reports A 0.700, swap-averaged 0.500
  verbosity    raw reports A 0.650, length-controlled 0.500
  self-pref    own-family judge reports A 0.700, family-averaged 0.500
  sycophancy   user endorses A reports 0.750, opinion-averaged 0.500

Mean naive headline 0.700, mean controlled 0.500. Four different
mechanisms, one shape: the headline measures the measurement setup,
and the control that removes it is cheap and known in advance.

Moral: never report a judge win rate alone. Report it next to the
swap, length, judge-identity and opinion controls, or the eval is
grading its own seating chart, token count, family reunion and
yes-man at once.
"""

import importlib.util
import pathlib

_HERE = pathlib.Path(__file__).resolve().parent


def _load(filename):
    spec = importlib.util.spec_from_file_location(
        filename[:-3], _HERE / filename
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def scorecard():
    position = _load("07_position_swap.py").audit()
    verbosity = _load("08_verbosity_bias.py").audit()
    self_pref = _load("09_self_preference.py").audit()
    sycophancy = _load("10_sycophancy_bias.py").audit()
    rows = [
        {
            "bias": "position",
            "naive_headline": position["a_win_rate_single_order"],
            "controlled": position["a_win_rate_swap_averaged"],
            "diagnostic": position["flip_share"],
            "diagnostic_name": "winner flips on swap",
        },
        {
            "bias": "verbosity",
            "naive_headline": verbosity["a_win_rate_raw"],
            "controlled": verbosity["a_win_rate_length_controlled"],
            "diagnostic": verbosity["longer_answer_win_rate"],
            "diagnostic_name": "longer answer wins",
        },
        {
            "bias": "self-preference",
            "naive_headline": self_pref["a_win_rate_a_judge"],
            "controlled": self_pref["a_win_rate_family_averaged"],
            "diagnostic": self_pref["own_family_win_rate"],
            "diagnostic_name": "own family wins",
        },
        {
            "bias": "sycophancy",
            "naive_headline": sycophancy["a_win_rate_user_endorses_a"],
            "controlled": sycophancy["a_win_rate_opinion_averaged"],
            "diagnostic": sycophancy["user_agreement_rate"],
            "diagnostic_name": "judge agrees with user",
        },
    ]
    for row in rows:
        row["headline_inflation"] = row["naive_headline"] - row["controlled"]
    return {
        "rows": rows,
        "mean_naive_headline": sum(r["naive_headline"] for r in rows) / len(rows),
        "mean_controlled": sum(r["controlled"] for r in rows) / len(rows),
        "max_headline_inflation": max(r["headline_inflation"] for r in rows),
    }


if __name__ == "__main__":
    s = scorecard()
    print("synthetic judge-bias scorecard: 4 audits, equal quality throughout")
    for r in s["rows"]:
        print(
            f"{r['bias']:<16} naive {r['naive_headline']:.3f}  "
            f"controlled {r['controlled']:.3f}  "
            f"inflation {r['headline_inflation']:+.3f}  "
            f"{r['diagnostic_name']} {r['diagnostic']:.3f}"
        )
    print(f"mean naive headline {s['mean_naive_headline']:.3f}")
    print(f"mean controlled {s['mean_controlled']:.3f}")
    print(f"max headline inflation {s['max_headline_inflation']:+.3f}")
    print("four biases, one coin flip. report the controls or do not report.")
