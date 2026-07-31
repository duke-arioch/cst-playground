"""
fusion_e3b_dyons.py -- Fusion growth systems, experiment E3b:
dyonic (charge + flux) insertions complete the pointed Drinfeld center.

E3a (working/fusion_e3_core_insertion.py) showed that unframed Wilson lines
along the solid-torus core extend the charge span to the conjugation-
symmetric / non-dyonic subsector only: ranks 3/3/7 against center bounds
4/4/16.  The missing sectors are dyons (simultaneous charge AND flux) and,
for Fibonacci, the chiral antisymmetric direction.  E3b implements the dyons
for the pointed categories:

  * charge q: pin the internal core-edge label to q (as in E3a);
  * flux g: a dual line parallel to the core, implemented by TWISTING the
    cocycle condition of the three internal faces pierced by a dual cycle
    that winds once longitudinally (t0 -(017)-> t1 -(047)-> t2 -(347~016,
    the closure face)-> t0): pierced faces require a^b^c = g instead of 0.

Physics check built in: the boundary meridian bounds a disk in the solid
torus crossed once by the flux line, so every supported boundary labeling of
the (q,g) state must carry meridian holonomy exactly g -- verified exactly.

Checks:
  1. construction + pierced-cycle pins (3 internal faces forming a dual
     cycle through the closure).
  2. engine cross-validation: the face-level twisted contraction at zero
     twist reproduces the 6j-based contraction exactly (Z2, Klein), and the
     (q,0) dyons reproduce E3a's pinned-core states.
  3. flux support: supp v_(q,g) = {sigma : meridian holonomy = g}, exactly.
  4. THE MEASUREMENT (pointed T4 completion): the Aut-orbit of the 4/16
     dyon states has rank exactly |Z(Vec_G)| = 4 (Z2) and 16 (Klein).
     Subfamily regressions: charge-only rank 3 (E3a), vacuum-only rank 2
     (E2), Gram PSD, vacuum diagonal = 1.
  5. Fibonacci probe: rotated cone closures searched for boundary isos to
     the base; any found are pulled in; the Fib rank is measured and
     reported honestly (the chiral direction is expected to need a
     Dehn-twisted filling or framed tube action -- E3c if absent here).

numpy only; engine shared by copy with E1/E2/E3a (cross-validating).
Exit 0 iff all checks pass.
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


def cone_torus_general(perm):
    """Cone-prism solid torus closed with the disk rotated/reflected by perm
    (a permutation of (0,1,2) applied to the top labels 3,4,5)."""
    cx = Cx()
    cx.add_tet((0, 1, 6, 7))
    cx.add_tet((0, 1, 4, 7), glue_faces=[(0, 1, 7)])
    cx.add_tet((0, 3, 4, 7), glue_faces=[(0, 4, 7)])
    cx.add_tet((1, 2, 6, 7), glue_faces=[(1, 6, 7)])
    cx.add_tet((1, 2, 5, 7), glue_faces=[(1, 2, 7)])
    cx.add_tet((1, 4, 5, 7), glue_faces=[(1, 5, 7), (1, 4, 7)])
    cx.add_tet((0, 2, 6, 7), glue_faces=[(2, 6, 7), (0, 6, 7)])
    cx.add_tet((0, 2, 5, 7), glue_faces=[(0, 2, 7), (2, 5, 7)])
    cx.add_tet((0, 3, 5, 7), glue_faces=[(0, 5, 7), (0, 3, 7)])
    vmap = {3: perm[0], 4: perm[1], 5: perm[2], 7: 6}
    tops = [(2, frozenset({3, 4, 7})), (5, frozenset({4, 5, 7})),
            (8, frozenset({3, 5, 7}))]
    bottoms = {frozenset({0, 1, 6}): (0, frozenset({0, 1, 6})),
               frozenset({1, 2, 6}): (3, frozenset({1, 2, 6})),
               frozenset({0, 2, 6}): (6, frozenset({0, 2, 6}))}
    for slot in tops:
        img = frozenset(vmap[v] for v in slot[1])
        cx.close_faces(slot, bottoms[img], vmap)
    return cx


PIERCED = [(0, frozenset({0, 1, 7})), (1, frozenset({0, 4, 7})),
           (2, frozenset({3, 4, 7}))]


def canonical_faces(cx):
    """One representative per face (glued pairs collapsed), with edge roots."""
    seen, out = set(), []
    for ti, vs in enumerate(cx.tets):
        for f in cx.tet_faces(vs):
            slot = (ti, f)
            rep = min(slot, cx.glued[slot]) if slot in cx.glued else slot
            if rep in seen:
                continue
            seen.add(rep)
            roots = tuple(cx.efind((rep[0], frozenset(pr)))
                          for pr in itertools.combinations(sorted(rep[1]), 2))
            out.append((rep, roots, slot in cx.glued))
    return out


def contract_pointed(cx, cat, pinned=None, twists=None):
    """Face-level contraction for pointed (xor) categories with optional
    pinned internal edges (charge lines) and per-face cocycle twists
    (flux lines).  twists: {face_slot: g}; each pierced face requires
    a ^ b ^ c = g."""
    pinned = pinned or {}
    tw = {}
    for slot, g in (twists or {}).items():
        rep = min(slot, cx.glued[slot]) if slot in cx.glued else slot
        tw[rep] = tw.get(rep, 0) ^ g
    b = boundary_interface(cx)
    internal = [r for r in cx.edge_roots()
                if r not in set(b) and r not in pinned]
    vi = cx.n_internal_vertices()
    pos = {r: i for i, r in enumerate(internal)}
    faces = []
    for rep, roots, is_int in canonical_faces(cx):
        deps = [pos[r] for r in roots if r in pos]
        faces.append((max(deps) + 1 if deps else 0, roots,
                      tw.get(rep, 0)))
    ready = [[] for _ in range(len(internal) + 1)]
    for lvl, roots, g in faces:
        ready[lvl].append((roots, g))
    out = {}
    for sig in adm_labelings(cx, cat):
        lab = dict(zip(b, sig))
        lab.update(pinned)
        ok0 = all(lab[a] ^ lab[bb] ^ lab[c] == g
                  for (a, bb, c), g in ready[0])
        if not ok0:
            out[sig] = 0.0
            continue

        def rec(k):
            if k == len(internal):
                return 1.0
            tot = 0.0
            r = internal[k]
            for x in cat.labels:
                lab[r] = x
                if all(lab[a] ^ lab[bb] ^ lab[c] == g
                       for (a, bb, c), g in ready[k + 1]):
                    tot += rec(k + 1)
            del lab[r]
            return tot

        out[sig] = rec(0) * cat.D2 ** (-vi)
    return out


def meridian_hol(cx, sig):
    """xor holonomy around the boundary meridian (the disk boundary)."""
    b = boundary_interface(cx)
    idx = {r: i for i, r in enumerate(b)}
    hol = 0
    for slot in ((0, frozenset({0, 1})), (3, frozenset({1, 2})),
                 (6, frozenset({0, 2}))):
        hol ^= sig[idx[cx.efind(slot)]]
    return hol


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


# -- 1. cone-torus construction and the pierced dual cycle -------------------

ct = cone_torus()
bE = ct.boundary_edge_roots()
bV = ct.boundary_vertex_roots()
bf = ct.boundary_faces()
core = core_root(ct)
check("1a cone torus: 9 tets, boundary 3/9/6, core internal loop",
      len(ct.tets) == 9 and (len(bV), len(bE), len(bf)) == (3, 9, 6)
      and core not in set(bE)
      and len({ct.vfind((0, v)) for v in (6, 7)}) == 1)

pier_ok = all(p in ct.glued for p in PIERCED)
ends = []
for p in PIERCED:
    q = ct.glued[p]
    ends.append(frozenset((p[0], q[0])))
cycle_ok = ends == [frozenset((0, 1)), frozenset((1, 2)), frozenset((2, 0))]
check("1b pierced faces internal, dual cycle t0-t1-t2-t0", pier_ok and cycle_ok)
closure_crossed = any(frozenset(ct.glued[p][1]) != p[1] for p in PIERCED)
check("1c cycle crosses the closure once (longitudinal winding)",
      closure_crossed)

autos = boundary_isos(ct, ct)
check("1d genuine Aut(cone boundary) = 12", len(autos) == 12,
      "got %d" % len(autos))

# -- 2. engine cross-validation ----------------------------------------------

for cat in (Z2, KLEIN):
    a6 = contract(ct, cat)
    af = contract_pointed(ct, cat)
    dev = max(abs(a6[s] - af[s]) for s in a6)
    check("2a face-level == 6j-level contraction    [%s]" % cat.name,
          dev < 1e-12, "max dev %.1e" % dev)
    for q in cat.labels[:2]:
        p6 = contract(ct, cat, pinned={core: q})
        pf = contract_pointed(ct, cat, pinned={core: q})
        dev = max(abs(p6[s] - pf[s]) for s in p6)
        check("2b (q=%d,g=0) dyon == E3a pinned core    [%s]" % (q, cat.name),
              dev < 1e-12, "max dev %.1e" % dev)

# -- 3/4. dyon families and the pointed T4 completion ------------------------

for cat in (Z2, KLEIN):
    base_S = adm_labelings(ct, cat)
    nB = len(boundary_interface(ct))

    dyons = {}
    for q in cat.labels:
        for g in cat.labels:
            tw = {p: g for p in PIERCED}
            dyons[(q, g)] = contract_pointed(ct, cat, pinned={core: q},
                                             twists=tw)

    # flux support = meridian holonomy sector, exactly
    ok_sup, ok_nonzero = True, True
    for (q, g), vd in dyons.items():
        nz = [s for s in base_S if vd[s] != 0.0]
        if not nz:
            ok_nonzero = False
        if any(meridian_hol(ct, s) != g for s in nz):
            ok_sup = False
    check("3a every dyon state is nonzero            [%s]" % cat.name,
          ok_nonzero)
    check("3b supp v_(q,g) = {meridian hol = g}      [%s]" % cat.name,
          ok_sup)

    # families
    vac = contract_pointed(ct, cat)
    fam_vac = [pull(vac, base_S, em, nB) for em in autos]
    G0 = metric_gram(cat, base_S, fam_vac)
    r0, _ = gram_rank(G0)
    check("4a vacuum-only rank = 2 (E2 regression)   [%s]" % cat.name,
          r0 == 2, "rank=%d" % r0)
    check("4b vacuum diag = TV(S^2xS^1) = 1          [%s]" % cat.name,
          abs(G0[0, 0] - 1.0) < 1e-9, "dev %.1e" % abs(G0[0, 0] - 1.0))

    fam_charge = list(fam_vac)
    for q in cat.labels:
        for em in autos:
            fam_charge.append(pull(dyons[(q, 0)], base_S, em, nB))
    rC, _ = gram_rank(metric_gram(cat, base_S, fam_charge))
    rC_expect = {"Vec_Z2": 3, "Vec_Klein": 7}[cat.name]
    check("4c charge-only rank = %d (E3a regression)  [%s]"
          % (rC_expect, cat.name), rC == rC_expect, "rank=%d" % rC)

    fam = list(fam_vac)
    for (q, g), vd in dyons.items():
        for em in autos:
            fam.append(pull(vd, base_S, em, nB))
    G = metric_gram(cat, base_S, fam)
    r, evs = gram_rank(G)
    check("4d Gram PSD                               [%s]" % cat.name,
          evs[0] > -1e-8 * max(evs[-1], 1.0), "min eig %.2e" % evs[0])
    bound = cat.center_dim
    check("4e DYON RANK = |Z(Vec_G)| = %-2d            [%s]" % (bound, cat.name),
          r == bound, "rank=%d" % r)
    print("     T4 POINTED: vacuum 2 -> charges %d -> dyons %d = center bound"
          " %d  [%s]" % (rC, r, bound, cat.name))

# -- 5. Fibonacci probe: rotated closures ------------------------------------

base_S = adm_labelings(ct, FIB)
nB = len(boundary_interface(ct))
vacF = contract(ct, FIB)
pinF = {a: contract(ct, FIB, pinned={core: a}) for a in FIB.labels}
famF = [pull(vacF, base_S, em, nB) for em in autos]
for a in FIB.labels:
    for em in autos:
        famF.append(pull(pinF[a], base_S, em, nB))

iso_counts = {}
for perm in itertools.permutations((0, 1, 2)):
    if perm == (0, 1, 2):
        continue
    cxp = cone_torus_general(perm)
    isos = boundary_isos(ct, cxp)
    iso_counts[perm] = len(isos)
    if isos:
        vp = contract(cxp, FIB)
        pp = {a: contract(cxp, FIB, pinned={core_root(cxp): a})
              for a in FIB.labels}
        for em in isos:
            famF.append(pull(vp, base_S, em, nB))
            for a in FIB.labels:
                famF.append(pull(pp[a], base_S, em, nB))
print("     rotated/reflected closure iso counts: %s" % iso_counts)
famF = [v for v in famF if v is not None]
GF = metric_gram(FIB, base_S, famF)
rF, evsF = gram_rank(GF)
check("5a Fib Gram PSD", evsF[0] > -1e-8 * max(evsF[-1], 1.0),
      "min eig %.2e" % evsF[0])
check("5b Fib rank measured (>=3, <=4)", 3 <= rF <= 4,
      "rank=%d over %d states" % (rF, len(famF)))
print("     FIB RANK = %d (center bound 4)%s"
      % (rF, "" if rF == 4 else "  -- chiral direction absent: E3c target"))

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("E3b VERDICT: dyonic (charge q + flux g) insertions COMPLETE the")
print("pointed Drinfeld center: rank hits |Z(Vec_G)| exactly (4 for Z2,")
print("16 for Klein), with the flux certified operationally -- supported")
print("boundary labelings of the (q,g) state carry meridian holonomy g,")
print("exactly.  The charge-visibility hierarchy is now fully populated for")
print("pointed categories: diagonal reads (total charge) < unframed lines")
print("(symmetric center) < dyonic lines (full center).  The Fibonacci")
print("chiral direction is reported above; if rank 3, the remaining sector")
print("requires a Dehn-twisted filling or framed tube action (E3c).")
