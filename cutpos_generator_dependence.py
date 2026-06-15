"""
Claim: the word metric of Z6 with generating set {+-1, 3} (circulant C6(1,3))
is NOT of negative type, so e^{-beta f} fails positive-definiteness at some
coupling -- while the standard generators {+-1} pass for every Z_n.
"""
import math
from z4core import dual_real as dual, word_metric, Checks

chk = Checks("cutpos_generator_dependence: positivity depends on the generating set")

n = 6
f = [0,1,2,1,2,1]   # word metric of C6(1,3): d(3)=1 (generator), d(2)=d(4)=2

print("=== verify f is a genuine invariant metric (symmetry + subadditivity) ===")
sym = all(f[h] == f[(n-h)%n] for h in range(n))
sub = all(f[(h+g)%n] <= f[h]+f[g] for h in range(n) for g in range(n))
pos = all(f[h] > 0 for h in range(1,n))
print(f"  symmetric: {sym}, subadditive: {sub}, positive off 0: {pos}")
chk.is_true("C6(1,3) f is a genuine invariant metric", sym and sub and pos)

print("\n=== negative-type criterion: f_hat(k) <= 0 for k != 0 ===")
fhat = [sum(f[h]*math.cos(2*math.pi*k*h/n) for h in range(n)) for k in range(n)]
print("  f_hat =", [f"{v:+.3f}" for v in fhat], " <- f_hat(3) > 0: NOT negative type")
chk.greater("f_hat(3) > 0 (not negative type)", fhat[3], 0.0, detail=f"f_hat(3)={fhat[3]:+.3f}")

print("\n=== consequence: dual coefficient of e^(-beta f) goes negative ===")
worst, argb = 0.0, None
for i in range(1, 400):
    beta = i*0.01
    m = min(dual(f, beta, n))
    if m < worst: worst, argb = m, beta
print(f"  min dual coefficient = {worst:.5f} at beta = {argb}  (POSITIVITY FAILS)")
chk.less("min dual coeff of e^{-beta f} < 0 (positivity fails)", worst, 0.0, detail=f"{worst:.5f} @ beta={argb}")

print("\n=== control: standard generators {+-1} on Z5..Z8 stay positive ===")
ctrl_min = 1e9
for m_ in range(5, 9):
    d = word_metric(m_)
    mn = min(min(dual(d, b/100, m_)) for b in range(5, 800, 5))
    ctrl_min = min(ctrl_min, mn)
    print(f"  Z_{m_} cycle word metric: min dual coeff over beta = {mn:+.2e}")
chk.greater("control: {+-1} generators stay positive (Z5..Z8)", ctrl_min, 0.0, detail=f"min={ctrl_min:+.2e}")

chk.finish()
