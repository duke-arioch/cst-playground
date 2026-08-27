# Raw support-carrier boundary-Q lift gate

## Verdict

**The selected phase-zero comparison has a complete raw lift, provided the
bounded newborn label is part of the append domain.**

A fixed neutral or cone state reaches only an accessible subspace: rank 66 in
the conditioned four-sector tower and rank 68 after adding the missing-`A`
sector required by unlabelled full-top exchange.  The two pure controls trade
causal covariance against associator covariance and neither is fundamental.

When the newborn label is resolved instead of preselected, every
parent-plus-newborn domain is a full 72-dimensional copy of the child carrier.
Closing the five-sector orbit `(A,F,P,Q,R)` gives an exact

```text
Q_raw : C^360 -> C^72
```

coisometry.  It has zero residual for all three exact affine causal actions
and all six nontrivial associator generators.

Every conditioned policy, including the resolved-newborn law restricted to a
chosen newborn state, reduces exactly to

```text
Q = [(1/2) I3, (sqrt(3)/2) I3].
```

Their raw covariance results are:

| context/policy | rank | causal residual | associator residual | causal | associator |
|---|---:|---:|---:|---|---|
| conditioned_four_neutral | 66 | 1.000e+00 | 0.000e+00 | False | True |
| conditioned_four_cone | 66 | 2.576e-01 | 4.259e-01 | False | False |
| conditioned_four_resolved_newborn | 72 | 0.000e+00 | 0.000e+00 | False | True |
| unlabeled_five_neutral | 68 | 1.000e+00 | 0.000e+00 | False | True |
| unlabeled_five_cone | 68 | 8.327e-16 | 3.987e-01 | True | False |
| unlabeled_five_resolved_newborn | 72 | 0.000e+00 | 0.000e+00 | True | True |

Passing both families: `['unlabeled_five_resolved_newborn']`.

## The K_t state segment

On the passing raw functor, the coherent effect has rank 72 and the fully
recorded effect has rank 360.  Their fixed-block segment remains positive and
exactly covariant:

| t | minimum eigenvalue | maximum eigenvalue | rank | covariance residual |
|---:|---:|---:|---:|---:|
| 0.0 | 2.000e-01 | 2.000e-01 | 360 | 0.000e+00 |
| 0.5 | 1.000e-01 | 6.000e-01 | 360 | 0.000e+00 |
| 1.0 | -9.373e-16 | 1.000e+00 | 72 | 0.000e+00 |

Composition and covariance therefore do **not** select an endpoint.  They
select the law and leave the state.

## Interpretation

The four-sector construction is conditional on the old full top `A`; its
sector set is not closed by the exact `A <-> F` symmetry even when the internal
map is perfect.  The five-sector completion removes that provenance artifact.

The decisive distinction is between a **law** and a **state**.  The append law
accepts a bounded newborn label and is fully covariant.  Neutral, cone, and
intermediate `K_t` choices are states on that register.  Preselecting one while
constructing the law caused the earlier neutral-versus-cone incompatibility.

This is also the precise form of the database-log intuition: a birth is not an
untyped spacetime point.  It is an append carrying a finite operation payload;
the causal carrier records how that payload composes.  The payload remains
bounded, so this does not introduce an unbounded history archive.

The raw boundary functor is now available for the deferred D4 durability
test.  That test should transport the whole `K_t` state segment and ask whether
dynamics preserves it or selects a state, rather than fitting another phase.
