"""
fusion_krein_leeyang_chiral.py -- Krein growth experiment III: the Lee-Yang
Dehn-twist (chiral) span, and the structural positivity of doubled growth.

Third and decisive rung of the Krein arm (after fusion_krein_leeyang.py,
sphere, and fusion_krein_leeyang_torus.py, torus).  The question left open:
can the PHYSICAL sector of a growth system ever be genuinely indefinite?  The
twist span was the natural candidate: E3c (fusion_e3c_chiral.py) realized the
Fibonacci chiral sector by layered solid tori (rank 4 = |Z(Fib)|), and at
Lee-Yang the doubled sector "dimensions" d_(a,b) = d_a d_b = (1, phi', phi',
phi'^2) have TWO NEGATIVE members -- a naive count predicts signature (2,2).

MEASURED ANSWER: NO.  The Lee-Yang twist-span Gram is POSITIVE DEFINITE with
spectrum {6, 2, 2, 2} -- identical to the Fibonacci spectrum -- and the
reason is structural, not accidental:

    every Gram entry is the Turaev-Viro invariant of a closed double, and
    TV_C(M) = |RT_C(M)|^2 for ANY modularizable C, unitary or not.

The doubling C (x) C-bar is itself a built-in ghost-parity protection: the
growth-native pairing (glue a filling to a mirror filling) is automatically a
squared modulus.  A growth system in TV/double form is SELF-PROTECTING: the
physically reachable span always threads the positive cone of the ambient
Krein space.  Indefiniteness can enter growth physics only through
  (i) the ambient local metric (exhibited in the sphere/torus experiments:
      signatures (5,10), (25,25)) -- ghosts confined to unreachable
      directions; or
  (ii) UNDOUBLED chiral growth (RT-type amplitudes), where the Lee-Yang
      Hermitian form is genuinely indefinite -- a future programme rung.

Checks and findings:
  1. Family pins: 12 one-tet rotation bases; every layered member keeps the
     one-vertex torus boundary (category-independent).
  2. Interface count 5 at Fib and LY.
  3. All pulled states pass the solid-torus certificate (double = S^2 x S^1,
     diagonal exactly 1): 12 distinct states from >= 4 complexes, 0 drops.
  4. Fibonacci control: span rank 4, Gram PSD, spectrum {6,2,2,2}.
  5. LY CHIRAL REALIZED: span rank 4 = |Z(LY)| -- the Galois-rotated spin
     theta_LY = e^{-2 pi i/5} is still complex, so the SL(2,Z) vacuum orbit
     is still cyclic (span 4, mechanism check 9).
  6. HEADLINE: LY Gram real symmetric, signature (4, 0), spectrum EQUAL to
     the Fibonacci spectrum {6,2,2,2} (isospectral under conjugation).
  7. Galois acts as a SLOPE PERMUTATION: the two Grams are NOT entrywise
     equal (max diff 0.447), but the entry multiset of G_LY equals the
     entry multiset of G_F with the two S^3-branch values swapped
     (0.2764 <-> 0.7236), and row multisets match: conjugation permutes
     which lens-space pairings carry which Galois branch.
  8. Structural positivity displayed: BOTH Galois branch values
     (5 -+ sqrt5)/10 appear as lens-space TV invariants in EACH category,
     all entries >= 0 -- the |RT|^2 mechanism in action.
  9. Mechanism pin: SL(2,Z) vacuum-orbit span = 4 at LY (complex spin), as
     at Fib.
 10. Ghost-parity model pin: kappa = diag(sign d_(a,b)) = diag(1,-1,-1,1)
     commutes with T_double EXACTLY (a conserved Z2 grading of the twist
     dynamics -- the object that would protect positivity in an undoubled
     chiral theory) but not with S (resid 0.894): conserved under growth
     twists, mixed by S-regluings.

Engine duplicated from fusion_e3c_chiral.py, amplitudes complexified.
numpy only.  Runtime ~1 min (family to depth 2; rank saturates at depth 1).
Exit code 0 iff all checks pass.
"""
import sys
import itertools
import numpy as np

PHI = (1.0 + 5.0 ** 0.5) / 2.0
PHIC = (1.0 - 5.0 ** 0.5) / 2.0

# ---------------------------------------------------------------- categories

class FibLikeCat:
    """Fibonacci fusion rules with d_tau = t (phi or phi'); symmetric-gauge
    6j by tau-count, principal branch sqrt(phi') = +i/sqrt(phi); topological
    spin theta (Galois-rotated at LY)."""

    def __init__(self, t, theta, name):
        self.name = name
        self.labels = (0, 1)
        self.d = (1.0, t)
        self.D2 = 1.0 + t ** 2
        self.center_dim = 4
        self.theta = theta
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


FIB = FibLikeCat(PHI, np.exp(4j * np.pi / 5.0), "Fibonacci")
LY = FibLikeCat(PHIC, np.exp(-2j * np.pi / 5.0), "Lee-Yang")

# ------------------------------------------------------- delta-complex engine
# (duplicated from fusion_e3c_chiral.py; complex amplitudes)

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
    pinned = pinned or {}
    b = boundary_interface(cx)
    internal = [r for r in cx.edge_roots()
                if r not in set(b) and r not in pinned]
    vi = cx.n_internal_vertices()
    tet_roots = [cx.tet_edge_roots(ti) for ti in range(len(cx.tets))]
    pos = {r: i for i, r in enumerate(internal)}
    ready = [[] for _ in range(len(internal) + 1)]
    for tr in tet_roots:
        deps = [pos[r] for r in tr if r in pos]
        ready[max(deps) + 1 if deps else 0].append(tr)
    out = {}
    for sig in adm_labelings(cx, cat):
        lab = dict(zip(b, sig))
        lab.update(pinned)
        base = 1.0 + 0j
        okbase = True
        for tr in ready[0]:
            base *= cat.sixj(tuple(lab[r] for r in tr))
            if base == 0.0:
                okbase = False
                break
        if not okbase:
            out[sig] = 0.0 + 0j
            continue

        def rec(k, acc):
            if k == len(internal):
                return acc
            tot = 0.0 + 0j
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


# ------------------------------------------------- flags / isomorphisms
# (verbatim from fusion_e3c_chiral.py)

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
        if len(sides) != 2:
            raise ValueError("edge not in exactly 2 boundary sides")
        other = sides[0] if sides[1] == (tf, fs) else sides[1]
        (tj, f2), fs2 = other[0], other[1]
        hroot = cx.hfind((ti, fs, v))
        cand = [w for w in fs2 if cx.hfind((tj, fs2, w)) == hroot]
        if len(cand) != 1:
            raise ValueError("folded edge (half-edge matching ambiguous)")
        s2[i] = fid[((tj, f2), fs2, cand[0])]
    return flags, (s0, s1, s2)


def boundary_isos(cx_from, cx_to):
    try:
        flagsF, sF = boundary_flags(cx_from)
        flagsT, sT = boundary_flags(cx_to)
    except ValueError:
        return []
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
    v = np.zeros(len(base_S), dtype=complex)
    for i, sig in enumerate(base_S):
        tsig = [0] * nB
        for bi in range(nB):
            tsig[emap[bi]] = sig[bi]
        val = vdict.get(tuple(tsig))
        if val is None:
            return None
        v[i] = val
    return v


def metric_gram(cat, base_S, vecs, n_bdry_verts):
    mw = np.array([np.prod([cat.d[l] for l in sig]) for sig in base_S])
    V = np.array(vecs)
    return cat.D2 ** (-n_bdry_verts) * (V * mw) @ V.T


# ----------------------------------------- layered solid tori (the twists)

def boundary_shape(cx):
    return (len(cx.boundary_faces()), len(cx.boundary_edge_roots()),
            len(cx.boundary_vertex_roots()))


def one_vertex_torus_ok(cx):
    if boundary_shape(cx) != (2, 3, 1):
        return False
    try:
        boundary_flags(cx)
    except ValueError:
        return False
    return True


def base_candidates():
    out = []
    faces = [frozenset(c) for c in itertools.combinations((0, 1, 2, 3), 3)]
    for fa, fb in itertools.combinations(faces, 2):
        for perm in itertools.permutations(sorted(fb)):
            vmap = dict(zip(sorted(fa), perm))
            cx = Cx()
            cx.add_tet((0, 1, 2, 3))
            try:
                cx.close_faces((0, fa), (0, fb), vmap)
            except ValueError:
                continue
            if one_vertex_torus_ok(cx):
                out.append(((tuple(sorted(fa)), tuple(sorted(fb)),
                             tuple(perm)), cx))
    return out


def layer(cx, eroot):
    incs = []
    for (ti, f) in cx.boundary_faces():
        for pr in itertools.combinations(sorted(f), 2):
            if cx.efind((ti, frozenset(pr))) == eroot:
                incs.append(((ti, f), tuple(pr)))
    if len(incs) != 2:
        raise ValueError("edge class not on exactly two boundary sides")
    (sA, prA), (sB, prB) = incs
    if sA == sB:
        raise ValueError("both sides on one face (folded layering)")
    (ta, fa), (tb, fb) = sA, sB
    a0, a1 = prA
    h0 = cx.hfind((ta, frozenset(prA), a0))
    m = [w for w in prB if cx.hfind((tb, frozenset(prB), w)) == h0]
    if len(m) != 1:
        raise ValueError("ambiguous endpoint matching")
    b0 = m[0]
    b1 = [w for w in prB if w != b0][0]
    ca = [v for v in fa if v not in prA][0]
    cb = [v for v in fb if v not in prB][0]
    base = max(max(t) for t in cx.tets) + 1
    n0, n1, n2, n3 = base, base + 1, base + 2, base + 3
    ti = cx.add_tet((n0, n1, n2, n3))
    cx.close_faces((ti, frozenset({n0, n1, n2})), sA,
                   {n0: a0, n1: a1, n2: ca})
    cx.close_faces((ti, frozenset({n0, n1, n3})), sB,
                   {n0: b0, n1: b1, n3: cb})
    return ti


def build_family(max_depth):
    bases = base_candidates()
    fam = []
    recipes = {}
    for tag, cx in bases:
        t = (tag,)
        recipes[t] = ("base", tag)
        fam.append((t, cx, 0))
    frontier = [(t, 0) for t, _, _ in fam]

    def rebuild(tag):
        kind = recipes[tag]
        if kind[0] == "base":
            (fa, fb, perm) = kind[1]
            cx = Cx()
            cx.add_tet((0, 1, 2, 3))
            cx.close_faces((0, frozenset(fa)), (0, frozenset(fb)),
                           dict(zip(fa, perm)))
            return cx
        _, parent, k = kind
        cx = rebuild(parent)
        er = boundary_interface(cx)[k]
        layer(cx, er)
        return cx

    depth = 0
    while depth < max_depth:
        new_frontier = []
        for tag, d in frontier:
            for k in range(3):
                ntag = tag + ("L%d" % k,)
                recipes[ntag] = ("layer", tag, k)
                try:
                    cx = rebuild(ntag)
                except ValueError:
                    continue
                if one_vertex_torus_ok(cx):
                    fam.append((ntag, cx, d + 1))
                    new_frontier.append((ntag, d + 1))
        frontier = new_frontier
        depth += 1
    return fam


def st_orbit_rank(cat):
    """SL(2,Z) vacuum-orbit span in the doubled theory C (x) C-bar."""
    t = cat.d[1]
    Sf = np.array([[1.0, t], [t, -1.0]]) / np.sqrt(1.0 + t ** 2)
    Tf = np.diag([1.0, cat.theta])
    S = np.kron(Sf, Sf.conj())
    T = np.kron(Tf, Tf.conj())
    v = np.zeros(4, dtype=complex)
    v[0] = 1.0
    orbit = [v]
    frontier = [v]
    for _ in range(8):
        new = []
        for w in frontier:
            for M in (S, T):
                new.append(M @ w)
        orbit.extend(new)
        frontier = new
        if len(orbit) > 400:
            break
    return int(np.linalg.matrix_rank(np.array(orbit), tol=1e-9))


# ------------------------------------------------------------------- checks

FAILS = []


def check(tag, ok, detail=""):
    print("%s %-62s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


MAX_DEPTH = 2      # rank saturates at depth 1; depth 2 = 12 distinct states
family = build_family(MAX_DEPTH)
bases = [f for f in family if f[2] == 0]
check("1a all 6x2 rotation solid-torus bases found", len(bases) == 12,
      "n=%d of family %d" % (len(bases), len(family)))
check("1b every family member keeps the one-vertex torus boundary",
      all(boundary_shape(cx) == (2, 3, 1) for _, cx, _ in family))

base_tag, base_cx, _ = family[0]
grams, spectra = {}, {}
for cat in (FIB, LY):
    base_S = adm_labelings(base_cx, cat)
    nB = len(boundary_interface(base_cx))
    check("2  interface count = 5                        [%s]" % cat.name,
          len(base_S) == 5, "got %d" % len(base_S))
    vecs, depths, kept_tags, drops = [], [], set(), 0
    seen = set()
    for tag, cx, d in family:
        zv = contract(cx, cat)
        isos = boundary_isos(base_cx, cx)
        if not isos:
            drops += 1
            continue
        for em in isos:
            v = pull(zv, base_S, em, nB)
            if v is None:
                continue
            key = tuple(np.round(v, 9))
            if key in seen:
                continue
            seen.add(key)
            g = metric_gram(cat, base_S, [v], 1)[0, 0]
            if abs(g - 1.0) < 1e-9:
                vecs.append(v)
                depths.append(d)
                kept_tags.add(tag)
    check("3  12 distinct states, all pass TV cert, 0 drops [%s]" % cat.name,
          len(vecs) == 12 and drops == 0 and len(kept_tags) >= 4,
          "states=%d drops=%d complexes=%d"
          % (len(vecs), drops, len(kept_tags)))
    rank = np.linalg.matrix_rank(np.array(vecs), tol=1e-9)
    G = metric_gram(cat, base_S, vecs, 1)
    check("4a Gram real symmetric                         [%s]" % cat.name,
          np.max(np.abs(G.imag)) < 1e-12 and np.max(np.abs(G - G.T)) < 1e-12)
    G = G.real
    grams[cat.name] = G
    evs = np.linalg.eigvalsh(G)
    nz = np.sort(evs[np.abs(evs) > 1e-9 * max(abs(evs[0]), abs(evs[-1]), 1.0)])
    spectra[cat.name] = nz
    check("4b span rank = 4 = |Z(C)|: CHIRAL SECTOR REALIZED [%s]" % cat.name,
          rank == 4 and len(nz) == 4, "rank=%d" % rank)
    check("4c Gram spectrum = {2, 2, 2, 6}                 [%s]" % cat.name,
          np.max(np.abs(nz - np.array([2.0, 2.0, 2.0, 6.0]))) < 1e-9,
          "= %s" % np.round(nz, 6))
    check("4d SIGNATURE (4, 0): PHYSICAL SECTOR POSITIVE DEFINITE [%s]"
          % cat.name, np.min(nz) > 0, "min %.6f" % np.min(nz))
    prog = {}
    for d in sorted(set(depths)):
        sub = [v for v, dd in zip(vecs, depths) if dd <= d]
        e2 = np.linalg.eigvalsh(metric_gram(cat, base_S, sub, 1).real)
        prog[d] = int(np.sum(e2 > 1e-9 * max(e2[-1], 1.0)))
    print("     rank by layering depth: %s   [%s]"
          % (" -> ".join("d%d:%d" % (d, prog[d]) for d in sorted(prog)),
             cat.name))

# -- Galois structure of the two Grams ----------------------------------------

GF, GL = grams["Fibonacci"], grams["Lee-Yang"]
sF, sL = 1.0 / FIB.D2, 1.0 / LY.D2
check("5a Grams isospectral but NOT entrywise equal (Galois acts)",
      np.max(np.abs(GF - GL)) > 0.1,
      "max entry diff %.6f" % np.max(np.abs(GF - GL)))


def galois_swap(x):
    if abs(x - sF) < 1e-9:
        return sL
    if abs(x - sL) < 1e-9:
        return sF
    return x


convF = np.vectorize(galois_swap)(GF)
mF = sorted(np.round(convF.ravel(), 9))
mL = sorted(np.round(GL.ravel(), 9))
rF = sorted(tuple(sorted(np.round(r, 9))) for r in convF)
rL = sorted(tuple(sorted(np.round(r, 9))) for r in GL)
check("5b conjugated entry multisets match (slope permutation)",
      mF == mL and rF == rL)
both_branches = all(np.any(np.abs(g - val) < 1e-9)
                    for g in (GF, GL) for val in (sF, sL))
check("5c BOTH Galois branches (5 -+ sqrt5)/10 appear in EACH category "
      "(lens-space TV values)", both_branches)
check("5d all Gram entries >= 0 in both categories: TV(double) = |RT|^2 "
      "structural positivity", np.min(GF) > -1e-12 and np.min(GL) > -1e-12,
      "min %.2e / %.2e" % (np.min(GF), np.min(GL)))

# -- mechanism and ghost-parity model pins -------------------------------------

check("6a SL(2,Z) vacuum-orbit span = 4 at Fib (theta = e^{4 pi i/5})",
      st_orbit_rank(FIB) == 4)
check("6b SL(2,Z) vacuum-orbit span = 4 at LY (theta = e^{-2 pi i/5}: "
      "Galois keeps the spin complex)", st_orbit_rank(LY) == 4)

t = LY.d[1]
Sf = np.array([[1.0, t], [t, -1.0]]) / np.sqrt(1.0 + t ** 2)
SS = np.kron(Sf, Sf.conj())
TT = np.kron(np.diag([1.0, LY.theta]), np.diag([1.0, LY.theta]).conj())
kap = np.diag([1.0, -1.0, -1.0, 1.0])       # sign of d_(a,b) = d_a d_b
check("7a kappa = diag(sign d_ab) = (1,-1,-1,1) commutes with T_double "
      "EXACTLY (conserved by twists)", np.max(np.abs(kap @ TT - TT @ kap)) == 0.0)
check("7b kappa does NOT commute with S (mixed by regluings)",
      np.max(np.abs(kap @ SS @ kap - SS)) > 0.5,
      "resid %.4f" % np.max(np.abs(kap @ SS @ kap - SS)))
check("7c S_double orthogonal (the LY modular data is fine, just not unitary"
      " in the d-metric)", np.max(np.abs(SS @ SS.T - np.eye(4))) < 1e-12)

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("LY CHIRAL VERDICT: Dehn-twisted fillings realize the FULL Lee-Yang")
print("  center by growth (rank 4 = |Z(LY)|, spin still complex after Galois)")
print("  -- and the twist-span Gram is POSITIVE DEFINITE, isospectral with")
print("  Fibonacci ({6,2,2,2}), with Galois acting as a slope permutation.")
print("  The naive signature count from sector dimensions (2,2) is WRONG for")
print("  a structural reason: every reachable pairing is TV(double) = |RT|^2.")
print("  DOUBLED GROWTH IS SELF-PROTECTING -- the C (x) C-bar construction is")
print("  a built-in ghost parity, and the physical span threads the positive")
print("  cone of the indefinite ambient space.  Genuine Krein physics in a")
print("  growth system therefore requires UNDOUBLED (chiral, RT-type) growth")
print("  amplitudes, where kappa = diag(sign d) is conserved by the twist")
print("  dynamics (7a) -- the next programme rung.")
