# Changelog

All notable changes to preference-evals-toolkit are documented here.
Synthetic examples only; no claim about any real system.

## [Unreleased]
### Fixed

- Ten tests in `tests/test_toolkit.py`, `tests/test_imports.py` and
  `tests/test_graph.py` were written as bare `test_*` functions, so
  the documented `python3 -m unittest discover -s tests` command
  silently skipped them: it reported 21 tests, all passing, while
  10 more never ran. They are now `unittest.TestCase` methods and
  discovery reports all 31. A silent green is the same failure mode
  this toolkit audits in preference data, just closer to home.

### Added

- `.github/workflows/ci.yml`: CI on Python 3.10 to 3.13 installs the
  package, runs the full test suite and runs every example, so the
  README CI badge points at a workflow that exists and the examples
  cannot rot unnoticed.

### Added

- `examples/18_majority_class_baseline.py` with `tests/test_majority_class_example.py`: majority-class baseline audit. 200 items, 180 negative and 20 positive; always predicting negative gives accuracy 0.900, positive recall 0.000 and balanced accuracy 0.500. Synthetic and deterministic, no model run. README now reports these numbers.
- `examples/17_pass_at_k_inflation.py` with `tests/test_pass_at_k_example.py`: pass@k inflation audit. 100 problems, 8 samples each; 40 solved 8 of 8, 40 solved 2 of 8, 20 solved 0 of 8, so pass@1 is 0.500 while pass@8 reads 0.800, inflation +0.300. Synthetic and deterministic, no model run. README now reports these numbers.
- `examples/16_duplicate_weighting.py` with `tests/test_duplicate_weighting_example.py`: duplicate weighting audit. 200 rows but 100 unique items; 50 easy items repeated three times and 50 hard items once give row accuracy 0.750 versus unique-item accuracy 0.600, inflation +0.150. Synthetic and deterministic, no model run. README now reports these numbers.
- `examples/15_prompt_paraphrase_variance.py` with `tests/test_prompt_paraphrase_example.py`: prompt paraphrase variance audit. Same 200 items under five equivalent templates score 0.640, 0.610, 0.580, 0.550 and 0.620; mean 0.600, spread 0.090, std 0.032. Synthetic and deterministic, no model run. README now reports these numbers.
- `examples/14_winners_curse_checkpoint.py` with `tests/test_winners_curse_example.py`: winner's curse checkpoint selection audit. 10 equal-skill checkpoints on a 100-item eval, mean 0.600, best 0.710, selection inflation +0.110, fresh holdout 0.590. Synthetic and deterministic, no model run. README now reports these numbers.
- `examples/13_invalid_extraction_denominator.py` with `tests/test_invalid_extraction_example.py`: invalid extraction denominator audit. 200 responses (120 correct, 40 wrong, 40 invalid); accuracy 0.750 dropping invalid rows versus 0.600 over all responses, inflation +0.150. Synthetic and deterministic, no model run. README now reports these numbers.
- `examples/12_sticky_state_audit.py` with `tests/test_sticky_state_example.py`: sticky-state audit. A failed chat-template setup that mutates state before validation poisons the next task; buggy leaves the flag set and tokenizer swapped, fixed rolls both back. Pattern from lm-evaluation-harness issue #5162, whose fix already exists as PR #5164, so this audits the failure mode instead of duplicating it.
- `examples/11_judge_bias_scorecard.py` with
  `tests/test_judge_bias_scorecard.py`: a one-page scorecard running
  the four judge audits (07 to 10). Naive headlines read 0.700,
  0.650, 0.700 and 0.750 (mean 0.700) on equal-quality answers,
  while every control recovers exactly 0.500; max headline inflation
  +0.250. README now reports these numbers.

- `examples/10_sycophancy_bias.py` with
  `tests/test_sycophancy_example.py`: a deterministic LLM-judge
  sycophancy audit. The same 200 equal-quality pairs judged by one
  judge under three prompts; A wins 0.500 with no user opinion,
  0.750 when the user endorses A and 0.250 when the user endorses B,
  a user-agreement rate of 0.750 and an opinion lift of +0.250,
  while opinion-averaged A is exactly 0.500. README now reports these
  numbers.

- `examples/09_self_preference.py` with
  `tests/test_self_preference_example.py`: a deterministic LLM-judge
  self-preference audit. The same 200 equal-quality pairs judged by
  each family and a neutral judge; A wins 0.700 under the A-family
  judge, 0.300 under the B-family judge and 0.500 under neutral, an
  own-family win rate of 0.700 and a self-preference gap of +0.200,
  while family-averaged A is exactly 0.500. README now reports these
  numbers.

- `examples/08_verbosity_bias.py` with
  `tests/test_verbosity_bias_example.py`: a deterministic LLM-judge
  verbosity-bias audit. 200 equal-quality pairs differing only in
  length; A wins 0.650 raw, the longer answer wins 0.750 whoever
  wrote it, A wins 0.750 when longer and 0.250 when shorter, and the
  length-controlled A win rate is exactly 0.500 at a mean length gap
  of +120 tokens. README now reports these numbers.

- `examples/07_position_swap.py` with
  `tests/test_position_swap_example.py`: a deterministic LLM-judge
  position-swap audit. 100 pairs judged in both orders; the winner
  flips with seating in 0.800 of pairs, the first slot wins 0.700
  of 200 verdicts, the swap-averaged A win rate is 0.500, and the
  single A-first order alone reports A winning 0.700. README now
  reports these numbers.

- `examples/02_calibration_cycle.py` fleshed out from a stub into a
  deterministic calibration-vs-sharpness example with
  `tests/test_calibration_sharpness_example.py`: a constant 0.600
  predictor and a sharp 0.900/0.300 predictor over the same 1,000
  comparisons (600 wins) both have ECE 0.000, while Brier reads 0.240
  vs 0.150, log loss 0.673 vs 0.468, prediction sd 0.000 vs 0.300 and
  threshold accuracy 0.600 vs 0.800. README now reports these numbers.

- `examples/01_exposure_audit.py` fleshed out from a stub into a
  deterministic seating-chart example with
  `tests/test_exposure_example.py`: identical items, slot A wins
  0.750 whoever sits there, policy seats model_a first in 160 of 200
  comparisons, so naive win rates read 0.650 vs 0.350 while
  slot-conditional rates are identical (0.750 in slot A, 0.250 in
  slot B) and catalogue coverage is 0.500. README now reports these
  numbers.

- `examples/01_calibration.py` fleshed out from a stub into a
  deterministic slice-cancellation example with
  `tests/test_calibration_example.py`: predicted 0.700 throughout,
  price-led pairs win 50 of 100 and quality-led pairs win 90 of 100,
  so each slice has ECE 0.200 in opposite directions while pooled
  ECE is 0.000 and pooled Brier 0.210 matches a genuinely calibrated
  model. README now reports these numbers.

- `examples/04_drift_check.py` fleshed out from a stub into a
  deterministic drift example with `tests/test_drift_example.py`:
  reason-tag PSI 0.550 (50/30/20 to 20/30/50), win rate 0.600 to
  0.450, small-wobble PSI 0.010 for contrast, and the point that
  identical numbers arise from taste drift or exposure-policy drift.
  README now reports these numbers.

- `examples/03_propensity_logging.py` fleshed out from a stub into a
  deterministic logged-propensity example with
  `tests/test_propensity_example.py`: naive logged win rate 0.540,
  self-normalised IPW 0.700 (the uniform-selection truth), effective
  sample size 360 of 1,000 rows. README now reports these numbers.

- `examples/06_cycle_calibration.py` and `tests/test_cycle.py`: the
  deterministic A > B > C > A cycle (75% of 3,000 per pair) where the
  scalar Bradley-Terry fit predicts 0.500 for every pair, ECE 0.250,
  log loss 0.693, cyclic triad share 1.0.
- README honesty pass: the "Two numbers" section now reports only
  numbers the committed examples actually produce (the cycle above and
  the disconnected-graph audit), and the module table, intro and
  logging-schema text match the shipped API.

- Top-level package exports: every public submodule function is now
  importable from `preference_evals` directly (guarded by
  `tests/test_imports.py`), and the README quickstart and module table
  now match the shipped API, including the `graph` row.
- `graph`: comparison-graph audit (`comparison_graph_report`,
  `cycle_triads`) covering connectivity and identifiability, pair
  coverage and concentration, and majority-cycle triads, with a
  runnable synthetic example
  (`examples/05_comparison_graph_audit.py`) and tests
  (`tests/test_graph.py`).

## [0.1.0] - 2026-12-28

### Added

- `calibration`, `bradley_terry`, `exposure`, `propensity` and
  `drift` modules for auditing preference data: calibration metrics,
  Bradley-Terry fitting, exposure and position-bias checks,
  inverse-propensity estimates, and drift detection.
- Four runnable synthetic examples (`examples/01` to `examples/04`)
  and the initial test suite (`tests/test_toolkit.py`).
