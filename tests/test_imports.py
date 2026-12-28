"""Top-level exports must match the real submodule APIs.

Guards the README quickstart: every name it imports from
``preference_evals`` has to exist, and the graph audit must be
reachable without reaching into the submodule.
"""

import preference_evals
from preference_evals import comparison_graph_report, cycle_triads


def test_all_exports_resolve():
    for name in preference_evals.__all__:
        assert hasattr(preference_evals, name), name


def test_graph_audit_top_level():
    rows = [("A", "B", True)] * 10 + [("C", "D", True)] * 10
    report = comparison_graph_report(rows)
    assert report["identifiable"] is False
    assert cycle_triads(rows)["complete_triads"] == 0
