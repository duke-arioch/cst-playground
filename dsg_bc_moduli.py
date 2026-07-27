"""
dsg_bc_moduli.py -- verification artifact for the moduli of Bell-causal laws
(Paper III, Section 3, "The moduli of Bell-causal laws"). [paper: Consistent
QSG (Paper III), realization sections; canonical, self-checking]

CLAIMS PINNED (proofs in the paper; campaign scripts working/bc_moduli*.py):

 Register-factorization theorem.  For decorated growth laws reading classes
   (P, q|maxP, phi), Bell causality + covariance hold iff
     w = g_n * B([P, phi]) * prod_x h_{sigma_x}(q_x+phi_x)/h_{sigma_x}(q_x),
   sigma_x = poset class of x's closed past within P.  The MODULUS sector is
   decided exactly here, on the complete abstract class space with
   precursors <= 3: the shifter squares' log-weight solution space has
   dimension 84 = rank of the span (72 pattern indicators + 4 register
   shapes x 4 potential values, overlapping by one constant per shape).
   The abstract shifter squares imply ALL general commuting squares of the
   three-element web.  The PHASE sector is covered by the paper's
   multiplicative proof in C^x (no logarithms; the torsion of the root
   choices is exactly the constant-times-character ambiguity of h_sigma,
   reabsorbed into B) -- so the numerical decision plus the multiplicative
   argument cover the full complex claim.
 Diamond-gauge lemma.  Covariance restricts the T1 gauge to per-stage
   constants (dimension 3 on the web).
 Classical shadow.  The normalization condition (equal event-weight sums
   across same-stage parents) on the undecorated precursor classes has
   solution space of dimension exactly 4 = the Rideout-Sorkin couplings
   t_0..t_3: the t-structure is the shadow of normalization, not of BC.
 Freedom witnesses.  A generic joint-pattern B and a shape-dependent
   potential both satisfy every square: per-link factorization of B and
   shape-universality of h are uniformity choices, not consequences.

CHECKS: class-space size 1408 and closure; row count 12240; dim null = 84;
span rank = 84; identity; model membership; both witnesses; web-square
implication (15759 squares, max violation < 1e-8); gauge dim 3; classical
dim 4.
"""
import itertools
from collections import defaultdict
import numpy as np
from z4core import Checks, face_amp, charge_cost
from fastdp import canon_poset, ideals_and_maxelts

chk = Checks("dsg_bc_moduli: the moduli of Bell-causal laws")
BETA, GAMMA = 1.1, 0.7
print(f"parameters: beta = {BETA}, gamma = {GAMMA}, group = Z4")

# ---------------- P-shapes and abstract classes ------------------------------
def all_posets(n):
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
            if not ok:
                break
        if ok:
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

def canon_class(n, mask, assign):
    _c, _p, auts = canon_poset(mask, n)
    best = None
    for a in auts:
        t = tuple(sorted((a[x], qp) for x, qp in assign.items()))
        if best is None or t < best:
            best = t
    return (n, mask, best)

CLASSES, CLS_META = {}, []
def cls_id(n, mask, assign):
    key = canon_class(n, mask, assign)
    if key not in CLASSES:
        CLASSES[key] = len(CLS_META)
        CLS_META.append((n, mask, {x: qp for (x, qp) in key[2]}))
    return CLASSES[key]

for (n, mask) in PSHAPES:
    M = maxels(n, mask)
    for qs in itertools.product(range(4), repeat=len(M)):
        for ps in itertools.product(range(4), repeat=len(M)):
            cls_id(n, mask, {x: (q, p) for x, q, p in zip(M, qs, ps)})
NC0 = len(CLS_META)

rows, seen = [], set()
for cid in range(NC0):
    n, mask, rep = CLS_META[cid]
    for x, (qx, phx) in rep.items():
        sig_mask, sig_n = sub_poset_class(mask, n, down_closure(mask, n, x))
        top = maxels(sig_n, sig_mask)[0]
        for psi in range(4):
            i2 = cls_id(sig_n, sig_mask, {top: (qx, psi)})
            j2 = cls_id(sig_n, sig_mask, {top: ((qx + phx) % 4, psi)})
            rep2 = dict(rep); rep2[x] = ((qx + psi) % 4, phx)
            j1 = cls_id(n, mask, rep2)
            key = (cid, j2, i2, j1)
            if (cid == j1 and i2 == j2) or key in seen:
                continue
            seen.add(key)
            rows.append(key)
NC = len(CLS_META)
chk.near("abstract class space (P <= 3)", NC, 1408, tol=0.5)
chk.is_true("class space closed under shifts", NC == NC0)
chk.near("abstract shifter-square rows", len(rows), 12240, tol=0.5)

A = np.zeros((len(rows), NC))
for r, (i1, j2, i2, j1) in enumerate(rows):
    A[r, i1] += 1; A[r, j2] += 1; A[r, i2] -= 1; A[r, j1] -= 1
GramA = A.T @ A
evA = np.linalg.eigvalsh(GramA)
rkA = int(np.sum(evA > 1e-9 * max(evA[-1], 1)))
dim_S = NC - rkA
chk.near("dim null(shifter squares)", dim_S, 84, tol=0.5)

# span: pattern indicators + shape-resolved potential columns
PIDX = {}
pat_of = []
for cid in range(NC):
    n, mask, rep = CLS_META[cid]
    _c, _p, auts = canon_poset(mask, n)
    best = None
    for a in auts:
        t = tuple(sorted((a[x], qp[1]) for x, qp in rep.items()))
        best = t if best is None or t < best else best
    pat_of.append(PIDX.setdefault((n, mask, best), len(PIDX)))
SIG = {}
sig_of = []
for cid in range(NC):
    n, mask, rep = CLS_META[cid]
    terms = []
    for x, (qx, phx) in rep.items():
        sig = sub_poset_class(mask, n, down_closure(mask, n, x))
        SIG.setdefault(sig, len(SIG))
        terms.append((sig, qx, phx))
    sig_of.append(terms)
cols = []
for pid in range(len(PIDX)):
    col = np.zeros(NC)
    for cid in range(NC):
        if pat_of[cid] == pid:
            col[cid] = 1.0
    cols.append(col)
for sig in sorted(SIG):
    for qv in range(4):
        col = np.zeros(NC)
        for cid in range(NC):
            acc = 0.0
            for (s, qx, phx) in sig_of[cid]:
                if s == sig:
                    acc += (1.0 if (qx + phx) % 4 == qv else 0.0) \
                         - (1.0 if qx == qv else 0.0)
            col[cid] = acc
        cols.append(col)
B = np.array(cols).T
chk.near("patterns", len(PIDX), 72, tol=0.5)
chk.near("register shapes", len(SIG), 4, tol=0.5)
rB = int(np.linalg.matrix_rank(B, tol=1e-9))
chk.near("span rank", rB, 84, tol=0.5)
chk.zero("span satisfies all shifter squares", np.abs(A @ B).max(), tol=1e-12)
chk.is_true("REGISTER-FACTORIZATION THEOREM: dim null == rank span",
            dim_S == rB, f"{dim_S} vs {rB}")

mv = np.zeros(NC)
for cid in range(NC):
    n, mask, rep = CLS_META[cid]
    w = 0.0
    for x, (qx, phx) in rep.items():
        w += np.log(abs(face_amp(phx, BETA)))
        w += np.log(charge_cost((qx + phx) % 4, GAMMA) / charge_cost(qx, GAMMA))
    w += np.log(charge_cost(sum(qp[1] for qp in rep.values()) % 4, GAMMA))
    mv[cid] = w
chk.zero("decorated model satisfies all shifter squares", np.abs(A @ mv).max(),
         tol=1e-10)
x_, *_ = np.linalg.lstsq(B, mv, rcond=None)
chk.zero("decorated model lies in the span", np.abs(B @ x_ - mv).max(), tol=1e-10)

rng = np.random.default_rng(4)
jb = rng.standard_normal(len(PIDX))
chk.zero("joint-pattern B satisfies all squares (per-link factorization "
         "not forced)", np.abs(A @ jb[np.array(pat_of)]).max(), tol=1e-12)
hw = np.zeros(NC)
target = sorted(SIG)[len(SIG) // 2]
for cid in range(NC):
    for (s, qx, phx) in sig_of[cid]:
        if s == target:
            hw[cid] += float((qx + phx) % 4) - float(qx)
chk.zero("shape-dependent potential satisfies all squares (universality "
         "not forced)", np.abs(A @ hw).max(), tol=1e-12)

# ---------------- web cross-checks: implication, gauge, classical -----------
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
        return None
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
    assign = {perm[pos[xx]]: (q[xx], phi) for xx, phi in zip(M, phis)}
    return cls_id(k, cmask, assign)

configs = {canon_config(1, 0, frozenset())}
frontier = list(configs)
for _ in range(2):
    nxt = []
    for (n, mask, links) in frontier:
        for ev in grow_events(n, mask, links):
            k2 = canon_config(*apply_event(n, mask, links, ev))
            if k2 not in configs:
                configs.add(k2); nxt.append(k2)
    frontier = nxt
CONFS = sorted(configs)

evec = np.linalg.eigh(GramA)[1]
nullbasis = evec[:, :dim_S].T
worst, nweb = 0.0, 0
for (n, mask, links) in CONFS:
    evs = grow_events(n, mask, links)
    for ai in range(len(evs)):
        for bi in range(ai + 1, len(evs)):
            e1, e2 = evs[ai], evs[bi]
            c1 = event_cls(n, mask, links, e1)
            c2 = event_cls(n, mask, links, e2)
            n1, m1, l1 = apply_event(n, mask, links, e1)
            n2, m2, l2 = apply_event(n, mask, links, e2)
            d2 = event_cls(n1, m1, l1, e2)
            d1 = event_cls(n2, m2, l2, e1)
            row = np.zeros(NC)
            for cc, sg in ((c1, 1), (d2, 1), (c2, -1), (d1, -1)):
                if cc is not None:
                    row[cc] += sg
            if np.any(row):
                worst = max(worst, np.abs(nullbasis @ row).max())
                nweb += 1
chk.near("general web squares checked", nweb, 15759, tol=0.5)
chk.zero("all general web squares implied by the shifter system", worst,
         tol=1e-8)

# diamond gauge: covariant per-config gauge combinations = per-stage (dim 3)
VAR, EDGES, WN = {}, [], {}
for c in CONFS:
    WN[c] = len(WN)
for ci, (n, mask, links) in enumerate(CONFS):
    for ev in grow_events(n, mask, links):
        child = canon_config(*apply_event(n, mask, links, ev))
        if child not in WN:
            WN[child] = len(WN)
        VAR[(ci, ev)] = len(VAR)
        EDGES.append((ci, ev, WN[child]))
Aed = np.zeros((len(EDGES), len(WN)))
bg = np.zeros((len(EDGES), len(CONFS)))
for r, (ci, ev, wch) in enumerate(EDGES):
    Aed[r, WN[CONFS[ci]]] += 1.0
    Aed[r, wch] -= 1.0
    bg[r, ci] = -1.0
solg, *_ = np.linalg.lstsq(Aed, bg, rcond=None)
R = Aed @ solg - bg
dim_gauge = len(CONFS) - int(np.linalg.matrix_rank(R, tol=1e-9))
chk.near("diamond-gauge lemma: covariant gauge = per-stage (dim 3)",
         dim_gauge, 3, tol=0.5)

# classical shadow: equal-sum solution space = RS couplings (dim 4)
def uprec(n, mask, S):
    els = sorted(i for i in range(n) if (S >> i) & 1)
    k = len(els)
    pos = {e: i for i, e in enumerate(els)}
    m2 = 0
    for i in els:
        for j in els:
            if (mask >> (i * n + j)) & 1:
                m2 |= 1 << (pos[i] * k + pos[j])
    return (k, canon_poset(m2, k)[0] if k else 0)

uconf = {(1, 0)}
ufr = [(1, 0)]
for _ in range(2):
    nxt = []
    for (n, mask) in ufr:
        for S, M in ideals_and_maxelts(mask, n):
            cm = canon_poset(apply_event(n, mask, frozenset(),
                                         (S, tuple(M), tuple(0 for _ in M)))[1], n + 1)[0]
            if (n + 1, cm) not in uconf:
                uconf.add((n + 1, cm)); nxt.append((n + 1, cm))
    ufr = nxt
UP = {}
by_stage = defaultdict(list)
for (n, mask) in sorted(uconf):
    counts = defaultdict(int)
    for S, _M in ideals_and_maxelts(mask, n):
        counts[UP.setdefault(uprec(n, mask, S), len(UP))] += 1
    by_stage[n].append(counts)
eq = []
for n, lst in by_stage.items():
    for other in lst[1:]:
        row = np.zeros(len(UP))
        for pc, c in lst[0].items():
            row[pc] += c
        for pc, c in other.items():
            row[pc] -= c
        eq.append(row)
Aeq = np.array(eq) if eq else np.zeros((0, len(UP)))
dim_cl = len(UP) - int(np.linalg.matrix_rank(Aeq, tol=1e-9))
chk.near("classical shadow: equal-sum solution dim = #RS couplings",
         dim_cl, 4, tol=0.5)

chk.finish()
