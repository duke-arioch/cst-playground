"""
End-to-end verification of the sewing/cut-positivity theorem AS STATED:

  A(phi) = prod_alpha p_alpha(L_alpha(phi)),  L_alpha: Z4^E -> Z4 homomorphisms.
  Cut E = E_P | E_Q. J-doubled kernel on the future side:
     K(phi', phi) = conj(B(phi')) B(phi) * prod_{straddling} p_a(L^Q(phi) - L^Q(phi'))
  Claim: K is PSD whenever every straddling p_a is positive-definite on Z4.
  Sharpness: one factor with a negative Fourier coefficient can break it.
"""
import math, random, itertools
import numpy as np
from z4core import fourier, Checks
from z4core import face_amp as _face_amp, charge_cost as _charge_cost

chk = Checks("cutpos_sewing_psd: J-doubled kernel is PSD iff every factor is positive-definite")

# list-valued weight constructors over Z4 (the scalar physics comes from z4core)
def face_amp(beta):
    return [_face_amp(h, beta) for h in range(4)]
def gauss_delta():
    return [1.0,0,0,0]
def charge_cost(gamma):
    return [_charge_cost(h, gamma) for h in range(4)]

EQ = 2  # future edges -> 16 configs
configs = list(itertools.product(range(4), repeat=EQ))

def build_K(straddlers, B):
    N = len(configs)
    K = np.zeros((N,N), dtype=complex)
    for i,fp in enumerate(configs):      # phi'
        for j,f in enumerate(configs):   # phi
            val = np.conj(B(fp))*B(f)
            for (c, p) in straddlers:
                LQ  = sum(ci*vi for ci,vi in zip(c,f)) % 4
                LQp = sum(ci*vi for ci,vi in zip(c,fp)) % 4
                val *= p[(LQ - LQp) % 4]
            K[i,j] = val
    return K

print("=== Random end-to-end trials (PSD claim) ===")
random.seed(7)
worst = 1e9
for trial in range(200):
    nS = random.randint(1,4)
    straddlers = []
    for _ in range(nS):
        c = [random.choice([0,1,2,3]) for _ in range(EQ)]
        if all(v==0 for v in c): c[0]=1
        kind = random.choice(['face','gauss','charge'])
        p = face_amp(10**random.uniform(-1,1)) if kind=='face' else \
            gauss_delta() if kind=='gauss' else charge_cost(10**random.uniform(-1,1))
        straddlers.append((c,p))
    # arbitrary complex internal factor B (diagonal congruence)
    phase = [random.uniform(0,2*math.pi) for _ in range(len(configs))]
    mag   = [random.uniform(0.2,2.0) for _ in range(len(configs))]
    Bvals = {cfg: m*complex(math.cos(t), math.sin(t)) for cfg,(m,t) in zip(configs, zip(mag,phase))}
    K = build_K(straddlers, lambda fp: Bvals[fp])
    herm = np.max(np.abs(K - K.conj().T))
    ev = np.linalg.eigvalsh(K)
    worst = min(worst, ev.min())
    assert herm < 1e-9, f"not Hermitian: {herm}"
print(f"200 random complexes (1-4 straddling factors, mixed face/Gauss/charge, random complex internal B):")
print(f"  min eigenvalue over all trials = {worst:.3e}   (claim: >= 0)")
chk.greater("J-doubled kernel PSD over 200 random complexes", worst, -1e-9, detail=f"min eig={worst:.2e}")

print()
print("=== Sharpness: a non-positive-definite factor breaks it ===")
bad = [0.1, 1.0, 0.1, 1.0]
print("bad p =", bad, " Fourier:", [f"{c.real:+.2f}{c.imag:+.2f}i" for c in fourier(bad)])
K = build_K([([1,0], bad)], lambda fp: 1.0)
ev = np.linalg.eigvalsh(K)
sharp_min = ev.min()
print(f"  doubled kernel min eigenvalue = {sharp_min:.4f}   (negative => positivity FAILS, as predicted)")
chk.less("sharpness: a non-PD factor drives the kernel indefinite", sharp_min, -1.0, detail=f"{sharp_min:.4f}")

print()
print("=== Gauss-projector absorption: delta_0 has Fourier coefficients == 1 ===")
dhat = [c.real for c in fourier(gauss_delta())]
print("  delta_hat =", [f"{c:.0f}" for c in dhat], " (all 1 >= 0: conservation constraints sew positively)")
chk.is_true("Gauss projector delta_0 has all Fourier coeffs = 1", all(abs(c - 1) < 1e-9 for c in dhat))

chk.finish()
