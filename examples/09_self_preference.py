"""Self-preference audit for LLM judges. Synthetic, deterministic.

200 answer pairs. A and B are equal quality by construction. The same
200 pairs are judged three times:

  judge from family A: A wins 140, B wins 60
  judge from family B: A wins 60, B wins 140
  neutral judge:       A wins 100, B wins 100

Each family judge crowns its own family 0.700 of the time, so the
own-family win rate across both family judges is 0.700 against a
neutral-judge rate of exactly 0.500: a self-preference gap of +0.200
built into the judge, not the answers. Report only the A-family judge
and the headline reads A winning 0.700. Average the two family judges
and A is exactly 0.500, the coin flip between equals that was built in.

Moral: when the judge shares a family with a contestant, the win rate
is partly a family reunion. Report who judged, rotate judges across
families, and put a neutral or human check next to every judge
headline, or every lab wins its own eval.
"""

# (judge_family, pairs, a_wins)
PANELS = [
    ("A", 200, 140),        # A-family judge favours A
    ("B", 200, 60),         # B-family judge favours B by the same margin
    ("neutral", 200, 100),  # neutral judge sees the coin flip
]


def audit(panels=PANELS):
    by_judge = {family: wins / pairs for family, pairs, wins in panels}
    family_panels = [p for p in panels if p[0] in ("A", "B")]
    own_wins = sum(
        wins if family == "A" else pairs - wins
        for family, pairs, wins in family_panels
    )
    own_pairs = sum(pairs for _, pairs, _ in family_panels)
    a_wins_family = sum(wins for _, _, wins in family_panels)
    return {
        "pairs_per_panel": panels[0][1],
        "a_win_rate_a_judge": by_judge["A"],
        "a_win_rate_b_judge": by_judge["B"],
        "a_win_rate_neutral_judge": by_judge["neutral"],
        "own_family_win_rate": own_wins / own_pairs,
        "self_preference_gap": own_wins / own_pairs - by_judge["neutral"],
        "a_win_rate_family_averaged": a_wins_family / own_pairs,
        "judge_disagreement_on_a": by_judge["A"] - by_judge["B"],
    }


if __name__ == "__main__":
    r = audit()
    print("synthetic self-preference audit: 200 equal-quality pairs, 3 judges")
    print(f"pairs per panel {r['pairs_per_panel']}")
    print(f"A win rate, A-family judge {r['a_win_rate_a_judge']:.3f}")
    print(f"A win rate, B-family judge {r['a_win_rate_b_judge']:.3f}")
    print(f"A win rate, neutral judge {r['a_win_rate_neutral_judge']:.3f}")
    print(f"own-family win rate {r['own_family_win_rate']:.3f}")
    print(f"self-preference gap vs neutral {r['self_preference_gap']:+.3f}")
    print(f"A win rate, family judges averaged {r['a_win_rate_family_averaged']:.3f}")
    print(f"A win rate spread across family judges {r['judge_disagreement_on_a']:.3f}")
    print("headline 0.700 is a family reunion wearing a quality costume.")
