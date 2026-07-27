"""
bc_moduli.py -- T3 (moduli of BC-compatible laws) + the rem:product attack.

Post-T1 the BC-compatible laws are w_e(C) = g(C) f([e]).  Two further physics
inputs cut the moduli, and both are finitely decidable on the decorated web:

 (A) COVARIANCE OF THE MEASURE: history weights must depend only on the final
     decorated configuration, i.e. path products of w must be path-independent.
     Claim A1 (diamond-gauge lemma): within BC + covariance the gauge freedom
     collapses from per-configuration to PER-STAGE constants.
 (B) THE rem:product QUESTION: is the register dependence of f forced into
     single-register potential-coboundary (product) form?
     Claim B1 (main rank identity): the solution space of BC + covariance in
     log-weight space is EXACTLY spanned by four blocks:
        [per-stage gauge] + [undecorated precursor-class factor f_top]
        + [per-link-decoration factor a(phi)] + [register potential
          coboundary: sum_x (h(q_x+phi_x) - h(q_x)) + h(q_new)]
     -- the product form of rem:product, up to the classical (undecorated)
     sector which is genuinely free.
 (C) CLASSICAL RECOVERY: for probabilities the per-stage gauge must normalize,
     forcing equal event-weight sums across same-stage parents; the solution
     space of that condition on the undecorated web is the Rideout-Sorkin
     coupling family (dimension = number of t_k's in range).  So the RS
     t-structure is the shadow of NORMALIZATION, not of Bell causality.

Implementation: configurations = Z4-decorated causets (poset + links) up to
3 elements; events reach stage 4.  Variables: log w per (config, event) plus
log W per decorated configuration through stage 4; covariance rows
log W(child) = log W(parent) + log w(edge); BC rows as in dsg_bc_normalform.
All ranks by Gram eigen-decomposition.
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

def read_class(n, mask, links, ev):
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

def prec_class(n, mask, links, ev):
    """undecorated precursor class (P poset with max-marking): the classical shadow."""
    S, M, phis = ev
    els = [i for i in range(n) if (S >> i) & 1]
    k = len(els)
    pos = {e: i for i, e in enumerate(els)}
    rel = [(pos[i], pos[j]) for i in els for j in els if (mask >> (i * n + j)) & 1]
    best = None
    for p in itertools.permutations(range(k)):
        pm = 0
        for (i, j) in rel:
            pm |= 1 << (p[i] * k + p[j])
        cand = (k, pm)
        if best is None or cand < best:
            best = cand
    return best

def model_logw(n, mask, links, ev):
    S, M, phis = ev
    q = charges(n, links)
    w = 1.0
    for x, phi in zip(M, phis):
        w *= abs(face_amp(phi, BETA))
        w *= charge_cost((q[x] + phi) % 4, GAMMA) / charge_cost(q[x], GAMMA)
    w *= charge_cost(sum(phis) % 4, GAMMA)
    return np.log(w)

# ---------------- web: configs <= 3, W-nodes <= 4 ---------------------------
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
CIDX = {c: i for i, c in enumerate(CONFS)}
print(f"  configurations <= 3 elements: {len(CONFS)}")

# edges (C,e) with child classes through stage 4
VAR, EDGES = {}, []
WNODES = {c: i for i, c in enumerate(CONFS)}
for ci, (n, mask, links) in enumerate(CONFS):
    for ev in grow_events(n, mask, links):
        child = canon_config(*apply_event(n, mask, links, ev))
        if child not in WNODES:
            WNODES[child] = len(WNODES)
        VAR[(ci, ev)] = len(VAR)
        EDGES.append((ci, ev, WNODES[child]))
NW = len(WNODES)
NV = len(VAR)
n4 = sum(1 for c in WNODES if c[0] == 4)
print(f"  edge variables: {NV}; W-nodes: {NW} (stage-4 decorated classes: {n4})")

# BC rows (coarse read classes) on the w-block
RCLS = {}
rc_of = {}
for (ci, ev) in VAR:
    n, mask, links = CONFS[ci]
    rc = read_class(n, mask, links, ev)
    rc_of[(ci, ev)] = RCLS.setdefault(rc, len(RCLS))
bykey = defaultdict(list)
for ci, (n, mask, links) in enumerate(CONFS):
    evs = [(ev, rc_of[(ci, ev)]) for ev in grow_events(n, mask, links)]
    for (e1, r1) in evs:
        for (e2, r2) in evs:
            if e1 != e2:
                bykey[(r1, r2)].append((ci, e1, e2))
bc_rows = []
for lst in bykey.values():
    if len(lst) < 2:
        continue
    ci0, a0, b0 = lst[0]
    for (ci, a, b) in lst[1:]:
        row = np.zeros(NV)
        row[VAR[(ci0, a0)]] += 1; row[VAR[(ci0, b0)]] -= 1
        row[VAR[(ci, a)]] -= 1; row[VAR[(ci, b)]] += 1
        bc_rows.append(row)
A_bc = np.array(bc_rows)
print(f"  BC rows: {len(A_bc)}")

# covariance rows: logW(child) - logW(parent) - logw(edge) = 0  over vars (w | W)
NT = NV + NW
G = np.zeros((NT, NT))
G[:NV, :NV] += A_bc.T @ A_bc
for (ci, ev, wchild) in EDGES:
    row = np.zeros(NT)
    row[VAR[(ci, ev)]] = -1.0
    row[NV + WNODES[CONFS[ci]]] = -1.0
    row[NV + wchild] = 1.0
    G += np.outer(row, row)
ev_ = np.linalg.eigvalsh(G)
scale = max(ev_[-1], 1.0)
dim_full = int(np.sum(ev_ < 1e-9 * scale))
dim_S = dim_full - 1          # subtract the pure-W global constant
print(f"  dim S(BC & covariance), w-marginal: {dim_S}  "
      f"(gap {ev_[dim_full-1]/scale:.1e} .. {ev_[dim_full]/scale:.1e})")

# ---------------- the four product-form blocks ------------------------------
PCLS = {}
for (ci, ev) in VAR:
    n, mask, links = CONFS[ci]
    pc = prec_class(n, mask, links, ev)
    PCLS.setdefault(pc, len(PCLS))
cols = []
labels = []
# stage gauge
for st in (1, 2, 3):
    col = np.zeros(NV)
    for (ci, ev), vi in VAR.items():
        if CONFS[ci][0] == st:
            col[vi] = 1.0
    cols.append(col); labels.append(f"gauge stage {st}")
# undecorated precursor-class factor (classical shadow)
for pc, pi in sorted(PCLS.items(), key=lambda kv: kv[1]):
    col = np.zeros(NV)
    for (ci, ev), vi in VAR.items():
        n, mask, links = CONFS[ci]
        if prec_class(n, mask, links, ev) == pc:
            col[vi] = 1.0
    cols.append(col); labels.append(f"f_top {pc}")
# per-link-decoration factor
for phv in range(4):
    col = np.zeros(NV)
    for (ci, ev), vi in VAR.items():
        col[vi] = sum(1 for p in ev[2] if p == phv)
    cols.append(col); labels.append(f"link a({phv})")
# register potential coboundary
for qv in range(4):
    col = np.zeros(NV)
    for (ci, ev), vi in VAR.items():
        n, mask, links = CONFS[ci]
        S, M, phis = ev
        q = charges(n, links)
        acc = 0.0
        for x, phi in zip(M, phis):
            acc += (1.0 if (q[x] + phi) % 4 == qv else 0.0) - (1.0 if q[x] == qv else 0.0)
        acc += 1.0 if sum(phis) % 4 == qv else 0.0
        col[vi] = acc
    cols.append(col); labels.append(f"potential h({qv})")
B = np.array(cols).T
rB = int(np.linalg.matrix_rank(B, tol=1e-9))
print(f"  product-form blocks: {B.shape[1]} columns, rank {rB} "
      f"({len(PCLS)} precursor classes)")

# each block must lie in S: check BC residual and covariance-completability
resid_bc = np.abs(A_bc @ B).max() if len(A_bc) else 0.0
gate("all product-form columns satisfy BC exactly", resid_bc < 1e-12,
     f"{resid_bc:.1e}")
Aed = np.zeros((len(EDGES), NW))
bed = np.zeros((len(EDGES), B.shape[1]))
for r, (ci, ev, wchild) in enumerate(EDGES):
    Aed[r, WNODES[CONFS[ci]]] += 1.0
    Aed[r, wchild] -= 1.0
    bed[r] = -B[VAR[(ci, ev)]]
sol, *_ = np.linalg.lstsq(Aed, bed, rcond=None)
resid_cov = np.abs(Aed @ sol - bed).max()
gate("all product-form columns are covariant (W-completion exists)",
     resid_cov < 1e-9, f"{resid_cov:.1e}")

# THE MAIN IDENTITY
gate("REM:PRODUCT RANK IDENTITY: dim S(BC & cov) == rank(product blocks)",
     dim_S == rB, f"{dim_S} vs {rB}")

# model law membership (sanity)
wlog = np.zeros(NV)
for (ci, ev), vi in VAR.items():
    n, mask, links = CONFS[ci]
    wlog[vi] = model_logw(n, mask, links, ev)
x, *_ = np.linalg.lstsq(B, wlog, rcond=None)
gate("decorated model law lies in the product-form span",
     np.abs(B @ x - wlog).max() < 1e-10, f"{np.abs(B @ x - wlog).max():.1e}")

# diamond-gauge lemma: per-config gauge columns are NOT covariant except
# per-stage combinations: dim(gauge sector inside S) = #stages
Bg = np.zeros((NV, len(CONFS)))
for (ci, ev), vi in VAR.items():
    Bg[vi, ci] = 1.0
bg_ed = np.zeros((len(EDGES), len(CONFS)))
for r, (ci, ev, wchild) in enumerate(EDGES):
    bg_ed[r] = -Bg[VAR[(ci, ev)]]
solg, *_ = np.linalg.lstsq(Aed, bg_ed, rcond=None)
R = Aed @ solg - bg_ed              # covariance residual per gauge column
# covariant combinations of per-config gauges = null space of R
rk_R = int(np.linalg.matrix_rank(R, tol=1e-9))
dim_cov_gauge = len(CONFS) - rk_R
gate("diamond-gauge lemma: covariant gauge combinations = per-stage (dim 3)",
     dim_cov_gauge == 3, f"{dim_cov_gauge}")

# ---------------- (C) classical recovery: equal-sum => RS couplings ---------
# undecorated web: causets <= 3 elements; unknowns f on precursor classes;
# constraints: sum over events equal across same-stage parents.
u_configs = {}
u_frontier = [(1, 0)]
u_configs[(1, 0)] = True
for _ in range(2):
    nxt = []
    for (n, mask) in u_frontier:
        for S, _M in ideals_and_maxelts(mask, n):
            cm = canon_poset(apply_event(n, mask, frozenset(), (S, tuple(_M), tuple(0 for _ in _M)))[1], n + 1)[0]
            if (n + 1, cm) not in u_configs:
                u_configs[(n + 1, cm)] = True
                nxt.append((n + 1, cm))
    u_frontier = nxt
UC = sorted(u_configs)
UP = {}
def uprec_class(n, mask, S):
    els = [i for i in range(n) if (S >> i) & 1]
    k = len(els)
    pos = {e: i for i, e in enumerate(els)}
    rel = [(pos[i], pos[j]) for i in els for j in els if (mask >> (i * n + j)) & 1]
    best = None
    for p in itertools.permutations(range(k)):
        pm = 0
        for (i, j) in rel:
            pm |= 1 << (p[i] * k + p[j])
        cand = (k, pm)
        best = cand if best is None or cand < best else best
    return best
rows_by_stage = defaultdict(list)
for (n, mask) in UC:
    counts = defaultdict(int)
    for S, _M in ideals_and_maxelts(mask, n):
        counts[UP.setdefault(uprec_class(n, mask, S), len(UP))] += 1
    rows_by_stage[n].append(counts)
NP = len(UP)
eq_rows = []
for n, lst in rows_by_stage.items():
    for other in lst[1:]:
        row = np.zeros(NP)
        for pc, c in lst[0].items():
            row[pc] += c
        for pc, c in other.items():
            row[pc] -= c
        eq_rows.append(row)
Aeq = np.array(eq_rows) if eq_rows else np.zeros((0, NP))
dim_eq = NP - int(np.linalg.matrix_rank(Aeq, tol=1e-9))
# RS t-family dimension in range: precursor sizes 0..3 -> t_0..t_3 = 4
print(f"\n  classical shadow: {NP} undecorated precursor classes, "
      f"{len(Aeq)} equal-sum constraints, solution dim {dim_eq}")
gate("classical recovery: equal-sum solution space dim = #RS couplings t_0..t_3",
     dim_eq == 4, f"{dim_eq}")

print(f"\n(total {time.time()-t0:.1f} s)")
print("ALL GATES:", all(ok for _n, ok, _d in GATES))
for nm, ok, dt in GATES:
    if not ok:
        print("  FAILED:", nm, dt)
