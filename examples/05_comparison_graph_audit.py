"""Synthetic example: audit the comparison graph before fitting a ranking.

Two disconnected item groups plus one majority cycle. A Bradley-Terry fit
would still return numbers for every item; this audit says which of those
numbers the data can actually support. Synthetic, fixed construction.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from preference_evals.graph import comparison_graph_report

rows = (
    [("A", "B", True)] * 75 + [("A", "B", False)] * 25
    + [("B", "C", True)] * 75 + [("B", "C", False)] * 25
    + [("C", "A", True)] * 75 + [("C", "A", False)] * 25
    + [("X", "Y", True)] * 90 + [("X", "Y", False)] * 10
)
report = comparison_graph_report(rows)
print("synthetic:", True)
print("items:", report["n_items"], "comparisons:", report["n_comparisons"])
print("pair coverage:", round(report["pair_coverage"], 3))
print("components:", report["components"])
print("identifiable:", report["identifiable"])
print("cyclic triads:", report["triads"]["cyclic_triads"],
      "of", report["triads"]["complete_triads"], "complete")
for warning in report["warnings"]:
    print("warning:", warning)
