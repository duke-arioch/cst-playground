"""
tobc_diag.py -- diagnostics for the two anomalies:
 (1) raw single-pair completion minimization found relative residual ~1e-32:
     artifact (denominator ||A B'||^2 rewards ||u|| -> inf) or a real solution
     that the branch analysis missed?  Rerun with ABSOLUTE residual, print the
     winning parameters, check R at them, track ||u||.
 (2) general-Z probe stuck at 1.7e-2 under GD: solve properly by cyclic exact
     per-parent block least squares (KKT with state-action + MSR equality).
 (3) CPOBC first-pair: Groebner with saturation phiC*phi0 != 0 instead of solve.
"""
import sys, itertools, time
from collections import defaultdict
REPO = r"C:\Users\matth\workspaces\aio\cst-playground"
sys.path.insert(0, REPO)
import numpy as np
from fastdp import canon_poset, ideals_and_maxelts

t0 = time.time()

# ---------------- shared enumeration (same as verdict script) ---------------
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

def poset_pairs(m, n):
    return sorted((i, j) for i in range(n) for j in range(n) if (m >> (i * n + j)) & 1)

CH2 = [m for m in classes[2] if poset_pairs(m, 2)][0]

# stage-3 coordinate model of the first diamond
name3 = {}
for m in classes[3]:
    pr = poset_pairs(m, 3)
    deg_out = [sum(1 for (i, j) in pr if i == x) for x in range(3)]
    if len(pr) == 3: name3[m] = "chain3"
    elif len(pr) == 0: name3[m] = "anti3"
    elif len(pr) == 1: name3[m] = "L3"
    elif max(deg_out) == 2: name3[m] = "V3"
    else: name3[m] = "Lam3"
e = {}
order3 = ["chain3", "V3", "Lam3", "L3", "anti3"]
for i, k in enumerate(order3):
    e[k] = np.eye(5)[i]
v_c2 = e["chain3"] + e["V3"] + e["L3"]
v_a2 = e["Lam3"] + 2 * e["L3"] + e["anti3"]
v_p1 = v_c2 + v_a2
v_V3, v_L3 = e["V3"], e["L3"]

def completion(child, parent, u, al):
    return np.outer(child, u) + al * (np.eye(5) - np.outer(parent, u))

# --------------------------- (1) absolute-residual raw minimization ---------
from scipy.optimize import minimize
def resid_abs(z):
    uq, up = z[0:5], z[5:10]
    dq, dp = uq @ v_p1, up @ v_c2
    if abs(dq) < 1e-12 or abs(dp) < 1e-12:
        return 1e6
    uq, up = uq / dq, up / dp
    b_ = z[10]; bp_ = 1.0 - b_
    A2 = completion(v_V3, v_c2, up, z[11])
    A2p = completion(v_L3, v_c2, up, z[12])
    B1 = completion(v_c2, v_p1, uq, b_)
    B1p = completion(v_a2, v_p1, uq, bp_)
    R = A2 @ B1p - A2p @ B1
    return float(np.sum(R * R))

best = None
for seed in range(60):
    z0 = np.random.default_rng(seed).standard_normal(13)
    r = minimize(resid_abs, z0, method="Nelder-Mead",
                 options=dict(maxiter=40000, xatol=1e-14, fatol=1e-16))
    if best is None or r.fun < best[0]:
        best = (float(r.fun), r.x.copy(), seed)
val, z, seed = best
uq, up = z[0:5], z[5:10]
uqN = uq / (uq @ v_p1); upN = up / (up @ v_c2)
print(f"(1) ABSOLUTE residual min over 60 starts: {val:.6e}  (seed {seed})")
print(f"    ||u_q||={np.linalg.norm(uqN):.3e}  ||u_p||={np.linalg.norm(upN):.3e}  "
      f"b={z[10]:.4f} a={z[11]:.4f} a'={z[12]:.4f}")
cosang = (uqN @ upN) / (np.linalg.norm(uqN) * np.linalg.norm(upN))
print(f"    cos(angle(u_q,u_p)) = {cosang:.6f};  ab'-a'b = "
      f"{z[11]*(1-z[10]) - z[12]*z[10]:.4e}")
# continue the best point with a few polish rounds
for _ in range(6):
    r = minimize(resid_abs, z, method="Nelder-Mead",
                 options=dict(maxiter=60000, xatol=1e-16, fatol=1e-18))
    z = r.x
print(f"    after polish: {r.fun:.6e}  ||u_q||={np.linalg.norm(z[0:5]/(z[0:5]@v_p1)):.3e}")

# --------------------------- (2) general-Z cyclic exact block solve ---------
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
            if ob in seen: continue
            seen.add(ob)
            tind[(n, mask, ob)] = len(TL)
            TL.append(dict(tid=len(TL), stage=n, parent=mask, child=cm, mult=len(ob)))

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
            if cp in seenp: continue
            seenp.add(cp)
            mem3.append(dict(stage=n, parent=mask,
                             t1=tind[(n, mask, aut_orbit(mask, n, S1))],
                             t2=tind[(n, mask, aut_orbit(mask, n, S2))],
                             key=marked_canon(mask, n, S1 | S2, S1, S2)))
fam3 = defaultdict(list)
for mm in mem3:
    fam3[mm["key"]].append(mm)
pairs3 = [(A, B) for f in fam3.values() for A in f for B in f if A["stage"] > B["stage"]]
parents3 = [(n, m) for n in range(1, 4) for m in classes[n]]
print(f"\n(2) general-Z cyclic block solve: {len(TL)} ops, {len(pairs3)} pairs, "
      f"{len(parents3)} parents")

rng = np.random.default_rng(11)
OPS = np.zeros((len(TL), D4, D4))
for t in TL:
    p = M4[(t["stage"], t["parent"])]; x = M4[(t["stage"] + 1, t["child"])]
    OPS[t["tid"]] = np.outer(x, p) / (p @ p) + 0.2 * rng.standard_normal((D4, D4)) @ (
        np.eye(D4) - np.outer(p, p) / (p @ p))

def res_all(OPS):
    r = 0.0
    for (A, B) in pairs3:
        R = OPS[A["t1"]] @ OPS[B["t2"]] - OPS[A["t2"]] @ OPS[B["t1"]]
        r += np.sum(R * R)
    return r

def solve_parent_block(OPS, pn, pm):
    """exact LS update of all ops of parent (pn,pm), others fixed, with
    A|p>=|x> and MSR sum mult A = I as hard constraints (KKT)."""
    ts = [t for t in TL if (t["stage"], t["parent"]) == (pn, pm)]
    ids = [t["tid"] for t in ts]
    k = len(ids); NB = k * D4 * D4
    colof = {tid: i for i, tid in enumerate(ids)}
    AT_A = np.zeros((NB, NB)); AT_b = np.zeros(NB)
    for (A, B) in pairs3:
        inU = A["t1"] in colof or A["t2"] in colof
        inL = B["t1"] in colof or B["t2"] in colof
        if not inU and not inL:
            continue
        # residual R = X1 Y2' - X2 Y1 with (X upper ops, Y lower ops)
        terms = [(A["t1"], B["t2"], +1), (A["t2"], B["t1"], -1)]
        Krows = np.zeros((D4 * D4, NB)); const = np.zeros(D4 * D4)
        for (tu, tl, sg) in terms:
            if tu in colof and tl in colof:
                # both unknown: linearize around current value of the lower one
                Krows[:, colof[tu] * 256:(colof[tu] + 1) * 256] += sg * np.kron(OPS[tl].T, np.eye(D4))
            elif tu in colof:
                Krows[:, colof[tu] * 256:(colof[tu] + 1) * 256] += sg * np.kron(OPS[tl].T, np.eye(D4))
            elif tl in colof:
                Krows[:, colof[tl] * 256:(colof[tl] + 1) * 256] += sg * np.kron(np.eye(D4), OPS[tu])
            else:
                const += sg * (OPS[tu] @ OPS[tl]).ravel()
        AT_A += Krows.T @ Krows
        AT_b += Krows.T @ (-const)
    # hard constraints: for each op X_i: X_i p = x_i  (D4 eqs each);
    # MSR: sum mult_i X_i = I  (D4*D4 eqs)
    p = M4[(pn, pm)]
    Crows, crhs = [], []
    for t in ts:
        x = M4[(t["stage"] + 1, t["child"])]
        for r_ in range(D4):
            row = np.zeros(NB)
            row[colof[t["tid"]] * 256 + r_ * D4:(colof[t["tid"]]) * 256 + r_ * D4 + D4] = p
            Crows.append(row); crhs.append(x[r_])
    for r_ in range(D4):
        for c_ in range(D4):
            row = np.zeros(NB)
            for t in ts:
                row[colof[t["tid"]] * 256 + r_ * D4 + c_] = t["mult"]
            Crows.append(row); crhs.append(1.0 if r_ == c_ else 0.0)
    C = np.array(Crows); d = np.array(crhs)
    # KKT
    nc = len(d)
    K = np.zeros((NB + nc, NB + nc))
    K[:NB, :NB] = AT_A + 1e-10 * np.eye(NB)
    K[:NB, NB:] = C.T; K[NB:, :NB] = C
    rhs = np.concatenate([AT_b, d])
    sol = np.linalg.lstsq(K, rhs, rcond=None)[0][:NB]
    for tid in ids:
        OPS[tid] = sol[colof[tid] * 256:(colof[tid] + 1) * 256].reshape(D4, D4)
    return OPS

hist = [res_all(OPS)]
for sweep in range(25):
    for (pn, pm) in parents3:
        OPS = solve_parent_block(OPS, pn, pm)
    hist.append(res_all(OPS))
print("    residual path:", " ".join(f"{h:.3e}" for h in hist[:8]),
      "...", f"final={hist[-1]:.6e}")
ok = all(np.abs(OPS[t['tid']] @ M4[(t['stage'], t['parent'])]
                - M4[(t['stage'] + 1, t['child'])]).max() < 1e-8 for t in TL)
print(f"    state-action constraints hold: {ok}")

# --------------------------- (3) CPOBC first pair via Groebner --------------
import sympy as sp
phiC, phiA, phiL, a, ap, b, bp, tvar = sp.symbols("phiC phiA phiL a ap b bp t")
vecs = dict(
    vc2={"chain3": 1, "V3": 1, "L3": 1},
    va2={"Lam3": 1, "L3": 2, "anti3": 1},
)
vp1 = defaultdict(int)
for k, v in vecs["vc2"].items(): vp1[k] += v
for k, v in vecs["va2"].items(): vp1[k] += v
phi0 = phiC + phiA
def comb(*terms):
    out = defaultdict(lambda: sp.Integer(0))
    for coef, vec in terms:
        for k, v in vec.items():
            out[k] += coef * v
    return out
LHS = comb((phiA, {"V3": 1}), (-a * phiA, vecs["vc2"]), (a * phiC, vecs["va2"]),
           (-a * bp * phiC, dict(vp1)))
RHS = comb((phiL, vecs["vc2"]), (-b * phiL, dict(vp1)), (b * phi0, {"L3": 1}),
           (-ap * b * phi0, vecs["vc2"]))
polys = [sp.expand(LHS[k] - RHS[k]) for k in ("chain3", "V3", "Lam3", "L3", "anti3")]
polys.append(sp.expand(tvar * phiC * phi0 - 1))          # saturation: phiC, phi0 != 0
G = sp.groebner(polys, tvar, phiA, phiL, a, ap, b, bp, phiC, order="lex")
is_infeasible = (1 in [g for g in G.exprs]) or (sp.Integer(1) in G.exprs)
print(f"\n(3) CPOBC first-pair Groebner basis (saturated phiC*phi0 != 0):")
print(f"    trivial ideal (infeasible) = {is_infeasible}")
if not is_infeasible:
    print(f"    basis size {len(G.exprs)}; sample generators:")
    for g in G.exprs[:6]:
        print("     ", g)

print(f"\n(total {time.time()-t0:.1f} s)")
