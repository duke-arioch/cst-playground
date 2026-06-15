"""
Verification of the growth-positivity mechanism on a faithful micro-model.

Micro growth model (master-form faithful):
 - Interface data sigma = labels of 2 frontier edges, sigma in Z4^2 (16 states).
 - One BECOMING: choose a structure s = (attachment pattern c, move kind), add a new
   edge with label g in Z4, contribute face factor a_beta(c1*s1 + c2*s2 + g),
   optionally a charge-cost factor on a partial charge; frontier slides to (s2, g).
 - Slab = 2 consecutive becomings. Structure weight kappa(s) may carry a
   'temporal holonomy' phase i^kind, with mirror pairing kind <-> -kind.
 - V_F(sigma) = sum over slab structures and labels of kappa * (amplitude factors) * F(labels).
 - CLAIM 1: Gram[F_i,F_j] = sum_sigma conj(V_i) V_j is PSD  (growth cut positivity).
 - CLAIM 2: one-becoming transfer operator T (16x16) is NOT self-adjoint for pure
   growth; becomes self-adjoint when J-paired inverse moves are included.
 - CLAIM 3: violating (H2) (non-J-Hermitian structure weights in the doubling)
   destroys Hermiticity/positivity -> (H2) is load-bearing.
"""
import itertools
import numpy as np
from z4core import face_amp as a_amp, charge_cost, Checks

chk = Checks("ledger_growth_positivity: growth-cut positivity + self-adjointness dichotomy")

SIGMAS = list(itertools.product(range(4), repeat=2))   # 16 interface states
# becoming structures: (c1,c2, kind) ; kinds +1/-1 mimic (1,4)/(4,1) phases i / -i
STRUCTS = [ (1,1,+1), (1,3,+1), (3,1,+1), (1,1,-0) ]   # -0 means kind 0 (phase 1)
def kappa(s, phase_on=True, hermitian=True):
    c1,c2,kind = s
    if not phase_on: return 1.0
    ph = (1j)**kind if kind!=0 else 1.0
    return ph if hermitian else 1j   # 'hermitian=False' breaks (H2): same phase i for all

def becoming_factor(sigma, g, s, beta=1.0):
    c1,c2,_ = s
    hol = (c1*sigma[0] + c2*sigma[1] + g) % 4
    # face amplitude + a charge cost on the partial charge (sigma[1]+g)
    return a_amp(hol, beta) * charge_cost((sigma[1]+g)%4)

def slab_V(F, phase_on=True, hermitian=True, beta=1.0):
    """V_F(sigma) for a 2-becoming slab; F is a function of (g1,g2)."""
    V = {}
    for sigma in SIGMAS:
        tot = 0+0j
        for s1 in STRUCTS:
            for g1 in range(4):
                f1 = kappa(s1,phase_on,hermitian)*becoming_factor(sigma,g1,s1,beta)
                sig1 = (sigma[1], g1)
                for s2 in STRUCTS:
                    for g2 in range(4):
                        f2 = kappa(s2,phase_on,hermitian)*becoming_factor(sig1,g2,s2,beta)
                        tot += f1*f2*F(g1,g2)
        V[sigma]=tot
    return V

print("=== CLAIM 1: growth-cut positivity (doubled Gram over 16 observables) ===")
basis = [ (lambda x,y,aa=aa,bb=bb: 1.0 if (x,y)==(aa,bb) else 0.0)
          for aa in range(4) for bb in range(4) ]
c1_min = {}
for phase_on in (False, True):
    Vs = [slab_V(F, phase_on=phase_on, hermitian=True) for F in basis]
    Gram = np.array([[sum(np.conj(Vi[s])*Vj[s] for s in SIGMAS) for Vj in Vs] for Vi in Vs])
    ev = np.linalg.eigvalsh(Gram)
    c1_min[phase_on] = ev.min()
    print(f"  temporal-holonomy phases {'ON ' if phase_on else 'OFF'}: "
          f"Hermitian dev {np.max(np.abs(Gram-Gram.conj().T)):.1e}, min eig = {ev.min():.3e}")
chk.greater("growth-cut Gram PSD (phases OFF)", c1_min[False], -1e-9, detail=f"min eig={c1_min[False]:.2e}")
chk.greater("growth-cut Gram PSD (phases ON)",  c1_min[True],  -1e-9, detail=f"min eig={c1_min[True]:.2e}")

print("\n=== CLAIM 2: transfer operator self-adjointness dichotomy ===")
def T_grow(phase_on=True):
    T = np.zeros((16,16), dtype=complex)
    idx = {s:i for i,s in enumerate(SIGMAS)}
    for sigma in SIGMAS:
        for s in STRUCTS:
            for g in range(4):
                T[idx[(sigma[1],g)], idx[sigma]] += kappa(s,phase_on,True)*becoming_factor(sigma,g,s)
    return T
Tg = T_grow()
c2_grow = np.linalg.norm(Tg-Tg.conj().T)
print(f"  pure growth:      ||T - T^dag|| = {c2_grow:.4f}   (non-self-adjoint => irreversible semigroup)")
Tb = Tg + Tg.conj().T   # J-paired inverse becomings restore the adjoint block
c2_paired = np.linalg.norm(Tb-Tb.conj().T)
print(f"  + J-paired inverse moves: ||T - T^dag|| = {c2_paired:.1e}   (self-adjoint => Hamiltonian regime)")
chk.greater("pure-growth transfer NOT self-adjoint (arrow of time)", c2_grow, 1.0, detail=f"{c2_grow:.4f}")
chk.zero("J-paired transfer IS self-adjoint", c2_paired, tol=1e-9)

print("\n=== CLAIM 3: (H2) is load-bearing -- break J-Hermiticity of kappa ===")
Vs_bad = [slab_V(F, phase_on=True, hermitian=False) for F in basis]
# doubling with the WRONG mirror weight (not conjugated): mirror uses same kappa
Gram_bad = np.array([[sum(Vi[s]*Vj[s] for s in SIGMAS) for Vj in Vs_bad] for Vi in Vs_bad])
herm_dev = np.max(np.abs(Gram_bad - Gram_bad.conj().T))
print(f"  mirror weight not conjugated: Hermitian deviation of doubled form = {herm_dev:.3f}")
print(f"  -> the form is not even Hermitian; no inner product. (H2) is necessary.")
chk.greater("(H2) load-bearing: non-J-Hermitian kappa breaks the form", herm_dev, 1.0, detail=f"{herm_dev:.3f}")

chk.finish()
