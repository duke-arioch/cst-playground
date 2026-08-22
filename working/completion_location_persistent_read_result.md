# Persistent causal reads

## Question

Does requiring a compensated-cycle read to survive every spacelike insertion
select the sewn `K2,2` feedback law?

Two statements are deliberately separated:

1. **Boolean persistence:** the same old precursor can or cannot read `A`
   before and after every spacelike birth.
2. **Response persistence:** its relative response `g/p` is unchanged after
   that birth.

The second is an explicit additional selection principle. It is stronger than
the already certified exchange sewing because a spacelike birth may still
modify charge registers on shared ancestors.

## Boolean accessibility census

For the two-level `K2,2`, accessibility is exactly persistent:

```text
completion c=2: persistent readable supports 7,15
completion c=3: persistent readable supports 11,15
accessibility mismatches over all spacelike insertions: 0.
```

For the diamond:

```text
persistent readable support: 15
nonpersistent active support: 7
read losses: 3
read gains: 0.
```

Support 7 loses its old charge reconstruction after spacelike insertions with
supports 3, 5, or 7. This exactly contains the two-birth sewing obstruction.

Thus Boolean persistence independently reproduces the orientation split:

```text
archive-irreducible K2,2 read    persistent
charge-reconstructed diamond read nonpersistent.
```

## Strong response-persistence intersection

For every spacelike insertion `S` and tested old precursor `U`, impose

```text
h_(S,U)/q_(U|S) = g_U/p_U.
```

This is intersected with completeness, all marked automorphisms and spacelike
exchange sewing. All six baseline controls give the same ranks and dimensions:

| parent | persistent rank | augmented rank | affine dimension |
|---|---:|---:|---:|
| `K2,2` | 48 | 48 | 4 |
| diamond | 16 | 17 | none |

The `K2,2` nonzero direction survives, but its sewn extension shrinks only
from dimension seven to dimension four—not to a unique point or ray.

Of the 52 `K2,2` two-birth variables, 28 correspond to spacelike second births
and 24 to causally ordered ones. Response persistence fixes all homogeneous
freedom on the spacelike variables. One RREF coordinate choice for the four
survivors is

```text
(parent,c,first support,second support)
(204,3, 0,31)
(204,3, 2,31)
(204,3, 3,31)
(204,3,11,31).
```

The `c=2` counterparts are related by the parent automorphism. In every free
coordinate, second support 31 is the full five-event parent and therefore
contains the first newborn. The surviving freedom is genuine causal-context
dependence, not sensitivity to a spacelike spectator.

## Decision

Persistent accessibility is supported as a clean admissibility criterion: it
explains why `K2,2` remains viable and the diamond does not. The stronger
response-persistence hypothesis is also consistent with `K2,2` and removes
three of the seven sewn freedoms.

It does **not** complete the dynamics. Four independent coefficients remain,
and the principle fixes neither the overall magnitude nor sign of the original
feedback. Those four coefficients distinguish four inequivalent causal
histories seen by a later full-parent birth; equating them would require a new
Markov/context-erasure assumption, not locality.

## Premortem outcome

| check | status | note |
|---|---|---|
| analytical first | clean | Boolean bits and exact affine ranks |
| observable | clean | same support and relative response compared |
| new assumption | controlled | response persistence explicitly labeled stronger than Bell sewing |
| artifact | clean | every legal old precursor used as spectator |
| numerical scale | clean | ranks checked over two prime fields |
| simplest alternative | clean | weaker seven-dimensional sewn cone retained as control |
| falsifier | passed conditionally | `K2,2` remains consistent, but uniqueness fails |

## Next gate

The remaining question is now sharply causal rather than topological: do
three-birth associativity and common-final-cylinder sewing relate the four
full-parent response coefficients? Test their functorial extension one stage
higher without equating inequivalent child geometries by hand. If the four
survive, the kinematic program has reached its natural boundary and their
values require a continuum, action or state principle.

Machine-readable result:
`completion_location_persistent_read_gate.json`.
