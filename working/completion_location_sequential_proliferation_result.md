# Sequential completion-location feedback gate

## Question

Does the unique stage-four compensated-cycle feedback direction remain a
one-parameter family after one further causal-set birth, so that a scalar beta
function can be defined without additional choices?

## Analytical reduction

Condition on one public cycle-completion location `c`. For each readable
second-step support orbit `o`, let `n_o>0` be its orbit multiplicity. Exact
completeness imposes the single equation

```text
sum_o n_o g_o = 0.
```

Consequently, if there are `k` readable support orbits, the allowed feedback
space has rank-one constraint and exact dimension

```text
nullity = k - 1.
```

The stage-four result was one dimensional only because `k=2`. Sequential
closure therefore requires `k=2` in every marked five-event history.

## Census

All physical automorphism orbits of first-step records `(completion location,
first support)` were enumerated for the two cyclic four-event parents. The old
H1 line is embedded explicitly in each five-event child, after which every
legal second precursor is tested for access through either its vertex charges
or the retained completion event.

Two symmetry quotients were audited:

1. retain the first newborn event as a public record;
2. forget its identity while preserving the completion event and old H1 line.

They give identical readable-orbit counts.

| second-step readable orbits `k` | feedback nullity `k-1` | history orbits |
|---:|---:|---:|
| 4 | 3 | 6 |
| 3 | 2 | 4 |
| 2 | 1 | 1 |

By parent:

```text
K2,2 histories:   readable counts 4,4,4,4,3,3
diamond histories: readable counts 4,4,3,2,3
```

The sole one-dimensional history is the diamond with completion location 3
and first support ideal 7. Its child has `dim H1=2`, while the old cycle can be
read only by second supports 15 and 31. This isolated branch does not establish
closure of the complete instrument.

## Decision

The stage-four one-parameter direction **does not close** under a second birth.
Ten of eleven physical history orbits admit two or three independent feedback
directions. Proliferation remains after forgetting the first newborn, so it is
not caused by retaining an unnecessarily fine public record.

This means there is no canonical scalar beta function for `epsilon`. Projecting
the enlarged kernel back onto the original direction would introduce a metric,
averaging rule or preferred support basis that is absent from the present CST,
conservation, locality and covariance postulates. Sequential kinematics still
selects neither magnitude nor sign.

The negative result is elementary rather than mysterious: one normalization
equation cannot select among a growing number of readable geometric outcomes.
That is the simplest explanation and the correct one.

## Premortem outcome

| check | status | note |
|---|---|---|
| analytical first | clean | `nullity=k-1` is exact |
| observable | clean | old H1 line, completion event and ideals are explicit |
| hidden blocking choice | clean | both record quotients tested; no return map imposed |
| artifact | clean | exact marked-poset automorphisms only |
| effect size | clean | integer nullities, not fitted drift |
| simplest alternative | clean | proliferation is normalization versus support count |
| falsifier | failed closure hypothesis | ten histories have `k>2` |

## Next internal gate

Before invoking an external action or continuum condition, impose global
two-birth naturality. Build one linear coefficient system over all marked
two-birth cylinders and require:

- completeness in every first-history branch;
- equality under actual marked-causet automorphisms;
- equality when two spacelike births are exchanged;
- agreement when distinct growth histories produce the same marked final
  cylinder;
- register-aware spectator locality.

The intersection of these constraints may collapse the locally proliferated
space. If its dimension remains greater than one, the current kinematic
principles definitively classify allowed backreaction but do not select its
dynamics.

Machine-readable census:
`completion_location_sequential_proliferation_gate.json`.
