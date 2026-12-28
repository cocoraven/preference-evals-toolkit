"""Exposure / coverage diagnostics for pair collections."""
from collections import Counter

def exposure_counts(pairs):
    c = Counter()
    for a, b in pairs:
        c[a] += 1; c[b] += 1
    return dict(c)

def coverage(pairs, items=None):
    seen = set()
    for a, b in pairs:
        seen.update((a, b))
    if items is None:
        return {'seen': len(seen), 'items': sorted(seen, key=str)}
    items = list(items)
    return {'seen': len(seen & set(items)), 'total': len(items), 'fraction': len(seen & set(items)) / len(items) if items else 0.0, 'missing': [i for i in items if i not in seen]}

def position_bias(records):
    """records: dicts with 'winner_position' in {'A','B'}."""
    n = len(records)
    a = sum(1 for r in records if r.get('winner_position') == 'A')
    return {'n': n, 'a_win_rate': a / n if n else 0.0}
