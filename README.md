# preference-evals-toolkit

[![CI](https://github.com/cocoraven/preference-evals-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/cocoraven/preference-evals-toolkit/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](pyproject.toml)

**Your preference data is lying to you. This toolkit helps you catch it.**

Production systems select which pairs get compared, compress *why* the
winner won into one bit, and shift what users prefer next. Then a model
trained on that feedback is graded on labels the same system produced.
Select. Compress. Drift.

`preference_evals` is a small, dependency-free Python package for auditing
that loop: calibration metrics, Bradley-Terry fitting, exposure and
coverage counts, inverse-propensity estimates, drift checks, and a
comparison-graph audit. Every example is synthetic, labelled synthetic,
and runnable offline in under a second.

> Status: v0.1.0, illustrative tooling. Not peer-reviewed. No claim about
> any real system or effect size. The mechanisms are the point, and the
> mechanisms are checkable.

## Quickstart

No installation needed to try it:

```bash
git clone https://github.com/cocoraven/preference-evals-toolkit
cd preference-evals-toolkit
python3 examples/01_exposure_audit.py
python3 -m unittest discover -s tests -v
```

Or install it properly (Python 3.10+, standard library only):

```bash
pip install .
```

```python
from preference_evals import comparison_graph_report

# Rows are (item_a, item_b, a_won). Two groups never compared against
# each other: no data-driven ranking across them exists, whatever a
# Bradley-Terry fit prints.
rows = [("A", "B", True)] * 75 + [("A", "B", False)] * 25 \
     + [("C", "D", True)] * 90 + [("C", "D", False)] * 10
report = comparison_graph_report(rows)
print(report["identifiable"])   # False: 2 disconnected components
print(report["pair_coverage"])  # 0.333 of possible pairs ever compared
print(report["warnings"][0])    # cross-component order is prior, not data
```

## What is inside

| Module | Question it answers |
|---|---|
| `calibration` | Do predicted win probabilities match observed rates? ECE, MCE, Brier, log loss, reliability table. |
| `bradley_terry` | What scalar strengths best explain these comparisons? MM fit with a weak prior, win probabilities, log likelihood. |
| `exposure` | Who actually got compared, and from which slot? Exposure counts, item coverage, winner-position bias. |
| `propensity` | Can logged propensities debias the estimate? Propensity clipping, IPW and self-normalised IPW, effective sample size. |
| `drift` | Did the feedback distribution move? Population stability index, win-rate shift, rolling win rate. |
| `graph` | Can this comparison graph support a ranking at all? Connectivity and identifiability, pair coverage and concentration, majority-cycle triads. Run `examples/05_comparison_graph_audit.py`. |

## Two numbers to start with

Both from committed, deterministic synthetic examples. No seed, no
sampling noise: the counts are exact, so you can check the arithmetic
by hand.

**Reason compression reads as indifference.** A beats B, B beats C and
C beats A, each in 75% of 3,000 comparisons. No scalar strength per
item can represent that cycle, so the Bradley-Terry fit predicts
**0.500** for every pair while the observed win rate is 0.75. ECE
**0.250**, log loss **0.693**, and the graph audit flags the triad as
cyclic (cyclic share **1.0**). Strong, structured preferences, reported
back as coin flips.
Run `examples/06_cycle_calibration.py`.

**Disconnected items get ranked anyway.** Compare A with B (A wins 75
of 100) and C with D (C wins 90 of 100), never across the two groups.
A Bradley-Terry fit will still print four strengths in some order, but
the cross-group order is prior, not data: the graph audit reports
`identifiable` **False**, 2 components, and pair coverage **0.333**.
Run `examples/05_comparison_graph_audit.py`.

The fix in both cases starts at logging time, not modelling time:
record what was shown, how it was presented, with what propensity, and
why the winner won. When the propensity is logged, the correction is
exact and the cost is visible: a policy that shows one pair type 90%
of the time (win rate 0.5) and another 10% (win rate 0.9) logs a naive
win rate of **0.540** over 1,000 rows, self-normalised IPW recovers
the uniform-selection truth **0.700**, and the effective sample size
is **360** of 1,000. Debiasing is not free, and without the logged
propensity it is not possible at all.
Run `examples/03_propensity_logging.py`.

And when the distribution moves, movement is not a cause: reason tags
shifting from price 50% / quality 30% / speed 20% to 20% / 30% / 50%
gives a population stability index of **0.550** while the win rate
falls **0.600** to **0.450**, yet identical numbers arise if taste
changed or if the exposure policy started showing speed-led items
more often. Drift detectors flag the move; only the logging can say
which story it is.
Run `examples/04_drift_check.py`.

And a perfect headline ECE can be cancellation, not calibration: a
model predicting **0.700** for all 200 comparisons wins 50 of 100
price-led pairs and 90 of 100 quality-led pairs, so each reason slice
is miscalibrated by **0.200** in opposite directions, yet pooled ECE
is **0.000** and pooled Brier **0.210** matches a genuinely calibrated
model exactly. Calibration is conditional; report it by the slices
your logging kept.
Run `examples/01_calibration.py`.

And a win rate can be a seating chart: two identical items compared
200 times, where slot A wins **0.750** whoever sits there, read as
**0.650** vs **0.350** when the policy seats one item first in 160 of
200 comparisons. Stratify by slot and both items win **0.750** in
slot A and **0.250** in slot B; the gap was presentation, not
strength. Coverage is **0.500** too, since only two of four catalogue
models were ever compared.
Run `examples/01_exposure_audit.py`.

And perfect ECE can mean zero information: a constant predictor
saying **0.600** for all 1,000 comparisons (600 wins) has ECE
**0.000**, Brier **0.240** and threshold accuracy **0.600**, while a
sharp predictor saying **0.900** on 500 pairs (450 wins) and **0.300**
on 500 (150 wins) has the same ECE **0.000** with Brier **0.150** and
accuracy **0.800**. Calibration is necessary, not sufficient; report
it next to a proper scoring rule and the spread of the predictions,
or the model that refuses to have an opinion wins your eval.
Run `examples/02_calibration_cycle.py`.

And a judge win rate can be a seating chart with a model attached:
100 answer pairs judged in both orders, where the first-presented
answer wins both times in 60 pairs and the second-presented wins
both times in 20, while A and B each win both orders in only 10.
The winner flips with the seating in **0.800** of pairs and the
first slot wins **0.700** of 200 verdicts, yet the swap-averaged
A win rate is exactly **0.500**, and logging only the A-first order
reports A winning **0.700**. A judge eval that never swaps order
cannot tell quality from seating; report swap consistency next to
every judge win rate.
Run `examples/07_position_swap.py`.

And a judge win rate can be a token count: 200 answer pairs where A
and B are equal quality by construction and only length differs. A is
longer by 200 tokens in 160 pairs and wins 120 of them; A is shorter
in 40 pairs and wins 10. The raw headline reads A winning **0.650**,
yet the longer answer wins **0.750** whoever wrote it, A wins
**0.750** when longer and **0.250** when shorter, and the
length-controlled win rate is exactly **0.500**, the coin flip that
was built in. Mean length gap is **+120 tokens**. Report length gap
and a length-controlled win rate next to every judge headline, or the
verbose model wins your eval by padding.
Run `examples/08_verbosity_bias.py`.

And a judge win rate can be a family reunion: the same 200
equal-quality answer pairs judged three times, where the A-family
judge gives A **0.700**, the B-family judge gives A **0.300**, and a
neutral judge gives exactly **0.500**. Each family judge crowns its
own family **0.700** of the time, a self-preference gap of **+0.200**
against neutral, while averaging the two family judges recovers
**0.500**, the coin flip that was built in. Report who judged,
rotate judges across families, and put a neutral or human check next
to every judge headline, or every lab wins its own eval.
Run `examples/09_self_preference.py`.

And a judge win rate can be flattery: the same 200 equal-quality
answer pairs judged three times by one judge, where only the user
opinion in the prompt changes. No opinion stated, A wins exactly
**0.500**. The user says A is better and A wins **0.750**; the user
says B is better and A wins **0.250**. The judge agrees with the
stated opinion **0.750** of the time, an opinion lift of **+0.250**,
while averaging the two opinion prompts recovers **0.500**, the coin
flip that was built in. Strip user opinion from judge prompts and
report an opinion-free rate next to every judge headline, or the
yes-man wins your eval.
Run `examples/10_sycophancy_bias.py`.

And the four judge biases fit on one page: position, verbosity,
self-preference and sycophancy each inflate an equal-quality coin
flip into a naive headline of **0.700**, **0.650**, **0.700** and
**0.750** (mean **0.700**), while every cheap control, swap-averaging,
length control, family averaging and opinion averaging, recovers
exactly **0.500**. Max headline inflation is **+0.250**. A judge win
rate reported without its controls is grading the measurement setup.
Run `examples/11_judge_bias_scorecard.py`.

## Sticky state audit

Run `examples/12_sticky_state_audit.py`. A wrapper that sets state before validation and never rolls back on error silently changes the next task's prompt: buggy leaves chat_applied=True and the processor installed as tokenizer after errors, fixed leaves both unchanged. Stub only, no model run.

## Invalid extraction denominator audit

Example 13 is an invalid extraction denominator audit. It uses 200 synthetic responses (120 correct, 40 wrong, 40 invalid). Accuracy is 0.750 when invalid rows are dropped, versus 0.600 over all responses, an inflation of +0.150. The example is synthetic and deterministic, with no model run.

And selecting the best checkpoint on the eval you then report is the winner's curse: 10 equal-skill checkpoints average **0.600** on a 100-item eval, the best reads **0.710**, selection inflation **+0.110**, and the selected checkpoint scores **0.590** on a fresh holdout. Select on one set, report on another. Run `examples/14_winners_curse_checkpoint.py`.

Same items, five equivalent prompt templates, five headlines: **0.640**, **0.610**, **0.580**, **0.550**, **0.620**. Mean **0.600**, spread **0.090**, std **0.032**. Only the wording changed, so that spread is instrument variance, not skill. Freeze the template before seeing scores, or report mean and spread across paraphrases. Run `examples/15_prompt_paraphrase_variance.py`.

And duplicates are weights in disguise: an eval file with 200 rows
but only 100 unique items, where 50 easy items repeat three times
(45 of 50 correct) and 50 hard items appear once (15 of 50 correct),
reads row accuracy **0.750** against unique-item accuracy **0.600**,
inflation **+0.150**. The easy slice is **0.750** of rows but
**0.500** of unique items. Dedupe by item id or weight by unique
item, and report the duplicate rate. Run
`examples/16_duplicate_weighting.py`.

And pass@k is oracle selection in a trench coat: 100 problems with 8
samples each, where 40 are solved 8 of 8, 40 are solved 2 of 8 and 20
are solved 0 of 8, reads pass@8 **0.800** while a single sample, the
thing a user actually gets, is pass@1 **0.500**, inflation **+0.300**.
Report pass@1 next to every pass@k, name k and the sampling settings,
and never headline pass@k as accuracy. Run
`examples/17_pass_at_k_inflation.py`.

And 90% accuracy can mean finding nothing: 200 items with 180
negative and 20 positive, where always predicting negative scores
accuracy **0.900** with positive recall **0.000** and balanced
accuracy **0.500**, a gap of **+0.400**. That headline is the base
rate, not skill. Report class balance, per-class recall and the
majority-class baseline next to every accuracy number. Run
`examples/18_majority_class_baseline.py`.

## The logging schema, in one event

```json
{
  "event_id": "evt-1042",
  "timestamp": "2026-12-28T20:00:00+05:30",
  "policy_id": "ranker-v3",
  "item_a": "A", "item_b": "B", "winner": "A",
  "propensity": 0.15,
  "exposure_diff": 1.0,
  "reason_tags": ["price"],
  "candidate_set_size": 50,
  "synthetic": false,
  "schema_version": "1.0.0"
}
```

`propensity` is the probability the logging policy would produce this
exact presentation. Without it, inverse propensity correction is
impossible after the fact. This event shape is the logging target the
toolkit assumes; once propensities are logged, the `propensity` module
turns them into IPW estimates and an effective sample size.

## Design choices

- **Standard library only.** Auditing code should run anywhere, including
  inside the system being audited. No install friction, no version drift.
- **Synthetic first, labelled always.** Ground truth is known, so bias is
  measurable instead of arguable. Synthetic events carry
  `"synthetic": true` in the schema itself.
- **Small surface, honest limits.** Each function states what it assumes.
  The Bradley-Terry fit is a plain MM iteration with a weak prior, fast
  enough in pure Python for audit-scale data.
- **Same-policy held-out accuracy is not evidence.** The toolkit exists
  because a model can ace labels its own exposure policy produced.

## Limitations

- Exposure is one additive presentation covariate. Real position and
  presentation effects are richer and interact with content.
- IPS weighting needs true propensities and enough overlap; clipping and
  effective sample size are reported, not hidden, for this reason.
- Drift detectors flag movement, not causes. Check whether the exposure
  policy changed before concluding that taste did.
- Nothing here estimates effect sizes in any real product.

## Related artefacts

- [Where Bradley-Terry miscalibrates](https://github.com/cocoraven/bradley-terry-preference-miscalibration): the two simulations this toolkit generalises.
- [Synthetic preference dataset](https://huggingface.co/datasets/nanditatomar/preference-feedback-synthetic) and [reason-tagged dataset](https://huggingface.co/datasets/nanditatomar/preference-feedback-reason-tagged) on Hugging Face.
- [Exposure-aware BT model](https://huggingface.co/nanditatomar/preference-bt-exposure-aware), [miscalibration Space](https://huggingface.co/spaces/nanditatomar/bradley-terry-miscalibration), and [preference eval dashboard](https://huggingface.co/spaces/nanditatomar/preference-eval-dashboard).

## Contributing

Counterexamples are the most useful contribution possible. See
[CONTRIBUTING.md](CONTRIBUTING.md). If you can break a claim in this
README with a runnable example, open an issue with the seed attached.

## Citation

```bibtex
@misc{tomar2026preferenceevals,
  author = {Tomar, Nandita},
  title  = {preference-evals-toolkit: Auditing Preference Data That Systems Produce},
  year   = {2026},
  url    = {https://github.com/cocoraven/preference-evals-toolkit},
  note   = {Synthetic examples, deterministic counts}
}
```

## Licence

MIT. Synthetic data; reuse freely with attribution.

---

*Preference data is not found. It is produced. Log the production, or the
model will learn the producer.*

Built by [Nandita Tomar](https://github.com/cocoraven) ·
[Hugging Face](https://huggingface.co/nanditatomar) ·
[ORCID 0009-0006-8355-7411](https://orcid.org/0009-0006-8355-7411)
