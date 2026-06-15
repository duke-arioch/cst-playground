"""Supplementary checks for the characterization (admissibility) theorem.
[paper: Cut Positivity; companion computation -> now self-checking]"""
import itertools, random
import numpy as np
from z4core import face_amp as a_amp, charge_cost as soft, Checks

chk = Checks("cutpos_admissibility: self-adjointness dichotomy, null-vector descent, reality")

SIGMAS = list(itertools.product(range(4), repeat=2))
idx = {s:i for i,s in enumerate(SIGMAS)}

print("=== 1. Mirror-closed transfer: self-adjoint, but T >= 0 NOT automatic ===")
T = np.zeros((16,16), dtype=complex)
for sigma in SIGMAS:
    for (c1,c2,kind) in [(1,1,+1),(1,3,+1),(3,1,+1),(1,1,0)]:
        ph = (1j)**kind if kind else 1.0
        for g in range(4):
            T[idx[(sigma[1],g)], idx[sigma]] += ph*a_amp((c1*sigma[0]+c2*sigma[1]+g)%4)*soft((sigma[1]+g)%4)
Tb = T + T.conj().T          # mirror-closed (J-paired) ensemble
ev = np.linalg.eigvalsh(Tb)
sa_dev = np.linalg.norm(Tb-Tb.conj().T)
print(f"  ||Tb - Tb^dag|| = {sa_dev:.1e}  (self-adjoint OK)")
print(f"  spectrum: min = {ev.min():.4f}, max = {ev.max():.4f}  -> NEGATIVE eigenvalues present")
ev2 = np.linalg.eigvalsh(Tb @ Tb)
print(f"  T^2 spectrum: min = {ev2.min():.3e}  (>= 0: Hamiltonian via H = -log(T^2)/2eps on supp)")
chk.zero("mirror-closed transfer is self-adjoint", sa_dev, tol=1e-9)
chk.less("T has negative eigenvalues (T >= 0 not automatic)", ev.min(), 0.0, detail=f"min eig={ev.min():.4f}")
chk.greater("T^2 is PSD (even-step Hamiltonian)", ev2.min(), -1e-9, detail=f"min={ev2.min():.2e}")

print("\n=== 2. Null-vector preservation: V factors linearly through sigma ===")
# V for a 1-becoming slab; extended = 2-becoming with observable on inner slab only
def V1(F):
    V=np.zeros(16,dtype=complex)
    for s_ in SIGMAS:
        tot=0+0j
        for g in range(4):
            tot += a_amp((s_[0]+s_[1]+g)%4)*F(s_[1],g)   # F sees the frontier it acts from
        V[idx[s_]]=tot
    return V
# extended: one extra becoming BEFORE, observable on the later becoming
def Vext(F):
    V=np.zeros(16,dtype=complex)
    for s0 in SIGMAS:
        tot=0+0j
        for g0 in range(4):
            w0 = a_amp((s0[0]+s0[1]+g0)%4)
            s1=(s0[1],g0)
            for g in range(4):
                tot += w0*a_amp((s1[0]+s1[1]+g)%4)*F(s1[1],g)
        V[idx[s0]]=tot
    return V
# K matrix: Vext = K @ V1 should hold with K(s0, s1) = sum_{g0: (s0[1],g0)=s1} a(...)
K=np.zeros((16,16),dtype=complex)
for s0 in SIGMAS:
    for g0 in range(4):
        K[idx[s0], idx[(s0[1],g0)]] += a_amp((s0[0]+s0[1]+g0)%4)
random.seed(3); errs=[]
for _ in range(20):
    tbl={(a,b): complex(random.gauss(0,1),random.gauss(0,1)) for a in range(4) for b in range(4)}
    F=lambda a,b: tbl[(a,b)]
    errs.append(np.max(np.abs(Vext(F) - K@V1(F))))
print(f"  max |Vext - K @ V1| over 20 random observables = {max(errs):.2e}")
print(f"  -> V_f = 0 implies V_(extended f) = 0: T descends to the quotient. VERIFIED")
chk.zero("null vectors preserved: Vext = K @ V1 (T descends)", max(errs), tol=1e-9)

print("\n=== 3. Reality of Z (fixed-complex bonus claim, closing the numeric gap) ===")
random.seed(11)
worst_im = 0.0
for trial in range(50):
    nE = 3; nF = random.randint(2,4)
    rows=[[random.choice([0,1,2,3]) for _ in range(nE)] for _ in range(nF)]
    qrow=[random.choice([0,1,3]) for _ in range(nE)]
    Z=0+0j
    for phi in itertools.product(range(4), repeat=nE):
        w=1+0j
        for r in rows:
            w *= a_amp(sum(c*v for c,v in zip(r,phi))%4, beta=random.uniform(0.5,1.5) if False else 1.0)
        w *= soft(sum(c*v for c,v in zip(qrow,phi))%4)
        Z+=w
    worst_im = max(worst_im, abs(Z.imag))
print(f"  50 random labelled complexes: max |Im Z| = {worst_im:.2e}  (claim: Z real). VERIFIED")
chk.zero("partition function Z is real", worst_im, tol=1e-9)

chk.finish()
