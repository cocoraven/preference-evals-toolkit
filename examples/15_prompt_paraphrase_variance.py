"""Prompt paraphrase variance audit.

Synthetic and deterministic. No model was run, and no benchmark score
is claimed. The same 200 items are scored under five semantically
equivalent prompt templates. Only the wording changes, so any spread
in the headline is measurement instrument variance, not skill.

Run: python3 examples/15_prompt_paraphrase_variance.py
"""

import math

ITEMS = 200
# Correct counts per template, out of the same 200 items.
CORRECT = [128, 122, 116, 110, 124]


def audit(correct=CORRECT, items=ITEMS):
    scores = [c / items for c in correct]
    mean = sum(scores) / len(scores)
    variance = sum((s - mean) ** 2 for s in scores) / len(scores)
    return {
        "scores": scores,
        "mean": mean,
        "best": max(scores),
        "worst": min(scores),
        "spread": max(scores) - min(scores),
        "std": math.sqrt(variance),
        "best_inflation": max(scores) - mean,
    }


def main():
    result = audit()
    print("same 200 items, five equivalent prompt templates")
    for i, score in enumerate(result["scores"], start=1):
        print(f"template {i}: {score:.3f}")
    print(f"mean across templates: {result['mean']:.3f}")
    print(f"best template: {result['best']:.3f}")
    print(f"worst template: {result['worst']:.3f}")
    print(f"spread (best minus worst): {result['spread']:.3f}")
    print(f"std across templates: {result['std']:.3f}")
    print(f"best-template inflation vs mean: {result['best_inflation']:+.3f}")
    print("rule: freeze the template before seeing scores, or report")
    print("the mean and spread across paraphrases, never the max alone")


if __name__ == "__main__":
    main()
