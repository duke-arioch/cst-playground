"""
dsg_bc_normalform.py -- verification artifact for the Bell-causality normal
form and order-spectator rigidity (Paper III, Section 3). [paper: Consistent
QSG (Paper III), realization sections; canonical, self-checking]

CLAIMS PINNED (proofs in the paper; campaign script working/bc_normalform.py):

 T1 (BC normal form).  For a covariant decorated growth process with
   nowhere-zero weights, a gregarious (empty-read) event available at every
   configuration, and spectator-composability, register-aware ratio Bell
   causality holds for all related Bell pairs  <=>
       w_e(C) = g(C) * f([read-and-erase closure class of e]).
   Proof: orbit transport to the closure base via the gregarious reference
   event; g := w_gregarious.  COROLLARY: ratio-BC against gregarious
   partners alone implies full ratio-BC (the decorated Rideout-Sorkin
   Lemma 2).
   Finite shadow: on the Z4-decorated RS event web (configurations <= 3
   elements) the BC-constraint solution space in log-weight space EQUALS
   the gauge x read-local subspace: dim 467 = 467, and gregarious-only
   constraints already give 467.

 T2 (order-spectator rigidity).  For decorated RS-type laws with nowhere-
   zero product-form factors (per-link factor a(phi), per-element cost c(q)
   on the accumulated charge), ratio Bell causality under ALL literal
   order-theoretic spectators forces the cost ratios c(q+phi)/c(q) to be
   q-independent; over a finite group, summing the increments around a
   cycle then forces |c| CONSTANT and the phase a character.  The decorated
   measure then factorizes per link, the interface trivializes to the bare
   causet, and the histories Hilbert space is one-dimensional.  Hence
   quantum decorated growth requires the register-aware spectator notion:
   classical-form Bell causality forbids exactly the reads quantumness
   requires.

CHECKS:
 A. web gates: 41 decorated 3-element configurations (matches
    dsg_rideout_sorkin check A); 1159 event instances; 421 read classes.
 B. T1: forward inclusion exact; CONVERSE rank equality 467 = 467;
    gregarious-only corollary 467; model law in-space to 1e-10.
 C. T2: order-spectator into a read register shifts the model's Bell ratio
    by the exact closed-form factor 4.0552 (charge-cost double ratio);
    invariance constraints on log|c| over Z4 have solution space exactly
    the constants (rank 3); flat-|c| laws are per-link local on the web
    (product measure) while the decorated law is not.
"""
import itertools
from collections import defaultdict
import numpy as np
from z4core import Checks, face_amp, charge_cost
from fastdp import canon_poset, ideals_and_maxelts

chk = Checks("dsg_bc_normalform: BC normal form + order-spectator rigidity")
BETA, GAMMA = 1.1, 0.7
NMAX = 3
print(f"parameters: beta = {BETA}, gamma = {GAMMA}, group = Z4")

# ---------------- decorated configurations and events -----------------------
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

def model_logw(n, mask, links, ev, gamma=GAMMA):
    S, M, phis = ev
    q = charges(n, links)
    w = 1.0
    for x, phi in zip(M, phis):
        w *= abs(face_amp(phi, BETA))
        w *= charge_cost((q[x] + phi) % 4, gamma) / charge_cost(q[x], gamma)
    w *= charge_cost(sum(phis) % 4, gamma)
    return np.log(w)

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
n3 = sum(1 for (n, _m, _l) in CONFS if n == 3)
chk.near("41 decorated 3-element configurations", n3, 41, tol=0.5)

VAR, ROWS, RCLS = {}, [], {}
for ci, (n, mask, links) in enumerate(CONFS):
    for ev in grow_events(n, mask, links):
        rid = RCLS.setdefault(read_class(n, mask, links, ev), len(RCLS))
        VAR[(ci, ev)] = len(VAR)
        ROWS.append((ci, ev, rid))
NV = len(VAR)
chk.near("event instances on the web", NV, 1159, tol=0.5)
chk.near("read-and-erase classes", len(RCLS), 421, tol=0.5)

greg = (0, (), ())
bykey = defaultdict(list)
for ci, (n, mask, links) in enumerate(CONFS):
    evs = [(ev, RCLS[read_class(n, mask, links, ev)]) for ev in grow_events(n, mask, links)]
    for (e1, r1) in evs:
        for (e2, r2) in evs:
            if e1 != e2:
                bykey[(r1, r2)].append((ci, e1, e2))

def build_rows(greg_only):
    rows = []
    for (_k, lst) in bykey.items():
        if greg_only:
            lst = [t for t in lst if t[2] == greg]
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
B = np.zeros((NV, len(CONFS) + len(RCLS)))
for (ci, ev), vi in VAR.items():
    B[vi, ci] = 1.0
    n, mask, links = CONFS[ci]
    B[vi, len(CONFS) + RCLS[read_class(n, mask, links, ev)]] = 1.0

def rank(M):
    return int(np.linalg.matrix_rank(M, tol=1e-9)) if M.size else 0

chk.zero("T1 forward: gauge x read-local satisfies every BC constraint",
         np.abs(A_all @ B).max(), tol=1e-12)
r_loc = rank(B)
chk.near("T1 CONVERSE: dim S_BC(all pairs) = dim S_loc = 467",
         NV - rank(A_all), r_loc, tol=0.5)
chk.near("T1 corollary: gregarious pairs alone force locality (467)",
         NV - rank(A_greg), r_loc, tol=0.5)
wlog = np.zeros(NV)
for (ci, ev), vi in VAR.items():
    n, mask, links = CONFS[ci]
    wlog[vi] = model_logw(n, mask, links, ev)
chk.zero("decorated law lies in the BC space (max constraint residual)",
         np.abs(A_all @ wlog).max() if len(A_all) else 0.0, tol=1e-10)

# ---------------- T2: order-spectator rigidity -------------------------------
phi0, phi_s, phi_e = 1, 1, 2
C1 = (2, (1 << 1), frozenset({(0, 1, phi0)}))
n1, m1, l1 = C1
def find_event(n, mask, links, S, M, phis):
    for ev in grow_events(n, mask, links):
        if ev == (S, M, phis):
            return ev
    raise LookupError
evb = find_event(n1, m1, l1, 3, (1,), (phi_e,))
evs_s = find_event(n1, m1, l1, 3, (1,), (phi_s,))
n2, m2, l2 = apply_event(n1, m1, l1, evs_s)
evb2 = find_event(n2, m2, l2, 3, (1,), (phi_e,))
r1_ = np.exp(model_logw(n1, m1, l1, evb) - model_logw(n1, m1, l1, greg))
r2_ = np.exp(model_logw(n2, m2, l2, evb2) - model_logw(n2, m2, l2, greg))
qb = charges(n1, l1)[1]
pred = (charge_cost((qb + phi_s + phi_e) % 4, GAMMA) / charge_cost((qb + phi_s) % 4, GAMMA)) \
     / (charge_cost((qb + phi_e) % 4, GAMMA) / charge_cost(qb, GAMMA))
chk.near("order-spectator violation factor equals closed form", r2_ / r1_, pred, tol=1e-12)
chk.greater("and it is a genuine violation (factor - 1)", abs(pred - 1), 0.1)
# invariance constraints on log|c| over Z4: c(q+phi)/c(q) q-independent
Mrows = []
for phi in range(1, 4):
    for q in range(4):
        for q2 in range(4):
            if q2 == q:
                continue
            row = np.zeros(4)
            row[(q + phi) % 4] += 1; row[q] -= 1
            row[(q2 + phi) % 4] -= 1; row[q2] += 1
            Mrows.append(row)
Mc = np.array(Mrows)
chk.near("log|c| invariance solution space = constants (rank 3)",
         rank(Mc), 3, tol=0.5)
# flat-|c| law is per-link local (product measure); decorated law is not.
# per-link-local subspace: config gauge + counts of new-link decorations.
B_link = np.zeros((NV, len(CONFS) + 4))
for (ci, ev), vi in VAR.items():
    B_link[vi, ci] = 1.0
    for phi in ev[2]:
        B_link[vi, len(CONFS) + phi] += 1.0
def in_space(v, Bm):
    x, *_ = np.linalg.lstsq(Bm, v, rcond=None)
    return float(np.abs(Bm @ x - v).max())
wflat = np.zeros(NV)
for (ci, ev), vi in VAR.items():
    n, mask, links = CONFS[ci]
    wflat[vi] = model_logw(n, mask, links, ev, gamma=0.0)   # c == 1: flat cost
chk.zero("flat-cost law is per-link local (product measure)",
         in_space(wflat, B_link), tol=1e-10)
chk.greater("decorated law is NOT per-link local (register read is real)",
            in_space(wlog, B_link), 0.05)

chk.finish()
