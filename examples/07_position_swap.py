"""Position-swap audit for LLM judges. Synthetic, deterministic.

100 answer pairs, each judged twice: once as (A, B), once as (B, A).
The answers never change. Only the seating does.

  60 pairs: whoever is presented first wins, both times
  20 pairs: whoever is presented second wins, both times
  10 pairs: A wins both orders
  10 pairs: B wins both orders

Headline A win rate over all 200 verdicts is exactly 0.500, which
looks like a fair coin between equals. It is not. The winner flips
with the seating in 80 of 100 pairs, and the first slot wins 0.700
of verdicts. Log only the (A, B) order, as most evals do, and the
same judge reports A winning 0.700: fake strength, manufactured by
presentation order. Swap-averaging recovers 0.500.

Moral: a judge eval that never swaps order cannot tell quality from
seating. Report swap consistency next to every judge win rate.
"""

# (winner when A is first, winner when B is first, pair count)
GROUPS = [
    ("A", "B", 60),  # first-presented wins both times
    ("B", "A", 20),  # second-presented wins both times
    ("A", "A", 10),  # A wins both orders
    ("B", "B", 10),  # B wins both orders
]


def audit(groups=GROUPS):
    pairs = sum(n for _, _, n in groups)
    verdicts = 2 * pairs
    consistent = sum(n for w1, w2, n in groups if w1 == w2)
    # First-slot wins: verdict 1 first slot is A, verdict 2 first is B.
    first_wins = sum(n * ((w1 == "A") + (w2 == "B")) for w1, w2, n in groups)
    a_wins = sum(n * ((w1 == "A") + (w2 == "A")) for w1, w2, n in groups)
    a_wins_a_first_only = sum(n for w1, _, n in groups if w1 == "A")
    return {
        "pairs": pairs,
        "verdicts": verdicts,
        "consistent_share": consistent / pairs,
        "flip_share": 1.0 - consistent / pairs,
        "first_slot_win_rate": first_wins / verdicts,
        "a_win_rate_swap_averaged": a_wins / verdicts,
        "a_win_rate_single_order": a_wins_a_first_only / pairs,
    }


if __name__ == "__main__":
    r = audit()
    print("synthetic position-swap audit: 100 pairs, judged in both orders")
    print(f"pairs {r['pairs']}  verdicts {r['verdicts']}")
    print(f"same winner after swap {r['consistent_share']:.3f}")
    print(f"winner flips with seating {r['flip_share']:.3f}")
    print(f"first-slot win rate {r['first_slot_win_rate']:.3f}")
    print(f"A win rate, swap-averaged {r['a_win_rate_swap_averaged']:.3f}")
    print(f"A win rate, A-first order only {r['a_win_rate_single_order']:.3f}")
    print("headline 0.500 hides a judge reading seating, not answers.")
