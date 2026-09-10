# Causal reunion: accumulated events, causal depth, and the missing response

## Decision

The user's comparison of histories at a later interaction is well-defined
without an external clock or a pre-existing spatial metric. The unchanged
atomic exchange model admits an explicit family in which two contexts
accumulate independently and then have a real common-future interaction.

Three statements are now separated:

1. **Intrinsic comparison exists.** Exclusive ancestral event counts and
   their causal heights are invariant under permissible execution schedules.
2. **Count is not depth.** Supported histories have equal counts with unequal
   heights, and unequal counts with equal heights.
3. **The selected reunion has no response to either.** Its next-event effect
   is the same scalar `p23 I` throughout the family, even when the incoming
   quantum states differ. This is a restriction of the current instrument,
   not a no-go for history-sensitive growth.

This is a structural audit, not a new growth law or a simulation of gravity.
The [script](support_causal_reunion_event_balance.py) passes 26 named checks,
including all 504 linear extensions of one small marked history. The
[output](support_causal_reunion_event_balance.json) includes actual native
words, past masks, coefficients, type counts and source hashes.

## 1. What is being compared

For two incomparable input-owner events a and b, let P[a] and P[b] be their
inclusive causal pasts. Define

```text
O = P[a] intersect P[b]       shared ancestry
A = P[a] minus P[b]           ancestry exclusive to input a
B = P[b] minus P[a]           ancestry exclusive to input b
N_A = |A|, N_B = |B|
H_A, H_B = longest-chain vertex counts in the induced orders on A, B
Delta = (N_A - N_B)/(N_A + N_B).
```

N counts all exclusive ancestral events, not just one carrier's sequence.
H counts vertices on a longest dependency chain, not elapsed seconds. The
common ancestry is removed rather than counted twice. The comparison is
oriented only if the inputs are distinguished (here by supplied context
roles); without that distinction use the unordered pair or absolute Delta.

For the actual native binary append f, its exclusive past is exactly
P[a] union P[b]. Thus all these events are in the past of the meeting. No
future outcome or simultaneous remote slice is needed to define the numbers.
This does NOT establish that the current newborn instrument can read them:
the full archive is available to this diagnostic, whereas a local read
requires an explicit accessible carrier/algebra. No count register is added.

The sets A and B have no causal relations crossing between them. For example,
if x in A preceded y in B, transitivity would put x in P[b], a contradiction.
This does not say that every pair of operationally named regions is causally
disjoint, or supply a unique distance between arbitrary incomparable events.

The formula works with multiple shared ancestors; a unique departure event
is not required. For the particular family below the shared past is simply
the supplied root plus its first native split.

## 2. An actual repeatable family, not arbitrary posets

Reuse the [atomic exchange baseline](atomic_exchange_branching.md), its exact
positive root and its unchanged owner/role guard. From the neutral seed R:

```text
S(R)                   prepares core and spectator singleton contexts
S(core), S(spectator)   develops each into a co-owned two-carrier pair

repeat k times on core:       T(left), T(right), Ki(pair)
repeat l times on spectator:  T(left), T(right), F(pair), S(singleton)

Ki(one core carrier, one spectator carrier)   the final reunion
```

Within either pair the two T events are incomparable and can be executed in
either order. They produce incomparable owners; the next internal Ki or F
is therefore native-legal. Core Ki returns a co-owned pair without changing
its role. Spectator F returns a singleton and S returns a co-owned pair.
Both words restore the relevant interface and leave the other role intact.
There are no cross-role operations until the final reunion, so the two
roles' owner events remain mutually incomparable.

Consequently both words repeat for every nonnegative integer k,l. The final
cross exchange passes the owner guard: each unselected partner has the same
owner as its same-role selected carrier. The unit remains one exchange unit
with budget 1. No cross-unit extension or prescribed physical clock appears.

**The final reunion is Ki, an interaction with two outputs, not the
two-to-one F operation and not a merger of units.** It creates a genuine
common future for both input histories. The spectator words contain actual
F fusions; these are not merely renamed transports. The two contexts can
continue interacting afterward under the old law.

Each word has strictly positive conditional probability for every normalized
incoming quantum state: every scalar coefficient has a certified positive
lower bound and every native profile is strictly positive. This proves
support, not typicality or a physical frequency. The longer witnesses may be
rare. The script does not sample them, tune their weights or equate their
whole-history probabilities.

## 3. Exact count and height formulas

The initial split in each context contributes one exclusive event and height
one. Each core repeat adds three events but only two chain levels: the two
T events are parallel, followed by one Ki. Each spectator repeat adds four
events but only three levels: parallel T events, F, then S. Every repeat
starts above the preceding co-owner event. Thus, for all k,l >= 0,

```text
N_core = 1 + 3k             H_core = 1 + 2k
N_spectator = 1 + 4l        H_spectator = 1 + 3l.
```

These formulas follow by induction from the repeatable native words. The
five finite replays below verify the implementation; they are not the proof
for arbitrary k,l.

| Core repeats k | Spectator repeats l | Exclusive counts | Exclusive heights |
| ---: | ---: | --- | --- |
| 0 | 0 | 1, 1 | 1, 1 |
| 1 | 0 | 4, 1 | 3, 1 |
| 1 | 1 | 4, 5 | 3, 4 |
| 3 | 2 | 10, 9 | 7, 7 |
| 4 | 3 | 13, 13 | 9, 10 |

No universal identification of raw event accumulation with causal height is
possible even inside this restricted model. The reason is constructive:
different allowed processes organize events into different amounts of
parallel versus sequential work. This agrees with the earlier
[vector-valued event-type result](support_intrinsic_typed_event_capacity_potential_gate_result.md);
a scalar activity count loses operational distinctions.

Neither quantity is declared geometric volume or proper time. Their
independence is informative before either interpretation is made.

## 4. A direct limitation of the existing growth response

All five pre-reunion states project to the same certified structural
interface, number 6, with the same complete scalar menu and effect flags.
The final cross-context Ki has weight coordinate p23 and is unfiltered.
Its coefficient has the positive certified lower bound

```text
p23 >= 304783948387 / 8796093022208 > 0.
```

For every normalized global state rho, including entanglement with retained
records, this particular next-event branch therefore satisfies

```text
Pr(selected reunion | this pre-reunion state) = Tr(p23 I rho) = p23.
```

The repeatable-interface argument extends the statement to every k,l, not
just the five displayed examples. All four analogous carrier-pair choices
need not be combined to make the claim: it concerns the specified supported
reunion action. It is a probability per next discrete event, not a hazard
per proper time or the probability of eventual reunion.

This is stronger than holding rho fixed for a comparison. The actual
incoming states can differ after the repeated words, but the selected
reunion still has identity effect. Other branches, notably active core
Ki/F, can respond to those state differences. No equality of their Born
probabilities, future trajectories, whole records or quantum states is
claimed.

The causal history is retained; it has not been declared gauge or erased.
Instead, the present local structural law only consults its finite owner/role
interface, and this reunion instrument has no state-dependent filter.
Accumulation can affect the archive without directly affecting this branch's
weight. A failure to observe the proposed feedback here would therefore not
be evidence that causal accumulation cannot affect geometry: the particular
response was not present in the tested law.

## 5. Schedule and naming controls

For k=l=1, after the common birth there are four core events and five
spectator events. Each side has one freely ordered T pair. There are exactly
`binomial(9,4) * 2 * 2 = 504` linear extensions before the final common-future
join. The script replays every extension with the actual supported native
actions and checks the complete tagged causal endpoint and live owners, as
well as all the reunion features. It does not assign equal probability to
those extensions. Probability/CP covariance is inherited from the existing
certified law, not re-proved by comparing counts.

The first version of the diagnostic mixed core/spectator ordering with
lexicographic carrier ordering at Ki and reversed (4,5) to (5,4). The debugging
pass isolated this using the original history, then fixed the orientation by
following the marked parent identities. A separate input-swap check verifies
that the signed comparison reverses appropriately. No growth rule changed.

An arbitrary reversed event-ID permutation, which is not a natural labelling,
preserves the feature values. Appending three unrelated root-descendant nodes
also leaves them unchanged. The latter is a readout countercontrol on an
extended poset, not a newly adopted or certified baseline growth history.

## 6. What the relativity analogy licenses, and what it does not

Comparing histories at a common future is a legitimate relational starting
point. It avoids assigning a preferred simultaneity to incomparable events.
An exchange of signals could also provide such a comparison; a two-to-one
material fusion is not required. A meeting does not reconcile old events
into a single physical timeline: their partial order remains unchanged.

But different accumulated histories do not establish curvature. Even in
flat spacetime two paths between departure and reunion can have different
proper times, as in the special-relativistic
[twin effect](https://www.einstein-online.info/en/spotlight/twins/).
Our event counts are not yet those proper times.

Likewise, redistributing events between branches and adding events between
branches are not known to be physically equivalent. Their causal relations,
records and eventual interaction statistics must be compared. Neither equal
totals nor a coordinate description can establish that equivalence.

In standard CST, order and number enter the proposed continuum causal/volume
correspondence; longest-chain interpretations depend on the relevant
manifoldlike approximation and calibration. These are useful reference
questions, not extra axioms imported into the operational log. See
[Surya's review](https://link.springer.com/article/10.1007/s41114-019-0023-1).
No dimension estimator or curvature operator is installed by this audit.

## 7. Programme consequence and next decisive question

The next task is not more witnesses with bigger k and l. The family is already
general. Nor should another fixed p23 scan be expected to discover a response
that the branch's identity effect excludes.

The relevant missing bridge is **causally available history dependence at
interactions**. Before adding a rate, answer:

1. Which parent-history distinctions already reach the meeting in accessible
   live/record data, rather than only in the external full-archive diagnostic?
2. Which responses to those distinctions are allowed by the complete
   instrument and the actual independent-event comparisons? Distinguish
   physical causal independence from a supplied finite-interface assumption.
3. Is a proposed response already encoded by the current quantum state,
   or does it require a new history-reading rule or transported register?

A positive answer would still be conditional growth, not gravity; a metric
interpretation and multiscale consistency would remain separate. But it
would address the user's proposed mechanism directly rather than assess a
model in which that dependence has been removed by construction.

Permanent cross-unit confinement remains a separate obstacle for developed
branches belonging to different units. This within-unit result neither solves
that global-law problem nor needs it to define and test the reunion readout.

## 8. Premortem and reproducibility

| Check | Status | Note |
| --- | --- | --- |
| Analytical first | CLEAN | Repeatable words give all-k,l formulas before interpretation |
| Defined observable | CLEAN, scoped | Marked or unordered ancestral comparisons; internal access not asserted |
| Hidden assumptions | CLEAN, scoped | Old types, guard, law and routing remain supplied; no response added |
| Algorithm artifact | CLEAN | 504 schedules and arbitrary IDs leave features unchanged |
| Effect size | CLEAN, scoped | Exact finite counts and exact zero direct reunion response, not typical rates |
| Simplest alternative | FLAG for curvature interpretation | Unequal accumulation can occur without curvature; process typing explains this count/depth mismatch |
| Falsifiability | CLEAN | Unsupported repeats, differing scalar effects, or schedule dependence would reject the respective claims |

The premortem stops promotion to a relativity/curvature result; it does not
block the explicitly exploratory structural test. The documentation skill
keeps existence, observability, feedback and geometric interpretation separate.
The debugging skill corrected a readout orientation error, not physical data.

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_causal_reunion_event_balance.py
```

This reruns the old exact-root verifier read-only and native charge/profile
checks, then regenerates only the new audit JSON. No old certificate, rate,
runtime, simulation output or physical state is modified. The native full
records and full-input instrument conventions are inherited; no claim of a
fresh independent review of every earlier theorem is made.
