# Subdivision RG-closure census

> **Superseded as a physical RG count.** This file deliberately records the
> unrescaled diagnostic. Its `3 -> 5 -> 7` tower pools translation grades
> `1,2,0`. Applying the required inverse-of-two `Z3` label rescaling at every
> block gives exact canonical ranks `3 -> 3 -> 3`; see
> `canonical_three_coupling_closure_result.md`.

## Question

The `kappa-lambda` square showed that the original one-parameter quantum family
leaves itself under subdivision. Does repeated composition generate one or two
missing couplings, the full qutrit operator space, or a finite intermediate RG
manifold?

## Exact symmetry ceiling

For nine Hermitian qutrit effects transforming covariantly under the theta-path
`S3`, the combined outcome/operator invariant space has dimension 15. Imposing
POVM normalization leaves an affine tangent space of dimension

```text
13.
```

This is the complete symmetry-allowed ceiling against which the generated
subdivision family was compared.

## Generated ranks

Starting from the selected curvature direction `ell=(1,2)`, a deterministic
grid of heat scales and quantum sharpnesses gives the cumulative affine ranks

```text
microscopic family                 3
after one subdivision              5
after two subdivisions             7.
```

The first new layer lies `0.493961` outside the microscopic span; the second
lies `0.489321` outside the depth-one span. The failure of the old family is
therefore substantial rather than numerical leakage.

A smaller generic four-point generator set permitted all left-associated words
through six leaves. Its ranks are

```text
3, 5, 7, 7, 7, 7.
```

The hierarchy stabilizes at rank seven after two subdivision layers.

## Regrouping control

To ensure that left association was not hiding further directions, 5,632
non-left-associated composites were added, including `(ab)(cd)`,
`((ab)c)(de)`, its reverse grouping, and depth-two against depth-two products.
They lie inside the same rank-seven affine space with residual

```text
1.31e-15,
```

and the combined rank remains seven.

All generated families preserve POVM completeness to `2.00e-15` and theta
covariance to `3.89e-16`.

## Residual representation content

For a representative first subdivision, the part orthogonal to the microscopic
three-dimensional span decomposes under qutrit conjugation as

```text
trivial operator sector   49.1266%
sign operator sector      49.1266%
standard sector            1.7468%.
```

Thus the repair cannot be a single scalar renormalization of `lambda`. The
first missing structure contains both an even/dephasing component and an
orientation-odd coherent component, with a smaller standard contribution.

## Verdict

The favorable intermediate outcome occurs:

> Lueder subdivision does not preserve the microscopic three-coupling surface,
> but it closes on a seven-dimensional `S3`-covariant affine RG manifold rather
> than filling all 13 symmetry-allowed directions.

The present census therefore requires four additional effective couplings. It
is a finite candidate theory space, not a fixed one-parameter law and not an
uncontrolled full-qutrit expansion.

The next task is to extract a physically adapted basis for these seven
directions, compute the composition/RG map on its positivity domain, and find
its fixed points and relevant directions. The numerical span certificate is
not yet an analytic proof for every continuous parameter value, but the deep
word and regrouping controls make the finite closure highly constrained.

## Reproduction

```text
python working/subdivision_rg_closure.py
```

Machine-readable output is in `subdivision_rg_closure.json`.
