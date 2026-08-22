# Seven-coupling subdivision RG model

> **Superseded.** This was a useful premortem control, but its seven-dimensional
> chart combines three unrescaled outcome-label grades. The canonical RG chart
> closes exactly on `(C,Q,CQ)` in dimension three. The fixed-point controls
> survive after restriction, while the four `N_i` couplings do not; see
> `canonical_three_coupling_closure_result.md`.

## Question

Does the rank-seven plateau found in the subdivision census support a usable
effective theory space, with physical coordinates, a positivity domain and
identifiable fixed-point behavior?

## Coordinates and RG map

Write the nine qutrit effects as

```text
M_h(c) = I3/9 + sum_i c_i B_i(h),    h in Z3 x Z3.
```

The orthonormal tangent basis has seven coordinates:

```text
C, Q, CQ, N1, N2, N3, N4.
```

The first three are analytic microscopic structures: the `Z3` heat-kernel
curvature harmonic, the collective qutrit phase-frame read, and their product.
`N1,N2` are the two principal sequential-disturbance structures created by the
first subdivision; `N3,N4` are the two additional retained-memory structures
first required at the second layer. The basis inside each generated two-plane
is an operational principal basis, not a unique invariant choice.

With the inverse-of-two label rescaling appropriate to `Z3`, the block map is

```text
R(M)_h = sum_(a+b=-h) sqrt(M_a) M_b sqrt(M_a).
```

It is completely positive by construction and preserves POVM completeness.

## Positivity domain

The physical region is the seven-dimensional spectrahedron

```text
P7 = {c : I3/9 + sum_i c_i B_i(h) >= 0 for every h}.
```

Thus positivity is an exact finite set of nine `3 x 3` linear-matrix
inequalities. Its coordinate-axis sections are

```text
C   [-0.4082482905,  0.8164965809]
Q   [-0.2886751346,  0.5773502692]
CQ  [-0.2041241452,  0.4082482905]
N1  [-0.1674329699,  0.3348659399]
N2  [-0.2367859769,  0.4735719537]
N3  [-0.2360444561,  0.4720889122]
N4  [-0.3338172711,  0.6676345423].
```

The first three endpoints reduce to simple radicals; the last four depend on
the chosen principal basis.

## Closure strengthening

Eight affinely independent positive anchors were used to make 45 deliberately
off-grid convex mixtures. All `45^2 = 2,025` ordered pair compositions remain
inside the same rank-seven affine space with distance

```text
8.10e-16,
```

and the combined affine rank is still seven. Together with the previous 5,632
non-left-associated controls, this makes accidental trajectory-only closure
unlikely. It is still a numerical finite-set certificate, not yet a symbolic
proof for every point of `P7`.

## Distinguished fixed points

Three physically selected points close:

1. The uniform point `U_h=I3/9` is fixed exactly.
2. The flat scalar projector onto the zero-curvature fibre is fixed to
   `5.55e-17`.
3. The flat sharp qutrit basis is fixed after the canonical `Z3` doubling-label
   rescaling, to `3.33e-16`. Without that relabeling its residual is `0.57735`,
   as expected.

The sharp qutrit read with uniform curvature is not fixed: even after label
rescaling its residual is `0.0740741`. This is a useful negative control and
again shows why the four generated couplings are needed.

These are distinguished fixed points, not yet an exhaustive algebraic census
of all fixed points in the full positivity body.

## Stability

At the uniform point the complete seven-dimensional Jacobian vanishes. The
largest numerical eigenvalue modulus is `8.50e-12`, with distance outside the
rank-seven span `2.36e-16`. Analytically, for
`M_h=I3/9+epsilon X_h`, completeness gives `sum_h X_h=0`; the linear terms in
the convolution are proportional to `sum_a (X_a+X_{-h-a})` and cancel. Hence
the uniform point is superattractive: all seven perturbations begin at
quadratic order, with no linear relevant or marginal directions.

The flat points lie on the boundary, so a full two-sided Jacobian would include
unphysical directions. One-sided physical perturbations give:

```text
flat scalar:
  curvature width       x 1.999999  (relevant)
  qutrit read            x 0.000001  (quadratic/irrelevant)

flat sharp basis:
  curvature width       x 1.825741  (expanding and direction-mixing)
  soften qutrit read     x 1.999999  (relevant)
```

The scalar curvature result is the exact heat-mode law `r -> r^2`: near the
flat point `r=1`, its inward deviation doubles, whereas near the uniform point
`r=0` it is quadratic.

## Verdict

The earlier obstruction has become a concrete finite effective model. The
microscopic two-parameter coupling is not stable, but its minimal tested
subdivision completion is a seven-coupling positive qutrit POVM theory. Its
uniform phase is strongly attractive, while the flat scalar and flat sharp
phases are boundary critical points with relevant directions.

The next sharp gate is an analytic closure characterization: identify the
linear identities defining this seven-plane inside the 13-dimensional
`S3`-covariant space and prove that the square-root convolution preserves them.
After that, a complete fixed-point census inside `P7` is well posed.

## Reproduction

```text
python working/seven_coupling_rg_flow.py
```

Machine-readable output is in `seven_coupling_rg_flow.json`.
