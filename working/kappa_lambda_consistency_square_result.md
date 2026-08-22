# Kappa-lambda consistency square

## Unique curvature read

For a projective covector `ell: Z3^2 -> Z3`, weight the collective qutrit effects
by the heat kernel:

```text
M_h(x,lambda;ell) = 3 p_x(ell(h)) E_h(lambda),
x = kappa t.
```

Exactly one of the four projective directions gives a normalized POVM for
nonuniform curvature weights:

```text
ell = (1,2),
```

with worst completeness residual `2.22e-16`. The other three directions have
worst residual `1.0`. They form one `S3` orbit, while `(1,2)` is the unique
projective direction fixed by the full theta-path `S3` action.

Equivalently, only the `(1,2)` fibres partition the nine phase-frame projectors
into three complete orthonormal bases. This is why arbitrary heat weights on
the three flux values preserve identity.

## Kinematic and Bell gates

For the selected direction:

```text
theta covariance residual       8.09e-17
archive Bell-factor residual    5.55e-16
minimum effect eigenvalue       nonnegative
```

Thus curvature weighting, qutrit covariance and the retained-record archive
split coexist exactly. The square selects the embedding of the scalar curvature
read into `Z3^2`, not a value of `kappa` or `lambda`.

## Subdivision of the explicit Lueder instrument

Two faces of scales `0.3` and `0.7` were composed, their `Z3^2` outcome labels
added, and the coarse effects compared with the same one-parameter family at
scale `1.0`. The best affine output `lambda` and residual are:

| input `lambda` | best output `lambda` | closure residual |
|---:|---:|---:|
| 0 | 0 | `8.33e-17` |
| 0.25 | 0 | `0.0111996` |
| 0.50 | 0 | `0.0449939` |
| 0.75 | 0 | `0.101742` |
| 1 | approximately 0 | `0.183197` |

The forward/reverse order defect remains below `4.59e-10` and is at machine
precision away from the rank-deficient endpoint. Therefore the failure is not
path ordering or Bell causality. The coarse effects simply leave the affine
`lambda` family.

## Verdict

The coupled gate makes one exact selection and one exact rejection:

1. curvature must couple through the unique `S3`-fixed covector `(1,2)`;
2. the current Lueder one-parameter quantum family is not closed under
   heat-kernel subdivision for any tested positive `lambda`.

This is scoped to the explicit Lueder retained-record realization. It does not
rule out a different pure covariant instrument with the same effects. Nor does
the best-fit value near zero establish a flow `lambda -> 0`, because the
remaining operator residual is nonzero.

The next exact gate is to decompose that residual into `S3`-covariant operator
sectors and measure the minimal subdivision-closed extension. If the generated
dimension stays small, it defines a genuine finite RG flow. If it expands to
the full qutrit operator family, exact locality leaves either `lambda=0` or a
different Stinespring instrument as the remaining options.

## Reproduction

```text
python working/kappa_lambda_consistency_square.py
```

Machine-readable output is in `kappa_lambda_consistency_square.json`.

