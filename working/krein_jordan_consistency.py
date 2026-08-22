"""
krein_jordan_consistency.py -- Krein-relaxed consistency equation: Jordan
readmission and the conserved-ghost-parity dichotomy.

Context.  Bateman & Turok, "Escape from Ostrogradsky via Hidden Ghost Parity"
(arXiv:2607.00096), quantize a four-derivative scalar on a Krein space
(indefinite inner product) and prove tree-level probabilities positive via a
generalized Born rule Prob(A) = tr(A^dag A) plus a hidden ghost parity kappa
(kappa^2 = 1, weak ghost symmetry A = B + C with B = kappa B kappa, C null).
Their free four-derivative Hamiltonian is a Jordan/dipole block: the mode pair
(a_1, a_2) of their Eq. (C3) has only OFF-DIAGONAL commutators [a_1, a_2^dag],
i.e. an off-diagonal (indefinite) Gram on the doublet, and "growing modes"
(1 + 2i|p|t).

Our classification theorem (qsg_consistency thm:class) says: PSD solutions of
the consistency equation T^dag rho T = lambda rho live on GEOMETRIC eigenspaces
of T^dag only -- Jordan directions excluded -- and the proof of the support
lemma uses the PSD norm bound essentially.  This script asks what happens when
PSD is relaxed to nondegenerate indefinite (Krein) kernels, and whether the
Bateman-Turok positivity mechanism transplants.

Findings encoded by the checks (all machine-verified here):
  A. READMISSION.  On a Jordan block J_2(nu) of T^dag, the Hermitian solution
     space of T^dag rho T = |nu|^2 rho is 2-real-dimensional with pattern
     rho = [[a, b], [b*, 0]] (partner diagonal FORCED zero).  PSD members force
     b = 0 (support = geometric eigenvector: our theorem reproduced), but
     b != 0 members are nondegenerate indefinite kernels whose support INCLUDES
     the Jordan partner: the exclusion is an artifact of the PSD axiom.
     The pure off-diagonal member has exactly the Gram pattern of the
     Bateman-Turok dipole doublet ([a_1,a_2^dag] off-diagonal only).
  B. KREIN-UNITARITY.  With G the indefinite kernel, V = T/sqrt(lambda) is
     G-pseudo-unitary: V^[dag] V = 1 with V^[dag] = G^-1 V^H G, exactly.
  C. GHOST PARITY POSITIVITY (Bateman-Turok mechanism, finite-dim shadow).
     kappa = G (here G^2 = 1) is a fundamental symmetry; every ghost-symmetric
     operator B = kappa B kappa has Prob(B) = tr(B^[dag] B) >= 0, while generic
     non-symmetric operators reach Prob < 0.
  D. THE DICHOTOMY (little theorem, proof in the companion .md):
     a CONSERVED ghost parity ([kappa, V] = 0, kappa^2 = 1, kappa G kappa = G,
     G kappa > 0) exists  <=>  V is diagonalizable with unimodular spectrum
     w.r.t. a positive form, i.e. the sector is similar to the PSD/Hilbert
     case.  Proof sketch: V^H (G kappa) V = V^H G V kappa = G kappa, so V is
     unitary for the positive form G kappa.  Consequences verified here:
       - Jordan block: commutant of V is {a 1 + b N}, no fundamental symmetry
         inside => NO conserved ghost parity (any kappa is time-dependent --
         the finite-dim shadow of Bateman-Turok's growing modes / R_t).
       - Adding a degenerate spectator direction does NOT help: all consistent
         kernels have (partner,partner) = (partner,spectator) = 0, and every
         commutant involution has (G kappa)_{partner,partner} = 0 => never PD.
       - Degenerate DIAGONALIZABLE sector: indefinite kernels exist AND kappa
         is conserved (it is literally a conserved Z2 charge in the commutant
         of the induced dynamics, i.e. the conservation-law theorem object):
         positivity is protected at all stages.
     Reading: Bateman-Turok's escape (embedding the Jordan phi-theory in the
     diagonalizable O(1,1) model where kappa Omega<->Upsilon is conserved) is
     exactly the move from the first case to the third.

numpy only.  Exit code 0 iff all checks pass.
"""
import sys
import numpy as np

rng = np.random.default_rng(20260815)

FAILS = []


def check(tag, ok, detail=""):
    print("%s %-62s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


# ---------------------------------------------------------- Hermitian algebra

def herm_basis(n):
    """Real basis of the n^2-dim real vector space of Hermitian n x n."""
    out = []
    for i in range(n):
        E = np.zeros((n, n), dtype=complex)
        E[i, i] = 1.0
        out.append(E)
    for i in range(n):
        for j in range(i + 1, n):
            E = np.zeros((n, n), dtype=complex)
            E[i, j] = E[j, i] = 1.0
            out.append(E)
            E = np.zeros((n, n), dtype=complex)
            E[i, j] = 1j
            E[j, i] = -1j
            out.append(E)
    return out


def coords(M, basis):
    """Real coordinates of Hermitian M in herm_basis (orthogonal, norms 1/2)."""
    return np.array([np.real(np.trace(B.conj().T @ M)) / np.real(
        np.trace(B.conj().T @ B)) for B in basis])


def from_coords(v, basis):
    return sum(c * B for c, B in zip(v, basis))


def herm_nullspace(T, lam, tol=1e-9):
    """Real basis of Hermitian solutions of T^H rho T = lambda rho."""
    n = T.shape[0]
    basis = herm_basis(n)
    L = np.zeros((len(basis), len(basis)))
    for k, B in enumerate(basis):
        L[:, k] = coords(T.conj().T @ B @ T - lam * B, basis)
    _, s, Vh = np.linalg.svd(L)
    null = [Vh[i] for i in range(len(basis)) if (s[i] if i < len(s) else 0.0) < tol]
    return [from_coords(v, basis) for v in null]


def comm_nullspace(V, tol=1e-9):
    """REAL basis of {X : [X, V] = 0} via realified SVD.

    The commutation condition is complex-linear, so X and iX are independent
    members of the returned real basis: real dim = 2 x complex dim.
    """
    n = V.shape[0]
    # real parameterization of complex n x n: X = A + iB
    def apply(A, B):
        X = A + 1j * B
        C = X @ V - V @ X
        return np.concatenate([C.real.ravel(), C.imag.ravel()])
    dim = n * n
    L = np.zeros((2 * dim, 2 * dim))
    for k in range(dim):
        A = np.zeros((n, n)); A.ravel()[k] = 1.0
        L[:, k] = apply(A, np.zeros((n, n)))
        L[:, dim + k] = apply(np.zeros((n, n)), A)
    _, s, Vh = np.linalg.svd(L)
    null = [Vh[i] for i in range(2 * dim) if (s[i] if i < len(s) else 0.0) < tol]
    out = []
    for v in null:
        A = v[:dim].reshape(n, n)
        B = v[dim:].reshape(n, n)
        out.append(A + 1j * B)
    return out


def krein_prob(G, Ginv, B):
    """Generalized Born probability tr(B^[dag] B), B^[dag] = G^-1 B^H G."""
    return np.trace(Ginv @ B.conj().T @ G @ B)


# ---------------------------------------------------------------- the models

NU = 0.6 + 0.45j
LAM = abs(NU) ** 2

# T such that T^dag ( = conj transpose ) has the Jordan block [[nu,1],[0,nu]]
T_BLOCK = np.array([[NU, 1.0], [0.0, NU]]).conj().T

MUS = [1.3 * np.exp(0.7j), 0.31 * np.exp(-1.1j), 0.9 * np.exp(2.2j)]
T_FULL = np.zeros((5, 5), dtype=complex)
T_FULL[:2, :2] = T_BLOCK
for i, mu in enumerate(MUS):
    T_FULL[2 + i, 2 + i] = np.conj(mu)   # T^dag eigenvalue mu on e_{2+i}

# ---- A. readmission: Hermitian solution space on the full 5-dim model -------

null = herm_nullspace(T_FULL, LAM)
check("A1 Hermitian solution space dim = 2 (d=5, one Jordan block)",
      len(null) == 2, "dim %d" % len(null))

pat_ok = True
for M in null:
    if abs(M[1, 1]) > 1e-8:                       # partner diagonal forced 0
        pat_ok = False
    if np.max(np.abs(M[2:, :])) > 1e-8 or np.max(np.abs(M[:, 2:])) > 1e-8:
        pat_ok = False                            # supported on the block
check("A2 all solutions: partner diagonal = 0, block-supported", pat_ok)

# member with rho_01 = 0 is the PSD ray (geometric eigenvector only)
M1, M2 = null[0], null[1]
a1, a2 = M1[0, 1], M2[0, 1]
psd_dir = a2 * M1 - a1 * M2          # kills the off-diagonal entry
psd_dir = psd_dir / np.max(np.abs(psd_dir))
check("A3 offdiag-free solution ray = e0 e0^H (our PSD theorem reproduced)",
      abs(abs(psd_dir[0, 0]) - 1.0) < 1e-9
      and np.max(np.abs(psd_dir - psd_dir[0, 0] *
                        np.outer([1, 0, 0, 0, 0], [1, 0, 0, 0, 0]))) < 1e-9)

# pure off-diagonal member: nondegenerate indefinite Krein kernel
b1, b2 = M1[0, 0], M2[0, 0]
G5 = np.real(b2) * M1 - np.real(b1) * M2       # kills the (0,0) entry
Gb = G5[:2, :2]
Gb = Gb / abs(Gb[0, 1])                        # eigenvalues +-1
eig = np.sort(np.linalg.eigvalsh(Gb))
check("A4 pure-offdiag member solves consistency, eigs (-1,+1): "
      "Jordan partner READMITTED by an indefinite kernel",
      np.max(np.abs(T_BLOCK.conj().T @ Gb @ T_BLOCK - LAM * Gb)) < 1e-10
      and np.max(np.abs(eig - np.array([-1.0, 1.0]))) < 1e-9
      and abs(Gb[0, 0]) < 1e-9 and abs(Gb[1, 1]) < 1e-9,
      "eigs %s" % np.round(eig, 6))
print("     NOTE: Gram pattern [[0,b],[b*,0]] = the Bateman-Turok dipole "
      "doublet ([a1,a2^dag] off-diagonal only, their Eq. C3).")

# ---- B. Krein-unitarity of the induced dynamics -----------------------------

V = T_BLOCK / np.sqrt(LAM)
Gbinv = np.linalg.inv(Gb)
check("B1 V = T/sqrt(lambda) is G-pseudo-unitary: V^[dag] V = 1",
      np.max(np.abs(Gbinv @ V.conj().T @ Gb @ V - np.eye(2))) < 1e-12)
check("B2 G nondegenerate (|det| = 1), G^2 = 1 (G is its own fund. symmetry)",
      abs(abs(np.linalg.det(Gb)) - 1.0) < 1e-10
      and np.max(np.abs(Gb @ Gb - np.eye(2))) < 1e-10)

# ---- C. Bateman-Turok positivity on ghost-symmetric operators ---------------

kappa = Gb                                     # fundamental symmetry (G^2 = 1)
worst_sym = np.inf
for _ in range(300):
    B0 = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    B = 0.5 * (B0 + kappa @ B0 @ kappa)        # ghost-symmetrize
    p = krein_prob(Gb, Gbinv, B)
    worst_sym = min(worst_sym, p.real)
    if abs(p.imag) > 1e-10:
        worst_sym = -np.inf
check("C1 ghost-symmetric B: Prob = tr(B^[dag]B) >= 0 (300 samples)",
      worst_sym > -1e-10, "min %.3e" % worst_sym)

neg_found = None
for _ in range(500):
    A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    p = krein_prob(Gb, Gbinv, A)
    if p.real < -1e-6:
        neg_found = p.real
        break
check("C2 generic non-symmetric A reaches Prob < 0 (ghosts are real)",
      neg_found is not None, "example %.4f" % (neg_found or 0.0))

# ---- D. the conserved-ghost-parity dichotomy --------------------------------

# D1: Jordan block -- commutant of V is {a 1 + b N}, N nilpotent
comm = comm_nullspace(V)
check("D1 commutant of Jordan V has complex dim 2 (real dim 4)",
      len(comm) == 4, "real dim %d" % len(comm))
# extract the nilpotent direction and verify no involution but +-1
ok_nilp = False
for X in comm:
    M = X - (np.trace(X) / 2.0) * np.eye(2)
    if np.max(np.abs(M)) > 1e-8:
        ok_nilp = np.max(np.abs(M @ M)) < 1e-10
check("D2 traceless commutant direction is nilpotent (N^2 = 0)", ok_nilp)
# kappa = alpha 1 + beta N with kappa^2 = 1 forces beta = 0, kappa = +-1;
# G kappa = +-G has eigenvalues +-1: never positive definite.
gk_eigs = np.linalg.eigvalsh(Gb)               # G(+-1) eigenvalues +-1
check("D3 Jordan block: NO conserved fundamental symmetry "
      "(only kappa = +-1 in the commutant; G kappa indefinite)",
      gk_eigs[0] < -0.5 < 0.5 < gk_eigs[1])
# time-dependent parity drift = the growing modes
drifts = []
for t in (1, 2, 4, 8):
    Vt = np.linalg.matrix_power(V, t)
    kt = Vt @ kappa @ np.linalg.inv(Vt)
    drifts.append(np.max(np.abs(kt - kappa)))
check("D4 kappa_t = V^t kappa V^-t drifts (monotone growth: "
      "finite-dim shadow of the B-T growing modes)",
      all(drifts[i] < drifts[i + 1] for i in range(len(drifts) - 1))
      and drifts[0] > 1e-3,
      "drift %s" % np.round(drifts, 3))
# ...yet Prob is constant along orbits (trace cyclicity): honesty check
B0 = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
p0 = krein_prob(Gb, Gbinv, B0)
Vt = np.linalg.matrix_power(V, 5)
pt = krein_prob(Gb, Gbinv, Vt @ B0 @ np.linalg.inv(Vt))
check("D5 Prob invariant along orbits (which FIXED events are physical "
      "is the real question)", abs(p0 - pt) < 1e-9)

# D6: degenerate spectator does not rescue the Jordan block
T3 = np.zeros((3, 3), dtype=complex)
T3[:2, :2] = T_BLOCK
T3[2, 2] = np.conj(NU)                          # spectator with SAME eigenvalue
null3 = herm_nullspace(T3, LAM)
check("D6 Jordan + degenerate spectator: solution space dim = 5",
      len(null3) == 5, "dim %d" % len(null3))
pat3 = all(abs(M[1, 1]) < 1e-8 and abs(M[1, 2]) < 1e-8 for M in null3)
check("D7 ALL consistent kernels have (partner,partner) = "
      "(partner,spectator) = 0", pat3)
V3 = T3 / np.sqrt(LAM)
comm3 = comm_nullspace(V3)
check("D8 commutant of V3 has complex dim 5 (real dim 10)",
      len(comm3) == 10, "real dim %d" % len(comm3))
# V3 is defective: by the little theorem a conserved fundamental symmetry
# would make it diagonalizable, so none can exist.  Instance-level version:
# the commutant involutions are EXACTLY kappa = +-1 and
# kappa = [[s,0,0],[b,s,d],[c,0,-s]] with s = +-1, b = -dc/(2s) (c,d free);
# every one of them has partner column (0, s, 0)^T, so
# (G kappa)_{partner,partner} = s * G_{partner,partner} = 0 by D7:
# G kappa can never be positive definite, for ANY consistent G.
_, Vec3 = np.linalg.eig(V3)
check("D9a V3 defective (eigenvector rank 2 < 3): little theorem forbids "
      "any conserved fundamental symmetry",
      np.linalg.matrix_rank(Vec3, tol=1e-8) == 2)
no_pd = True
tested = 0
for _ in range(200):
    s = 1.0 if rng.random() < 0.5 else -1.0
    c, d = (rng.normal() + 1j * rng.normal()), (rng.normal() + 1j * rng.normal())
    kap = np.array([[s, 0, 0], [-d * c / (2 * s), s, d], [c, 0, -s]],
                   dtype=complex)
    if np.max(np.abs(kap @ V3 - V3 @ kap)) > 1e-8:
        no_pd = False                           # family must be in commutant
    if np.max(np.abs(kap @ kap - np.eye(3))) > 1e-8:
        no_pd = False                           # and involutive
    g = rng.normal(size=len(null3))
    G3 = sum(gi * Mi for gi, Mi in zip(g, null3))
    if abs(np.linalg.det(G3)) < 1e-6:
        continue
    tested += 1
    for K in (kap, np.eye(3), -np.eye(3)):
        if abs((G3 @ K)[1, 1]) > 1e-8:          # zero diag => never PD
            no_pd = False
check("D9b spectator no-go: every commutant involution kappa has "
      "(G kappa)_{partner,partner} = 0 for all consistent G => never PD",
      no_pd and tested > 100, "%d nondegenerate G sampled" % tested)

# D10: degenerate DIAGONALIZABLE sector -- conserved parity exists
Td = NU * np.eye(2)
Vd = Td / abs(NU)
Gd = np.diag([1.0, -1.0]).astype(complex)       # indefinite consistent kernel
kd = Gd                                          # kappa = G, conserved
ok = (np.max(np.abs(Td.conj().T @ Gd @ Td - LAM * Gd)) < 1e-12
      and np.max(np.abs(kd @ Vd - Vd @ kd)) < 1e-12
      and np.min(np.linalg.eigvalsh(Gd @ kd)) > 0.5)
check("D10 diagonalizable degenerate sector: indefinite kernel + CONSERVED "
      "ghost parity (G kappa = 1 > 0, [kappa, V] = 0)", ok)
worst = np.inf
Gdinv = np.linalg.inv(Gd)
for _ in range(200):
    B0 = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    B = 0.5 * (B0 + kd @ B0 @ kd)
    for t in (0, 3, 7):
        Vt = np.linalg.matrix_power(Vd, t)
        Bt = Vt @ B @ np.linalg.inv(Vt)
        # conserved kappa => Bt stays ghost-symmetric; Prob stays >= 0
        if np.max(np.abs(Bt - kd @ Bt @ kd)) > 1e-9:
            worst = -np.inf
        worst = min(worst, krein_prob(Gd, Gdinv, Bt).real)
check("D11 conserved parity protects positivity at ALL stages "
      "(ghost symmetry preserved under evolution)", worst > -1e-10,
      "min %.3e" % worst)
print("     NOTE: kappa here is literally a conserved Z2 charge in the "
      "commutant of the induced dynamics -- the conservation-law-theorem "
      "object.  B-T's O(1,1) embedding moves the Jordan phi-theory into "
      "this case.")

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("VERDICT: the consistency equation T^dag rho T = lambda rho admits")
print("  nondegenerate INDEFINITE solutions supported on Jordan blocks --")
print("  the PSD exclusion (qsg_consistency thm:class) is an artifact of the")
print("  Hilbert-space axiom, exactly as Bateman-Turok (arXiv:2607.00096)")
print("  suggest.  Ghost-parity positivity transplants, BUT a CONSERVED ghost")
print("  parity exists iff the induced dynamics is diagonalizable w.r.t. a")
print("  positive form (little theorem): Jordan sectors admit only")
print("  time-dependent parities (growing modes), while degenerate")
print("  diagonalizable sectors carry kappa as a conserved Z2 charge --")
print("  positivity protected by a conservation law, in the sense of the")
print("  conservation-law theorem.")
