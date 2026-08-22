# Constructive coherent-MPO rank lower-bound attempt

## Question

Can the stable constructive bond-nine failure be upgraded to a proof that
every positive coherent completion has canonical MPO bond at least ten?

## Premortem rule

A failed rank-constrained search is not a no-go. A valid pass must be an
affine, convex-dual or exact-algebraic certificate applying to every feasible
completion. The rank is measured only in the already selected canonical
newborn-insertion (Lehmer) coordinate.

## 1. Positivity-forced facial reduction

The constructive one-diamond target is the rank-one matrix of ones. For a PSD
Gram matrix, its null vector `(1,-1)` must pull back to actual kernel vectors.
Propagating this through both overlapping windows gives

```text
four proposed global kernel vectors
independent kernel rank                         3
remaining PSD support dimension               21.
```

After imposing unit diagonal, window agreement, both local constructive
kernels, reflection, and these forced kernels, the exact affine face has

```text
symmetric variables                           300
constraint rank                               199
affine dimension                              101
linear residual                          3.55e-15.
```

Thus the constructive cone is not a nearly unique point missed by the
optimizer; it has substantial invisible freedom.

## 2. Fixed-compression certificate

If matrices `A,B` could be found such that `A X B` were a fixed full-rank
`10x10` compression of every canonical unfolding `X`, then
`rank(X) >= 10` would follow immediately.

No such certificate appears in the common-kernel or fixed-coordinate family:

```text
common right kernel of all affine variations    0
common left kernel of all affine variations     0
best fixed-coordinate compression rank          1
parity-block additive fixed rank                 1.
```

The transpose-parity split was checked separately. Its symmetric block gives
rank one and its antisymmetric block gives no fixed compression. This
certificate family therefore does not prove the desired bound.

## 3. Exact-linear audits of the observed rank-nine kernels

Three independent rank-nine stationary points define three seven-dimensional
right kernels. Freezing each kernel converts the remaining completion problem
to linear algebra on the exposed face. All three are inconsistent even before
positivity:

| Search seed | Best exact-linear residual | Kernel excluded? |
|---:|---:|---:|
| 0 | `2.73e-4` | yes |
| 1 | `1.25e-3` | yes |
| 2 | `8.91e-4` | yes |

The planes are related but not identical: their largest pairwise principal
angles are `3.82`, `3.91`, and `5.43` degrees. Hence this excludes a family of
nearby false basins, not one accidental optimizer kernel. It still does not
cover the full Grassmannian of seven-planes.

## 4. Exact correction: affine rank nine exists

The original dimension count used the ambient `36x16` matrix space. That is
wrong here: transpose symmetry confines every unfolding to a `21x10`
symmetric block and a `15x6` antisymmetric block. Exact rational reduction
gives affine rank 199 and dimension 101. In the correct block-diagonal ambient
space the rank-nine variety has minimum codimension 94 at split `7+2`, so its
expected intersection dimension is seven. The observed `6+3` stratum has
codimension 96 and expected dimension five.

After stronger equality polishing, both strata contain machine-precision
affine solutions:

| Parity split | Equality residual | Minimum eigenvalue | Status |
|---:|---:|---:|---|
| `6+3` | `8.88e-16` | `-0.0579` | exact affine, non-PSD |
| `7+2` | `2.00e-15` | `-0.0523` | exact affine, non-PSD |

Therefore there is no affine/determinantal obstruction at bond nine.
Determinantal-ideal elimination cannot prove an `M9` no-go because the ideal
genuinely has solutions. The obstruction, if real, is positivity alone.

All seven parity splits were searched with positivity. None passed in the
one-start census; their best gate residuals range from `1.51e-4` to `7.23e-4`.
Six exact `6+3` affine samples have minimum eigenvalues between `-0.0463` and
`-0.0795`. No shared negative principal minor appears through order six, so
the PSD defect is collective rather than a two-history correlation violation.

## Decision

```text
global constructive rank >= 10 proved             NO
constructive affine rank-nine point exists         YES
positive constructive rank-nine point exists       NOT FOUND
determinantal elimination can prove the no-go       NO
M9 constructive no-go certified                   NO
```

The earlier proposed exact route has been falsified, not merely exhausted.
The remaining proof-grade question is semialgebraic feasibility of the PSD
cone on the rank-nine variety. That requires an SOS/Positivstellensatz or
interval-global certificate, or an explicit positive completion.

Reproduction:

```text
python working/constructive_mpo_rank_lower_bound.py
python working/constructive_rank9_kernel_linear_audit.py
python working/constructive_rank9_kernel_comparison.py
python working/constructive_exact_determinantal_gate.py
python working/constructive_rank9_psd_witness_scan.py
```
