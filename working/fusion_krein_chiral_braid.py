"""
fusion_krein_chiral_braid.py -- Krein growth experiment IV (the chiral rung):
minimal chiral braid growth at Lee-Yang, the forced Krein kernel, and the
irreducibility no-go for conserved ghost parity.

Final rung of the Krein arm (after krein_jordan_consistency.py and the
fusion_krein_leeyang{,_torus,_chiral}.py sequence).  Those experiments proved
that DOUBLED (Turaev-Viro) growth is self-protecting -- TV(double) = |RT|^2
squares away all indefiniteness -- so genuine Krein physics in a growth
system must come from UNDOUBLED (chiral, RT-type) amplitudes.  This script
builds the minimal such system and decides the Bateman-Turok (arXiv:2607.00096)
question for it.

THE MODEL (closed form, no state-sum engine needed).  Interface = four tau
anyons on the boundary disk with total charge 1; state space = the 2-dim
fusion-channel space (channel c in {1, tau} of the first pair).  Append-only
growth events = braidings of adjacent anyons (worldline crossings appended to
the causal log -- the chiral events the TV double cannot see):
    B1 = R = diag(R_1, R_tau)   (braid the paired anyons: diagonal),
    B2 = F R F                  (braid across the channel: F-transported),
with F the Fibonacci/Lee-Yang fusion matrix (F^2 = 1) and R the braid phases
fixed by the ribbon relation R_c^2 = theta_c / theta_tau^2:
    Fibonacci: theta = e^{4 pi i/5},  (R_1, R_tau) = (e^{-4 pi i/5}, e^{3 pi i/5})
    Lee-Yang:  theta = e^{-2 pi i/5}, (R_1, R_tau) = (e^{2 pi i/5},  e^{pi i/5})
(the Galois images; both data sets pass Yang-Baxter exactly, check 2).

FINDINGS (all machine-verified):
  3/4. Fibonacci control: the braid dynamics is unitary, and the space of
     invariant Hermitian kernels is 1-dim, spanned by the identity (PD).
     Lee-Yang: the SAME dynamics is genuinely non-unitary in the naive
     metric (|B2^H B2 - 1| = O(1)).
  5. THE FORCED KREIN KERNEL.  The consistency equation for the braid
     events (B^H rho B = lambda rho for both generators) has, at Lee-Yang,
     a solution space of real dimension 1: rho = G = diag(1, -1), the
     indefinite channel Gram, with lambda = 1 (and nothing at lambda = -1).
     This is the first growth system in the programme whose consistent
     kernel is FORCED to be indefinite -- Krein by necessity, not choice.
     (Hand derivation: F^H G F = G with F_LY = [[-phi, -i sqrt(phi)],
     [-i sqrt(phi), phi]] forces g_tau = -g_1 exactly.)
  6. The dynamics is exactly G-pseudo-unitary: B_i^H G B_i = G (Krein-
     unitary growth, the chiral analogue of the metric-adjoint co-isometry).
  7. PER-EVENT ghost parities exist (little theorem, both generators
     diagonalizable with unimodular spectrum): kappa_1 = G protects B1,
     kappa_2 = F G F protects B2 -- each is a conserved fundamental
     symmetry for ITS OWN event type.
  8. THE NO-GO.  The commutant of the full growth dynamics {B1, B2} is
     scalar (the braid rep is irreducible), so the only candidate conserved
     parities are +-1, and +-G is indefinite: NO conserved ghost parity
     exists for chiral braid growth.  Schur kills the Bateman-Turok escape:
     their mechanism requires a symmetry commuting with the dynamics, and
     braiding leaves no room for one.  ([kappa_2, B1] != 0 displayed.)
  9. THE PHYSICAL CONSEQUENCE.  With the forced kernel rho = G (diagonal),
     channel readouts are EXACTLY decoherent (zero cross terms), and the
     decoherence functional assigns the readout family the diagonal values
         ( |psi_1|^2 , -|psi_tau|^2 ),   summing to <psi, G psi> = 1
     (conserved exactly by pseudo-unitarity): a decoherent family with a
     genuinely NEGATIVE member, unprotectable by any conserved parity.
     Fibonacci control: the same readout family is a proper probability.
 10. Sign-of-dimension tie-in (E3c model pin, now with teeth): kappa = G =
     diag(sign of channel weight) commutes with the same-pair braid B1
     (conserved by twists) and fails against B2 (mixed by F-transport) --
     the channel-space version of "conserved by T_double, mixed by S".

VERDICT: the Krein-arm dichotomy is complete.
  - Doubled growth: self-protecting (TV = |RT|^2), ghosts confined to the
    ambient; positivity emerges on-sector, no parity needed.
  - Chiral growth: the consistent kernel is forced to the channel Gram;
    positivity holds iff the input category is unitary (Fib).  For
    non-unitary input (LY) the measure is negative on physical readouts and
    the Bateman-Turok protection is UNAVAILABLE: braiding is irreducible,
    so no conserved ghost parity exists.  B-T's escape works for their QFT
    precisely because a symmetry (Omega <-> Upsilon) commutes with the
    dynamics; append-only braid growth structurally lacks such a symmetry.

Scope caveats: channel-space minimal model (not a framed 3d state sum);
n = 4, total charge 1 (dim 2) -- higher sectors are also expected
irreducible but are not checked here; braid events as causal growth events
follow the programme's event-sourcing frame (worldlines in the log).

numpy only.  Exit code 0 iff all checks pass.
"""
import sys
import itertools
import numpy as np

PHI = (1.0 + 5.0 ** 0.5) / 2.0
PHIC = (1.0 - 5.0 ** 0.5) / 2.0

FAILS = []


def check(tag, ok, detail=""):
    print("%s %-64s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


def Fmat(t):
    s = complex(t) ** -0.5          # principal branch: sqrt(phi') = +i/sqrt(phi)
    return np.array([[1.0 / t, s], [s, -1.0 / t]], dtype=complex)


MODELS = {
    "Fibonacci": dict(t=PHI, theta=np.exp(4j * np.pi / 5.0),
                      R=(np.exp(-4j * np.pi / 5.0), np.exp(3j * np.pi / 5.0))),
    "Lee-Yang": dict(t=PHIC, theta=np.exp(-2j * np.pi / 5.0),
                     R=(np.exp(2j * np.pi / 5.0), np.exp(1j * np.pi / 5.0))),
}


def herm_from(p):
    """Hermitian 2x2 from 4 real params."""
    a, d, x, y = p
    return np.array([[a, x + 1j * y], [x - 1j * y, d]], dtype=complex)


def joint_kernel_space(Bs, lam):
    """Real basis of Hermitian rho with B^H rho B = lam * rho for all B."""
    rows = []
    for k in range(4):
        p = np.zeros(4)
        p[k] = 1.0
        M = herm_from(p)
        col = []
        for B in Bs:
            E = B.conj().T @ M @ B - lam * M
            col.extend([E[0, 0].real, E[1, 1].real, E[0, 1].real, E[0, 1].imag])
        rows.append(col)
    L = np.array(rows).T
    _, s, Vh = np.linalg.svd(L)
    return [herm_from(Vh[i]) for i in range(4)
            if (s[i] if i < len(s) else 0.0) < 1e-10]


data = {}
for name, m in MODELS.items():
    F = Fmat(m["t"])
    R = np.diag(m["R"])
    B1, B2 = R, F @ R @ F
    data[name] = (F, R, B1, B2, m)

# -- 1/2. data validation ------------------------------------------------------

for name, (F, R, B1, B2, m) in data.items():
    check("1a F^2 = 1                                   [%s]" % name,
          np.max(np.abs(F @ F - np.eye(2))) < 1e-12)
    th = m["theta"]
    ok = (abs(m["R"][0] ** 2 - 1.0 / th ** 2) < 1e-12
          and abs(m["R"][1] ** 2 - 1.0 / th) < 1e-12)
    check("1b ribbon relation R_c^2 = theta_c/theta^2   [%s]" % name, ok)
    check("2  Yang-Baxter B1 B2 B1 = B2 B1 B2 exact     [%s]" % name,
          np.max(np.abs(B1 @ B2 @ B1 - B2 @ B1 @ B2)) < 1e-12)

# -- 3/4. unitary control vs genuine non-unitarity -----------------------------

F, R, B1, B2, _ = data["Fibonacci"]
check("3a Fibonacci braid dynamics UNITARY (B2^H B2 = 1)",
      np.max(np.abs(B2.conj().T @ B2 - np.eye(2))) < 1e-12)
solsF = joint_kernel_space([B1, B2], 1.0)
okF = (len(solsF) == 1
       and np.max(np.abs(solsF[0] / solsF[0][0, 0] - np.eye(2))) < 1e-9)
check("3b Fibonacci invariant kernel space = span{1} (PD, dim 1)", okF,
      "dim %d" % len(solsF))

F, R, B1, B2, _ = data["Lee-Yang"]
nu = np.max(np.abs(B2.conj().T @ B2 - np.eye(2)))
check("4  Lee-Yang braid dynamics NON-unitary", nu > 0.5,
      "|B2^H B2 - 1| = %.4f" % nu)

# -- 5. the forced Krein kernel ------------------------------------------------

sols = joint_kernel_space([B1, B2], 1.0)
G = None
if len(sols) == 1:
    G = sols[0] / sols[0][0, 0]
ok = (G is not None and abs(G[0, 1]) < 1e-10
      and abs(G[0, 0] - 1.0) < 1e-10 and abs(G[1, 1] + 1.0) < 1e-10)
check("5a LY consistent kernel space dim 1 = span{diag(1,-1)}: "
      "KREIN KERNEL FORCED", ok,
      "dim %d, G = diag(%.6f, %.6f)" % (len(sols),
                                        G[0, 0].real if G is not None else 0,
                                        G[1, 1].real if G is not None else 0))
G = np.diag([1.0, -1.0]).astype(complex)
check("5b no joint kernel at lambda = -1 (the only other Hermitian shell)",
      len(joint_kernel_space([B1, B2], -1.0)) == 0)

# -- 6. Krein-unitarity of the growth dynamics ---------------------------------

check("6  B_i^H G B_i = G exactly (Krein-unitary growth, both generators)",
      np.max(np.abs(B1.conj().T @ G @ B1 - G)) < 1e-12
      and np.max(np.abs(B2.conj().T @ G @ B2 - G)) < 1e-12)

# -- 7. per-event ghost parities exist -----------------------------------------

# kappa_2 from the G-orthogonal spectral projectors of B2 (the little-theorem
# construction; it simplifies to F F^H G since the eigenvectors are F e_c).
kap1 = G                       # diagonal: protects B1
kap2 = F @ F.conj().T @ G      # = P_plus - P_minus: protects B2
for kap, B, tag in ((kap1, B1, "kappa_1 = G       for B1"),
                    (kap2, B2, "kappa_2 = F F^H G for B2")):
    GK = G @ kap
    ok = (np.max(np.abs(kap @ kap - np.eye(2))) < 1e-10
          and np.max(np.abs(GK - GK.conj().T)) < 1e-10   # fundamental symmetry
          and np.min(np.linalg.eigvalsh(GK)) > 1e-6      # G kappa > 0
          and np.max(np.abs(kap @ B - B @ kap)) < 1e-10)
    check("7  per-event conserved parity exists: %s" % tag, ok)

# -- 8. the no-go: no conserved ghost parity for the full dynamics -------------

rows = []
for k in range(8):
    v = np.zeros(8)
    v[k] = 1.0
    X = (v[:4].reshape(2, 2) + 1j * v[4:].reshape(2, 2))
    col = []
    for B in (B1, B2):
        C = X @ B - B @ X
        col.extend([C.real.ravel(), C.imag.ravel()])
    rows.append(np.concatenate([c.ravel() for c in col]))
L = np.array(rows).T
_, s, _ = np.linalg.svd(L)
comm_dim_real = int(np.sum(s < 1e-10))
check("8a commutant of {B1, B2} = scalars (braid rep irreducible)",
      comm_dim_real == 2, "real dim %d (= C * 1)" % comm_dim_real)
eigsG = np.linalg.eigvalsh(G.real)
check("8b only involutions in the commutant are +-1, and +-G is indefinite: "
      "NO CONSERVED GHOST PARITY", eigsG[0] < -0.5 < 0.5 < eigsG[1])
check("8c display: kappa_2 fails against B1 (parities are per-event only)",
      np.max(np.abs(kap2 @ B1 - B1 @ kap2)) > 0.1,
      "resid %.4f" % np.max(np.abs(kap2 @ B1 - B1 @ kap2)))

# -- 9. the physical consequence: decoherent negative measure ------------------

def readout(psi, G):
    """Channel-readout decoherence functional diagonal (rho = G diagonal)."""
    return np.array([(G[0, 0] * psi[0] * np.conj(psi[0])).real,
                     (G[1, 1] * psi[1] * np.conj(psi[1])).real])


e1 = np.array([1.0, 0.0], dtype=complex)
worst_neg, worst_word = 0.0, None
cons_ok = True
for L_ in range(1, 6):
    for word in itertools.product((B1, B2), repeat=L_):
        psi = e1.copy()
        for B in word:
            psi = B @ psi
        tot = (psi.conj() @ G @ psi).real
        if abs(tot - 1.0) > 1e-10:
            cons_ok = False
        p = readout(psi, G)
        if p[1] < worst_neg:
            worst_neg, worst_word = p[1], L_
check("9a total measure <psi, G psi> = 1 conserved along EVERY growth word "
      "(pseudo-unitarity)", cons_ok)
check("9b channel readouts exactly decoherent (rho diagonal), with a "
      "NEGATIVE member", worst_neg < -0.5,
      "min p_tau = %.6f (word length %s)" % (worst_neg, worst_word))
F_f, R_f, B1f, B2f, _ = data["Fibonacci"]
worst_f = 1.0
for L_ in range(1, 6):
    for word in itertools.product((B1f, B2f), repeat=L_):
        psi = e1.copy()
        for B in word:
            psi = B @ psi
        worst_f = min(worst_f, np.min(readout(psi, np.eye(2))))
check("9c Fibonacci control: the same readout family is a proper "
      "probability (all >= 0)", worst_f > -1e-12, "min %.6f" % worst_f)

# -- 10. sign-of-dimension tie-in ----------------------------------------------

check("10 kappa = G = diag(channel sign): conserved by B1 (same-pair "
      "braid), mixed by B2 -- the E3c 'conserved by T, mixed by S' pin",
      np.max(np.abs(G @ B1 - B1 @ G)) < 1e-12
      and np.max(np.abs(G @ B2 - B2 @ G)) > 0.1)

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("CHIRAL VERDICT: in the minimal chiral braid growth system the")
print("  consistent kernel is FORCED to the indefinite channel Gram")
print("  diag(1,-1) at Lee-Yang -- Krein by necessity -- and the growth")
print("  dynamics is exactly Krein-unitary.  Per-event ghost parities exist")
print("  (little theorem), but the braid rep is irreducible, so NO conserved")
print("  ghost parity exists for the full dynamics: Schur closes the")
print("  Bateman-Turok escape.  Consequence: an exactly decoherent readout")
print("  family with a negative member, conserved total measure, and no")
print("  symmetry to protect positivity.  Combined with the doubled-growth")
print("  results: growth is self-protecting iff doubled; chiral growth is")
print("  probabilistic iff the input category is unitary.")
