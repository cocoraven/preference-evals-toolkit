"""A 65% win rate can be a seating chart, not a strength gap.

Synthetic, deterministic, checkable by hand. Two items, model_a and
model_b, are compared 200 times. Whoever sits in slot A wins 75% of
the time, whichever item that is: the slot is doing the work, the
items are identical.

The logging policy is not neutral about seating. It puts model_a in
slot A for 160 of the 200 comparisons and model_b there for only 40.
So model_a collects 120 wins from slot A plus 10 from slot B, 130 of
200, a naive win rate of 0.650. model_b gets 0.350. Read naively,
model_a looks stronger. Stratify by slot and the gap vanishes:
model_a wins 0.750 in slot A and 0.250 in slot B, and model_b wins
exactly the same 0.750 and 0.250. Position bias, the slot A win
rate, is 150 of 200, or 0.750.

Balance the seating, 100 comparisons each way, and the same slot
effect gives each item 100 wins: 0.500, the truth. And the catalogue
has four models while only two were ever compared, so coverage is
0.500. A ranking over all four would be inventing the missing half.

Log the slot, audit who got seated where, and never read a win rate
without asking who the policy kept putting first. Run from the repo
root after ``pip install .``, or with ``PYTHONPATH=src``.
"""

from preference_evals import coverage, exposure_counts, position_bias

# (item in slot A, item in slot B, winner). Slot A wins 75% either way.
A_SEATED_FIRST = (
    [("model_a", "model_b", "model_a")] * 120
    + [("model_a", "model_b", "model_b")] * 40
)
B_SEATED_FIRST = (
    [("model_b", "model_a", "model_b")] * 30
    + [("model_b", "model_a", "model_a")] * 10
)
RECORDS = A_SEATED_FIRST + B_SEATED_FIRST
CATALOGUE = ["model_a", "model_b", "model_c", "model_d"]


def win_rate(item, records):
    wins = sum(1 for _, _, winner in records if winner == item)
    return wins, wins / len(records)


def slot_win_rate(item, slot, records):
    seated = [r for r in records if r[slot] == item]
    wins = sum(1 for _, _, winner in seated if winner == item)
    return wins, len(seated), wins / len(seated)


def main():
    pairs = [(a, b) for a, b, _ in RECORDS]
    print("exposure counts", exposure_counts(pairs))
    cov = coverage(pairs, CATALOGUE)
    print(f"coverage {cov['seen']}/{cov['total']} = {cov['fraction']:.3f} missing {cov['missing']}")
    bias = position_bias(
        [{"winner_position": "A" if winner == a else "B"} for a, _, winner in RECORDS]
    )
    print(f"slot A win rate {bias['a_win_rate']:.3f} over n {bias['n']}")
    for item in ("model_a", "model_b"):
        wins, rate = win_rate(item, RECORDS)
        print(f"{item} naive wins {wins}/200 = {rate:.3f}")
        for slot, label in ((0, "slot A"), (1, "slot B")):
            w, n, r = slot_win_rate(item, slot, RECORDS)
            print(f"{item} in {label} wins {w}/{n} = {r:.3f}")
    print("identical items, identical slot rates, naive gap 0.650 vs 0.350 is seating")


if __name__ == "__main__":
    main()
