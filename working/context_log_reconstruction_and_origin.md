# Context from the log: reconstructible and identifiable, but inherited

## Outcome of the reconstruction work package

The current grouping is not an arbitrary fresh choice at each event. Under
the existing rules it is determined by the initial grouping and the native
operation log. The routing can also be inverted, so surviving initial choices
do not silently merge into the same current grouping.

There is a stronger positive result: **an initially unknown grouping is
identified almost surely from a sufficiently complete native-operation log**
under any fixed strictly positive law on the frozen component. A two-event
word supplies the identifying information; a finite-interface argument proves
its eventual occurrence without simulations or an increasing-depth scan.

But identification is not origin. Every existing transition preserves the
two inherited contexts. No operation creates another context, chooses the
initial partition, or derives the difference between the two instrument types.

| Question | Answer within the frozen construction |
| --- | --- |
| Given the initial grouping and native log, is the current grouping determined? | Yes, for every history length |
| Can one recover the initial grouping from a known current grouping and that log? | Yes, by inverse routing, not by reversing the quantum channel |
| With the initial grouping unknown, can behavior reveal it? | Yes, almost surely under the positive law, conditional on access to the specified log |
| Does bare causal order suffice for this argument? | No; an explicit same-poset/different-signature control fails that inference |
| Does identification create or select the grouping? | No |
| Do the existing events create additional contexts? | No; context count is invariant |

This resolves the reconstruction question without adopting a new instrument,
selection rule, observer mechanism, or decoration. The prior benchmark and
the conditional boundary extension are unchanged. Fifteen checks pass,
including the frozen positive-law certificate rerun.

## 1. Exactly what is meant by the log

The observation used here is the native fine-history description already used
by the programme's certificates: each event's native signature, consumed
carrier versions and corresponding output ports. It contains T, S, F or Ki,
but **no core/spectator bit and no flag saying whether Ki was filtered**.
The initial untyped boundary and the update rules are known.

This is more information than an unlabeled causet, or a compressed list of
edge charges. The theorem is conditional on this record resolution. It does
not prove that every internal observer can read it, or that every earlier
archive representation exposes these fields through a physical measurement.
Birth indices are bookkeeping for the fine log, not physical time. Carrier
names identify ports; the argument does not prefer their spellings.

The generative model still needs an actual initial grouping, or a specified
distribution over alternatives. An inference algorithm's eventual success
does not supply that missing initial choice or distribution.

## 2. An all-length routing reconstruction theorem

Represent a grouping by two nonempty sets of live carriers: core and
spectator, each with one or two members. On any supported event, the update
is deterministic. It has the following inverse on admissible output groupings:

| Event | Forward membership rule | Inverse using the recorded ports |
| --- | --- | --- |
| T | Membership stays with the carrier | Keep its membership |
| S | Both outputs inherit the input's membership | Replace the two same-context outputs by their input |
| F | Same-context inputs become one output in that context | Give both recorded inputs the output's membership |
| Core Ki | Both carriers remain core | Keep both memberships |
| Cross-role Ki | Selected carriers exchange memberships | Exchange those memberships back |

The last two cases are distinguishable from the *output grouping*: two core
outputs mean core Ki; different memberships mean crossed Ki. Within-spectator
Ki is excluded by the existing menu. Thus each event induces an injective
partial map on admissible groupings, even though the quantum operation need
not be reversible on its reduced live state.

Composition gives, at every finite length:

```text
initial grouping + native log -> unique current grouping
current grouping + native log -> unique initial grouping.
```

The inverse requires the recorded consumed ports; it does not recreate lost
quantum coherence or undo a measurement. This is a statement about context
data, not an inverse CPTP map for F.

The verifier checks 1,288 admissible event/assignment instances over the
existing owner diagrams against an independently implemented inverse. These
instances audit the definitions; the local inverses prove the arbitrary-length
claim. No new role assignment or stochastic routing choice is introduced.

## 3. A decoder that does not know the seed grouping

At the original three-carrier untyped boundary, six assignments are compatible
with the frozen interface class: any singleton or pair can be core, with its
complement spectator. Start with all six possibilities. For every observed
native event:

1. Remove assignments under which that event has zero support.
2. Update each remaining assignment by the existing routing rule.
3. Retain the association with its initial assignment.

The result is a set of possibilities, not a fitted posterior. It needs no
prior probabilities or chosen rate coordinates. Nonzero branch likelihoods
could supply Bayesian evidence as well, but that is not used in the exact
identification proof.

Because the routing is injective, two survivors cannot become the same
current assignment merely through a many-to-one grouping update. Identification
must eliminate alternatives through observations. Knowing how to replay an
already-supplied seed is therefore different from learning it.

### A sufficient identifying word

Suppose the next two native events are:

```text
Ki(x,y), then T(x) on the newly produced x version.
```

If Ki was a core event, x and y now share a new owner and are a core pair.
The return rule allows T of either output.

If Ki was crossed exchange, x and y belong to different contexts. Consider
x's context after the exchange. If it is a singleton, its allowed return
operation is S, not T. If it has another member u, u has an older owner:
it cannot be above the new owner of x, and cannot share that newborn owner.
Hence x is not a co-owned or lower-arm return input, so T(x) is forbidden.
Within-spectator Ki was already forbidden.

Therefore this word identifies x and y as the core pair. In a two-context
component all other live carriers are spectator. The current assignment is
unique, and inverse routing recovers the initial assignment from the complete
preceding log.

At the original boundary, Ki(A,B) alone leaves five of the six assignments
possible. Appending T(A) leaves exactly one. The script verifies both output
choices at all 20 core-decision interfaces: 40 identifying words. It also
checks uniqueness against all formal two-context partitions, not just the
frozen candidates.

This is a fingerprint of the **supplied return menu and Ki semantics**. It
does not derive those semantics from causal order. Changing T eligibility or
allowing additional Ki types can invalidate this particular identifying word.

### Compatibility with independent-order changes

The word above is a sufficient consecutive fragment in one fine presentation.
It should not be shortened to an isolated two-vertex causal motif while
ignoring intervening operations. Such operations may change partners.

The complete decoder does respect the existing independent-order contract.
For each candidate initial assignment, a supported pair of factor-disjoint
events can be exchanged with the same final roles; a one-sided supported
history is excluded by the frozen support squares. Thus the surviving initial
assignments are the same under an adjacent independent swap. The audit checks
all 2,074 native comparisons, including zeros and shared-owner cases. Iteration
gives invariance under the equivalence generated by those swaps.

An identifying word need not remain contiguous after such a presentation
change; the conclusion obtained from the *whole* log is unchanged. This does
not assert a new comparison theorem for arbitrary histories beyond the existing
native independent-order equivalence.

## 4. Almost-sure identification, without a simulation

The 58-interface graph has a path of at most three events from every interface
to an incomparable core pair. Two further events realize Ki followed by an
output T. Thus from every true interface there is an identifying word of
length at most five.

Fix any strictly positive scalar law satisfying the benchmark equations.
There are finitely many interface actions, and every retained quantum effect
has a strictly positive lower bound on every normalized delivered state,
including states correlated with the archive. Let epsilon>0 be a uniform
lower bound on each supported event probability for this law.

Conditioned on any past in which identification has not yet occurred, the
probability of an identifying word in the next five events is at least
epsilon^5. Once identified, subsequent events cannot undo that knowledge when
the full earlier log remains available. Consequently:

```text
P(not identified after 5k events) <= (1-epsilon^5)^k -> 0.
```

This is an all-history probability bound, not an extrapolation from finite
sample runs. For the previously certified witness the verifier supplies the
exact conservative bound epsilon=406563568259/35184372088832. Its fifth power
is small; this proof does **not** claim practically rapid identification or a
physical learning timescale. Other fixed positive laws have their own bounds;
no uniform timescale over the entire positive family is asserted.

The preceding conditional boundary extension enters this component within
two events and uses the same routing semantics. It therefore inherits eventual
identification at this record resolution: from its entry boundary, a conservative
bound is P(not identified after 2+5k events)<=(1-epsilon^5)^k. This uses the
proved entry bound, not a separate larger-history scan or a newly fitted law.

### No fixed deadline guarantees identification

The common word F(A,B), S of its output, then T on each split output is allowed
both when {A,B} is core and when {A,B} is spectator. After renaming the new
ports, it returns to the same two alternative interface assignments. It can
therefore repeat arbitrarily many times while preserving that ambiguity.

Every finite repetition has positive probability under the relevant positive
law. An infinite avoidance history can nevertheless have probability zero,
as the bound requires. Thus almost-sure eventual identification does not mean
all histories identify by a fixed finite deadline, nor does it mean the process
resets or forgets its seed.

## 5. Why bare causal order is insufficient here

Use the same initial untyped boundary and compare:

| Initial assignment | Supported native word |
| --- | --- |
| Core {A,B}, spectator {C} | Ki(A,B), T(A) |
| Core {B}, spectator {A,C} | Ki(A,B), S(A) |

In the second case the exchange makes A a singleton core, so S(A) is allowed.
Both words append a two-parent event followed by a one-parent event. Their
complete causal past matrices agree exactly. Their native signatures and live
output ports differ: T retains one output, S creates two.

This is a concrete warning against replacing the native-operation log by
the poset alone. It does not prove that every richer order-plus-boundary record
fails reconstruction. It establishes that the signature/port resolution used
in the theorem cannot simply be omitted without another argument.

## 6. The context-origin question has a different answer

All existing updates preserve the set of context identities:

- T preserves membership.
- S increases live carrier count inside an existing context.
- F decreases live carrier count inside an existing context but never removes
  that context: its output is still present.
- Crossed Ki moves a carrier each way between two already-existing contexts.

Each context remains nonempty. The number of contexts is therefore exactly
two at every length in this component. A supplied product of N independent
modules similarly retains its supplied 2N contexts; its current operations
do not generate more modules or cross-module interactions.

This invariant is a consequence of the **chosen routing architecture**, not
a new fundamental conservation law. It makes the missing mechanism precise:
newborn events and newborn carriers are present, but newborn contexts are not.
An unbounded causal archive is still possible; fixed context count alone is
not a no-go theorem for every possible geometry interpretation of that archive.

The initial partition and instrument types could legitimately remain boundary
data in a restricted toy model. But if the target is a law that itself forms
an expanding interacting collection of contexts, replaying or observing this
benchmark cannot supply it. At least one context-update rule must change or
be added, with its physical motivation and composition conditions stated.

## 7. Programme decision

The role-erasure obstruction from the
[composition assessment](guarded_process_composition_assessment.md) survives:
roles affect present instruments. This result narrows its interpretation:
those roles need not stay forever hidden if native behavior is recorded. The
log can reveal inherited structure, without selecting that structure or
turning it into a consequence of charge conservation.

The reconstruction question is now closed at the stated record resolution.
Do not start a longer history scan to ask it again. The next architectural
task, if we pursue generative contexts, is to classify admissible **context
creation and connection updates** on the native signatures, rather than to
infer more state statistics inside the frozen two-context system.

That is an explicit model-extension problem. The current proof does not choose
which extension is physical, does not fix the five old law coordinates, and
does not establish a universal observer, spacetime geometry or gravitational
dynamics. No such extension is adopted in this work package.

## 8. Premortem and reproduction

| Check | Status | Reason |
| --- | --- | --- |
| Analytical first | CLEAN | Local inverse rules, an identifying word and a uniform probability bound precede any simulation |
| Observable specified | CLEAN, conditional | Native signatures and consumed versions are explicit; bare order and internal access are not substituted for them |
| Hidden assumptions | CLEAN | Seed choices, menu semantics, two-context architecture and record resolution remain supplied |
| Algorithm artifact | CLEAN | The decoder passes all native independent swaps; arbitrary-length claims use induction and a finite closed interface |
| Effect size | CLEAN | Only eventual identification is claimed; the conservative small bound is not advertised as a useful timescale |
| Simplest explanation | CLEAN | This is inference of inherited context through rule-dependent behavior, not spontaneous generation |
| Falsifiability | CLEAN | A noninjective routing step, a crossed Ki/T witness, a closed marker-avoiding class, or a context-creating old event would reject the corresponding claim |

All seven checks are clean for the scoped conclusion. The premortem kept
reconstruction, statistical identification, record access and origin separate.
The documentation consolidates them into one completed question rather than
a sequence of depth gates.

[Verifier](support_context_log_reconstruction.py) and
[exact output](support_context_log_reconstruction.json): 15 named checks,
1,288 inverse-transition checks, 40 identifying words, 2,074 decoder order
comparisons, and the old positive-law certificate rerun. Source hashes preserve
the frozen construction. Algebraic and probabilistic arguments are given above;
this is not claimed to be a proof-assistant formalization of the full programme.

Run with existing dependencies, without -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_context_log_reconstruction.py
```
