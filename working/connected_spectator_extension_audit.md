# Connected spectator odds: exact finite extension

## Outcome

The tested connected comparison admits strictly positive scalar probabilities
with every native T/S/Kc/Ki/F operation retained. From a prepared connected
two-arm state, an exact continuation table extends through four further births
while preserving its earlier values. It satisfies normalization, independent
refoliation squares, and all tested resource-matched spectator odds.

The strongest window contains 1,691 terminal operation-marked endpoints,
697 independent squares, and 3,466 spectator comparisons. All 373 enabled Ki
edges and 373 F edges in that window have positive probability. The witness
is rational and every equation is checked exactly after the numerical solver
locates it. Two connected preparations and two positive primitive-weight
choices pass through three further births.

This is finite compatibility relative to a fixed prepared boundary. It does
not establish an infinite connected law, Bell causality under arbitrary past
deletions, or covariance under identifications that move the prepared boundary.
The scalar gate does not reverify the quantum edge/register maps.

The [certificate](support_connected_spectator_extension_gate.json) stores
the exact continuation values and hashes of the endpoint indexing. The
[script](support_connected_spectator_extension_gate.py) regenerates the
complete graph and verifies the assembled witness.

## The comparison and its consequence

At full marked state X, let a and b be competing births and c an outside
birth using neither candidate's input carriers. The latter may share causal
ancestors with a and b. Its input set need not belong to an isolated sector.

The test verifies that c leaves each candidate's designated carrier owners,
restricted precursor order and internal operation marks unchanged. All native
joins remain in the recursion, including joins between the regions. Existing
carrier versions are never restored by deleting a consumption event.

For fixed positive primitive weights, put

```text
p(a|X) = w_a H(X_a)/H(X),
H(X) = sum_a w_a H(X_a).
```

The spectator condition is

```text
p(a|X)/p(b|X) = p(a|X_c)/p(b|X_c),
H(X_a)/H(X_b) = H(X_ca)/H(X_cb).
```

Here the primitive weight ratio is unchanged and the disjoint births commute
as complete marked diagrams. Combining the two independent-order identities
with this odds condition gives

```text
p(c|X_a) = p(c|X_b).
```

Thus invariant local odds imply equal absolute probability for c after either
local alternative. Conversely, with positive probabilities and the two
refoliation identities, this equality implies the odds condition. The script
checks both formulations. This is a condition on global next-birth selection;
it is not by itself a theorem about accessible observer marginals or signalling.

## Why one spectator comparison cannot select the state

There is an analytic positive two-layer construction at any fixed finite
prepared parent in this operation-marked graph. It permits arbitrary positive
first-successor continuation values h_a. Consequently the first local odds
are not selected by a single connected comparison.

Let Z=sum_a w_a h_a and choose eta=1/(2Z). A two-birth terminal endpoint has
two kinds of provenance relative to the fixed parent:

- If its two new events are incomparable, they are disjoint operations a,c
  in either order. Set H(X_ac)=eta h_a h_c.
- If its second new event depends on its first, its first successor is
  unique. These terminal values can be assigned separately in that row.

For row a define

```text
S_a = sum_(c disjoint from a) w_c h_c,
D_a = sum_(second births dependent on a) w_b.
```

Every row has D_a>0. The first birth has one or two outputs; transporting its
single output or retaining its two co-located outputs produces a dependent
second birth. Set every dependent terminal value in that row to

```text
H_private = h_a (1-eta S_a)/D_a.
```

Since S_a<=Z, this is positive. The row sum is

```text
eta h_a S_a + D_a H_private = h_a.
```

Shared endpoints have one consistent value eta h_a h_c in either order.
For alternatives a,b disjoint from c, their terminal ratio is h_a/h_b,
as required. All other enabled terminal transitions remain positive.
No native operation is removed. The construction is relative to the marked
prepared parent; it does not identify histories with different operation
provenance or impose consistency with every possible earlier preparation.

The computational fixture uses h_a=1. That is a convenient test input,
not a selected state. Uniform flat terminal values fail all four initial
spectator comparisons in each of the four controls. Hence neither centrality
alone nor arbitrary terminal weighting automatically passes the test.

## Extending the same probabilities

The positive two-layer patch is held fixed. At each subsequent extension,
the unknowns are only H on the next grade. Harmonicity gives linear equations

```text
sum_b w_b H(Y_b) = H(Y)
```

with the right side already fixed. Spectator odds at the preceding grade
also become linear because their earlier values are fixed:

```text
H(X_b) H(X_ca) - H(X_a) H(X_cb) = 0.
```

The script seeks a positive solution, converts it to fractions, and checks
every equation over the rationals. The displayed numerical optimum is used
only to locate a witness; no exact optimality claim is needed. Afterward it
independently reconstructs rows, odds and probability squares from the whole
assembled H table. Telescoping and the exact rows ensure that extending the
cut does not change any previously specified cylinder probabilities.

| Prepared live owners | Primitive weights T,S,Kc,Ki,F | Further births | Terminal endpoints | Smallest terminal H in the verified witness |
|---|---|---:|---:|---:|
| Co-located | 1,1,1,1,1 | 3 | 129 | 1/180 |
| Co-located | 2,3,5,7,11 | 3 | 129 | 1/3060 |
| Incomparable, shared past | 1,1,1,1,1 | 4 | 1691 | 1/23760 |
| Incomparable, shared past | 2,3,5,7,11 | 3 | 238 | 1/5712 |

The co-located preparation is obtained by splitting the original carrier.
The incomparable preparation additionally transports the two children. Both
archives are connected and reachable from the one-carrier source. The
terminal H values are continuation weights in the stated source convention,
not probabilities, physical scales, or evidence of critical behavior.

Each endpoint retains causal order, every appended operation kind, its input
token provenance and owners, and the final live carriers. Canonicalization
permutes new event labels while fixing the prepared boundary pointwise.
It does not collapse histories merely because their live interfaces agree.
Further quotienting carrier marks or moving the preparation would require
additional consistency checks.

## What the result changes

The previous isolated-sector theorem omitted cross operations. This finite
construction retains them and assigns them positive probability. The tested
odds conditions include retention-versus-fusion alternatives in the presence
of a disjoint live spectator, not merely unary transport/split comparisons.

Therefore the first connected spectator test does not reject archive-dependent
continuation weights. It also does not fix those weights. The elementary
two-layer result explains part of that freedom, and the exact later extensions
show that this particular patch survives overlapping comparisons through the
reported window.

The finite result and the previous infinite full-support existence theorem
cannot simply be combined into an infinite spectator-local theorem. The
infinite theorem allows unconstrained boundary mixtures; the present finite
cone includes additional odds equations. A consistent sequence of extensions
preserving positive probabilities of every earlier cylinder has yet to be
constructed.

## The next structural issue

At four further births, 16 of the 1,691 terminal endpoints have three
incomparable maximal new events. The remaining endpoints have one or two.
A single native birth has at most two distinct input owners. It therefore
cannot be above all three current maximal events: each maximal event would
have to lie in an input owner's inclusive past, and no distinct existing
owner is above a maximal event.

This matters for extending the proof. At two layers there is always a
dependent terminal event whose first predecessor is unique. That simple
way to satisfy a row separately cannot be assumed for every row of a wider
front. Constraints from several possible last events must instead agree on
shared endpoints. The lack of a one-birth common cap is not an impossibility
proof; multi-birth caps remain available by the previous theorem.

The next useful step is to analyze extension across this three-maximal-event
front, keeping the existing four-grade values fixed. Look for an exact
compatibility identity or obstruction in those shared rows. If this specific
prefix fails, classify its boundary choice as nonextendible; do not infer a
no-go for all connected laws. Arbitrarily increasing the horizon or tuning
another initial profile would obscure that distinction.

Follow-up: [three-front extension](three_front_extension_audit.md) extends
the saved four-grade witness exactly to grade five. All ratio loops agree;
the sixteen rows without a private normalization component reduce to one
compatible equation. Each of those rows has its outgoing probabilities
uniquely fixed by the earlier table. This is finite conditional rigidity,
not selection of that table or an infinite spectator-local law.

## Premortem and scope

| Check | Status | Finding |
|---|---|---|
| Analytical first | CLEAN | Spectator-response equivalence and the two-layer construction precede the extension solve. |
| Observable | CLEAN for the scalar test | Compare matched live versions and restricted causal inputs; no signalling observable is claimed. |
| Assumptions | FLAG for law adoption | Primitive weights, preparation, h_a and later positive extension are supplied; only the stated covariance quotient is checked. |
| Algorithm | CLEAN for finite feasibility | The final witness is rational and all equations are verified exactly. |
| Size | CLEAN | Finite endpoint counts and H values carry no continuum interpretation. |
| Alternative explanation | CLEAN | Boundary freedom explains feasibility; it is not interpreted as a derived growth drive. |
| Falsifier | CLEAN | Any failed exact row, input match, odds equation, or square rejects the finite claim. |

The flag limits interpretation; the calculation installs no selected
occurrence law. Charged quantum maps, operational access and the upstream
infinite theorem are inherited with their existing scopes, not recertified
by this scalar calculation.

Run `python working/support_connected_spectator_extension_gate.py`.
