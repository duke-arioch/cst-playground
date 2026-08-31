# Retirement-geometry precursor nonselection theorem

## Statement

The fixed-width retirement contracts determine active/sink status, additive
mass, charge, and the number of replacement singleton births.  They do not
determine the causal precursor down-set of those births.

Already for two incomparable singleton inputs `A,B`:

1. one birth has three `A<->B` precursor orbits,
   `empty`, `{A,B}`, and `AB`;
2. two exchangeable births have seven joint precursor orbits;
3. requiring at least one birth to be above both inputs leaves three joint
   orbits, represented by `(empty,AB)`, `(A,AB)`, and `(AB,AB)`;
4. every literal local policy commutes on disjoint transactions; and
5. the same survival mass update `(n,m)->(n+m,1)` realizes ordering fractions
   `0`, `1/3`, and `2/3` and heights one or two on the minimal witness.

Consequently, append-only covariance, parent exchange, branch-resolved DGC,
mass conservation, and the endpoint condensation law do not select causal
geometry.  No height, interval, dimension, or manifoldlikeness scaling can be
attributed to the mass process without additional precursor data.

## Proof

A newborn precursor is a subset of `{A,B}`.  The parent exchange interchanges
`A` and `B` and fixes `empty` and `AB`, producing the three stated orbits.  For
two ordered births there are 16 precursor pairs.  Burnside averaging over
parent exchange and birth exchange gives

```text
(16 + 4 + 4 + 4)/4 = 7
```

orbits.  The orbit representatives are

```text
(empty,empty), (empty,A), (empty,AB),
(A,A), (A,B), (A,AB), (AB,AB).
```

Exactly the last, third, and sixth representatives contain an `AB` birth.
For disjoint selected pairs, a local policy adds only edges from its own old
parents to its own new births.  The final edge set is therefore the union of
two disjoint additions and is independent of their order.  Exhaustion of all
336 survive/survive, survive/retire, and retire/retire policy combinations
confirms zero failures.

For one birth, the three representatives add zero, one, or two comparable
pairs to a three-element causet.  Their ordering fractions are respectively
`0`, `1/3`, and `2/3`; the empty case has height one and the other two height
two.  Their mass transaction is identical.  This proves nonselection.

## Append-only interpretation

If a complete ambient causet is retained, the geometry of a union of existing
blocks is not a new gluing choice: it is the induced ambient order.  Adding a
new relation between two old events later would violate append-only growth.
The missing choice is instead the precursor of each new replacement event.
For nontrivial parent blocks the chosen union must be replaced by its causal
down-closure in the ambient archive.

The conditional `cap+filler` rule

```text
survive: AB,
retire:  (AB,empty)
```

is minimal and intelligible, but it adds two axioms: one birth is distinguished
as the cap, and the other is declared a spacelike filler.  It is not selected
by the existing contracts.

The architecturally cleaner alternative is to let an ambient decorated-CSG
law assign every precursor and treat retirement only as an eligibility and
backreaction decoration.  The coupled CSG/retirement kernel is therefore the
load-bearing bridge required before geometric endpoint scaling.

Machine certificate:
`support_retirement_geometry_precursor_nonselection_gate.py` and its
JSON/result artifacts.

