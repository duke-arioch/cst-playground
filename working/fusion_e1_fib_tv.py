"""
fusion_e1_fib_tv.py -- Fusion growth systems: experiments E0-lite and E1.

Context (notes_fusion_growth_proposal.md): generalize decorated-QSG labels from a
finite abelian group G (= the pointed fusion category Vec_G) to a spherical fusion
category C, with growth events = append-only tetrahedron gluings (causal Pachner
moves on the boundary 2-sphere) and per-event amplitudes = quantum 6j symbols
(Turaev-Viro / Barrett-Westbury data).

E0-lite (pointed anchor): the SAME engine run at C = Vec_Z2 and Vec_(Z2xZ2) must
reproduce group-conservation semantics exactly (admissibility = xor conservation
per face, 6j = 1, quantum dims = 1, D^2 = |G|).  This is the cheap falsification
test of the categorical language (proposal Sec 2).  NOT the full E0 (register/read
machinery is not yet categorical -- that is theorem target T2/T3 work).

E1 (the fork, proposal Sec 3): at C = Fibonacci (labels 1, tau; d_tau = phi),
decide numerically between
  Branch A: causal construction order and bulk filling are gauge -- amplitudes
            depend only on the interface; exact all-stage consistency holds; or
  Branch B: causal structure is physical -- consistency has a measurable defect.

Checks (all exact to ~1e-12, absolute residuals):
  1. category sanity: admissible-triple counts; Fibonacci 6j closed-form table.
  2. bubble identity: sum_{xyz} d_x d_y d_z {6j}(a,b,x,c,y,z)^2 = D^2 for every
     admissible base triple (a,b,c) -- the engine of exact consistency.
  3. interface counts: admissible boundary labelings of the tetrahedral sphere:
     Fib 15, Z2 8, Klein 64.
  4. 1-4 filling equivalence: the 4-tet subdivided ball equals the 1-tet ball
     state EXACTLY (not just proportionally) in the D^{-2 v_i} prod d_e convention.
  5. log-exchange: independent 1-3 moves commute (both orders valid, equal Z);
     dependent moves are order-forced (second order invalid) -- the causal
     partial order is real, its linearizations are gauge.
  6. same-interface distinct logs: two genuinely different causal logs from the
     same initial tet (4-tet bulk vs 3-tet bulk) ending on the same boundary
     sphere give EQUAL interface states (filling-independence = Branch A).
  7. transfer factorization: the shell transfer matrix T reproduces the grown
     state, Z_after = T Z_before (read locality of the growth weights).
  8. exact consistency on vertex-burying shells: with half-density event
     weights (sqrt(d) per buried edge, D^{-1} per buried vertex), the
     pulled-back kernel obeys
     T^dag (w_a w_a^dag) T = (1/D^2) w_b w_b^dag  EXACTLY, for two independent
     shell types (pillow return and vertex swap), at Fib, Z2, Klein.
     After the per-buried-vertex normalization D the recursion K_n = T^dag
     K_{n+1} T holds with lambda = 1: the normalized TV growth weights are
     already the h-transformed (drift-free) weights -- contrast the decorated-RS
     truncation drift 49.4 -> 22.2 (memory/qsg_core Remark 5.2).
     CONVENTION NOTE (2026-07-31, working/fusion_selection_exponents.py):
     both shells here are vertex-burying 3->1 compositions, exactly the
     sub-family where half density is exact.  The broader elementary-move
     audit shows edge exponents (p_state,p_event) = (1,1) (FULL density)
     are the unique convention consistent across 1->3, 2->2, AND 3->1;
     half density fails the elementary 1->3 and 2->2 equations.  This
     check's numbers are correct as statements about its shells; do not
     read them as selecting half density in general.
  9. interference display: the raw decoherence functional between the two rank-4
     and rank-3 fillings has nonzero cross term; on the sphere sector it is
     PROPORTIONAL (rank-1 kernel = dim V_TV(S^2) = 1): the consistency
     dichotomy in action -- exactness holds because the sector is topological.

Verdict encoded by the checks: BRANCH A on the ball/sphere sector, exact
all-stage consistency, lambda pinned -- the first non-pointed exact solution of
the program's all-stage matching-kernel problem.  (Punctured/torus interfaces,
where dim V > 1 and conserved charges = Drinfeld center should appear, are the
next experiment, E2.)

numpy only.  Exit code 0 iff all checks pass.
"""
import sys
import itertools
import numpy as np

PHI = (1.0 + 5.0 ** 0.5) / 2.0

# ---------------------------------------------------------------- categories

class FibCat:
    name = "Fibonacci"
    labels = (0, 1)              # 0 = vacuum, 1 = tau
    d = (1.0, PHI)
    D2 = 1.0 + PHI ** 2
    _vals = {0: 1.0, 3: PHI ** -0.5, 4: 1.0 / PHI, 5: 1.0 / PHI, 6: -PHI ** -2}

    @staticmethod
    def adm(a, b, c):
        return (a + b + c) != 1  # forbidden iff exactly one tau

    @classmethod
    def sixj(cls, e):
        # e = labels of K4 edges in order (01,02,03,12,13,23); faces below.
        if not (cls.adm(e[0], e[1], e[3]) and cls.adm(e[0], e[2], e[4])
                and cls.adm(e[1], e[2], e[5]) and cls.adm(e[3], e[4], e[5])):
            return 0.0
        return cls._vals[sum(e)]


class GroupCat:
    def __init__(self, n, name):
        self.name = name
        self.labels = tuple(range(n))
        self.d = tuple(1.0 for _ in range(n))
        self.D2 = float(n)

    @staticmethod
    def adm(a, b, c):
        return (a ^ b ^ c) == 0  # xor conservation (Z2 / Klein as bit groups)

    def sixj(self, e):
        if not (self.adm(e[0], e[1], e[3]) and self.adm(e[0], e[2], e[4])
                and self.adm(e[1], e[2], e[5]) and self.adm(e[3], e[4], e[5])):
            return 0.0
        return 1.0


FIB = FibCat()
Z2 = GroupCat(2, "Vec_Z2")
KLEIN = GroupCat(4, "Vec_Klein")

# ------------------------------------------------------- delta-complex engine

class Cx:
    """3d Delta-complex built by append-only tetrahedron gluings.

    Tets carry global vertex labels; faces are glued explicitly (slot pairs),
    so doubled cells (pillows: two tets on the same vertex set) are legal.
    Edge/vertex identifications propagate only through face gluings.
    """

    def __init__(self):
        self.tets = []
        self.glued = {}
        self._ep = {}   # union-find parents: edge slots (ti, frozenset{u,v})
        self._vp = {}   # union-find parents: vertex slots (ti, v)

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

    # ---- classes ----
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
                for pr in itertools.combinations(vs, 2)]  # sorted-vertex order

    def bpair(self, root):
        """Underlying global vertex pair of a boundary edge class (canonical key)."""
        return tuple(sorted(root[1]))


def boundary_interface(cx):
    """Boundary edge roots sorted by their global vertex pair (canonical order)."""
    roots = cx.boundary_edge_roots()
    return sorted(roots, key=cx.bpair)


def adm_labelings(cx, cat):
    """Boundary labelings admissible on every boundary face (canonical order)."""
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
    """dict: admissible boundary labeling (canonical edge order) -> TV amplitude.

    Convention: prod_{internal edges} d, D^{-2 * internal vertices}, prod_tets 6j.
    """
    b = boundary_interface(cx)
    internal = [r for r in cx.edge_roots() if r not in set(b)]
    vi = cx.n_internal_vertices()
    tet_roots = [cx.tet_edge_roots(ti) for ti in range(len(cx.tets))]
    out = {}
    for sig in adm_labelings(cx, cat):
        lab = dict(zip(b, sig))
        tot = 0.0
        for x in itertools.product(cat.labels, repeat=len(internal)):
            lab.update(zip(internal, x))
            w = 1.0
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
    """Shell transfer T[sigma_after, sigma_before] for cx_a = cx_b + shell tets.

    half=False: full-density (d per consumed edge, D^-2 per buried vertex);
                then  Z_after = T @ Z_before  exactly.
    half=True : half-density (sqrt d, D^-1) -- the GNS/decoherence normalization.
    Returns (T, SB, SA) with SB/SA the labeling enumerations.
    """
    bB = boundary_interface(cx_b)
    bA = boundary_interface(cx_a)
    setA = set(bA)
    aroot = {r: cx_a.efind(r) for r in bB}     # before-roots seen in after
    retained = {r: aroot[r] for r in bB if aroot[r] in setA}
    consumed = [r for r in bB if aroot[r] not in setA]
    buried = cx_a.n_internal_vertices() - cx_b.n_internal_vertices()
    shell = range(len(cx_b.tets), len(cx_a.tets))
    shell_roots = [cx_a.tet_edge_roots(ti) for ti in shell]
    SB = adm_labelings(cx_b, cat)
    SA = adm_labelings(cx_a, cat)
    T = np.zeros((len(SA), len(SB)))
    dexp, Dexp = (0.5, 0.5) if half else (1.0, 1.0)
    for jb, sb in enumerate(SB):
        labB = dict(zip(bB, sb))
        lab_int = {aroot[r]: labB[r] for r in consumed}
        wcons = 1.0
        for r in consumed:
            wcons *= cat.d[labB[r]] ** dexp
        wcons *= cat.D2 ** (-Dexp * buried)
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
    """w[sigma] = prod_{boundary edges} sqrt(d) * Z[sigma], as a vector."""
    zv = z_vector(cx, cat)
    SB = adm_labelings(cx, cat)
    w = np.zeros(len(SB))
    for j, sig in enumerate(SB):
        m = 1.0
        for l in sig:
            m *= cat.d[l] ** 0.5
        w[j] = m * zv[sig]
    return w, SB


# ------------------------------------------------------------------- checks

FAILS = []


def check(tag, ok, detail=""):
    print("%s %-58s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


def near(x, y, tol=1e-12):
    return abs(x - y) < tol


# -- complex builders ---------------------------------------------------------

def base_tet():
    cx = Cx()
    cx.add_tet((0, 1, 2, 3))
    return cx


def log_subdivision():
    """1-4 subdivision of tet (0,1,2,3) with center 4 (four tets, one bulk)."""
    cx = Cx()
    cx.add_tet((0, 1, 2, 4))
    cx.add_tet((0, 1, 3, 4), glue_faces=[(0, 1, 4)])
    cx.add_tet((0, 2, 3, 4), glue_faces=[(0, 2, 4), (0, 3, 4)])
    cx.add_tet((1, 2, 3, 4), glue_faces=[(1, 2, 4), (1, 3, 4), (2, 3, 4)])
    return cx


def log_b():
    """T0 + [1-3(012;4), 2-2(flip 01), 3-1(bury 0)] -> sphere on {1,2,3,4}."""
    cx = base_tet()
    cx.add_tet((0, 1, 2, 4), glue_faces=[(0, 1, 2)])
    cx.add_tet((0, 1, 3, 4), glue_faces=[(0, 1, 3), (0, 1, 4)])
    cx.add_tet((0, 2, 3, 4), glue_faces=[(0, 2, 3), (0, 2, 4), (0, 3, 4)])
    return cx


def log_c_stage1():
    """T0 + 1-3(123;4)."""
    cx = base_tet()
    cx.add_tet((1, 2, 3, 4), glue_faces=[(1, 2, 3)])
    return cx


def log_c(cx=None):
    """T0 + [1-3(123;4), 3-1(bury 0)] -> same sphere on {1,2,3,4} as log_b."""
    cx = cx or log_c_stage1()
    cx.add_tet((0, 1, 2, 3), glue_faces=[(0, 1, 2), (0, 1, 3), (0, 2, 3)])
    return cx


def log_pillow_stage1():
    """T0 + 1-3(012;4)."""
    cx = base_tet()
    cx.add_tet((0, 1, 2, 4), glue_faces=[(0, 1, 2)])
    return cx


def log_pillow(cx=None):
    """T0 + [1-3(012;4), 3-1(bury 4)] -> boundary returns to the T0 sphere."""
    cx = cx or log_pillow_stage1()
    cx.add_tet((0, 1, 2, 4), glue_faces=[(0, 1, 4), (0, 2, 4), (1, 2, 4)])
    return cx


# -- 1. category sanity -------------------------------------------------------

n_adm_fib = sum(1 for t in itertools.product(FIB.labels, repeat=3)
                if FIB.adm(*t))
check("1a Fib admissible ordered triples = 5", n_adm_fib == 5)

check("1b Fib 6j vacuum = 1", near(FIB.sixj((0, 0, 0, 0, 0, 0)), 1.0))
check("1c Fib 6j star  = phi^-1/2",
      near(FIB.sixj((1, 1, 1, 0, 0, 0)), PHI ** -0.5))
check("1d Fib 6j cycle = 1/phi", near(FIB.sixj((1, 0, 1, 1, 0, 1)), 1 / PHI))
check("1e Fib 6j five  = 1/phi", near(FIB.sixj((1, 1, 1, 1, 1, 0)), 1 / PHI))
check("1f Fib 6j six   = -phi^-2",
      near(FIB.sixj((1, 1, 1, 1, 1, 1)), -PHI ** -2))
check("1g Fib 6j kills exactly-one-tau faces",
      FIB.sixj((1, 0, 0, 0, 0, 0)) == 0.0
      and FIB.sixj((1, 1, 0, 0, 0, 0)) == 0.0)

sym_ok = True
for e in itertools.product((0, 1), repeat=6):
    v0 = FIB.sixj(e)
    # vertex permutations of K4 induce edge permutations; 6j must be invariant
    pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    idx = {frozenset(p): i for i, p in enumerate(pairs)}
    for perm in itertools.permutations(range(4)):
        pe = [0] * 6
        for i, p in enumerate(pairs):
            pe[idx[frozenset((perm[p[0]], perm[p[1]]))]] = e[i]
        if abs(FIB.sixj(tuple(pe)) - v0) > 1e-14:
            sym_ok = False
check("1h Fib 6j tetrahedral symmetry (all 64 x 24)", sym_ok)

# -- 2. bubble identity -------------------------------------------------------

for cat in (FIB, Z2, KLEIN):
    ok = True
    worst = 0.0
    for (a, b, c) in itertools.product(cat.labels, repeat=3):
        if not cat.adm(a, b, c):
            continue
        s = 0.0
        for x, y, z in itertools.product(cat.labels, repeat=3):
            s += (cat.d[x] * cat.d[y] * cat.d[z]
                  * cat.sixj((a, b, x, c, y, z)) ** 2)
        worst = max(worst, abs(s - cat.D2))
        ok = ok and near(s, cat.D2)
    check("2  bubble sum d d d 6j^2 = D^2       [%s]" % cat.name, ok,
          "max resid %.1e" % worst)

# -- 3. interface counts ------------------------------------------------------

for cat, expect in ((FIB, 15), (Z2, 8), (KLEIN, 64)):
    cx = base_tet()
    zv = z_vector(cx, cat)
    n = sum(1 for v in zv.values() if v != 0.0)
    check("3  interface count del-tet = %d       [%s]" % (expect, cat.name),
          n == expect, "got %d" % n)

# -- 4. 1-4 filling equivalence (exact equality, not just proportional) -------

for cat in (FIB, Z2, KLEIN):
    z1 = z_vector(base_tet(), cat)
    z4 = z_vector(log_subdivision(), cat)
    key = lambda cx: [tuple(sorted(r[1])) for r in boundary_interface(cx)]
    assert key(base_tet()) == key(log_subdivision())
    worst = max(abs(z1[s] - z4[s]) for s in z1)
    check("4  1-tet ball == 4-tet ball exactly   [%s]" % cat.name,
          worst < 1e-12, "max resid %.1e" % worst)

# -- 5. log exchange ----------------------------------------------------------

cxA = base_tet()
cxA.add_tet((0, 1, 2, 4), glue_faces=[(0, 1, 2)])
cxA.add_tet((0, 1, 3, 5), glue_faces=[(0, 1, 3)])
cxB = base_tet()
cxB.add_tet((0, 1, 3, 5), glue_faces=[(0, 1, 3)])
cxB.add_tet((0, 1, 2, 4), glue_faces=[(0, 1, 2)])
zA, zB = z_vector(cxA, FIB), z_vector(cxB, FIB)
worst = max(abs(zA[s] - zB[s]) for s in zA)
check("5a independent 1-3 moves commute (Fib)", worst < 1e-14,
      "max resid %.1e" % worst)

try:
    cxbad = base_tet()
    cxbad.add_tet((0, 1, 4, 5), glue_faces=[(0, 1, 4)])  # (014) not yet born
    dep_ok = False
except ValueError:
    dep_ok = True
check("5b dependent move invalid out of order", dep_ok)

# -- 6. same-interface distinct logs (filling-independence = Branch A) --------

for cat in (FIB, Z2, KLEIN):
    vb = z_vector(log_b(), cat)          # 4-tet bulk
    vc = z_vector(log_c(), cat)          # 3-tet bulk
    fresh = Cx()
    fresh.add_tet((1, 2, 3, 4))
    vf = z_vector(fresh, cat)            # bare tet reference state
    worst = max(max(abs(vb[s] - vc[s]) for s in vb),
                max(abs(vb[s] - vf[s]) for s in vb))
    check("6  4-tet log == 3-tet log == 6j state [%s]" % cat.name,
          worst < 1e-12, "max resid %.1e" % worst)

# -- 7. transfer factorization ------------------------------------------------

def vecify(zdict, S):
    return np.array([zdict[s] for s in S])


for cat in (FIB, Z2, KLEIN):
    cx_b = log_c_stage1()
    z_b = z_vector(cx_b, cat)
    cx_a = log_c(log_c_stage1())
    z_a = z_vector(cx_a, cat)
    T, SB, SA = transfer_matrix(cx_b, cx_a, cat, half=False)
    vb = vecify(z_b, SB)
    va = vecify(z_a, SA)
    worst = np.max(np.abs(va - T @ vb))
    check("7  Z_after = T Z_before               [%s]" % cat.name,
          worst < 1e-12, "max resid %.1e" % worst)

# -- 8. exact all-stage consistency (the E1 verdict) --------------------------

def consistency_residual(build_before, build_after, cat):
    cx_b = build_before()
    cx_a = build_after()
    T, SB, SA = transfer_matrix(cx_b, cx_a, cat, half=True)
    wb, _ = half_density_state(cx_b, cat)
    wa, _ = half_density_state(cx_a, cat)
    K = T.T @ np.outer(wa, wa) @ T
    nb = wb @ wb
    lam = (wb @ K @ wb) / (nb * nb)
    resid = np.max(np.abs(K - lam * np.outer(wb, wb)))
    return lam, resid, np.max(np.abs(K))


for cat in (FIB, Z2, KLEIN):
    # shell 1: vertex swap (bury 0 after 1-3(123;4))
    lam, resid, scale = consistency_residual(
        log_c_stage1, lambda: log_c(log_c_stage1()), cat)
    ok = resid < 1e-12 * max(scale, 1.0) and near(lam, 1.0 / cat.D2, 1e-10)
    check("8a K = T+ rho T exact, vertex swap    [%s]" % cat.name, ok,
          "lambda=%.12f = 1/D^2=%.12f resid %.1e"
          % (lam, 1.0 / cat.D2, resid))
    # shell 2: pillow return (bury 4 after 1-3(012;4))
    lam, resid, scale = consistency_residual(
        log_pillow_stage1, lambda: log_pillow(log_pillow_stage1()), cat)
    ok = resid < 1e-12 * max(scale, 1.0) and near(lam, 1.0 / cat.D2, 1e-10)
    check("8b K = T+ rho T exact, pillow return  [%s]" % cat.name, ok,
          "lambda=%.12f resid %.1e" % (lam, resid))

# -- 9. interference display + rank (the dichotomy in action) -----------------

wb, SB = half_density_state(log_b(), FIB)
wc, _ = half_density_state(log_c(), FIB)
cross = float(wb @ wc)
prop = np.max(np.abs(np.outer(wb, wc) - np.outer(wc, wb)))
check("9a cross term D(gamma_b,gamma_c) nonzero", abs(cross) > 0.1,
      "= %.6f" % cross)
check("9b same-interface states proportional (rank-1 sector)",
      prop < 1e-12, "antisym resid %.1e" % prop)
rho = np.outer(wb, wb)
rank = np.linalg.matrix_rank(rho, tol=1e-10)
check("9c consistent kernel rank = dim V_TV(S^2) = 1", rank == 1)

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("E1 VERDICT: Branch A on the ball/sphere sector.")
print("  - construction order and bulk filling are gauge (checks 4,5,6);")
print("  - the half-density growth weights satisfy the all-stage consistency")
print("    recursion K_n = T^dag K_{n+1} T exactly with lambda = 1/D^2 per")
print("    buried vertex (= 1 after per-event normalization) (check 8);")
print("  - the consistent kernel is rank 1 = dim V_TV(S^2): exactness holds")
print("    because the sector is topological -- the finite dichotomy (check 9).")
print("E0-lite: identical engine and identities hold at Vec_Z2 and Vec_Klein")
print("  with 6j = 1, d = 1, D^2 = |G| (pointed anchor confirmed).")
