# Coarse-diagonal quantum-growth gate

The gate **passes**: hidden append-history diagonals can move while the visible D2 and D1 growth probabilities remain exactly CSG, and the resulting strongly positive kernel is NPT.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Sparse component spectra decide the gate exactly at this depth. |
| Observable well-defined | CLEAN | Public probabilities are cylinder diagonals; NPT uses the exact parent/action quotient. |
| Smuggled assumptions | CLEAN | Fine-diagonal freedom is the single declared relaxation. |
| Physical vs algorithmic | CLEAN | All constraints are deterministic group and congruence identities. |
| Effect size | CLEAN | Fine-diagonal deformation is reported explicitly. |
| Simplest alternative | CLEAN | Classical latent mediation is falsified only by a strict NPT eigenvalue. |
| Falsifiability | CLEAN | The gate fails if every NPT threshold follows global PSD loss. |

## Exact invariants

- DGC residual: 0.000e+00
- D2 public-diagonal residual: 3.602e-16
- D1 public-diagonal residual: 6.271e-16
- Normalization residual: 2.142e-15
- Diagonal-correction solve residual: 2.142e-15
- Exact one-orbital corrections censused: 138
- Affine correction mixtures tested: 685
- Public-null fine-diagonal proposals tested: 792

## Positivity versus NPT

| CSG family | epsilon_NPT / epsilon_PSD | epsilon_NPT | epsilon_PSD | chosen PT minimum | fine-diagonal L1 change |
|---|---:|---:|---:|---:|---:|
| percolation_0.2 | 0.94424512 | 0.0025940435 | 0.0027472141 | -4.745e-06 | 8.725e-03 |
| percolation_0.7 | 0.14252051 | 0.0018370642 | 0.012889824 | -1.976e-04 | 1.590e-02 |
| percolation_1.4 | 0.28405471 | 8.3325806e-05 | 0.00029334421 | -4.763e-06 | 5.110e-04 |
| generic_positive | 0.40511524 | 0.0070403556 | 0.017378649 | -2.517e-04 | 3.615e-02 |

Every displayed PSD threshold comes from direct diagonalization of the exact
whitened sparse connected blocks.  D2 and D1 positivity then follow
analytically because cylinder coarse-graining is a congruence.

## Meaning

The classical public causet process and a quantum hidden append-history process
can coexist at this depth.  What must be relaxed is not visible CSG growth, but
the stronger identification of each microscopic log-history singleton with a
classical transition probability.  This is an existence result; extension to
later cylinders and dynamical selection remain open.
