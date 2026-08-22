# Finite classical-CSG versus Minkowski interval gate

## Question

Does positivity and exchangeable uniform-subset growth constrain the joint
relation/link statistics of classical sequential growth strongly enough to
exclude the four-dimensional Minkowski target?

The answer separates into three levels. Matching only two ensemble moments is
possible. Matching the complete finite distribution is strongly disfavored.
An exact triangular identity then gives a finite bare-growth obstruction.

## Exact finite moment map

All naturally labelled causets through `N=7` were enumerated:

```text
1, 2, 7, 40, 357, 4824, 96428.
```

For any supplied nonnegative CSG couplings `t_0,...,t_6`, every state
probability and every expectation is evaluated without growth sampling. Total
probability remains one to machine precision. An independent 120,000-history
raw-subset sampler agrees with exact relation and link densities within
`0.00044`.

Let `R` be the number of related pairs and `L` the number of covers. The linear
densities are `E[R]/binom(N,2)` and `E[L]/binom(N,2)`; their ratio is the
aggregate empty-interval fraction. This is kept distinct from `E[L/R]`.

## Why two moments are insufficient

The sampled 4D Minkowski target at `N=7` is

```text
relation density = 0.10027,
link density     = 0.09594.
```

Transitive percolation tuned to the relation density has link density
`0.08657`. Nevertheless a general positive CSG sequence matches both target
moments essentially exactly. Its couplings are pathological:

```text
t_0 = 1,
t_1,t_2,t_3 approximately 1.5e-8,
t_4 = 0.00110,
t_5 = 0.05955,
t_6 = 0.14340.
```

It counterfeits the averages by mixing almost empty and dense histories. Its
per-causet empty-interval statistic is `0.374`, versus Minkowski `0.732`, and
its full joint-distribution TV is `0.672`. Therefore an attempted no-go based
only on `(E[R],E[L])` fails.

## Complete joint distribution

The exact CSG distribution of `(R,L)` was fitted to a 200,000-sample Minkowski
histogram. The Minkowski split-sample TV floor is `0.00701`.

```text
model                         TV to Minkowski
transitive percolation          0.27586
two-moment counterfeit          0.67214
best Hellinger-optimized CSG     0.12686
best direct-TV CSG               0.08864
```

The direct-TV result is stable across eight starts to about `10^-6` and remains
`12.64` times the split-sample noise. The optimizer is numerical, so this is
strong finite evidence rather than a proof of the global optimum.

## Triangular diagonal obstruction

There is an exact statement that avoids global optimization. If a final causet
has `R=L`, every newborn precursor is an antichain. Hence each birth factor is

```text
lambda(varpi,varpi)=t_varpi.
```

Consequently

```text
P(R=L=k)/P(R=L=0)=F_k(t_1,...,t_k),
```

where `F_k` is a known integer polynomial, linear in `t_k`, and otherwise uses
only earlier couplings. The six diagonal ratios therefore reconstruct
`t_1,...,t_6` recursively with no fitting freedom.

The Minkowski diagonal gives positive reconstructed couplings

```text
(t_1,...,t_6) =
(0.042467, 0.013095, 0.007366, 0.007222, 0.010569, 0.034566).
```

The remaining common-normalization equation then fails:

```text
target P(R=L=0)    = 0.250324,
CSG prediction     = 0.219187,
residual           = -0.031137.
```

A 5,000-replicate correlated multinomial bootstrap propagating every diagonal
bin through the reconstruction gives residual range

```text
[-0.03183,-0.03043]
```

at the reported 99.9% quantiles; all replicates have negative residual. Thus
no bare positive CSG law at `N=7` reproduces the sampled Minkowski diagonal
probabilities within their statistical uncertainty.

## Scope boundary

This is a finite bare-growth obstruction, not yet the desired continuum
classical-CSG no-go. The first seven sequential births are not distributed like
a uniformly selected seven-element induced subcauset of a much larger causet.
The continuum tests use the latter. A general CSG law need not remain within
the same CSG family under random thinning.

What is established is:

```text
bare positive CSG = exact N=7 Minkowski law: excluded;
smooth positive CSG repair after large-N thinning: numerically unsupported;
all positive CSG after arbitrary large-N thinning: not excluded.
```

The sharp next step is therefore to classify random-thinning closure of
positive CSG laws. If the only thinning-stable/projective sequences are the
geometric couplings `t_k=s^k`, then the finite diagonal obstruction and the
already observed TP interval failure combine into a genuine classical fixed-
point obstruction. If non-geometric thinning-stable sequences exist, their
renormalization map becomes the remaining classical search space.

## Reproducibility

- `finite_csg_interval_region.py/json`: exact census and two-moment test.
- `finite_csg_joint_histogram.py/json`: full `(R,L)` distribution fit.
- `finite_csg_tv_refinement.py/json`: direct-TV refinement.
- `finite_csg_diagonal_certificate.py/json`: triangular normalization witness.

