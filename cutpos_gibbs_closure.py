"""
Premise upgrade test: is the Gibbs family {e^{-beta d}} closed under
convolution (= sewing out an intermediate edge between two faces)?
Closure <=> the family is a convolution semigroup <=> heat-kernel family.
Test A: direction-constancy of v_beta(k) = log w(k)-log w(0) across beta.
Test B (constructive): convolve two Z4 Gibbs weights, fit back to family.
"""
import math, numpy as np
from z4core import dual_real, word_metric, Checks

def what(d, beta, n):
    return np.array(dual_real(d, beta, n))

chk = Checks("cutpos_gibbs_closure: Gibbs family closed under sewing iff n <= 4")

print("=== Test A: closure under convolution (direction constancy), word metrics ===")
resA = {}
for n in range(2, 9):
    d = word_metric(n)
    V = []
    for beta in [0.4, 1.0, 1.7, 2.6]:
        w = what(d, beta, n)
        V.append(np.log(w[1:]) - np.log(w[0]))
    V = np.array(V)
    # rank-1 test: all rows parallel?
    sv = np.linalg.svd(V, compute_uv=False)
    res = sv[1]/sv[0] if len(sv) > 1 else 0.0
    resA[n] = res
    print(f"  Z_{n}: rank-1 residual = {res:.3e}  "
          f"{'CLOSED under sewing-convolution' if res < 1e-12 else 'not closed'}")
chk.less("Z2-4 closed under sewing (rank-1 residual ~0)",
         max(resA[n] for n in (2, 3, 4)), 1e-12, detail=f"max={max(resA[n] for n in (2,3,4)):.1e}")
chk.greater("Z5-8 NOT closed (residual sizeable)",
            min(resA[n] for n in (5, 6, 7, 8)), 1e-3, detail=f"min={min(resA[n] for n in (5,6,7,8)):.2e}")

print("\n=== Test B: constructive check on Z4 vs Z5 ===")
devB = {}
for n in [4, 5]:
    d = word_metric(n)
    w1 = np.array([math.exp(-1.0*d[h]) for h in range(n)])
    w2 = np.array([math.exp(-1.5*d[h]) for h in range(n)])
    conv = np.array([sum(w1[g]*w2[(h-g) % n] for g in range(n)) for h in range(n)])
    conv = conv/conv[0]
    best = min(np.max(np.abs(conv - np.array([math.exp(-b*d[h]) for h in range(n)])))
               for b in np.linspace(0.01, 6, 12000))
    devB[n] = best
    print(f"  Z_{n}: w_1.0 * w_1.5 vs best e^(-beta3 d): max deviation = {best:.2e}")
chk.less("Z4 convolution stays in the Gibbs family", devB[4], 1e-3, detail=f"{devB[4]:.2e}")
chk.greater("Z5 convolution leaves the family", devB[5], 1e-3, detail=f"{devB[5]:.2e}")

chk.finish()
