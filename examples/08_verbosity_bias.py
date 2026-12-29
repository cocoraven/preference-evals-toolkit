"""Verbosity-bias audit for LLM judges. Synthetic, deterministic.

200 answer pairs. A and B are equal quality by construction; the only
difference is length. A is the verbose model, so A is longer in most
pairs, and the judge rewards length:

  A longer by 200 tokens, 160 pairs: A wins 120, B wins 40
  A shorter by 200 tokens, 40 pairs: A wins 10, B wins 30

Raw headline: A wins 130 of 200, a clean-looking 0.650. Stratify by
who is longer and the story flips: A wins 0.750 when A is longer and
0.250 when A is shorter. The longer answer wins 0.750 of verdicts
whoever wrote it. Average the two length strata equally, the way a
length-controlled win rate does, and A is exactly 0.500: a coin flip
between equals, which is the ground truth we built in.

Moral: a judge win rate without a length control is partly a token
count. Report mean length gap and length-controlled win rate next to
every judge headline, or the verbose model wins your eval by padding.
"""

# (a_length_gap_tokens, pairs, a_wins)
GROUPS = [
    (200, 160, 120),   # A longer, judge rewards it
    (-200, 40, 10),    # A shorter, judge punishes it
]


def audit(groups=GROUPS):
    pairs = sum(n for _, n, _ in groups)
    a_wins = sum(w for _, _, w in groups)
    longer_wins = sum(
        w if gap > 0 else n - w for gap, n, w in groups
    )
    stratum_rates = [w / n for _, n, w in groups]
    return {
        "pairs": pairs,
        "a_win_rate_raw": a_wins / pairs,
        "longer_answer_win_rate": longer_wins / pairs,
        "a_win_rate_when_longer": stratum_rates[0],
        "a_win_rate_when_shorter": stratum_rates[1],
        "a_win_rate_length_controlled": sum(stratum_rates) / len(stratum_rates),
        "mean_length_gap_tokens": sum(gap * n for gap, n, _ in groups) / pairs,
        "a_longer_share": groups[0][1] / pairs,
    }


if __name__ == "__main__":
    r = audit()
    print("synthetic verbosity-bias audit: 200 pairs, equal quality, length differs")
    print(f"pairs {r['pairs']}")
    print(f"A win rate, raw {r['a_win_rate_raw']:.3f}")
    print(f"longer-answer win rate {r['longer_answer_win_rate']:.3f}")
    print(f"A win rate when A longer {r['a_win_rate_when_longer']:.3f}")
    print(f"A win rate when A shorter {r['a_win_rate_when_shorter']:.3f}")
    print(f"A win rate, length-controlled {r['a_win_rate_length_controlled']:.3f}")
    print(f"mean length gap {r['mean_length_gap_tokens']:.0f} tokens, A longer in {r['a_longer_share']:.3f} of pairs")
    print("headline 0.650 is a token count wearing a quality costume.")
