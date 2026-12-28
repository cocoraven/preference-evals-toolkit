"""Bradley-Terry model for pairwise preferences (MM algorithm)."""
import math
from collections import defaultdict

def win_probability(a, b, strengths):
    return strengths[a] / (strengths[a] + strengths[b])

def fit_bradley_terry(pairs, prior=1.0, iterations=200):
    """pairs: iterable of (winner, loser). Returns strengths normalised to mean 1."""
    wins, games, items = defaultdict(float), defaultdict(lambda: defaultdict(float)), set()
    for w, l in pairs:
        wins[w] += 1; games[w][l] += 1; games[l][w] += 1; items.update((w, l))
    if not items:
        return {}
    s = {i: 1.0 for i in items}
    for _ in range(iterations):
        new = {}
        for i in items:
            denom = sum(n / (s[i] + s[j]) for j, n in games[i].items()) + prior / (s[i] + 1.0)
            new[i] = (wins[i] + prior / 2) / denom if denom else 1.0
        mean = sum(new.values()) / len(new)
        s = {i: v / mean for i, v in new.items()}
    return s

def log_likelihood(pairs, strengths):
    return sum(math.log(win_probability(w, l, strengths)) for w, l in pairs)
