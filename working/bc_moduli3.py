"""
bc_moduli3.py -- rem:product, ABSTRACT (truncation-free) formulation.

Class space: ALL read classes with precursors of <= 3 elements:
   R = canonical (P poset, per-maximal-element (q, phi))  --  ~1400 classes.
Constraints: the SHIFTER SQUARES, generated abstractly.  For a class R, a
register x, and a shift psi, the commuting square of R's event against the
single-register event at x (shape sigma_x = closed past of x within P,
realizable at a common base configuration -- the realizability lemma) reads
   f[R] + f[(sigma_x; q_x + phi_x, psi)] - f[(sigma_x; q_x, psi)]
        - f[R with q_x -> q_x + psi] = 0.
This is the complete local content of covariance for the register sector:
general squares are checked to be implied (the C<=3 web's square system
annihilates the computed null space).

CLAIM (the register-factorization theorem):  null(shifter squares) equals
   span{ B-indicators on (P, phi) patterns }  +
   span{ h_sigma-coboundary columns, per register shape sigma and value q }.
=> BC + covariance force factorization ACROSS registers into single-register
potential coboundaries (shape-resolved), with the pattern factor B free.
The decorated model = shape-INdependent h = log(cost), B = per-link products:
strictly special points of the forced form.
"""
import sys, itertools, time
from collections import defaultdict
REPO = r"C:\Users\matth\workspaces\aio\cst-playground"
sys.path.insert(0, REPO)
import numpy as np
from fastdp import canon_poset, ideals_and_maxelts
from z4core import face_amp, charge_cost

t0 = time.time()
BETA, GAMMA = 1.1, 0.7
GATES = []
def gate(name, ok, detail=""):
    GATES.append((name, bool(ok), detail))
    print(("  PASS " if ok else "  FAIL ") + name + ("" if not detail else f"  [{detail}]"))

# ---------------- P-shapes: poset classes on 1..3 elements ------------------
def all_posets(n):
    """canonical poset masks on n elements."""
    out = set()
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j]
    for bits in range(1 << len(pairs)):
        rel = {p for k, p in enumerate(pairs) if (bits >> k) & 1}
        ok = True
        for (a, b) in rel:
            if (b, a) in rel:
                ok = False; break
            for (c, d) in rel:
                if b == c and (a, d) not in rel:
                    ok = False; break
            if not ok: break
        if not ok:
            continue
        m = 0
        for (i, j) in rel:
            m |= 1 << (i * n + j)
        out.add(canon_poset(m, n)[0])
    return sorted(out)

PSHAPES = [(n, m) for n in (1, 2, 3) for m in all_posets(n)]
def maxels(n, mask):
    return [x for x in range(n) if not any((mask >> (x * n + j)) & 1 for j in range(n))]

def down_closure(mask, n, x):
    out = {x}
    changed = True
    while changed:
        changed = False
        for i in range(n):
            if i not in out and any((mask >> (i * n + j)) & 1 for j in out):
                out.add(i); changed = True
    return out

def sub_poset_class(mask, n, els):
    els = sorted(els)
    k = len(els)
    pos = {e: i for i, e in enumerate(els)}
    m2 = 0
    for i in els:
        for j in els:
            if (mask >> (i * n + j)) & 1:
                m2 |= 1 << (pos[i] * k + pos[j])
    return canon_poset(m2, k)[0], k

# ---------------- classes: canonical (P, per-max (q,phi)) -------------------
def canon_class(n, mask, assign):
    """assign: dict max-el -> (q, phi). canonicalize under Aut(P)."""
    _c, _p, auts = canon_poset(mask, n)
    best = None
    for a in auts:
        t = tuple(sorted((a[x], qp) for x, qp in assign.items()))
        if best is None or t < best:
            best = t
    return (n, mask, best)

CLASSES = {}
CLS_META = []          # (n, mask, assign-dict canonical rep)
def cls_id(n, mask, assign):
    key = canon_class(n, mask, assign)
    if key not in CLASSES:
        CLASSES[key] = len(CLS_META)
        # store the canonical representative assignment
        rep = {x: qp for (x, qp) in key[2]}
        CLS_META.append((n, mask, rep))
    return CLASSES[key]

GREG = ("greg",)
for (n, mask) in PSHAPES:
    M = maxels(n, mask)
    for qs in itertools.product(range(4), repeat=len(M)):
        for ps in itertools.product(range(4), repeat=len(M)):
            cls_id(n, mask, {x: (q, p) for x, q, p in zip(M, qs, ps)})
NC = len(CLS_META)
print(f"  abstract classes (P <= 3): {NC}")

# ---------------- abstract shifter-square rows ------------------------------
rows = []
seen_rows = set()
for cid in range(NC):
    n, mask, rep = CLS_META[cid]
    for x, (qx, phx) in rep.items():
        sig_mask, sig_n = sub_poset_class(mask, n, down_closure(mask, n, x))
        sig_top = maxels(sig_n, sig_mask)
        assert len(sig_top) == 1
        for psi in range(4):
            i1 = cid
            i2 = cls_id(sig_n, sig_mask, {sig_top[0]: (qx, psi)})           # shifter before
            j2 = cls_id(sig_n, sig_mask, {sig_top[0]: ((qx + phx) % 4, psi)})  # shifter after e
            rep2 = dict(rep); rep2[x] = ((qx + psi) % 4, phx)
            j1 = cls_id(n, mask, rep2)                                       # e after shifter
            key = (i1, j2, i2, j1)
            if i1 == j1 and i2 == j2:
                continue
            if key in seen_rows:
                continue
            seen_rows.add(key)
            rows.append(key)
NC = len(CLS_META)   # may have grown (it should not; classes are closed)
A = np.zeros((len(rows), NC))
for r, (i1, j2, i2, j1) in enumerate(rows):
    A[r, i1] += 1; A[r, j2] += 1; A[r, i2] -= 1; A[r, j1] -= 1
print(f"  shifter-square rows: {len(rows)}; classes after closure: {NC}")
gate("class space closed under shifts (no growth)", NC == len(CLASSES))

rkA = int(np.linalg.matrix_rank(A, tol=1e-9))
dim_S = NC - rkA
print(f"  dim null(shifter squares) = {dim_S}")

# ---------------- span: B-patterns + h_sigma coboundaries -------------------
PIDX = {}
def pattern_of(cid):
    n, mask, rep = CLS_META[cid]
    _c, _p, auts = canon_poset(mask, n)
    best = None
    for a in auts:
        t = tuple(sorted((a[x], qp[1]) for x, qp in rep.items()))
        best = t if best is None or t < best else best
    return (n, mask, best)

SIG = {}
cols = []
pat_of = []
for cid in range(NC):
    pat_of.append(PIDX.setdefault(pattern_of(cid), len(PIDX)))
for pid in range(len(PIDX)):
    col = np.zeros(NC)
    for cid in range(NC):
        if pat_of[cid] == pid:
            col[cid] = 1.0
    cols.append(col)
for cid in range(NC):
    n, mask, rep = CLS_META[cid]
    for x in rep:
        sig = sub_poset_class(mask, n, down_closure(mask, n, x))
        SIG.setdefault(sig, len(SIG))
for sig, si in sorted(SIG.items(), key=lambda kv: kv[1]):
    for qv in range(4):
        col = np.zeros(NC)
        for cid in range(NC):
            n, mask, rep = CLS_META[cid]
            acc = 0.0
            for x, (qx, phx) in rep.items():
                if sub_poset_class(mask, n, down_closure(mask, n, x)) == sig:
                    acc += (1.0 if (qx + phx) % 4 == qv else 0.0) \
                         - (1.0 if qx == qv else 0.0)
            col[cid] = acc
        cols.append(col)
B = np.array(cols).T
rB = int(np.linalg.matrix_rank(B, tol=1e-9))
print(f"  span: {len(PIDX)} patterns + {len(SIG)} shapes x 4 = {B.shape[1]} cols, rank {rB}")

gate("span satisfies all shifter squares", np.abs(A @ B).max() < 1e-12,
     f"{np.abs(A @ B).max():.1e}")
gate("REGISTER-FACTORIZATION THEOREM: dim null == rank span",
     dim_S == rB, f"{dim_S} vs {rB}")

# ---------------- model membership + freedom witnesses ----------------------
mv = np.zeros(NC)
for cid in range(NC):
    n, mask, rep = CLS_META[cid]
    w = 0.0
    for x, (qx, phx) in rep.items():
        w += np.log(abs(face_amp(phx, BETA)))
        w += np.log(charge_cost((qx + phx) % 4, GAMMA) / charge_cost(qx, GAMMA))
    # new-element cost: q_new = sum of phis (pattern data, absorbable in B)
    qn = sum(qp[1] for qp in rep.values()) % 4
    w += np.log(charge_cost(qn, GAMMA))
    mv[cid] = w
gate("decorated model satisfies all shifter squares", np.abs(A @ mv).max() < 1e-10,
     f"{np.abs(A @ mv).max():.1e}")
x_, *_ = np.linalg.lstsq(B, mv, rcond=None)
gate("decorated model lies in the span", np.abs(B @ x_ - mv).max() < 1e-10,
     f"{np.abs(B @ x_ - mv).max():.1e}")
# freedom witness 1: generic joint-pattern B (correlated phi reads)
rng = np.random.default_rng(4)
jb = np.array([rng.standard_normal() for _ in range(len(PIDX))])
gate("joint-pattern B free (per-link factorization NOT forced)",
     np.abs(A @ jb[pat_of]).max() < 1e-12)
# freedom witness 2: shape-DEPENDENT potentials (h_sigma differing by shape)
hw = np.zeros(NC)
target_sig = sorted(SIG)[len(SIG) // 2]
for cid in range(NC):
    n, mask, rep = CLS_META[cid]
    for x, (qx, phx) in rep.items():
        if sub_poset_class(mask, n, down_closure(mask, n, x)) == target_sig:
            hw[cid] += float((qx + phx) % 4) - float(qx)   # h(q) = q on one shape only
gate("shape-dependent potentials allowed (h_sigma need not be universal)",
     np.abs(A @ hw).max() < 1e-12)

# ---------------- cross-check: web squares are implied ----------------------
# the C<=3 web's general squares (bc_moduli2) must annihilate null(A).
# rebuild them quickly, mapped into this class space.
def canon_config(n, mask, links):
    cmask, p0, auts = canon_poset(mask, n)
    base = [(p0[x], p0[y], phi) for (x, y, phi) in links]
    best = None
    for a in auts:
        rl = tuple(sorted((a[x], a[y], phi) for (x, y, phi) in base))
        if best is None or rl < best:
            best = rl
    return (n, cmask, frozenset(best))

def charges(n, links):
    q = [0] * n
    for (xx, yy, phi) in links:
        q[xx] = (q[xx] + phi) % 4
        q[yy] = (q[yy] + phi) % 4
    return q

def grow_events(n, mask, links):
    out = []
    for S, M in ideals_and_maxelts(mask, n):
        for phis in itertools.product(range(4), repeat=len(M)):
            out.append((S, tuple(M), phis))
    return out

def apply_event(n, mask, links, ev):
    S, M, phis = ev
    cm = 0
    for i in range(n):
        for j in range(n):
            if (mask >> (i * n + j)) & 1:
                cm |= 1 << (i * (n + 1) + j)
    s = S
    while s:
        xx = (s & -s).bit_length() - 1
        cm |= 1 << (xx * (n + 1) + n)
        s &= s - 1
    return n + 1, cm, frozenset(set(links) | {(xx, n, phi) for xx, phi in zip(M, phis)})

def event_cls(n, mask, links, ev):
    S, M, phis = ev
    if S == 0:
        return None                      # gregarious: no registers, B-only
    els = sorted(i for i in range(n) if (S >> i) & 1)
    k = len(els)
    pos = {e: i for i, e in enumerate(els)}
    m2 = 0
    for i in els:
        for j in els:
            if (mask >> (i * n + j)) & 1:
                m2 |= 1 << (pos[i] * k + pos[j])
    cmask, perm, _au = canon_poset(m2, k)
    q = charges(n, links)
    assign = {}
    for xx, phi in zip(M, phis):
        assign[perm[pos[xx]]] = (q[xx], phi)
    return cls_id(k, cmask, assign)

configs = {canon_config(1, 0, frozenset())}
frontier = list(configs)
for _ in range(2):
    nxt = []
    for key in frontier:
        n, mask, links = key
        for ev in grow_events(n, mask, links):
            k2 = canon_config(*apply_event(n, mask, links, ev))
            if k2 not in configs:
                configs.add(k2); nxt.append(k2)
    frontier = nxt

null_mask = np.linalg.svd(A, full_matrices=True)[2][rkA:, :]   # null basis rows
worst = 0.0
nweb = 0
for (n, mask, links) in sorted(configs):
    evs = grow_events(n, mask, links)
    for a_i in range(len(evs)):
        for b_i in range(a_i + 1, len(evs)):
            e1, e2 = evs[a_i], evs[b_i]
            c1 = event_cls(n, mask, links, e1)
            c2 = event_cls(n, mask, links, e2)
            n1, m1, l1 = apply_event(n, mask, links, e1)
            n2, m2, l2 = apply_event(n, mask, links, e2)
            d2 = event_cls(n1, m1, l1, e2)
            d1 = event_cls(n2, m2, l2, e1)
            row = np.zeros(NC)
            for cc, sgn in ((c1, +1), (d2, +1), (c2, -1), (d1, -1)):
                if cc is not None:
                    row[cc] += sgn
            if np.any(row):
                worst = max(worst, np.abs(null_mask @ row).max())
                nweb += 1
gate(f"ALL general web squares ({nweb}) implied by the shifter system",
     worst < 1e-8, f"max violation {worst:.1e}")

print(f"\n(total {time.time()-t0:.1f} s)")
print("ALL GATES:", all(ok for _n, ok, _d in GATES))
for nm, ok, dt in GATES:
    if not ok:
        print("  FAILED:", nm, dt)
