# Full-core coherent `GL(2,3)` covariance obstruction theorem

> **Subsequent resolution (D55/C58).** The minimum intrinsic jointly covariant
> carrier has 24 characters and an Abelian five-sector commutant. The minimum
> covariant enlargement preserving the whole C57 tensor frame has 241
> characters. See `minimal_joint_covariant_coherent_carrier_theorem.md`.

## Verdict

The direct `M4 tensor M4` lift tested in C57 is faithful to all six Abelian
holonomy directions but is not covariant under the programme's internal
`GL(2,3)` decoration-basis changes. It is therefore a coherent carrier only
relative to a supplied decomposition and orientation of `F3^2`, not an
intrinsic full-core carrier.

This is a premise correction, not a no-go for coherent decorated CST.

## Character-set criterion

For one scalar decoration component, the four-line `K_(2,4)` carrier has
character set

```text
C={(1,1,1),(0,1,1),(0,0,1),(0,0,0)} subset F3^3.
```

The C57 candidate for `G=F3^2` uses the 16 weights

```text
S=C x C subset F3^3 + F3^3.
```

These weights are distinct and span the complete six-dimensional dual
holonomy space, so the representation is faithful. Faithfulness, however, is
not internal-coordinate covariance.

Let `A in GL(2,3)` mix the two decoration components. Its contragredient
action sends the character set to `A^(-T)S`. Because the holonomy group is
Abelian and all 16 weight spaces are one-dimensional, a projective unitary
intertwiner exists exactly when

```text
A^(-T)S = S+t                                      (1)
```

for one common character `t`. The translation is the allowed overall
holonomy-dependent projective phase; no more general unitary can avoid the
weight-set condition.

## Exact exhaustion

Zero belongs to `A^(-T)S`. If (1) holds, `t` must therefore be the negative of
one of the 16 elements of `S`. Testing those 16 translations for each of all
48 matrices is exhaustive.

Exactly two matrices pass:

```text
((1,0),(0,1))   identity,
((0,1),(1,0))   exchange of the selected components.
```

The other 46 fail. The histogram of the largest possible intersection
between the transformed set and any projective translate is

```text
best overlap  3  4  5  7  8  16
matrices      4 18  8 12  4   2.
```

Two simple controls already expose the problem:

```text
elementary shear ((1,1),(0,1)): best overlap 7/16,
one-component sign change:      best overlap 8/16.
```

The defect is therefore structural rather than small.

## Correction to C57

C57 remains valid as a conditional classification after an internal
decoration frame is supplied. Relative to that frame:

- the 55 diagonal-`S4` phase-orbit effects form a noncommutative operator
  system;
- their raw positive-square-root branches fail strict independent-branch
  refoliation at every positive sharpness;
- their four-sector center is an informative refoliating quotient.

The following stronger statements are withdrawn:

- `M4 tensor M4` is the intrinsic coherent carrier of the full `F3^2` core;
- its four `S4` isotypic sectors define a basis-independent physical
  interface;
- multiplicity-basis blindness on that chosen carrier is the immediate next
  candidate axiom.

The missing covariance acts before those questions. Unless a physical
decoration frame is independently supplied, the carrier itself must first be
replaced.

## What remains possible

This theorem does not exclude a covariant coherent carrier. The regular
character carrier

```text
l2((F3^2)^3), dimension 9^3=729,
```

is an immediate upper bound and carries the complete natural permutation
action. Smaller covariant character sets may exist. Determining the minimum
requires closure under both:

1. internal `GL(2,3)` mixing of decoration components; and
2. causal `S4` permutation of the four `K_(2,4)` branches,

allowing only common projective character translations.

That joint minimal-carrier classification was deliberately not solved in this
round. D55 subsequently solves it while preserving the distinction between
intrinsic minimality and frame continuity.

## Status

The exact implication is recorded as `D54 derived_contract`:

> Under the established full decoration-chart covariance, the C57
> tensor-square candidate is not intrinsic; it is admissible only with an
> added internal frame.

The gate flags C57's carrier premise while preserving its explicitly
frame-relative mathematics. It changes no result about the already-published
diagonal `F3^2` record in C56.

## Machine certificate

`support_full_core_coherent_gl2_covariance_gate.py` checks the six-dimensional
character rank, all 48 contragredient transformations, every exhaustive
projective shift, the exact two-element stabilizer, the shear and negation
controls, and the overlap histogram using finite-field arithmetic only.
