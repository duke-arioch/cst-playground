# Four-cylinder conditional-reference operator search

## Verdict

**FAIL** for this conditional-reference construction in the declared sparse
affine sector.

The conditional-reference-initialized, exactly polished DGC/public-null lift
has cylinder residual `3.182e-15`,
endpoint residual `0.000e+00`,
and DGC residual `0.000e+00`.

For `percolation_0.7`, the sign-specific Lanczos estimate is
`lambda_min = -4557.74452`.  This
gives `epsilon_PSD = 0.000219406769`
against the inherited `epsilon_NPT = 0.00183706423`, hence
threshold ratio **8.37286941**.  The required
condition is ratio `< 1`.

The weighted CGLS phase reached its iteration cap before exact convergence;
an independent unweighted polish then enforced the affine constraints.  This
is therefore a feasible primal construction, not a certified nearest point
and not a proof of global optimality.  Its failure rules out this construction,
not the full D4 affine sector.

## Premortem

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | The equality-constrained quadratic projection is derived analytically before the sparse solve. |
| 2. Observable well-defined | CLEAN | The verdict uses the sign-specific CSG-whitened operator eigenvalue and exact public cylinder effects. |
| 3. Smuggled assumptions | CLEAN | Frobenius proximity is labelled a search heuristic, not a dynamical postulate. |
| 4. Physical vs artifact | CLEAN | Constraint residuals and the independent Lanczos spectrum test the constructed operator, not CGLS behavior. |
| 5. Effect size | CLEAN | The adverse eigenvalue is normalized to the inherited D3 NPT threshold. |
| 6. Simplest alternative | CLEAN | Closeness to the conditional lift is not itself interpreted as physics; only feasibility and positivity matter. |
| 7. Falsifiability | CLEAN | A threshold ratio at or above one falsifies this primal construction. |

## Numerical scope

- D4 histories: 132283
- refoliation generators: 3
- candidate invariant orbitals: 96234
- sparse constraint entries: 1852620
- nonzero lifted edges: 1366365
- CGLS iterations: 6000
- exact-feasibility polish iterations: 4359
- Ritz residual at the adverse eigenvalue: 3.727e-25
