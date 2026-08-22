"""
fusion_krein_leeyang.py -- Krein growth experiment: the Lee-Yang
(Galois-conjugate Fibonacci) Turaev-Viro growth system.

Context.  Bateman & Turok (arXiv:2607.00096) show a QFT with an indefinite
(Krein) state space can still yield positive physical probabilities, protected
by a hidden ghost parity.  The state-sum world has a native "ghost theory":
the Galois conjugate of Fibonacci, phi -> phi' = (1 - sqrt 5)/2, i.e. the
Lee-Yang category, with NEGATIVE quantum dimension d_tau = phi' = -1/phi and
indefinite Grams (non-unitary but perfectly well-defined TV/BW data).  E1
(working/fusion_e1_fib_tv.py) established exact all-stage consistency for the
Fibonacci growth system on the sphere sector.  This script Galois-conjugates
the whole E1 pipeline and asks what survives.

Branch convention: sqrt(phi') = +i phi^{-1/2} (numpy principal branch), used
consistently in the 6j table and the half-density factors.  Squared/bilinear
quantities are branch-independent and land back in Q(sqrt 5).

Checks and findings:
  1. Lee-Yang data: phi' is the other root of x^2 = x + 1; d_tau < 0;
     conjugated 6j closed forms (3-star = -i sqrt(phi) is IMAGINARY in the
     symmetric gauge); tetrahedral symmetry retained.
  2. Bubble identity survives Galois conjugation EXACTLY (it is an identity
     in Q(sqrt 5)): sum d d d 6j^2 = D^2_LY for every admissible base triple.
  3-7. The E1 gauge structure survives verbatim: interface count 15;
     1-4 filling equivalence; independent-move exchange; filling-independence
     of same-interface logs; transfer factorization Z_after = T Z_before.
  8. THE VERDICT.  All-stage consistency at Lee-Yang holds EXACTLY in the
     BILINEAR form   T^T (w_a w_a^T) T = lambda w_b w_b^T,  lambda = 1/D^2_LY,
     on both vertex-burying shells (vertex swap and pillow return), while the
     HERMITIAN/sesquilinear form T^H (w_a w_a^H) T ~ w_b w_b^H FAILS by O(1):
     the Lee-Yang growth system is Krein-consistent, not Hilbert-consistent.
     Galois-pair certificate: the Fibonacci and Lee-Yang lambdas are the two
     roots of 5 x^2 - 5 x + 1 = 0 (sum exactly 1).
  9. Interference/rank-1 sector structure survives (bilinear proportionality).
 10. SIGNATURES.  The ambient boundary metric diag(prod_e d_e) on the 15
     admissible tet labelings is INDEFINITE, signature (5, 10) -- ghost states
     are present in the ambient space.  But the physical (consistent-kernel)
     sector has POSITIVE bilinear norm: w.w = 25 - 10 sqrt 5 > 0, the exact
     Galois conjugate of the Fibonacci value 25 + 10 sqrt 5.  Positive
     probabilities on the physical sector inside an indefinite ambient space:
     the Bateman-Turok mechanism realized by a growth system, with the
     positivity of the physical sector emerging rather than assumed.
 11. GHOST PARITY.  kappa_tau = diag((-1)^{# tau edges}) is a fundamental
     symmetry of the ambient metric (G kappa > 0), but it is NOT conserved by
     the growth transfer (tau-parity is not a fusion grading: Fib/LY have
     trivial universal grading group).  Consistent with the little theorem of
     working/krein_jordan_consistency.py: here positivity does not need a
     conserved ambient parity because the physical sector itself is
     positive-norm (rank 1).  Conserved-parity questions become nontrivial on
     multi-dimensional sectors (torus, dim 2): next experiment.
 12. Fibonacci control: at Fib the bilinear and Hermitian forms coincide and
     are both exact (guards against the LY Hermitian failure being an
     artifact of the harness).

Engine copied from working/fusion_e1_fib_tv.py with complex dtype.
numpy only.  Exit code 0 iff all checks pass.
"""
import sys
import itertools
import numpy as np

PHI = (1.0 + 5.0 ** 0.5) / 2.0
PHIC = (1.0 - 5.0 ** 0.5) / 2.0          # Galois conjugate, = -1/PHI

# ---------------------------------------------------------------- categories

class FibLikeCat:
    """Fibonacci fusion rules with quantum dimension d_tau = t (t = phi or
    phi').  Symmetric-gauge 6j closed forms by tau-count; sqrt via the
    principal complex branch (imaginary entries at Lee-Yang)."""

    def __init__(self, t, name):
        self.name = name
        self.labels = (0, 1)
        self.d = (1.0, t)
        self.D2 = 1.0 + t ** 2
        self._vals = {0: 1.0 + 0j,
                      3: complex(t) ** -0.5,
                      4: 1.0 / t,
                      5: 1.0 / t,
                      6: -(complex(t) ** -2)}

    @staticmethod
    def adm(a, b, c):
        return (a + b + c) != 1

    def sixj(self, e):
        if not (self.adm(e[0], e[1], e[3]) and self.adm(e[0], e[2], e[4])
                and self.adm(e[1], e[2], e[5]) and self.adm(e[3], e[4], e[5])):
            return 0.0 + 0j
        return self._vals[sum(e)]


FIB = FibLikeCat(PHI, "Fibonacci")
LY = FibLikeCat(PHIC, "Lee-Yang")

# ------------------------------------------------------- delta-complex engine
# (verbatim from fusion_e1_fib_tv.py, amplitudes complexified)

class Cx:
    def __init__(self):
        self.tets = []
        self.glued = {}
        self._ep = {}
        self._vp = {}

    def _find(self, p, x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    def efind(self, s):
        return self._find(self._ep, s)

    def vfind(self, s):
        return self._find(self._vp, s)

    @staticmethod
    def tet_faces(verts):
        return [frozenset(c) for c in itertools.combinations(verts, 3)]

    def boundary_faces(self):
        return [(ti, f) for ti, vs in enumerate(self.tets)
                for f in self.tet_faces(vs) if (ti, f) not in self.glued]

    def add_tet(self, verts, glue_faces=()):
        ti = len(self.tets)
        for pr in itertools.combinations(verts, 2):
            self._ep[(ti, frozenset(pr))] = (ti, frozenset(pr))
        for v in verts:
            self._vp[(ti, v)] = (ti, v)
        self.tets.append(tuple(sorted(verts)))
        bdry = self.boundary_faces()
        for tri in glue_faces:
            fs = frozenset(tri)
            tgt = [(tj, f) for (tj, f) in bdry if f == fs and tj != ti
                   and (tj, f) not in self.glued]
            if not tgt:
                raise ValueError("no free boundary face %s" % sorted(tri))
            tj, f = tgt[0]
            self.glued[(ti, fs)] = (tj, f)
            self.glued[(tj, f)] = (ti, fs)
            for pr in itertools.combinations(sorted(tri), 2):
                a = self.efind((ti, frozenset(pr)))
                b = self.efind((tj, frozenset(pr)))
                if a != b:
                    self._ep[a] = b
            for v in tri:
                a = self.vfind((ti, v))
                b = self.vfind((tj, v))
                if a != b:
                    self._vp[a] = b
        return ti

    def edge_roots(self):
        return sorted({self.efind(s) for s in self._ep})

    def boundary_edge_roots(self):
        out = set()
        for (ti, f) in self.boundary_faces():
            for pr in itertools.combinations(sorted(f), 2):
                out.add(self.efind((ti, frozenset(pr))))
        return sorted(out)

    def vertex_roots(self):
        return sorted({self.vfind(s) for s in self._vp})

    def boundary_vertex_roots(self):
        out = set()
        for (ti, f) in self.boundary_faces():
            for v in f:
                out.add(self.vfind((ti, v)))
        return sorted(out)

    def n_internal_vertices(self):
        return len(self.vertex_roots()) - len(self.boundary_vertex_roots())

    def tet_edge_roots(self, ti):
        vs = self.tets[ti]
        return [self.efind((ti, frozenset(pr)))
                for pr in itertools.combinations(vs, 2)]

    def bpair(self, root):
        return tuple(sorted(root[1]))


def boundary_interface(cx):
    roots = cx.boundary_edge_roots()
    return sorted(roots, key=cx.bpair)


def adm_labelings(cx, cat):
    b = boundary_interface(cx)
    idx = {r: i for i, r in enumerate(b)}
    faces = []
    for (ti, f) in cx.boundary_faces():
        faces.append(tuple(idx[cx.efind((ti, frozenset(pr)))]
                           for pr in itertools.combinations(sorted(f), 2)))
    out = [sig for sig in itertools.product(cat.labels, repeat=len(b))
           if all(cat.adm(sig[i], sig[j], sig[k]) for (i, j, k) in faces)]
    return out


def z_vector(cx, cat):
    b = boundary_interface(cx)
    internal = [r for r in cx.edge_roots() if r not in set(b)]
    vi = cx.n_internal_vertices()
    tet_roots = [cx.tet_edge_roots(ti) for ti in range(len(cx.tets))]
    out = {}
    for sig in adm_labelings(cx, cat):
        lab = dict(zip(b, sig))
        tot = 0.0 + 0j
        for x in itertools.product(cat.labels, repeat=len(internal)):
            lab.update(zip(internal, x))
            w = 1.0 + 0j
            for r in internal:
                w *= cat.d[lab[r]]
            for tr in tet_roots:
                w *= cat.sixj(tuple(lab[r] for r in tr))
                if w == 0.0:
                    break
            tot += w
        out[sig] = tot * cat.D2 ** (-vi)
    return out


def transfer_matrix(cx_b, cx_a, cat, half):
    bB = boundary_interface(cx_b)
    bA = boundary_interface(cx_a)
    setA = set(bA)
    aroot = {r: cx_a.efind(r) for r in bB}
    retained = {r: aroot[r] for r in bB if aroot[r] in setA}
    consumed = [r for r in bB if aroot[r] not in setA]
    buried = cx_a.n_internal_vertices() - cx_b.n_internal_vertices()
    shell = range(len(cx_b.tets), len(cx_a.tets))
    shell_roots = [cx_a.tet_edge_roots(ti) for ti in shell]
    SB = adm_labelings(cx_b, cat)
    SA = adm_labelings(cx_a, cat)
    T = np.zeros((len(SA), len(SB)), dtype=complex)
    dexp, Dexp = (0.5, 0.5) if half else (1.0, 1.0)
    for jb, sb in enumerate(SB):
        labB = dict(zip(bB, sb))
        lab_int = {aroot[r]: labB[r] for r in consumed}
        wcons = 1.0 + 0j
        for r in consumed:
            wcons *= complex(cat.d[labB[r]]) ** dexp
        wcons *= complex(cat.D2) ** (-Dexp * buried)
        for ja, sa in enumerate(SA):
            labA = dict(zip(bA, sa))
            ok = all(labA[R] == labB[r] for r, R in retained.items())
            if not ok:
                continue
            lab = dict(labA)
            lab.update(lab_int)
            w = wcons
            for tr in shell_roots:
                w *= cat.sixj(tuple(lab[r] for r in tr))
                if w == 0.0:
                    break
            T[ja, jb] = w
    return T, SB, SA


def half_density_state(cx, cat):
    zv = z_vector(cx, cat)
    SB = adm_labelings(cx, cat)
    w = np.zeros(len(SB), dtype=complex)
    for j, sig in enumerate(SB):
        m = 1.0 + 0j
        for l in sig:
            m *= complex(cat.d[l]) ** 0.5
        w[j] = m * zv[sig]
    return w, SB


# -------------------------------------------------------------- log builders
# (verbatim from E1)

def base_tet():
    cx = Cx()
    cx.add_tet((0, 1, 2, 3))
    return cx


def log_subdivision():
    cx = Cx()
    cx.add_tet((0, 1, 2, 4))
    cx.add_tet((0, 1, 3, 4), glue_faces=[(0, 1, 4)])
    cx.add_tet((0, 2, 3, 4), glue_faces=[(0, 2, 4), (0, 3, 4)])
    cx.add_tet((1, 2, 3, 4), glue_faces=[(1, 2, 4), (1, 3, 4), (2, 3, 4)])
    return cx


def log_b():
    cx = base_tet()
    cx.add_tet((0, 1, 2, 4), glue_faces=[(0, 1, 2)])
    cx.add_tet((0, 1, 3, 4), glue_faces=[(0, 1, 3), (0, 1, 4)])
    cx.add_tet((0, 2, 3, 4), glue_faces=[(0, 2, 3), (0, 2, 4), (0, 3, 4)])
    return cx


def log_c_stage1():
    cx = base_tet()
    cx.add_tet((1, 2, 3, 4), glue_faces=[(1, 2, 3)])
    return cx


def log_c(cx=None):
    cx = cx or log_c_stage1()
    cx.add_tet((0, 1, 2, 3), glue_faces=[(0, 1, 2), (0, 1, 3), (0, 2, 3)])
    return cx


def log_pillow_stage1():
    cx = base_tet()
    cx.add_tet((0, 1, 2, 4), glue_faces=[(0, 1, 2)])
    return cx


def log_pillow(cx=None):
    cx = cx or log_pillow_stage1()
    cx.add_tet((0, 1, 2, 4), glue_faces=[(0, 1, 4), (0, 2, 4), (1, 2, 4)])
    return cx


# ------------------------------------------------------------------- checks

FAILS = []


def check(tag, ok, detail=""):
    print("%s %-62s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


def near(x, y, tol=1e-12):
    return abs(x - y) < tol


# -- 1. Lee-Yang data ---------------------------------------------------------

check("1a phi' is the other root of x^2 = x + 1; phi phi' = -1; d_tau < 0",
      near(PHIC ** 2, PHIC + 1) and near(PHI * PHIC, -1.0) and PHIC < 0)
check("1b D^2_LY = 1 + phi'^2 = (5 - sqrt 5)/2",
      near(LY.D2, (5 - 5 ** 0.5) / 2))
check("1c LY 6j 3-star = -i sqrt(phi)  (imaginary in the symmetric gauge)",
      near(LY.sixj((1, 1, 1, 0, 0, 0)), -1j * PHI ** 0.5))
check("1d LY 6j cycle = five = 1/phi' = -phi",
      near(LY.sixj((1, 0, 1, 1, 0, 1)), -PHI)
      and near(LY.sixj((1, 1, 1, 1, 1, 0)), -PHI))
check("1e LY 6j six = -phi'^-2 = -phi^2",
      near(LY.sixj((1, 1, 1, 1, 1, 1)), -PHI ** 2))

sym_ok = True
pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
idx = {frozenset(p): i for i, p in enumerate(pairs)}
for e in itertools.product((0, 1), repeat=6):
    v0 = LY.sixj(e)
    for perm in itertools.permutations(range(4)):
        pe = [0] * 6
        for i, p in enumerate(pairs):
            pe[idx[frozenset((perm[p[0]], perm[p[1]]))]] = e[i]
        if abs(LY.sixj(tuple(pe)) - v0) > 1e-14:
            sym_ok = False
check("1f LY 6j tetrahedral symmetry (all 64 x 24)", sym_ok)

# -- 2. bubble identity survives conjugation ----------------------------------

ok = True
worst = 0.0
for (a, b, c) in itertools.product(LY.labels, repeat=3):
    if not LY.adm(a, b, c):
        continue
    s = 0.0 + 0j
    for x, y, z in itertools.product(LY.labels, repeat=3):
        s += (LY.d[x] * LY.d[y] * LY.d[z]
              * LY.sixj((a, b, x, c, y, z)) ** 2)
    worst = max(worst, abs(s - LY.D2))
    ok = ok and near(s, LY.D2)
check("2  bubble sum d d d 6j^2 = D^2_LY (exact, imag -> 0)", ok,
      "max resid %.1e" % worst)

# -- 3-7. the E1 gauge structure at Lee-Yang ----------------------------------

zv = z_vector(base_tet(), LY)
n = sum(1 for v in zv.values() if v != 0.0)
check("3  interface count del-tet = 15 (combinatorial, unchanged)", n == 15,
      "got %d" % n)

z1 = z_vector(base_tet(), LY)
z4 = z_vector(log_subdivision(), LY)
worst = max(abs(z1[s] - z4[s]) for s in z1)
check("4  1-tet ball == 4-tet ball exactly", worst < 1e-12,
      "max resid %.1e" % worst)

cxA = base_tet()
cxA.add_tet((0, 1, 2, 4), glue_faces=[(0, 1, 2)])
cxA.add_tet((0, 1, 3, 5), glue_faces=[(0, 1, 3)])
cxB = base_tet()
cxB.add_tet((0, 1, 3, 5), glue_faces=[(0, 1, 3)])
cxB.add_tet((0, 1, 2, 4), glue_faces=[(0, 1, 2)])
zA, zB = z_vector(cxA, LY), z_vector(cxB, LY)
worst = max(abs(zA[s] - zB[s]) for s in zA)
check("5  independent 1-3 moves commute", worst < 1e-14,
      "max resid %.1e" % worst)

vb = z_vector(log_b(), LY)
vc = z_vector(log_c(), LY)
fresh = Cx()
fresh.add_tet((1, 2, 3, 4))
vf = z_vector(fresh, LY)
worst = max(max(abs(vb[s] - vc[s]) for s in vb),
            max(abs(vb[s] - vf[s]) for s in vb))
check("6  4-tet log == 3-tet log == 6j state (filling-independence)",
      worst < 1e-12, "max resid %.1e" % worst)


def vecify(zdict, S):
    return np.array([zdict[s] for s in S])


cx_b = log_c_stage1()
z_b = z_vector(cx_b, LY)
cx_a = log_c(log_c_stage1())
z_a = z_vector(cx_a, LY)
T, SB, SA = transfer_matrix(cx_b, cx_a, LY, half=False)
worst = np.max(np.abs(vecify(z_a, SA) - T @ vecify(z_b, SB)))
check("7  Z_after = T Z_before (full density)", worst < 1e-12,
      "max resid %.1e" % worst)

# -- 8. THE VERDICT: bilinear vs Hermitian consistency ------------------------

def consistency_bilinear(build_before, build_after, cat):
    """T^T (w_a w_a^T) T = lambda w_b w_b^T ?  Returns (lambda, resid, scale)."""
    cx_b = build_before()
    cx_a = build_after()
    T, _, _ = transfer_matrix(cx_b, cx_a, cat, half=True)
    wb, _ = half_density_state(cx_b, cat)
    wa, _ = half_density_state(cx_a, cat)
    K = T.T @ np.outer(wa, wa) @ T
    nb = wb @ wb                    # bilinear norm (no conjugation)
    assert abs(nb) > 1e-10, "null before-state: bilinear norm ~ 0"
    lam = (wb @ K @ wb) / (nb * nb)
    resid = np.max(np.abs(K - lam * np.outer(wb, wb)))
    return lam, resid, np.max(np.abs(K))


def consistency_hermitian(build_before, build_after, cat):
    """T^H (w_a w_a^H) T = lambda' w_b w_b^H ?  Returns relative residual
    at the least-squares lambda' (K_H = u u^H, u = T^H w_a: rank-1 PSD, so
    this measures the misalignment angle between u and w_b)."""
    cx_b = build_before()
    cx_a = build_after()
    T, _, _ = transfer_matrix(cx_b, cx_a, cat, half=True)
    wb, _ = half_density_state(cx_b, cat)
    wa, _ = half_density_state(cx_a, cat)
    KH = T.conj().T @ np.outer(wa, wa.conj()) @ T
    nb = np.real(wb.conj() @ wb)
    lam = np.real(wb.conj() @ KH @ wb) / (nb * nb)
    resid = np.max(np.abs(KH - lam * np.outer(wb, wb.conj())))
    return resid / max(np.max(np.abs(KH)), 1e-30)


shells = ((log_c_stage1, lambda: log_c(log_c_stage1()), "vertex swap  "),
          (log_pillow_stage1, lambda: log_pillow(log_pillow_stage1()),
           "pillow return"))

lams = {}
for build_b, build_a, tag in shells:
    lam, resid, scale = consistency_bilinear(build_b, build_a, LY)
    ok = (resid < 1e-12 * max(scale, 1.0)
          and abs(lam.imag) < 1e-12
          and near(lam.real, 1.0 / LY.D2, 1e-10))
    lams[tag] = lam.real
    check("8a bilinear consistency EXACT, %s     [LY]" % tag, ok,
          "lambda=%.12f = 1/D^2_LY=%.12f resid %.1e"
          % (lam.real, 1.0 / LY.D2, resid))

lam_F, resid_F, scale_F = consistency_bilinear(*shells[0][:2], FIB)
check("8b Fibonacci control: bilinear consistency exact, lambda = 1/D^2_F",
      resid_F < 1e-12 * max(scale_F, 1.0) and near(lam_F.real, 1.0 / FIB.D2, 1e-10),
      "lambda=%.12f" % lam_F.real)

# Galois-pair certificate: both lambdas are roots of 5x^2 - 5x + 1
pF, pL = lam_F.real, lams["vertex swap  "]
check("8c lambda_F, lambda_LY = the two roots of 5x^2 - 5x + 1 (sum = 1)",
      abs(5 * pF ** 2 - 5 * pF + 1) < 1e-10
      and abs(5 * pL ** 2 - 5 * pL + 1) < 1e-10
      and near(pF + pL, 1.0, 1e-10) and abs(pF - pL) > 0.1,
      "%.6f + %.6f = %.12f" % (pF, pL, pF + pL))

for build_b, build_a, tag in shells:
    r = consistency_hermitian(build_b, build_a, LY)
    check("8d Hermitian consistency FAILS at LY, %s (Krein, not Hilbert)"
          % tag, r > 1e-3, "rel resid %.3f" % r)

r = consistency_hermitian(*shells[0][:2], FIB)
check("8e Fibonacci control: Hermitian form exact (coincides with bilinear)",
      r < 1e-12, "rel resid %.1e" % r)

# -- 9. interference / rank-1 sector ------------------------------------------

wb, SBt = half_density_state(log_b(), LY)
wc, _ = half_density_state(log_c(), LY)
cross = wb @ wc
prop = np.max(np.abs(np.outer(wb, wc) - np.outer(wc, wb)))
check("9a bilinear cross term nonzero", abs(cross) > 0.1,
      "= %.6f%+.6fi" % (cross.real, cross.imag))
check("9b same-interface states proportional (rank-1 sector)",
      prop < 1e-12, "antisym resid %.1e" % prop)

# -- 10. signatures: ghosts in the ambient space, positive physical sector ----

w0, S0 = half_density_state(base_tet(), LY)
amb = []
for sig in S0:
    m = 1.0
    for l in sig:
        m *= LY.d[l]
    amb.append(m)
amb = np.array(amb)
npos = int(np.sum(amb > 0))
nneg = int(np.sum(amb < 0))
check("10a ambient metric diag(prod d_e) INDEFINITE: signature (5, 10)",
      npos == 5 and nneg == 10, "(%d, %d)" % (npos, nneg))

nrm_L = w0 @ w0
w0F, _ = half_density_state(base_tet(), FIB)
nrm_F = w0F @ w0F
check("10b physical norm LY = 25 - 10 sqrt5 > 0 (POSITIVE sector "
      "inside indefinite ambient)",
      near(nrm_L, 25 - 10 * 5 ** 0.5, 1e-9) and abs(nrm_L.imag) < 1e-12
      and nrm_L.real > 0, "= %.9f" % nrm_L.real)
check("10c Galois pair: norm_F = 25 + 10 sqrt5, conjugate of norm_LY",
      near(nrm_F, 25 + 10 * 5 ** 0.5, 1e-9)
      and near(nrm_F.real + nrm_L.real, 50.0, 1e-9),
      "= %.9f" % nrm_F.real)

# -- 11. ghost parity: fundamental but not conserved --------------------------

kap = np.array([(-1.0) ** sum(sig) for sig in S0])
check("11a kappa_tau = (-1)^{# tau} is a fundamental symmetry of the "
      "ambient metric (G kappa > 0)",
      np.all(amb * kap > 0) and np.all(kap ** 2 == 1))

# pillow composite: the net endomorphism of the base-tet interface is
# label-DIAGONAL (all six before-edges are retained), so it conserves any
# diagonal kappa trivially -- not a probe of parity conservation.
T1, S00, S01 = transfer_matrix(base_tet(), log_pillow_stage1(), LY, half=True)
Tp, _, _ = transfer_matrix(log_pillow_stage1(),
                           log_pillow(log_pillow_stage1()), LY, half=True)
Tnet = Tp @ T1                     # 15 x 15 endomorphism of the tet interface
check("11b pillow composite is label-diagonal (trivially parity-conserving)",
      np.max(np.abs(Tnet - np.diag(np.diag(Tnet)))) < 1e-14)
# vertex-swap composite genuinely mixes labels: the honest parity probe
Ta, SB0, _ = transfer_matrix(base_tet(), log_c_stage1(), LY, half=True)
Tb, _, SB2 = transfer_matrix(log_c_stage1(), log_c(log_c_stage1()), LY,
                             half=True)
Ts = Tb @ Ta
kB = np.diag([(-1.0) ** sum(s) for s in SB0])
kA = np.diag([(-1.0) ** sum(s) for s in SB2])
r_cons = np.max(np.abs(kA @ Ts @ kB - Ts)) / np.max(np.abs(Ts))
check("11c kappa_tau NOT conserved on the vertex-swap composite "
      "(tau-parity is not a fusion grading)", r_cons > 1e-3,
      "rel resid %.3f" % r_cons)
print("     NOTE: positivity here does not need a conserved ambient parity:")
print("     the physical sector is rank 1 with positive bilinear norm (10b).")
print("     Conserved-parity questions become nontrivial where sectors have")
print("     dim >= 2 (torus, |Z(LY)| = 4): that is the next experiment.")

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("LEE-YANG VERDICT: the Galois-conjugate (non-unitary, d_tau < 0)")
print("  growth system keeps EVERY structural E1 property -- gauge moves,")
print("  filling-independence, transfer factorization, and EXACT all-stage")
print("  consistency -- but the consistency is BILINEAR (Krein):")
print("    T^T (w w^T) T = lambda w w^T,  lambda = 1/D^2_LY,")
print("  the two lambdas being the Galois pair of roots of 5x^2 - 5x + 1;")
print("  the Hermitian form fails by O(1).  The ambient boundary space has")
print("  signature (5, 10) -- ghosts -- yet the physical sector norm is")
print("  25 - 10 sqrt5 > 0: positive probabilities on the physical sector")
print("  of an indefinite growth system, the Bateman-Turok (2607.00096)")
print("  mechanism realized in append-only quantum geometry, with the")
print("  positivity EMERGING on-sector rather than being assumed.")
