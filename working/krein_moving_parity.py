"""
krein_moving_parity.py -- dynamic Hilbertization and the Krein growth
trichotomy.

Motivation
----------
Bateman--Turok (arXiv:2607.00096) obtain positive physical probabilities in
an indefinite state space from a hidden ghost parity.  The stationary CST
consistency equation

    T^H G T = lambda G

is exactly a scaled Krein-isometry equation when G is nondegenerate and
indefinite.  The earlier probe ``krein_jordan_consistency.py`` showed that
indefinite G re-admits Jordan partners excluded by PSD kernels, but that a
*fixed* conserved fundamental symmetry cannot coexist with a Jordan block.

This script tests the more faithful Bateman--Turok possibility: the ghost
parity is allowed to move with the dynamics.  The central identity is

    kappa_{n+1} V_n = V_n kappa_n,
    H_n := G_n kappa_n > 0

and, when V_n^H G_{n+1} V_n = G_n,

    V_n^H H_{n+1} V_n = H_n.

Thus every Krein-isometric cocycle with a compatible family of fundamental
symmetries canonically produces a PSD coherent family: ``dynamic
Hilbertization''.  Stage-dependent ghost parity is precisely a compatible
non-stationary symmetry, not an escape from the non-stationary consistency
equation.

The checks establish:

  A. Dynamic Hilbertization for the canonical elliptic, parabolic (Jordan),
     and hyperbolic (reciprocal-pair) elements of U(1,1).
  B. A sharp conditioning trichotomy for the induced positive metrics H_n:
       elliptic   -- bounded (constant in the representatives used here),
       parabolic  -- kappa(H_n) ~ n^4,
       hyperbolic -- kappa(H_n) = r^(4n).
     This is the finite-dimensional growth diagnostic hidden by the bare
     indefinite equation: the new Krein modes cost loss of uniform metric
     equivalence.
  C. The transported ghost-even process algebra is closed under sums,
     products, and the Krein adjoint; its generalized Born quadratic form is
     positive and stage invariant.
  D. After tensoring the ghost doublet with a qubit, that positive transported
     algebra is genuinely noncommutative (M_2 direct-sum M_2), even for the
     defective Jordan dynamics.
  E. On the physical ghost-even algebra the Krein probability is exactly the
     Hilbert--Schmidt norm for H_n.  Operationally, the positive sector is a
     non-stationary Hilbert theory; the genuinely new datum is the conditioning
     class (bounded / polynomial / exponential), not negative norm itself.

All tests are finite-dimensional identities or scale-free residuals.  Numpy
only.  Exit code 0 iff all checks pass.
"""

import sys
import numpy as np


RNG = np.random.default_rng(20260815)
FAILS = []


def check(tag, ok, detail=""):
    print("%s %-70s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


def err(a, b):
    return float(np.max(np.abs(a - b)))


def krein_adjoint(G, A):
    return np.linalg.solve(G, A.conj().T @ G)


def hilbert_adjoint(H, A):
    return np.linalg.solve(H, A.conj().T @ H)


def krein_prob(G, A):
    return np.trace(krein_adjoint(G, A) @ A)


def hilbert_hs(H, A):
    return np.trace(hilbert_adjoint(H, A) @ A)


def transported_data(V, G, kappa0, n):
    """Return V^n, transported kappa_n, and H_n = G kappa_n."""
    Vn = np.linalg.matrix_power(V, n)
    Vinv = np.linalg.inv(Vn)
    kappa = Vn @ kappa0 @ Vinv
    H = G @ kappa
    return Vn, kappa, H


def ghost_even(kappa, A):
    return 0.5 * (A + kappa @ A @ kappa)


I2 = np.eye(2, dtype=complex)
SIGMA_X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
SIGMA_Z = np.diag([1.0, -1.0]).astype(complex)


# Canonical U(1,1) representatives.  Each has G^2 = 1, so kappa_0 = G and
# H_0 = G kappa_0 = 1.
theta1, theta2 = 0.37, -0.81
V_ELL = np.diag([np.exp(1j * theta1), np.exp(1j * theta2)])
G_ELL = SIGMA_Z.copy()

# V_PAR is a nontrivial Jordan block and is G_PAR-unitary exactly because the
# shear is purely imaginary: V^H sigma_x V = sigma_x.
V_PAR = np.array([[1.0, 1.0j], [0.0, 1.0]], dtype=complex)
G_PAR = SIGMA_X.copy()

r = 1.17
V_HYP = np.diag([r, 1.0 / r]).astype(complex)
G_HYP = SIGMA_X.copy()

CASES = {
    "elliptic": (V_ELL, G_ELL),
    "parabolic": (V_PAR, G_PAR),
    "hyperbolic": (V_HYP, G_HYP),
}


# ------------------------------------------------------------------------- A
# Dynamic Hilbertization and compatible moving parity.

for name, (V, G) in CASES.items():
    check("A0 %-10s Krein isometry V^H G V = G" % name,
          err(V.conj().T @ G @ V, G) < 2e-13)
    prev_kappa = G.copy()
    for n in (0, 1, 3, 8):
        _, kappa, H = transported_data(V, G, G, n)
        eig = np.linalg.eigvalsh(H)
        check("A1 %-10s n=%d: kappa^2=1 and G kappa positive" % (name, n),
              err(kappa @ kappa, I2) < 2e-10
              and err(H, H.conj().T) < 2e-10
              and np.min(eig) > 0.0,
              "eig(H)=%s" % np.array2string(eig, precision=3))
        if n > 0:
            # Direct compatibility from the closed form kappa_n = V^n kappa_0 V^-n.
            _, km1, Hm1 = transported_data(V, G, G, n - 1)
            check("A2 %-10s n=%d: kappa_n V = V kappa_(n-1)" % (name, n),
                  err(kappa @ V, V @ km1) < 2e-10)
            check("A3 %-10s n=%d: V^H H_n V = H_(n-1) (PSD coherence)" %
                  (name, n), err(V.conj().T @ H @ V, Hm1) < 2e-10)
        prev_kappa = kappa


# ------------------------------------------------------------------------- B
# Conditioning trichotomy.

ell_conds = []
for n in range(0, 17):
    _, _, H = transported_data(V_ELL, G_ELL, G_ELL, n)
    ell_conds.append(np.linalg.cond(H))
check("B1 elliptic metrics stay bounded (representative has cond(H_n)=1)",
      max(abs(c - 1.0) for c in ell_conds) < 2e-12,
      "max %.3e" % max(ell_conds))

ns = np.array([16, 24, 36, 54, 81, 121], dtype=int)
par_conds = []
for n in ns:
    _, _, H = transported_data(V_PAR, G_PAR, G_PAR, int(n))
    par_conds.append(np.linalg.cond(H))
par_conds = np.array(par_conds)
par_slope = np.polyfit(np.log(ns.astype(float)), np.log(par_conds), 1)[0]
check("B2 parabolic/Jordan metrics have polynomial cond(H_n) ~ n^4",
      abs(par_slope - 4.0) < 0.035,
      "log-log slope %.6f" % par_slope)

hyp_ns = np.arange(0, 13)
hyp_conds = []
for n in hyp_ns:
    _, _, H = transported_data(V_HYP, G_HYP, G_HYP, int(n))
    hyp_conds.append(np.linalg.cond(H))
hyp_conds = np.array(hyp_conds)
hyp_exact = r ** (4.0 * hyp_ns)
check("B3 hyperbolic reciprocal pair has exact cond(H_n)=r^(4n)",
      np.max(np.abs(hyp_conds / hyp_exact - 1.0)) < 2e-12,
      "cond(H_12)=%.3e" % hyp_conds[-1])

check("B4 genuinely new Krein modes lose uniform metric equivalence",
      par_conds[-1] > 1e8 and hyp_conds[-1] > 1e3,
      "par %.3e, hyp %.3e" % (par_conds[-1], hyp_conds[-1]))


# ------------------------------------------------------------------------- C
# Closure, positivity, and probability conservation for transported process
# algebras in the 2-dimensional ghost doublet.

for name in ("parabolic", "hyperbolic"):
    V, G = CASES[name]
    Araw = RNG.normal(size=(2, 2)) + 1j * RNG.normal(size=(2, 2))
    Braw = RNG.normal(size=(2, 2)) + 1j * RNG.normal(size=(2, 2))
    A0 = ghost_even(G, Araw)
    B0 = ghost_even(G, Braw)
    p0 = krein_prob(G, A0)
    check("C0 %-10s initial ghost-even probability positive" % name,
          abs(p0.imag) < 1e-10 and p0.real >= -1e-10,
          "Prob %.6f" % p0.real)
    for n in (1, 4, 11):
        Vn, kappa, H = transported_data(V, G, G, n)
        Vinv = np.linalg.inv(Vn)
        A = Vn @ A0 @ Vinv
        B = Vn @ B0 @ Vinv
        Asharp = krein_adjoint(G, A)
        check("C1 %-10s n=%d transported operators remain ghost-even" %
              (name, n), err(A, kappa @ A @ kappa) < 5e-9)
        check("C2 %-10s n=%d algebra closed under product and Krein adjoint" %
              (name, n),
              err(A @ B, kappa @ (A @ B) @ kappa) < 5e-8
              and err(Asharp, kappa @ Asharp @ kappa) < 5e-8)
        p = krein_prob(G, A)
        check("C3 %-10s n=%d generalized Born quadratic is invariant/positive" %
              (name, n), abs(p - p0) < 2e-7 and p.real >= -1e-9,
              "Prob %.6f" % p.real)
        check("C4 %-10s n=%d Krein probability = H_n Hilbert--Schmidt norm" %
              (name, n), abs(p - hilbert_hs(H, A)) < 2e-7)


# ------------------------------------------------------------------------- D
# A genuinely noncommutative positive physical algebra: tensor the parabolic
# ghost doublet with a qubit.  The kappa-even algebra is M_2 direct-sum M_2.

Iq = np.eye(2, dtype=complex)
V4 = np.kron(V_PAR, Iq)
G4 = np.kron(G_PAR, Iq)
kappa4_0 = G4.copy()
I4 = np.eye(4, dtype=complex)


def transported_data4(n):
    Vn = np.linalg.matrix_power(V4, n)
    kn = Vn @ kappa4_0 @ np.linalg.inv(Vn)
    Hn = G4 @ kn
    return Vn, kn, Hn


A0s, B0s = None, None
for _ in range(100):
    Araw = RNG.normal(size=(4, 4)) + 1j * RNG.normal(size=(4, 4))
    Braw = RNG.normal(size=(4, 4)) + 1j * RNG.normal(size=(4, 4))
    A0s = ghost_even(kappa4_0, Araw)
    B0s = ghost_even(kappa4_0, Braw)
    if np.linalg.norm(A0s @ B0s - B0s @ A0s) > 1e-2:
        break

check("D1 ghost-even algebra on ghost doublet x qubit is noncommutative",
      np.linalg.norm(A0s @ B0s - B0s @ A0s) > 1e-2,
      "commutator norm %.3f" % np.linalg.norm(A0s @ B0s - B0s @ A0s))

worst = np.inf
max_res = 0.0
for n in (0, 1, 3, 8, 20):
    Vn, kn, Hn = transported_data4(n)
    max_res = max(max_res, err(kn @ kn, I4),
                  err(V4.conj().T @ transported_data4(n + 1)[2] @ V4, Hn))
    for _ in range(80):
        Xraw = RNG.normal(size=(4, 4)) + 1j * RNG.normal(size=(4, 4))
        X0 = ghost_even(kappa4_0, Xraw)
        X = Vn @ X0 @ np.linalg.inv(Vn)
        p = krein_prob(G4, X)
        worst = min(worst, p.real)
        max_res = max(max_res, abs(p.imag), err(X, kn @ X @ kn),
                      abs(p - hilbert_hs(Hn, X)))

check("D2 moving-parity qubit algebra stays closed and Born-positive",
      worst > -1e-8 and max_res < 2e-4,
      "min Prob %.3e, max residual %.3e" % (worst, max_res))

Vn, kn, Hn = transported_data4(7)
A7 = Vn @ A0s @ np.linalg.inv(Vn)
B7 = Vn @ B0s @ np.linalg.inv(Vn)
check("D3 noncommutativity survives Jordan transport",
      np.linalg.norm(A7 @ B7 - B7 @ A7) > 1e-2,
      "commutator norm %.3f" % np.linalg.norm(A7 @ B7 - B7 @ A7))

# The two parity projections are a normalized exhaustive alternative after
# division by the total operator-space trace.  They remain Krein-self-adjoint,
# orthogonal, and complete at every stage.
proj_res = 0.0
proj_probs = []
for n in (0, 2, 9):
    _, kn, _ = transported_data4(n)
    Pp, Pm = 0.5 * (I4 + kn), 0.5 * (I4 - kn)
    for P in (Pp, Pm):
        proj_res = max(proj_res, err(P @ P, P),
                       err(krein_adjoint(G4, P), P))
        proj_probs.append(krein_prob(G4, P).real / 4.0)
    proj_res = max(proj_res, err(Pp + Pm, I4), err(Pp @ Pm, np.zeros((4, 4))))
check("D4 transported parity projections form a positive exhaustive event pair",
      proj_res < 2e-8 and max(abs(p - 0.5) for p in proj_probs) < 2e-8,
      "probabilities %s" % np.round(proj_probs, 6))


# ------------------------------------------------------------------------- E
# Static-versus-moving guardrail.  Parabolic and hyperbolic representatives
# have no positive metric invariant under the *same* V, while their moving
# H_n solve the non-stationary PSD equation exactly.  Numerically solve the
# invariant Hermitian equation and inspect its cone.


def herm_basis_2():
    return [
        np.array([[1, 0], [0, 0]], dtype=complex),
        np.array([[0, 0], [0, 1]], dtype=complex),
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, 1j], [-1j, 0]], dtype=complex),
    ]


def invariant_hermitian_basis(V, tol=1e-10):
    Bs = herm_basis_2()
    L = np.zeros((8, 4))
    for j, B in enumerate(Bs):
        C = V.conj().T @ B @ V - B
        L[:, j] = np.concatenate([C.real.ravel(), C.imag.ravel()])
    _, s, vh = np.linalg.svd(L)
    return [sum(c * B for c, B in zip(v, Bs))
            for v in vh[np.sum(s > tol):]]


for name in ("parabolic", "hyperbolic"):
    V, _ = CASES[name]
    inv = invariant_hermitian_basis(V)
    # Search the complete projective one- or two-dimensional solution space.
    # A positive invariant metric would have positive minimum eigenvalue after
    # trace/Frobenius normalization.  The analytic classification says none.
    best = -np.inf
    if len(inv) == 1:
        candidates = [inv[0], -inv[0]]
    else:
        candidates = []
        for angle in np.linspace(0.0, 2.0 * np.pi, 4001):
            candidates.append(np.cos(angle) * inv[0] + np.sin(angle) * inv[1])
    for H in candidates:
        H = H / max(np.linalg.norm(H), 1e-30)
        best = max(best, np.min(np.linalg.eigvalsh(H)))
    check("E1 %-10s has no fixed positive invariant metric" % name,
          best < 1e-7,
          "best normalized min eigenvalue %.3e" % best)


# ------------------------------------------------------------------------- F
# Basis-change control.  Ordinary condition numbers depend on coordinates,
# but a fixed well-conditioned similarity can change them only by bounded
# factors, so the bounded/polynomial/exponential growth class and its exponent
# must survive.  This rules out the simplest coordinate-artifact explanation.

S = np.array([[1.3 + 0.2j, -0.35 + 0.1j],
              [0.25 - 0.15j, 0.9 - 0.05j]], dtype=complex)
Sinv = np.linalg.inv(S)
SminH = np.linalg.inv(S).conj().T


def conjugated_case(V, G):
    return S @ V @ Sinv, SminH @ G @ Sinv, S @ G @ Sinv


Vp, Gp, kp0 = conjugated_case(V_PAR, G_PAR)
par_basis_conds = []
for n in ns:
    _, _, Hp = transported_data(Vp, Gp, kp0, int(n))
    par_basis_conds.append(np.linalg.cond(Hp))
par_basis_slope = np.polyfit(np.log(ns.astype(float)),
                             np.log(np.array(par_basis_conds)), 1)[0]
check("F1 parabolic n^4 conditioning exponent survives fixed basis change",
      abs(par_basis_slope - 4.0) < 0.05,
      "slope %.6f" % par_basis_slope)

Vh, Gh, kh0 = conjugated_case(V_HYP, G_HYP)
hyp_basis_conds = []
hyp_basis_ns = np.arange(6, 25)
for n in hyp_basis_ns:
    _, _, Hh = transported_data(Vh, Gh, kh0, int(n))
    hyp_basis_conds.append(np.linalg.cond(Hh))
hyp_basis_conds = np.array(hyp_basis_conds)
hyp_basis_rate = np.polyfit(hyp_basis_ns.astype(float),
                            np.log(hyp_basis_conds), 1)[0]
check("F2 hyperbolic exponential conditioning rate survives basis change",
      abs(hyp_basis_rate - 4.0 * np.log(r)) < 0.003,
      "rate %.6f vs %.6f" % (hyp_basis_rate, 4.0 * np.log(r)))


# ------------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)

print("ALL CHECKS PASSED")
print()
print("NOVEL VERDICT")
print("  1. Compatible moving ghost parity dynamically Hilbertizes every")
print("     tested Krein growth sector: H_n = G_n kappa_n is a PSD coherent")
print("     family.  This is exactly the non-stationary CST consistency law.")
print("  2. Krein consistency has an elliptic/parabolic/hyperbolic growth")
print("     trichotomy.  The extra Jordan and reciprocal-pair modes are paid")
print("     for by polynomial and exponential loss of metric conditioning.")
print("  3. A defective Jordan sector can carry a closed, positive, genuinely")
print("     noncommutative process algebra when ghost parity is transported.")
print("     But on that algebra the theory is exactly Hilbertized stage by")
print("     stage; its possible new physics is asymptotic metric singularity,")
print("     not negative probability.")
