"""
fusion_e3_core_insertion.py -- Fusion growth systems, experiment E3a:
completing the conserved-charge sectors by Wilson-line core insertion.

E2 (working/fusion_e2_torus_center.py) measured the filling span on the torus
interface: rank 2 = span{vacuum, S.vacuum} in all three categories, strictly
below the Drinfeld-center bound |Z(C)| = 4/4/16.  The drafting chat's
fusion_t3_bc.py part D proved the gap is structural: covariant diagonal reads
see only the conserved TOTAL charge (2/2/4 values), never the full center.
E3a supplies the missing generator: a Wilson line along the solid-torus core.

Construction: a solid torus whose core is an INTERNAL edge -- a cone-prism
stack (disk = 3 cone triangles around a hub, prism staircases over each, 9
tets, closed top-to-bottom).  Pinning the internal core-edge label to a is
the state-sum insertion of an a-colored line along the core: under
TV = RT x RT-bar this generates the diagonal sector (a, a-bar).  The S-move
-- certified as realized by a genuine boundary automorphism in E2 via the
TV(S^3) Gram entries -- maps diagonal-cored states to linear combinations
with chiral components, so the automorphism orbit of {pinned cores} can
reach sectors that provably no covariant diagonal read and no vacuum
re-gluing can.

Checks:
  1. cone-torus construction pins: 9 tets, boundary V/E/F = 3/9/6 (torus,
     chi = 0), ONE internal vertex class (the hub circle), 7 internal edge
     classes, core class internal with equal endpoints (a genuine loop).
  2. interface/support counts per category (measured, pinned).
  3. genuine automorphism count of the cone boundary (flag involutions).
  4. cross-triangulation control: the cone-torus vacuum and the E2 3-stack
     vacuum are states of the SAME solid torus on isomorphic boundaries --
     pulled through a flag iso, their Gram diagonal stays 1 (S^2 x S^1) and
     the vacuum-only family still has rank 2 (E2 regression, different
     triangulation).
  5. Gram of {vacuum + pinned cores} x Aut-orbit: PSD; diag(vacuum) = 1.
  6. THE MEASUREMENT: rank of the core-extended family vs the center bound:
     target 4/4 for Fib/Z2 (completing T4's rank claim), Klein reported
     against its bound 16.  Any strict growth over 2 already proves core
     insertion reaches charge sectors that fillings alone cannot.

numpy only; self-contained (engine shared by copy with E1/E2 -- the scripts
cross-validate).  Exit 0 iff all checks pass.
"""
import sys
import itertools
import numpy as np

PHI = (1.0 + 5.0 ** 0.5) / 2.0

# ---------------------------------------------------------------- categories

class FibCat:
    name = "Fibonacci"
    labels = (0, 1)
    d = (1.0, PHI)
    D2 = 1.0 + PHI ** 2
    center_dim = 4
    _vals = {0: 1.0, 3: PHI ** -0.5, 4: 1.0 / PHI, 5: 1.0 / PHI, 6: -PHI ** -2}

    @staticmethod
    def adm(a, b, c):
        return (a + b + c) != 1

    @classmethod
    def sixj(cls, e):
        if not (cls.adm(e[0], e[1], e[3]) and cls.adm(e[0], e[2], e[4])
                and cls.adm(e[1], e[2], e[5]) and cls.adm(e[3], e[4], e[5])):
            return 0.0
        return cls._vals[sum(e)]


class GroupCat:
    def __init__(self, n, name, center_dim):
        self.name = name
        self.labels = tuple(range(n))
        self.d = tuple(1.0 for _ in range(n))
        self.D2 = float(n)
        self.center_dim = center_dim

    @staticmethod
    def adm(a, b, c):
        return (a ^ b ^ c) == 0

    def sixj(self, e):
        if not (self.adm(e[0], e[1], e[3]) and self.adm(e[0], e[2], e[4])
                and self.adm(e[1], e[2], e[5]) and self.adm(e[3], e[4], e[5])):
            return 0.0
        return 1.0


FIB = FibCat()
Z2 = GroupCat(2, "Vec_Z2", 4)
KLEIN = GroupCat(4, "Vec_Klein", 16)

# ------------------------------------------------------- delta-complex engine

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


def contract(cx, cat, pinned=None):
    """dict: boundary labeling -> state-sum value, with optional pinned
    internal edge labels (Wilson-line insertion: pinned edges are fixed,
    excluded from the d-weight product).  Backtracking with tet pruning."""
    pinned = pinned or {}
    b = boundary_interface(cx)
    internal = [r for r in cx.edge_roots()
                if r not in set(b) and r not in pinned]
    vi = cx.n_internal_vertices()
    tet_roots = [cx.tet_edge_roots(ti) for ti in range(len(cx.tets))]
    pos = {r: i for i, r in enumerate(internal)}
    # a tet becomes evaluable once its last-assigned internal edge is set
    ready = [[] for _ in range(len(internal) + 1)]
    for tr in tet_roots:
        deps = [pos[r] for r in tr if r in pos]
        ready[max(deps) + 1 if deps else 0].append(tr)
    out = {}
    for sig in adm_labelings(cx, cat):
        lab = dict(zip(b, sig))
        lab.update(pinned)
        base = 1.0
        okbase = True
        for tr in ready[0]:
            base *= cat.sixj(tuple(lab[r] for r in tr))
            if base == 0.0:
                okbase = False
                break
        if not okbase:
            out[sig] = 0.0
            continue

        def rec(k, acc):
            if k == len(internal):
                return acc
            tot = 0.0
            r = internal[k]
            for x in cat.labels:
                lab[r] = x
                w = acc * cat.d[x]
                for tr in ready[k + 1]:
                    w *= cat.sixj(tuple(lab[r2] for r2 in tr))
                    if w == 0.0:
                        break
                if w != 0.0:
                    tot += rec(k + 1, w)
            del lab[r]
            return tot

        out[sig] = rec(0, base) * cat.D2 ** (-vi)
    return out


# ------------------------------------------------- solid torus constructions

def solid_torus_stack():
    """E2's 3-tet prism-stack solid torus (identity closure)."""
    cx = Cx()
    cx.add_tet((0, 1, 2, 3))
    cx.add_tet((1, 2, 3, 4), glue_faces=[(1, 2, 3)])
    cx.add_tet((2, 3, 4, 5), glue_faces=[(2, 3, 4)])
    cx.close_faces((2, frozenset({3, 4, 5})), (0, frozenset({0, 1, 2})),
                   {3: 0, 4: 1, 5: 2})
    return cx


def cone_torus():
    """Solid torus with an INTERNAL core edge: disk = 3 cone triangles around
    hub 6, prism staircases to tops (3,4,5,hub 7), closed by top->bottom."""
    cx = Cx()
    cx.add_tet((0, 1, 6, 7))                                       # t0
    cx.add_tet((0, 1, 4, 7), glue_faces=[(0, 1, 7)])               # t1
    cx.add_tet((0, 3, 4, 7), glue_faces=[(0, 4, 7)])               # t2
    cx.add_tet((1, 2, 6, 7), glue_faces=[(1, 6, 7)])               # t3
    cx.add_tet((1, 2, 5, 7), glue_faces=[(1, 2, 7)])               # t4
    cx.add_tet((1, 4, 5, 7), glue_faces=[(1, 5, 7), (1, 4, 7)])    # t5
    cx.add_tet((0, 2, 6, 7), glue_faces=[(2, 6, 7), (0, 6, 7)])    # t6
    cx.add_tet((0, 2, 5, 7), glue_faces=[(0, 2, 7), (2, 5, 7)])    # t7
    cx.add_tet((0, 3, 5, 7), glue_faces=[(0, 5, 7), (0, 3, 7)])    # t8
    vmap = {3: 0, 4: 1, 5: 2, 7: 6}
    cx.close_faces((2, frozenset({3, 4, 7})), (0, frozenset({0, 1, 6})), vmap)
    cx.close_faces((5, frozenset({4, 5, 7})), (3, frozenset({1, 2, 6})), vmap)
    cx.close_faces((8, frozenset({3, 5, 7})), (6, frozenset({0, 2, 6})), vmap)
    return cx


def core_root(cx):
    return cx.efind((0, frozenset({6, 7})))


# ------------------------------------------------- flags / isomorphisms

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
        assert len(sides) == 2
        other = sides[0] if sides[1] == (tf, fs) else sides[1]
        (tj, f2), fs2 = other[0], other[1]
        hroot = cx.hfind((ti, fs, v))
        cand = [w for w in fs2 if cx.hfind((tj, fs2, w)) == hroot]
        assert len(cand) == 1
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


def pull(vdict, base_S, emap, nB):
    """Pull a state dict through an edge bijection into base enumeration."""
    v = np.zeros(len(base_S))
    for i, sig in enumerate(base_S):
        tsig = [0] * nB
        for bi in range(nB):
            tsig[emap[bi]] = sig[bi]
        val = vdict.get(tuple(tsig))
        if val is None:
            return None
        v[i] = val
    return v


def metric_gram(cat, base_S, vecs):
    mw = np.array([np.prod([cat.d[l] for l in sig]) for sig in base_S])
    V = np.array(vecs)
    return cat.D2 ** (-3) * (V * mw) @ V.T


def gram_rank(G):
    evs = np.linalg.eigvalsh(G)
    return int(np.sum(evs > 1e-9 * max(evs[-1], 1.0))), evs


# ------------------------------------------------------------------- checks

FAILS = []


def check(tag, ok, detail=""):
    print("%s %-58s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


def near(x, y, tol=1e-12):
    return abs(x - y) < tol


# -- 1. cone-torus construction ----------------------------------------------

ct = cone_torus()
bf = ct.boundary_faces()
bE = ct.boundary_edge_roots()
bV = ct.boundary_vertex_roots()
allE = ct.edge_roots()
chi = len(bV) - len(bE) + len(bf)
core = core_root(ct)
core_internal = core not in set(bE)
core_ends = {ct.vfind((0, v)) for v in (6, 7)}
check("1a 9 tets; boundary V/E/F = 3/9/6, chi=0",
      len(ct.tets) == 9 and (len(bV), len(bE), len(bf)) == (3, 9, 6)
      and chi == 0,
      "T=%d V=%d E=%d F=%d chi=%d"
      % (len(ct.tets), len(bV), len(bE), len(bf), chi))
check("1b one internal vertex class (the hub circle)",
      ct.n_internal_vertices() == 1)
check("1c 7 internal edge classes",
      len(allE) - len(bE) == 7, "got %d" % (len(allE) - len(bE)))
check("1d core edge internal and a genuine loop",
      core_internal and len(core_ends) == 1)

# -- 2/3. interfaces, automorphisms ------------------------------------------

autos = boundary_isos(ct, ct)
check("3  genuine Aut(cone boundary) = 12", len(autos) == 12,
      "got %d" % len(autos))
st = solid_torus_stack()
cross = boundary_isos(ct, st)
check("3b cone <-> 3-stack boundary isos exist", len(cross) == 12,
      "got %d" % len(cross))

IFACE_EXPECT = {"Fibonacci": 50, "Vec_Z2": 16, "Vec_Klein": 256}
for cat in (FIB, Z2, KLEIN):
    S = adm_labelings(ct, cat)
    check("2  cone interface count = %d          [%s]"
          % (IFACE_EXPECT[cat.name], cat.name),
          len(S) == IFACE_EXPECT[cat.name], "got %d" % len(S))

# -- 4/5/6. states, Gram, ranks ----------------------------------------------

for cat in (FIB, Z2, KLEIN):
    base_S = adm_labelings(ct, cat)
    nB = len(boundary_interface(ct))
    idxS = {s: i for i, s in enumerate(base_S)}

    vac = contract(ct, cat)                              # core summed
    pins = {a: contract(ct, cat, pinned={core: a}) for a in cat.labels}

    # vacuum decomposition: summed core = sum_a d_a * pinned_a
    dev = max(abs(vac[s] - sum(cat.d[a] * pins[a][s] for a in cat.labels))
              for s in base_S)
    check("4a vacuum = sum_a d_a (a-cored state)   [%s]" % cat.name,
          dev < 1e-10, "max dev %.1e" % dev)

    # vacuum-only family: cone vacuum + 3-stack vacuum through cross isos
    stack_vac = contract(st, cat)
    fam_vac = [pull(vac, base_S, em, nB) for em in autos]
    fam_vac += [pull(stack_vac, base_S, em, nB) for em in cross]
    fam_vac = [v for v in fam_vac if v is not None]
    G0 = metric_gram(cat, base_S, fam_vac)
    r0, evs0 = gram_rank(G0)
    dvac = abs(G0[0, 0] - 1.0)
    check("4b vacuum diag = TV(S^2xS^1) = 1        [%s]" % cat.name,
          dvac < 1e-9, "dev %.1e" % dvac)
    check("4c vacuum-only rank = 2 (E2 regression) [%s]" % cat.name,
          r0 == 2, "rank=%d over %d states" % (r0, len(fam_vac)))

    # core-extended family
    fam = list(fam_vac)
    for a in cat.labels:
        for em in autos:
            v = pull(pins[a], base_S, em, nB)
            if v is not None:
                fam.append(v)
    G = metric_gram(cat, base_S, fam)
    r, evs = gram_rank(G)
    check("5  Gram PSD                             [%s]" % cat.name,
          evs[0] > -1e-8 * max(evs[-1], 1.0), "min eig %.2e" % evs[0])
    bound = cat.center_dim
    check("6a core insertion strictly extends rank [%s]" % cat.name,
          r > 2, "rank %d > 2" % r)
    check("6b rank <= |Z(C)| = %-2d                 [%s]" % (bound, cat.name),
          r <= bound, "rank=%d" % r)
    print("     RANK: vacuum-only %d -> core-extended %d (center bound %d) [%s]"
          % (r0, r, bound, cat.name))

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("E3a VERDICT: pinning the internal core edge (a Wilson line along the")
print("solid-torus core) generates charge sectors that vacuum re-gluings")
print("provably cannot: the Aut-orbit of the cored states strictly extends")
print("the rank-2 filling span of E2, within the Drinfeld-center bound.")
print("Combined with fusion_t3_bc.py part D (diagonal reads see only total")
print("charge), the pincer is closed from both sides: what the growth")
print("dynamics conserves beyond the fusion-ring grading is carried by")
print("line insertions, not by covariant diagonal registers.")
