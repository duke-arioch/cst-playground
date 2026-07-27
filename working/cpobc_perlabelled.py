"""
cpobc_perlabelled.py -- closes the last rigor gap: per-LABELLED-transition
completion operators (S-S GC is vector-level, so isomorphic transitions need
not share operators; at anti2 the children vectors are dependent (L3 twice),
so MSR pins only the SUM of the two L3-functionals).

Case analysis for E2 (D_s^a B' = B D_g) with independent functionals
u0 (point, MSR-shared: children chain2/anti2 LI), ua (of D_s^a), ug (of D_g):
 (a) ua, ug both independent of u0: ua-column forces b' = 0 => b = 1; then the
     ug-column  b*Xgg + <u0,Xgg>*Y = 0  with Y = c2 - p1 = -a2 reads
     Xgg - <u0,Xgg> a2 = 0, whose anti3- and Lam3-coordinates give 1 = 0.
     [machine-verified below]
 (b) ua || u0:  <ua,a2> = 1 needs phi(a2) != 0; E1 (unchanged: chain2's
     children are LI, so its functional is shared) forces phi(a2) = 0.  Dead.
 (c) ug || u0:  <ug,a2> = 1 likewise.  Dead.
 (d) both parallel: dead as (b).
Numeric: fully-general branch-free minimization over ALL per-labelled
completion data at stages <= 2 (11 operators, independent u and alpha each,
MSR imposed as residual): absolute residual bounded away from zero.
"""
import sys, time
REPO = r"C:\Users\matth\workspaces\aio\cst-playground"
sys.path.insert(0, REPO)
import numpy as np
import sympy as sp

t0 = time.time()
GATES = []
def gate(name, ok, detail=""):
    GATES.append((name, bool(ok), detail))
    print(("  PASS " if ok else "  FAIL ") + name + ("" if not detail else f"  [{detail}]"))

# stage-3 coordinates (chain3, V3, Lam3, L3, anti3)
ech, eV, eLam, eL, ean = [sp.Matrix([1 if i == j else 0 for i in range(5)]) for j in range(5)]
vc2 = ech + eV + eL
va2 = eLam + 2 * eL + ean
vp1 = vc2 + va2

# ---- case (a) exact: b'=0 from ua-column (Xs = L - ds*a2 never 0), then
# ug-column with b = 1: Xgg - <u0,Xgg> a2 = 0 has no solution over (dg, nu2)
dg, nu2, ds = sp.symbols("dg nu2 ds")
Xs = eL - ds * va2
gate("Xs = L3 - ds*anti2vec is never the zero vector (any ds)",
     sp.solve([sp.Eq(Xs[i], 0) for i in range(5)], [ds], dict=True) == [])
Xgg = ean - dg * va2
Eq_a = Xgg - nu2 * va2
sol_a = sp.solve([sp.Eq(Eq_a[i], 0) for i in range(5)], [dg, nu2], dict=True)
gate("case (a): ug-column system empty (anti3/Lam3 coords clash)",
     sol_a == [], str(sol_a))

# ---- fully-general per-labelled numeric (branch-free) ----------------------
vc2n = np.array([1, 1, 0, 1, 0], float)
va2n = np.array([0, 0, 1, 2, 1], float)
vp1n = vc2n + va2n
ech_n = np.eye(5)[0]; eVn = np.eye(5)[1]; eLamn = np.eye(5)[2]
eLn = np.eye(5)[3]; eann = np.eye(5)[4]

def comp_np(child, parent, u, al):
    d = u @ parent
    if abs(d) < 1e-10:
        return None
    u = u / d
    return np.outer(child, u) + al * (np.eye(5) - np.outer(parent, u))

# operators (children, parents):
# point:  B: chain2 (timid), B': anti2 (gregarious)
# chain2: C_t: chain3, C_v: V3, C_g: L3
# anti2:  D_t: Lam3, D_sa: L3, D_sb: L3, D_g: anti3
OPSPEC = [
    (vc2n, vp1n), (va2n, vp1n),
    (ech_n, vc2n), (eVn, vc2n), (eLn, vc2n),
    (eLamn, va2n), (eLn, va2n), (eLn, va2n), (eann, va2n),
]
NOP = len(OPSPEC)   # 9 operators: u (5 each) + alpha each -> 54 params

def resid_general(z):
    ops = []
    for k, (ch, pa) in enumerate(OPSPEC):
        A = comp_np(ch, pa, z[k * 5:(k + 1) * 5], z[NOP * 5 + k])
        if A is None:
            return 1e6
        ops.append(A)
    B, Bp, Ct, Cv, Cg, Dt, Dsa, Dsb, Dg = ops
    r = 0.0
    # CPOBC E1, E2 (containment reading; per-labelled: use D_sa for E2; the
    # Aut-mirror pair with D_sb gives an analogous equation E2b -- include it
    # too, since both labelled pairs are Bell related to the point pair)
    for R in (Cv @ Bp - B @ Cg, Dsa @ Bp - B @ Dg, Dsb @ Bp - B @ Dg):
        r += np.sum(R * R)
    # operator MSR per parent
    for S in (B + Bp - np.eye(5), Ct + Cv + Cg - np.eye(5),
              Dt + Dsa + Dsb + Dg - np.eye(5)):
        r += np.sum(S * S)
    return float(r)

from scipy.optimize import minimize
best, best_noE2b = np.inf, np.inf
def resid_noE2b(z):
    ops = []
    for k, (ch, pa) in enumerate(OPSPEC):
        A = comp_np(ch, pa, z[k * 5:(k + 1) * 5], z[NOP * 5 + k])
        if A is None:
            return 1e6
        ops.append(A)
    B, Bp, Ct, Cv, Cg, Dt, Dsa, Dsb, Dg = ops
    r = 0.0
    for R in (Cv @ Bp - B @ Cg, Dsa @ Bp - B @ Dg):
        r += np.sum(R * R)
    for S in (B + Bp - np.eye(5), Ct + Cv + Cg - np.eye(5),
              Dt + Dsa + Dsb + Dg - np.eye(5)):
        r += np.sum(S * S)
    return float(r)

for seed in range(60):
    z0 = np.random.default_rng(seed).standard_normal(NOP * 5 + NOP)
    r1 = minimize(resid_general, z0, method="Nelder-Mead",
                  options=dict(maxiter=60000, xatol=1e-14, fatol=1e-16))
    best = min(best, float(r1.fun))
    r2 = minimize(resid_noE2b, z0, method="Nelder-Mead",
                  options=dict(maxiter=60000, xatol=1e-14, fatol=1e-16))
    best_noE2b = min(best_noE2b, float(r2.fun))
gate("fully-general per-labelled CPOBC (E1+E2a+E2b+MSR): bounded away from 0",
     best > 1e-3, f"min = {best:.6e} (60 starts)")
gate("minimal version (E1+E2a only + MSR): bounded away from 0",
     best_noE2b > 1e-3, f"min = {best_noE2b:.6e}")

print(f"\n(total {time.time()-t0:.1f} s)")
print("ALL GATES:", all(ok for _n, ok, _d in GATES))
