# Endpoint partial-transpose positive-map gate

The full-cone positivity-preserver conjecture is **false**.  A DGC-averaged rank-one PSD kernel has an NPT exact endpoint/action quotient.

## Certificate

- Group-averaged seed support: `[1842 2850]`
- Seed coefficients: `[1. 1.]`
- Endpoint fiber: `(66, 67, 112)`
- Endpoint kernel minimum eigenvalue: 0
- Endpoint partial-transpose minimum eigenvalue: -0.0589255650989
- Two-cylinder minimum eigenvalue: -1.2200696975e-17
- First-cylinder minimum eigenvalue: 0

After normalizing the global decoherence functional, the only active endpoint
block is

```text
K = (1/24) [[1, 1, 0],
            [1, 2, 1],
            [0, 1, 1]].
```

It is PSD because it is a Gram matrix.  Partial transpose moves the two
off-diagonal entries to a disjoint zero-diagonal block

```text
K^Gamma_NPT = (1/24) [[0, 1, 0],
                      [1, 0, 1],
                      [0, 1, 0]],
```

whose minimum eigenvalue is exactly `-sqrt(2)/24`.

The global kernel is a finite sum of rank-one PSD matrices and is invariant
under the complete refoliation group by construction.  Both cylinder kernels
are congruences of it, so their positivity is analytical rather than inferred
from the displayed numerical zero eigenvalues.

## What this does—and does not—settle

Partial transpose is not a positive map on the unrestricted DGC-invariant,
cylinder-consistent cone.  Therefore the previous boundary locking cannot be a
consequence of DGC plus cylinder consistency alone.

This witness does not have the prescribed CSG diagonal.  It is consequently
not a counterexample to the fixed-diagonal NPT-nullspace gate.  The obstruction
has been localized: it comes from the classical diagonal/growth-law slice (or
from the sampled support inside that slice), not from refoliation covariance
and projective consistency by themselves.

## Continuous relaxation of the classical diagonal

| CSG family | Quantum mixture at NPT onset | Global diagonal L1 change | Classical mass of target endpoint |
|---|---:|---:|---:|
| percolation_0.2 | 0.00277233 | 0.00415004 | 0.0279082 |
| percolation_0.7 | 0.00533524 | 0.00796871 | 0.021073 |
| percolation_1.4 | 0.00115098 | 0.00172471 | 0.0053418 |
| generic_positive | 0.00749284 | 0.0111754 | 0.0380118 |

Only a 0.115% admixture is needed for the percolation-1.4 family, changing the
global singleton diagonal by L1 distance 0.172%.  This is globally small partly
because the selected endpoint is rare: its classical mass is 0.534%.  The
result is therefore an existence proof and a mechanism locator, not evidence
that macroscopic quantum behavior is already large.
