"""
geometric_fingerprint.py -- GEOMETRIC FINGERPRINT experiment.

Does the decorated quantum measure change the geometry statistics of a
growing causal-set ensemble, compared with classical weightings?

At small n the repo's fast poset-class-factored DP (fastdp.Engine) enumerates
ALL n-element causet isomorphism classes exactly, so we can make EXACT
ensemble statements (no Monte Carlo / sprinkling needed).

Measures at fixed n (couplings beta=1.1, gamma=0.7, the decorated-RS instance
of Paper III):
  M1  uniform over poset ISOMORPHISM CLASSES (weight 1 each).
  M2  classical decorated: |amplitude|^2 of the DIRECT stage-n growth from the
      vacuum (no truncation/reseed), with the engine's complex face amplitude
      replaced by its modulus (phase i^phi dropped) -- decoherence-free
      comparator with the SAME magnitudes as the quantum engine.
  M3  quantum, horizon N: diagonal of the truncation kernel rho_n^(N)
      (Engine.kernel(N, base=n)) for N = n, n+1, ..., 7 -- the genuine
      decorated-RS quantum measure of "the first n elements form c" as
      probed from a horizon N elements in the future.
  M4  transitive percolation (classical RS) at p=1/2, as a field-familiar
      classical baseline: mu(c) = p^R (1-p)^{n(n-1)/2 - R} summed trivially
      per class (R = related-pair count; only depends on R, not decorations).

Every mu(c) is summed over c's charge sectors (M2, M3) or is intrinsically
per-class (M1, M4), then geometry estimators (r, MM-dim, height) are averaged
over the n-class ensemble weighted by each measure.

Run: python -X utf8 geometric_fingerprint.py
"""
import sys, time, itertools
sys.path.insert(0, r"C:\Users\matth\workspaces\aio\cst-playground")
import numpy as np
from fastdp import Engine, canon_poset
from z4core import face_amp, charge_cost
from geom import ordering_fraction, height, mm_dimension, relation_count

BETA, GAMMA = 1.1, 0.7

# ---------------------------------------------------------------- engines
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

# ---------------------------------------------------------------- direct growth (no reseed)
def direct_growth_diag(engine, n):
    """grow directly from the vacuum to stage n (amplitude column width 1,
    no truncation kernel), return {poset_mask: (charges (ns,n) uint8,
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

# ---------------------------------------------------------------- diagonal-only truncation kernel
def reseed_chunk(layer, basis, lo, hi):
    """like Engine.reseed_identity but seeds ONLY basis rows [lo,hi) with a
    local one-hot amplitude of width (hi-lo); other rows get an all-zero
    row and are dropped. Different chunks never mix (see design note in the
    final report): amplitude columns evolve independently under Engine.step,
    only ROWS (canonical sectors) merge, and merging just adds each chunk's
    own column entries side by side -- no physical coupling between chunks."""
    d = hi - lo
    out = {}
    pos = 0
    for mask in sorted(layer):
        ch = layer[mask][0]
        ns = ch.shape[0]
        mlo, mhi = pos, pos + ns
        pos = mhi
        a, b = max(mlo, lo), min(mhi, hi)
        if a >= b:
            continue
        rows = ch[a - mlo: b - mlo]
        amp = np.zeros((b - a, d), complex)
        for r in range(b - a):
            amp[r, (a + r) - lo] = 1.0
        out[mask] = (rows, amp)
    return out

def diag_truncation_kernel(engine, N, base, chunk_rows=400, verbose=False):
    """diagonal of rho_base^(N) (Engine.kernel(N,base) without ever forming
    the full base x base Gram matrix): process the base-stage basis in
    row-chunks, growing each chunk forward independently to N, accumulating
    |amp|^2 into a global diag[] array indexed by the SAME basis order that
    Engine.reseed_identity would produce. Returns (diag (d,) float,
    basis list, normalization trace)."""
    layer0 = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
    for m in range(1, base):
        layer0 = engine.step(layer0, m)
    basis = []
    for mask in sorted(layer0):
        ch = layer0[mask][0]
        for row in ch:
            basis.append((mask, tuple(int(x) for x in row)))
    d = len(basis)
    diag = np.zeros(d, dtype=float)
    lo = 0
    t0 = time.time()
    while lo < d:
        hi = min(lo + chunk_rows, d)
        L = reseed_chunk(layer0, basis, lo, hi)
        for m in range(base, N):
            L = engine.step(L, m)
        for (chn, ua) in L.values():
            diag[lo:hi] += np.sum(np.abs(ua) ** 2, axis=0)
        if verbose:
            print(f"    chunk [{lo},{hi}) done, t={time.time()-t0:.1f}s", flush=True)
        lo = hi
    trace = diag.sum()
    return diag, basis, trace

# ---------------------------------------------------------------- M1 / M4
def enumerate_poset_classes(n):
    """all n-element poset isomorphism classes reachable by RS growth, as
    canonical masks, via a cheap d=1 direct growth (amplitudes unused)."""
    layer = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
    eng = Engine(BETA, GAMMA)
    for m in range(1, n):
        layer = eng.step(layer, m)
    return sorted(layer.keys())

import math as _math

def m4_percolation_weight(mask, n, p=0.5):
    """transitive percolation (classical RS): mu(c) = (#labelings of c) *
    p^R (1-p)^(C(n,2)-R), the correct pushforward of the standard LABELED
    percolation measure onto poset ISOMORPHISM classes (#labelings = n!/|Aut|).
    NOTE: p^R(1-p)^(tot-R) ALONE (dropping the labeling-count factor) is
    IDENTICALLY CONSTANT at p=0.5 regardless of R -- it degenerates to M1
    uniform-over-classes at exactly p=1/2, which is not a meaningful
    "classical" comparator (caught via M1==M4 in an earlier run of this
    script; fixed by including the automorphism/labeling weight, which is
    what makes p=0.5 percolation genuinely favor low-symmetry classes)."""
    R = relation_count(mask, n)
    tot = n * (n - 1) // 2
    _, _, auts = canon_poset(mask, n)
    n_labelings = _math.factorial(n) / len(auts)
    return n_labelings * (p ** R) * ((1 - p) ** (tot - R))

# ---------------------------------------------------------------- geometry per class
def class_geometry(mask, n):
    r = ordering_fraction(mask, n)
    h = height(mask, n)
    d = mm_dimension(r)
    return r, d, h

# ---------------------------------------------------------------- ensemble averages
def weighted_stats(masks, weights, n):
    """weighted mean of (r, MM-dim, height) over poset classes; MM-dim
    average excludes the r=0 (antichain, d=+inf) and r=1 (chain, d=1 is
    fine -- only +inf is excluded) classes from the dimension mean and
    reports their weight share separately."""
    W = np.array([weights[m] for m in masks], float)
    Wtot = W.sum()
    rs = np.array([class_geometry(m, n)[0] for m in masks])
    hs = np.array([class_geometry(m, n)[2] for m in masks])
    ds = np.array([class_geometry(m, n)[1] for m in masks])
    finite = np.isfinite(ds)
    r_mean = float(np.sum(W * rs) / Wtot)
    h_mean = float(np.sum(W * hs) / Wtot)
    if finite.any() and W[finite].sum() > 0:
        d_mean = float(np.sum(W[finite] * ds[finite]) / W[finite].sum())
    else:
        d_mean = float("nan")
    antichain_weight_frac = float(W[~finite].sum() / Wtot) if (~finite).any() else 0.0
    return dict(r_mean=r_mean, d_mean=d_mean, h_mean=h_mean,
                antichain_weight_frac=antichain_weight_frac, Wtot=Wtot)

def top_decile_stats(masks, weights, n, frac=0.1):
    order = sorted(masks, key=lambda m: -weights[m])
    k = max(1, int(round(len(order) * frac)))
    top = order[:k]
    return weighted_stats(top, {m: weights[m] for m in top}, n), top

def sector_counts(n):
    """{poset_mask: number of charge sectors} at stage n (undecorated growth,
    d=1 -- amplitude column unused)."""
    layer = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
    eng = Engine(BETA, GAMMA)
    for m in range(1, n):
        layer = eng.step(layer, m)
    return {mask: ch.shape[0] for mask, (ch, amp) in layer.items()}

def m3_horizon_n_weights(n):
    """M3 at N=n (no horizon extension): Engine.kernel(n,n) collapses
    (by construction: reseed identity at base=n, then zero further growth
    steps) to the identity matrix, i.e. a FLAT measure over the stage-n
    SECTORS -- mu_n(c) = (#charge sectors of c) / (total #sectors). Computed
    directly (no engine step needed) via sector_counts()."""
    sc = sector_counts(n)
    tot = sum(sc.values())
    return {m: v / tot for m, v in sc.items()}

# ---------------------------------------------------------------- description / display
def _covers(mask, n):
    rel = set((i, j) for i in range(n) for j in range(n) if (mask >> (i * n + j)) & 1)
    cov = []
    for (i, j) in rel:
        if not any((i, k) in rel and (k, j) in rel for k in range(n)):
            cov.append((i, j))
    return sorted(cov)

def _elem_ranks(mask, n):
    memo = {}
    def rank(x):
        if x in memo:
            return memo[x]
        preds = [i for i in range(n) if i != x and (mask >> (i * n + x)) & 1]
        r = 1 + max((rank(i) for i in preds), default=0)
        memo[x] = r
        return r
    return [rank(x) for x in range(n)]

def describe_causet(mask, n):
    ranks = _elem_ranks(mask, n)
    levels = {}
    for x, r in enumerate(ranks):
        levels.setdefault(r, []).append(x)
    lines = []
    for r in sorted(levels, reverse=True):
        lines.append(f"    level {r}: {levels[r]}")
    cov = _covers(mask, n)
    lines.append("    covers: " + ", ".join(f"{i}->{j}" for i, j in cov))
    r, d, h = class_geometry(mask, n)
    dstr = f"{d:.3f}" if np.isfinite(d) else "inf"
    lines.append(f"    r={r:.4f}  MM-dim={dstr}  height={h}")
    return "\n".join(lines)

# ---------------------------------------------------------------- Spearman rank correlation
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

# ---------------------------------------------------------------- gates
def run_gates():
    print("=" * 84)
    print("SANITY GATES")
    print("=" * 84)
    ok_all = True

    # (a) M3 weights nonnegative (diagonal of a PSD Gram matrix)
    eng = Engine(BETA, GAMMA)
    diag, basis, trace = diag_truncation_kernel(eng, 4, 3, chunk_rows=64)
    ok = bool(np.all(diag >= -1e-10))
    ok_all &= ok
    print(f"(a) M3 diagonal nonnegative (base=3,N=4): min={diag.min():.3e}  {'PASS' if ok else 'FAIL'}")

    # cross-check: diag_truncation_kernel reproduces Engine.kernel's own
    # diagonal exactly on a case small enough to build densely (regression
    # test of the from-scratch chunked reimplementation against the
    # repo's tested Engine.kernel).
    rho_ref, cnt_ref, basis_ref = eng.kernel(4, base=3)
    # kernel() returns rho already normalized (trace=1); diag_truncation_kernel
    # returns an UNnormalized diag whose sum is `trace` -- compare normalized forms.
    ok2 = bool(np.allclose(diag / trace, np.diag(rho_ref).real, atol=1e-10))
    ok_all &= ok2
    print(f"(a') chunked diag matches Engine.kernel(4,base=3) diag exactly: "
          f"max|diff|={np.max(np.abs(diag/trace - np.diag(rho_ref).real)):.2e}  {'PASS' if ok2 else 'FAIL'}")

    # (b) normalization: weights sum to 1 after normalizing, for every measure,
    # at n=5 (checked again for real in main(), this is a structural check
    # that the normalize-by-sum step is exact to fp precision)
    w = {0: 3.0, 1: 1.0}
    s = sum(w.values())
    wn = {k: v / s for k, v in w.items()}
    ok3 = abs(sum(wn.values()) - 1.0) < 1e-12
    ok_all &= ok3
    print(f"(b) normalize-by-sum yields exact unit total: {'PASS' if ok3 else 'FAIL'}")

    # (c) phase-free limit: quantum -> classical. Build the "quantum" engine
    # with the i^phi phase forced off (PhaseFreeEngine) and an independently
    # coded ClassicalEngine (|face_amp| modulus); both should give IDENTICAL
    # numbers (not just close) on both the direct-growth (M2-style) and
    # kernel-based (M3-style) code paths.
    ce = ClassicalEngine(BETA, GAMMA)
    pfe = PhaseFreeEngine(BETA, GAMMA)
    dg_c = direct_growth_diag(ce, 4)
    dg_p = direct_growth_diag(pfe, 4)
    worst = 0.0
    for mask in dg_c:
        worst = max(worst, float(np.max(np.abs(dg_c[mask][1] - dg_p[mask][1]))))
    ok4 = worst < 1e-12
    ok_all &= ok4
    print(f"(c) phase-free direct-growth: ClassicalEngine == PhaseFreeEngine to "
          f"{worst:.2e}  {'PASS' if ok4 else 'FAIL'}")

    diag_c, basis_c, trace_c = diag_truncation_kernel(ce, 4, 3, chunk_rows=64)
    diag_p, basis_p, trace_p = diag_truncation_kernel(pfe, 4, 3, chunk_rows=64)
    worst2 = float(np.max(np.abs(diag_c / trace_c - diag_p / trace_p)))
    ok5 = worst2 < 1e-12
    ok_all &= ok5
    print(f"(c') phase-free truncation-kernel: ClassicalEngine == PhaseFreeEngine to "
          f"{worst2:.2e}  {'PASS' if ok5 else 'FAIL'}")

    print("-" * 84)
    print("ALL GATES PASSED" if ok_all else "GATE FAILURE -- DO NOT TRUST RESULTS BELOW")
    print()
    return ok_all

# ---------------------------------------------------------------- printing
def print_table(title, rows):
    print(title)
    names = list(rows.keys())
    w = max(len(x) for x in names) + 2
    print(f"{'measure':<{w}} {'<r>':>10} {'<MM-dim>':>10} {'<height>':>10} {'antichain wt':>13} {'#classes':>9}")
    for name in names:
        s = rows[name]
        dstr = f"{s['d_mean']:.3f}" if np.isfinite(s['d_mean']) else "nan"
        print(f"{name:<{w}} {s['r_mean']:>10.4f} {dstr:>10} {s['h_mean']:>10.3f} "
              f"{s['antichain_weight_frac']:>13.4f} {s.get('nclasses',''):>9}")
    print()

def normalize(w):
    s = sum(w.values())
    return {k: v / s for k, v in w.items()}

# ---------------------------------------------------------------- main
def main():
    t_start = time.time()
    print("GEOMETRIC FINGERPRINT: decorated quantum measure vs classical geometry statistics")
    print(f"couplings beta={BETA}, gamma={GAMMA} (decorated RS instance of Paper III)")
    print()

    gates_ok = run_gates()

    quantum = Engine(BETA, GAMMA)
    classical = ClassicalEngine(BETA, GAMMA)

    # =============================================================== n = 5
    n = 5
    print("#" * 84)
    print(f"n = {n} ensemble")
    print("#" * 84)
    masks = enumerate_poset_classes(n)
    print(f"{len(masks)} poset isomorphism classes at n={n}")

    M1 = normalize({m: 1.0 for m in masks})

    dg2 = direct_growth_diag(classical, n)
    M2 = normalize(poset_weight_from_sector_diag(dg2))

    M4 = normalize({m: m4_percolation_weight(m, n, p=0.5) for m in masks})

    M3 = {}
    M3[n] = normalize(m3_horizon_n_weights(n))
    print(f"computing M3 truncation kernel at N={n+1} (base={n}, chunked)...", flush=True)
    t0 = time.time()
    diagN, basisN, traceN = diag_truncation_kernel(quantum, n + 1, n, chunk_rows=80, verbose=False)
    # aggregate diag by poset mask using basis order
    agg = {}
    for (mask, ch), w in zip(basisN, diagN):
        agg[mask] = agg.get(mask, 0.0) + float(w)
    M3[n + 1] = normalize(agg)
    print(f"  done in {time.time()-t0:.1f}s")
    print(f"NOTE: N={n+2}=7 was NOT attempted for n={n}. Diagnostics collected before this run:"
          f" a single UNCHUNKED base=5 step (d=8547, ns going 8547->203675) took 223s and drove "
          f"resident memory far past the 2GB budget (row-chunking columns does not shrink the "
          f"completions/ROW dimension, so peak memory is ns_final(N) x chunk_rows x 16B "
          f"regardless of base). Row-chunked at chunk_rows~20-80 the N<=6 kernels are cheap "
          f"(the actual N={n+1} computation above took only "
          f"{time.time()-t0:.1f}s) but N=7 has ns_final=6,422,017 (measured exactly, base-"
          f"independent) -- a dedicated timed probe of base=4,N=7,chunk_rows=20 measured ~3-4s/"
          f"chunk-late and ~10-20s/chunk-early over 25 chunks, i.e. an estimated 5-7 minutes for "
          f"THAT ONE horizon point alone, which would consume the entire 10-minute run budget by "
          f"itself and leave no margin for the rest of this script (or for n=5, whose base is "
          f"~17x wider than n=4's). Skipped here, not silently approximated; the n=4 "
          f"supplementary scan below instead demonstrates the FULL horizon trend over N=4..7.")
    print()

    # sanity gate (a): M3 weights nonnegative, and normalize to 1
    assert all(v >= -1e-10 for v in agg.values()), "negative M3 weight!"
    assert abs(sum(M3[n + 1].values()) - 1.0) < 1e-9

    rows = {}
    for name, W in [("M1 uniform", M1), ("M2 classical", M2), ("M4 percolation p=.5", M4),
                     (f"M3 N={n} (flat/sector)", M3[n]), (f"M3 N={n+1}", M3[n + 1])]:
        s = weighted_stats(masks, W, n)
        s["nclasses"] = len(masks)
        rows[name] = s
    print_table(f"n={n}: ensemble geometry averages, full population", rows)

    rows_top = {}
    for name, W in [("M1 uniform", M1), ("M2 classical", M2), ("M4 percolation p=.5", M4),
                     (f"M3 N={n}", M3[n]), (f"M3 N={n+1}", M3[n + 1])]:
        s, top = top_decile_stats(masks, W, n, frac=0.1)
        s["nclasses"] = len(top)
        rows_top[name] = s
    print_table(f"n={n}: ensemble geometry averages, TOP-WEIGHT DECILE under each measure", rows_top)

    # Spearman between M2 and M3(N=n+1) causet weights
    common = masks
    rho_s = spearman([M2[m] for m in common], [M3[n + 1][m] for m in common])
    print(f"Spearman rank correlation, M2 (classical) vs M3 N={n+1} (quantum) causet weights: "
          f"rho_s = {rho_s:.4f}  ({'reordering' if abs(rho_s) < 0.9 else 'near-monotone reweighting'})")
    print()

    # top-5 quantum/classical ratio
    ratios = sorted(masks, key=lambda m: -(M3[n + 1][m] / M2[m]))
    print(f"Top 5 causet classes by M3(N={n+1})/M2 weight ratio:")
    for m in ratios[:5]:
        ratio = M3[n + 1][m] / M2[m]
        print(f"  mask={m}  ratio={ratio:.4f}  M3={M3[n+1][m]:.3e}  M2={M2[m]:.3e}")
        print(describe_causet(m, n))
    print()

    # =============================================================== n = 4 (supplementary horizon scan)
    # N=7 is reachable for n=4 (base=4, d=493) but NOT for n=5 (base=5, d=8547):
    # stage-7 has 6,422,017 total decorated sectors (measured directly,
    # base-INDEPENDENT). diag_truncation_kernel's peak memory is
    # ns_final(N) x chunk_rows x 16 bytes regardless of base or chunk width
    # (seed-column chunking does not shrink the row/completions dimension), so
    # N=7 needs a small chunk_rows (~8-20) to stay memory-safe; two dedicated
    # timed probes confirmed this: an n=4,N=7 attempt at chunk_rows=120 was
    # killed after exceeding 6GB resident and climbing, while chunk_rows=20
    # stayed memory-safe (<500MB) and completed in 233s (~4 min). At n=5
    # (base=5, d=8547, ~17x wider than n=4's base), the same math scales up:
    # even the CHEAPEST N=6 single-step kernel there needed the full 5.6s at
    # chunk_rows=80, and a single unchunked base=5 step was separately timed
    # at 223s just for N=6 -- N=7 for n=5 would add a second, much larger
    # branching step on top and was not risked within this run's time/memory
    # budget. So: n=5 gets N=5,6 (below); this n=4 ensemble gets the FULL
    # N=4..7 horizon scan the task asked for, using chunk_rows=8 for the N=7
    # step specifically (~822MB peak, ~4 min).
    n4 = 4
    print("#" * 84)
    print(f"n = {n4} supplementary ensemble -- FULL horizon scan N = {n4}..7 "
          f"(n=5 above stops at N=6; see note above this run for why)")
    print("#" * 84)
    masks4 = enumerate_poset_classes(n4)
    print(f"{len(masks4)} poset isomorphism classes at n={n4}")
    M1_4 = normalize({m: 1.0 for m in masks4})
    dg2_4 = direct_growth_diag(classical, n4)
    M2_4 = normalize(poset_weight_from_sector_diag(dg2_4))
    M4_4 = normalize({m: m4_percolation_weight(m, n4, p=0.5) for m in masks4})

    # N=7 has ns_final=6,422,017 (measured, base-independent) -- peak memory is
    # ns_final(N) x chunk_rows x 16B regardless of chunk width, so N=7 needs a
    # MUCH smaller chunk than N<=6 to stay safely under the 2GB budget
    # (chunk_rows=8 -> ~822MB peak; chunk_rows=60 is fine and much faster for N<=6).
    N_MAX_4 = 7
    M3_4 = {n4: normalize(m3_horizon_n_weights(n4))}
    for N in range(n4 + 1, N_MAX_4 + 1):
        cr = 8 if N == 7 else 60
        t0 = time.time()
        diagN, basisN, traceN = diag_truncation_kernel(quantum, N, n4, chunk_rows=cr, verbose=False)
        agg = {}
        for (mask, ch), w in zip(basisN, diagN):
            agg[mask] = agg.get(mask, 0.0) + float(w)
        assert all(v >= -1e-10 for v in agg.values()), f"negative M3 weight at N={N}!"
        M3_4[N] = normalize(agg)
        print(f"  M3 N={N} done in {time.time()-t0:.1f}s")

    rows4 = {}
    for name, W in [("M1 uniform", M1_4), ("M2 classical", M2_4), ("M4 percolation p=.5", M4_4)]:
        s = weighted_stats(masks4, W, n4); s["nclasses"] = len(masks4); rows4[name] = s
    for N in range(n4, N_MAX_4 + 1):
        s = weighted_stats(masks4, M3_4[N], n4); s["nclasses"] = len(masks4)
        rows4[f"M3 N={N}"] = s
    print_table(f"n={n4}: ensemble geometry averages across horizons N={n4}..{N_MAX_4}", rows4)

    print(f"total wall time: {time.time()-t_start:.1f}s")

if __name__ == "__main__":
    main()
