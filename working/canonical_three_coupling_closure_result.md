# Canonical subdivision closes on three couplings

## Decisive correction

The former `3 -> 5 -> 7` rank tower mixed different coarse-outcome coordinate
systems. A one-leaf effect, an unrescaled two-leaf effect and an unrescaled
three-leaf effect carry different translation grades under the unbroken
diagonal subgroup

```text
K = {(t,t) : t in Z3} = ker(ell),    ell=(1,2).
```

Their grades are respectively `1,2,0`. Pooling them in one outcome chart
creates four additional affine directions. They are blocking-coordinate
artifacts, not four new physical couplings.

The canonical inverse-of-two relabeling must be applied at every binary block:

```text
R(M,N)_h = sum_(a+b=2h) sqrt(M_a) N_b sqrt(M_a),
```

where `2=-1=2^(-1)` in `Z3`. With that relabeling, the measured ranks are

```text
microscopic layer       3
one canonical block     3
two canonical blocks    3.
```

The generated plane and the original affine span `(C,Q,CQ)` agree in both
directions to below `4.0e-15`.

## Translation grading theorem

Let `V_q` contain families satisfying

```text
M_(h+qk) = U_k M_h U_k*,    k in K.
```

If `M in V_q` and `N in V_r`, their unrescaled Lueder convolution lies in
`V_(q+r)`. This follows by shifting the two summed fine labels by `qk` and
`rk`: the coarse label shifts by `(q+r)k`, while every operator is conjugated
by the same `U_k`.

Thus two grade-one inputs produce grade two. Pulling the coarse label back by
multiplication by two returns grade two to grade one. The identity was checked
on generic positive qutrit POVMs to `3.46e-16`; it is also an immediate
algebraic consequence of covariance and functional calculus.

Inside the 13-dimensional normalized `S3`-covariant tangent space, each grade
sector has dimension five. The physical dynamics occupies a still smaller
three-dimensional subspace.

## Exact phase-frame ansatz

Define

```text
D_(x,y) = diag(omega^(x+y), omega^y, 1),
d = x-y.
```

Every canonically generated effect has exactly the form

```text
M_(x,y) = D_(x,y) A_d D_(x,y)*,
A_0 = a0 I + b0 J,
A_1 = A_2 = a1 I + b1 J,
```

where `J` is the all-ones `3 x 3` matrix. Completeness supplies the single
relation

```text
a0 + b0 + 2 a1 + 2 b1 = 1/3,
```

leaving exactly three independent real couplings. These are equivalently the
previous curvature direction `C`, qutrit-frame direction `Q`, and their
independent mixed direction `CQ`.

The numerical census gives maximum residuals

```text
same-flux fibre dependence     4.63e-16
span{I,J} form                 5.00e-16
d <-> -d reflection            2.64e-16.
```

## Symbolic closure proof

For a positive seed `A_d=a_d I+b_d J`, functional calculus gives

```text
sqrt(A_d) = u_d I + v_d J,
```

because `span{I,J}` is a commutative matrix algebra. Substituting general
reflection-even seeds for two independent inputs into the canonical block map
and reducing with `omega^2+omega+1=0` gives:

```text
same-flux identities     0 exactly
span{I,J} defects        0 exactly
reflection defect        0 exactly.
```

All tested closure identities vanish symbolically, not merely numerically.
The explicit output coefficients in `(a0,b0,a1,b1,u0,v0,u1,v1)` are recorded
in `canonical_three_coupling_symbolic.json`.

## Positivity domain

The eigenvalues of `A_d` are

```text
x_d = a_d              (multiplicity 2),
y_d = a_d + 3 b_d      (multiplicity 1).
```

Consequently positivity is exactly

```text
x0 >= 0, y0 >= 0, x1 >= 0, y1 >= 0,
(2 x0 + y0) + 2(2 x1 + y1) = 1.
```

Equivalently,

```text
(2x0, y0, 4x1, 2y1)
```

are four nonnegative numbers summing to one. The physical three-coupling
domain is therefore a tetrahedron.

## What survives from the earlier fixed-point analysis

The three distinguished fixed points remain valid after restriction to the
correct plane: uniform, flat scalar, and flat sharp qutrit basis (the last with
the canonical label rescaling). The uniform point has a zero three-dimensional
linearization and is quadratically attractive. At the flat scalar point,
curvature width is relevant with factor two while the qutrit read begins
quadratically. At the flat sharp point, softening is relevant with factor two
and curvature width is also expanding.

Statements about four additional `N_i` couplings or seven independent
irrelevant directions are withdrawn.

## Verdict

Canonical subdivision has a smaller and stronger closure than previously
claimed:

> The minimal affine completion is the three-coupling `(C,Q,CQ)` theory. Its
> positivity body is a tetrahedron, and its closure under the canonically
> rescaled Lueder convolution is exact.

That next task has now been completed: the exact fixed points are the uniform,
flat-scalar and flat-sharp points. The full numerical basin census makes the
uniform point the generic IR attractor; see
`canonical_rg_fixed_basin_result.md`.

## Reproduction

```text
python working/seven_plane_analytic_closure.py
python working/canonical_three_coupling_symbolic.py
```
