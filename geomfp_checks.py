"""
geomfp_checks.py -- GEOMETRIC FINGERPRINT verification note: does the decorated
quantum measure change the geometry statistics of a growing causal-set ensemble,
compared with classical weightings? Pins the EXACT small-causet-ensemble numbers
behind that question (no Monte Carlo / sprinkling -- at these n the repo's
poset-class-factored DP enumerates every n-element poset isomorphism class).

Source material (working/geometric_fingerprint.py, working/geom.py, and the
gfp2 extension campaign): this script COPIES the needed machinery (geometry
estimators, the classical/phase-free comparator engines, the direct-growth and
per-poset-class chunked truncation-kernel diagonal) so it is self-contained
except for z4core and fastdp, per house style.

What is pinned:
 A. Gates: (1) M3 (truncation-kernel diagonal) weights nonnegative and exact
    unit normalization; (2) the phase-free limit -- an engine with the i^phi
    phase stripped equals the independently-coded modulus-only classical
    engine EXACTLY, on both the direct-growth and kernel-diagonal code paths;
    (3) the Myrheim-Meyer dimension convention: r=1 (a chain) inverts to d=1,
    and the documented 2D value r=1/2 inverts to d=2 (geom.py's constant-2
    convention, pinned there against two independent first-principles checks).
 B. n=5 (63 poset isomorphism classes), couplings beta=1.1, gamma=0.7, horizon
    N=6: ensemble-mean <r>, <MM-dim>, <height> under M1 (uniform over classes),
    M2 (classical: |amplitude|^2 of direct growth, decorated-RS magnitudes with
    the phase dropped), M3 (quantum: diagonal of the truncation kernel
    rho_5^(6)); the Spearman rank correlation between the M2 and M3 causet
    weight orderings; and the top quantum/classical weight ratio, identified as
    a degenerate fan/co-fan pair (one element below all others / one element
    above all others).
 C. n=4 (16 classes) horizon scan at N=4,5,6 (same couplings): the <r> sequence
    under M3, and that it drifts monotonically toward the classical M2 value
    as the horizon grows. (N=7 is archived-offline in working/ -- ~200s alone
    -- and is NOT recomputed here to keep this script's runtime small.)
 D. gamma=0 persistence (n=5, beta=1.1, gamma=0.0, horizon N=6): the
    fingerprint (Spearman(M2,M3) and |Delta<r>|) does NOT vanish at gamma=0,
    because gamma gates only the charge-cost MODULUS factor, not the
    beta-driven Z4 phase i^phi that M3 (quantum) carries and M2 (classical,
    modulus-only) does not -- residual phase interference alone keeps M2 and
    M3 apart. Values here are FRESH pins measured at horizon N=6 (the
    archived gfp2 campaign measured a different horizon, N=7, at this n; the
    two are not expected to agree, only to share the qualitative finding).

Internal gate: the per-poset-class chunked diagonal (seeds one poset class's
sectors at a time, growing base -> N) is cross-checked against fastdp's own
Engine.kernel diagonal exactly (to 1e-12) on one small case (n=4, N=5).

Run: python -X utf8 geomfp_checks.py   (target: well under 3 minutes)
"""
import sys
import time

import numpy as np

from z4core import Checks, face_amp, charge_cost
from fastdp import Engine, canon_poset

t_start = time.time()
chk = Checks("geomfp_checks: the decorated quantum measure vs classical geometry, exact ensembles")

BETA = 1.1
GAMMA = 0.7

# ============================================================== geometry (geom.py, copied)
def relation_count(mask, n):
    """R = number of related (comparable, ordered) pairs = popcount(mask)."""
    return bin(mask).count("1")


def ordering_fraction(mask, n):
    """r = 2R / (n(n-1)) -- Myrheim-Meyer ordering fraction."""
    if n < 2:
        return float("nan")
    R = relation_count(mask, n)
    return 2.0 * R / (n * (n - 1))


def height(mask, n):
    """longest chain length (# elements), via memoized DP on the precedes-DAG."""
    memo = {}

    def rank(x):
        if x in memo:
            return memo[x]
        preds = [i for i in range(n) if i != x and (mask >> (i * n + x)) & 1]
        r = 1 + max((rank(i) for i in preds), default=0)
        memo[x] = r
        return r

    return max(rank(x) for x in range(n)) if n > 0 else 0


def out_in_degree(mask, n):
    """max out-degree and max in-degree over elements (fan/co-fan detector:
    a fan has one element with out-degree n-1; a co-fan, one with in-degree n-1)."""
    outdeg = [0] * n
    indeg = [0] * n
    for i in range(n):
        for j in range(n):
            if (mask >> (i * n + j)) & 1:
                outdeg[i] += 1
                indeg[j] += 1
    return max(outdeg), max(indeg)


def chain_mask(n):
    """the totally-ordered n-poset (a chain): i precedes j iff i < j."""
    m = 0
    for i in range(n):
        for j in range(i + 1, n):
            m |= 1 << (i * n + j)
    return m


import math as _math


def _mm_f(d):
    return _math.exp(_math.lgamma(d + 1) + _math.lgamma(d / 2.0)
                      - _math.log(2.0) - _math.lgamma(1.5 * d))


def mm_dimension(r, lo=1.0, hi=60.0, iters=100):
    """invert r(d) = Gamma(d+1)Gamma(d/2) / (2 Gamma(3d/2)) for d, given
    ordering fraction r in (0, 1]. r=1 -> d=1 (chain) exactly; r<=0 -> +inf."""
    if r >= 1.0 - 1e-15:
        return 1.0
    if r <= 0.0:
        return float("inf")
    while _mm_f(hi) > r and hi < 1e5:
        hi *= 2.0
    if _mm_f(hi) > r:
        return float("inf")
    a, b = lo, hi
    for _ in range(iters):
        m = 0.5 * (a + b)
        if _mm_f(m) > r:
            a = m
        else:
            b = m
    return 0.5 * (a + b)


def class_geometry(mask, n):
    r = ordering_fraction(mask, n)
    h = height(mask, n)
    d = mm_dimension(r)
    return r, d, h


# ============================================================== engines (geometric_fingerprint.py, copied)
class ClassicalEngine(Engine):
    """Same engine, face amplitude replaced by its modulus (phase dropped):
    the decoherence-free / classical comparator with identical magnitudes."""

    def __init__(self, beta, gamma):
        super().__init__(beta, gamma)
        self.AF = np.array([abs(face_amp(p, beta)) for p in range(4)], complex)
        self._combos = {}


class PhaseFreeEngine(Engine):
    """Validation-only: identical to ClassicalEngine, built independently
    (separate class / separate code path) so that comparing it against
    ClassicalEngine is a genuine cross-check, not a tautology."""

    def __init__(self, beta, gamma):
        super().__init__(beta, gamma)
        d = np.array([min(p, 4 - p) for p in range(4)], float)
        self.AF = np.exp(-beta * d / 2.0).astype(complex)
        self._combos = {}


# ============================================================== direct growth (no reseed): M1/M2
def direct_growth_diag(engine, n):
    """grow directly from the vacuum to stage n (amplitude column width 1, no
    truncation kernel); return {poset_mask: (charges (ns,n) uint8,
    |amplitude|^2 (ns,) float)}."""
    layer = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
    for m in range(1, n):
        layer = engine.step(layer, m)
    out = {}
    for mask, (ch, amp) in layer.items():
        out[mask] = (ch, np.abs(amp[:, 0]) ** 2)
    return out


def poset_weight_from_sector_diag(sector_diag):
    """sum |amp|^2 (or rho-diagonal) over charge sectors, grouped by poset
    mask -> {mask: mu(c)} (unnormalized)."""
    return {mask: float(np.sum(w)) for mask, (ch, w) in sector_diag.items()}


def enumerate_poset_classes(n, eng):
    """all n-element poset isomorphism classes reachable by RS growth, as
    canonical masks (structure only -- couplings on `eng` are irrelevant to
    which classes appear, only to their weights elsewhere)."""
    layer = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
    for m in range(1, n):
        layer = eng.step(layer, m)
    return sorted(layer.keys())


def sector_counts(n, eng):
    """{poset_mask: number of charge sectors} at stage n (undecorated growth)."""
    layer = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
    for m in range(1, n):
        layer = eng.step(layer, m)
    return {mask: ch.shape[0] for mask, (ch, amp) in layer.items()}


def m3_horizon_n_weights(n, eng):
    """M3 at N=n (no horizon extension): Engine.kernel(n,n) collapses to the
    identity, i.e. a FLAT measure over the stage-n SECTORS -- mu_n(c) =
    (#charge sectors of c) / (total #sectors)."""
    sc = sector_counts(n, eng)
    tot = sum(sc.values())
    return {m: v / tot for m, v in sc.items()}


def normalize(w):
    s = sum(w.values())
    return {k: v / s for k, v in w.items()}


# ============================================================== per-poset-class chunked
# truncation-kernel diagonal (gfp2_common.py, copied): mu_base^(N)(c) summed
# additively over orthonormal (identity) sub-blocks of c's own charge-sector
# rows, grown from `base` to `N`. Seeds ONE poset class's sectors at a time
# (sub-chunked within a class only if the class itself is wide), so peak
# memory is bounded by ns_final(N)_total * subchunk_cap * 16 bytes regardless
# of per-class row count.
def diag_by_class_chunked(engine, base, N, subchunk_cap, verbose_prefix=None):
    layer0 = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
    for m in range(1, base):
        layer0 = engine.step(layer0, m)
    masks_sorted = sorted(layer0.keys())
    agg = {}
    t0 = time.time()
    for i, mask in enumerate(masks_sorted):
        ch = layer0[mask][0]
        ns = ch.shape[0]
        total_w = 0.0
        lo = 0
        while lo < ns:
            hi = min(lo + subchunk_cap, ns)
            w = hi - lo
            amp = np.zeros((ns, w), complex)
            for r in range(w):
                amp[lo + r, r] = 1.0
            L = {mask: (ch, amp)}
            for m in range(base, N):
                L = engine.step(L, m)
            total_w += float(sum(np.sum(np.abs(ua) ** 2) for (_, ua) in L.values()))
            del L
            lo = hi
        agg[mask] = total_w
        if verbose_prefix is not None:
            print(f"{verbose_prefix}  [{i + 1}/{len(masks_sorted)}] mask={mask} ns={ns} "
                  f"cum_t={time.time() - t0:.1f}s", flush=True)
    return agg, time.time() - t0


def m3_by_mask(engine, n, N, subchunk_cap=500):
    """M3 truncation-kernel weight per poset mask at horizon N (base=n), via
    the per-class chunked diagonal; returns (normalized {mask: weight}, secs)."""
    agg, elapsed = diag_by_class_chunked(engine, n, N, subchunk_cap)
    return normalize(agg), elapsed


# ============================================================== Spearman rank correlation
def _rankdata(a):
    a = np.asarray(a, float)
    order = np.argsort(a, kind="mergesort")
    ranks = np.empty(len(a), float)
    ranks[order] = np.arange(len(a), dtype=float)
    sa = a[order]
    i = 0
    while i < len(a):
        j = i
        while j + 1 < len(a) and sa[j + 1] == sa[i]:
            j += 1
        if j > i:
            avg = ranks[order[i:j + 1]].mean()
            ranks[order[i:j + 1]] = avg
        i = j + 1
    return ranks


def spearman(xs, ys):
    rx, ry = _rankdata(xs), _rankdata(ys)
    if rx.std() == 0 or ry.std() == 0:
        return float("nan")
    return float(np.corrcoef(rx, ry)[0, 1])


# ============================================================== ensemble averages
def weighted_stats(masks, weights, n):
    """weighted mean of (r, MM-dim, height) over poset classes; MM-dim average
    excludes the r=0 (antichain, d=+inf) classes."""
    W = np.array([weights[m] for m in masks], float)
    Wtot = W.sum()
    geoms = [class_geometry(m, n) for m in masks]
    rs = np.array([g[0] for g in geoms])
    ds = np.array([g[1] for g in geoms])
    hs = np.array([g[2] for g in geoms])
    finite = np.isfinite(ds)
    r_mean = float(np.sum(W * rs) / Wtot)
    h_mean = float(np.sum(W * hs) / Wtot)
    if finite.any() and W[finite].sum() > 0:
        d_mean = float(np.sum(W[finite] * ds[finite]) / W[finite].sum())
    else:
        d_mean = float("nan")
    return dict(r_mean=r_mean, d_mean=d_mean, h_mean=h_mean)


# ================================================================================
# GATE A: sanity gates
# ================================================================================
print("=" * 84)
print("GATE A: sanity gates")
print("=" * 84)

eng_probe = Engine(BETA, GAMMA)

# A1: M3 diagonal nonnegative + normalizes to exactly 1 (base=3, N=4, chunked)
agg4, _ = diag_by_class_chunked(eng_probe, 3, 4, subchunk_cap=64)
chk.is_true("A1: M3 diagonal nonnegative (base=3,N=4)",
            all(v >= -1e-10 for v in agg4.values()), f"min={min(agg4.values()):.3e}")
wn4 = normalize(agg4)
chk.zero("A1: normalize-by-sum yields exact unit total", sum(wn4.values()) - 1.0, tol=1e-12)

# A1': per-class chunked diagonal cross-checked against fastdp Engine.kernel's
# OWN diagonal exactly, on one small case (n=4, N=5) -- internal gate on the
# from-scratch reimplementation used throughout this script.
rho_ref, cnt_ref, basis_ref = eng_probe.kernel(5, base=4)
diag_ref = np.diag(rho_ref).real
agg_ref = {}
for (mask, ch), v in zip(basis_ref, diag_ref):
    agg_ref[mask] = agg_ref.get(mask, 0.0) + v
agg_test, _ = diag_by_class_chunked(eng_probe, 4, 5, subchunk_cap=64)
tot_test = sum(agg_test.values())
max_diff = max(abs(agg_test[m] / tot_test - agg_ref.get(m, 0.0)) for m in agg_test)
chk.zero("A1': per-class chunked diagonal == Engine.kernel(5,base=4) diagonal",
         max_diff, tol=1e-12)

# A2: phase-free limit -- ClassicalEngine == PhaseFreeEngine EXACTLY, on both
# the direct-growth (M2-style) and kernel-diagonal (M3-style) code paths.
ce_probe = ClassicalEngine(BETA, GAMMA)
pfe_probe = PhaseFreeEngine(BETA, GAMMA)
dg_c = direct_growth_diag(ce_probe, 4)
dg_p = direct_growth_diag(pfe_probe, 4)
worst = max(float(np.max(np.abs(dg_c[m][1] - dg_p[m][1]))) for m in dg_c)
chk.zero("A2: phase-free direct-growth: ClassicalEngine == PhaseFreeEngine",
         worst, tol=1e-12)

agg_c, _ = diag_by_class_chunked(ce_probe, 3, 4, subchunk_cap=64)
agg_p, _ = diag_by_class_chunked(pfe_probe, 3, 4, subchunk_cap=64)
tot_c, tot_p = sum(agg_c.values()), sum(agg_p.values())
worst2 = max(abs(agg_c[m] / tot_c - agg_p[m] / tot_p) for m in agg_c)
chk.zero("A2': phase-free truncation-kernel: ClassicalEngine == PhaseFreeEngine",
         worst2, tol=1e-12)

# A3: MM-dimension convention -- r=1 (chain) -> d=1; documented 2D value r=1/2 -> d=2.
r_chain = ordering_fraction(chain_mask(4), 4)
chk.zero("A3: a 4-chain has ordering fraction r=1", r_chain - 1.0, tol=1e-15)
chk.zero("A3: mm_dimension(r=1) = 1 (chain)", mm_dimension(r_chain) - 1.0, tol=1e-12)
chk.zero("A3: mm_dimension(r=1/2) = 2 (documented 2D value, constant-2 convention)",
         mm_dimension(0.5) - 2.0, tol=1e-9)

print()

# ================================================================================
# SECTION B: n=5 ensemble (63 classes), beta=1.1, gamma=0.7, horizon N=6
# ================================================================================
print("=" * 84)
print("SECTION B: n=5 ensemble (63 classes), beta=1.1, gamma=0.7, horizon N=6")
print("=" * 84)
n = 5
quantum = Engine(BETA, GAMMA)
classical = ClassicalEngine(BETA, GAMMA)

masks = enumerate_poset_classes(n, Engine(BETA, GAMMA))
print(f"{len(masks)} poset isomorphism classes at n={n}")
chk.is_true("B: 63 poset isomorphism classes at n=5", len(masks) == 63, str(len(masks)))

M1 = normalize({m: 1.0 for m in masks})
dg2 = direct_growth_diag(classical, n)
M2 = normalize(poset_weight_from_sector_diag(dg2))

t0 = time.time()
M3, elapsed = m3_by_mask(quantum, n, n + 1, subchunk_cap=500)
print(f"  M3 N={n + 1} computed in {elapsed:.1f}s")

s1 = weighted_stats(masks, M1, n)
s2 = weighted_stats(masks, M2, n)
s3 = weighted_stats(masks, M3, n)
print(f"  M1: <r>={s1['r_mean']:.4f} <MM-dim>={s1['d_mean']:.3f} <height>={s1['h_mean']:.3f}")
print(f"  M2: <r>={s2['r_mean']:.4f} <MM-dim>={s2['d_mean']:.3f} <height>={s2['h_mean']:.3f}")
print(f"  M3: <r>={s3['r_mean']:.4f} <MM-dim>={s3['d_mean']:.3f} <height>={s3['h_mean']:.3f}")

chk.near("B: <r>_M1 = 0.5460", s1["r_mean"], 0.5460, tol=5e-4)
chk.near("B: <r>_M2 = 0.4035", s2["r_mean"], 0.4035, tol=5e-4)
chk.near("B: <r>_M3(N=6) = 0.5412", s3["r_mean"], 0.5412, tol=5e-4)
chk.near("B: <MM-dim>_M2 = 2.37", s2["d_mean"], 2.37, tol=5e-3)
chk.near("B: <MM-dim>_M3(N=6) = 1.94", s3["d_mean"], 1.94, tol=5e-3)
chk.near("B: <height>_M2 = 2.47", s2["h_mean"], 2.47, tol=5e-3)
chk.near("B: <height>_M3(N=6) = 2.71", s3["h_mean"], 2.71, tol=5e-3)

rho_s = spearman([M2[m] for m in masks], [M3[m] for m in masks])
print(f"  Spearman(M2, M3 N=6) = {rho_s:.4f}")
chk.near("B: Spearman(M2, M3 N=6) = -0.0174", rho_s, -0.0174, tol=2e-3)

ratios = sorted(masks, key=lambda m: -(M3[m] / M2[m]))
top_ratio = M3[ratios[0]] / M2[ratios[0]]
second_ratio = M3[ratios[1]] / M2[ratios[1]]
print(f"  top quantum/classical ratio = {top_ratio:.4f} (mask={ratios[0]}), "
      f"second = {second_ratio:.4f} (mask={ratios[1]})")
chk.near("B: top quantum/classical ratio = 135.2", top_ratio, 135.2, tol=0.1)
chk.zero("B: the top-2 ratio is exactly degenerate (fan/co-fan pair)",
         second_ratio - top_ratio, tol=1e-6)

top2 = ratios[:2]
kinds = []
for m in top2:
    R = relation_count(m, n)
    h = height(m, n)
    maxout, maxin = out_in_degree(m, n)
    is_fan = (maxout == n - 1)
    is_cofan = (maxin == n - 1)
    kinds.append((is_fan, is_cofan))
    chk.is_true(f"B: top class mask={m} has R=n-1={n - 1} relations", R == n - 1, f"R={R}")
    chk.is_true(f"B: top class mask={m} has height=2", h == 2, f"height={h}")
    chk.is_true(f"B: top class mask={m} is a fan (one below all) or co-fan (one above all)",
                is_fan or is_cofan, f"maxout={maxout} maxin={maxin}")
chk.is_true("B: the winning pair is exactly {fan, co-fan} (one of each)",
            (kinds[0][0] and kinds[1][1]) or (kinds[0][1] and kinds[1][0]), str(kinds))

print()

# ================================================================================
# SECTION C: n=4 horizon scan (16 classes), beta=1.1, gamma=0.7, N=4,5,6
# ================================================================================
print("=" * 84)
print("SECTION C: n=4 horizon scan (16 classes), beta=1.1, gamma=0.7, N=4,5,6")
print("=" * 84)
n4 = 4
quantum4 = Engine(BETA, GAMMA)
masks4 = enumerate_poset_classes(n4, Engine(BETA, GAMMA))
print(f"{len(masks4)} poset isomorphism classes at n={n4}")
chk.is_true("C: 16 poset isomorphism classes at n=4", len(masks4) == 16, str(len(masks4)))

r_seq = {}
M3_4n = normalize(m3_horizon_n_weights(n4, Engine(BETA, GAMMA)))
r_seq[n4] = weighted_stats(masks4, M3_4n, n4)["r_mean"]
print(f"  M3 N={n4}: <r>={r_seq[n4]:.4f}  (no horizon extension, flat over sectors)")
for N in range(n4 + 1, 7):
    M3_4N, elapsed = m3_by_mask(quantum4, n4, N, subchunk_cap=500)
    r_seq[N] = weighted_stats(masks4, M3_4N, n4)["r_mean"]
    print(f"  M3 N={N}: <r>={r_seq[N]:.4f}  ({elapsed:.1f}s)")

chk.near("C: <r>_M3(N=4) = 0.684", r_seq[4], 0.684, tol=2e-3)
chk.near("C: <r>_M3(N=5) = 0.594", r_seq[5], 0.594, tol=2e-3)
chk.near("C: <r>_M3(N=6) = 0.526", r_seq[6], 0.526, tol=2e-3)

CLASSICAL_LIMIT = 0.412
chk.is_true("C: <r> drifts monotonically toward the classical value 0.412 over N=4..6",
            r_seq[4] > r_seq[5] > r_seq[6] > CLASSICAL_LIMIT,
            f"{r_seq[4]:.4f} > {r_seq[5]:.4f} > {r_seq[6]:.4f} > {CLASSICAL_LIMIT}")

print()

# ================================================================================
# SECTION D: gamma=0 persistence (n=5, beta=1.1, gamma=0.0), horizon N=6
# ================================================================================
print("=" * 84)
print("SECTION D: gamma=0 persistence (n=5, beta=1.1, gamma=0.0), horizon N=6")
print("=" * 84)
GAMMA0 = 0.0
quantum0 = Engine(BETA, GAMMA0)
classical0 = ClassicalEngine(BETA, GAMMA0)

dg2_0 = direct_growth_diag(classical0, n)
M2_0 = normalize(poset_weight_from_sector_diag(dg2_0))
M3_0, elapsed0 = m3_by_mask(quantum0, n, n + 1, subchunk_cap=500)
print(f"  M3 N={n + 1} (gamma=0) computed in {elapsed0:.1f}s")

s2_0 = weighted_stats(masks, M2_0, n)
s3_0 = weighted_stats(masks, M3_0, n)
delta_r0 = s3_0["r_mean"] - s2_0["r_mean"]
rho_s0 = spearman([M2_0[m] for m in masks], [M3_0[m] for m in masks])

print(f"  <r>_M2(gamma=0)={s2_0['r_mean']:.4f}  <r>_M3(N=6,gamma=0)={s3_0['r_mean']:.4f}  "
      f"Delta<r>={delta_r0:.4f}")
print(f"  Spearman(M2, M3 N=6, gamma=0) = {rho_s0:.4f}")

# FRESH PINS, measured at horizon N=6 (the archived gfp2 campaign measured a
# DIFFERENT horizon, N=7, at this n -- Spearman 0.288, Delta -0.157 there;
# not expected to match here, only to share the qualitative finding below).
# NOTE also the SIGN: at N=7 (archived) the quantum <r> sits BELOW the
# classical <r> (Delta<0); at N=6 (measured here) it sits ABOVE (Delta>0) --
# consistent with the N=4 horizon scan (Section C), where <r>_M3 descends
# through the classical value as N grows, crossing it somewhere in N=6..7.
chk.near("D: Spearman(M2, M3 N=6, gamma=0) = 0.1621 (fresh pin at N=6)",
         rho_s0, 0.1621, tol=1e-3)
chk.near("D: Delta<r> (M3 - M2, gamma=0) = 0.0614 (fresh pin at N=6)",
         delta_r0, 0.0614, tol=1e-3)

chk.is_true("D: fingerprint does NOT vanish at gamma=0: Spearman < 0.9", rho_s0 < 0.9, f"{rho_s0:.4f}")
chk.is_true("D: fingerprint does NOT vanish at gamma=0: |Delta<r>| > 0.03",
            abs(delta_r0) > 0.03, f"{abs(delta_r0):.4f}")

# mechanism assertion: gamma gates the cost only, not the beta-driven phase
cost_vals = [charge_cost(q, 0.0) for q in range(4)]
chk.is_true("D: charge_cost(q, gamma=0) == 1 for all q (cost fully trivializes)",
            all(abs(c - 1.0) < 1e-15 for c in cost_vals), str(cost_vals))
phases = [face_amp(h, BETA) for h in range(4)]
nonreal = any(abs(p.imag) > 1e-9 for p in phases)
chk.is_true("D: face_amp phases remain nonreal at gamma=0 (gamma gates cost, not phase)",
            nonreal, str([f"{p:.3f}" for p in phases]))

print(f"\ntotal wall time: {time.time() - t_start:.1f}s")
chk.finish()
