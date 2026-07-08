"""
qsgc_truncation.py -- verification artifact for the truncation-dependence
finding and the non-stationary effective-kernel computation of the companion note
"Consistent Quantum Sequential Growth". [paper: QSG Consistency; canonical,
self-checking]

Model: the decorated Rideout-Sorkin instance of dsg_rideout_sorkin.py
(links carry Z4 decorations, elements carry charge costs; beta=1.1, gamma=0.7).

CHECKS (all assertions; script fails loudly on any regression):
 A. Truncation dependence of naive endpoint matching: with the Kronecker-
    delta matching kernel imposed at stage N, the quantum-measure ratio of
    two FIXED stage-2 decorated histories (the chains with phi=1 and phi=2)
    drifts with N: 49.40 / 40.36 / 30.57 / 22.17 at N = 2/3/4/5. The family
    {D_N} is therefore NOT a single decoherence functional on the growth
    event algebra -- it fails the consistency (tower) condition, which is
    what the consistency equation of the companion note repairs.
 B. Graded effective kernel rho_2^(N) (interface-collected Gram matrix of
    the 5 stage-2 charge sectors): Hermitian and PSD at every N; converging
    in direction (Frobenius overlap of successive N increases toward 1);
    top-two eigenvalue ratio stays order unity (no rank-1 collapse through
    N=5) -- the two dominant directions include the J-paired charge sectors
    (1,1) <-> (3,3), the non-stationary analogue of the conjugate-pair mechanism
    verified exactly in qsgc_flow_fixed_points.py.
 C. Sector dynamic programming (interface sufficiency => amplitudes merge on
    canonical (causet, charges) sectors, no history enumeration): reproduces
    the enumeration kernel at N=3 exactly and extends to N=6 (sector counts
    41 / 493 / 8547 / 203675). The COVARIANT decorated RS instance forms a
    rank-2 dominant block: the top-two mass grows monotonically 0.556 ->
    0.645 -> 0.741 -> 0.832 over N=3..6 while the remaining eigenvalues
    decay, and rho_2^(N) is exactly J-symmetric at every stage. The ratio
    WITHIN the top-two block is pinned as a regression (1.6402 / 1.4956 /
    1.2735 at N=4..6) but is NOT monotone beyond: an offline N=7 run
    (6,422,017 sectors, ~90 min, not run in-suite) gives ratio 1.6399 with
    mass 0.9074 -- the within-block split OSCILLATES while the block mass
    keeps growing, the signature of truncated kernels rotating inside a
    conjugate-pair (clock) block with cross-phase (mu/conj(mu))^N, and
    inconsistent through N=7 with rank-one collapse (the second eigenvalue
    exceeds the decaying third by a factor 7.4).
"""
import io
import contextlib
import itertools
from collections import defaultdict
import numpy as np
from z4core import Checks

chk = Checks("qsgc_truncation: N-drift of naive matching; non-stationary effective kernel")

# import the decorated RS model (its own checks run on import; suppress chatter)
with contextlib.redirect_stdout(io.StringIO()):
    from dsg_rideout_sorkin import ideals, maxelts, grow, sig, c_fac, all_histories

def completions(n_from, N, rel, links, ch, W):
    hist = [(rel, links, ch, W)]
    for n in range(n_from, N):
        new = []
        for r, l, c, w0 in hist:
            for P in ideals(n, r):
                M = maxelts(P, r)
                for combo in itertools.product(range(4), repeat=len(M)):
                    r2, l2, c2, w = grow(n, r, l, c, P, dict(zip(M, combo)))
                    new.append((r2, l2, c2, w0 * w))
        hist = new
    return hist

def vec(n_from, N, rel, links, ch, W):
    """future-collected cylinder vector: final interface -> summed weight."""
    v = defaultdict(complex)
    for r, l, c, w in completions(n_from, N, rel, links, ch, W):
        v[sig(N, r, c)] += w
    return v

def inner(v1, v2):
    return sum(np.conj(v1[k]) * v2[k] for k in set(v1) | set(v2))

# ============================ CHECK A ============================
print("=== A. naive endpoint matching is truncation-dependent (fixed stage-2 events) ===")
seed = (frozenset(), {}, (0,), c_fac(0) + 0j)
h_a = grow(1, seed[0], seed[1], seed[2], frozenset({0}), {0: 1})   # 2-chain, phi=1
h_b = grow(1, seed[0], seed[1], seed[2], frozenset({0}), {0: 2})   # 2-chain, phi=2
A = (h_a[0], h_a[1], h_a[2], seed[3] * h_a[3])
B = (h_b[0], h_b[1], h_b[2], seed[3] * h_b[3])
ratios = []
for N in (2, 3, 4, 5):
    vA, vB = vec(2, N, *A), vec(2, N, *B)
    ratios.append((inner(vA, vA) / inner(vB, vB)).real)
print("  mu(A)/mu(B) at N=2..5:", " / ".join(f"{r:.2f}" for r in ratios))
EXPECT = [49.40, 40.36, 30.57, 22.17]
chk.is_true("drift reproduces manuscript values (49.40/40.36/30.57/22.17)",
            all(abs(r - e) < 0.01 for r, e in zip(ratios, EXPECT)),
            "/".join(f"{r:.2f}" for r in ratios))
chk.greater("relative drift across N exceeds 50% (inconsistency is gross, not marginal)",
            (max(ratios) - min(ratios)) / min(ratios), 0.5)

# ============================ CHECK B ============================
print("\n=== B. non-stationary effective kernel rho_2^(N): PSD, converging, not rank-1 ===")
with contextlib.redirect_stdout(io.StringIO()):
    H2 = all_histories(2)
reps = {}
for r, l, c, W in H2:
    reps.setdefault(sig(2, r, c), (r, l, c))
S2 = sorted(reps)
chk.near("five stage-2 charge sectors", len(S2), 5, tol=0.5)
prev, overlaps, top2, psd_min, rho_enum3 = None, [], [], [], None
for N in (3, 4, 5):
    vs = [vec(2, N, reps[s][0], reps[s][1], reps[s][2], 1 + 0j) for s in S2]
    rho = np.array([[inner(vs[i], vs[j]) for j in range(5)] for i in range(5)])
    chk.zero(f"rho_2^({N}) Hermitian", np.abs(rho - rho.conj().T).max(), tol=1e-9)
    rho = rho / np.trace(rho).real
    if N == 3: rho_enum3 = rho.copy()
    ev = np.linalg.eigvalsh(rho)[::-1]
    psd_min.append(ev[-1]); top2.append(ev[0] / ev[1])
    if prev is not None:
        overlaps.append(abs(np.vdot(prev, rho)) / (np.linalg.norm(prev) * np.linalg.norm(rho)))
    prev = rho
print(f"  Frobenius overlaps N=3->4, 4->5: {overlaps[0]:.6f}, {overlaps[1]:.6f}")
print(f"  top-2 eigenvalue ratios at N=3,4,5: " + ", ".join(f"{t:.3f}" for t in top2))
chk.greater("kernel PSD at every N", min(psd_min), -1e-10)
chk.greater("directional convergence (overlap N=4->5 > N=3->4)", overlaps[1] - overlaps[0], 0.0)
chk.greater("overlap N=4->5 exceeds 0.98", overlaps[1], 0.98)
chk.less("no rank-1 collapse through N=5 (top-2 ratio stays below 2)", max(top2), 2.0)

# J-pairing of the sectors (the non-stationary degeneracy mechanism)
def negch(s):
    return (s[0], tuple((-q) % 4 for q in s[1]))
paired = sum(1 for s in S2 if negch(s) in S2 and negch(s) != s)
print(f"  J-paired (non-self-paired) stage-2 sectors: {paired} of {len(S2)}")
chk.near("exactly one J-conjugate sector pair at stage 2 ((1,1)<->(3,3))", paired, 2, tol=0.5)

# ============================ CHECK C ============================
print("\n=== C. sector DP to N=6: the emerging clock of the covariant instance ===")

def canon_int(n, rel, ch):
    """canonical integer key for (poset, charges): invariant refinement +
    brute force within residual classes (complete, since any isomorphism
    preserves the iterated invariants)."""
    dn = [frozenset(i for i in range(n) if (i, j) in rel) for j in range(n)]
    up = [frozenset(j for j in range(n) if (i, j) in rel) for i in range(n)]
    inv = [(ch[x], len(dn[x]), len(up[x])) for x in range(n)]
    for _ in range(3):
        inv = [(inv[x], tuple(sorted(inv[y] for y in dn[x])),
                tuple(sorted(inv[y] for y in up[x]))) for x in range(n)]
    cls = defaultdict(list)
    for x in range(n): cls[inv[x]].append(x)
    groups = [cls[k] for k in sorted(cls)]
    best = None
    for parts in itertools.product(*(itertools.permutations(g) for g in groups)):
        perm = [0] * n
        pos = 0
        for g, p in zip(groups, parts):
            for old in p:
                perm[old] = pos; pos += 1
        m = 0
        for (i, j) in rel:
            m |= 1 << (perm[i] * n + perm[j])
        for old in range(n):
            m |= ch[old] << (n * n + 2 * perm[old])
        if best is None or m < best: best = m
    return best

from dsg_rideout_sorkin import a_fac as _a, c_fac as _c

def dp_transitions(n, rel, ch):
    for P in ideals(n, rel):
        M = maxelts(P, rel)
        rel_base = frozenset(set(rel) | {(x, n) for x in P})
        for combo in itertools.product(range(4), repeat=len(M)):
            ch2 = list(ch) + [0]
            w = 1 + 0j
            for m, phi in zip(M, combo):
                w *= _a(phi) * _c((ch[m] + phi) % 4) / _c(ch[m])
                ch2[m] = (ch2[m] + phi) % 4
                ch2[n] = (ch2[n] + phi) % 4
            w *= _c(ch2[n])
            yield rel_base, tuple(ch2), w

# seed the DP with the 5 stage-2 sector representatives, in the S2 order
dp = {}
for si, s in enumerate(S2):
    r, l, c = reps[s]
    k = canon_int(2, r, c)
    if k not in dp: dp[k] = [(r, c), np.zeros(5, complex)]
    dp[k][1][si] += 1.0

counts, ratios, mass, rho_dp3 = [], [], [], None
for n in range(2, 6):
    new = {}
    for k, ((r, c), amp) in dp.items():
        for r2, c2, w in dp_transitions(n, r, c):
            k2 = canon_int(n + 1, r2, c2)
            ent = new.get(k2)
            if ent is None: new[k2] = [(r2, c2), amp * w]
            else: ent[1] = ent[1] + amp * w
    dp = new
    A = np.array([v[1] for v in dp.values()])
    rho = A.conj().T @ A
    rho = rho / np.trace(rho).real
    ev = np.linalg.eigvalsh((rho + rho.conj().T) / 2)[::-1]
    counts.append(len(dp)); ratios.append(ev[0] / ev[1]); mass.append(ev[0] + ev[1])
    ev_last = ev
    if n == 2: rho_dp3 = rho
    print(f"  N={n+1}: sectors={len(dp)}  top2 ratio={ev[0]/ev[1]:.4f}  top2 mass={ev[0]+ev[1]:.4f}")
    # J-symmetry of the kernel: J swaps the (1,1) and (3,3) sectors
    Pj = np.eye(5)[[S2.index(negch(s)) for s in S2]]
    chk.zero(f"rho_2^({n+1}) is J-symmetric", np.abs(rho.conj() - Pj @ rho @ Pj.T).max(), tol=1e-9)
chk.is_true("DP sector counts 41/493/8547/203675", counts == [41, 493, 8547, 203675], str(counts))
chk.zero("DP kernel at N=3 matches enumeration kernel", np.abs(rho_dp3 - rho_enum3).max(), tol=1e-9)
EXPECT_R = [1.6158, 1.6402, 1.4956, 1.2735]
chk.is_true("top-2 ratio regression pins (oscillates; see docstring for N=7)",
            all(abs(r - e) < 5e-4 for r, e in zip(ratios, EXPECT_R)),
            "/".join(f"{r:.4f}" for r in ratios))
chk.is_true("top-2 mass strictly increasing (rank-2 dominance forming)",
            mass[0] < mass[1] < mass[2] < mass[3], "/".join(f"{m:.3f}" for m in mass))
chk.greater("second eigenvalue stays far above the decaying tail at N=6 (no rank-1 collapse)",
            ev_last[1] / ev_last[2], 3.0,
            detail=f"ev2/ev3 = {ev_last[1]/ev_last[2]:.2f} (7.4 at N=7 offline)")

chk.finish()
