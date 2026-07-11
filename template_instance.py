"""
template_instance.py -- tutorial template: build your own growth decoherence
system in five steps. [tutorial; self-checking so the suite keeps it honest]

The recipe (overview note, "How to compute"):
 1. Pick a carrier and a move set: a finite abelian group G for the
    decorations, and moves whose events read bounded local data. Here:
    window-2 slabs -- an event appends g, and the interface is the last two
    decorations, (a,b) -> (b,g).
 2. Choose nowhere-zero, J-Hermitian local factors and assemble the one-step
    transfer operator T on l2(Sigma), Sigma = G x G.
 3. Solve the consistency equation T^dag rho T = lambda rho: consistent
    kernels live on the peripheral eigenspaces of T^dag (classification
    theorem, Paper III).
 4. Read off the conserved structure: peripheral degeneracies and their
    symmetry content = what this universe can carry (records / clocks /
    coherent qubits).
 5. Ask the dominance question: compare isotypic spectral radii.

The recipe is run twice, to show the conservation-law theorem in action:
 A. G = Z2. Aut(Z2) is trivial -- no internal symmetry with a 2-dim irrep --
    and the peripheral spectrum is simple, so only rank-1 (scalar) consistent
    kernels exist: records at most. The Doob h-transform of the leading
    eigenvector recovers a classical sequential growth normalization
    (the Markov sum rule holds exactly for the transformed weights).
 B. G = Z2 x Z2 (Klein), S3-symmetric signed weights (b, c) = (-0.9, -0.2),
    event signs (+,+,-,+): the standard irrep of S3 forces an exact doublet,
    and at these couplings the doublet is DOMINANT with the full 2x2 matrix
    algebra of fixed points -- a coherent qubit at the top of the spectrum.
Changing one line -- the group -- changes what the universe can carry.
"""
import itertools
import numpy as np
from z4core import Checks

chk = Checks("template_instance: the five-step recipe, on Z2 and on Klein")

# ------------------------------------------------------ steps 1 + 2
def build_slab(n, xor, face, cost, patterns, signs):
    """Window-2 slab transfer on Sigma = G x G (|G| = n): an event appends g,
    (a,b) -> (b,g). Each pattern (c1,c2) says which of (a,b) the face factor
    reads (its read-and-erase set); the cost reads the new pair's sum."""
    SIG = list(itertools.product(range(n), repeat=2))
    IDX = {s: i for i, s in enumerate(SIG)}
    T = np.zeros((n * n, n * n))
    for (a, b) in SIG:
        for (c1, c2), s in zip(patterns, signs):
            for g in range(n):
                h = xor(xor(a if c1 else 0, b if c2 else 0), g)
                T[IDX[(b, g)], IDX[(a, b)]] += s * face(h) * cost(xor(b, g))
    return T, SIG, IDX

# ------------------------------------------------------ steps 3 + 4 helpers
def peripheral(T):
    """Left eigen-data of T, sorted by modulus (step 3 works on T^dag)."""
    ev, L = np.linalg.eig(T.conj().T)
    o = np.argsort(-np.abs(ev))
    return ev[o], L[:, o]

def consistency_residual(T, rho, lam):
    return np.abs(T.conj().T @ rho @ T - lam * rho).max() / np.abs(rho).max()

# ==================================================================
print("=== A. G = Z2: no symmetry, no qubit -- the classical (record) corner ===")
xor2 = lambda x, y: x ^ y
face2 = lambda h: 1.0 if h == 0 else 0.6           # nowhere zero, J-Hermitian
cost2 = lambda q: 1.0 if q == 0 else 0.8
T2, SIG2, _ = build_slab(2, xor2, face2, cost2,
                         patterns=[(1, 1), (0, 1)], signs=[1.0, 0.5])
ev2, L2 = peripheral(T2)
gap = (abs(ev2[0]) - abs(ev2[1])) / abs(ev2[0])
print(f"  peripheral eigenvalue simple: modulus gap to second = {gap:.3f}")
chk.greater("Z2 peripheral spectrum is simple (no degeneracy to carry a qubit)",
            gap, 1e-3)
psi = L2[:, 0]; mu = ev2[0]
rho1 = np.outer(psi, psi.conj())
res1 = consistency_residual(T2, rho1, abs(mu) ** 2)
chk.zero("rank-1 (record) kernel solves the consistency equation", res1, tol=1e-10)
# the CSG corner: h-transform the weights by the leading left eigenvector
msr = np.abs((T2.conj().T @ psi) / (mu * psi) - 1).max()
print(f"  h-transformed scalar Markov sum rule deviation = {msr:.1e}")
chk.zero("h-transform recovers a classical growth normalization (MSR = 1)",
         msr, tol=1e-10)

# ==================================================================
print("\n=== B. G = Klein (Z2xZ2), signed S3-symmetric weights: a dominant qubit ===")
xor4 = lambda x, y: x ^ y
face4 = lambda h: 1.0 if h == 0 else -0.9          # S3-invariant: zero vs nonzero
cost4 = lambda q: 1.0 if q == 0 else -0.2          # real (J trivial), NOT positive
T4, SIG4, IDX4 = build_slab(4, xor4, face4, cost4,
                            patterns=[(1, 1), (1, 0), (0, 1), (1, 1)],
                            signs=[1, 1, -1, 1])

# the internal symmetry: S3 permutes the three nonzero Klein elements
def perm_op(q):
    p = {0: 0, 1: q[0], 2: q[1], 3: q[2]}
    P = np.zeros((16, 16))
    for (a, b) in SIG4:
        P[IDX4[(p[a], p[b])], IDX4[(a, b)]] = 1
    return P
S3OPS = [perm_op(q) for q in itertools.permutations([1, 2, 3])]
chk.zero("T commutes with the S3 internal symmetry",
         max(np.abs(T4 @ P - P @ T4).max() for P in S3OPS))

ev4, L4 = peripheral(T4)
split = abs(ev4[0] - ev4[1]) / abs(ev4[0])
margin = (abs(ev4[0]) - abs(ev4[2])) / abs(ev4[0])
print(f"  top pair split = {split:.1e}, dominance margin over the rest = {margin:.3f}")
chk.zero("internal symmetry forces an EXACT doublet at the top", split, tol=1e-9)
chk.greater("the doublet is DOMINANT (margin over the rest of the spectrum)",
            margin, 0.15)

# coherence: the pure cross-term dyad is itself a consistent kernel --
# precisely what superselection would forbid
w1, w2 = L4[:, 0], L4[:, 1]
rho_x = np.outer(w1, w2.conj())
res_x = consistency_residual(T4, rho_x, abs(ev4[0]) ** 2)
chk.zero("cross-term dyad solves the consistency equation (coherent qubit, "
         "not a superselected pair)", res_x, tol=1e-9)
rho_q = np.outer(w1, w1.conj()) + np.outer(w2, w2.conj())
chk.zero("the qubit's density matrix is a consistent kernel too",
         consistency_residual(T4, rho_q, abs(ev4[0]) ** 2), tol=1e-9)

print("\nSame recipe, one changed line (the group): records only vs a dominant")
print("coherent qubit. That is the conservation-law theorem in practice.")
chk.finish()
