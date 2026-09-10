# Preparation-to-encounter interface: valid states, invalid late activation

## Result

The earlier source decisions can supply valid starting states for the
[funded encounter](obligation_funded_recovery.md), provided their actual
ancestry and quantum records are retained and sites remain explicitly
supplied. But keeping the old preparation law and switching on recovery
funding only at the last source decision is **not order-consistent**.

A staying split and the last source F have the same supported final state
in both orders, yet their scalar history coefficients are 3/64 and 1/32.
With a particular retained quantum output, the corresponding squared
amplitudes are 1/384 and 1/576. This rejects the transparent late-activation
handoff; it does not invalidate the encounter's own normalization, order
consistency, or finite-mean contact result.

Fourteen diagnostic checks pass, including detecting the failure. There is
no adopted preparation/encounter graft in this result.

## Which preparation states actually arrive?

The [prepared family law](family_contact_obligation_and_fair_preparation.md)
starts with the two incomparable input pairs (A0,A1) and (C0,C1), each of
total nominal budget 1/2. Each pair makes one Ki or F decision. The
[factored custody refinement](factored_permission_custody_and_message_limit.md)
supplies complementary unique permissions initially at A0 and C0, routing
each to one output of its own decision: uniformly for Ki, uniquely for F.

For the immediate two-decision histories, the resulting possibilities are:

| Source outcomes | Live carriers | Distinct current owners | Holder pairs | Prior per pair |
| --- | ---: | ---: | ---: | --- |
| Ki/Ki | 4 | 2 | 4 | 1/4 |
| Ki/F | 3 | 2 | 2 | 1/2 |
| F/Ki | 3 | 2 | 2 | 1/2 |
| F/F | 2 | 2 | 1 | 1 |

In particular, Ki/Ki does not produce the old four-independent-owner test
fixture. Each Ki's two outputs share its new source owner. Replacing this
with four fresh independent owners would reset the causal history.

The diagnostic adapter keeps the entire native state unchanged, including
the source events. It assigns the supplied family sites 0 and 1, initializes
each custody record at its actual holder owner, and gives the corresponding
occupancy record that same source owner. These annotations add no relation
between the two source decisions. Each of the nine holder choices is tested
in both source orders: 18 prepared fixtures, 132 successor edges, 260
independent squares, and 18 successful uniform-recovery probes.

This is a state adapter, not a process deriving permission delivery or
spatial locations. Its simple family-site assignment applies only to
immediate source outputs. It must not reset locations after earlier movement.
The interface counterexample below explicitly retains split-produced sites.
Quantum source maps and old records are unchanged; the adapter performs no
charge operation and no archive reset.

## The late-activation counterexample

Take r=c=1/4, so b=1-r-c=1/2. Use the old preparation parameter p_old=r+c=1/2,
which matches its ordinary split coefficient (1-p_old)m to the encounter's
b m. First let A make its F decision. Its sole holder F(A0,A1) has budget
1/2. C's source pair remains undecided.

Compare two events:

- A's holder splits, with the permission following its staying child.
- C performs its original source F, leaving its unique permission on F(C0,C1).

The source F here is not an encounter F: it consumes C0,C1 and updates only
C's permission/custody and its own site record. A's staying split updates
only A's custody. Their native inputs and versioned writes are disjoint.
There is no occupancy write by the staying split, no foreign custody read,
and no extra source-order dependency.

Before the last source decision, the old preparation gives that routed A
split coefficient `(1-p_old)(1/2)/2 = 1/8`. C's source F has coefficient
`[(1+p_old)/2]/3 = 1/4`, unchanged if A splits first. After the source F,
the funded encounter gives the same A split

`b(1/2)/2 + r/4 = 3/16`.

Consequently:

| Order | Scalar history coefficient |
| --- | --- |
| Last source F, then staying S | (1/4)(3/16) = 3/64 |
| Staying S, then last source F | (1/8)(1/4) = 1/32 |

The script verifies that the final native state, budgets, holder identities,
sites, custody versions, and reader frontiers match under exchange of the
two fresh labels. Thus the discrepancy is not a bad state reset or a
relabelling error. It is the newly activated r/4 contribution.

More generally, with the same ordinary-budget matching, a source branch of
coefficient d produces a discrepancy `d*r/4` for this routed split. It is
strictly positive whenever d and r are positive. The problem cannot be
removed by choosing a smaller positive r.

The unchanged native maps do not cancel it. For neutral input charges, the
source F profile is 1/2 and a specified S charge output has squared amplitude
1/9. Multiplying the two scalar coefficients by 1/18 gives 1/384 versus
1/576 for the same retained record/output branch. These are probabilities
conditional on the stated post-first-source input state, not unconditional
probabilities from the original boundary.

## Why a normalized continuation is insufficient

Both individual phase rows are complete. In the old one-decided-family
phase, total split coefficient is 1/4 and total remaining-decision
coefficient is 3/4. Summing all waiting lengths gives

`(3/4) / (1-1/4) = 1`.

A trace-preserving future, with no postselection, cannot retroactively bias
the already recorded source outcome. This means unchanged source-outcome
marginals are compatible with the late-switch construction. They are weaker
than independent-order consistency of the joint event histories.

The source Ki/F charge profiles still matter: their 2:1 scalar coefficients
are not being called charge-independent Born probabilities. What is
unchanged is the source instrument and its overall continuation normalization.
A normalized suffix has total effect I; it cannot compensate the unequal
finite-cylinder maps above.

Adding a shared activation register could truthfully make these events
conflict. But then its reads, writes, and causal dependencies must be kept,
and the result would no longer preserve the old independent preparation
history. It is a different protocol, not a transparent repair.

## What early funding would change

If a decided family receives its r/2 recovery allowance immediately, its
total split activity, including the ordinary activity of all descendants,
is

`b/2 + r/2 = (1-c)/2`.

This would remain unchanged when the other source decides, avoiding the
specific late top-up. But normalization would then require the remaining
source coefficient `(1+c)/2`. At the tested values it is 5/8, not the old
3/4. This is a new preparation law even before examining movement and
record dependencies.

Retuning the old comparison to p_old=c matches that aggregate hazard, but
does not make the native event-history laws equal. After a first Ki there
are two budget-1/4 outputs, each initially holding the permission with
probability 1/2. With early fixed funding, observing a split on one selected
carrier makes its probability of having held the permission

`[(1/2)(b/4+r/2)] / [b/4+r/4] = 2/3`.

The probability of the permission remaining on the unsplit carrier becomes
1/3 rather than the old 1/2. Its next native split coefficient is therefore
`b/4+(r/2)(1/3) = 1/6`, instead of `(1-c)/4 = 3/16` under the retuned old
law. Matching total activity is not enough to preserve carrier-by-carrier
continuations. The funding makes the observed activity informative about
custody.

These calculations diagnose requirements for a revised preparation; they
are not an implementation or a no-go theorem for all early-funded protocols.

## Reproduce and interpret

From the repository root in PowerShell:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_preparation_encounter_interface.py
```

The [script](support_preparation_encounter_interface.py) writes the
[certificate](support_preparation_encounter_interface.json), with 14 checks
and hashes preserving the prior preparation, factored custody, and encounter
results. The finite adapted-boundary checks support the state compatibility
claim. The exact two-event witness is already sufficient to reject the
late-activation graft at arbitrary-history level; a large simulation is not
needed. The existing native charge/record audit is rerun, not replaced by a
new exhaustive source-history quantum census.

| Premortem check | Status | Finding |
| --- | --- | --- |
| 1. Analytical first | FLAG | One independent source/split square disproves the transparent handoff |
| 2. Defined observable | CLEAN | State compatibility, source marginals, and full history equality are distinguished |
| 3. Assumptions explicit | CLEAN | Sites, initial permissions, and candidate funding activation remain supplied |
| 4. Physical versus artifact | CLEAN | Both paths retain ancestry and locations; no owner reset explains the discrepancy |
| 5. Magnitude | CLEAN | Exact factor 3/2 in the witness, not numerical noise |
| 6. Simplest explanation | CLEAN | A foreign split allowance changes at the last source decision |
| 7. Falsifiability | CLEAN | Equal supported finite maps would refute this witness; the executable test finds inequality |

The premortem stops adoption of this late-activation graft. The documentation
keeps that rejection separate from the valid state adapter and from the
positive encounter theorem.

Next construct a revised preparation in which each family carries its own
recovery funding from its decision onward. Recheck source/source and
source/split order comparisons, complete row effects, custody posteriors,
movement across pending families, and total continuation. State explicitly
which old probabilities are preserved and which change. No complete graft,
autonomous permission creation, physical transport, or baseline adoption is
established in this gate.
