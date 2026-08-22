"""
fusion_growth_lightcone.py -- The light cone from the log: exact causal
propagation of local coupling perturbations in fusion growth.

Narrowing-programme experiment 3 (after fusion_growth_clock.py and
fusion_growth_expansion.py): the GEOMETRY fork.  The register-factorization
theorem left one covariant knob for spatially varying couplings: the
shape-dependent factors h_sigma.  This experiment turns that knob at a single
location and time in a growth log and asks the locality question: where and
when can the perturbation's influence appear?

THE MECHANISM (exact, not statistical).  A local potential D_A -- a
label-dependent factor (1 + eps * [sigma_a = tau]) on one interface edge a,
applied at one stage -- is a diagonal operator.  A growth event's transfer
constrains retained edges by identity and touches only its own support, so:

    D_A commutes EXACTLY with every event whose support does not consume a;
    influence spreads ONLY when an event consumes an edge of the current
    influence region, and then by exactly that event's output support.

Refinement events (1-3 moves) consume nothing: they can NEVER propagate
influence.  Propagation happens only at 2-2 flips and 3-1 burials -- the
events that change the triangulation rather than refine it.  The light cone
of the perturbation IS the consumption-overlap causal structure of the log.

THE LOG.  Sphere interface with two poles (vertices 4 and 5 over the split
faces of a base tet); potential D_A on edge (0,4) at stage 2; then
  FAR side:  a 1-3 refinement at pole 5, then a 2-2 flip consuming edge
             (1,5)  -- a CONSUMING event, but outside the influence region;
  NEAR side: a 2-2 flip across (014)/(024) consuming edge (0,4) itself.

FINDINGS (all machine-verified, exact):
  1/2. Stage pins and exact transfer factorization Z_{t+1} = T_t Z_t.
  3.  Far refinement commutes with D_A exactly (residual ~1e-16).
  4.  Far FLIP commutes with D_A exactly: even consuming events do not
      spread influence if they are outside the region -- geometric Bell
      causality (the engine-level PBC of fusion_t3_bc_web, as a light-cone
      statement).
  5.  Protocol equivalence: perturb-then-grow = grow-then-perturb through
      the whole far side, exactly.
  6.  POINT SUPPORT: after two far events (one of them consuming), the
      influence is the ORIGINAL potential at (0,4) VERBATIM (v' = D_A v
      exactly; no other single-edge potential fits), and it is visible in
      one-point functions while its edge is on the boundary.
  7.  The near flip consumes (0,4) and the influence becomes a SMEARED
      DIAGONAL potential v' = (1 + eps f) v whose weights are the GOLDEN
      conditional fractions f in {0, 1/phi^2, 1/phi, 1}, with f a function
      of EXACTLY the flip's five output edges {01, 02, 14, 24, 12'} -- the
      cone, sharp (no proper subset suffices), grown by exactly one event
      support.  No single-edge potential fits any more: propagation =
      consumption.
  8.  EXACT SCREENING: once the potential's edge is buried, every
      one-point function is unchanged (deviations ~1e-16, while the state
      differs by 16%); the buried perturbation's imprint is PURELY
      CORRELATIONAL -- two-point deviations ~0.02 confined to cone pairs,
      ~1e-16 off-cone.  Bulk potentials radiate no one-point signal; their
      record lives in correlations on their light cone.
  9.  COUPLING RIGIDITY: deforming d_tau -> phi(1+eps) breaks the bubble
      identity (the engine of exactness) for every eps != 0, linearly:
      the couplings are pinned to the categorical values; deviations are
      consistency defects -- i.e. FIELDS -- and by 3-7 those propagate
      causally.

Programme reading: locality is not assumed anywhere -- it is inherited from
the append-only log exactly as causal order, which is the CST premise
recovered at the interface level: the causal set IS the light-cone structure
of growth.  What this experiment does NOT yet deliver: a metric, dimension,
or curvature -- those need the defect-field dynamics (h_sigma RG), the next
fork.

Engine duplicated from fusion_krein_leeyang_torus.py (E2 lineage).
numpy only.  Runtime ~1 min.  Exit code 0 iff all checks pass.
"""
import sys
import itertools
import numpy as np

PHI = (1.0 + 5.0 ** 0.5) / 2.0

FAILS = []


def check(tag, ok, detail=""):
    print("%s %-64s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


class FibCat:
    name = "Fibonacci"
    labels = (0, 1)
    d = (1.0, PHI)
    D2 = 1.0 + PHI ** 2
    _vals = {0: 1.0, 3: PHI ** -0.5, 4: 1.0 / PHI, 5: 1.0 / PHI,
             6: -PHI ** -2}

    @staticmethod
    def adm(a, b, c):
        return (a + b + c) != 1

    @classmethod
    def sixj(cls, e):
        if not (cls.adm(e[0], e[1], e[3]) and cls.adm(e[0], e[2], e[4])
                and cls.adm(e[1], e[2], e[5]) and cls.adm(e[3], e[4], e[5])):
            return 0.0
        return cls._vals[sum(e)]


FIB = FibCat()

# ------------------------------------------------------- delta-complex engine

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
                prf = frozenset(pr)
                a, b = self.efind((ti, prf)), self.efind((tj, prf))
                if a != b:
                    self._ep[a] = b
            for v in tri:
                a, b = self.vfind((ti, v)), self.vfind((tj, v))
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


def boundary_interface(cx):
    key = lambda r: (r[0], tuple(sorted(r[1])))
    return sorted(cx.boundary_edge_roots(), key=key)


def adm_labelings(cx, cat):
    b = boundary_interface(cx)
    idx = {r: i for i, r in enumerate(b)}
    faces = []
    for (ti, f) in cx.boundary_faces():
        faces.append(tuple(idx[cx.efind((ti, frozenset(pr)))]
                           for pr in itertools.combinations(sorted(f), 2)))
    return [sig for sig in itertools.product(cat.labels, repeat=len(b))
            if all(cat.adm(sig[i], sig[j], sig[k]) for (i, j, k) in faces)]


def z_vector(cx, cat):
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


def transfer_matrix(cx_b, cx_a, cat):
    """Full-density stage transfer (E2-lineage version)."""
    bB = boundary_interface(cx_b)
    bA = boundary_interface(cx_a)
    setA = set(bA)
    aroot = {r: cx_a.efind(r) for r in bB}
    retained = {r: aroot[r] for r in bB if aroot[r] in setA}
    consumed = [r for r in bB if aroot[r] not in setA]
    int_b_mapped = {cx_a.efind(r) for r in cx_b.edge_roots()
                    if r not in set(bB)}
    cons_mapped = {aroot[r] for r in consumed}
    shell_int = [R for R in cx_a.edge_roots()
                 if R not in setA and R not in int_b_mapped
                 and R not in cons_mapped]
    int_va = set(cx_a.vertex_roots()) - set(cx_a.boundary_vertex_roots())
    buried_bdry = len({cx_a.vfind(r) for r in cx_b.boundary_vertex_roots()
                       if cx_a.vfind(r) in int_va})
    shell_buried = (len(int_va) - cx_b.n_internal_vertices() - buried_bdry)
    shell = range(len(cx_b.tets), len(cx_a.tets))
    shell_roots = [cx_a.tet_edge_roots(ti) for ti in shell]
    SB = adm_labelings(cx_b, cat)
    SA = adm_labelings(cx_a, cat)
    T = np.zeros((len(SA), len(SB)))
    for jb, sb in enumerate(SB):
        labB = dict(zip(bB, sb))
        lab_int = {aroot[r]: labB[r] for r in consumed}
        wcons = 1.0
        for r in consumed:
            wcons *= cat.d[labB[r]]
        wcons *= cat.D2 ** (-1.0 * buried_bdry) \
            * cat.D2 ** (-1.0 * shell_buried)
        for ja, sa in enumerate(SA):
            labA = dict(zip(bA, sa))
            if not all(labA[R] == labB[r] for r, R in retained.items()):
                continue
            lab = dict(labA)
            lab.update(lab_int)
            tot = 0.0
            for x in itertools.product(cat.labels, repeat=len(shell_int)):
                lab.update(zip(shell_int, x))
                w = 1.0
                for r, xl in zip(shell_int, x):
                    w *= cat.d[xl]
                for tr in shell_roots:
                    w *= cat.sixj(tuple(lab[r] for r in tr))
                    if w == 0.0:
                        break
                tot += w
            T[ja, jb] = wcons * tot
    return T, SB, SA


# ------------------------------------------------------------ the growth log

STEPS = [
    ((0, 1, 2, 4), [(0, 1, 2)]),          # S1: refine pole 4
    ((1, 2, 3, 5), [(1, 2, 3)]),          # S2: refine pole 5      <- perturb
    ((2, 3, 5, 6), [(2, 3, 5)]),          # S3: FAR refinement (pole 5 side)
    ((1, 2, 3, 5), [(1, 3, 5), (1, 2, 5)]),   # S4: FAR flip, consumes (1,5)
    ((0, 1, 2, 4), [(0, 1, 4), (0, 2, 4)]),   # S5: NEAR flip, consumes (0,4)
]


def build(n_steps):
    cx = Cx()
    cx.add_tet((0, 1, 2, 3))
    for verts, glue in STEPS[:n_steps]:
        cx.add_tet(verts, glue_faces=glue)
    return cx


def root_by_pair(cx, a, b, tet_index=None):
    cands = [r for r in boundary_interface(cx)
             if tuple(sorted(r[1])) == tuple(sorted((a, b)))]
    if tet_index is not None:
        cands = [r for r in cands if r[0] == tet_index]
    if len(cands) != 1:
        raise ValueError("edge (%d,%d) not unique: %d candidates"
                         % (a, b, len(cands)))
    return cands[0]


def potential(cx, cat, root, eps):
    S = adm_labelings(cx, cat)
    i = boundary_interface(cx).index(root)
    return np.diag([1.0 + eps * (sig[i] == 1) for sig in S])


EPS = 0.2

# -- 1. stage pins and factorization -------------------------------------------

cxs = [build(n) for n in range(0, 6)]
shapes = []
for cx in cxs:
    bV = len(cx.boundary_vertex_roots())
    bE = len(cx.boundary_edge_roots())
    bF = len(cx.boundary_faces())
    shapes.append((bV, bE, bF, bV - bE + bF))
check("1  every stage a sphere (chi = 2); edges 6->9->12->15->15->15",
      all(s[3] == 2 for s in shapes)
      and [s[1] for s in shapes] == [6, 9, 12, 15, 15, 15],
      "%s" % [s[1] for s in shapes])

Ts, states = [], []
zv = z_vector(cxs[0], FIB)
S0 = adm_labelings(cxs[0], FIB)
states.append(np.array([zv[s] for s in S0]))
ok = True
for t in range(5):
    T, SB, SA = transfer_matrix(cxs[t], cxs[t + 1], FIB)
    Ts.append(T)
    zv = z_vector(cxs[t + 1], FIB)
    va = np.array([zv[s] for s in SA])
    ok = ok and np.max(np.abs(va - T @ states[-1])) < 1e-10
    states.append(va)
check("2  exact transfer factorization Z_{t+1} = T_t Z_t at every stage", ok)

# -- 3/4/5. far events commute with the potential ------------------------------

# perturb at stage 2 on edge (0,4)
a2 = root_by_pair(cxs[2], 0, 4)
D2m = potential(cxs[2], FIB, a2, EPS)
a3 = root_by_pair(cxs[3], 0, 4)
D3m = potential(cxs[3], FIB, a3, EPS)
a4 = root_by_pair(cxs[4], 0, 4)
D4m = potential(cxs[4], FIB, a4, EPS)

r3 = np.max(np.abs(Ts[2] @ D2m - D3m @ Ts[2]))
check("3  FAR refinement commutes with D_A exactly", r3 < 1e-12,
      "resid %.1e" % r3)
r4 = np.max(np.abs(Ts[3] @ D3m - D4m @ Ts[3]))
check("4  FAR FLIP (consumes (1,5), outside region) commutes exactly: "
      "geometric Bell causality", r4 < 1e-12, "resid %.1e" % r4)

v2 = states[2]
v4_pert = Ts[3] @ Ts[2] @ (D2m @ v2)        # perturb, then grow far side
v4_late = D4m @ (Ts[3] @ Ts[2] @ v2)        # grow far side, then perturb
r5 = np.max(np.abs(v4_pert - v4_late))
check("5  protocol equivalence through the whole far side, exact",
      r5 < 1e-12, "resid %.1e" % r5)

# -- 6. point support after the far side ---------------------------------------
# (Methodology note: a rank-based "exists W on cone" certificate is VACUOUS
# whenever the state's Schmidt rank across the cone cut is full; we use
# explicit potential fits and function-of-labels tests instead.)

def marginals(cx, cat, v, S):
    b = boundary_interface(cx)
    mw = np.array([np.prod([cat.d[l] for l in sig]) for sig in S])
    mu = mw * np.abs(np.asarray(v)) ** 2
    mu = mu / np.sum(mu)
    return np.array([sum(m for sig, m in zip(S, mu) if sig[i] == 1)
                     for i in range(len(b))])


def potential_fit(S, i, v, dv):
    """Best single-edge potential dv ~ lam * P_i v; relative residual."""
    P = np.array([1.0 * (sig[i] == 1) for sig in S])
    A = P * v
    denom = A @ A
    lam = (A @ dv) / denom if denom > 1e-12 else 0.0
    return np.linalg.norm(dv - lam * A) / max(np.linalg.norm(dv), 1e-30)


S4 = adm_labelings(cxs[4], FIB)
b4 = boundary_interface(cxs[4])
v4 = states[4]
dv4 = v4_pert - v4
i04 = b4.index(a4)
fits4 = [potential_fit(S4, i, v4, dv4) for i in range(len(b4))]
check("6a after two far events (one consuming): influence = the ORIGINAL "
      "potential at (0,4), verbatim (fit residual 0; all others fail)",
      fits4[i04] < 1e-10
      and all(f > 0.5 for k, f in enumerate(fits4) if k != i04),
      "fit(04)=%.1e, min other=%.2f"
      % (fits4[i04], min(f for k, f in enumerate(fits4) if k != i04)))
p4dev = np.max(np.abs(marginals(cxs[4], FIB, v4_pert, S4)
                      - marginals(cxs[4], FIB, v4, S4)))
check("6b while on the boundary the potential is VISIBLE in one-point "
      "functions", p4dev > 0.01, "max dev %.4f" % p4dev)

# -- 7. the consuming flip: smeared golden potential on a sharp cone -----------

v5_pert = Ts[4] @ v4_pert
v5 = states[5]
dv5 = v5_pert - v5
S5 = adm_labelings(cxs[5], FIB)
b5 = boundary_interface(cxs[5])
cone_roots = [root_by_pair(cxs[5], 0, 1), root_by_pair(cxs[5], 0, 2),
              root_by_pair(cxs[5], 1, 4), root_by_pair(cxs[5], 2, 4),
              root_by_pair(cxs[5], 1, 2, tet_index=5)]
cone_idx = [b5.index(r) for r in cone_roots]

ratios = np.array([v5_pert[i] / v5[i] if abs(v5[i]) > 1e-12 else np.nan
                   for i in range(len(v5))])
rmask = ~np.isnan(ratios)
fvals = sorted(set(np.round((ratios[rmask] - 1.0) / EPS, 9)))
want_f = sorted([0.0, PHI ** -2, PHI ** -1, 1.0])
check("7a influence after the flip is a DIAGONAL smeared potential "
      "v' = (1 + eps f) v with GOLDEN weights f in {0, 1/phi^2, 1/phi, 1}",
      len(fvals) == 4
      and max(abs(a - b) for a, b in zip(fvals, want_f)) < 1e-9,
      "f values %s" % [round(x, 6) for x in fvals])


def is_function_of(idxs):
    m = {}
    for s, ri, ok in zip(S5, ratios, rmask):
        if not ok:
            continue
        k = tuple(s[i] for i in idxs)
        if k in m and abs(m[k] - ri) > 1e-10:
            return False
        m[k] = ri
    return True


smaller = any(is_function_of(list(sub))
              for k in range(1, 5)
              for sub in itertools.combinations(cone_idx, k))
check("7b f is a function of EXACTLY the flip's five output edges "
      "{01, 02, 14, 24, 12'}: the cone, and it is SHARP (no subset works)",
      is_function_of(cone_idx) and not smaller)
fits5 = [potential_fit(S5, i, v5, dv5) for i in range(len(b5))]
check("7c no single-edge potential reproduces the influence any more "
      "(the spread is real; propagation = consumption)",
      min(fits5) > 0.5, "min fit residual %.2f" % min(fits5))

# -- 8. burial screens one-point functions; the imprint is correlational -------

mw5 = np.array([np.prod([FIB.d[l] for l in sig]) for sig in S5])
mu0 = mw5 * v5 ** 2
mu0 = mu0 / mu0.sum()
mu1 = mw5 * v5_pert ** 2
mu1 = mu1 / mu1.sum()
one_pt = np.max(np.abs(marginals(cxs[5], FIB, v5_pert, S5)
                       - marginals(cxs[5], FIB, v5, S5)))
check("8a EXACT SCREENING: once the potential's edge is buried, ALL "
      "one-point functions are unchanged (|dv|/|v| = %.2f yet dev ~ 1e-16)"
      % (np.linalg.norm(dv5) / np.linalg.norm(v5)),
      one_pt < 1e-12, "max one-point dev %.1e" % one_pt)
cone_set = set(cone_idx)
two_cone, two_far = 0.0, 0.0
for i in range(len(b5)):
    for j in range(i, len(b5)):
        d0 = sum(m for s, m in zip(S5, mu0) if s[i] == 1 and s[j] == 1)
        d1 = sum(m for s, m in zip(S5, mu1) if s[i] == 1 and s[j] == 1)
        dev = abs(d1 - d0)
        if i in cone_set and j in cone_set:
            two_cone = max(two_cone, dev)
        elif i not in cone_set and j not in cone_set:
            two_far = max(two_far, dev)
check("8b the buried potential's imprint is PURELY CORRELATIONAL and "
      "confined to the cone: two-point deviations ~0.02 on cone pairs, "
      "~1e-16 off-cone", two_cone > 0.01 and two_far < 1e-12,
      "cone %.5f / off-cone %.1e" % (two_cone, two_far))

# -- 9. coupling rigidity ------------------------------------------------------

def bubble_defect(eps):
    dd = (1.0, PHI * (1.0 + eps))
    D2 = 1.0 + dd[1] ** 2
    worst = 0.0
    for (a, b, c) in itertools.product((0, 1), repeat=3):
        if not FIB.adm(a, b, c):
            continue
        s = 0.0
        for x, y, z in itertools.product((0, 1), repeat=3):
            s += dd[x] * dd[y] * dd[z] * FIB.sixj((a, b, x, c, y, z)) ** 2
        worst = max(worst, abs(s - D2))
    return worst


f0 = bubble_defect(0.0)
fs = {e: bubble_defect(e) for e in (-0.1, -0.05, 0.05, 0.1)}
lin = fs[0.1] / fs[0.05]
check("9  couplings pinned: bubble defect zero iff eps = 0, linear "
      "leading order (defects = fields)",
      f0 < 1e-12 and all(v > 1e-3 for v in fs.values())
      and 1.5 < lin < 2.5,
      "f(0)=%.1e f(.05)=%.4f f(.1)=%.4f ratio %.2f"
      % (f0, fs[0.05], fs[0.1], lin))

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("LIGHT-CONE VERDICT: a local coupling perturbation commutes EXACTLY")
print("  with every growth event outside its region -- including consuming")
print("  events -- and its influence support grows ONLY when an event")
print("  consumes an edge it occupies, by exactly that event's output")
print("  support (sharp cone certificate).  Refinements never propagate;")
print("  flips and burials do.  Locality is not an axiom of the interface")
print("  theory: it is the append-only causal order, recovered exactly --")
print("  the CST premise re-emerging at the interface level.  And the")
print("  couplings are pinned to the categorical values by the bubble")
print("  identity: deformations are consistency defects -- fields -- that")
print("  propagate on this cone.  Metric, dimension, curvature: still open")
print("  (the defect-field dynamics is the next fork).")
