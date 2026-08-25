# Stage-8 persistence: three directions collapse to a line

## Decision

Stage-8 persistence is strongly selective but the nonlinear extension is not
finished.

At stage 7 the quadratic reader-incidence ansatz induces a three-dimensional
physical family. An exact quotient construction gives three intrinsic
class-function directions, all supported only on new stage-7 classes. A
20-point total-degree-three interpolation simplex has zero residual across all
4,464 inherited nonlinear sewing comparisons, so nonlinear sewing vanishes on
the entire three-parameter stage-7 family.

The exact stage-8 census contains

```text
unordered parent classes at stage 8                 2,315
intrinsic read classes through stage 8              15,934
new stage-8 intrinsic classes                       14,312
stage-8 read-locality rows                          54,264
stage-8 linear sewing rows                          67,000
total new-horizon rows                             121,264.
```

## Projective selection

Write the stage-7 family as

```text
f = f_compact + a d1 + b d2 + c d3.
```

Both large-prime rank calculations agree:

```text
rank of new-class columns                           14,031
rank after adjoining the three directions          14,033
projective direction dimension                           1
compact point extends?                                  no
some family point extends?                              yes.
```

Eliminating all 14,312 new variables leaves exactly two tail constraints. The
independently reconstructed rational rows agree between primes:

```text
b =  2
c = -2,
```

with `a` free. Thus the surviving target line is

```text
f_target(a) = f_compact + 2 d2 - 2 d3 + a d1.
```

This line has an explicit exact rational lift. Simultaneous elimination of its
base and tangent over `Q` gives

```text
unknown new classes                                 14,312
exact pivots                                        14,031
new linear extension dimension                         281
maximum pivot-row width                                 74
base linear residuals                                    0
tangent linear residuals                                 0.
```

The free-zero lift is actually integral. Its base has 392 active new classes
and `max |f|=9`; its tangent has 37 active new classes and `max |d1|=3`.

## What does not extend

The unchanged quadratic feature expressions do not pass stage 8. The compact
formula alone violates 4,411 new rows, and no value of `a` repairs the natural
continuation of the line. Therefore persistence requires new higher-stage
terms; simply reusing the stage-7 polynomial is false.

The exact free-zero rational lift is much closer. Across 68,417 new nonlinear
two-birth comparisons it violates only five. Symbolically in `a`, those five
residuals consist of

```text
three nonzero constant polynomials
two linear polynomials
common polynomial gcd = 1.
```

Consequently no value of `a` fixes the free-zero lift. The apparent candidate
`a=-1` removes two violations but leaves three. Some of the 281 genuinely new
linear extension directions must participate if a nonlinear stage-8 model is
to exist.

## Meaning

This is neither a completed pass nor a no-go. It is a substantial narrowing:

```text
stage-7 quadratic freedom            3 dimensions
stage-8 persistent target freedom    1 dimension
new stage-8 lift freedom           281 dimensions
observed nonlinear obstruction       5 comparisons.
```

Persistence is doing exactly the hoped-for selection work. It rejects the
convenient compact point and two physical directions, while leaving a sharply
specified line with exact rational linear lifts. The remaining question is
whether the five nonlinear residuals lie in the response image of the
281-dimensional new-stage kernel.

## Next gate

That gate has now been run. The Jacobian contributes one new independent
homogeneous constraint, but adjoining the five-obstruction vector raises the
rank once more. Both primes give ranks `14031 -> 14032 -> 14033`, and exact
rational elimination produces `0=1`. Thus no infinitesimal kernel repair exists
around the free-zero lift.

This is a local obstruction, not a global nonlinear no-go. The next gate is to
extract the exact left-cokernel combination responsible for the contradiction
and contract it with the full cubic sewing map on the affine extension space.
See `stage8_nonlinear_kernel_response_result.md`.

That follow-up is now decisive: the contracted full residual is the nonzero
constant `-1` on every affine extension direction. Thus the quadratic
one-mode branch is globally excluded at stage 8. The result and its precise
scope are recorded in `stage8_global_no_go_result.md`.

