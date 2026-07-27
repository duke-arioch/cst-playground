"""
geomfp_checks.py -- verification artifact for the geometry research note
"Geometry under the decorated quantum measure: phase rigidity of the causal order"
(qsg_geometry.tex, corrected version). [paper: geometry note; canonical,
self-checking]

CORRECTED MEASURE. The quantum measure of the covariant event "the first n
elements form causet class c", with record (endpoint-identity) matching at
horizon N, is
    mu_N(c) = || A_{N,n} u_c ||^2,   u_c = sum_{s in c} A_past[s] e_s,
where A_past[s] is the collected PAST amplitude of all growth histories
reaching sector s (the engine's layer amplitudes grown from the true single-
element seed), and A_{N,n} propagates to the horizon. Both the past weighting
and intra-class interference are essential. (An earlier version of the note
pinned a different quantity -- the sector-diagonal of the identity-seeded
kernel, sum_{s in c} ||A e_s||^2 -- which omits both; external review caught
the error, and the old quantity is recomputed here ONLY for attribution.)

CHECKS (all assertions; script fails loudly on any regression):
 A. Gates: exact unit normalization; brute-force gate -- per-sector past
    amplitudes and per-class mu_n(c) = ||u_c||^2 match an independent
    enumeration of ALL decorated histories (zero shared code) exactly at
    n = 3, 4; MM-dimension convention r(1)=1, r(1/2)=2.
 B. THE NULL (n = 5, horizon N = 6): Spearman(M2 classical, M3 quantum) =
    0.9997; ensemble means <r> = 0.5460 / 0.3643 / 0.3634 (M1/M2/M3),
    <MM> 2.52/2.53 and <height> 2.31/2.30 (M2/M3); max class-weight
    deviation ~1.4e-3 (small but nonzero); fan (mask 30) and co-fan
    (mask 541200) quantum/classical ratios ~1.007 -- NOT the withdrawn 135x;
    Spearman(M3old, M3new) ~ -0.01 (the two quantities are unrelated); the
    withdrawn M3old numbers are reproduced exactly for attribution.
 C. PHASE RIGIDITY: through n = 4 every history into a sector carries the
    same phase (| |A_past| - A_past^classical | = 0 identically); rigidity
    breaks at n = 5 (max deviation ~0.252) yet the class-level null of B
    still holds -- decoherence by aggregation.
 D. n = 4 horizon scan (N = 4, 5, 6): Spearman(M2, M3) >= 0.9999 at every
    horizon; <r>_M3 = 0.4117 / 0.3523 / 0.3079.
 E. OFF-DIAGONALS (decoherence is an off-diagonal statement): D(c,c') vanishes
    identically at horizon N=n (disjoint sectors); at deeper horizons the
    normalized coherences are LARGE (max ~0.31 at n=5/N=6, ~0.36 at n=4/N=6 --
    the order partition is NOT decoherent in the technical sense) but
    phase-insensitive: quantum and classical coherences agree to ~1.5e-2.
    Phase rigidity, not decoherence.
"""
import io
import math
import contextlib
import numpy as np
from z4core import Checks
from fastdp import Engine, canon_poset

chk = Checks("geomfp_checks: the corrected quantum measure of causet classes (phase rigidity)")
BETA, GAMMA = 1.1, 0.7

# ------------------------------------------------------------- engines
class ClassicalEngine(Engine):
    """same moduli, no phase: the decoherence-free comparator M2."""
    def __init__(self, beta, gamma):
        super().__init__(beta, gamma)
        self.AF = np.abs(self.AF).astype(complex)
        self._combos = {}

def seed_layer():
    return {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}

def grow_to(eng, n):
    layer = seed_layer()
    for m in range(1, n):
        layer = eng.step(layer, m)
    return layer

def propagate_class(eng, mask, ch, amps, n, N):
    """propagate a single poset class's amplitude columns from stage n to N;
    return total squared Frobenius norm at the horizon."""
    layer = {mask: (ch.copy(), amps.copy())}
    for m in range(n, N):
        layer = eng.step(layer, m)
    return float(sum(np.sum(np.abs(a) ** 2) for (_, a) in layer.values()))

def measures(eng, n, N):
    """(mu_new, mu_old) per poset class at horizon N, unnormalized."""
    layer = grow_to(eng, n)
    mu_new, mu_old = {}, {}
    for mask in sorted(layer):
        ch, amps = layer[mask]                      # amps: (n_s, 1) past amplitudes
        mu_new[mask] = propagate_class(eng, mask, ch, amps, n, N)
        eye = np.eye(ch.shape[0], dtype=complex)    # withdrawn definition: flat seeding
        mu_old[mask] = propagate_class(eng, mask, ch, eye, n, N)
    return mu_new, mu_old

def normalize(d):
    tot = sum(d.values())
    return {k: v / tot for k, v in d.items()}

# ------------------------------------------------------------- geometry (conventions of working/geom.py)
def ordering_fraction(mask, n):
    return bin(mask).count("1") / (n * (n - 1) / 2)

def height(mask, n):
    rank = [1] * n
    for _ in range(n):
        for i in range(n):
            for j in range(n):
                if (mask >> (i * n + j)) & 1:
                    rank[j] = max(rank[j], rank[i] + 1)
    return max(rank)

def _mm_f(d):
    return math.exp(math.lgamma(d + 1) + math.lgamma(d / 2.0)
                    - math.log(2.0) - math.lgamma(1.5 * d))

def mm_dimension(r, lo=1.0, hi=60.0, iters=100):
    if r >= 1.0 - 1e-15:
        return 1.0
    if r <= 0.0:
        return float("inf")
    while _mm_f(hi) > r and hi < 1e5:
        hi *= 2.0
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        if _mm_f(mid) > r:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)

def weighted_stats(w, n):
    masks = sorted(w)
    W = np.array([w[m] for m in masks], float)
    rs = np.array([ordering_fraction(m, n) for m in masks])
    hs = np.array([height(m, n) for m in masks], float)
    ds = np.array([mm_dimension(r) for r in rs])
    fin = np.isfinite(ds)
    return (float(np.sum(W * rs)), float(np.sum(W[fin] * ds[fin]) / W[fin].sum()),
            float(np.sum(W * hs)))

def spearman(a, b):
    def rank(x):
        x = np.asarray(x, float)
        order = np.argsort(x)
        r = np.empty(len(x))
        i = 0
        while i < len(x):
            j = i
            while j + 1 < len(x) and x[order[j + 1]] == x[order[i]]:
                j += 1
            r[order[i:j + 1]] = 0.5 * (i + j) + 1
            i = j + 1
        return r
    ra, rb = rank(a), rank(b)
    return float(np.corrcoef(ra, rb)[0, 1])

# ------------------------------------------------------------- A: gates
print("=== A. gates: normalization, brute force, MM convention ===")
chk.zero("A: MM convention r=1 -> d=1", mm_dimension(1.0) - 1.0, tol=1e-12)
chk.zero("A: MM convention r=1/2 -> d=2", mm_dimension(0.5) - 2.0, tol=1e-9)

with contextlib.redirect_stdout(io.StringIO()):
    import dsg_rideout_sorkin as dsg

def packed(t):
    return sum(v << (2 * k) for k, v in enumerate(t))

def canon_sector(n, rel, ch):
    mask = 0
    for (i, j) in rel:
        mask |= 1 << (i * n + j)
    cmask, perm, auts = canon_poset(mask, n)
    cc = [0] * n
    for i in range(n):
        cc[perm[i]] = ch[i]
    best = min((tuple(cc[a.index(k)] for k in range(n)) for a in auts), key=packed)
    return cmask, best

eng = Engine(BETA, GAMMA)
for n in (3, 4):
    with contextlib.redirect_stdout(io.StringIO()):
        H = dsg.all_histories(n)
    brute = {}
    for rel, links, ch, W in H:
        brute[canon_sector(n, rel, ch)] = brute.get(canon_sector(n, rel, ch), 0) + W
    layer = grow_to(eng, n)
    worst_amp, worst_mu = 0.0, 0.0
    for mask in layer:
        ch_arr, amps = layer[mask]
        mu_eng = float(np.sum(np.abs(amps) ** 2))
        mu_brt = 0.0
        for row, a in zip(ch_arr, amps[:, 0]):
            key = (mask, tuple(int(x) for x in row))
            worst_amp = max(worst_amp, abs(brute.get(key, 0) - a))
            mu_brt += abs(brute.get(key, 0)) ** 2
        worst_mu = max(worst_mu, abs(mu_eng - mu_brt))
    chk.zero(f"A: per-sector past amplitudes match brute force exactly (n={n})", worst_amp, tol=1e-12)
    chk.zero(f"A: per-class mu_n(c) = ||u_c||^2 matches brute force (n={n})", worst_mu, tol=1e-12)

# ------------------------------------------------------------- C: phase rigidity
print("\n=== C. phase rigidity: intra-sector interference on/off ===")
ce = ClassicalEngine(BETA, GAMMA)
for n, expect_zero in ((3, True), (4, True), (5, False)):
    Lq, Lc = grow_to(eng, n), grow_to(ce, n)
    worst = 0.0
    for mask in Lq:
        worst = max(worst, np.abs(np.abs(Lq[mask][1][:, 0]) - np.abs(Lc[mask][1][:, 0])).max())
    print(f"  n={n}: max | |A_q[s]| - A_cl[s] | = {worst:.4e}")
    if expect_zero:
        chk.zero(f"C: phase rigidity exact at n={n} (no intra-sector interference)", worst, tol=1e-12)
    else:
        chk.greater("C: rigidity breaks at n=5 (genuine interference appears)", worst, 0.1)
        chk.near("C: onset magnitude at n=5", worst, 0.2522, tol=5e-3)

# ------------------------------------------------------------- B: the null at n=5, N=6
print("\n=== B. the null: n=5, horizon N=6 ===")
n, N = 5, 6
q_new, q_old = measures(eng, n, N)
c_new, _ = measures(ce, n, N)
M3, M3old, M2 = normalize(q_new), normalize(q_old), normalize(c_new)
M1 = {m: 1.0 / len(M3) for m in M3}
chk.zero("B: normalization exact", abs(sum(M3.values()) - 1.0), tol=1e-12)
chk.near("B: 63 poset classes at n=5", len(M3), 63, tol=0.5)

masks = sorted(M3)
sp_new = spearman([M2[m] for m in masks], [M3[m] for m in masks])
sp_oldnew = spearman([M3old[m] for m in masks], [M3[m] for m in masks])
r1, d1, h1 = weighted_stats(M1, n)
r2, d2, h2 = weighted_stats(M2, n)
r3, d3, h3 = weighted_stats(M3, n)
ro, do, ho = weighted_stats(M3old, n)
dev = max(abs(M3[m] - M2[m]) for m in masks)
ratios = {m: M3[m] / M2[m] for m in masks}
print(f"  M1: <r>={r1:.4f} <MM>={d1:.3f} <h>={h1:.3f}")
print(f"  M2: <r>={r2:.4f} <MM>={d2:.3f} <h>={h2:.3f}")
print(f"  M3: <r>={r3:.4f} <MM>={d3:.3f} <h>={h3:.3f}   Spearman(M2,M3)={sp_new:.4f}  maxdev={dev:.2e}")
print(f"  M3old (withdrawn): <r>={ro:.4f} <MM>={do:.3f} <h>={ho:.3f}   Spearman(old,new)={sp_oldnew:.4f}")

chk.near("B: <r> under M1 = 0.5460", r1, 0.5460, tol=5e-4)
chk.near("B: <r> under M2 (classical) = 0.3643", r2, 0.3643, tol=5e-4)
chk.near("B: <r> under M3 (quantum, correct) = 0.3634", r3, 0.3634, tol=5e-4)
chk.near("B: <MM> M2 vs M3 = 2.52 vs 2.53 (coincide)", d3 - d2, 0.003, tol=5e-3)
chk.near("B: <height> M2 vs M3 coincide", h3 - h2, -0.002, tol=5e-3)
chk.near("B: THE NULL -- Spearman(M2, M3) = 0.9997", sp_new, 0.9997, tol=2e-3)
chk.is_true("B: residual is small but nonzero (1e-4 < maxdev < 5e-3)", 1e-4 < dev < 5e-3, f"{dev:.2e}")
chk.less("B: fan (mask 30) enhancement ~1.007, NOT the withdrawn 135x", abs(ratios[30] - 1.0), 0.02)
chk.less("B: co-fan (mask 541200) enhancement ~1.007", abs(ratios[541200] - 1.0), 0.02)
chk.less("B: withdrawn and corrected quantum weights unrelated (|Spearman| < 0.1)", abs(sp_oldnew), 0.1)
chk.near("B: attribution -- withdrawn M3old <r> = 0.5412 reproduced", ro, 0.5412, tol=5e-4)

# ------------------------------------------------------------- D: n=4 horizon scan
print("\n=== D. n=4 horizon scan ===")
EXPECT_R3 = {4: 0.4117, 5: 0.3523, 6: 0.3079}
for N in (4, 5, 6):
    qn, _ = measures(eng, 4, N)
    cn, _ = measures(ce, 4, N)
    M3n, M2n = normalize(qn), normalize(cn)
    ms = sorted(M3n)
    sp = spearman([M2n[m] for m in ms], [M3n[m] for m in ms])
    r3n, _, _ = weighted_stats(M3n, 4)
    print(f"  N={N}: <r>_M3={r3n:.4f}  Spearman(M2,M3)={sp:.6f}")
    chk.greater(f"D: Spearman(M2, M3) at N={N} exceeds 0.9999", sp, 0.9999)
    chk.near(f"D: <r>_M3 at N={N}", r3n, EXPECT_R3[N], tol=1e-3)

# ------------------------------------------------------------- E: off-diagonals
print("\n=== E. off-diagonals: not decoherent, but phase-rigid ===")

def class_gram(engine, n, N):
    """G[c,c'] = <A u_c, A u_c'> : the decoherence matrix of the order partition."""
    base = grow_to(engine, n)
    ms = sorted(base)
    K = len(ms)
    layer = {}
    for j, mask in enumerate(ms):
        ch, amps = base[mask]
        wide = np.zeros((ch.shape[0], K), complex)
        wide[:, j] = amps[:, 0]
        layer[mask] = (ch.copy(), wide)
    for m in range(n, N):
        layer = engine.step(layer, m)
    G = np.zeros((K, K), complex)
    for (_, a) in layer.values():
        G += a.conj().T @ a
    return G

def coherences(G):
    d = np.sqrt(np.abs(np.diag(G)))
    C = np.abs(G) / np.outer(d, d)
    np.fill_diagonal(C, 0)
    return C

def norm_offdiag(G):
    """FULL normalized complex off-diagonal matrix (phases retained)."""
    d = np.sqrt(np.abs(np.diag(G)))
    D = G / np.outer(d, d)
    np.fill_diagonal(D, 0)
    return D

for n, N, coh_q, dev_qc in ((5, 5, 0.0, 0.0), (5, 6, 0.3121, 1.42e-2), (4, 6, 0.3583, 1.50e-2)):
    Gq, Gc = class_gram(eng, n, N), class_gram(ce, n, N)
    Cq, Cc = coherences(Gq), coherences(Gc)
    Dq, Dc = norm_offdiag(Gq), norm_offdiag(Gc)
    print(f"  n={n} N={N}: quantum max coherence {Cq.max():.4f}   "
          f"max |quantum-classical| complex {np.abs(Dq-Dc).max():.4e}   "
          f"max |Im D_q| {np.abs(Dq.imag).max():.2e}")
    if N == n:
        chk.zero(f"E: off-diagonals vanish identically at horizon N=n={n}", Cq.max(), tol=1e-12)
    else:
        chk.near(f"E: n={n} N={N} quantum max coherence (large: NOT decoherent)", Cq.max(), coh_q, tol=5e-3)
        # the honest phase-rigidity comparison is COMPLEX and entrywise
        # (external review, round 3: magnitudes alone do not establish it):
        chk.zero(f"E: n={n} N={N} quantum off-diagonals exactly real (max |Im|)",
                 np.abs(Dq.imag).max(), tol=1e-24)
        chk.is_true(f"E: n={n} N={N} phase-rigid off-diagonals, COMPLEX entrywise "
                    f"(1e-3 < max|D_q - D_c| < 5e-2)",
                    1e-3 < np.abs(Dq - Dc).max() < 5e-2, f"{np.abs(Dq-Dc).max():.2e}")
        chk.is_true(f"E: n={n} N={N} interference functionals 2ReD agree "
                    f"(< 5e-2 normalized)",
                    np.abs(2 * (Dq - Dc).real).max() < 5e-2,
                    f"{np.abs(2*(Dq-Dc).real).max():.2e}")

chk.finish()
