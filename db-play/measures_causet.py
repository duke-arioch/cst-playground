"""Causal-set dimension and manifold-likeness measures."""
import math

import numpy as np
from scipy.optimize import brentq
from scipy.special import gammaln

from geometries import Causet


def ordering_fraction_flat(d):
    """Expected fraction of related unordered pairs in a d-dim Minkowski interval.
    f(1)=1, f(2)=1/2; f(3) is checked by Monte Carlo in selfcheck.py."""
    return math.exp(gammaln(d + 1) + gammaln(d / 2) - math.log(2) - gammaln(1.5 * d))


def myrheim_meyer(f):
    if f >= 1:
        return 1.0
    if f <= ordering_fraction_flat(12):
        return 12.0
    return brentq(lambda d: ordering_fraction_flat(d) - f, 1.0, 12.0)


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x ^= low


def related_pairs(c: Causet):
    pairs = [(e, f) for f in range(c.n) for e in bits(c.past[f])]
    sizes = np.array([(c.future[e] & c.past[f]).bit_count() + 2 for e, f in pairs])
    return pairs, sizes


def interval_height(c: Causet, e, f, mask):
    h = {}
    for m in bits(mask):
        h[m] = 1 + max((h[x] for x in bits(c.past[m] & mask)), default=0)
    return h[f]


def chain_dimension(c: Causet, pairs, sizes, per_bucket=40, seed=0):
    """Longest chain h in an interval of N elements scales as h ~ N^(1/d) in flat
    spacetime of any shape. Regress log h on log N over intervals of many sizes.
    A random order has h ~ log N, which reads as a huge d; that is the point."""
    rng = np.random.default_rng(seed)
    big = np.where(sizes >= 4)[0]
    if len(big) < 10:
        return {"d_chain": None}
    buckets = {}
    for k in big:
        buckets.setdefault(int(np.log2(sizes[k])), []).append(k)
    xs, ys = [], []
    for b, ks in buckets.items():
        cap = per_bucket if 2 ** b < 300 else 10
        pick = ks if len(ks) <= cap else rng.choice(ks, cap, replace=False)
        for k in pick:
            e, f = pairs[k]
            mask = (c.future[e] & c.past[f]) | (1 << e) | (1 << f)
            xs.append(np.log(sizes[k]))
            ys.append(np.log(interval_height(c, e, f, mask)))
    if len(set(np.round(xs, 3))) < 3:
        return {"d_chain": None}
    slope = np.polyfit(xs, ys, 1)[0]
    return {"d_chain": float(1 / slope) if slope > 0.05 else None, "chain_slope": float(slope),
            "chain_intervals": len(xs)}


FLOW_BUCKETS = [(6, 12), (12, 24), (24, 48), (48, 96), (96, 192), (192, 400), (400, 1000), (1000, 4000)]


def dimension_flow(c: Causet, pairs, sizes, per_bucket=60, seed=0):
    """Myrheim-Meyer dimension as a function of interval size. A manifold-like order
    plateaus once intervals hold a few dozen elements; a shallow or random order keeps
    rising to its largest intervals and never settles."""
    rng = np.random.default_rng(seed)
    flow = []
    for lo, hi in FLOW_BUCKETS:
        ks = np.where((sizes >= lo) & (sizes < hi))[0]
        if len(ks) < 5:
            continue
        pick = ks if len(ks) <= per_bucket else rng.choice(ks, per_bucket, replace=False)
        ds = []
        for k in pick:
            e, f = pairs[k]
            inner = c.future[e] & c.past[f]
            mask = inner | (1 << e) | (1 << f)
            members = [e] + list(bits(inner)) + [f]
            N = len(members)
            R = sum((c.past[m] & mask).bit_count() for m in members)
            ds.append(myrheim_meyer(R / (N * (N - 1) / 2)))
        flow.append({"size": f"{lo}-{hi}", "d_mm": float(np.median(ds)), "count": int(len(ks))})
    plateau = None
    if len(flow) >= 3 and abs(flow[-1]["d_mm"] - flow[-2]["d_mm"]) < 0.15:
        plateau = float(np.mean([flow[-1]["d_mm"], flow[-2]["d_mm"]]))
    return {"dimension_flow": flow, "d_mm_plateau": plateau}


def interval_dimensions(c: Causet, pairs, sizes, min_size=16, samples=300, seed=0):
    """Myrheim-Meyer and midpoint-scaling dimension over sampled Alexandrov intervals."""
    rng = np.random.default_rng(seed)
    if not pairs:
        return {"d_mm": None}
    big = np.where(sizes >= min_size)[0]
    if len(big) < 5:
        min_size = max(6, int(np.percentile(sizes, 95)))
        big = np.where(sizes >= min_size)[0]
    if len(big) == 0:
        return {"d_mm": None}
    pick = big if len(big) <= samples else rng.choice(big, samples, replace=False)
    dmm, dmid = [], []
    for k in pick:
        e, f = pairs[k]
        inner = c.future[e] & c.past[f]
        members = [e] + list(bits(inner)) + [f]
        N = len(members)
        mask = inner | (1 << e) | (1 << f)
        R = sum((c.past[m] & mask).bit_count() for m in members)
        dmm.append(myrheim_meyer(R / (N * (N - 1) / 2)))
        best = 0
        for m in bits(inner):
            a = (c.future[e] & c.past[m] & mask).bit_count() + 2
            b = (c.future[m] & c.past[f] & mask).bit_count() + 2
            best = max(best, min(a, b))
        if best >= 2:
            dmid.append(math.log2(N / best))
    dmm = np.array(dmm)
    q1, q3 = np.percentile(dmm, [25, 75])
    return {"d_mm": float(np.median(dmm)), "d_mm_iqr": float(q3 - q1),
            "d_midpoint": float(np.median(dmid)) if dmid else None,
            "interval_min_size": int(min_size), "intervals_sampled": int(len(pick)),
            "interval_size_median": float(np.median(sizes[pick]))}


def abundances_and_action(c: Causet, kmax=3):
    """N_k = number of related pairs with exactly k elements strictly between.
    Benincasa-Dowker actions in 2d and 4d built from N_0..N_3."""
    Nk = [0] * (kmax + 1)
    for f in range(c.n):
        for e in bits(c.past[f]):
            k = (c.future[e] & c.past[f]).bit_count()
            if k <= kmax:
                Nk[k] += 1
    N = c.n
    S2 = 2 * (N - 2 * Nk[0] + 4 * Nk[1] - 2 * Nk[2])
    S4 = (4 / math.sqrt(6)) * (N - Nk[0] + 9 * Nk[1] - 16 * Nk[2] + 8 * Nk[3])
    return {"N_k": Nk, "S_BD_2d": S2, "S_BD_4d": S4,
            "S_BD_2d_per_N": S2 / N if N else None, "S_BD_4d_per_N": S4 / N if N else None}


def height(c: Causet):
    h = [0] * c.n
    for f in range(c.n):
        h[f] = 1 + max((h[e] for e in bits(c.past[f])), default=0)
    return max(h) if h else 0


def causet_measures(c: Causet):
    out = {"n": c.n}
    if c.n < 4:
        return out
    R = c.relations()
    out["relations"] = R
    out["ordering_fraction"] = R / (c.n * (c.n - 1) / 2)
    out["d_mm_global"] = myrheim_meyer(out["ordering_fraction"]) if R else None
    out["links"] = len(c.links)
    out["link_fraction"] = len(c.links) / R if R else None
    out["height"] = height(c)
    out["width_proxy"] = c.n / out["height"]
    pairs, sizes = related_pairs(c)
    out.update(interval_dimensions(c, pairs, sizes))
    out.update(chain_dimension(c, pairs, sizes))
    out.update(dimension_flow(c, pairs, sizes))
    out.update(abundances_and_action(c))
    return out
