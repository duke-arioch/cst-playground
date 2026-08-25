# Stage-8 nonlinear kernel response: exact local obstruction

## Decision

The 281-dimensional new-stage linear kernel cannot perturbatively repair the
five nonlinear sewing failures of the exact free-zero lift.

This is an exact local obstruction, not a global nonlinear no-go.

## Gate

The calculation differentiates every new stage-8 nonlinear sewing coefficient
with respect to

```text
the 281 homogeneous new-stage extension directions
+ the surviving stage-7 line tangent a.
```

It retains derivatives of all 68,417 comparisons, including the 68,412 that
currently pass. Thus a proposed correction is forbidden from repairing the
five failures by creating first-order violations elsewhere.

The exact construction gives

```text
nonlinear comparisons                              68,417
raw symmetric-polynomial coefficients             205,251
nontrivial Jacobian equations                       67,686
nonzero obstruction coefficients                        5
linear-kernel equations                            121,264
combined exact equations                           188,950.
```

## Rank result

Both large primes independently give

```text
rank of linear extension constraints                14,031
rank after all nonlinear derivatives                14,032
rank after adjoining the obstruction vector         14,033
remaining homogeneous Jacobian dimension               281.
```

The obstruction therefore is not in the response image. Although 281
homogeneous tangent directions survive, none points toward cancellation of the
five-obstruction vector while preserving the clean comparisons.

An exact rational elimination confirms the modular diagnosis. After reducing
188,161 equations it reaches

```text
0 = 1.
```

The maximum exact pivot-row width remains only 74, so the contradiction is not
a numerical or dense-matrix artifact.

## Meaning

The attractive interpretation of the previous result must be narrowed:

1. stage-8 linear persistence genuinely selects the target line
   `f_compact + 2 d2 - 2 d3 + a d1`;
2. that line has exact rational linear lifts;
3. the simplest free-zero lift has five nonlinear failures;
4. neither the inherited line coordinate nor any infinitesimal combination of
   the 281 new-stage freedoms repairs them.

This makes a smooth continuation from the sparse lift impossible. It does not
exclude a disconnected finite solution elsewhere in the 281-dimensional
affine extension space, because cubic sewing equations can have solutions even
when Newton's equation at one point is inconsistent.

## Next gate

That gate has now been run. One original second-elementary-symmetric sewing
residual restricts to the exact constant `-1` on all 282 affine directions. It
has no linear, quadratic or cubic terms. Therefore the present quadratic
reader-current branch has a global stage-8 no-go; disconnected solutions are
also ruled out.

The obstruction lives specifically in the second-order sewing component. The
minimal motivated successor is therefore a new second-order operator channel,
`W_s=w_s[I+epsilon f_s H+epsilon^2 g_s K]`, rather than another scalar
first-order fit. See `stage8_global_no_go_result.md`.

