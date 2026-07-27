"""
bc_normalform.py -- THE BC NORMAL FORM (constructive arm, session 2026-07-26).

T1 (BC normal form): for a covariant decorated growth process with
nowhere-zero weights and the gregarious event available everywhere,
register-aware ratio Bell causality  <=>  w_e(C) = g(C) * f([read class of e]).

Finite shadow verified here, on the Z4-decorated Rideout-Sorkin event web
(configurations = decorated causets with <= NMAX elements, events = one
growth step):  in log-weight space the BC-constraint solution space EQUALS
the gauge x local subspace:
    S_BC      := null space of the equal-ratio constraints
    S_loc     := span{ indicator(C-block) } + span{ indicator(read class) }
    claim     :  S_loc <= S_BC  (forward direction, exact)
                 dim S_BC = dim S_loc  (the CONVERSE -- the new content)
Also: BC-against-gregarious-only generates the same space (the corollary),
and the model law's moduli lie in S_loc (sanity), and T2's violating move:
an order-theoretic spectator that links into a read register shifts the
model's Bell ratio by an exact, pinned factor (so literal RS spectators are
incompatible with charge-reading laws -- the register-aware notion is the
correct decorated formulation).

Read-and-erase data of an event (down-set P, new links phi):
    the iso class of  (P as a poset, charges q_x on max(P), phi_x on the
    new links to max(P))  -- the registers the RS-decorated weight reads.
"""
import sys, itertools, time
from collections import defaultdict
REPO = r"C:\Users\matth\workspaces\aio\cst-playground"
sys.path.insert(0, REPO)
import numpy as np
from fastdp import canon_poset, ideals_and_maxelts
from z4core import face_amp, charge_cost

t0 = time.time()
NMAX = 3           # configurations up to 3 elements (events reach stage 4)
BETA, GAMMA = 1.1, 0.7
GATES = []
def gate(name, ok, detail=""):
    GATES.append((name, bool(ok), detail))
    print(("  PASS " if ok else "  FAIL ") + name + ("" if not detail else f"  [{detail}]"))

# ---------------- decorated causets (poset mask + links with Z4 data) -------
# a configuration: (n, mask, links) with links = frozenset of (x, y, phi),
# x < y a LINK (y's birth link to x in max(P_y) at creation).  We generate
# configurations by growth, canonicalizing under poset automorphisms.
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
    """all events from a configuration: (S = down-set, M = max(S), phis)."""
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
    nl = set(links) | {(x, n, phi) for x, phi in zip(M, phis)}
    return n + 1, cm, frozenset(nl)

def model_logw(n, mask, links, ev):
    """|weight| of the RS-decorated model event (moduli; phases dropped)."""
    S, M, phis = ev
    q = charges(n, links)
    w = 1.0
    for x, phi in zip(M, phis):
        w *= abs(face_amp(phi, BETA))
        w *= charge_cost((q[x] + phi) % 4, GAMMA) / charge_cost(q[x], GAMMA)
        # the new element's own charge cost, created at birth:
    qn = sum(phis) % 4
    w *= charge_cost(qn, GAMMA)
    return np.log(w)

def read_class(n, mask, links, ev):
    """iso class of (P poset, charges on max(P), phis on new links)."""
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
        ok_rel = []
        for (i, j) in rel:
            pm |= 1 << (p[i] * k + p[j])
        mk = tuple(sorted((p[i], v) for i, v in marked.items()))
        cand = (k, pm, mk)
        if best is None or cand < best:
            best = cand
    return best

# ---------------- enumerate the event web ------------------------------------
configs = {canon_config(1, 0, frozenset())}
frontier = list(configs)
for _ in range(NMAX - 1):
    nxt = []
    for (n, mask, links) in frontier:
        for ev in grow_events(n, mask, links):
            key = canon_config(*apply_event(n, mask, links, ev))
            if key not in configs:
                configs.add(key)
                nxt.append(key)
    frontier = nxt
CONFS = sorted(configs)
print(f"  decorated configurations (<= {NMAX} elements): {len(CONFS)}")
n3 = sum(1 for (n, _m, _l) in CONFS if n == 3)
gate("41 decorated 3-element configurations (matches dsg_rideout_sorkin A)",
     n3 == 41, f"{n3}")

# variables: one log-weight per (configuration, event)
VAR = {}
ROWS = []          # (config index, event, read class id)
RCLS = {}
for ci, (n, mask, links) in enumerate(CONFS):
    for ev in grow_events(n, mask, links):
        rc = read_class(n, mask, links, ev)
        rid = RCLS.setdefault(rc, len(RCLS))
        VAR[(ci, ev)] = len(VAR)
        ROWS.append((ci, ev, rid))
NV = len(VAR)
print(f"  event instances (variables): {NV}; read classes: {len(RCLS)}")

# gregarious event id per configuration (S = 0, no links)
greg = {}
for ci, (n, mask, links) in enumerate(CONFS):
    greg[ci] = (0, (), ())

# ---------------- constraint matrices ----------------------------------------
# BC (all pairs): for two (C,e,e') and (C2,f,f') with read(e)=read(f),
# read(e')=read(f'):  logw(C,e) - logw(C,e') - logw(C2,f) + logw(C2,f') = 0.
# generate via grouping by ordered read-class pairs.
bykey = defaultdict(list)
for ci, (n, mask, links) in enumerate(CONFS):
    evs = [(ev, RCLS[read_class(n, mask, links, ev)]) for ev in grow_events(n, mask, links)]
    for (e1, r1) in evs:
        for (e2, r2) in evs:
            if e1 == e2:
                continue
            bykey[(r1, r2)].append((ci, e1, e2))

def build_rows(pairs_only_greg):
    rows = []
    for (r1, r2), lst in bykey.items():
        if pairs_only_greg:
            lst = [(ci, e1, e2) for (ci, e1, e2) in lst if e2 == greg[ci]]
        if len(lst) < 2:
            continue
        ci0, a0, b0 = lst[0]
        for (ci, a, b) in lst[1:]:
            row = np.zeros(NV)
            row[VAR[(ci0, a0)]] += 1; row[VAR[(ci0, b0)]] -= 1
            row[VAR[(ci, a)]] -= 1; row[VAR[(ci, b)]] += 1
            rows.append(row)
    return np.array(rows) if rows else np.zeros((0, NV))

A_all = build_rows(False)
A_greg = build_rows(True)
print(f"  BC constraint rows: all-pairs {len(A_all)}, gregarious-only {len(A_greg)}")

# locality design matrix: columns = config indicators + read-class indicators
B = np.zeros((NV, len(CONFS) + len(RCLS)))
for (ci, ev), vi in VAR.items():
    B[vi, ci] = 1.0
    n, mask, links = CONFS[ci]
    B[vi, len(CONFS) + RCLS[read_class(n, mask, links, ev)]] = 1.0

def rank(M):
    return int(np.linalg.matrix_rank(M, tol=1e-9)) if M.size else 0

r_loc = rank(B)
gate("forward direction: S_loc inside S_BC (A_all @ B = 0 exactly)",
     np.abs(A_all @ B).max() < 1e-12 if len(A_all) else True)
dim_bc_all = NV - rank(A_all)
dim_bc_greg = NV - rank(A_greg)
gate("THE CONVERSE: dim S_BC(all pairs) == dim S_loc",
     dim_bc_all == r_loc, f"{dim_bc_all} vs {r_loc}")
gate("COROLLARY: gregarious pairs alone already force locality",
     dim_bc_greg == r_loc, f"{dim_bc_greg} vs {r_loc}")

# model law lies in S_loc (sanity): its log-moduli must satisfy A_all w = 0
wlog = np.zeros(NV)
for (ci, ev), vi in VAR.items():
    n, mask, links = CONFS[ci]
    wlog[vi] = model_logw(n, mask, links, ev)
gate("model law (log-moduli) satisfies every BC constraint",
     np.abs(A_all @ wlog).max() < 1e-10 if len(A_all) else True,
     f"max {np.abs(A_all @ wlog).max():.2e}")

# ---------------- T2 control: order-theoretic spectator violates -------------
# pair from the 2-chain {a<b} with links a-b decorated phi0: events
# e: add above b (reads q_b), e': gregarious.  Order-spectator: add element
# above b FIRST (changing q_b) -- in the order-theoretic reading the new
# element s is not in Past(e) computed... construct explicitly:
# C1 = 2-chain(phi0);  C2 = C1 + s linked above b with phi_s (s a spectator
# for (e, e') in the ORDER sense: s not below the new element).
phi0, phi_s, phi_e = 1, 1, 2
C1 = (2, (1 << 1), frozenset({(0, 1, phi0)}))        # a<b, link phi0
n1, m1, l1 = C1
def find_event(n, mask, links, S_want, M_want, phis_want):
    for ev in grow_events(n, mask, links):
        S, M, phis = ev
        if S == S_want and M == M_want and phis == phis_want:
            return ev
    raise LookupError((S_want, M_want, phis_want))
# e: add above b (P = down-closure {a,b} = 3, max = {b}), link phi_e
evb = find_event(n1, m1, l1, 3, (1,), (phi_e,))
q1 = charges(n1, l1)
# order-spectator s: add above b with phi_s (s not below the later e)
evs_s = find_event(n1, m1, l1, 3, (1,), (phi_s,))
n2, m2, l2 = apply_event(n1, m1, l1, evs_s)
# in C2, the same order-theoretic event: P = {a,b} (bits 0,1), max = {b}
evb2 = find_event(n2, m2, l2, 3, (1,), (phi_e,))
r1_ = np.exp(model_logw(n1, m1, l1, evb) - model_logw(n1, m1, l1, greg_ev := (0, (), ())))
r2_ = np.exp(model_logw(n2, m2, l2, evb2) - model_logw(n2, m2, l2, greg_ev))
viol = r2_ / r1_
# exact prediction: the spectator shifts q_b by phi_s, so the ratio of
# charge-cost ratios is [c(q_b+phi_s+phi_e)/c(q_b+phi_s)] / [c(q_b+phi_e)/c(q_b)]
qb = q1[1]
pred = (charge_cost((qb + phi_s + phi_e) % 4, GAMMA) / charge_cost((qb + phi_s) % 4, GAMMA)) \
     / (charge_cost((qb + phi_e) % 4, GAMMA) / charge_cost(qb % 4, GAMMA))
gate("T2 control: order-spectator into a read register shifts the Bell "
     "ratio by the exact predicted factor (!= 1)",
     abs(viol - pred) < 1e-12 and abs(pred - 1) > 0.1,
     f"factor {viol:.6f} (pred {pred:.6f})")

print(f"\n(total {time.time()-t0:.1f} s)")
print("ALL GATES:", all(ok for _n, ok, _d in GATES))
