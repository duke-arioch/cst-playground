# Preferred-slot removal: the all-partner support fails

## Verdict

**Reject the proposed all-eligible-cross-pairs exchange support while keeping
the old nonexchange return rules.** An exact native disjoint-event square has
one positive path and one zero path. No choice of strictly positive rates on
this declared support can repair it.

The witness is reached by one exchange from the supplied prepared boundary.
The test stopped there, before solving rates or making a recurrence claim for
the new candidate. This is the Stage A stopping rule specified in
[the consolidation](minimal_regenerative_exchange_mechanism.md).

This does **not** prove that preferred partners are fundamental. It proves that
we cannot replace their rule with "allow every incomparable cross-role pair"
while leaving this particular return menu unchanged. The original certified
interacting law and its continuous exchange switch-off result remain intact.

[Script](support_unordered_exchange_support_gate.py) and
[exact result](support_unordered_exchange_support_gate.json): 13 diagnostic
checks pass; **candidate_support_passes is false**. Passing diagnostics means
that the rejection and controls reproduce, not that the proposed support works.

## 1. Exactly what was tested

Keep the two asymmetric roles, one or two carriers per role, the native maps,
the charged core Ki/F profiles, full records, and all nonexchange return menus.
Keep Kc exchange excluded. Replace the preferred-slot choice by every native
Ki whose incomparable-owner inputs belong to different roles. Route the two
selected carriers into the opposite roles; leave other memberships unchanged.

Role order is used only for storage. The candidate menu and routed memberships
are invariant under permutations within each role. No equiprobability rule is
introduced and no numerical weights are assigned.

The proposed structural quotient records both role sizes and the complete live
owner-relation matrix, modulo permutations within each role. Its update uses
the actual append rule: a new owner is above precisely the surviving owners
equal to or below a consumed owner. This update is checked against native
appends on every audited edge. We do not assume the old 64-state quotient.

Only a partial candidate census is reported because the first counterexample
already decides the gate. Its direct native replay does not depend on the
quotient or on a Markov assumption for probabilities.

## 2. The one-exchange witness

At the prepared boundary the core is {A,B} and the spectator is {C}. Perform
the newly allowed exchange `X(A,C)=Ki(A,C)`, which is also supported by the
original preferred-slot law. A and C now have the same newborn owner u.
B retains an owner v incomparable with u. Crossed routing gives:

| Carrier | Owner | Role after this first exchange |
|---|---|---|
| B | v | Core |
| C | u | Core |
| A | u | Spectator |

The core {B,C} is an incomparable pair. Under the unchanged return menu it
supports Ki(B,C) and F(B,C), **not** T_C. T_C is still a native legal operation;
it merely has zero weight under the supplied return support.

Now consider two native actions at this boundary:

```text
T = T_C,          consuming C at u;
X = Ki(A,B),     consuming A at u and B at v, with crossed routing.
```

X is included by the new all-partner menu. Its inputs have incomparable owners.
T and X consume disjoint carrier versions: {C} and {A,B}. Neither consumes
or replaces the other's inputs, so both native orders are legal.

If X happens first, its new owner w lies above u and v. The roles become core
{A,C}, spectator {B}. A is at w and C is still at u. Consequently the core is
now a comparable pair with C as its lower arm. The unchanged return rule
**requires T_C to be supported** in that situation.

| Order | First step | Second step | Path support |
|---|---|---|---|
| T_C, then X(A,B) | T_C has zero support | Irrelevant after a zero branch | Zero |
| X(A,B), then T_C | X is supported | T_C is now the supported lower-arm transport | Positive |

The native causal endpoints agree after exchanging the two new birth labels.
There is no comparison of different input versions, reset, or missing record.
In the implementation the witness owners are exactly u=4, v=2 and w=5;
the serialized prefix and full marked states are retained in the result file.

## 3. Why no positive-rate solution can exist on this support

Let s_X be X's weight at the witness source and s_T_after_X the subsequent
transport weight. The declared support requires both to be strictly positive.
Both normalized shapes are unfiltered native trace-preserving maps, so their
composition is nonzero on every normalized input state. Its branch mass is

```text
s_X * s_T_after_X > 0.
```

The reversed composition starts with the zero T_C map and is identically zero.
Full independent-order equality is therefore impossible. Equivalently, the
scalar support equation would demand

```text
s_X * s_T_after_X = 0.
```

Changing a positive rate, a boundary state, or the size of the computational
search cannot resolve positive versus zero here. Making one of these weights
zero would change the declared support. Allowing T_C at the source would
change the nonexchange return menu. Neither repair is installed in this round.

This argument applies to any occurrence law retaining these positive/zero
assignments, including an archive-dependent one. It does not exclude other
archive-dependent laws with different support assignments.

### The load-bearing independence assumption

The two actions share an **old owner** u through distinct carriers A and C.
They do not have disjoint owner sets. The existing CP-square contract uses
disjoint consumed carrier factors, including this shared-owner case. That is
the contract used throughout this branch, and it is the one tested here.

We are not deriving that independence contract anew from bare causal order.
Restricting required squares to disjoint-owner operations would change the
problem and remove this particular witness from the required comparisons.
That is a substantive change of assumptions, not a numerical repair or a
reason to disregard a failing gate under the current contract.

## 4. What the preferred slot was doing at this context

In the original ordered model, the first exchange leaves ordered roles
`((C,B),(A))`. The preferred partners are therefore C and A, both at u.
Ki exchange requires incomparable owners, so the original law offers no
exchange at this source. In particular, it does not offer the offending
alternative X(A,B).

Thus the preferred-slot rule does more than break a naming symmetry here:
it prevents an immediate exchange through the untouched partner that would
change a disjoint carrier's return eligibility. This is a diagnosis of this
witness, not a global theorem that preferred slots are the unique way to
enforce consistency.

The other supplied ingredient is equally important: the return menu gives
transport zero support at an incomparable core pair but positive support for
its lower arm when the pair becomes comparable. The failure is a conflict
between that phase-dependent support and the enlarged routing menu, under
the declared independent-order condition. It is not a conservation obstruction
or evidence that exchange itself is impossible.

## 5. Controls and what was actually audited

| Audit | Result |
|---|---|
| Original preferred-slot support | Pass: all 64 interfaces and 2,421 native squares |
| Unordered roles with no exchange | Pass: 16 quotient interfaces, 44 supported edges, 793 native squares |
| All-partner candidate | Fail at the first witness; 5 interfaces audited, 15 discovered, 147 squares checked |
| Independent owner-based menu implementation | Agrees on audited contexts and directly on the witness |
| Role-storage permutations | Leave candidate support and routing unchanged on audited contexts |
| Direct native replay without quotient | Reproduces the same failure |
| Deliberately introduced one-sided-zero control | Detected |
| Native charge, gauge, column and effect audit | Pass |
| Original certificate's source hashes | Unchanged |

The 16-state no-exchange count is for unordered structural roles, not the old
25-state ordered product interface. This support control is not a newly solved
probability law or a claim that all quantum states have only 16 possibilities.

The candidate scan stopped as specified: its 15 discovered interfaces are
**not** a complete census. No new law, profile, conservation rule or corrected
support was adopted. The older continuation proof was not rerun in full;
its original source files remain unchanged.

## 6. The next useful question

The exact witness gives a necessary exclusion rather than a preferred rate:
with the stated return menu and square contract, X(A,B) cannot be positive at
this source. This does not select an arbitrary replacement partner.

I recommend deriving the general version of that restriction next: **which
cross-role exchanges would turn a disjoint zero-support transport into a
positive one?** Express the restriction in owner relations and role membership,
without referring to slot numbers. Then ask whether those necessary exclusions
leave any slot-independent regenerative exchange support.

That would be a separate structural classification, not an automatic repair.
A local exclusion rule is necessary, not sufficient: its remaining support
would still need all native squares, routed endpoints and CP shapes checked,
then a joint probability-law certificate. We should not start by relaxing the
independence contract or fitting new hazards merely to retain the failed menu.

## Premortem and reproduction

The premortem checks were clean for conducting the specified support experiment:

| Check | Status | Reason |
|---|---|---|
| Analytical first | CLEAN | Native positive/zero squares precede all rate calculations |
| Observable | CLEAN | Exact support and full-map compatibility, not an ambiguous geometric statistic |
| Hidden assumptions | CLEAN | All-partner routing, unchanged return menu and shared-owner factor-disjoint squares are explicit |
| Algorithm artifact | CLEAN | Independent owner predicates, storage permutations and direct native replay check the witness |
| Scale | CLEAN | A local algebraic rejection, not a measured macroscopic effect |
| Simpler explanation | CLEAN | Return eligibility changes under rerouting; no broader symmetry or conservation no-go inferred |
| Falsifiability | CLEAN | The pre-registered one-sided square occurred and rejects the proposed support |

The failed physics gate was honored: work after detection only verified and
documented the witness and controls. No weight solve or candidate repair followed.
The documentation skill keeps diagnostic success separate from candidate failure
and records the shared-owner assumption explicitly.

Run `python working/support_unordered_exchange_support_gate.py` from the project
root, without `-O`. The output distinguishes `candidate_support_passes: false`
from `all_diagnostic_checks_pass: true`.
