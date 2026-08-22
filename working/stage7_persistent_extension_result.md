# Exact stage-7 extension: the delayed backreaction branch passes

## Result

The persistent uniform-baseline stage-6 profile has an exact rational extension
through stage 7.  The construction fixes its 203 earlier class values and
solves the 1,419 new class coefficients against every register-aware locality
and linear sewing equation.

The trivial extension, setting all new coefficients to zero, fails 47 rows.
Exact sparse elimination instead gives

```text
unknown stage-7 class values       1,419
independent pivots                 1,381
affine extension dimension            38
maximum pivot-row width                23
```

Setting the 38 free coordinates to zero produces one explicit rational
representative.  It has only 28 active classes and the coefficient histogram

```text
-2 :  1 class
-1 : 16 classes
+1 : 10 classes
+2 :  1 class.
```

The simplicity of this representative is useful, but it is not yet a selection
principle: the affine extension is 38-dimensional and the free-zero section
depends on the chosen elimination coordinates.

## Exact gates

The representative passes all required finite-horizon gates:

```text
read-locality residuals                         0
linear sewing residuals                         0
spacelike two-birth comparisons             4,464
linear/quadratic/cubic sewing violations         0
maximum polynomial residual numerator            0.
```

Because every local factor is `I + epsilon f H`, with `||H||=1` and
`max |f|=2`, there is a strict positive interval

```text
|epsilon| < 1/2.
```

Parent normalizers are positive convex sums of the same factors, so the
normalized effects are positive and complete throughout that interval.

## Operational response

At the conservative control point

```text
epsilon = 1/4,
<H> = -1/2
```

the exact geometry audit through stage 7 gives

```text
responding parent classes                       13
responding cylinder outcomes                    38
maximum absolute probability shift            1/44
maximum relative probability shift              1/4
maximum unread-outcome leakage                    0
maximum normalization residual                    0.
```

Thus the effect is not a vanishing numerical curiosity: some local growth
probabilities move by 25% relative to the uniform background while every
outcome lacking the joint archive read remains exactly unchanged.

## Meaning

This is the first explicit construction in the current program that is, over
more than one nontrivial horizon,

```text
positive,
register-aware Bell-local,
read-local,
completion-exchange covariant,
sequentially / generally covariant,
and genuinely quantum-to-geometric.
```

Its structure supports the delayed-transaction interpretation.  Backreaction
does not occur when the archive is first created.  It activates only after
later causal events create the required pattern of durable register incidences.
The qutrit archive then biases only cylinders that can jointly read it.

This does not yet establish an all-depth law.  Nor does the present gate select
the uniform scalar baseline, the coupling magnitude/sign, or a unique point in
the 38-dimensional extension family.  Those remain physical-selection
problems, not consistency failures.

## Next gate

There are two justified directions:

1. derive a compact intrinsic formula reproducing the 28-class representative
   (or a more symmetric point in the 38-dimensional family); and
2. test projective extension to stage 8 before calling the construction an
   all-depth dynamics.

The formula search should come first.  A structural rule in terms of core size,
boundary-incidence transport, and retained dependency profiles could make the
stage-8 test analytic or sparse.  Extending 38 arbitrary lookup parameters
would provide much weaker evidence.
