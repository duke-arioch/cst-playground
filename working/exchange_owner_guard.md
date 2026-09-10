# A derived owner condition gives slot-independent exchange support

## Outcome

**The slot-independent support test passes once the exchanges forbidden by
transport consistency are removed.** The restriction is derived from the
existing native square equation; no preferred carrier, new rate, or modified
quantum profile is introduced.

From the supplied prepared boundary, the resulting support closes at 58
unordered structural interfaces with 205 supported action edges, including
53 cross-role exchanges. All 2,074 native disjoint squares pass: 174 have two
positive paths and 1,900 have two zero paths. Routed endpoints and the retained
normalized CP shapes agree on every positive comparison.

This is a **support-level result, not a normalized growth law**. No probabilities
were solved. Moreover, the support passes on the component reached from our
prepared boundary, not on every conceivable boundary: an explicit outside-
component control fails. The two role types, return menu, initial boundary,
quantum maps and square contract remain supplied.

[Script](support_exchange_owner_guard.py) and
[results](support_exchange_owner_guard.json): 16 diagnostic checks pass.
The preceding [all-partner rejection](unordered_exchange_support_gate.md)
and original positive-law sources are unchanged.

## 1. Derivation before computation

Write `o(a) <= o(b)` when the owner of carrier a is either the same event as,
or an ancestor of, the owner of b. This is a causal relation, not an ordering
of token names or storage indices.

Consider a native cross-role exchange selecting x from one role and y from
the other. Their owners must be incomparable. After Ki, both selected carriers
have a new owner w; crossed routing replaces x by y in x's former role and
y by x in y's former role. Their charges stay on their carriers.

Suppose u is the unselected partner of x in a two-carrier role. The return
menu gives T_u positive support before exchange exactly when

```text
before:   o(u) <= o(x).
```

This includes both a co-owned pair and the case where u is the lower arm.
An incomparable pair or an upper-arm transport has zero transport support.

After exchange, u's role partner is at w. Native appending gives

```text
after:    o(u) < w
          iff [o(u) <= o(x) OR o(u) <= o(y)].
```

The owner of untouched u cannot equal the newborn event. This follows directly
from the append rule: the new event's past is the union of the pasts of its
consumed owners, including those owners themselves.

Consequently an exchange never turns off an already-supported disjoint
transport. It turns a zero transport into a positive one exactly when

```text
o(u) <= o(y) AND NOT o(u) <= o(x).
```

That activation is forbidden by the same square used in the previous round:
exchange then transport has positive mass, while transport then exchange
starts with a zero map. The normalized exchange and transport maps are TP,
so no special charge state can make the positive composition vanish.

Therefore every positive exchange must satisfy, for each unselected partner,

```text
o(unselected) <= o(opposite-role selected)
    implies
o(unselected) <= o(same-role selected).
```

Apply the condition in both roles. A singleton role has no unselected partner
and imposes no condition of this kind. This is the **owner condition** used
below. It is necessary under the fixed return support at any context, not
just in a finite scan.

No other disjoint nonexchange action can be newly enabled here. S on an
unselected member of a two-carrier role stays unsupported; each within-role
binary join overlaps the exchange; a binary event on the two unselected
carriers remains cross-role. The code independently checks these statements
using actual owner predicates throughout the finite classification domain.

## 2. Classification and the sufficient-support check

First enumerate the purely syntactic envelope obtained by allowing all native
incomparable cross-role exchanges together with the fixed return operations.
This closes at 62 unordered interfaces. It is not a valid process: the previous
round already rejected its support squares. It is used only to classify
possible owner diagrams reachable by those syntactic updates.

Across its representative action lists:

| Cross-role exchange candidates | Count |
|---|---:|
| Total | 77 |
| Forced zero by a newly activated disjoint transport | 24 |
| Pass the owner condition | 53 |

These are action occurrences in representative structural contexts, not 77
independent physical coupling parameters. The owner formula agrees exactly
with an independent before/after transport-menu computation in all cases.

Now retain all fixed nonexchange operations and all exchanges passing the
condition. Re-enumerate from the prepared boundary; do not merely reuse the
62-state envelope. The guarded support reaches 58 interfaces. Every supported
successor remains in that set, and all native disjoint comparisons are audited,
including events that have zero weight in the proposed support.

| Guarded-support audit | Result |
|---|---:|
| Reachable unordered interfaces | 58 |
| Supported action edges | 205 |
| Exchange edges | 53 |
| Charged core-decision edges | 40 |
| All native disjoint squares | 2,074 |
| Two-sided positive / two-sided zero | 174 / 1,900 |
| Positive squares with one exchange | 42 |
| Positive squares with two exchanges | 18 |
| Positive squares sharing an old owner | 62 |
| Support, routed-endpoint or normalized-shape failures | 0 |

Counts overlap where indicated; they are not independent confirmations. In
particular the shared-owner comparison contract has not been weakened to make
the test pass.

The quotient stores role sizes and all equal/ancestor/descendant/incomparable
relations among live owners, modulo permutations inside each role. The support
formula depends only on those relations and role memberships. The general
native owner-update formula is checked against actual appends on every edge.
This gives a finite closed description of the support at arbitrary generation,
not a claim based on observing 58 births.

The old preferred-slot support embeds in this menu after forgetting its storage
order. That is a support inclusion, not proof that averaging its probabilities
produces a Markov law on the enlarged unordered interface.

## 3. A maximality statement, with its assumptions attached

Fix the prepared boundary, two roles, crossed membership update, native maps
and nonexchange return support. Require every listed nonexchange action to be
positive wherever its return rule applies. Allow only native cross-role Ki as
additional positive actions; keep other excluded actions excluded. Retain the
full factor-disjoint square condition, including shared-owner cases.

Within this class, the owner condition supplies the **greatest support passing
the current support/shape gate from this boundary**, in the following sense:

1. Any permitted exchange violating the condition makes a mandatory disjoint
   transport go from zero to positive. Hence every compatible support must
   exclude it at a reached context.
2. By induction along a supported history, every history of such a compatible
   support is also a history in the guarded menu. A first extra exchange would
   violate item 1; a first extra nonexchange action is excluded by the fixed
   menu hypothesis.
3. The full guarded menu itself passes the reachable support-square, endpoint
   and shape audit above. Thus no additional support deletion is needed for
   this gate on its reachable component.

This is not a claim that all those surviving weights can be made positive while
also satisfying scalar normalization and square products. Nor does maximality
force a physical law to use the largest menu: smaller supports, including no
exchange, remain possible. Removing the requirement that the old return actions
remain positive changes the classification.

The distinction is substantive: we have replaced one arbitrary-looking partner
choice with the largest support allowed by a necessary restriction **within
this architecture**. We have not derived the architecture from bare CST or
selected a unique probability law.

## 4. Boundary dependence is real, not a disclaimer added after the fact

The necessity argument for the owner condition is general. Its sufficiency
for full support consistency is not. As a negative control, supply a different
four-carrier boundary with roles {A,B}, {C,D}. Let B's owner be strictly below
C's owner, and let every other pair of distinct live owners be incomparable.
A common older root may be included.

Then X(A,C) fails the owner condition because unselected B is below C but
not below A. X(B,D) passes. However, after X(B,D), the still-native X(A,C)
passes the condition: its unselected partners now have the newly created
owner, which lies below neither of its unchanged old inputs. Therefore

```text
X(A,C) first:                  zero,
X(B,D) followed by X(A,C):     positive.
```

The native two-event endpoints match. This is an exchange/exchange failure
that the transport-activation condition alone does not exclude at that boundary.
Its owner diagram is absent even from the 62-state syntactic envelope of the
original prepared boundary. The serialized control uses past masks
`(0,1,1,5,1)` and live owners `A:1, B:2, C:3, D:4`.

Thus the passing result concerns the invariant component generated by the
prepared boundary and current operations. It cannot be promoted to a universal
law valid at arbitrary decorated causets. This control rejects that stronger
claim without invalidating the complete 58-state audit.

## 5. What recurrence would follow if probabilities exist

The guarded graph has one closed strongly connected class containing all 58
interfaces, all 40 charged-decision edges and all 53 exchange edges. This
establishes the graph prerequisites of the existing recurrence theorem.

If a strictly positive normalized, square-consistent scalar law on this finite
interface is constructed, retaining the same uniformly positive profiles,
then charged decisions and exchange will recur almost surely by the finite
uniform-return argument. The current result does not supply that law. No
stationary distribution, event frequency, metric clock or geometric limit
is inferred from strong connectivity alone.

## 6. The next decisive problem

The next gate is joint scalar-law feasibility on this unordered support:

- Normalize the complete row at each of the 58 interfaces.
- Impose all positive disjoint scalar products and the retained core balance
  `s_Ki=2*s_F`.
- Respect permutations within each role. State-action automorphisms may identify
  weights; 205 displayed edges are not automatically 205 independent unknowns.
  Equalities are required for symmetric actions, not for all geometrically
  different partner pairs.
- Require every declared exchange to have positive weight, with an exact
  existence certificate or a genuine obstruction. A no-exchange solution or
  optimizer failure is not decisive.

The new law cannot be obtained by simply choosing uniform menu probabilities
or averaging local versions of the old first-slot law. The earlier fixed-hazard
failure and scalar-square constraints still apply. This round licenses that
joint problem but does not solve it or install new dynamics.

## Premortem, controls and reproducibility

| Check | Status | Reason |
|---|---|---|
| Analytical first | CLEAN | The causal-past identity derives the transport condition before the support census |
| Observable | CLEAN | Support, complete marked endpoints and normalized shapes are kept distinct from probabilities |
| Hidden assumptions | CLEAN for the scoped claim | Mandatory return actions, role types and prepared-boundary component are explicit |
| Algorithm artifact | CLEAN | Independent owner-menu tests, permutation checks and native update comparisons agree |
| Scale | CLEAN | Exact finite quotient and a conditional recurrence criterion; no physical scale claimed |
| Simpler explanation | CLEAN | The restriction prevents disjoint eligibility changes; no new conservation principle is asserted |
| Falsifiability | CLEAN | Full square audits could reject the support; the outside-boundary control rejects universal sufficiency |

The premortem prevented promoting a necessary condition to a universal growth
law. The documentation skill keeps three claims separate: general necessity,
support sufficiency on the prepared component, and unresolved weight existence.

Additional controls reproduce the previous one-sided square when the condition
is removed, retain a safe exchange with a co-owned same-role partner, verify
that initial exchange remains allowed, and embed the original preferred-slot
support. Native full-domain columns, gauge identities and profiles are rerun;
the preceding source hashes match. Historical proofs and the old numerical
continuation certificate were not independently re-audited in full.

Run `python working/support_exchange_owner_guard.py` from the project root,
without `-O`. The output explicitly records `probability_law_constructed: false`.
