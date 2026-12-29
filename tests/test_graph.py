"""Tests for preference_evals.graph (comparison-graph audit).

Synthetic constructions only: disconnected components, a majority
cycle, a transitive triad, and invalid rows.
"""
import unittest
from preference_evals.graph import comparison_graph_report, cycle_triads

class GraphTests(unittest.TestCase):
    def test_disconnected_graph_is_not_identifiable(self):
        rows = [("A", "B", True)] * 10 + [("C", "D", True)] * 10
        report = comparison_graph_report(rows)
        assert report["identifiable"] is False
        assert report["n_components"] == 2
        assert abs(report["pair_coverage"] - 2 / 6) < 1e-9
        assert any("not identified" in w for w in report["warnings"])

    def test_majority_cycle_triad_is_counted(self):
        rows = (
            [("A", "B", True)] * 75 + [("A", "B", False)] * 25
            + [("B", "C", True)] * 75 + [("B", "C", False)] * 25
            + [("C", "A", True)] * 75 + [("C", "A", False)] * 25
        )
        triads = cycle_triads(rows)
        assert triads["complete_triads"] == 1
        assert triads["cyclic_triads"] == 1
        assert triads["cyclic_share"] == 1.0
        report = comparison_graph_report(rows)
        assert report["identifiable"] is True
        assert any("majority cycles" in w for w in report["warnings"])

    def test_transitive_triad_and_exposure_rows(self):
        # Extra trailing fields (exposure_diff) are ignored.
        rows = (
            [("A", "B", True, 1)] * 9
            + [("B", "C", True, -1)] * 9
            + [("A", "C", True, 0)] * 9
        )
        report = comparison_graph_report(rows)
        assert report["triads"]["cyclic_triads"] == 0
        assert report["pair_coverage"] == 1.0
        assert report["warnings"] == []

    def test_invalid_rows_raise(self):
        for bad in ([], [("A", "A", True)]):
            try:
                comparison_graph_report(bad)
            except ValueError:
                pass
            else:
                raise AssertionError(f"expected ValueError for {bad!r}")

if __name__ == "__main__":
    unittest.main()
