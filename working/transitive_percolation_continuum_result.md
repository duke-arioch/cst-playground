# Transitive-percolation continuum and archive-scaling gate

## Verdict

The minimal transitive-percolation geometry has a genuine running continuum
trajectory, but the resulting continuum is not presently supported as a
literal Minkowski sprinkling. The four-dimensional trajectory has a striking
low-order Minkowski-like window, yet the more discriminating interval-abundance
profile drifts toward an excess of links at larger `N` and observation size.

At the same time, the continuum trajectory produces the first nontrivial,
covariant geometry--decoration running relation in the funnel:

```text
p(N)             = Theta(log N / N),
E[m | m>0]       = Theta(log N),
1-theta(N)       = Theta(1/log N)  at fixed coarse star mode,
q(N)=p(1-theta)  = Theta(1/N).
```

The last combination is exactly the single parameter visible to the unread
`M9` archive.

## Premortem-controlled question

Matching only the ordering fraction would be circular: it is the quantity used
to tune `p`. The gate therefore separates two claims:

1. **continuum:** after random thinning to fixed observation size, intrinsic
   finite-order distributions converge along a running `p(N)`;
2. **manifoldlike continuum:** those limiting distributions agree with Poisson
   sprinklings into Minkowski Alexandrov intervals.

The second claim was tested with observables not used in the tuning: exact
height, exact Dilworth width, interval-size abundance and unlabeled three- and
four-point order distributions.

## Analytical fixed-`p` result

For two labels separated by `ell`, failure of both a direct bond and every
two-step path has probability

```text
(1-p)(1-p^2)^(ell-1).
```

Summing this upper bound on unrelated pairs gives

```text
E[r_N] >= 1 - 2(1-p)/(p^2(N-1)),
```

where `r_N` is the ordering fraction. Hence every fixed `p>0` becomes chainlike,
`r_N -> 1`. A nondegenerate continuum requires `p(N)->0`.

## Continuum trajectories

The Myrheim--Meyer Minkowski ordering fraction is

```text
r_d = Gamma(d+1) Gamma(d/2) / [2 Gamma(3d/2)],
```

giving `r_2=1/2`, `r_3 approximately 0.2286` and `r_4=1/10`. For each target,
`p(N)` was independently tuned at

```text
N = 128, 256, 512, 1024.
```

The resulting values are

| `d` | `p(128)` | `p(256)` | `p(512)` | `p(1024)` | `R^2` for `Np=a log N+b` |
|---:|---:|---:|---:|---:|---:|
| 2 | 0.074585 | 0.042847 | 0.026001 | 0.015015 | 0.9912 |
| 3 | 0.043579 | 0.026001 | 0.015259 | 0.008911 | 0.9980 |
| 4 | 0.028442 | 0.018188 | 0.010620 | 0.006470 | 0.9941 |

For `d=4`, targeted large-`N` checks add

```text
p(2048)=0.00366710,
p(4096)=0.00207808.
```

Across all six sizes the fit is

```text
N p(N) = 1.4058 log N - 3.1936,    R^2=0.99830.
```

This reproduces and sharpens the continuum trajectory studied by Rideout and
Sorkin. Their canonical coarse graining is uniform random selection of an
induced subcauset; they found evidence that fixed finite-order probabilities
approach nontrivial limits while `p` runs to zero. See
[arXiv:gr-qc/0003117](https://arxiv.org/abs/gr-qc/0003117).

## Minkowski comparison

The sprinkling generator was independently validated against the analytical
ordering fractions in dimensions 2, 3 and 4; the maximum discrepancy was
`0.0018`.

At fixed observation size `m=40` and `N=1024`:

| target | height ratio | width ratio | interval-profile TV | 4-order TV |
|---:|---:|---:|---:|---:|
| `d=2` | 0.610 | 1.367 | 0.188 | 0.252 |
| `d=3` | 0.831 | 1.034 | 0.137 | 0.070 |
| `d=4` | 0.975 | 0.919 | 0.039 | 0.033 |

The initially impressive `d=4` result survives independent seeds at small
observation sizes but not as exact manifoldlikeness. At `N=1024`:

| observation size | `d=4` interval TV | Minkowski/Minkowski noise | `d=4` 4-order TV | noise |
|---:|---:|---:|---:|---:|
| 24 | 0.022 | 0.008 | 0.037 | 0.032 |
| 40 | 0.038 | 0.009 | 0.038 | 0.015 |
| 64 | 0.073 | 0.008 | 0.044 | 0.009 |
| 80 | 0.103 | 0.006 | 0.048 | 0.007 |

The `d=2` four-order discrepancy stays near `0.24--0.25`, compared with a
noise floor near `0.02`, at every tested observation size.

The decisive large-`N`, `d=4` validation gives

| `N` | `m` | 4-order TV | interval TV | height ratio | width ratio |
|---:|---:|---:|---:|---:|---:|
| 2048 | 40 | 0.028 | 0.046 | 0.944 | 0.939 |
| 2048 | 80 | 0.029 | 0.095 | 0.938 | 0.923 |
| 4096 | 40 | 0.023 | 0.078 | 0.893 | 0.963 |
| 4096 | 80 | 0.029 | 0.104 | 0.886 | 0.957 |

Thus small suborder abundances look persistently four-dimensional, but the
interval profile becomes increasingly link-dominated. At `m=40`, the
zero-interior fraction reaches `0.904` at `N=4096`, compared with approximately
`0.824` for a 4D Minkowski sprinkling.

The honest conclusion is:

```text
nontrivial continuum evidence:       PASS,
literal Minkowski manifoldlikeness:  NOT SUPPORTED,
interesting 4D low-order window:     PASS.
```

This is evidence against, not a theorem excluding, a manifoldlike limit. Much
larger `N` could still change the interval trend, but the present drift is in
the wrong direction and is well above the measured sampling noise.

## Bell-local geometry--archive running

Let `m` be the number of maximal parents of a newborn precursor: equivalently,
the newborn Hasse-star arity. This is precisely one of the Bell-local CSG
variables, so it supplies a physical block size without using birth labels.

For the isotropic `F_3^2` edge law, every nontrivial Fourier character has

```text
c = (9 theta - 1)/8.
```

The total newborn mark is the sum of its `m` edge marks, hence its nontrivial
mode is exactly `c^m`. Choose a scalar retained star mode

```text
A = E[c^m | m>0].
```

On the `d=4` trajectory the measured parent count is

```text
E[m | m>0] = 0.5942 log N - 0.6237,    R^2=0.99894,
```

and is even more tightly related to the geometric running:

```text
E[m | m>0] = 0.4224 Np + 0.7275,       R^2=0.99954.
```

Solving the exact empirical equation for fixed `A=1/2` gives

| `N` | `theta(N)` | `N p(1-theta)` |
|---:|---:|---:|
| 128 | 0.7437 | 0.933 |
| 256 | 0.7744 | 1.051 |
| 512 | 0.7982 | 1.098 |
| 1024 | 0.8222 | 1.178 |
| 2048 | 0.8384 | 1.214 |
| 4096 | 0.8527 | 1.254 |

Asymptotically, fixed nonzero `A` requires

```text
1-theta = Theta(1/log N).
```

Combining this with `p=Theta(log N/N)` yields

```text
q = p(1-theta) = Theta(1/N).
```

This is structurally significant because the previous selector theorem proved
that the unread `M9` channel sees exactly `q`, not `p` and `theta` separately.
The continuum condition converts that archive identifiability degeneracy into
a natural finite-density law: `Nq` approaches an order-one value. A simple
`C+B/log N` extrapolation gives `C approximately 1.70` for `A=1/2` and
`C approximately 3.78` for `A=1/4`.

## Assumption ledger

- **Derived analytically:** fixed `p>0` is chainlike; the star character is
  `c^m`.
- **Measured robustly:** `p~log N/N`, `m~log N`, and `m~Np` on the tuned `d=4`
  trajectory.
- **New physical renormalization condition:** hold a nonzero scalar star mode
  `A` fixed.
- **Not selected:** the value of `A`, hence the coefficient of `q~C/N`.
- **No gauge artifact:** `m` is Bell-local precursor data; no birth-index block
  length is used.
- **Quantum interpretation:** the local total-mark read may uniformize while
  the coherent `M9` archive still retains the fine information, as established
  by the retained-information tests.

## Consequence for the toy model

The factorized extremal marked model is now much more constrained:

```text
geometry coupling       p(N) ~ log N/N,
edge zero bias          theta(N) -> 1 as 1/log N,
archive-visible rate    q(N) ~ C/N,
coherent archive        fixed M9,
local continuum read    finite order-one star mode A.
```

But the geometry still misses the Minkowski interval profile. The next useful
gate is therefore narrow: classify Bell-causal, incidence-conserving couplings
of the newborn Hasse-star Fourier mode to the CSG weight, and test whether any
such local deformation repairs interval locality without reopening forbidden
cycle-memory backreaction or destroying the `q~1/N` continuum scaling.

## Reproduction

```text
python working/transitive_percolation_continuum_gate.py
python working/transitive_percolation_manifold_validation.py
python working/transitive_percolation_largeN_validation.py
python working/continuum_archive_scaling.py
python working/continuum_scaling_plot.py
```

The corresponding JSON files and `continuum_criticality_summary.png` are in
`working/`.

