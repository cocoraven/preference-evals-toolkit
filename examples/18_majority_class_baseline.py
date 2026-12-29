"""Majority-class baseline audit.

Synthetic and deterministic. No model was run, and no benchmark score
is claimed. 200 labelled items: 180 negative, 20 positive. A classifier
that always predicts negative scores 0.900 accuracy while finding zero
positives. Accuracy without the class balance and a majority baseline
rewards predicting the base rate and calling it skill.

Run: python3 examples/18_majority_class_baseline.py
"""

NEGATIVES = 180
POSITIVES = 20


def audit():
    total = NEGATIVES + POSITIVES
    # Always predict negative: every negative is correct, every
    # positive is missed.
    true_negatives = NEGATIVES
    false_negatives = POSITIVES
    true_positives = 0
    false_positives = 0
    accuracy = (true_negatives + true_positives) / total
    negative_recall = true_negatives / NEGATIVES
    positive_recall = true_positives / POSITIVES
    balanced_accuracy = (negative_recall + positive_recall) / 2
    return {
        "total": total,
        "negatives": NEGATIVES,
        "positives": POSITIVES,
        "positive_rate": POSITIVES / total,
        "true_negatives": true_negatives,
        "false_negatives": false_negatives,
        "true_positives": true_positives,
        "false_positives": false_positives,
        "accuracy": accuracy,
        "negative_recall": negative_recall,
        "positive_recall": positive_recall,
        "balanced_accuracy": balanced_accuracy,
        "accuracy_minus_balanced": accuracy - balanced_accuracy,
    }


def main():
    result = audit()
    print("200 items: 180 negative, 20 positive (positive rate 0.100)")
    print("classifier: always predict negative, no model involved")
    print(f"correct: {result['true_negatives']} of {result['total']}")
    print(f"accuracy: {result['accuracy']:.3f}")
    print(f"positive recall: {result['positive_recall']:.3f} "
          f"({result['true_positives']} of {result['positives']} found)")
    print(f"negative recall: {result['negative_recall']:.3f}")
    print(f"balanced accuracy: {result['balanced_accuracy']:.3f}")
    print(f"accuracy minus balanced accuracy: "
          f"{result['accuracy_minus_balanced']:+.3f}")
    print("rule: report class balance, per-class recall and the")
    print("majority-class baseline next to every accuracy headline")


if __name__ == "__main__":
    main()
