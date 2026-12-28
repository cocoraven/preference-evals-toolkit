"""Comparison-graph diagnostics: can this graph support a ranking at all?

Bradley-Terry strengths are only identified *within* a connected component
of the comparison graph, and only up to an additive constant. Two items that
were never linked, directly or through a chain of comparisons, have no
data-driven ordering between them: any cross-component gap in a fitted model
comes from the prior/regulariser, not from preferences. This module audits
that structure before anyone fits a scalar score:

- connectivity (components, isolated items, largest-component share),
- pair coverage (what fraction of possible pairs were ever compared, and
  how concentrated comparisons are on a few pairs),
- directed cycle mass in fully compared triads (the compress failure:
  A > B > C > A cannot be represented by one scalar per item).

Rows are ``(item_a, item_b, a_won)``; extra trailing fields are ignored so
exposure rows ``(a, b, a_won, exposure_diff)`` work unchanged.
Standard library only.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations
from typing import Hashable, Iterable, Sequence

__all__ = ["comparison_graph_report", "cycle_triads"]


def _normalise(rows: Iterable[Sequence]) -> list[tuple[Hashable, Hashable, bool]]:
    out = []
    for row in rows:
        if len(row) < 3:
            raise ValueError("each row needs at least (item_a, item_b, a_won)")
        a, b, a_won = row[0], row[1], row[2]
        if a == b:
            raise ValueError(f"self-comparison is not a preference: {a!r}")
        out.append((a, b, bool(a_won)))
    if not out:
        raise ValueError("no comparisons given")
    return out


def cycle_triads(rows: Iterable[Sequence]) -> dict:
    """Directed triad census over items where all three pairs were compared.

    A triad is *cyclic* when the majority winner of each pair forms a directed
    cycle (A>B, B>C, C>A or the reverse). Ties in a pair's majority are
    reported separately and never counted as cyclic.
    """
    rows = _normalise(rows)
    wins: Counter = Counter()
    totals: Counter = Counter()
    items: set = set()
    for a, b, a_won in rows:
        items.update((a, b))
        key = frozenset((a, b))
        totals[key] += 1
        wins[(a, b) if a_won else (b, a)] += 1

    def majority(x, y):
        wx, wy = wins[(x, y)], wins[(y, x)]
        if wx == wy:
            return None
        return x if wx > wy else y

    complete = cyclic = tied = 0
    cyclic_examples: list[tuple] = []
    for x, y, z in combinations(sorted(items, key=repr), 3):
        if not all(frozenset(p) in totals for p in ((x, y), (y, z), (x, z))):
            continue
        complete += 1
        m_xy, m_yz, m_xz = majority(x, y), majority(y, z), majority(x, z)
        if None in (m_xy, m_yz, m_xz):
            tied += 1
            continue
        # Transitive triads have one item beating both others; cyclic do not.
        beat_both = [i for i, ms in ((x, (m_xy, m_xz)), (y, (m_xy, m_yz)),
                                     (z, (m_xz, m_yz))) if all(m == i for m in ms)]
        if not beat_both:
            cyclic += 1
            if len(cyclic_examples) < 5:
                cyclic_examples.append((x, y, z))
    return {
        "complete_triads": complete,
        "cyclic_triads": cyclic,
        "tied_triads": tied,
        "cyclic_share": (cyclic / complete) if complete else None,
        "cyclic_examples": cyclic_examples,
    }


def comparison_graph_report(rows: Iterable[Sequence]) -> dict:
    """One-call audit of whether a comparison set can support a ranking.

    ``identifiable`` is True only when every item sits in one connected
    component. When it is False, ``warnings`` says plainly that cross-
    component ordering is prior-driven, however good held-out accuracy on
    same-policy pairs looks.
    """
    rows = _normalise(rows)
    adjacency: dict[Hashable, set] = defaultdict(set)
    pair_counts: Counter = Counter()
    item_counts: Counter = Counter()
    for a, b, _ in rows:
        adjacency[a].add(b)
        adjacency[b].add(a)
        pair_counts[frozenset((a, b))] += 1
        item_counts[a] += 1
        item_counts[b] += 1

    items = set(adjacency)
    seen: set = set()
    components: list[list] = []
    for start in items:
        if start in seen:
            continue
        stack, comp = [start], []
        while stack:
            node = stack.pop()
            if node in seen:
                continue
            seen.add(node)
            comp.append(node)
            stack.extend(adjacency[node] - seen)
        components.append(sorted(comp, key=repr))
    components.sort(key=len, reverse=True)

    n_items = len(items)
    possible_pairs = n_items * (n_items - 1) // 2
    counts = sorted(pair_counts.values(), reverse=True)
    top_decile = max(1, len(counts) // 10)
    warnings: list[str] = []
    if len(components) > 1:
        warnings.append(
            f"{len(components)} disconnected components: Bradley-Terry "
            "strengths are not identified across components, so any "
            "cross-component ordering is set by the prior, not by data."
        )
    triads = cycle_triads(rows)
    if triads["cyclic_share"]:
        warnings.append(
            f"{triads['cyclic_triads']} of {triads['complete_triads']} fully "
            "compared triads are majority cycles; no scalar score can "
            "represent them, so expect miscalibration there however the "
            "model is fitted."
        )
    return {
        "n_items": n_items,
        "n_comparisons": len(rows),
        "n_pairs_compared": len(pair_counts),
        "pair_coverage": (len(pair_counts) / possible_pairs) if possible_pairs else 1.0,
        "components": components,
        "n_components": len(components),
        "largest_component_share": len(components[0]) / n_items,
        "identifiable": len(components) == 1,
        "comparisons_per_item": {
            item: item_counts[item] for item in sorted(items, key=repr)
        },
        "pair_count_min": counts[-1],
        "pair_count_median": counts[len(counts) // 2],
        "pair_count_max": counts[0],
        "top_decile_pair_share": sum(counts[:top_decile]) / len(rows),
        "triads": triads,
        "warnings": warnings,
    }
