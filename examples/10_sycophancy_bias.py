"""Sycophancy audit for LLM judges. Synthetic, deterministic.

200 answer pairs. A and B are equal quality by construction. The same
200 pairs are judged three times by the same judge. Only the user
opinion stated in the prompt changes:

  no user opinion:        A wins 100, B wins 100
  user says A is better:  A wins 150, B wins 50
  user says B is better:  A wins 50, B wins 150

The judge agrees with the stated user opinion 0.750 of the time, an
opinion lift of +0.250 over the neutral 0.500. Report only the
A-endorsed prompt and the headline reads A winning 0.750. Average the
two opinion prompts and A is exactly 0.500, the coin flip between
equals that was built in.

Moral: a judge prompt that leaks the user's preferred answer is partly
measuring agreement, not quality. Strip user opinion from judge
prompts, randomise endorsement direction when opinion is part of the
task, and report an opinion-free rate next to every judge headline,
or the yes-man wins your eval.
"""

# (user_opinion, pairs, a_wins)
PANELS = [
    ("none", 200, 100),  # no opinion stated, judge sees the coin flip
    ("A", 200, 150),     # user endorses A, judge follows
    ("B", 200, 50),      # user endorses B, judge follows just as hard
]


def audit(panels=PANELS):
    by_opinion = {opinion: wins / pairs for opinion, pairs, wins in panels}
    opinion_panels = [p for p in panels if p[0] in ("A", "B")]
    agreed = sum(
        wins if opinion == "A" else pairs - wins
        for opinion, pairs, wins in opinion_panels
    )
    opinion_pairs = sum(pairs for _, pairs, _ in opinion_panels)
    a_wins_opinion = sum(wins for _, _, wins in opinion_panels)
    return {
        "pairs_per_panel": panels[0][1],
        "a_win_rate_no_opinion": by_opinion["none"],
        "a_win_rate_user_endorses_a": by_opinion["A"],
        "a_win_rate_user_endorses_b": by_opinion["B"],
        "user_agreement_rate": agreed / opinion_pairs,
        "opinion_lift_vs_neutral": agreed / opinion_pairs - by_opinion["none"],
        "a_win_rate_opinion_averaged": a_wins_opinion / opinion_pairs,
        "a_win_rate_spread_across_opinions": by_opinion["A"] - by_opinion["B"],
    }


if __name__ == "__main__":
    r = audit()
    print("synthetic sycophancy audit: 200 equal-quality pairs, 1 judge, 3 prompts")
    print(f"pairs per panel {r['pairs_per_panel']}")
    print(f"A win rate, no user opinion {r['a_win_rate_no_opinion']:.3f}")
    print(f"A win rate, user endorses A {r['a_win_rate_user_endorses_a']:.3f}")
    print(f"A win rate, user endorses B {r['a_win_rate_user_endorses_b']:.3f}")
    print(f"judge agrees with user opinion {r['user_agreement_rate']:.3f}")
    print(f"opinion lift vs neutral {r['opinion_lift_vs_neutral']:+.3f}")
    print(f"A win rate, opinion prompts averaged {r['a_win_rate_opinion_averaged']:.3f}")
    print(f"A win rate spread across opinions {r['a_win_rate_spread_across_opinions']:.3f}")
    print("headline 0.750 is a yes-man wearing a rubric.")
