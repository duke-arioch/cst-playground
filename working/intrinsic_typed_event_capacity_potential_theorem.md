# Intrinsic typed-event capacity-potential theorem

## Operational rather than semantic types

An event type is defined by its invariant interface, not by an external label.
The finite signature used here records:

```text
(causal append,
 graph-cycle capacity,
 public-access writing,
 conserved-seam capacity,
 common-future read arity).                         (1)
```

The established operations give the primitive rows

```text
transport          = (1,0,0,0,0),
cycle closure      = (1,1,0,0,0),
publication        = (0,0,1,0,1),
seam join          = (0,0,0,1,2),
common-future join = (1,0,0,0,2).                  (2)
```

All five rows are distinct and linearly independent. Their components are
recoverable respectively from the causal append interface, Hasse-graph
`beta_1` jump, read/write instrument, Mayer--Vietoris quotient, and causal
read closure. They are invariant under the relabelings and refoliations
certified by the source gates.

Types are composable features rather than mutually exclusive species. In
particular, the rank-one closure-copy process has signature

```text
cycle closure + publication = (1,1,1,0,1).         (3)
```

## D69A: exact capacity ledger

For decoration group `G=F3^2`, one graph-cycle direction carries nine
gauge-invariant holonomies. Hence a unit closure has hidden physical capacity

```text
K_cycle=log2(9).                                    (4)
```

A sharp publication pointer also has nine outcomes. But deterministic copy
has only the nine joint pairs `(h,R)=(h,h)`, rather than 81 independent pairs.
Publication therefore has

```text
Delta K_physical=0,
Delta K_public=log2(9).                             (5)
```

The two-region `F3^2` Mayer--Vietoris completion has a nine-state relative
allocation seam, giving

```text
K_seam=log2(9).                                     (6)
```

A one-parent tree transport has `Delta beta_1=0` and therefore zero new
gauge-invariant cycle capacity. Equations (4)--(6) show that scalar capacity
alone identifies three operations with different causal/read/write meanings.
The capacity ledger is intrinsically vector-valued.

## D69B: signed Hartley--Möbius interactions

Conditional on the C68 Hartley valuation, inclusion--exclusion of supported
record algebras gives the exact interaction coordinates

```text
full C^3 tensor C^5 product             0,
correlated three-by-five support        -log2(3),
four-of-six three-record constraint     -(3-log2(7)),
F3^2 Mayer--Vietoris seam surplus       +log2(9).    (7)
```

The signs have a precise algebraic meaning. Constraints remove joint
possibilities and give negative Möbius terms. A seam supplies global
possibilities absent from the uncompleted local tensor description and gives
a positive term. At the witness `delta=1/12`, all four induced response terms
lie inside the D68 positivity window `[-2/3,1/3]`.

Equation (7) is determined once supported Hartley capacity is chosen. Hartley
capacity itself remains conditional under C68.

## D69C: geometry coupling is not selected

Let the simplest typed capacity vector be

```text
K=(K_cycle,K_public,K_seam).                        (8)
```

A scalar geometry propensity requires a covector

```text
A=w_cycle K_cycle+w_public K_public+w_seam K_seam
  + higher interaction terms.                      (9)
```

The source contracts do not select `w`. Explicit cycle-only, public-only,
seam-only, balanced, and opposite-public covectors all give distinct positive
responses on the tested event types. No covariance relates the coordinates,
because their invariant signatures in (2) differ.

The existing processes furnish direct zero-coupling controls. The C51
publication instrument has nonzero public-access capacity but leaves prior
geometry weights unchanged. The C35 seam completion has nonzero seam capacity
but leaves endpoint probabilities unchanged. Thus a nonzero type feature does
not itself imply geometry response.

## C69: conditional capacity-potential law

One economical additional law is

```text
geometry interaction = delta times the signed Hartley--Möbius increment.
                                                               (10)
```

Under (10), conservation and supported-algebra structure fix the relative
signs and ratios in (7), while `delta` fixes the overall scale. Full products
have no interaction, constrained joins are suppressive, and seam completion
is enhancing at positive `delta`.

Equation (10) is not derived by CST, incidence conservation, publication, or
Bell/refoliation locality. It is a candidate constitutive law converting the
derived type ledger into geometry dynamics.

## Consequence

Decorations and operational types can indeed have different meanings for
geometry construction. What has been derived is the grammar:

```text
transport     -> extends causal dependence without a new cycle;
closure       -> creates hidden gauge-invariant alternatives;
publication   -> makes an alternative durably accessible;
seam join     -> restores relational information needed for gluing;
future join   -> permits interaction between accessible contexts.
```

What remains undetermined is the constitutive response translating that
grammar into append probabilities or amplitudes. The programme has therefore
reached a typed process kinematics with a natural candidate potential, not a
unique typed dynamics.

The executable certificate is
`support_intrinsic_typed_event_capacity_potential_gate.py`; all nineteen
registered tests pass.
