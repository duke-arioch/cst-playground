"""
Q1: For which Z_n does the Cayley-Gibbs family {e^{-beta d}} coincide EXACTLY
    with the heat-kernel (Villain) family?  Test: log w_hat affine in the
    Laplacian eigenvalues lambda_k (the correct test, finer than lambda prop. to d).
Q2: The invariant-metric cone on Z4: f = (0,a,b,a).  (i) positivity of
    e^{-beta f} across the cone; (ii) where exactly the heat-kernel
    coincidence sits inside the cone.
"""
import math, numpy as np
from z4core import dual_real as dual_coeffs, word_metric, Checks

chk = Checks("cutpos_metric: Cayley = heat-kernel iff n<=4; invariant-metric cone on Z4")

print("=== Q1: heat-kernel-family test for word metric on Z_n ===")
worstQ1 = {}
for n in range(2, 9):
    d = word_metric(n)
    lam = [2-2*math.cos(2*math.pi*k/n) for k in range(n)]
    worst = 0.0
    for beta in [0.3, 1.0, 2.5]:
        w = dual_coeffs(d, beta, n)
        # fit log w(k) = A + B*lam_k on distinct classes; measure residual
        ks = sorted(set(range(n)), key=lambda k: d[min(k,n-k)])
        classes = sorted(set((round(lam[k],10)) for k in range(n)))
        pts = [(lam[k], math.log(w[k])) for k in range(n) if w[k] > 1e-12]
        X = np.array([[1.0, p[0]] for p in pts]); y = np.array([p[1] for p in pts])
        coef, *_ = np.linalg.lstsq(X, y, rcond=None)
        worst = max(worst, float(np.max(np.abs(X@coef - y))))
    worstQ1[n] = worst
    print(f"  Z_{n}: distance classes={len(set(d))}, max affine residual = {worst:.3e}  "
          f"{'HEAT-KERNEL FAMILY' if worst < 1e-10 else 'fails'}")
chk.less("Z2-4 ARE the heat-kernel (Villain) family",
         max(worstQ1[n] for n in (2, 3, 4)), 1e-10, detail=f"max={max(worstQ1[n] for n in (2,3,4)):.1e}")
chk.greater("Z5-8 are NOT the heat-kernel family",
            min(worstQ1[n] for n in (5, 6, 7, 8)), 1e-2, detail=f"min={min(worstQ1[n] for n in (5,6,7,8)):.2e}")

print("\n=== Q1b: cosine (Wilson) action vs word metric ===")
rs_by_n = {}
for n in [4, 5, 6]:
    cosact = [1-math.cos(2*math.pi*h/n) for h in range(n)]
    d = word_metric(n)
    ratio = [cosact[h]/d[h] if d[h] else None for h in range(n)]
    rs = sorted(set(round(r,6) for r in ratio if r))
    rs_by_n[n] = rs
    print(f"  Z_{n}: (1-cos)/d ratios = {rs}  {'(proportional: Wilson == Cayley)' if len(rs)==1 else '(distinct actions)'}")
chk.is_true("Wilson action == Cayley on Z4 (single ratio)", len(rs_by_n[4]) == 1, detail=str(rs_by_n[4]))

print("\n=== Q2: the invariant-metric cone on Z4: f=(0,a,b,a) ===")
print("  positivity across the cone (b<=2a) and violation outside it:")
cone = {}
for (a,b) in [(1,2),(1,1.4142),(1,1.0),(1,0.3),(1,2.0001),(1,2.6)]:
    f=[0,a,b,a]; minc=1e9
    for beta in np.linspace(0.05,8,80):
        minc=min(minc, min(dual_coeffs(f,beta,4)))
    cone[(a,b)] = minc
    tag = "in cone " if b<=2*a else "OUTSIDE "
    print(f"  a={a}, b={b}: {tag} min dual coeff over beta = {minc:+.2e}")
chk.greater("in-cone invariant metrics (b<=2a) sew positively",
            min(v for (a,b),v in cone.items() if b<=2*a), -1e-9,
            detail=f"min={min(v for (a,b),v in cone.items() if b<=2*a):+.2e}")
chk.less("out-of-cone metric (b=2.6) breaks positivity", cone[(1,2.6)], 0.0, detail=f"{cone[(1,2.6)]:+.2e}")
print("  heat-kernel coincidence inside the cone: residual |w1^2 - w0*w2| at beta=1:")
resb = {}
for b in [1.0, 1.5, 1.9, 2.0]:
    f=[0,1,b,1]; w=dual_coeffs(f,1.0,4)
    resb[b] = abs(w[1]**2 - w[0]*w[2])
    print(f"  b={b}: residual = {resb[b]:.3e}" + ("   <- Cayley point" if b==2.0 else ""))
chk.less("Cayley point (b=2) is the heat-kernel coincidence", resb[2.0], 1e-12, detail=f"{resb[2.0]:.1e}")
chk.greater("away from Cayley (b=1) the coincidence fails", resb[1.0], 0.1, detail=f"{resb[1.0]:.2e}")

print("\n=== Q1c: C4 is the 2-cube: word metric on Z4 = Hamming on {0,1}^2 ===")
gray = {0:(0,0),1:(0,1),2:(1,1),3:(1,0)}
ok = all(min((h-g)%4,(g-h)%4) == sum(abs(gray[h][i]-gray[g][i]) for i in range(2))
         for h in range(4) for g in range(4))
print(f"  d_C4(g,h) == d_Hamming(gray(g),gray(h)) for all pairs: {ok}")
chk.is_true("Z4 word metric == Hamming metric on the 2-cube", ok)

chk.finish()
