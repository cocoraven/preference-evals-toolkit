# Changelog

All notable changes to preference-evals-toolkit are documented here.
Synthetic examples only; no claim about any real system.

## [Unreleased]

### Added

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
