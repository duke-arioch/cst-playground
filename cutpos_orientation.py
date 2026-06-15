"""
1) Full-amplitude closure on Z4 (opposite-orientation edge sharing = convolution):
   a_b1 * a_b2 proportional to a_b3, INCLUDING the phase i^h (common Witten shift).
2) Z8 with phase i^h: phase exists (4|8) but modulus closure fails -> jaws independent.
3) Same-orientation sharing: sum_e a(A+e)a(B+e) = (a * abar)(A-B), dual = |a_hat|^2 >= 0.
"""
import math, numpy as np
from z4core import face_amp, Checks

def amp(n, beta):
    return np.array([face_amp(h, beta, n) for h in range(n)])

def conv(a, b, n):
    return np.array([sum(a[g]*b[(h-g) % n] for g in range(n)) for h in range(n)])

chk = Checks("cutpos_orientation: phase-included closure on Z4, fails on Z8, positive pairing")

print("=== 1) Z4 full-amplitude closure (phase included) ===")
n = 4
c = conv(amp(n,0.7), amp(n,1.9), n)
beta3 = -2*math.log(abs(c[1]/c[0]))
target = amp(n, beta3)*c[0]/amp(n,beta3)[0]
dev4 = np.max(np.abs(c-target))/abs(c[0])
print(f"  beta3 = {beta3:.6f}, max |conv - c*a_beta3| / |conv(0)| = {dev4:.2e}")
chk.less("Z4 full amplitude (phase included) closes under convolution", dev4, 1e-12, detail=f"{dev4:.2e}")

print("\n=== 2) Z8 with phase i^h: modulus closure fails despite phase existing ===")
n = 8
c = conv(amp(n,0.7), amp(n,1.9), n)
beta3 = -2*math.log(abs(c[1]/c[0]))
target = amp(n, beta3)*c[0]/amp(n,beta3)[0]
dev8 = np.max(np.abs(c-target))/abs(c[0])
print(f"  best-fit deviation = {dev8:.2e}  (jaws are independent)")
chk.greater("Z8 amplitude does NOT close (jaws independent)", dev8, 1e-2, detail=f"{dev8:.2e}")

print("\n=== 3) Z4 same-orientation sharing: positive pairing ===")
n = 4
a = amp(n, 1.1)
s = np.array([sum(a[A % n]*np.conj(a[(A-C) % n]) for A in range(n)) for C in range(n)])  # autocorrelation (a * abar)(C)
ah = np.fft.fft(a)
matched = np.allclose(np.fft.fft(s).real, np.abs(ah)**2)
print(f"  dual of same-orientation composition = {np.round(np.abs(np.fft.fft(s).real),6)}")
print(f"  |a_hat|^2                            = {np.round((np.abs(ah)**2),6)}")
print(f"  match: {matched}  -> manifestly nonnegative dual")
chk.is_true("same-orientation dual == |a_hat|^2 (>= 0)", matched)

chk.finish()
