# Cross-context boundary-Q and cone-evaluation gate

## Verdict

**Cross-context consistency removes the apparent new-physics phase.**

Resolve the earlier 6:18 shape split into its four marked sectors
`F,P,Q,R`, each containing six histories.  Apply the same normalized binary
comparison law in every context.  For three blocks the two composition routes
have coefficients

```text
left  ~ (1,z,z)
right ~ (1,z,z^2),      z=exp(-i phi).
```

Projective equality fixes the common output phase from the first component and
then requires `z=z^2`.  On the unit circle the unique solution is `z=1`, hence

```text
phi = 0 mod 2 pi.
```

The exhaustive control checks all 120 ordered
binary decomposition contexts of the four sectors.  Phase zero has maximum
cross-context and growth-square residuals
`2.544e-16` and
`0.000e+00`.  Every displayed
nonzero control fails by order one.  The conclusion also passes unequal
positive sector weights `(1,2,3,5)`, so it is a consequence of additive growth
weight, not the accidental 6:6:6:6 count.

## Constructive evaluation state

Inside the minimal no-record coisometric branch, the selected map is
constructed rather than separately postulated.  Let the 24 natural histories
carry the normalized positive cone vector

```text
|Omega> = (1/sqrt(24)) sum_h |h>.
```

Pairing with `Omega` and tensoring the common internal qutrit gives the
comparison coisometry.  On the four marked sectors its vector is
`(1/2,1/2,1/2,1/2)`; after combining `P,Q,R` it is exactly the previously
classified

```text
Q = [ (1/2) I3, (sqrt(3)/2) I3 ].
```

The corresponding kernels are normalized rank-one positive Gram matrices.
The multiplicity reflection exchanging `P` and `R` fixes `Omega`; the reflected
Gram form has minimum eigenvalue
`-1.415e-16`.  Thus the finite
reflection-positivity control passes.

There is an essential qualification.  Reflection positivity proves that this
state is allowed; it does not select its rank-one coherence.  At the same fixed
diagonal growth weights, every

```text
K_t = (1-t) diag(p) + t |sqrt(p)><sqrt(p)|,   0 <= t <= 1,
```

is positive and reflection invariant.  The controls at `t=0,1/2,1` have ranks
`4,4,1`.  Selecting `t=1` is automatic only after choosing the minimal
no-record coisometric boundary branch.  The retained-record branch remains a
different consistent global state/completion.

More generally, positive growth weights give
`Omega_h=sqrt(p_h/sum p)`.  Weight additivity makes the same composition square
commute on every decomposition.  What remains free is only the underlying
growth state if the CST dynamics have not fixed those weights—not an additional
relative phase in Q.

## Scope and consequence

This result lives in the same common-qutrit/multiplicity reduction as the
one-context classification.  The certified support associator remains active
on internal support-label orderings, but the current package supplies no
separate inter-object associator on shape multiplicity.  A scalar or common
output associator cannot repair a nonzero phase; a branch-dependent one would
be new comparison data.

Therefore a discrete Hartle--Hawking boundary condition is **not required for
the relative phase of Q**.  The prior U(1) was a single-context artifact.  A
global state question nevertheless remains: do later laws select both the
positive growth weights and the coherent-versus-recorded cone completion?  If
not, *that pair*, rather than the discarded Q phase, is the honest discrete
Hartle--Hawking datum.
