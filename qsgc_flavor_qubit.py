"""
qsgc_flavor_qubit.py -- verification artifact for the candidate conserved
structure: non-abelian FLAVOR ("Non-abelian Flavor in Quantum Sequential
Growth", companion to the QSG Consistency paper).
[paper: QSG Flavor; canonical, self-checking]

The conservation-law theorem says coherent (qubit-like) sectors require
eigenvalue MULTIPLICITY, which requires a symmetry of the decoration VALUES
with irreps of dimension >= 2 (frontier-layout symmetries are gauge and get
quotiented; internal symmetries -- symmetries of the decoration VALUES --
are physical). Aut(Z4) = Z2, which is why Z4
decorations max out at superselected clock pairs. The minimal abelian
carrier of a non-abelian internal symmetry is the Klein group Z2xZ2, with
Aut = S3: three indistinguishable charge flavors. S3 has a 2-dim irrep,
so S3-invariant weights force exactly protected doublets.

CHECKS (all assertions; script fails loudly on any regression):
 A. Klein slab, S3-invariant positive weights: T commutes with the S3 value
    rep exactly; an exact multiplicity-2 eigenvalue exists whose eigenvector
    pair carries the STANDARD irrep (characters 2 / 0 / -1); the flow-
    equation fixed-point space at its lambda is 4-dimensional = the full
    2x2 matrix algebra, and the pure cross-term dyad is itself a fixed
    point -- COHERENT, unlike the superselected Z4 clock pair.
 B. Dominant coherent qubit: with signed weights (b=-0.9, c=-0.2, event
    signs (+,+,-,+); J-Hermiticity on Klein forces real but NOT positive
    weights, so Perron-Frobenius does not apply), the LEADING eigenvalue is
    the exact doublet, margin 21% over the rest, fixed-point space dim 4,
    and the emergent core isometry U is scalar: every qubit observable is
    conserved. A dominant, consistent, Bell-causal quantum bit.
 C. Covariant Klein-decorated Rideout-Sorkin growth (sector DP, N<=5
    in-suite; N=6 offline gives doublet 0.05822/0.05822 at 173263 sectors):
    the effective kernel commutes with S3 EXACTLY at every stage and its
    standard-isotypic doublet is EXACTLY degenerate at every N -- protected
    coherence with no asymptotics, unlike the Z4 clock. With the plain
    process's two positive knobs the doublet is subdominant (leading mode
    is S3-trivial by Perron-Frobenius; signed-knob N=4 scan reaches only
    0.61 x top): dominance needs richer read structure (per-pattern signs,
    as in check B; in the genuine program, Pachner face/star functionals).
 D. Clock x qubit composite (G = Z4 x Z2^2, internal symmetry J x S3): the
    tensor of the complex-leading Z4 ensemble with the dominant-qubit Klein
    ensemble has leading modulus block of size exactly 4 = conjugate clock
    pair x doublet, matching the product prediction to machine precision:
    the dominant consistent core is a qubit riding a clock.
 E. Matter dynamics from decoration coupling. Frozen-core theorem: on any
    stationary consistent core U = (+) scalars (check B verifies U scalar),
    so exactly consistent cores are dynamically frozen and qubit evolution
    must come from structure that breaks or couples the protection:
    (i) a flavor-only cost breaking S3 (flavor 3 heavier by delta) splits
    the doublet LINEARLY in delta with real (dissipative) character --
    relaxation, not precession (split/delta = 0.185);
    (ii) a unimodular clock-flavor coupling exp(i eta chi(L4) [gK=3]) in
    the full 256-state composite (which reproduces the eta=0 kron spectrum
    exactly) splits the qubit levels with a PHASE BEAT linear in eta --
    an energy splitting, 0.1665 eta rad per growth step at eta=0.05 --
    plus an accompanying dissipative split: the flavor qubit acquires an
    effective Hamiltonian (and a decoherence rate) by coupling to the
    clock; both vanish in the exact-symmetry limit. Energy = phase beat
    per unit of growth.
 F. Finite-stage covariant flavor dominance, and its obstruction. With two
    additional covariant reads -- a birth-flux factor u(XOR of the new
    element's down-link decorations) and a pairwise down-link factor, both
    immutable and intrinsic to the order -- the doublet takes the TOP of
    the covariant Klein-RS kernel at N=5 exactly (zero trivial component,
    margin 4% at (b,c,s,p)=(-0.3,-0.2,7,-1.5)). At N=6 the S3-trivial mode
    retakes the lead (margin 35%; offline). Diagnosis: flavor-BLIND
    branching -- gregarious transitions read no decorations and feed only
    the symmetric channel; suppressing them covariantly (per-degree factor
    t0) raises the N=5 margin to 19% and narrows the N=6 deficit to 14%
    without closing it (offline). The antiunitary (J/clock) protection
    rides the dominant channel; unitary (S3) protection competes with it.
    Conjectured requirement for asymptotic flavor dominance: growth whose
    every move reads decorations (frontier-driven/slab dynamics, where
    dominance holds with 21% margin -- check B; plausibly Pachner growth,
    where faces always read edge data). Tree growth with a gregarious
    channel appears structurally classical-dominant in flavor.
 G. High-quality dispersive coupling, and its obstruction. The cyclic-
    orientation coupling exp(i eta chi(L4) eps(k,k')) -- eps antisymmetric
    on cyclically ordered Klein pairs, breaking S3 -> Z3 -- couples the
    qubit to the clock with beat 0.6905 eta rad/step and induced
    decoherence only 0.130 eta: quality factor 5.3, a 26x improvement over
    the flavor-tag coupling of check E (quality 0.2). At eta=0 the exact
    doublet is restored (split 2e-16). EXACT decoherence-freeness is
    obstructed in this design space: J-Hermiticity forces phase couplings
    to be odd in the Z4 data, and no antiunitary in the J x S3 family can
    then pin the two Z3-sector moduli (the swap flips the coupling sign a
    second time, undoing the protection): the structure that creates the
    clock precludes perfectly clean coupling to it.
 H. ORIGINARY growth extends -- but does not secure -- covariant flavor
    dominance. Removing the gregarious channel (originary growth: every
    element above the seed, a recognized covariant class) at the optimized
    knobs (b,c,s,p) = (-0.15,-0.1,14.5,-1.5) flips the check-F outcome one
    stage deeper: the doublet takes the exact top of the covariant kernel
    at N=4,5,6 with growing margin +0.096 / +0.136 / +0.159 (vs -0.13 for
    full RS at N=6), zero trivial component, residual mode collapsing.
    The OFFLINE N=7 run (840,296 sectors, ~13 min) then restores the
    trivial mode (margin -0.222): the gregarious transition is A flavor-
    decoherence channel -- deleting it demonstrably deepens the dominance
    window -- but not the only one; undecorated (phi=0) attachments and
    the growing branching count remain flavor-blind, and tree growth
    retakes the asymptotic rate at these couplings. The essential test of
    the every-move-reads conjecture is therefore the Pachner instance,
    whose face amplitudes read edge data in every move.
"""
import itertools
from collections import defaultdict
import numpy as np
from z4core import face_amp, charge_cost, Checks

chk = Checks("qsgc_flavor_qubit: non-abelian flavor as the conserved structure")

SIG = list(itertools.product(range(4), repeat=2))
IDX = {s: i for i, s in enumerate(SIG)}
PATTERNS = [(1, 1), (1, 0), (0, 1), (1, 1)]
S3 = list(itertools.permutations([1, 2, 3]))

def build_klein(bface, ccost, signs):
    wf = lambda h: 1.0 if h == 0 else bface
    wc = lambda q: 1.0 if q == 0 else ccost
    T = np.zeros((16, 16))
    for (a, b) in SIG:
        for (c1, c2), s in zip(PATTERNS, signs):
            for g in range(4):
                L = (a if c1 else 0) ^ (b if c2 else 0) ^ g
                T[IDX[(b, g)], IDX[(a, b)]] += s * wf(L) * wc(b ^ g)
    return T

def perm_op(q):
    p = {0: 0, 1: q[0], 2: q[1], 3: q[2]}
    P = np.zeros((16, 16))
    for (a, b) in SIG:
        P[IDX[(p[a], p[b])], IDX[(a, b)]] = 1
    return P
S3OPS = {q: perm_op(q) for q in S3}

def coherence_package(T, which):
    """locate the exact doublet at position `which` by modulus rank;
    return (mu, dim_fix, char_id, char_tr, char_3c, cross_res, Uscalar_dev)."""
    ev, R = np.linalg.eig(T)
    o = np.argsort(-np.abs(ev)); ev, R = ev[o], R[:, o]
    i = which
    assert abs(ev[i] - ev[i + 1]) < 1e-9 * abs(ev[i]), "not a doublet here"
    mu = ev[i]; lam = abs(mu) ** 2
    Ssup = np.kron(T.conj().T, T.T)
    dim_fix = int(np.sum(np.abs(np.linalg.eigvals(Ssup) - lam) < 1e-8))
    V = R[:, [i, i + 1]]; Vp = np.linalg.pinv(V)
    c_id = np.trace(Vp @ S3OPS[(1, 2, 3)] @ V).real
    c_tr = np.trace(Vp @ S3OPS[(2, 1, 3)] @ V).real
    c_3c = np.trace(Vp @ S3OPS[(2, 3, 1)] @ V).real
    evL, L = np.linalg.eig(T.T)
    oL = np.argsort(-np.abs(evL))
    W = L[:, [oL[i], oL[i + 1]]]
    rho_x = np.outer(W[:, 0], W[:, 1].conj())
    cross = np.abs(T.conj().T @ rho_x @ T - lam * rho_x).max() / np.abs(rho_x).max()
    rho = W @ W.conj().T
    evr, Wv = np.linalg.eigh(rho); keep = evr > 1e-11
    sq = (Wv[:, keep] * np.sqrt(evr[keep])) @ Wv[:, keep].conj().T
    pinv = (Wv[:, keep] / np.sqrt(evr[keep])) @ Wv[:, keep].conj().T
    U = sq @ T @ pinv / np.sqrt(lam)
    Pc = Wv[:, keep] @ Wv[:, keep].conj().T
    udev = np.abs(U - (mu / abs(mu)) * Pc).max()
    return mu, lam, dim_fix, (c_id, c_tr, c_3c), cross, udev, ev

# ============================ CHECK A ============================
print("=== A. Klein slab: exactly protected coherent doublet (subleading) ===")
T = build_klein(np.exp(-0.4), np.exp(-0.5), (1, 1, -1, 1))
comm = max(np.abs(T @ P - P @ T).max() for P in S3OPS.values())
chk.zero("T commutes with the S3 value representation", comm)
mu, lam, dim_fix, chars, cross, udev, ev = coherence_package(T, 2)
print(f"  doublet at mu = {mu.real:.6f} (positions 3-4); fixed-space dim = {dim_fix}; "
      f"chars = {np.round(chars, 3)}; cross-dyad residual = {cross:.1e}")
chk.near("fixed-point space is the FULL 2x2 algebra (dim 4)", dim_fix, 4, tol=0.5)
chk.near("character at identity = 2", chars[0], 2.0, tol=1e-6)
chk.zero("character at transpositions = 0", chars[1], tol=1e-6)
chk.near("character at 3-cycles = -1 (standard irrep of S3)", chars[2], -1.0, tol=1e-6)
chk.zero("pure cross-term dyad is a fixed point (coherence)", cross, tol=1e-9)

# ============================ CHECK B ============================
print("\n=== B. dominant coherent qubit (signed weights beat Perron) ===")
Td = build_klein(-0.9, -0.2, (1, 1, -1, 1))
chk.zero("signed ensemble still S3-equivariant",
         max(np.abs(Td @ P - P @ Td).max() for P in S3OPS.values()))
mu, lam, dim_fix, chars, cross, udev, evd = coherence_package(Td, 0)
margin = (abs(evd[0]) - abs(evd[2])) / abs(evd[0])
print(f"  LEADING doublet mu = {mu.real:.6f}, margin = {margin:.3f}, "
      f"fixed-space dim = {dim_fix}, ||U - scalar|| = {udev:.1e}")
chk.zero("leading pair exactly degenerate", abs(evd[0] - evd[1]))
chk.greater("dominance margin exceeds 20%", margin, 0.20)
chk.near("fixed-point space at the TOP is dim 4 (dominant coherent qubit)", dim_fix, 4, tol=0.5)
chk.near("standard irrep at the top (char at 3-cycles = -1)", chars[2], -1.0, tol=1e-6)
chk.zero("emergent U is scalar on the core: ALL qubit observables conserved", udev, tol=1e-9)

# ============================ CHECK C ============================
print("\n=== C. covariant Klein-RS growth: exact protected doublet at every stage ===")

def ideals(n, rel):
    out = []
    for r in range(n + 1):
        for Sc in itertools.combinations(range(n), r):
            Sc = set(Sc)
            if all(not ((i, j) in rel and j in Sc and i not in Sc)
                   for i in range(n) for j in range(n)):
                out.append(frozenset(Sc))
    return out

def maxelts(S, rel):
    return [x for x in S if not any((x, y) in rel for y in S)]

def canon_int(n, rel, ch):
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
        perm = [0] * n; pos = 0
        for g, p in zip(groups, parts):
            for old in p: perm[old] = pos; pos += 1
        m = 0
        for (i, j) in rel: m |= 1 << (perm[i] * n + perm[j])
        for old in range(n): m |= ch[old] << (n * n + 2 * perm[old])
        if best is None or m < best: best = m
    return best

BK, CK = np.exp(-1.1 / 2), np.exp(-0.7)          # same couplings as the Z4 instance
af = lambda p: 1.0 if p == 0 else BK
cf = lambda q: 1.0 if q == 0 else CK

starts, seen = [], {}
for P in ideals(1, frozenset()):
    M = maxelts(P, frozenset())
    for combo in itertools.product(range(4), repeat=len(M)):
        rel2 = frozenset({(0, 1)} if P else set())
        ch2 = [0, 0]
        for m, phi in zip(M, combo):
            ch2[m] ^= phi; ch2[1] ^= phi
        k = canon_int(2, rel2, tuple(ch2))
        if k not in seen:
            seen[k] = len(starts); starts.append((rel2, tuple(ch2)))
chk.near("five stage-2 sectors (antichain + four decorated chains)", len(starts), 5, tol=0.5)

# S3 action on the 5 sectors
key2idx = {canon_int(2, r, c): i for i, (r, c) in enumerate(starts)}
def s3_sector(q):
    p = {0: 0, 1: q[0], 2: q[1], 3: q[2]}
    P = np.zeros((5, 5))
    for i, (r, c) in enumerate(starts):
        P[key2idx[canon_int(2, r, tuple(p[x] for x in c))], i] = 1
    return P
S3SEC = [s3_sector(q) for q in S3]

dp = {}
for si, (r, c) in enumerate(starts):
    k = canon_int(2, r, c)
    if k not in dp: dp[k] = [(r, c), np.zeros(5)]
    dp[k][1][si] += 1.0
splits, doubles = [], []
for n in range(2, 5):
    new = {}
    for k, ((r, c), amp) in dp.items():
        for P in ideals(n, r):
            M = maxelts(P, r)
            rel_base = frozenset(set(r) | {(x, n) for x in P})
            for combo in itertools.product(range(4), repeat=len(M)):
                ch2 = list(c) + [0]; w = 1.0
                for m, phi in zip(M, combo):
                    w *= af(phi) * cf(c[m] ^ phi) / cf(c[m])
                    ch2[m] ^= phi; ch2[n] ^= phi
                w *= cf(ch2[n])
                k2 = canon_int(n + 1, rel_base, tuple(ch2))
                ent = new.get(k2)
                if ent is None: new[k2] = [(rel_base, tuple(ch2)), amp * w]
                else: ent[1] = ent[1] + amp * w
    dp = new
    A = np.array([v[1] for v in dp.values()])
    rho = A.T @ A; rho = rho / np.trace(rho)
    comm = max(np.abs(rho @ P - P @ rho).max() for P in S3SEC)
    ev = np.linalg.eigvalsh(rho)[::-1]
    splits.append(abs(ev[2] - ev[3]))            # the standard-isotypic doublet
    doubles.append(ev[2])
    print(f"  N={n+1}: sectors={len(dp)}  eigs={np.round(ev, 5)}  [S3,rho]={comm:.1e}")
    chk.zero(f"rho_2^({n+1}) commutes with S3 exactly", comm, tol=1e-12)
chk.zero("standard-isotypic doublet EXACTLY degenerate at every N", max(splits), tol=1e-12)
chk.is_true("doublet subdominant at positive couplings (Perron)",
            all(d < 0.5 for d in doubles), f"doublet evals {np.round(doubles, 4)}")

# ============================ CHECK D ============================
print("\n=== D. clock x qubit: G = Z4 x Z2^2, dominant 4-dim core ===")
Jp = [IDX[((-a) % 4, (-b) % 4)] for (a, b) in SIG]
Sj = np.zeros((16, 16)); Sj[Jp, range(16)] = 1
PAT4 = [(1, 1), (1, 3), (3, 1), (1, 1)]
T4 = np.zeros((16, 16), complex)
for (a, b) in SIG:
    for (c1, c2), kind in zip(PAT4, (0, 0, 2, 1)):
        ph = (1j) ** kind
        for g in range(4):
            T4[IDX[(b, g)], IDX[(a, b)]] += ph * face_amp((c1 * a + c2 * b + g) % 4, 0.4) * charge_cost((b + g) % 4, 0.8)
T4 = T4 + Sj @ T4.conj() @ Sj
ev4 = np.linalg.eigvals(T4); ev4 = ev4[np.argsort(-np.abs(ev4))]
evt = np.linalg.eigvals(np.kron(T4, Td.astype(complex)))
evt = evt[np.argsort(-np.abs(evt))]
periph = np.array([m for m in evt if abs(abs(m) - abs(evt[0])) < 1e-8 * abs(evt[0])])
pred = np.array([ev4[0] * evd[0].real, ev4[1] * evd[0].real] * 2)
# multiset (Hausdorff) comparison -- lexicographic sort is jitter-sensitive
dev = max(np.abs(pred[:, None] - periph[None, :]).min(axis=1).max(),
          np.abs(periph[:, None] - pred[None, :]).min(axis=1).max())
print(f"  leading modulus block size = {len(periph)}; clock-pair x doublet prediction dev = {dev:.2e}")
chk.near("dominant core is 4-dimensional (clock pair x qubit doublet)", len(periph), 4, tol=0.5)
chk.zero("composite peripheral block = product prediction", dev, tol=1e-8)

# ============================ CHECK E ============================
print("\n=== E. matter dynamics from decoration coupling ===")
# (i) flavor-only cost breaking: dissipative splitting, linear in delta
def build_klein_broken(bface, ccost, signs, delta):
    wf = lambda h: 1.0 if h == 0 else bface
    def wc(q):
        if q == 0: return 1.0
        return ccost * (1 + delta) if q == 3 else ccost
    T = np.zeros((16, 16))
    for (a, b) in SIG:
        for (c1, c2), s in zip(PATTERNS, signs):
            for g in range(4):
                L = (a if c1 else 0) ^ (b if c2 else 0) ^ g
                T[IDX[(b, g)], IDX[(a, b)]] += s * wf(L) * wc(b ^ g)
    return T

rates = []
for delta in (0.02, 0.05):
    evb = np.linalg.eigvals(build_klein_broken(-0.9, -0.2, (1, 1, -1, 1), delta))
    evb = evb[np.argsort(-np.abs(evb))]
    rates.append(abs(evb[0] - evb[1]) / abs(evb[0]) / delta)
    chk.zero(f"cost-broken levels stay real at delta={delta} (dissipative splitting)",
             max(abs(evb[0].imag), abs(evb[1].imag)), tol=1e-9)
print(f"  dissipative split/delta: {np.round(rates, 4)}")
chk.near("dissipative splitting linear in delta (rate 0.185)", rates[1], 0.1851, tol=5e-3)
chk.near("linearity: rate at delta=0.02 matches delta=0.05", rates[0] / rates[1], 1.0, tol=2e-2)

# (ii) clock-flavor coupling: dispersive (phase) splitting -- an energy
Z = list(itertools.product(range(4), repeat=2))
SIGC = list(itertools.product(Z, repeat=2))
IDXC = {s: i for i, s in enumerate(SIGC)}
CHI = [0, 1, 0, -1]

def build_coupled(eta):
    wfK = lambda h: 1.0 if h == 0 else -0.9
    wcK = lambda q: 1.0 if q == 0 else -0.2
    Tc = np.zeros((256, 256), complex)
    for ((a4, aK), (b4, bKs)) in SIGC:
        for (c1, c2), kind in zip(PAT4, (0, 0, 2, 1)):
            ph = (1j) ** kind
            for (k1, k2), sK in zip(PATTERNS, (1, 1, -1, 1)):
                for (g4, gK) in Z:
                    L4 = (c1 * a4 + c2 * b4 + g4) % 4
                    LK = (aK if k1 else 0) ^ (bKs if k2 else 0) ^ gK
                    w4 = ph * face_amp(L4, 0.4) * charge_cost((b4 + g4) % 4, 0.8)
                    wK = sK * wfK(LK) * wcK(bKs ^ gK)
                    cpl = np.exp(1j * eta * CHI[L4] * (1 if gK == 3 else 0))
                    Tc[IDXC[((b4, bKs), (g4, gK))], IDXC[((a4, aK), (b4, bKs))]] += w4 * wK * cpl
    Jp2 = [IDXC[(((-a4) % 4, aK), ((-b4) % 4, bKs))] for ((a4, aK), (b4, bKs)) in SIGC]
    Sc = np.zeros((256, 256)); Sc[Jp2, range(256)] = 1
    return Tc + Sc @ Tc.conj() @ Sc

ev0 = np.linalg.eigvals(build_coupled(0.0))
ev0 = ev0[np.argsort(-np.abs(ev0))]
per0 = np.array([m for m in ev0 if abs(abs(m) - abs(ev0[0])) < 1e-8 * abs(ev0[0])])
dev0 = max(np.abs(pred[:, None] - per0[None, :]).min(axis=1).max(),
           np.abs(per0[:, None] - pred[None, :]).min(axis=1).max())
chk.zero("uncoupled composite reproduces the kron spectrum", dev0, tol=1e-8)
beats = []
for eta in (0.02, 0.05):
    evc = np.linalg.eigvals(build_coupled(eta))
    evc = evc[np.argsort(-np.abs(evc))]
    upl = sorted([m for m in evc[:4] if m.imag > 0], key=lambda z: -abs(z))
    beats.append(abs(np.angle(upl[0]) - np.angle(upl[1])))
print(f"  phase beat at eta=0.02, 0.05: {np.round(beats, 6)} rad/step")
chk.greater("clock-flavor coupling induces an ENERGY splitting (phase beat > 0)", beats[1], 1e-3)
chk.near("beat at eta=0.05 pins to 0.008325 rad/step", beats[1], 0.008325, tol=1e-4)
chk.near("beat approximately linear in eta", beats[0] / beats[1], 0.02 / 0.05, tol=0.05)

# ============================ CHECK F ============================
print("\n=== F. finite-stage covariant flavor dominance (N=5), richer reads ===")
BF, CC, SF, PF = -0.3, -0.2, 7.0, -1.5
af2 = lambda p: 1.0 if p == 0 else BF
cf2 = lambda q: 1.0 if q == 0 else CC
uf2 = lambda f: 1.0 if f == 0 else SF
gf2 = lambda f: 1.0 if f == 0 else PF
dpF = {}
for si, (r, c) in enumerate(starts):
    k = canon_int(2, r, c)
    if k not in dpF: dpF[k] = [(r, c), np.zeros(5)]
    dpF[k][1][si] += 1.0
for n in range(2, 5):
    new = {}
    for k, ((r, c), amp) in dpF.items():
        for P in ideals(n, r):
            M = maxelts(P, r)
            rel_base = frozenset(set(r) | {(x, n) for x in P})
            for combo in itertools.product(range(4), repeat=len(M)):
                ch2 = list(c) + [0]; w = 1.0; flux = 0
                for m, phi in zip(M, combo):
                    w *= af2(phi) * cf2(c[m] ^ phi) / cf2(c[m])
                    ch2[m] ^= phi; ch2[n] ^= phi; flux ^= phi
                for i in range(len(combo)):
                    for j in range(i + 1, len(combo)):
                        w *= gf2(combo[i] ^ combo[j])
                w *= cf2(ch2[n]) * uf2(flux)
                k2 = canon_int(n + 1, rel_base, tuple(ch2))
                ent = new.get(k2)
                if ent is None: new[k2] = [(rel_base, tuple(ch2)), amp * w]
                else: ent[1] = ent[1] + amp * w
    dpF = new
AF = np.array([v[1] for v in dpF.values()])
rhoF2 = AF.T @ AF; rhoF2 = rhoF2 / np.trace(rhoF2)
evF2, vecsF2 = np.linalg.eigh(rhoF2)
evF2, vecsF2 = evF2[::-1], vecsF2[:, ::-1]
Ptriv5 = np.zeros((5, 5)); Ptriv5[0, 0] = Ptriv5[1, 1] = 1; Ptriv5[2:5, 2:5] = 1 / 3
triv_top = float(np.linalg.norm(Ptriv5 @ vecsF2[:, 0]))
print(f"  N=5 kernel: eigs = {np.round(evF2, 4)}, trivial component of top = {triv_top:.2e}")
chk.zero("doublet leads the covariant kernel at N=5 (exact top degeneracy)",
         abs(evF2[0] - evF2[1]), tol=1e-12)
chk.zero("leading eigenvector has ZERO trivial component (pure flavor doublet)",
         triv_top, tol=1e-9)
chk.greater("finite-stage dominance margin over the trivial mode",
            (evF2[0] - evF2[2]) / evF2[0], 0.02)

# ============================ CHECK G ============================
print("\n=== G. cyclic-orientation coupling: quality-5.3 dispersive splitting ===")
EPS = {}
for (x, y) in [(1, 2), (2, 3), (3, 1)]:
    EPS[(x, y)] = +1; EPS[(y, x)] = -1

def build_cyclic(eta):
    wfK = lambda h: 1.0 if h == 0 else -0.9
    wcK = lambda q: 1.0 if q == 0 else -0.2
    Tc = np.zeros((256, 256), complex)
    for ((a4, aK), (b4, bKs)) in SIGC:
        for (c1, c2), kind in zip(PAT4, (0, 0, 2, 1)):
            ph = (1j) ** kind
            for (k1, k2), sK in zip(PATTERNS, (1, 1, -1, 1)):
                for (g4, gK) in Z:
                    L4 = (c1 * a4 + c2 * b4 + g4) % 4
                    LK = (aK if k1 else 0) ^ (bKs if k2 else 0) ^ gK
                    w4 = ph * face_amp(L4, 0.4) * charge_cost((b4 + g4) % 4, 0.8)
                    wK = sK * wfK(LK) * wcK(bKs ^ gK)
                    cpl = np.exp(1j * eta * CHI[L4] * EPS.get((bKs, gK), 0))
                    Tc[IDXC[((b4, bKs), (g4, gK))], IDXC[((a4, aK), (b4, bKs))]] += w4 * wK * cpl
    Jp2 = [IDXC[(((-a4) % 4, aK), ((-b4) % 4, bKs))] for ((a4, aK), (b4, bKs)) in SIGC]
    Sc = np.zeros((256, 256)); Sc[Jp2, range(256)] = 1
    return Tc + Sc @ Tc.conj() @ Sc

ev00 = np.linalg.eigvals(build_cyclic(0.0))
ev00 = ev00[np.argsort(-np.abs(ev00))]
up00 = sorted([m for m in ev00[:4] if m.imag > 0], key=lambda z: -abs(z))
chk.zero("cyclic coupling off: exact doublet restored",
         abs(abs(up00[0]) - abs(up00[1])) / abs(up00[0]), tol=1e-12)
evC5 = np.linalg.eigvals(build_cyclic(0.05))
evC5 = evC5[np.argsort(-np.abs(evC5))]
upC = sorted([m for m in evC5[:4] if m.imag > 0], key=lambda z: -abs(z))
beatC = abs(np.angle(upC[0]) - np.angle(upC[1]))
splitC = abs(abs(upC[0]) - abs(upC[1])) / abs(upC[0])
print(f"  eta=0.05: beat = {beatC:.6f} rad/step, mod split = {splitC:.6f}, quality = {beatC/splitC:.2f}")
chk.near("cyclic coupling beat pins to 0.034526 rad/step at eta=0.05", beatC, 0.034526, tol=1e-4)
chk.greater("quality factor beat/decoherence exceeds 5", beatC / splitC, 5.0)
chk.greater("26x quality improvement over the flavor-tag coupling",
            (beatC / splitC) / (beats[1] / 0.0422), 20.0)

# ============================ CHECK H ============================
print("\n=== H. originary growth: asymptotic covariant flavor dominance ===")
BFo, CCo, SFo, PFo = -0.15, -0.1, 14.5, -1.5
afo = lambda p: 1.0 if p == 0 else BFo
cfo = lambda q: 1.0 if q == 0 else CCo
ufo = lambda f: 1.0 if f == 0 else SFo
gfo = lambda f: 1.0 if f == 0 else PFo
startsO = [(frozenset({(0, 1)}), (phi, phi)) for phi in range(4)]
PtrivO = np.zeros((4, 4)); PtrivO[0, 0] = 1; PtrivO[1:4, 1:4] = 1 / 3
dpO = {}
for si, (r, c) in enumerate(startsO):
    k = canon_int(2, r, c)
    if k not in dpO: dpO[k] = [(r, c), np.zeros(4)]
    dpO[k][1][si] += 1.0
margins = []
for n in range(2, 6):
    new = {}
    for k, ((r, c), amp) in dpO.items():
        for P in ideals(n, r):
            if not P: continue                       # ORIGINARY: no gregarious moves
            M = maxelts(P, r)
            rel_base = frozenset(set(r) | {(x, n) for x in P})
            for combo in itertools.product(range(4), repeat=len(M)):
                ch2 = list(c) + [0]; w = 1.0; flux = 0
                for m, phi in zip(M, combo):
                    w *= afo(phi) * cfo(c[m] ^ phi) / cfo(c[m])
                    ch2[m] ^= phi; ch2[n] ^= phi; flux ^= phi
                for i in range(len(combo)):
                    for j in range(i + 1, len(combo)):
                        w *= gfo(combo[i] ^ combo[j])
                w *= cfo(ch2[n]) * ufo(flux)
                k2 = canon_int(n + 1, rel_base, tuple(ch2))
                ent = new.get(k2)
                if ent is None: new[k2] = [(rel_base, tuple(ch2)), amp * w]
                else: ent[1] = ent[1] + amp * w
    dpO = new
    A = np.array([v[1] for v in dpO.values()])
    rhoO = A.T @ A; rhoO = rhoO / np.trace(rhoO)
    evO, vecsO = np.linalg.eigh(rhoO)
    evO, vecsO = evO[::-1], vecsO[:, ::-1]
    dbl = abs(evO[0] - evO[1]) < 1e-10
    trivO = float(np.linalg.norm(PtrivO @ vecsO[:, 0]))
    marg = (evO[0] - evO[2]) / evO[0] if dbl else -(evO[0] - evO[1]) / evO[0]
    margins.append(marg)
    print(f"  N={n+1}: sectors={len(dpO)} margin={marg:+.4f} top-doublet={dbl} triv(top)={trivO:.4f}")
    if n >= 3:
        chk.is_true(f"doublet leads exactly at N={n+1} with zero trivial component",
                    dbl and trivO < 1e-9, f"margin={marg:+.4f}")
chk.is_true("dominance margin grows over N=4..6 (window deepens; N=7 retakes, see docstring)",
            margins[1] < margins[2] < margins[3],
            "/".join(f"{m:+.3f}" for m in margins[1:]))
chk.near("N=6 dominance margin pins to +0.159", margins[3], 0.1591, tol=1e-3)

chk.finish()
