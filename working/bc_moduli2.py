"""
bc_moduli2.py -- rem:product, correct formulation.

BC is solved by T1 (w = g(C) f([read class])), so work directly on f.
Covariance <=> all commuting squares: for events e != e' at C,
    f([e @ C]) + f([e' @ C_e]) = f([e' @ C]) + f([e @ C_{e'}])
(the per-stage gauge cancels, both orders passing stages n, n+1).

HAND-DERIVED GENERAL SOLUTION (the corrected product form):
    f([P, q, phi]) = B([P, phi]) + sum_{x in max(P)} [ h_{sigma_x}(q_x + phi_x)
                                                       - h_{sigma_x}(q_x) ]
where sigma_x = the undecorated poset class of the closed past of x within P
(the register's shape), h_sigma arbitrary per shape (up to constants), and
B arbitrary on (P poset, phi marking) pattern classes.
 - B cancels from every square (patterns are untouched by the partner event),
   so B is free;
 - shared-register squares give the symmetric-mixed-difference condition,
   whose general solution on a finite group is per-register potential
   coboundaries (single-register case solved by telescoping; multi-register
   by per-register elimination against same-shape shifters).
So covariance forces factorization ACROSS registers (the quantum-bearing
half of rem:product) while the within-pattern part B stays free.

RANK IDENTITY TESTED HERE: on the web of all squares based at configurations
with <= 3 elements (second legs at stage 4 included as unknowns),
    dim null(squares)  ==  rank[ B-indicators  |  h_sigma-coboundary columns ].
Plus: model membership, and a genuine NON-product-form B (joint phi-pattern
read) that satisfies all squares -- witnessing that per-link factorization
of B is NOT forced.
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
    for (x, y, phi) in links:
        q[x] = (q[x] + phi) % 4
        q[y] = (q[y] + phi) % 4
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
        x = (s & -s).bit_length() - 1
        cm |= 1 << (x * (n + 1) + n)
        s &= s - 1
    return n + 1, cm, frozenset(set(links) | {(x, n, phi) for x, phi in zip(M, phis)})

def down_closure(mask, n, x):
    out = {x}
    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in out.copy():
                if (mask >> (i * n + j)) & 1 and i not in out:
                    out.add(i); changed = True
    return out

def poset_class_of(mask, n, els):
    els = sorted(els)
    k = len(els)
    pos = {e: i for i, e in enumerate(els)}
    rel = [(pos[i], pos[j]) for i in els for j in els if (mask >> (i * n + j)) & 1]
    best = None
    for p in itertools.permutations(range(k)):
        pm = 0
        for (i, j) in rel:
            pm |= 1 << (p[i] * k + p[j])
        best = (k, pm) if best is None or (k, pm) < best else best
    return best

def read_class(n, mask, links, ev):
    """fine data for f: (P class; per-register (shape, q, phi) canonical)."""
    S, M, phis = ev
    els = [i for i in range(n) if (S >> i) & 1]
    k = len(els)
    pos = {e: i for i, e in enumerate(els)}
    rel = [(pos[i], pos[j]) for i in els for j in els if (mask >> (i * n + j)) & 1]
    q = charges(n, links)
    marked = {pos[x]: (q[x], phi) for x, phi in zip(M, phis)}
    best = None
    for p in itertools.permutations(range(k)):
        pm = 0
        for (i, j) in rel:
            pm |= 1 << (p[i] * k + p[j])
        mk = tuple(sorted((p[i], v) for i, v in marked.items()))
        cand = (k, pm, mk)
        if best is None or cand < best:
            best = cand
    return best

def pattern_class(n, mask, links, ev):
    """B's argument: read class with charges erased (P poset + phi marking)."""
    S, M, phis = ev
    els = [i for i in range(n) if (S >> i) & 1]
    k = len(els)
    pos = {e: i for i, e in enumerate(els)}
    rel = [(pos[i], pos[j]) for i in els for j in els if (mask >> (i * n + j)) & 1]
    marked = {pos[x]: phi for x, phi in zip(M, phis)}
    best = None
    for p in itertools.permutations(range(k)):
        pm = 0
        for (i, j) in rel:
            pm |= 1 << (p[i] * k + p[j])
        mk = tuple(sorted((p[i], v) for i, v in marked.items()))
        cand = (k, pm, mk)
        if best is None or cand < best:
            best = cand
    return best

def register_terms(n, mask, links, ev):
    """[(sigma shape class, q_x, phi_x)] per register."""
    S, M, phis = ev
    q = charges(n, links)
    out = []
    for x, phi in zip(M, phis):
        sig = poset_class_of(mask, n, down_closure(mask, n, x) &
                             {i for i in range(n) if (S >> i) & 1})
        out.append((sig, q[x], phi))
    return out

def model_logf(n, mask, links, ev):
    S, M, phis = ev
    q = charges(n, links)
    w = 1.0
    for x, phi in zip(M, phis):
        w *= abs(face_amp(phi, BETA))
        w *= charge_cost((q[x] + phi) % 4, GAMMA) / charge_cost(q[x], GAMMA)
    w *= charge_cost(sum(phis) % 4, GAMMA)
    return np.log(w)

# ---------------- configurations <= 3 ---------------------------------------
configs = {canon_config(1, 0, frozenset())}
frontier = list(configs)
for _ in range(2):
    nxt = []
    for key in frontier:
        n, mask, links = key
        for ev in grow_events(n, mask, links):
            k2 = canon_config(*apply_event(n, mask, links, ev))
            if k2 not in configs:
                configs.add(k2)
                nxt.append(k2)
    frontier = nxt
CONFS = sorted(configs)

# ---------------- squares -> rows over f-classes -----------------------------
FIDX = {}
def fid(n, mask, links, ev):
    rc = read_class(n, mask, links, ev)
    return FIDX.setdefault(rc, len(FIDX)), rc

rows = []
model_vals = {}
meta = {}          # fid -> (pattern id, register terms) for span columns
PIDX, SIGQ = {}, {}
def register_fid(n, mask, links, ev):
    i, rc = fid(n, mask, links, ev)
    if i not in meta:
        pc = pattern_class(n, mask, links, ev)
        pid = PIDX.setdefault(pc, len(PIDX))
        rterms = register_terms(n, mask, links, ev)
        for (sig, qx, phx) in rterms:
            SIGQ.setdefault(sig, len(SIGQ))
        meta[i] = (pid, rterms)
        model_vals[i] = model_logf(n, mask, links, ev)
    return i

nsq = 0
for (n, mask, links) in CONFS:
    evs = grow_events(n, mask, links)
    for a in range(len(evs)):
        for b in range(a + 1, len(evs)):
            e1, e2 = evs[a], evs[b]
            i1 = register_fid(n, mask, links, e1)
            i2 = register_fid(n, mask, links, e2)
            n1, m1, l1 = apply_event(n, mask, links, e1)
            n2, m2, l2 = apply_event(n, mask, links, e2)
            j2 = register_fid(n1, m1, l1, e2)      # e2 after e1
            j1 = register_fid(n2, m2, l2, e1)      # e1 after e2
            if (i1, j2) == (i2, j1) or (i1 == j1 and i2 == j2):
                continue
            rows.append((i1, j2, i2, j1))
            nsq += 1
NF = len(FIDX)
print(f"  f-classes: {NF}; squares: {nsq}; patterns: {len(PIDX)}; "
      f"register shapes: {len(SIGQ)}")

A = np.zeros((len(rows), NF))
for r, (i1, j2, i2, j1) in enumerate(rows):
    A[r, i1] += 1; A[r, j2] += 1; A[r, i2] -= 1; A[r, j1] -= 1
rkA = int(np.linalg.matrix_rank(A, tol=1e-9))
dim_S = NF - rkA
print(f"  dim null(squares) = {dim_S}")

# ---------------- corrected product-form span --------------------------------
cols = []
for pc, pid in sorted(PIDX.items(), key=lambda kv: kv[1]):
    col = np.zeros(NF)
    for i, (p, _rt) in meta.items():
        if p == pid:
            col[i] = 1.0
    cols.append(col)
for sig, si in sorted(SIGQ.items(), key=lambda kv: kv[1]):
    for qv in range(4):
        col = np.zeros(NF)
        for i, (_p, rt) in meta.items():
            acc = 0.0
            for (s, qx, phx) in rt:
                if s == sig:
                    acc += (1.0 if (qx + phx) % 4 == qv else 0.0) \
                         - (1.0 if qx == qv else 0.0)
            col[i] = acc
        cols.append(col)
B = np.array(cols).T
rB = int(np.linalg.matrix_rank(B, tol=1e-9))
print(f"  corrected span: {B.shape[1]} columns, rank {rB}")

gate("span satisfies all squares (B and h_sigma are covariant)",
     np.abs(A @ B).max() < 1e-12, f"{np.abs(A @ B).max():.1e}")
gate("REM:PRODUCT (corrected): dim null(squares) == rank(span)",
     dim_S == rB, f"{dim_S} vs {rB}")

# model membership
mv = np.zeros(NF)
for i, v in model_vals.items():
    mv[i] = v
gate("model law satisfies all squares", np.abs(A @ mv).max() < 1e-10,
     f"{np.abs(A @ mv).max():.1e}")
x, *_ = np.linalg.lstsq(B, mv, rcond=None)
gate("model law lies in the corrected span",
     np.abs(B @ x - mv).max() < 1e-10, f"{np.abs(B @ x - mv).max():.1e}")

# a joint-pattern B beyond per-link products: weight reads the UNORDERED PAIR
# of phis jointly on two-register events (correlation read).  It must satisfy
# all squares (it is a pattern function) -- witnessing B's freedom.
joint = np.zeros(NF)
rng = np.random.default_rng(2)
pat_val = {pid: rng.standard_normal() for pid in PIDX.values()}
for i, (p, _rt) in meta.items():
    joint[i] = pat_val[p]
gate("a generic joint-pattern read satisfies all squares (B is free; "
     "per-link factorization is NOT forced)", np.abs(A @ joint).max() < 1e-12)

print(f"\n(total {time.time()-t0:.1f} s)")
print("ALL GATES:", all(ok for _n, ok, _d in GATES))
for nm, ok, dt in GATES:
    if not ok:
        print("  FAILED:", nm, dt)
