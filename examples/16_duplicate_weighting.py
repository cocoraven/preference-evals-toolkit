"""Duplicate weighting audit.

Synthetic and deterministic. No model was run, and no benchmark score
is claimed. An eval file has 200 rows but only 100 unique items:
50 easy items appear three times each and 50 hard items appear once.
Scoring rows instead of unique items silently triples the weight of
the easy slice.

Run: python3 examples/16_duplicate_weighting.py
"""

EASY_UNIQUE = 50
EASY_REPEATS = 3
EASY_CORRECT_UNIQUE = 45
HARD_UNIQUE = 50
HARD_CORRECT_UNIQUE = 15


def audit():
    easy_rows = EASY_UNIQUE * EASY_REPEATS
    hard_rows = HARD_UNIQUE
    total_rows = easy_rows + hard_rows
    unique_items = EASY_UNIQUE + HARD_UNIQUE
    row_correct = EASY_CORRECT_UNIQUE * EASY_REPEATS + HARD_CORRECT_UNIQUE
    unique_correct = EASY_CORRECT_UNIQUE + HARD_CORRECT_UNIQUE
    row_accuracy = row_correct / total_rows
    unique_accuracy = unique_correct / unique_items
    return {
        "total_rows": total_rows,
        "unique_items": unique_items,
        "extra_duplicate_rows": total_rows - unique_items,
        "easy_row_share": easy_rows / total_rows,
        "easy_unique_share": EASY_UNIQUE / unique_items,
        "row_accuracy": row_accuracy,
        "unique_accuracy": unique_accuracy,
        "inflation": row_accuracy - unique_accuracy,
    }


def main():
    result = audit()
    print("200 eval rows, only 100 unique items")
    print("50 easy items repeated 3x (45 of 50 correct each time)")
    print("50 hard items once (15 of 50 correct)")
    print(f"extra duplicate rows: {result['extra_duplicate_rows']}")
    print(f"easy share of rows: {result['easy_row_share']:.3f}")
    print(f"easy share of unique items: {result['easy_unique_share']:.3f}")
    print(f"row accuracy: {result['row_accuracy']:.3f}")
    print(f"unique-item accuracy: {result['unique_accuracy']:.3f}")
    print(f"duplicate inflation: {result['inflation']:+.3f}")
    print("rule: dedupe by item id or weight by unique item, and")
    print("report the duplicate rate next to every headline score")


if __name__ == "__main__":
    main()
