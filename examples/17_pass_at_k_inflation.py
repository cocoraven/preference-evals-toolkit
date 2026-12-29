"""pass@k inflation audit.

Synthetic and deterministic. No model was run, and no benchmark score
is claimed. 100 problems, 8 samples each: 40 problems solved by all
8 samples, 40 solved by exactly 2 of 8, and 20 solved by none.
pass@8 asks whether any sample worked. A user gets one sample.
Reporting the first number as if it were the second is oracle
selection dressed as accuracy.

Run: python3 examples/17_pass_at_k_inflation.py
"""

PROBLEMS = 100
SAMPLES_PER_PROBLEM = 8
# (problems in group, correct samples per problem)
GROUPS = [(40, 8), (40, 2), (20, 0)]


def audit():
    total_samples = PROBLEMS * SAMPLES_PER_PROBLEM
    correct_samples = sum(problems * correct for problems, correct in GROUPS)
    solved_at_least_once = sum(problems for problems, correct in GROUPS if correct > 0)
    pass_at_1 = correct_samples / total_samples
    pass_at_8 = solved_at_least_once / PROBLEMS
    return {
        "problems": PROBLEMS,
        "samples_per_problem": SAMPLES_PER_PROBLEM,
        "total_samples": total_samples,
        "correct_samples": correct_samples,
        "solved_at_least_once": solved_at_least_once,
        "pass_at_1": pass_at_1,
        "pass_at_8": pass_at_8,
        "inflation": pass_at_8 - pass_at_1,
    }


def main():
    result = audit()
    print("100 problems, 8 samples each, 800 samples total")
    print("40 problems solved 8 of 8, 40 solved 2 of 8, 20 solved 0 of 8")
    print(f"correct samples: {result['correct_samples']} of {result['total_samples']}")
    print(f"pass@1 (one sample, what a user gets): {result['pass_at_1']:.3f}")
    print(f"pass@8 (any of 8, oracle picks the winner): {result['pass_at_8']:.3f}")
    print(f"pass@k inflation: {result['inflation']:+.3f}")
    print("rule: report pass@1 next to every pass@k, name k and the")
    print("sampling settings, and never headline pass@k as accuracy")


if __name__ == "__main__":
    main()
