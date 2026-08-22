"""
fusion_krein_leeyang_torus.py -- Krein growth experiment II: the Lee-Yang
torus sector (E2-conjugate).

Sequel to working/fusion_krein_leeyang.py (sphere sector: exact bilinear/Krein
consistency, ambient signature (5,10), positive physical norm 25 - 10 sqrt5).
This script Galois-conjugates experiment E2 (fusion_e2_torus_center.py): the
3-tet solid torus with append-only closure, its 12 Aut(B0)-orbit fillings, the
filling Gram, and consistency shells -- now at Lee-Yang (d_tau = phi' < 0),
plus a NEW shell (2-2 boundary flip) that consumes a tau-capable edge, which
is what makes the Krein structure visible in the transfer itself.

Findings encoded by the checks:
  1. Structure pins survive (torus 3/9/6, chi 0; flip keeps the torus).
  2. GALOIS-INVARIANT SUPERSELECTION: interface 50, support 34 at BOTH Fib and
     LY, with IDENTICAL zero sets sigma-by-sigma (a nonzero algebraic number
     conjugates to a nonzero one): the meridian-holonomy superselection
     pattern is arithmetic, not metric.
  3. Filling machinery: 12 fillings = Aut(B0) orbit (identity closure only,
     rotated/reflected closures give 0 flag-isos, as in E2).
  4. The bilinear filling Gram is real symmetric with entries in
     {1, 1/D^2_LY}: diag = TV_LY(S^2 x S^1) = 1 exactly; off-diag S^3 entries
     = 1/D^2_LY = 0.7236... certify the S-move; the Fib and LY S^3 entries are
     the two roots of 5x^2 - 5x + 1.
  5. Filling span rank = 2 <= |Z(LY)| = 4, exactly as at Fib.
  6. HEADLINE (signature): nonzero Gram eigenvalues are 6(1 +- 1/D^2_LY) =
     {1.658..., 10.341...}, BOTH POSITIVE: the rank-2 physical sector is
     positive definite inside an ambient interface metric of signature
     (25, 25) ((18, 16) restricted to the 34-dim support).  "Positivity
     emerges on-sector" extends from rank 1 (sphere) to rank 2 (torus).
     Galois eigenvalue pairing: 6(1 - s_F) + 6(1 - s_LY) = 6 exactly.
  7. CONSISTENCY, uniform full-density METRIC-ADJOINT form:
         T^T M_a Z_a = M_b Z_b       (M = diag(prod_e d_e), the bilinear
                                      TV boundary metric; c = 1: no vertex
                                      is buried by these shells)
     holds EXACTLY on the pillow shell AND on the 2-2 flip shell, at Fib
     (M > 0: Hilbert co-isometry) and at LY (M indefinite: KREIN co-isometry).
     The flip transfer is genuinely complex at LY (max |Im T| = 1.27), so
     sesquilinear pairings are gauge-fragile there -- the metric-adjoint
     bilinear statement is the invariant one.
  8. Scope controls: the half-density kernel form of E2 check 8 still passes
     on the pillow shell (bilinear AND Hermitian -- the pillow transfer is
     real and consumes nothing, so the two coincide); on the flip shell BOTH
     half-density forms fail (rel resid ~1), consistent with the round-7
     finding that half density is exact only on vertex-burying 3-1 shells.
     The full-density metric-adjoint form is the one that is uniform.

Sector-level reading: the torus physical sector at LY is positive definite,
so by the little theorem (working/krein_jordan_consistency.md) it is
Hilbert-similar and a conserved ghost parity exists trivially on-sector; the
ghosts live entirely in ambient directions.  The hunt for a genuinely
INDEFINITE physical sector moves to the Dehn-twist (chiral) span, where LY
topological spins are Galois-rotated roots of unity: E3c-conjugate, next.

Engine duplicated from fusion_e2_torus_center.py, amplitudes complexified.
numpy only.  Exit code 0 iff all checks pass.
"""
import sys
import itertools
import numpy as np

PHI = (1.0 + 5.0 ** 0.5) / 2.0
PHIC = (1.0 - 5.0 ** 0.5) / 2.0

# ---------------------------------------------------------------- categories

class FibLikeCat:
    """Fibonacci fusion rules, quantum dimension d_tau = t (phi or phi').
    Symmetric-gauge 6j by tau-count; principal branch sqrt(phi') = +i/sqrt(phi)."""

    def __init__(self, t, name):
        self.name = name
        self.labels = (0, 1)
        self.d = (1.0, t)
        self.D2 = 1.0 + t ** 2
        self.center_dim = 4          # |Z(C)| = |C x C-bar| for Fib and LY
        self._vals = {0: 1.0 + 0j, 3: complex(t) ** -0.5, 4: 1.0 / t,
                      5: 1.0 / t, 6: -(complex(t) ** -2)}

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
# (duplicated from fusion_e2_torus_center.py; complex amplitudes)

class Cx:
    def __init__(self):
        self.tets = []
        self.glued = {}
        self._ep = {}
        self._vp = {}
        self._hp = {}

    def _find(self, p, x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    def efind(self, s):
        return self._find(self._ep, s)

    def vfind(self, s):
        return self._find(self._vp, s)

    def hfind(self, s):
        return self._find(self._hp, s)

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
            for v in pr:
                self._hp[(ti, frozenset(pr), v)] = (ti, frozenset(pr), v)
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
                for v in pr:
                    a, b = self.hfind((ti, prf, v)), self.hfind((tj, prf, v))
                    if a != b:
                        self._hp[a] = b
            for v in tri:
                a, b = self.vfind((ti, v)), self.vfind((tj, v))
                if a != b:
                    self._vp[a] = b
        return ti

    def close_faces(self, slot_a, slot_b, vmap):
        (ta, fa), (tb, fb) = slot_a, slot_b
        if slot_a in self.glued or slot_b in self.glued:
            raise ValueError("slot already glued")
        if frozenset(vmap[v] for v in fa) != fb:
            raise ValueError("vmap does not carry face a to face b")
        self.glued[slot_a] = slot_b
        self.glued[slot_b] = slot_a
        for pr in itertools.combinations(sorted(fa), 2):
            prf = frozenset(pr)
            mp = frozenset(vmap[v] for v in pr)
            a, b = self.efind((ta, prf)), self.efind((tb, mp))
            if a != b:
                self._ep[a] = b
            for v in pr:
                a, b = self.hfind((ta, prf, v)), self.hfind((tb, mp, vmap[v]))
                if a != b:
                    self._hp[a] = b
        for v in fa:
            a, b = self.vfind((ta, v)), self.vfind((tb, vmap[v]))
            if a != b:
                self._vp[a] = b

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
    int_b_mapped = {cx_a.efind(r) for r in cx_b.edge_roots() if r not in set(bB)}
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
    T = np.zeros((len(SA), len(SB)), dtype=complex)
    dexp, Dexp = (0.5, 0.5) if half else (1.0, 1.0)
    for jb, sb in enumerate(SB):
        labB = dict(zip(bB, sb))
        lab_int = {aroot[r]: labB[r] for r in consumed}
        wcons = 1.0 + 0j
        for r in consumed:
            wcons *= complex(cat.d[labB[r]]) ** dexp
        wcons *= cat.D2 ** (-Dexp * buried_bdry) * cat.D2 ** (-1.0 * shell_buried)
        for ja, sa in enumerate(SA):
            labA = dict(zip(bA, sa))
            if not all(labA[R] == labB[r] for r, R in retained.items()):
                continue
            lab = dict(labA)
            lab.update(lab_int)
            tot = 0.0 + 0j
            for x in itertools.product(cat.labels, repeat=len(shell_int)):
                lab.update(zip(shell_int, x))
                w = 1.0 + 0j
                for r, xl in zip(shell_int, x):
                    w *= cat.d[xl]
                for tr in shell_roots:
                    w *= cat.sixj(tuple(lab[r] for r in tr))
                    if w == 0.0:
                        break
                tot += w
            T[ja, jb] = wcons * tot
    return T, SB, SA


def half_density_state(cx, cat):
    zv = z_vector(cx, cat)
    S = adm_labelings(cx, cat)
    w = np.zeros(len(S), dtype=complex)
    for j, sig in enumerate(S):
        m = 1.0 + 0j
        for l in sig:
            m *= complex(cat.d[l]) ** 0.5
        w[j] = m * zv[sig]
    return w, S


# ------------------------------------------------- solid torus + shells

def solid_torus(perm):
    cx = Cx()
    cx.add_tet((0, 1, 2, 3))
    cx.add_tet((1, 2, 3, 4), glue_faces=[(1, 2, 3)])
    cx.add_tet((2, 3, 4, 5), glue_faces=[(2, 3, 4)])
    vmap = {3: perm[0], 4: perm[1], 5: perm[2]}
    cx.close_faces((2, frozenset({3, 4, 5})), (0, frozenset({0, 1, 2})), vmap)
    return cx


CLOSURES = list(itertools.permutations((0, 1, 2)))


def torus_with_pillow(perm):
    cx = solid_torus(perm)
    cx.add_tet((0, 1, 3, 6), glue_faces=[(0, 1, 3)])
    cx.add_tet((0, 1, 3, 6), glue_faces=[(0, 1, 6), (0, 3, 6), (1, 3, 6)])
    return cx


def torus_flipped(perm):
    """2-2 Pachner flip on the boundary: tet across faces (013), (023),
    consuming boundary edge 03 and creating a parallel edge 12'."""
    cx = solid_torus(perm)
    cx.add_tet((0, 1, 2, 3), glue_faces=[(0, 1, 3), (0, 2, 3)])
    return cx


# ------------------------------------------------- boundary flags and isos
# (verbatim from fusion_e2_torus_center.py)

def boundary_flags(cx):
    flags = []
    for (ti, f) in cx.boundary_faces():
        for pr in itertools.combinations(sorted(f), 2):
            for v in pr:
                flags.append(((ti, f), frozenset(pr), v))
    fid = {fl: i for i, fl in enumerate(flags)}
    inc = {}
    for (ti, f) in cx.boundary_faces():
        for pr in itertools.combinations(sorted(f), 2):
            inc.setdefault(cx.efind((ti, frozenset(pr))), []).append(
                ((ti, f), frozenset(pr)))
    n = len(flags)
    s0, s1, s2 = [0] * n, [0] * n, [0] * n
    for fl, i in fid.items():
        (tf, fs, v) = fl
        (ti, f) = tf
        s0[i] = fid[(tf, fs, next(w for w in fs if w != v))]
        other_e = next(frozenset(pr) for pr in
                       itertools.combinations(sorted(f), 2)
                       if v in pr and frozenset(pr) != fs)
        s1[i] = fid[(tf, other_e, v)]
        sides = inc[cx.efind((ti, fs))]
        assert len(sides) == 2, "boundary edge not in exactly 2 faces"
        other = sides[0] if sides[1] == (tf, fs) else sides[1]
        (tj, f2), fs2 = other[0], other[1]
        hroot = cx.hfind((ti, fs, v))
        cand = [w for w in fs2 if cx.hfind((tj, fs2, w)) == hroot]
        assert len(cand) == 1, "half-edge matching ambiguous (folded edge?)"
        s2[i] = fid[((tj, f2), fs2, cand[0])]
    return flags, (s0, s1, s2)


def boundary_isos(cx_from, cx_to):
    flagsF, sF = boundary_flags(cx_from)
    flagsT, sT = boundary_flags(cx_to)
    if len(flagsF) != len(flagsT):
        return []
    n = len(flagsF)
    eF = boundary_interface(cx_from)
    eT = boundary_interface(cx_to)
    eidxF = {r: i for i, r in enumerate(eF)}
    eidxT = {r: i for i, r in enumerate(eT)}

    def edge_of(cx, eidx, fl):
        (ti, f), fs, _ = fl
        return eidx[cx.efind((ti, fs))]

    isos, seen = [], set()
    for t0 in range(n):
        m = {0: t0}
        stack, ok = [0], True
        while stack and ok:
            x = stack.pop()
            for sa, sb in zip(sF, sT):
                y, ty = sa[x], sb[m[x]]
                if y in m:
                    if m[y] != ty:
                        ok = False
                        break
                else:
                    m[y] = ty
                    stack.append(y)
        if not ok or len(m) != n or len(set(m.values())) != n:
            continue
        emap, good = {}, True
        for i in range(n):
            a = edge_of(cx_from, eidxF, flagsF[i])
            b = edge_of(cx_to, eidxT, flagsT[m[i]])
            if a in emap and emap[a] != b:
                good = False
                break
            emap[a] = b
        if good and len(emap) == len(eF):
            key = tuple(sorted(emap.items()))
            if key not in seen:
                seen.add(key)
                isos.append(emap)
    return isos


def pulled_states(cat, base_cx, base_S):
    nB = len(boundary_interface(base_cx))
    vecs, tags, iso_counts = [], [], {}
    for perm in CLOSURES:
        cx = solid_torus(perm)
        zv = z_vector(cx, cat)
        isos = boundary_isos(base_cx, cx)
        iso_counts[perm] = len(isos)
        for emap in isos:
            v = np.zeros(len(base_S), dtype=complex)
            ok = True
            for i, sig in enumerate(base_S):
                tsig = [0] * nB
                for bi in range(nB):
                    tsig[emap[bi]] = sig[bi]
                val = zv.get(tuple(tsig))
                if val is None:
                    ok = False
                    break
                v[i] = val
            if ok:
                vecs.append(v)
                tags.append(perm)
    return vecs, tags, iso_counts


# ------------------------------------------------------------------- checks

FAILS = []


def check(tag, ok, detail=""):
    print("%s %-62s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


def near(x, y, tol=1e-12):
    return abs(x - y) < tol


# -- 1. structure pins ---------------------------------------------------------

st = solid_torus((0, 1, 2))
bV, bE, bF = (st.boundary_vertex_roots(), st.boundary_edge_roots(),
              st.boundary_faces())
check("1a solid torus boundary V/E/F = 3/9/6, chi = 0",
      (len(bV), len(bE), len(bF)) == (3, 9, 6)
      and len(bV) - len(bE) + len(bF) == 0)
fl = torus_flipped((0, 1, 2))
bVf, bEf, bFf = (fl.boundary_vertex_roots(), fl.boundary_edge_roots(),
                 fl.boundary_faces())
check("1b 2-2 flip keeps the torus boundary (V/E/F = 3/9/6, edge 03 buried)",
      (len(bVf), len(bEf), len(bFf)) == (3, 9, 6)
      and fl.n_internal_vertices() == 0)

# -- 2. Galois-invariant superselection ----------------------------------------

zF = z_vector(solid_torus((0, 1, 2)), FIB)
zL = z_vector(solid_torus((0, 1, 2)), LY)
S50 = adm_labelings(st, FIB)
suppF = {s for s in S50 if abs(zF[s]) > 1e-12}
suppL = {s for s in S50 if abs(zL[s]) > 1e-12}
check("2a interface 50, support 34 at Fib AND at LY",
      len(S50) == 50 and len(suppF) == 34 and len(suppL) == 34,
      "|S|=%d |suppF|=%d |suppL|=%d" % (len(S50), len(suppF), len(suppL)))
check("2b zero sets IDENTICAL sigma-by-sigma (superselection is arithmetic)",
      suppF == suppL)

# -- 3/4/5/6. fillings, Gram, rank, signature ----------------------------------

def bilinear_gram(cat, base_S, vecs):
    """Fillings paired through the bilinear TV boundary metric: entries are
    TV invariants of the closed doubles (no complex conjugation)."""
    mw = np.array([np.prod([cat.d[l] for l in sig]) for sig in base_S])
    V = np.array(vecs)
    return cat.D2 ** (-3) * (V * mw) @ V.T


results = {}
for cat in (FIB, LY):
    base = solid_torus((0, 1, 2))
    base_S = adm_labelings(base, cat)
    vecs, tags, iso_counts = pulled_states(cat, base, base_S)
    ident = iso_counts[(0, 1, 2)]
    others = sum(v for k, v in iso_counts.items() if k != (0, 1, 2))
    check("3  12 fillings = Aut(B0) orbit (0 isos elsewhere) [%s]" % cat.name,
          ident == 12 and others == 0 and len(vecs) == 12,
          "|Aut|=%d others=%d" % (ident, others))
    G = bilinear_gram(cat, base_S, vecs)
    check("4a Gram real symmetric (bilinear TV doubles)      [%s]" % cat.name,
          np.max(np.abs(G.imag)) < 1e-12
          and np.max(np.abs(G - G.T)) < 1e-12)
    G = G.real
    check("4b diag = TV(S^2 x S^1) = 1 exactly               [%s]" % cat.name,
          np.max(np.abs(np.diag(G) - 1.0)) < 1e-9)
    s3 = 1.0 / cat.D2
    check("4c off-diag S^3 entries = 1/D^2 present (S-move)  [%s]" % cat.name,
          np.any(np.abs(G - s3) < 1e-9), "1/D^2 = %.9f" % s3)
    rank = np.linalg.matrix_rank(np.array(vecs), tol=1e-9)
    check("5  filling span rank = 2 <= |Z(C)| = 4            [%s]" % cat.name,
          rank == 2)
    evs = np.linalg.eigvalsh(G)
    nz = evs[np.abs(evs) > 1e-9]
    want = np.sort([6 * (1 - s3), 6 * (1 + s3)])
    check("6a nonzero Gram eigenvalues = 6(1 -+ 1/D^2)       [%s]" % cat.name,
          len(nz) == 2 and np.max(np.abs(np.sort(nz) - want)) < 1e-9,
          "= %s" % np.round(nz, 6))
    check("6b PHYSICAL SECTOR POSITIVE DEFINITE              [%s]" % cat.name,
          np.min(nz) > 0, "min %.6f" % np.min(nz))
    results[cat.name] = (s3, nz)

sF, sL = results["Fibonacci"][0], results["Lee-Yang"][0]
check("6c Galois certificate: S^3 entries = the two roots of 5x^2 - 5x + 1",
      abs(5 * sF ** 2 - 5 * sF + 1) < 1e-10
      and abs(5 * sL ** 2 - 5 * sL + 1) < 1e-10 and near(sF + sL, 1.0, 1e-10),
      "%.6f + %.6f = 1" % (sF, sL))
check("6d Galois eigenvalue pairing: 6(1-s_F) + 6(1-s_LY) = 6 exactly",
      near(6 * (1 - sF) + 6 * (1 - sL), 6.0, 1e-9))

mwL = np.array([np.prod([LY.d[l] for l in sig]) for sig in S50])
mask = np.array([s in suppL for s in S50])
check("6e ambient metric signature (25, 25) on the 50-dim interface [LY]",
      int((mwL > 0).sum()) == 25 and int((mwL < 0).sum()) == 25)
check("6f ambient signature (18, 16) on the 34-dim support         [LY]",
      int((mwL[mask] > 0).sum()) == 18 and int((mwL[mask] < 0).sum()) == 16)
print("     HEADLINE: rank-2 physical sector PD (eigs 6(1 -+ 0.7236) > 0)")
print("     inside an indefinite ambient: positivity EMERGES on-sector at")
print("     rank 2, extending the sphere-sector finding.")

# -- 7. consistency: uniform full-density metric-adjoint form ------------------

def metric_adjoint_resid(build_b, build_a, cat):
    """T^T M_a Z_a = c M_b Z_b with M = diag(prod d_e); returns (resid, c)."""
    cx_b, cx_a = build_b(), build_a()
    T, SB, SA = transfer_matrix(cx_b, cx_a, cat, half=False)
    za, zb = z_vector(cx_a, cat), z_vector(cx_b, cat)
    va = np.array([za[s] for s in SA])
    vb = np.array([zb[s] for s in SB])
    mwa = np.array([np.prod([cat.d[l] for l in sig]) for sig in SA])
    mwb = np.array([np.prod([cat.d[l] for l in sig]) for sig in SB])
    u, tgt = T.T @ (mwa * va), mwb * vb
    c = (tgt @ u) / (tgt @ tgt)
    resid = np.max(np.abs(u - c * tgt)) / max(np.max(np.abs(u)), 1e-30)
    return resid, c


for cat in (FIB, LY):
    for build, tag in ((torus_with_pillow, "pillow"), (torus_flipped, "2-2 flip")):
        r, c = metric_adjoint_resid(lambda: solid_torus((0, 1, 2)),
                                    lambda: build((0, 1, 2)), cat)
        check("7  metric-adjoint consistency EXACT, %-8s      [%s]"
              % (tag, cat.name),
              r < 1e-12 and near(c, 1.0, 1e-10), "c=%.12f resid %.1e"
              % (c.real, r))

Tfl, _, _ = transfer_matrix(solid_torus((0, 1, 2)), torus_flipped((0, 1, 2)),
                            LY, half=False)
check("7e flip transfer genuinely COMPLEX at LY (Krein dynamics)",
      np.max(np.abs(Tfl.imag)) > 1.0, "max |Im T| = %.4f"
      % np.max(np.abs(Tfl.imag)))

# -- 8. scope controls: where half density does and does not apply -------------

Tp, SBp, SAp = transfer_matrix(solid_torus((0, 1, 2)),
                               torus_with_pillow((0, 1, 2)), LY, half=True)
wb, _ = half_density_state(solid_torus((0, 1, 2)), LY)
wa, _ = half_density_state(torus_with_pillow((0, 1, 2)), LY)
K = Tp.T @ np.outer(wa, wa) @ Tp
nb = wb @ wb
lam = (wb @ K @ wb) / (nb * nb)
resid = np.max(np.abs(K - lam * np.outer(wb, wb)))
check("8a pillow half-density kernel: bilinear exact, lambda = 1  [LY]",
      resid < 1e-10 and near(lam, 1.0, 1e-9),
      "lambda=%.12f resid %.1e" % (lam.real, resid))
check("8b pillow transfer real (consumes nothing): Hermitian form "
      "coincides here", np.max(np.abs(Tp.imag)) < 1e-12)

Tf2, SBf, SAf = transfer_matrix(solid_torus((0, 1, 2)),
                                torus_flipped((0, 1, 2)), LY, half=True)
waf, _ = half_density_state(torus_flipped((0, 1, 2)), LY)
u_bil = Tf2.T @ waf
u_her = Tf2.conj().T @ waf
r_bil = np.max(np.abs(u_bil - ((wb @ u_bil) / (wb @ wb)) * wb)) \
    / max(np.max(np.abs(u_bil)), 1e-30)
r_her = np.max(np.abs(u_her - ((wb.conj() @ u_her)
                               / (wb.conj() @ wb)) * wb)) \
    / max(np.max(np.abs(u_her)), 1e-30)
check("8c flip half-density kernel FAILS both ways (round-7 scope: "
      "half density is 3-1-only)", r_bil > 0.1 and r_her > 0.1,
      "bil %.3f her %.3f" % (r_bil, r_her))

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("LY TORUS VERDICT: superselection is Galois-invariant (identical zero")
print("  sets, support 34 of 50); the filling span is rank 2 <= |Z(LY)| = 4")
print("  with a POSITIVE DEFINITE sector Gram, eigs 6(1 -+ 1/D^2_LY), inside")
print("  an ambient metric of signature (25, 25); and growth consistency")
print("  holds EXACTLY in the uniform full-density metric-adjoint form")
print("  T^T M_a Z_a = M_b Z_b -- a KREIN co-isometry at LY (M indefinite,")
print("  T complex on the flip shell), a Hilbert co-isometry at Fib.")
print("  The torus physical sector is Hilbert-similar (little theorem):")
print("  conserved ghost parity exists trivially on-sector.  The hunt for a")
print("  genuinely indefinite physical sector moves to the Dehn-twist span")
print("  (E3c-conjugate: LY spins are Galois-rotated roots of unity).")
