# preference-evals-toolkit

<!-- Badges: placeholders until the repo is public and CI has run once.
     The URLs below are the final ones for cocoraven/preference-evals-toolkit. -->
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
that loop: calibration metrics, Bradley-Terry fitting, exposure-aware
correction, a propensity logging schema, and drift detection. Every
example is synthetic, labelled synthetic, fixed-seed, and runnable
offline in under a second.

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
| `bradley_terry` | What scalar strengths best explain these comparisons? Naive fit, exposure-aware fit, ground-truth error for synthetic checks. |
| `exposure` | How much did the serving policy distort the ranking? IPS-weighted fitting, effective sample size, naive-vs-aware audit. |
| `propensity` | Was the feedback logged well enough to debias at all? Event schema, validator, JSON Schema, logging coverage audit. |
| `drift` | Did the feedback distribution move? Per-pair win-rate drift, PSI, CUSUM on residuals. |
| `graph` | Can this comparison graph support a ranking at all? Connectivity and identifiability, pair coverage and concentration, majority-cycle triads. Run `examples/05_comparison_graph_audit.py`. |

## Two numbers to start with

Both from the committed examples, synthetic data, seed `20261228`:

**Exposure compresses the ranking.** Five items, true strengths +1.2 to
-1.2, prominent slot worth +0.9 logits given to the weaker item 85% of
the time, 20,000 comparisons. Naive Bradley-Terry strength error (MAE)
**0.364**, ranking spread compressed to **0.488** of the exposure-aware
spread. The exposure-aware fit recovers the slot boost (**0.912** fitted
vs 0.900 true) and the strengths (MAE **0.008**).
Run `examples/01_exposure_audit.py`.

**Reason compression reads as indifference.** A beats B on price, B beats
C on speed, C beats A on trust, each at 75%, 3,000 comparisons per pair.
The scalar fit predicts 0.504 / 0.487 / 0.509: near coin flips for
preferences that are strong and structured. ECE against observed
outcomes **0.260**, log loss **0.693**.
Run `examples/02_calibration_cycle.py`.

The fix in both cases starts at logging time, not modelling time:
record what was shown, how it was presented, with what propensity, and
why the winner won. `examples/03_propensity_logging.py` shows the schema;
`examples/04_drift_check.py` shows drift detection on top of it.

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
impossible after the fact. `logging_coverage(events)` audits a batch and
tells you what share of your feedback can be debiased at all.

## Design choices

- **Standard library only.** Auditing code should run anywhere, including
  inside the system being audited. No install friction, no version drift.
- **Synthetic first, labelled always.** Ground truth is known, so bias is
  measurable instead of arguable. Synthetic events carry
  `"synthetic": true` in the schema itself.
- **Small surface, honest limits.** Each function states what it assumes.
  Gradient ascent with row aggregation: exact same optimum, fast enough
  in pure Python for audit-scale data.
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
  note   = {Synthetic examples, fixed seed 20261228}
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
