"""
tobc_final_probes.py -- (A) general-Z cyclic solve with CORRECT row-major kron
identities: vec_row(A X) = (A kron I) vec_row(X);  vec_row(X B) = (I kron B^T).
(B) CPOBC completion probe, stages <= 3, per-parent independent functionals
(CPOBC does NOT force the global direction -- branch analysis differs).
"""
import sys, itertools, time
from collections import defaultdict
REPO = r"C:\Users\matth\workspaces\aio\cst-playground"
sys.path.insert(0, REPO)
import numpy as np
from fastdp import canon_poset, ideals_and_maxelts

t0 = time.time()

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
            TL.append(dict(tid=len(TL), stage=n, parent=mask, child=cm,
                           mult=len(ob), rep=min(ob)))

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
            mem3.append(dict(stage=n, parent=mask, S1=S1, S2=S2,
                             t1=tind[(n, mask, aut_orbit(mask, n, S1))],
                             t2=tind[(n, mask, aut_orbit(mask, n, S2))],
                             key=marked_canon(mask, n, S1 | S2, S1, S2)))
fam3 = defaultdict(list)
for mm in mem3:
    fam3[mm["key"]].append(mm)
pairs3 = [(A, B) for f in fam3.values() for A in f for B in f if A["stage"] > B["stage"]]
parents3 = [(n, m) for n in range(1, 4) for m in classes[n]]

# ---------------- (A) general-Z cyclic block solve, fixed krons -------------
rng = np.random.default_rng(11)
OPS = np.zeros((len(TL), D4, D4))
for t in TL:
    p = M4[(t["stage"], t["parent"])]; x = M4[(t["stage"] + 1, t["child"])]
    OPS[t["tid"]] = np.outer(x, p) / (p @ p) + 0.2 * rng.standard_normal((D4, D4)) @ (
        np.eye(D4) - np.outer(p, p) / (p @ p))

def res_all(OPS):
    return sum(np.sum((OPS[A["t1"]] @ OPS[B["t2"]] - OPS[A["t2"]] @ OPS[B["t1"]]) ** 2)
               for (A, B) in pairs3)

def solve_parent_block(OPS, pn, pm, damp):
    ts = [t for t in TL if (t["stage"], t["parent"]) == (pn, pm)]
    ids = [t["tid"] for t in ts]
    k = len(ids); NB = k * 256
    colof = {tid: i for i, tid in enumerate(ids)}
    AT_A = np.zeros((NB, NB)); AT_b = np.zeros(NB)
    for (A, B) in pairs3:
        involved = [tid for tid in (A["t1"], A["t2"], B["t1"], B["t2"]) if tid in colof]
        if not involved:
            continue
        Krows = np.zeros((256, NB)); const = np.zeros(256)
        for (tu, tl, sg) in ((A["t1"], B["t2"], +1), (A["t2"], B["t1"], -1)):
            if tu in colof:                     # unknown X (upper): X @ OPS[tl]
                Krows[:, colof[tu] * 256:(colof[tu] + 1) * 256] += sg * np.kron(np.eye(D4), OPS[tl].T)
            elif tl in colof:                   # unknown Y (lower): OPS[tu] @ Y
                Krows[:, colof[tl] * 256:(colof[tl] + 1) * 256] += sg * np.kron(OPS[tu], np.eye(D4))
            else:
                const += sg * (OPS[tu] @ OPS[tl]).ravel()
        AT_A += Krows.T @ Krows
        AT_b += Krows.T @ (-const)
    # damping toward current value stabilizes the cyclic iteration
    cur = np.concatenate([OPS[tid].ravel() for tid in ids])
    AT_A += damp * np.eye(NB); AT_b += damp * cur
    p = M4[(pn, pm)]
    Crows, crhs = [], []
    for t in ts:
        x = M4[(t["stage"] + 1, t["child"])]
        for r_ in range(D4):
            row = np.zeros(NB)
            row[colof[t["tid"]] * 256 + r_ * D4: colof[t["tid"]] * 256 + r_ * D4 + D4] = p
            Crows.append(row); crhs.append(x[r_])
    for r_ in range(D4):
        for c_ in range(D4):
            row = np.zeros(NB)
            for t in ts:
                row[colof[t["tid"]] * 256 + r_ * D4 + c_] = t["mult"]
            Crows.append(row); crhs.append(1.0 if r_ == c_ else 0.0)
    C = np.array(Crows); d = np.array(crhs)
    nc = len(d)
    K = np.zeros((NB + nc, NB + nc))
    K[:NB, :NB] = AT_A
    K[:NB, NB:] = C.T; K[NB:, :NB] = C
    rhs = np.concatenate([AT_b, d])
    sol = np.linalg.lstsq(K, rhs, rcond=None)[0][:NB]
    NEW = OPS.copy()
    for tid in ids:
        NEW[tid] = sol[colof[tid] * 256:(colof[tid] + 1) * 256].reshape(D4, D4)
    return NEW

hist = [res_all(OPS)]
damp = 1.0
for sweep in range(40):
    for (pn, pm) in parents3:
        cand = solve_parent_block(OPS, pn, pm, damp)
        if res_all(cand) <= res_all(OPS) + 1e-12:
            OPS = cand
    r = res_all(OPS)
    hist.append(r)
    damp = max(damp * 0.7, 1e-8)
print("(A) general-Z cyclic (fixed krons, damped, monotone):")
print("    residual path:", " ".join(f"{h:.2e}" for h in hist[:10]), f"... final={hist[-1]:.6e}")
okA = all(np.abs(OPS[t['tid']] @ M4[(t['stage'], t['parent'])]
                 - M4[(t['stage'] + 1, t['child'])]).max() < 1e-7 for t in TL)
msr_ok = True
for (pn, pm) in parents3:
    S = sum(t["mult"] * OPS[t["tid"]] for t in TL if (t["stage"], t["parent"]) == (pn, pm))
    if np.abs(S - np.eye(D4)).max() > 1e-7:
        msr_ok = False
print(f"    state-action ok: {okA};  MSR ok: {msr_ok}")
if hist[-1] < 1e-14:
    # non-commutativity certificate
    nc_max = 0.0
    for i in range(len(TL)):
        for j in range(i):
            nc_max = max(nc_max, np.abs(OPS[i] @ OPS[j] - OPS[j] @ OPS[i]).max())
    print(f"    GENERAL-Z ALIVE at stages<=3; max commutator entry = {nc_max:.3e}")
np.save(rf"{REPO}\working\tobc_generalZ_ops_stage3.npy", OPS)

# ---------------- (B) CPOBC completion probe, stages <= 3 -------------------
# operators: completion form with PER-PARENT independent u_c (16-dim coords)
# and free alphas.  CPOBC equations per family cross pair by precursor size:
#   |P| > |P'|:  A_n A'_m = A_m A'_n
#   |P| < |P'|:  A'_n A_m = A'_m A_n
#   |P| = |P'|:  both
from scipy.optimize import least_squares

cpairs = []
for f in fam3.values():
    for A in f:
        for B in f:
            if A["stage"] <= B["stage"]:
                continue
            szP = bin(A["S1"]).count("1"); szPp = bin(A["S2"]).count("1")
            which = "both" if szP == szPp else ("first" if szP > szPp else "second")
            cpairs.append((A, B, which))
print(f"\n(B) CPOBC completion probe: {len(cpairs)} constrained pairs (stages<=3)")

PARIDX = {pm: i for i, pm in enumerate(parents3)}
NPAR3 = len(parents3)
NT3 = len(TL)

def unpack(z):
    U = z[:NPAR3 * D4].reshape(NPAR3, D4)
    AL = z[NPAR3 * D4:]
    return U, AL

def ops_of(U, AL):
    out = []
    for t in TL:
        pi = PARIDX[(t["stage"], t["parent"])]
        p = M4[(t["stage"], t["parent"])]; x = M4[(t["stage"] + 1, t["child"])]
        u = U[pi]
        du = u @ p
        u = u / du if abs(du) > 1e-9 else u * 1e9
        out.append(np.outer(x, u) + AL[t["tid"]] * (np.eye(D4) - np.outer(p, u)))
    return out

def cpobc_resid(z):
    U, AL = unpack(z)
    OPSc = ops_of(U, AL)
    res = []
    for (A, B, which) in cpairs:
        if which in ("first", "both"):
            R = OPSc[A["t1"]] @ OPSc[B["t2"]] - OPSc[B["t1"]] @ OPSc[A["t2"]]
            res.append(R.ravel())
        if which in ("second", "both"):
            R = OPSc[A["t2"]] @ OPSc[B["t1"]] - OPSc[B["t2"]] @ OPSc[A["t1"]]
            res.append(R.ravel())
    # MSR per parent
    for (pn, pm) in parents3:
        S = sum(t["mult"] * OPSc[t["tid"]] for t in TL if (t["stage"], t["parent"]) == (pn, pm))
        res.append(10.0 * (S - np.eye(D4)).ravel())
    return np.concatenate(res)

best = None
for seed in range(6):
    rngs = np.random.default_rng(seed + 100)
    z0 = np.concatenate([rngs.standard_normal(NPAR3 * D4),
                         np.full(NT3, 1.0 / 5) + 0.2 * rngs.standard_normal(NT3)])
    r = least_squares(cpobc_resid, z0, method="lm", max_nfev=40000)
    c = float(np.sum(r.fun ** 2))
    print(f"    start {seed}: CPOBC residual = {c:.6e}")
    if best is None or c < best[0]:
        best = (c, r.x.copy())
print(f"    BEST CPOBC residual (stages<=3): {best[0]:.6e}")
np.save(rf"{REPO}\working\cpobc_probe_best_z.npy", best[1])
if best[0] < 1e-16:
    U, AL = unpack(best[1])
    OPSc = ops_of(U, AL)
    ncm = max(np.abs(OPSc[i] @ OPSc[j] - OPSc[j] @ OPSc[i]).max()
              for i in range(NT3) for j in range(i))
    sing = [t["tid"] for t in TL if abs(np.linalg.det(OPSc[t["tid"]])) < 1e-8]
    print(f"    CPOBC ALIVE: max commutator {ncm:.3e}; singular ops: {len(sing)}/{NT3}")

print(f"\n(total {time.time()-t0:.1f} s)")
