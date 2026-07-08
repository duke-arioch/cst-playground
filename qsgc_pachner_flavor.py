"""
qsgc_pachner_flavor.py -- verification artifact for the simplicial (disk
boundary-growth) flavor test and the CHARACTER-SUPERSELECTION no-go
("Non-abelian Flavor in Quantum Sequential Growth").
[paper: QSG Flavor; canonical, self-checking]

Model: grow a triangulated disk along its boundary. Interface = boundary
cycle of Klein-decorated edges (length 3..LMAX; frontier locality D4 makes
the state space FINITE, so asymptotic dominance is an EXACT spectral
statement -- no truncation windows). Moves, each creating one triangle:
  PITCH at edge e (L -> L+1): new boundary edges (p1,p2),
        weight f_p(e ^ p1 ^ p2) [* link factors * chiral factor];
  CAP at adjacent (e,e') (L -> L-1): new edge p, weight t_c * f_c(e^e'^p).
Every move reads existing decorations: no flavor-blind channel exists.
Covariance: history weight = product of face factors of the final decorated
triangulation. Physical sector = dihedral(position)-invariant subspace; the
quotient compression B^T T B is the exact necklace transfer (orbit totals
evolve autonomously).

CHECKS (all assertions; script fails loudly on any regression):
 A. Character superselection (pure-holonomy models): in the per-edge Klein-
    Fourier basis the face factor is DIAGONAL -- pitch duplicates an edge's
    dual character (amplitude f_hat(kappa)), cap fuses equal adjacent ones
    and annihilates unequal ones. The cyclic word of characters is
    conserved. Verified: the Fourier-conjugated transfer has zero matrix
    elements between states of different character word.
 B. The no-go it implies: S3 permutes the character blocks, so every
    eigenvalue of a nontrivial block has an S3-orbit whose symmetrization
    sits at the SAME modulus in the trivial isotypic: r_std <= r_triv for
    every pure-holonomy model, with equality exactly in the flavor-
    CONDENSATE (spontaneously broken) phase. Verified: positive weights
    give r_std/r_triv = 0.64 (Perron); signed weights reach the ceiling
    1.0 EXACTLY, and the leading eigenvalue there is (quasi-)threefold
    degenerate with a flavor-polarized eigenvector -- a flavor ferromagnet
    (three classical vacua), not a protected qubit.
 C. Mixed reads break the superselection: adding per-new-edge link factors
    l = (1,m,m,m) produces character-word-changing matrix elements, and
    the isotypic ratio detaches from the ceiling (0.983 at the best grid
    point, LMAX=6 offline scan; no exact ties). The refined design rule:
    flavor dominance requires reads that MIX dual characters -- holonomy
    purity is as obstructive as flavor blindness.
 D. STRICT EXACT dominance of the coherent flavor qubit. With mixed reads
    and SEPARATE pitch/cap link couplings, at (bp,bc,mp,mc,tc) =
    (-0.294,-1.678,-1.612,-0.275,0.425), d=0 (achiral, full S3):
    r_std / r_triv = 1.2102 at LMAX=5 (in-suite, exact spectra) -- the
    S3-coherent doublet is the strictly dominant sector of a covariant,
    frontier-local, simplicial growth model, as an EXACT asymptotic
    statement (finite interface space; no truncation window). The
    std-block leading eigenvalue has exact multiplicity 2 (coherent, not
    condensate: the trivial partner sits strictly BELOW). A chiral
    variant also achieves strict dominance of the realness-protected Z3
    pair (1.0196 at LMAX=5 / 1.0116 at LMAX=6, offline).
 E. The L_max trend, exact at 5/6/7 via orbit-quotient compression (the
    dihedral-invariant sector is computed on necklace orbits; lumping is
    exact by equivariance, validated against the full space at LMAX=5).
    Two-sided result: at the LMAX=5-optimized knobs of check D the exact
    margins run 1.2102 / 1.0438 / 0.9602 over LMAX=5/6/7 -- the trivial
    mode retakes the global lead at 7, so FIXED couplings give a
    dominance WINDOW in the frontier bound (third instance of the
    windows-not-limits phenomenology). But the dominant-flavor PHASE
    REGION persists: re-optimized couplings (-0.6174,-2.9718,-1.837,
    -0.125,0.425) in the same achiral fully-S3 family are strictly
    dominant at ALL THREE bounds (1.1158 / 1.0907 / 1.1161), sign irrep
    subdominant, with the same 8-dim (+-)x(clock pair)x(qubit doublet)
    peripheral structure at every bound (clock 0.13-0.16 rad/step). The
    open continuum question is the L_max -> infinity limit of the phase
    region, not of a single margin.
"""
import itertools
import numpy as np
from z4core import Checks

chk = Checks("qsgc_pachner_flavor: disk growth, character superselection, mixed reads")

LMAX = 5
STATES = []
for L in range(3, LMAX + 1):
    STATES += [s for s in itertools.product(range(4), repeat=L)]
IDX = {s: i for i, s in enumerate(STATES)}
D = len(STATES)
print(f"boundary states (labeled, L=3..{LMAX}): {D}")

def build(bp, bc, m, tc):
    fp = lambda h: 1.0 if h == 0 else bp
    fc = lambda h: 1.0 if h == 0 else bc
    lk = lambda v: 1.0 if v == 0 else m
    T = np.zeros((D, D))
    for s in STATES:
        L = len(s); col = IDX[s]
        if L < LMAX:
            for i in range(L):
                e = s[i]
                for p1 in range(4):
                    for p2 in range(4):
                        T[IDX[s[:i] + (p1, p2) + s[i+1:]], col] += fp(e ^ p1 ^ p2) * lk(p1) * lk(p2)
        if L > 3:
            for i in range(L):
                e, e2 = s[i], s[(i + 1) % L]
                for p in range(4):
                    t = s[:i] + (p,) + s[i+2:] if i + 1 < L else (p,) + s[1:L-1]
                    T[IDX[t], col] += tc * fc(e ^ e2 ^ p) * lk(p)
    return T

# ============================ CHECK A ============================
print("\n=== A. character superselection in the Fourier basis ===")
# Klein characters: chi_k(v) = (-1)^{<k,v>} with bits; table chi[k][v]
CHI = np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]]) / 2.0
F = np.zeros((D, D))
for s in STATES:
    L = len(s)
    # Fourier per edge: |kappa-string> = sum_s prod chi
    # build F columns lazily below instead (memory-light): F[t_idx, k_idx]
F = None
# build the Fourier-conjugated transfer block test directly:
# for a character string kappa, the lifted vector v_kappa(s) = prod_i chi[kappa_i][s_i]
def kvec(kappa):
    v = np.zeros(D)
    for s in STATES:
        if len(s) != len(kappa): continue
        w = 1.0
        for k, x in zip(kappa, s):
            w *= CHI[k][x]
        v[IDX[s]] = w
    return v

def reduced_word(kappa):
    """cyclic word of characters with equal-adjacent runs collapsed."""
    L = len(kappa)
    out = [kappa[0]]
    for x in kappa[1:]:
        if x != out[-1]: out.append(x)
    if len(out) > 1 and out[-1] == out[0]: out.pop()
    # canonical rotation
    outs = [tuple(out[r:] + out[:r]) for r in range(len(out))]
    return min(outs)

T0 = build(-0.9, -0.5, 1.0, 1.0)                       # pure holonomy (m=1: link factor off)
rng = np.random.default_rng(11)
worst = 0.0
for _ in range(20):
    L = int(rng.integers(3, LMAX + 1))
    kappa = tuple(int(x) for x in rng.integers(0, 4, size=L))
    img = T0 @ kvec(kappa)
    # decompose the image over character strings; verify support only on same reduced word
    bad = 0.0
    for Lp in range(max(3, L - 1), min(LMAX, L + 1) + 1):
        for kp in itertools.product(range(4), repeat=Lp):
            amp = img @ kvec(kp) / 2 ** Lp * 4  # normalization heuristic; only zero-testing
            if abs(amp) > 1e-9 and reduced_word(kp) != reduced_word(kappa):
                bad = max(bad, abs(amp))
    worst = max(worst, bad)
print(f"  max amplitude violating character-word conservation: {worst:.2e}")
chk.zero("pure-holonomy transfer conserves the character word", worst, tol=1e-8)

# ============================ CHECK B ============================
print("\n=== B. the ceiling r_std <= r_triv, and the condensate at the ceiling ===")
Pd = np.zeros((D, D))
for s in STATES:
    L = len(s)
    orbit = []
    for r in range(L):
        rot = s[r:] + s[:r]
        orbit.append(rot); orbit.append(rot[::-1])
    for t in orbit:
        Pd[IDX[t], IDX[s]] += 1.0 / len(orbit)
w, V = np.linalg.eigh((Pd + Pd.T) / 2)
B = V[:, w > 0.5]
def value_perm_op(q):
    p = {0: 0, 1: q[0], 2: q[1], 3: q[2]}
    P = np.zeros((D, D))
    for s in STATES:
        P[IDX[tuple(p[x] for x in s)], IDX[s]] = 1
    return P
S3OPS = [value_perm_op(q) for q in itertools.permutations([1, 2, 3])]
Ptriv = sum(S3OPS) / 6.0
Pt = B.T @ Ptriv @ B
wt, Vt = np.linalg.eigh((Pt + Pt.T) / 2)
Bt, Bs = Vt[:, wt > 0.5], Vt[:, wt <= 0.5]

def radii(T):
    Tq = B.T @ T @ B
    rt = max(np.abs(np.linalg.eigvals(Bt.T @ Tq @ Bt)))
    rs = max(np.abs(np.linalg.eigvals(Bs.T @ Tq @ Bs)))
    return rt, rs

chk.zero("transfer commutes with the S3 value action",
         max(np.abs(T0 @ P - P @ T0).max() for P in S3OPS))
rt_pos, rs_pos = radii(build(0.5, 0.5, 1.0, 1.0))
print(f"  positive weights: r_std/r_triv = {rs_pos/rt_pos:.4f} (Perron)")
chk.less("positive weights: strict Perron gap", rs_pos / rt_pos, 0.999)
chk.near("Perron ratio pins to 0.6403", rs_pos / rt_pos, 0.6403, tol=1e-3)
ceiling = 0.0
for (bp, bc, tc) in [(-0.9, -0.5, 1.0), (-0.9, -0.9, 0.3), (-0.5, -0.9, -1.0), (0.5, -0.9, 1.0)]:
    rt, rs = radii(build(bp, bc, 1.0, tc))
    if rt > 1e-12: ceiling = max(ceiling, rs / rt)
print(f"  max r_std/r_triv over signed pure-holonomy points: {ceiling:.9f}")
chk.less("no-go: ratio never exceeds 1 (pure holonomy)", ceiling, 1.0 + 1e-9)
chk.greater("ceiling attained (condensate phase reaches the tie)", ceiling, 1.0 - 1e-6)
# condensate structure: leading eigenvalue of the full T is (quasi-)threefold
evF = np.linalg.eigvals(build(-0.9, -0.5, 1.0, 1.0))
evF = evF[np.argsort(-np.abs(evF))]
trip = abs(abs(evF[0]) - abs(evF[4])) / abs(evF[0])    # 3 x (+lam) and 3 x (-lam) interleave
print(f"  leading multiplet: {np.round(np.abs(evF[:6]), 4)} (sixfold +/- structure)")
chk.zero("flavor condensate: leading modulus is (quasi-)sixfold (+/- x 3-orbit)", trip, tol=1e-6)

# ============================ CHECK C ============================
print("\n=== C. link factors break the superselection ===")
Tm = build(-0.9, -0.5, -0.5, 1.0)                      # m = -0.5: mixed reads
kappa0 = (0, 0, 1, 1)                                  # has equal-adjacent pairs
img = Tm @ kvec(kappa0)
mixed = 0.0
for Lp in (3, 5):                                      # cap and pitch targets
    for kp in itertools.product(range(4), repeat=Lp):
        if reduced_word(kp) != reduced_word(kappa0):
            mixed = max(mixed, abs(img @ kvec(kp)))
print(f"  max word-changing amplitude with link factors: {mixed:.3f}")
chk.greater("mixed reads produce word-changing transitions", mixed, 0.01)
rt_m, rs_m = radii(Tm)
print(f"  isotypic ratio with mixed reads: {rs_m/rt_m:.4f} (detached from the ceiling)")
chk.is_true("ratio detaches from the exact tie (no condensate lock)",
            abs(rs_m / rt_m - 1.0) > 1e-6, f"{rs_m/rt_m:.6f}")

# ============================ CHECK D ============================
print("\n=== D. strict exact dominance of the coherent flavor qubit ===")

def build_split(bp, bc, mp, mc, tc):
    fp = lambda h: 1.0 if h == 0 else bp
    fc = lambda h: 1.0 if h == 0 else bc
    lp = lambda v: 1.0 if v == 0 else mp
    lc = lambda v: 1.0 if v == 0 else mc
    T = np.zeros((D, D))
    for s in STATES:
        L = len(s); col = IDX[s]
        if L < LMAX:
            for i in range(L):
                e = s[i]
                for p1 in range(4):
                    for p2 in range(4):
                        T[IDX[s[:i] + (p1, p2) + s[i+1:]], col] += fp(e ^ p1 ^ p2) * lp(p1) * lp(p2)
        if L > 3:
            for i in range(L):
                e, e2 = s[i], s[(i + 1) % L]
                for p in range(4):
                    t = s[:i] + (p,) + s[i+2:] if i + 1 < L else (p,) + s[1:L-1]
                    T[IDX[t], col] += tc * fc(e ^ e2 ^ p) * lc(p)
    return T

Tw = build_split(-0.294, -1.678, -1.612, -0.275, 0.425)
chk.zero("winner ensemble commutes with the full S3 value action",
         max(np.abs(Tw @ P - P @ Tw).max() for P in S3OPS))
# proper three-way isotypic split: trivial / sign / standard
SGN = {(1, 2, 3): 1, (2, 3, 1): 1, (3, 1, 2): 1, (2, 1, 3): -1, (1, 3, 2): -1, (3, 2, 1): -1}
PERMD = {q: value_perm_op(q) for q in itertools.permutations([1, 2, 3])}
Psign = sum(SGN[q] * PERMD[q] for q in PERMD) / 6.0
Pstd = np.eye(D) - Ptriv - Psign
Tq = B.T @ Tw @ B

def blockspec(Pfull):
    Pq = B.T @ Pfull @ B
    wp, Vp = np.linalg.eigh((Pq + Pq.T) / 2)
    Bp = Vp[:, wp > 0.5]
    ev = np.linalg.eigvals(Bp.T @ Tq @ Bp)
    return ev[np.argsort(-np.abs(ev))]

evT = blockspec(Ptriv); evG = blockspec(Psign); evS = blockspec(Pstd)
ratio = abs(evS[0]) / abs(evT[0])
print(f"  r_triv = {abs(evT[0]):.4f}, r_sign = {abs(evG[0]):.4f}, r_std = {abs(evS[0]):.4f}"
      f"  -> std/triv = {ratio:.4f}, sign/triv = {abs(evG[0])/abs(evT[0]):.4f}")
chk.greater("STANDARD irrep strictly dominant (exact asymptotics, LMAX=5)", ratio, 1.15)
chk.near("dominance ratio pins to 1.2102", ratio, 1.2102, tol=1e-3)
chk.less("sign irrep subdominant (dominance is the coherent qubit, not flavor parity)",
         abs(evG[0]) / abs(evT[0]), 1.0)
# peripheral structure: 4 distinct values {+-a +- bi}, each multiplicity 2
top = [m for m in evS if abs(abs(m) - abs(evS[0])) < 1e-9 * abs(evS[0])]
vals = []
for m in top:
    for i, (v, c) in enumerate(vals):
        if abs(m - v) < 1e-9 * abs(v):
            vals[i] = (v, c + 1); break
    else:
        vals.append((m, 1))
print(f"  peripheral: {len(top)} eigenvalues, {len(vals)} distinct, multiplicities {[c for _, c in vals]}")
chk.near("peripheral set is 8 = (+-) x (clock pair) x (qubit doublet)", len(top), 8, tol=0.5)
chk.is_true("each peripheral value has EXACT multiplicity 2 (coherent qubit factor)",
            all(c == 2 for _, c in vals), str([c for _, c in vals]))
chk.greater("clock factor: peripheral values genuinely complex (emergent phase)",
            abs(evS[0].imag) / abs(evS[0]), 0.1)
evAll = np.linalg.eigvals(Tq)
chk.zero("the clock-qubit block is the GLOBAL leading sector of the covariant transfer",
         (max(np.abs(evAll)) - abs(evS[0])) / abs(evS[0]), tol=1e-9)
print(f"  emergent clock frequency: {abs(np.angle(evS[0])):.4f} rad per growth step")

# ============================ CHECK E ============================
print("\n=== E. the L_max trend: exact orbit-quotient spectra at L_max = 5, 6, 7 ===")
# T commutes with the per-length dihedral action, so its restriction to the
# physical (dihedral-invariant) sector equals the orbit-quotient matrix
# M[o',o] = sum of amplitudes from one representative of orbit o into all
# states of orbit o' (lumping is exact by equivariance; M is T restricted to
# the invariant subspace in the orbit-average basis). This makes LMAX=6,7
# exact in-suite: the graded necklace space has 21824 states at LMAX=7 but
# only 1941 orbits.

def necklace_canon(s):
    best = None
    for r in range(len(s)):
        rot = s[r:] + s[:r]
        for c in (rot, rot[::-1]):
            if best is None or c < best:
                best = c
    return best

def orbit_isotypic(lmax, bp, bc, mp, mc, tc):
    """(r_triv, r_sign, std spectrum sorted by modulus) on the orbit quotient."""
    fp = lambda h: 1.0 if h == 0 else bp
    fcp = lambda h: 1.0 if h == 0 else bc
    lpp = lambda v: 1.0 if v == 0 else mp
    lcp = lambda v: 1.0 if v == 0 else mc
    reps = []
    for L in range(3, lmax + 1):
        seen = set()
        for s in itertools.product(range(4), repeat=L):
            c = necklace_canon(s)
            if c not in seen:
                seen.add(c); reps.append(c)
    Oi = {s: i for i, s in enumerate(reps)}
    n = len(reps)
    M = np.zeros((n, n))
    for s in reps:
        L = len(s); col = Oi[s]
        if L < lmax:
            for i in range(L):
                e = s[i]
                for p1 in range(4):
                    for p2 in range(4):
                        M[Oi[necklace_canon(s[:i] + (p1, p2) + s[i+1:])], col] += \
                            fp(e ^ p1 ^ p2) * lpp(p1) * lpp(p2)
        if L > 3:
            for i in range(L):
                e, e2 = s[i], s[(i + 1) % L]
                for p in range(4):
                    t = s[:i] + (p,) + s[i+2:] if i + 1 < L else (p,) + s[1:L-1]
                    M[Oi[necklace_canon(t)], col] += tc * fcp(e ^ e2 ^ p) * lcp(p)
    def pmo(q):
        d = {0: 0, 1: q[0], 2: q[1], 3: q[2]}
        P = np.zeros((n, n))
        for s in reps:
            P[Oi[necklace_canon(tuple(d[x] for x in s))], Oi[s]] = 1
        return P
    PSo = {q: pmo(q) for q in itertools.permutations([1, 2, 3])}
    Pt = sum(PSo.values()) / 6.0
    Ps = sum(SGN[q] * PSo[q] for q in PSo) / 6.0
    Pq = np.eye(n) - Pt - Ps
    def spec(P):
        w, V = np.linalg.eigh((P + P.T) / 2)
        Bp = V[:, w > 0.5]
        ev = np.linalg.eigvals(Bp.T @ M @ Bp)
        return ev[np.argsort(-np.abs(ev))]
    return abs(spec(Pt)[0]), abs(spec(Ps)[0]), spec(Pq)

KNOB5 = (-0.294, -1.678, -1.612, -0.275, 0.425)   # check-D winner (optimized at LMAX=5)
rt5, rg5, evS5 = orbit_isotypic(5, *KNOB5)
chk.zero("orbit-quotient reproduces the full-space isotypic ratio at LMAX=5",
         abs(abs(evS5[0]) / rt5 - ratio), tol=1e-9)
trend = [abs(evS5[0]) / rt5]
for lmax in (6, 7):
    rt, rg, evS_ = orbit_isotypic(lmax, *KNOB5)
    trend.append(abs(evS_[0]) / rt)
print(f"  fixed knobs (LMAX=5-optimized): std/triv = "
      + " / ".join(f"{r:.4f}" for r in trend) + "  at LMAX=5/6/7")
chk.near("fixed-coupling margin at LMAX=6 pins to 1.0438", trend[1], 1.0438, tol=1e-3)
chk.near("fixed-coupling margin at LMAX=7 pins to 0.9602", trend[2], 0.9602, tol=1e-3)
chk.less("dominance at fixed couplings is a WINDOW: lost at LMAX=7", trend[2], 1.0)

KNOB7 = (-0.6174, -2.9718, -1.837, -0.125, 0.425)  # re-optimized at LMAX=7
trend7, signs7 = [], []
for lmax in (5, 6, 7):
    rt, rg, evS_ = orbit_isotypic(lmax, *KNOB7)
    trend7.append(abs(evS_[0]) / rt); signs7.append(rg / rt)
    if lmax == 7:
        top7 = [m for m in evS_ if abs(abs(m) - abs(evS_[0])) < 1e-9 * abs(evS_[0])]
        v7 = []
        for m in top7:
            for i, (v, c) in enumerate(v7):
                if abs(m - v) < 1e-8 * abs(v):
                    v7[i] = (v, c + 1); break
            else:
                v7.append((m, 1))
print(f"  re-optimized knobs: std/triv = "
      + " / ".join(f"{r:.4f}" for r in trend7) + "  at LMAX=5/6/7")
chk.is_true("phase region persists: re-optimized point dominant at ALL of LMAX=5,6,7",
            all(r > 1.05 for r in trend7), "/".join(f"{r:.4f}" for r in trend7))
chk.near("re-optimized margin at LMAX=7 pins to 1.1161", trend7[2], 1.1161, tol=1e-3)
chk.is_true("sign irrep subdominant at every bound (dominance stays the coherent qubit)",
            all(s < 1.0 for s in signs7), "/".join(f"{s:.4f}" for s in signs7))
chk.near("clock-qubit peripheral structure persists at LMAX=7 (8 eigenvalues)",
         len(top7), 8, tol=0.5)
chk.is_true("each LMAX=7 peripheral value has exact multiplicity 2 (qubit factor)",
            all(c == 2 for _, c in v7), str([c for _, c in v7]))
chk.greater("LMAX=7 peripheral values genuinely complex (clock persists)",
            max(abs(m.imag) for m in top7) / abs(evS_[0]), 0.05)

chk.finish()
