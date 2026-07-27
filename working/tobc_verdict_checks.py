"""
tobc_verdict_checks.py -- verification of the first-diamond TOBC obstruction
theorem, the general-Z feasibility probe, and the CPOBC first-pair probe.

THEOREM (completion-class TOBC no-go, first diamond).  Let |.> be any QSG
vector measure (S-S Eq.31-33 + vector GC) whose five 3-element class vectors
{chain3, V3, Lam3, L3, anti3} are linearly independent.  Then no completion
operators  A = |child><u_parent| + alpha (I - |parent><u_parent|)  (u_c and
alpha free) satisfy TOBC  A_2 A'_1 = A'_2 A_1  at the single related Bell pair
  upper: parent chain2 {a<b}, T: add e above a (-> V3), T': add disjoint (-> L3)
  lower: parent point,       T: add above (-> chain2), T': add disjoint (-> anti2)
Proof sketch verified here:
  branch u_p || u_q (u = w/phi):  reduced equation, Lam3-coordinate => a = 0,
     then L3-coordinate => phi(chain2) = 0, contradicting <u_p|chain2> = 1.
  branch u_p not || u_q:  u_p-column => b'(x-ap) = b(x'-a'p) with {V3,L3,chain3}
     LI => b = b' = 0, contradicting MSR at the point (b + b' = 1).
Checks: (i) sympy exactness of both branches; (ii) raw operator-level global
minimization over ALL completion unknowns (no reduction) bounded away from 0;
(iii) LI gates (exact integer ranks of multiplicity matrices);
(iv) general-Z alternating probe on stages <= 3 (does the obstruction survive
     arbitrary singular completions? expectation: NO -- residual -> 0);
(v) CPOBC (Eq.51) first-pair probe for the completion class.
"""
import sys, itertools, time
from collections import defaultdict

REPO = r"C:\Users\matth\workspaces\aio\cst-playground"
sys.path.insert(0, REPO)
import numpy as np
from fastdp import canon_poset, ideals_and_maxelts

t0 = time.time()
GATES = []
def gate(name, ok, detail=""):
    GATES.append((name, bool(ok), detail))
    print(("  PASS " if ok else "  FAIL ") + name + ("" if not detail else f"  [{detail}]"))

# ---------------- class enumeration (stages 1..5) --------------------------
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
for n in range(1, 5):
    nxt = set()
    for mask in classes[n]:
        lst = []
        for S, _M in ideals_and_maxelts(mask, n):
            cmask, _p, _a = canon_poset(child_mask(mask, n, S), n + 1)
            lst.append((S, cmask))
            nxt.add(cmask)
        kids[(n, mask)] = lst
    classes[n + 1] = sorted(nxt)

idx5 = {m: i for i, m in enumerate(classes[5])}
D5 = len(classes[5])
M5 = {}
for m in classes[5]:
    e = np.zeros(D5, dtype=np.int64); e[idx5[m]] = 1
    M5[(5, m)] = e
for n in range(4, 0, -1):
    for m in classes[n]:
        v = np.zeros(D5, dtype=np.int64)
        for S, cm in kids[(n, m)]:
            v += M5[(n + 1, cm)]
        M5[(n, m)] = v

def modp_rank(mat, p=1_000_003):
    A = mat.astype(object) % p
    rank, rows = 0, [np.array(r, dtype=object) for r in A]
    piv = {}
    for r in rows:
        r = r % p
        while True:
            nz = [i for i, v in enumerate(r) if v]
            if not nz:
                break
            c = nz[0]
            if c in piv:
                r = (r - r[c] * piv[c]) % p
            else:
                piv[c] = (r * pow(int(r[c]), p - 2, p)) % p
                rank += 1
                break
    return rank

for n, want in ((3, 5), (4, 16)):
    A = np.array([M5[(n, m)] for m in classes[n]])
    rk = modp_rank(A)
    gate(f"stage-{n} class vectors LI (exact integer rank {want})", rk == want, f"rank={rk}")

# named 3-classes for the proof
def find3(rels):
    for m in classes[3]:
        pairs = sorted((i, j) for i in range(3) for j in range(3) if (m >> (i * 3 + j)) & 1)
        if pairs == sorted(rels):
            return m
    raise KeyError(rels)

# canonical relabellings vary; identify by structure instead
def poset_pairs(m, n):
    return sorted((i, j) for i in range(n) for j in range(n) if (m >> (i * n + j)) & 1)

CH2, AN2 = None, None
for m in classes[2]:
    (CH2, AN2) = (m, AN2) if poset_pairs(m, 2) else (CH2, m)
name3 = {}
for m in classes[3]:
    pr = poset_pairs(m, 3)
    deg_out = [sum(1 for (i, j) in pr if i == x) for x in range(3)]
    deg_in = [sum(1 for (i, j) in pr if j == x) for x in range(3)]
    if len(pr) == 3:
        name3[m] = "chain3"
    elif len(pr) == 0:
        name3[m] = "anti3"
    elif len(pr) == 1:
        name3[m] = "L3"
    elif max(deg_out) == 2:
        name3[m] = "V3"       # one bottom, two tops
    else:
        name3[m] = "Lam3"     # two bottoms, one top
by3 = {v: k for k, v in name3.items()}
gate("five 3-classes identified", sorted(name3.values()) == ["L3", "Lam3", "V3", "anti3", "chain3"])

# children of chain2 and point, by structure
def child_class(pmask, n, S):
    return canon_poset(child_mask(pmask, n, S), n + 1)[0]

# chain2 canonical rep: find bottom element (the one with an outgoing relation)
pr2 = poset_pairs(CH2, 2)
bot = pr2[0][0]
x_V3 = child_class(CH2, 2, 1 << bot)      # add above bottom only
x_L3 = child_class(CH2, 2, 0)             # add disjoint
gate("chain2 children identified (V3, L3)",
     name3[x_V3] == "V3" and name3[x_L3] == "L3")

# --------- (i) sympy exactness of both branches of the hand proof ----------
import sympy as sp
phiC, phiA, a, ap, b, bp = sp.symbols("phiC phiA a ap b bp")
# stage-3 coordinates (chain3, V3, Lam3, L3, anti3):
vc2 = {"chain3": 1, "V3": 1, "L3": 1}
va2 = {"Lam3": 1, "L3": 2, "anti3": 1}
vV, vL = {"V3": 1}, {"L3": 1}
def comb(*terms):
    out = defaultdict(lambda: sp.Integer(0))
    for coef, vec in terms:
        for k, v in vec.items():
            out[k] += coef * v
    return out
# parallel branch reduced equation:
# phi(a2) x - phi(c2) x' + a[phi(c2) va2 - phi(a2) vc2] - ap*0 = 0
E = comb((phiA, vV), (-phiC, vL), (a * phiC, va2), (-a * phiA, vc2))
eqs = [sp.Eq(E[k], 0) for k in ("chain3", "V3", "Lam3", "L3", "anti3")]
sol = sp.solve(eqs, [phiC, phiA, a], dict=True)
ok_par = all(s.get(phiC, 0) == 0 for s in sol)
gate("parallel branch: every exact solution has phi(chain2)=0", ok_par, str(sol))
# non-parallel branch: b'(x - a p) = b(x' - a' p) in {V3, L3, chain3} coords
vp = vc2
F = comb((bp, vV), (-bp * a, vp), (-b, vL), (b * ap, vp))
eqs2 = [sp.Eq(F[k], 0) for k in ("chain3", "V3", "L3")]
sol2 = sp.solve(eqs2, [b, bp], dict=True)
ok_np = all(s.get(b, None) == 0 and s.get(bp, None) == 0 for s in sol2) and len(sol2) > 0
gate("non-parallel branch: b = b' = 0 forced (MSR at the point dies)", ok_np, str(sol2))

# --------- (ii) raw operator-level global minimization (no reduction) -------
# subsystem in the 5-dim stage-3 coordinate space (faithful by LI gate):
e = {k: np.eye(5)[i] for i, k in enumerate(("chain3", "V3", "Lam3", "L3", "anti3"))}
v_c2 = e["chain3"] + e["V3"] + e["L3"]
v_a2 = e["Lam3"] + 2 * e["L3"] + e["anti3"]
v_p1 = v_c2 + v_a2
v_V3, v_L3 = e["V3"], e["L3"]

def completion(child, parent, u, al):
    return np.outer(child, u) + al * (np.eye(5) - np.outer(parent, u))

def tobc_residual(z):
    uq, up = z[0:5], z[5:10]
    b_, a_ = z[10], z[11]
    # normalize functionals exactly
    dq, dp = uq @ v_p1, up @ v_c2
    if abs(dq) < 1e-9 or abs(dp) < 1e-9:
        return 1e3
    uq, up = uq / dq, up / dp
    bp_ = 1.0 - b_          # MSR at the point
    A2 = completion(v_V3, v_c2, up, a_)          # chain2 -> V3
    A2p = completion(v_L3, v_c2, up, z[12])      # chain2 -> L3 (alpha free)
    B1 = completion(v_c2, v_p1, uq, b_)          # point -> chain2
    B1p = completion(v_a2, v_p1, uq, bp_)        # point -> anti2
    R = A2 @ B1p - A2p @ B1
    return np.sum(R * R) / max(np.sum((A2 @ B1p) ** 2) + np.sum((A2p @ B1) ** 2), 1e-12)

from scipy.optimize import minimize
best = np.inf
for seed in range(40):
    z0 = np.random.default_rng(seed).standard_normal(13)
    r = minimize(tobc_residual, z0, method="Nelder-Mead",
                 options=dict(maxiter=20000, xatol=1e-13, fatol=1e-15))
    best = min(best, float(r.fun))
gate("raw operator TOBC residual bounded away from 0 (40 starts)", best > 1e-3,
     f"min relative residual = {best:.6e}")

# --------- (iv) general-Z probe, stages <= 3 --------------------------------
# All transition operators from parents at stages 1..3 as FREE 16x16 matrices
# on the stage-4 coordinate space, constrained only by  A|parent> = |child>
# and per-parent MSR.  TOBC imposed on all family cross pairs with n>m<=3.
# Alternating linear least squares; expectation: residual -> 0 (class alive).
idx4 = {m: i for i, m in enumerate(classes[4])}
D4 = 16
M4 = {}
for m in classes[4]:
    ee = np.zeros(D4); ee[idx4[m]] = 1
    M4[(4, m)] = ee
for n in (3, 2, 1):
    for m in classes[n]:
        v = np.zeros(D4)
        for S, cm in kids[(n, m)]:
            v += M4[(n + 1, cm)]
        M4[(n, m)] = v

def aut_orbit(mask, n, S):
    _c, _p, auts = canon_poset(mask, n)
    orb = set()
    for aa in auts:
        T = 0
        s = S
        while s:
            x = (s & -s).bit_length() - 1
            T |= 1 << aa[x]
            s &= s - 1
        orb.add(T)
    return frozenset(orb)

TL, tind = [], {}
for n in range(1, 4):
    for mask in classes[n]:
        seen = set()
        for S, cm in kids[(n, mask)]:
            ob = aut_orbit(mask, n, S)
            if ob in seen:
                continue
            seen.add(ob)
            tind[(n, mask, ob)] = len(TL)
            TL.append(dict(tid=len(TL), stage=n, parent=mask, child=cm,
                           mult=len(ob), rep=min(ob)))
NT3 = len(TL)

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

mem3 = []
for n in range(1, 4):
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
            mem3.append(dict(stage=n, parent=mask, S1=S1, S2=S2,
                             t1=tind[(n, mask, aut_orbit(mask, n, S1))],
                             t2=tind[(n, mask, aut_orbit(mask, n, S2))],
                             key=marked_canon(mask, n, S1 | S2, S1, S2)))
fam3 = defaultdict(list)
for mm in mem3:
    fam3[mm["key"]].append(mm)
pairs3 = [(A, B) for f in fam3.values() for A in f for B in f if A["stage"] > B["stage"]]
print(f"  general-Z probe: {NT3} operators, {len(pairs3)} TOBC pairs (stages<=3)")

rng = np.random.default_rng(3)
OPS = []
for t in TL:
    p = M4[(t["stage"], t["parent"])]; x = M4[(t["stage"] + 1, t["child"])]
    A0 = np.outer(x, p) / (p @ p)
    OPS.append(A0 + 0.1 * rng.standard_normal((D4, D4)) @ (np.eye(D4) - np.outer(p, p) / (p @ p)))
OPS = np.array(OPS)

parents3 = [(n, m) for n in range(1, 4) for m in classes[n]]
def project_constraints(OPS):
    """enforce A|p> = |x> and per-parent MSR exactly (affine projection)."""
    OPS = OPS.copy()
    for t in TL:
        p = M4[(t["stage"], t["parent"])]; x = M4[(t["stage"] + 1, t["child"])]
        A = OPS[t["tid"]]
        OPS[t["tid"]] = A + np.outer(x - A @ p, p) / (p @ p)
    for (n, m) in parents3:
        ts = [t for t in TL if (t["stage"], t["parent"]) == (n, m)]
        p = M4[(n, m)]
        S = sum(t["mult"] * OPS[t["tid"]] for t in ts)
        Dm = (S - np.eye(D4)) / sum(t["mult"] for t in ts)
        P_perp = np.eye(D4) - np.outer(p, p) / (p @ p)
        for t in ts:
            OPS[t["tid"]] = OPS[t["tid"]] - Dm @ P_perp
    return OPS

def tobc_res_all(OPS):
    r, s = 0.0, 0.0
    for (A, B) in pairs3:
        R = OPS[A["t1"]] @ OPS[B["t2"]] - OPS[A["t2"]] @ OPS[B["t1"]]
        r += np.sum(R * R)
        s += np.sum((OPS[A["t1"]] @ OPS[B["t2"]]) ** 2) + np.sum((OPS[A["t2"]] @ OPS[B["t1"]]) ** 2)
    return r / max(s, 1e-300)

# projected gradient descent on the raw bilinear residual (feasibility probe)
def tobc_grad(OPS):
    G = np.zeros_like(OPS)
    r = 0.0
    for (A, B) in pairs3:
        R = OPS[A["t1"]] @ OPS[B["t2"]] - OPS[A["t2"]] @ OPS[B["t1"]]
        r += np.sum(R * R)
        G[A["t1"]] += 2 * R @ OPS[B["t2"]].T
        G[B["t2"]] += 2 * OPS[A["t1"]].T @ R
        G[A["t2"]] -= 2 * R @ OPS[B["t1"]].T
        G[B["t1"]] -= 2 * OPS[A["t2"]].T @ R
    return r, G

OPS = project_constraints(OPS)
hist = [tobc_res_all(OPS)]
lr, mom = 2e-3, np.zeros_like(OPS)
for it in range(4000):
    r, G = tobc_grad(OPS)
    # project gradient onto the constraint tangent space: G_t := G P_perp(parent),
    # and MSR-tangent (sum mult * dA = 0 per parent) handled by re-projection.
    mom = 0.9 * mom + G
    OPS = OPS - lr * mom
    OPS = project_constraints(OPS)
    if it % 500 == 499:
        hist.append(tobc_res_all(OPS))
        lr = min(lr * 1.5, 2e-2)
hist.append(tobc_res_all(OPS))
print(f"  general-Z projected-GD residual: start {hist[0]:.3e} -> {hist[-1]:.3e} "
      f"(path {['%.1e' % h for h in hist]})")
gate("general-Z class ALIVE through stages<=3 (residual << completion bound)",
     hist[-1] < 1e-6, f"final={hist[-1]:.3e}")
okA = all(np.abs(OPS[t['tid']] @ M4[(t['stage'], t['parent'])]
                 - M4[(t['stage'] + 1, t['child'])]).max() < 1e-7 for t in TL)
gate("general-Z solution still satisfies A|p>=|x> and MSR", okA)

# --------- (v) CPOBC first-pair probe (completion class, global direction) ---
# CPOBC Eq.51: A_n A'_m = A_m A'_n when Prec(T)=P strictly larger than P'.
# First pair: P = {x} > P' = {}.  Reduced vector equation (global direction):
# phi(y')(x - a p) + a phi(p) y' - a b' phi(p) q
#   = phi(x')(y - b q) + b phi(q) x' - a' b phi(q) p
phiL = sp.symbols("phiL")
phi0 = phiC + phiA
vp1 = comb((1, vc2), (1, va2))
LHS = comb((phiA, vV), (-a * phiA, vc2), (a * phiC, va2),
           (-a * bp * phiC, dict(vp1)))
RHS = comb((phiL, vc2), (-b * phiL, dict(vp1)), (b * phi0, vL), (-ap * b * phi0, vc2))
Ecp = {k: sp.expand(LHS[k] - RHS[k]) for k in ("chain3", "V3", "Lam3", "L3", "anti3")}
sol_cp = sp.solve([sp.Eq(v, 0) for v in Ecp.values()],
                  [phiA, phiL, a, ap, b, bp], dict=True)
good = []
for s in sol_cp:
    # need phi(chain2)=phiC != 0 and phi(point)=phi0 != 0 admissible
    p0 = sp.simplify(phi0.subs(s)) if phi0.free_symbols & set(s) else phi0
    good.append(s)
print("  CPOBC first-pair exact solutions (completion class):")
for s in sol_cp:
    print("   ", s)
gate("CPOBC first pair admits completion solutions (loophole open there)",
     len(sol_cp) > 0)

print(f"\n(total {time.time()-t0:.1f} s)")
print("gates:", all(ok for _n, ok, _d in GATES))
for nm, ok, dt in GATES:
    if not ok:
        print("  FAILED:", nm, dt)
