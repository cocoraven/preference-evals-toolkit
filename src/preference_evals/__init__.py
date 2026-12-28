"""Preference evaluation toolkit.

Top-level exports mirror the public functions of each submodule, so
``from preference_evals import comparison_graph_report`` works without
reaching into ``preference_evals.graph``. Standard library only.
"""

from .bradley_terry import fit_bradley_terry, log_likelihood, win_probability
from .calibration import (
    brier_score,
    expected_calibration_error,
    log_loss,
    reliability_bins,
)
from .drift import population_stability_index, rolling_win_rate, win_rate_shift
from .exposure import coverage, exposure_counts, position_bias
from .graph import comparison_graph_report, cycle_triads
from .propensity import (
    clip_propensity,
    effective_sample_size,
    ipw_estimate,
    self_normalised_ipw,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "brier_score",
    "clip_propensity",
    "comparison_graph_report",
    "coverage",
    "cycle_triads",
    "effective_sample_size",
    "expected_calibration_error",
    "exposure_counts",
    "fit_bradley_terry",
    "ipw_estimate",
    "log_likelihood",
    "log_loss",
    "population_stability_index",
    "position_bias",
    "reliability_bins",
    "rolling_win_rate",
    "self_normalised_ipw",
    "win_probability",
    "win_rate_shift",
]
