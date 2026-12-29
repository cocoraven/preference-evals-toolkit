"""Invalid extraction denominator audit.

Synthetic, deterministic. No model was run.

Strict-match extraction sometimes returns an invalid marker when a
response has no parseable answer letter. Dropping those rows before
scoring quietly changes the denominator, so accuracy rises without
the model improving. This audit keeps every response in the count.
"""


def audit(correct: int, wrong: int, invalid: int) -> dict:
    total = correct + wrong + invalid
    extracted = correct + wrong
    return {
        "total": total,
        "extracted": extracted,
        "invalid_rate": invalid / total,
        "accuracy_dropping_invalid": correct / extracted,
        "accuracy_all_responses": correct / total,
        "inflation": correct / extracted - correct / total,
    }


def main() -> None:
    # 200 responses: 120 correct, 40 wrong, 40 unparseable.
    result = audit(correct=120, wrong=40, invalid=40)
    print("responses: 200 (120 correct, 40 wrong, 40 invalid)")
    print(f"invalid rate: {result['invalid_rate']:.3f}")
    print(
        "accuracy dropping invalid: "
        f"{result['accuracy_dropping_invalid']:.3f} (120/160)"
    )
    print(
        "accuracy over all responses: "
        f"{result['accuracy_all_responses']:.3f} (120/200)"
    )
    print(f"inflation from dropping invalid: +{result['inflation']:.3f}")
    print("same model, same answers. only the denominator moved.")


if __name__ == "__main__":
    main()
