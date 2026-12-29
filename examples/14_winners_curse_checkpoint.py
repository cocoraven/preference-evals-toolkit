"""Winner's curse checkpoint selection audit.

Synthetic, deterministic. No model was run.

Ten checkpoints with identical true skill are scored on the same
100-item eval. Noise alone spreads their observed scores. Picking
the best checkpoint on that eval and then reporting that same eval
score as the result selects for lucky noise, so the headline reads
higher than the skill every checkpoint actually has. A fresh
holdout for the selected checkpoint regresses back toward the mean.
"""


def audit(observed_correct: list, items: int, holdout_correct: int) -> dict:
    scores = [count / items for count in observed_correct]
    mean_score = sum(scores) / len(scores)
    best_score = max(scores)
    holdout_score = holdout_correct / items
    return {
        "checkpoints": len(observed_correct),
        "items": items,
        "mean_score": mean_score,
        "best_score": best_score,
        "selection_inflation": best_score - mean_score,
        "holdout_score": holdout_score,
        "regression_from_headline": holdout_score - best_score,
    }


def main() -> None:
    # 10 equal-skill checkpoints, 100 eval items each. Observed
    # correct counts sum to 600, so the mean score is exactly 0.600.
    observed = [52, 55, 57, 58, 59, 60, 61, 62, 65, 71]
    # The selected checkpoint scores 59/100 on a fresh holdout.
    result = audit(observed_correct=observed, items=100, holdout_correct=59)
    print("checkpoints: 10, equal true skill, 100 eval items each")
    print(f"mean observed score: {result['mean_score']:.3f}")
    print(f"best checkpoint on selection eval: {result['best_score']:.3f} (71/100)")
    print(f"selection inflation: +{result['selection_inflation']:.3f}")
    print(f"selected checkpoint on fresh holdout: {result['holdout_score']:.3f} (59/100)")
    print(f"regression from headline: {result['regression_from_headline']:.3f}")
    print("select on one set, report on another. otherwise the max is noise wearing a medal.")


if __name__ == "__main__":
    main()
