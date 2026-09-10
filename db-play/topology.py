"""GF(2) homology of clique complexes, and the vertex-link manifold test.

A simplicial complex is a closed d-manifold iff every vertex link is a (d-1)-sphere.
For a graph's clique complex we compute the link's Betti numbers and classify:
  S0 (2,0,0) -> 1-manifold interior     S1 (1,1,0) -> 2-manifold interior
  S2 (1,0,1) -> 3-manifold interior     ball (1,0,0) -> boundary or degenerate
"""
import random
from collections import Counter
from itertools import combinations


def gf2_rank(vectors):
    basis = {}
    r = 0
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            b = basis.get(p)
            if b is None:
                basis[p] = v
                r += 1
                break
            v ^= b
    return r


def simplices(adj, max_dim):
    """Cliques of size 1..max_dim+1 as sorted tuples, keyed by dimension."""
    n = len(adj)
    out = {0: [(v,) for v in range(n)]}
    out[1] = [(u, v) for u in range(n) for v in adj[u] if u < v]
    for d in range(2, max_dim + 1):
        cur = []
        for s in out[d - 1]:
            common = set.intersection(*(adj[v] for v in s))
            for w in common:
                if w > s[-1]:
                    cur.append(s + (w,))
        out[d] = cur
    return out


def betti(adj, max_dim=2, max_simplices=40000):
    """Betti numbers b_0..b_max_dim of the clique complex. None where the cap is hit."""
    S = simplices(adj, max_dim + 1)
    index = {d: {s: i for i, s in enumerate(S[d])} for d in S}
    ranks = {0: 0}
    for d in range(1, max_dim + 2):
        if len(S[d]) > max_simplices:
            ranks[d] = None
            continue
        vecs = []
        for s in S[d]:
            v = 0
            for face in combinations(s, d):
                v |= 1 << index[d - 1][face]
            vecs.append(v)
        ranks[d] = gf2_rank(vecs)
    out = []
    for d in range(max_dim + 1):
        if ranks[d] is None or ranks[d + 1] is None:
            out.append(None)
        else:
            out.append(len(S[d]) - ranks[d] - ranks[d + 1])
    return out


def classify_link(b):
    if b[0] == 0:
        return "isolated"
    return {(2, 0, 0): "S0", (1, 1, 0): "S1", (1, 0, 1): "S2", (1, 0, 0): "ball"}.get(tuple(b[:3]), "other")


def vertex_link_profile(graph, max_link=40, sample=None, seed=0):
    """Histogram of link types over vertices; a dominant S^k says 'locally (k+1)-manifold'."""
    rng = random.Random(seed)
    verts = list(range(graph.n))
    if sample and len(verts) > sample:
        verts = rng.sample(verts, sample)
    counts = Counter()
    for v in verts:
        nb = sorted(graph.adj[v])
        if len(nb) > max_link:
            counts["too_big"] += 1
            continue
        counts[classify_link(betti(graph.induced(nb).adj, 2))] += 1
    total = sum(counts.values())
    return {k: round(c / total, 3) for k, c in counts.most_common()} if total else {}
