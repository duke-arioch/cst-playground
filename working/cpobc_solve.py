"""
cpobc_solve.py -- THE CPOBC COMPLETION SOLVE (stages <= 2 kill, full rigor).

CLAIM chain (hand-derived, machine-verified here):
 L1 (normal form): any operator A = alpha I + R, rank(R) <= 1, with
     A|parent> = |child> (child not parallel to parent) is of completion form
     A = |child><u| + alpha(I - |parent><u|), <u|parent> = 1; and per-parent
     operator MSR forces all children of a parent to SHARE u (children LI).
     => the completion class IS the class of scalar-plus-rank-one dynamics.
 T2 (CPOBC no-go at stages <= 2): under S-S CPOBC Eq.103 with their own
     orientation (larger-precursor ops LEFT, per their Eq.136 usage), the two
     constrained cross-stage pairs at stages <= 2,
       E1:  C_v B' = B C_g   (chain2 member vs point member)
       E2:  D_s B' = B D_g   (anti2  member vs point member)
     admit no completion operators, for ANY QSG vector measure whose five
     3-element class vectors are LI:
       - E1 and E2 LI-branches (u's independent): forced b = b' = 0, kills
         MSR at the point;
       - E1 parallel branch: forces phi(anti2) = 0;
       - E2 parallel branch: needs <u_anti2, anti2> = 1 with u_anti2 || w,
         i.e. phi(anti2) != 0.  Contradiction.
     Both pairs have P' = 0 (gregarious), so the containment reading of
     "strictly larger" suffices: verdict covers both readings.
 With the TOBC first-diamond theorem: BOTH statable QBC orderings fail for
 all scalar-plus-rank-one singular dynamics => the singularity loophole is
 empty at this level (rank >= 2 D-invisible dressing is the only remainder).

Verification layers:
 (A) enumeration cross-check: E1, E2 are EXACTLY the constrained cross-stage
     CPOBC pairs at stages <= 2 (containment reading), with Eq.136 orientation;
 (B) exact sympy: LI-branch systems empty; parallel-branch Groebner on the RAW
     5x5 symbolic operator equation (w free symbolic direction, denominators
     cleared, no reliance on the hand reduction): E1 ideal forces w.a2 = 0;
     E1+E2 jointly with w.a2 != 0 saturated: trivial ideal (infeasible);
 (C) numeric branch-free: minimize ||E1||^2+||E2||^2 (ABSOLUTE) over all 20
     raw parameters, 80 starts: bounded away from zero;
 (D) normal-form lemma check (numeric): random scalar+rank-1 op with the
     state action == completion form; per-parent MSR with per-transition u's
     forces shared u (least-squares rank argument).
"""
import sys, itertools, time
from collections import defaultdict
REPO = r"C:\Users\matth\workspaces\aio\cst-playground"
sys.path.insert(0, REPO)
import numpy as np
import sympy as sp
from fastdp import canon_poset, ideals_and_maxelts

t0 = time.time()
GATES = []
def gate(name, ok, detail=""):
    GATES.append((name, bool(ok), detail))
    print(("  PASS " if ok else "  FAIL ") + name + ("" if not detail else f"  [{detail}]"))

# ---------------- enumeration: stages <= 2 CPOBC pairs ----------------------
def child_mask(mask, n, S):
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
    return cm

classes = {1: [0]}
kids = {}
for n in range(1, 3):
    nxt = set()
    for mask in classes[n]:
        lst = []
        for S, _M in ideals_and_maxelts(mask, n):
            cmask, _p, _a = canon_poset(child_mask(mask, n, S), n + 1)
            lst.append((S, cmask))
            nxt.add(cmask)
        kids[(n, mask)] = lst
    classes[n + 1] = sorted(nxt)

def marked_canon(mask, n, B, S1, S2):
    els = [i for i in range(n) if (B >> i) & 1]
    k = len(els)
    pos = {q: i for i, q in enumerate(els)}
    rel = [(pos[i], pos[j]) for i in range(n) for j in range(n)
           if (mask >> (i * n + j)) & 1 and (B >> i) & 1 and (B >> j) & 1]
    s1 = [pos[i] for i in range(n) if (S1 >> i) & 1]
    s2 = [pos[i] for i in range(n) if (S2 >> i) & 1]
    best = None
    for p in itertools.permutations(range(k)):
        pm = 0
        for (i, j) in rel:
            pm |= 1 << (p[i] * k + p[j])
        cand = (k, pm, sum(1 << p[i] for i in s1), sum(1 << p[i] for i in s2))
        best = cand if best is None or cand < best else best
    return best

mems = []
for n in (1, 2):
    for mask in classes[n]:
        _c, _p, auts = canon_poset(mask, n)
        ideals = [S for S, _cm in kids[(n, mask)]]
        seenp = set()
        for S1, S2 in itertools.permutations(ideals, 2):
            cp = min((sum(1 << aa[x] for x in range(n) if (S1 >> x) & 1),
                      sum(1 << aa[x] for x in range(n) if (S2 >> x) & 1)) for aa in auts)
            if cp in seenp:
                continue
            seenp.add(cp)
            mems.append(dict(stage=n, parent=mask, S1=S1, S2=S2,
                             key=marked_canon(mask, n, S1 | S2, S1, S2)))
fams = defaultdict(list)
for m in mems:
    fams[m["key"]].append(m)

def subset(a, b):  # a strict subset of b
    return (a & b) == a and a != b

cp_pairs = []
for f in fams.values():
    for A in f:
        for B in f:
            if A["stage"] <= B["stage"]:
                continue
            # containment reading: constrained iff P' strict subset of P
            # (within the pair, P = S1 side, P' = S2 side, matched across stages)
            if subset(A["S2"], A["S1"]):
                cp_pairs.append((A, B, "P>P'"))
            elif subset(A["S1"], A["S2"]):
                cp_pairs.append((A, B, "P<P'"))
print(f"  stage<=2 members: {len(mems)}; families: {len(fams)}; "
      f"constrained cross-stage CPOBC pairs (containment): {len(cp_pairs)}")
for (A, B, w) in cp_pairs:
    print(f"    parent mask {A['parent']} (n={A['stage']}) pair (S1={A['S1']},S2={A['S2']}) "
          f"vs (n={B['stage']}) (S1={B['S1']},S2={B['S2']})  [{w}]")
gate("exactly two constrained cross-stage pairs at stages<=2 (E1, E2)",
     len(cp_pairs) == 2 and all(w == "P>P'" for (_a, _b, w) in cp_pairs))

# ---------------- symbolic setup: stage-3 coordinates -----------------------
# basis order: (chain3, V3, Lam3, L3, anti3)
ech, eV, eLam, eL, ean = [sp.Matrix([1 if i == j else 0 for i in range(5)]) for j in range(5)]
vc2 = ech + eV + eL
va2 = eLam + 2 * eL + ean
vp1 = vc2 + va2
I5 = sp.eye(5)

def completion_op(child, parent, u, al):
    return child * u.T + al * (I5 - parent * u.T)

cv, cg, b, ds, dg = sp.symbols("cv cg b ds dg")
bp = 1 - b            # MSR at the point (two children, mult 1 each)

# ---------------- (B1) LI branches, derived split systems -------------------
mu, nu = sp.symbols("mu nu")
# E1 LI: (Q1'): cv*a2 + mu*V - (mu*cv + cg)*c2 = 0 ; then (P1) with cv=cg=0:
Q1 = cv * va2 + mu * eV - (mu * cv + cg) * vc2
solQ1 = sp.solve([sp.Eq(Q1[i], 0) for i in range(5)], [cv, cg, mu], dict=True)
gate("E1 LI branch (Q1'): forces cv = cg = mu = 0",
     solQ1 == [{cv: 0, cg: 0, mu: 0}], str(solQ1))
P1 = bp * eV - b * eL - nu * (vc2 - b * vp1)
solP1 = sp.solve([sp.Eq(P1[i], 0) for i in range(5)], [b, nu], dict=True)
gate("E1 LI branch (P1): no solution with b + b' = 1 (empty over b, nu)",
     solP1 == [], str(solP1))
Q2 = ds * va2 + mu * (eL - ds * va2) - dg * vc2
solQ2 = sp.solve([sp.Eq(Q2[i], 0) for i in range(5)], [ds, dg, mu], dict=True)
gate("E2 LI branch (Q2'): forces ds = dg = mu = 0",
     solQ2 == [{ds: 0, dg: 0, mu: 0}], str(solQ2))
P2 = bp * eL - b * ean - nu * (vc2 - b * vp1)
solP2 = sp.solve([sp.Eq(P2[i], 0) for i in range(5)], [b, nu], dict=True)
gate("E2 LI branch (P2): no solution with b + b' = 1",
     solP2 == [], str(solP2))

# ---------------- (B2) parallel branches: RAW Groebner, no reduction --------
w1, w2, w3, w4, w5 = sp.symbols("w1 w2 w3 w4 w5")
wv = sp.Matrix([w1, w2, w3, w4, w5])
dc2 = (wv.T * vc2)[0]          # w . c2
dp1 = (wv.T * vp1)[0]          # w . p1
da2 = (wv.T * va2)[0]          # w . a2
# clear denominators: scale each op's u by its normalizer later; here build
# ops with u = w / (w.parent); multiply the equation by dp1*dc2 (E1) etc.
uc2 = wv / dc2
up1 = wv / dp1
ua2 = wv / da2

B_op = completion_op(vc2, vp1, up1, b)
Bp_op = completion_op(va2, vp1, up1, bp)
Cv_op = completion_op(eV, vc2, uc2, cv)
Cg_op = completion_op(eL, vc2, uc2, cg)
Ds_op = completion_op(eL, va2, ua2, ds)
Dg_op = completion_op(ean, va2, ua2, dg)

E1 = sp.expand(Cv_op * Bp_op - B_op * Cg_op)
E1c = [sp.numer(sp.together(E1[i, j])) for i in range(5) for j in range(5)]
# E1 parallel branch: unknowns w (direction), cv, cg, b -- does the ideal
# force w.a2 = 0?  saturate w.a2 != 0 and check trivial.
tS, tA = sp.symbols("tS tA")
polys_E1_sat = [sp.expand(p) for p in E1c] + [tS * dc2 * dp1 - 1, tA * da2 - 1]
G1 = sp.groebner(polys_E1_sat, tS, tA, cv, cg, b, w1, w2, w3, w4, w5, order="grevlex")
gate("E1 parallel branch: with w.a2 != 0 saturated, ideal is TRIVIAL "
     "(i.e. phi(anti2) = 0 is forced)", sp.Integer(1) in G1.exprs,
     f"basis size {len(G1.exprs)}")
# and E1 with w.a2 = 0 allowed is feasible (sanity: non-trivial ideal)
polys_E1 = [sp.expand(p) for p in E1c] + [tS * dc2 * dp1 - 1]
G1b = sp.groebner(polys_E1, tS, cv, cg, b, w1, w2, w3, w4, w5, order="grevlex")
gate("E1 parallel branch feasible when phi(anti2) = 0 allowed (sanity)",
     sp.Integer(1) not in G1b.exprs, f"basis size {len(G1b.exprs)}")

# E2 parallel branch: u_a2 = w/(w.a2) REQUIRES w.a2 != 0; E1 forces w.a2 = 0.
# For completeness: E1 & E2 jointly, all three u's parallel, saturated at all
# three normalizers nonzero -> must be trivial.
E2 = sp.expand(Ds_op * Bp_op - B_op * Dg_op)
E2c = [sp.numer(sp.together(E2[i, j])) for i in range(5) for j in range(5)]
polys_joint = ([sp.expand(p) for p in E1c] + [sp.expand(p) for p in E2c]
               + [tS * dc2 * dp1 * da2 - 1])
G3 = sp.groebner(polys_joint, tS, cv, cg, b, ds, dg, w1, w2, w3, w4, w5,
                 order="grevlex")
gate("E1+E2 all-parallel: saturated ideal TRIVIAL (joint infeasible)",
     sp.Integer(1) in G3.exprs, f"basis size {len(G3.exprs)}")

# ---------------- (C) numeric branch-free: raw 20-parameter minimization ----
from scipy.optimize import minimize
vc2n = np.array(vc2.T.tolist()[0], float)
va2n = np.array(va2.T.tolist()[0], float)
vp1n = np.array(vp1.T.tolist()[0], float)
eVn = np.eye(5)[1]; eLn = np.eye(5)[3]; eann = np.eye(5)[4]

def comp_np(child, parent, u, al):
    return np.outer(child, u) + al * (np.eye(5) - np.outer(parent, u))

def raw_resid(z):
    u0, up, ua = z[0:5], z[5:10], z[10:15]
    d0, dp_, da_ = u0 @ vp1n, up @ vc2n, ua @ va2n
    if min(abs(d0), abs(dp_), abs(da_)) < 1e-10:
        return 1e6
    u0, up, ua = u0 / d0, up / dp_, ua / da_
    b_ = z[15]
    Bn = comp_np(vc2n, vp1n, u0, b_)
    Bpn = comp_np(va2n, vp1n, u0, 1 - b_)
    Cvn = comp_np(eVn, vc2n, up, z[16])
    Cgn = comp_np(eLn, vc2n, up, z[17])
    Dsn = comp_np(eLn, va2n, ua, z[18])
    Dgn = comp_np(eann, va2n, ua, z[19])
    R1 = Cvn @ Bpn - Bn @ Cgn
    R2 = Dsn @ Bpn - Bn @ Dgn
    return float(np.sum(R1 * R1) + np.sum(R2 * R2))

best = np.inf
for seed in range(80):
    z0 = np.random.default_rng(seed).standard_normal(20)
    r = minimize(raw_resid, z0, method="Nelder-Mead",
                 options=dict(maxiter=40000, xatol=1e-14, fatol=1e-16))
    best = min(best, float(r.fun))
gate("raw CPOBC(E1+E2) ABSOLUTE residual bounded away from 0 (80 starts)",
     best > 1e-3, f"min = {best:.6e}")

# ---------------- (D) normal-form lemma checks ------------------------------
rng = np.random.default_rng(5)
# scalar + rank-1 with state action == completion form: construct random
# A = al*I + r s^T with A p = x, check it rewrites as completion.
p = rng.standard_normal(5); x = rng.standard_normal(5)
al_ = 0.37
s = rng.standard_normal(5); s = s / (s @ p)             # <s,p> = 1
r = x - al_ * p                                          # forced by A p = x
A = al_ * np.eye(5) + np.outer(r, s)
Acomp = np.outer(x, s) + al_ * (np.eye(5) - np.outer(p, s))
gate("normal form: scalar+rank1 with state action == completion form",
     np.abs(A - Acomp).max() < 1e-12)
# per-transition u's + operator MSR forces shared u (children LI):
# solve sum_j |c^j><u_j| = |c><v| for u_j: with c^j LI the row space forces
# u_j = v for all j.  Check by least squares on the point's two children.
c1, c2v = vc2n, va2n
v = rng.standard_normal(5)
# unknowns u1, u2 solving |c1>u1^T + |c2>u2^T = |c1+c2>v^T
M = np.zeros((25, 10))
for i in range(5):
    for j in range(5):
        M[i * 5 + j, j] = c1[i]
        M[i * 5 + j, 5 + j] = c2v[i]
rhs = np.outer(c1 + c2v, v).ravel()
sol, res2, rk, _sv = np.linalg.lstsq(M, rhs, rcond=None)
gate("operator MSR with per-transition u's forces u1 = u2 = v (unique lstsq)",
     rk == 10 and np.abs(sol[:5] - v).max() < 1e-10 and np.abs(sol[5:] - v).max() < 1e-10,
     f"rank={rk}")

print(f"\n(total {time.time()-t0:.1f} s)")
print("ALL GATES:", all(ok for _n, ok, _d in GATES))
for nm, ok, dt in GATES:
    if not ok:
        print("  FAILED:", nm, dt)
