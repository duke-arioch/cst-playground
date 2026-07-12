"""
brute.py -- INDEPENDENT brute-force sector enumeration for the Klein-decorated
Rideout-Sorkin instance, used to validate klein_engine sector counts for N<=4.

Deliberately shares NO canonicalization code with fastdp/klein_engine: it
enumerates fully-labelled histories and canonicalizes each by brute-force
permutation search (the qsgc_flavor_qubit `sig` style), so agreement is a
genuine cross-check of the fast engine's poset+packed-key machinery.
"""
import itertools


def ideals(n, rel):
    out = []
    for r in range(n + 1):
        for S in itertools.combinations(range(n), r):
            S = set(S)
            if all(not ((i, j) in rel and j in S and i not in S)
                   for i in range(n) for j in range(n)):
                out.append(frozenset(S))
    return out


def maxelts(S, rel):
    return [x for x in S if not any((x, y) in rel for y in S)]


def sig(n, rel, ch):
    """canonical (poset relation, charges) by brute permutation search."""
    best = None
    for perm in itertools.permutations(range(n)):
        r = frozenset((perm[i], perm[j]) for (i, j) in rel)
        c = tuple(ch[perm.index(k)] for k in range(n))
        key = (tuple(sorted(r)), c)
        if best is None or key < best:
            best = key
    return best


def all_klein_histories(N, originary):
    """fully-labelled Klein-RS histories to stage N (no dedup during growth)."""
    hist = [(frozenset(), (0,))]           # (causal relation, charges); seed = 1 element
    for n in range(1, N):
        new = []
        for rel, ch in hist:
            for P in ideals(n, rel):
                if originary and not P:
                    continue
                M = maxelts(P, rel)
                for combo in itertools.product(range(4), repeat=len(M)):
                    ch2 = list(ch) + [0]
                    rel2 = set(rel)
                    for x in P:
                        rel2.add((x, n))
                    for m, phi in zip(M, combo):
                        ch2[m] ^= phi
                        ch2[n] ^= phi
                    new.append((frozenset(rel2), tuple(ch2)))
        hist = new
    return hist


def brute_counts(N, originary):
    """distinct (poset, charge) sectors at each stage 2..N."""
    counts = []
    for stage in range(2, N + 1):
        hist = all_klein_histories(stage, originary)
        counts.append(len({sig(stage, r, c) for r, c in hist}))
    return counts


if __name__ == "__main__":
    print("non-originary stages 2..4:", brute_counts(4, originary=False))
    print("originary     stages 2..4:", brute_counts(4, originary=True))
