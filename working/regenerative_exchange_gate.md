# Native exchange is legal; the fixed-hazard extension fails

## Result and scope

The native cross-join can deliver a spectator carrier into the future charged
core, preserve charge and old records, and release a fresh incomparable core
pair. But adding this operation with a fixed probability, while uniformly
rescaling the old regenerative choices, does **not** give a covariant growth
law. One reached native disjoint-event square rejects every fixed rate strictly
between zero and one. No larger-depth scan is needed.

This is a rejection of that extension ansatz, not of native exchange or of all
interacting regenerative laws. The
[regenerative benchmark](regenerative_pair_component.md) is unchanged.

The [exact script](support_regenerative_exchange_gate.py) and
[certificate](support_regenerative_exchange_gate.json) reproduce 19 diagnostic
checks, 29,160 full input-effect rows on five witness contexts, and 729
unweighted disjoint Kraus columns. `all_checks_pass: true` means that the
diagnosis and controls reproduce; **`candidate_passes: false` is the law verdict**.
Native gauge/column checks are rerun, and the baseline certificate's recorded
source hashes are checked. This is not an independent audit of all upstream
construction code.

## Premortem and supplied assumptions

The test asks whether we can relax the permanent carrier partition without
silently changing the old return law. It supplies the following restricted
routing rule; it does not derive a preferred partner or universal pairing:

- Keep two distinguished component roles, core and spectator, each containing
  one or two carriers. Choose the first role slot in each.
- When those two input owners are incomparable, permit the native `Ki` join X.
- Route each selected carrier into the other component's selected slot. The
  carrier keeps its charge; no extra charged SWAP, reset, or erased record is
  applied. Since the future components have different rules, this routing is
  physical model data, not an innocuous relabeling.
- At an exchange-enabled state give X probability gamma and multiply every
  baseline probability by `1-gamma`. Otherwise retain the baseline row.
- Retain the old charged core Ki/F profile and component share one-half.

As a diagnostic alternative only, also allow a native `Kc` exchange when the
selected carriers are co-owned, using the same gamma. This alternative is not
silently installed in the benchmark.

The prerequisite checks are native legality, charge/record preservation, full
row normalization, then disjoint-event composition. A failure at composition
stops recurrence or stationary-distribution claims. We do not fit gamma.
After exchange the old product-of-components 25-state quotient is inapplicable:
cross-component owners can be co-owned or comparable. This test retains the
actual owner relations and checks marked endpoints directly.

## Why normalized rows are not enough

The old row sums to the identity effect. X has the unfiltered native TP shape,
so an enabled new row also sums to the identity:

`(1-gamma) I + gamma I = I`.

Uniform scaling preserves the core Ki/F cancellation ratio. The diagonal full
effect is checked on every charged input in the witness contexts. Nevertheless,
refoliation requires equality of the complete two-event compositions, not just
normalization at each vertex. Here even their scalar weights disagree.

## One exact witness rejects the entire constant-rate family

Start from the original three-carrier boundary and perform the supported native
`Ki(A,B)`. Its baseline scalar probability is one-third, and its strictly positive
charged effect makes the source reachable. A and B are now co-owned; spectator
C has an incomparable owner. The baseline choices are

`T_A: 1/4, T_B: 1/4, S_C: 1/2`.

Compare X=`Ki(A,C)` with `T_B`. Their consumed inputs are disjoint. In either
order, both original action tuples remain legal with the same consumed owner
versions. Both orders have exactly the same final causal relations, live owners
and component roles after swapping the two new event labels.

If X occurs first, the new core is `(C,B)`. C is above B, so B is now the unique
lower arm: the baseline probability of `T_B` has increased from one-quarter to
one-half. The new selected cross inputs C and A are co-owned.

For the Ki-only variant this disables the next exchange, giving conditional
path masses from the common reached source:

`P(X then T_B) = gamma/2`

`P(T_B then X) = gamma*(1-gamma)/4`

Their difference is **`gamma*(1+gamma)/4`**, strictly positive for `0 < gamma < 1`.
For example, at gamma one-eighth the masses are one-sixteenth and 7/256.

Allowing co-owned Kc exchange leaves exchange enabled after X. The masses become

`P(X then T_B) = gamma*(1-gamma)/2`

`P(T_B then X) = gamma*(1-gamma)/4`.

The difference is **`gamma*(1-gamma)/4`**, again strictly positive throughout the
open interval. Gamma zero recovers the benchmark. Gamma one in this second
variant suppresses the old return actions; its vanishing witness is not a
regenerative solution. A constant additional raw exchange score followed by
row normalization is equivalent to constant gamma, so does not evade the test.

X and `T_B` have commuting unweighted native Kraus maps, checked on all 729
three-carrier charge columns with retained old and new records. They have no
active core filter on this square. The mismatch therefore occurs in the
weights themselves, not in a phase, gauge choice, record identification, or
charge obstruction. Changing an amplitude phase cannot repair it. This is the
scalar prerequisite of the [joint instrument normal form](joint_instrument_normal_form.md).

## Positive control: the delivered carrier really matters

In the existing group `Z3 x Z3`, take charges on `(A,B,C)` to be
`((0,1),(0,2),(0,0))`. Both component totals initially vanish. The native X
keeps these charges and records its two input characters. Crossed routing gives
core `(C,B)` total `(0,2)` and spectator A total `(0,1)`; their combined total
still vanishes. Thus the former component conservation sectors can communicate
kinematically without violating total charge conservation.

An actual lower-arm transport `T_B` then makes `(C,B)` incomparable. Evaluating
the unchanged intrinsic core profile on the old versus delivered pair gives
Ki probabilities `257/384` versus `31/48`, a difference of `3/128`.
These are **profile evaluations**, not predictions of a certified exchanged
process. They show that the legal delivery has operational content while
keeping its dynamical completion an open question.

## What remains open, and the next useful move

The failed assumption is that the old independent-component scheduling law can
simply be retained underneath a fixed extra exchange hazard. Exchange changes
the return opportunities: there are two eligible core arms before the join,
but only one afterward. A consistent occurrence law must account for this.

This does not itself force history dependence to be forbidden or allowed;
the current scalar contract already permits history-dependent weights subject
to all composition constraints. Two diagnostic repairs illustrate the scope:

- In the Ki-only witness, keeping post-X `T_B` probability one-half would require
  exchange rate `2*gamma/(1-gamma)` after `T_B`. At gamma one-eighth this is 2/7.
  The consumed exchange inputs have not changed, so this adjustment uses more
  context than those two unchanged input versions. The rate stays below one
  only for gamma below one-third.
- With Kc allowed, keeping the incomparable exchange rate gamma instead permits
  co-owned exchange rate `(1+gamma)/2` to repair this equation: 9/16 in the example.

Neither repair is installed or globally certified. Both satisfy just one
equation and create obligations elsewhere. They prevent us from upgrading the
fixed-rate rejection into a universal exchange no-go.

The next target should be a **joint occurrence-law feasibility problem**:
enumerate a faithful interface that includes cross-component owner relations,
then impose native square equations, normalization, and the retained Ki/F effect
balance together. Only after a positive solution should we ask whether it has
recurrent charged exchange. If the faithful finite interface fails to close,
that is a separate obstruction to this solution method, not a physics no-go.
Do not adjust one context at a time or increase the generation depth.

We retain a working regenerative benchmark plus a precise obstruction to its
simplest coupling. We have not yet constructed the interacting extension,
selected its rates, or established geometry or quantum gravity.

## Reproduction

From the project root, run `python working/support_regenerative_exchange_gate.py`.
The run writes only its new JSON certificate; existing source laws are not edited.
