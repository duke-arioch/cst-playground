# Events can create new enabled contacts inside the existing unit

## Decision

**The unchanged baseline already contains local rearrangement of interaction
opportunities.** A supported Ki can enable a binary contact between two surviving
carriers that were never previously enabled as a pair along the prepared
history. This is not just an S/F change of carrier names, nor a new link variable
inserted by the test.

The strongest witness is better described as a joint effect of two independent
interactions: either alone leaves the target unavailable; after both, the target
is enabled, with identical retained state and history probability in either
order. Which event is appended last is not a physical trigger.

**This does not provide reconnection between distinct units.** The same audit
shows why: existing transitions preserve or refine the unit partition and never
merge separate unit lineages. This all-length structural restriction cannot be
overcome by a different quantum input or a longer simulation.

No new physical law, contact parameter, read instrument, Hamiltonian or graph
degree of freedom has been introduced. This is a sharper interpretation of the
already certified exchange/routing construction, not a claim of literature
novelty or a new fundamental interaction.

## 1. Precisely what counts as a contact

At a current live interface, draw an undirected pair relation whenever the
existing **supported** menu contains at least one binary event on those two
carriers. Multiple event types on one pair count as one relation. All supported
effect profiles and scalar weights are strictly positive, so this is the
enabled relation for every quantum state, not a thresholded numerical graph.

This is not metric adjacency, nor an edge of the historical causal order.
It is a diagnostic of which joint updates can happen next. An enabled pair
shares a consumed carrier with another enabled pair when the updates compete;
the alternatives do not have to be simultaneously performed.

The test asks for A-B and B-C enabled, A-C disabled, followed by a supported Ki
on A-B or B-C that makes A-C enabled. Ki preserves the carrier identities,
though consumed carriers obtain new owner events. We further ask whether A-C
has **ever been enabled previously along this particular history**.

That last condition does not mean the pair was impossible in every alternative
continuation of the earlier state. It also does not mean the two carriers have
no common origin or inherited context. It excludes reactivation of a previously
enabled pair on the tested history, not every notion of prior relatedness.

## 2. Exhaust the interface graph, not a sequence of depth cutoffs

Augment the existing owner/role interface with audit-only bits recording which
pairs of the currently surviving carrier identities have previously been
enabled. When a carrier is consumed by S/F, discard its old identity from this
ledger; it cannot be confused with the newly created output identities. Add
currently enabled pairs to the ledger after each transition.

The ledger is never used by the growth law or quantum update. It is solely a
test instrument for distinguishing first eligibility from reactivation.

Starting from the actual one-seed S preparation, breadth-first enumeration
closes on **118 history-augmented interfaces**, covering all 58 original
structural interfaces. It checks 394 augmented transitions. The maximum
representative prefix length is 11, but 11 is not a simulation cutoff: the
finite quotient is exhausted. A hard resource cap would reject an unfinished
classification, not return a partial pass.

The key consists of role sizes, the owner-relation matrix and the eligibility
bits, canonicalized under within-role storage permutations. These determine
the menu and ledger update. Future carrier names are bookkeeping expressions;
the checked result is invariant under their renaming. Core/spectator role
differences are retained, not silently quotiented out.

| Classification item | Count |
| --- | ---: |
| History-augmented interfaces | 118 |
| Augmented transitions | 394 |
| Non-retiring Ki transitions | 122 |
| Ki transitions gaining a currently enabled pair | 20 |
| Oriented A-B-C mediated motifs | 28 |
| Such motifs with first-ever target eligibility | 16 |

These are finite quotient counts, not probabilities or frequencies. Reversing
A and C can count the same pair motif twice. Every mediated Ki motif found has
four live carriers; this is not a three-carrier construction or a universal
minimum-size theorem outside the classified family.

## 3. The actual seed-generated witness

For readable names, set:

| Name | Actual carrier |
| --- | --- |
| A | S0(S1(R)) |
| B | S0(S0(R)) |
| C | S1(S1(R)) |
| D | S1(S0(R)) |

Prepare by the supported sequence:

1. S(R), creating the two initial role carriers.
2. S(S0(R)), creating B and D.
3. T(B), advancing B's owner event.
4. S(S1(R)), creating A and C.

Now the two interactions X = Ki(A,D) and Y = Ki(B,C) are both supported and
consume disjoint carriers. After X, the enabled pair graph is the path A-B-C
with D isolated. Executing Y changes it to the matching A-C and B-D.

This changes the graph shape as well as the named partners: the degree multiset
goes from (2,1,1,0) to (1,1,1,1). No historical causal relation is deleted or
inserted between old events. Ki appends an event, advances its consumed owners
and applies the already supplied cross-role routing. These changes make the
new target's current owners incomparable and place its carriers in the active
core role. The old causal log remains intact.

For this actual preparation, Y's conditional probability is enclosed by

`[0.21303656504642277, 0.21303656690906791]`.

The newly enabled target A-C admits:

| Event | Conditional probability enclosure after X and Y |
| --- | --- |
| F(A,C) | [0.17644478242249306, 0.1764447842851382] |
| Ki(A,C) | [0.35288956577636554, 0.3528895676390107] |

These are conditional probabilities at the reached state, not probabilities
of obtaining the entire preparation. They retain the existing certified root,
native maps and profiles. The two new target effects average to 1 in this
particular prepared state; their operators are charge-sensitive in general.
The preparatory X and Y are unfiltered. Thus this witness demonstrates
structural eligibility feedback, not a new payload-dependent pressure threshold.

## 4. No scheduler-selected last-event explanation

The direct full-state replay checks both X then Y and Y then X. In both cases:

- Either interaction alone leaves A-C disabled.
- Both together enable A-C.
- The final causal orders agree after exchanging the birth labels of X and Y.
- The role routing and full quantum state, including identically tagged old
  and fresh records, agree exactly.
- The complete ordered probabilities agree by the certified scalar identity
  `p50 p39 = p57 p49`; native conditional effects are 1 here.

This is not a requirement that overlapping interactions commute. X and Y
consume distinct carriers; the later A-C event consumes descendants from both
and is not independent of either. The new opportunity belongs to their common
future, not to an arbitrary choice of which independent event happened last.

## 5. Exact scope of the unit barrier

For any declared starting cut, assign distinct lineage labels to its different
units. Every supported row is generated one unit at a time:

- Seed preparation creates one exchange unit within its original lineage.
- Ordinary updates and cross-context exchanges remain in that unit lineage.
- Whole-front retirement partitions its outputs into child units; neither
  child receives a carrier from another unit.

Induction implies that no subsequent native event of this unchanged law can
consume descendants belonging to two distinct units of the starting cut.
Applying the same argument at a retirement cut makes its child separation
permanent. This conclusion is independent of quantum correlations across units.

The verifier checks the 205 representative exchange-unit edges and the actual
seed preparation. A concrete control inspects two co-owned child seeds just
after retirement: their Kc contact is legal in the underlying native menu and
has a conserved native charge map, but it is absent from the actual supported
growth row. The exclusion is therefore an explicit support restriction, not
a consequence of absent shared ancestry or the charge-conservation identity.

This is consistent with, not a replacement for, the earlier
[fixed-activity obstruction and local repair](coupled_activity_obstruction_and_patch.md).
Simply adding that excluded contact to a normalized row cannot work. Merely
rescaling individual weights while preserving all fixed per-unit effects is
also excluded under that report's contracts. A positive local repair under
released activity is not yet a global coupled law.

## 6. Verification and premortem

The executable passes **23 checks**. Alongside the new witness, it reruns all
58 representative independent-order audits: 174 positive and 1,900 zero
comparisons, including shared-owner controls. Native charge, record and
positive-profile checks are rerun; the prior root and source hashes are
reverified. The first-eligibility assertion is independently checked on the
uncompressed full-state seed history, not only on the finite quotient.

| Premortem check | Status | Resolution |
| --- | --- | --- |
| Analytical before simulation | CLEAN | Finite interface classification and unit-lineage induction; no sampling |
| Observable well-defined | CLEAN, scoped | Enabled supported binary pair relation, not distance or curvature |
| Hidden assumptions | CLEAN | Original role routing and unit restriction disclosed; history bits diagnostic only |
| Algorithm artifact | CLEAN | Independent interaction orders give the same full state and probability |
| Effect size | CLEAN | Conditional probabilities given; quotient counts not treated as physical frequencies |
| Simpler explanation | CLEAN | Existing role/owner updates explain the effect; no new force or quantum-only claim |
| Falsifiability | CLEAN | A previously enabled target, order mismatch or hidden inter-unit edge defeats the corresponding conclusion |

An initial run reached certificate serialization but failed because rational
unit budgets were not JSON-serializable. Budgets are now stored as exact
rational strings, and the complete computation was rerun successfully. No
physics equation or acceptance condition was changed.

## 7. What this changes in the search

An extra quantum link variable is **not necessary to represent this local
effect**: the current owners and declared role routing already determine the
enabled relation. That does not prove such variables are unnecessary for an
unrestricted theory, or that the routing is selected from first principles.

The local version of the user's feedback picture is now concrete: events
update the operative interface, which changes which joint events can occur
next. Existing quantum state dependence can weight allowed events, but should
not be confused with the structural eligibility predicate established here.

The next architectural question is how to replace permanent unit confinement
with a jointly normalized law for overlapping or reconnecting interaction
domains. Before implementing a new mechanism, identify which parts of the
normalization and disjoint-order proofs require the disjoint unit partition,
and which can instead use the actual carrier inputs of each event. Keep unique
quantum-carrier ownership distinct from disjointness of possible interaction
domains: A-B and B-C are competing domains, not two copies of B.

This requires an explicit change of the support/continuation contract, with
the known birth/contact obstruction retained as a regression test. No general
replacement, new coupling, Bell protocol, pressure variable or emergent metric
is supplied by this audit. More depths of the unchanged unit model cannot
answer that architectural question.

## Reproduce

From the project root:

```powershell
python working/support_mediated_contact_opportunity.py
```

[Executable](support_mediated_contact_opportunity.py) and
[exact certificate with source hashes](support_mediated_contact_opportunity.json).
The existing simulator and law sources are unchanged. The
[stopping-boundary and Bell-readiness result](reunion_stopping_boundary_and_bell_readiness.md)
also remains unchanged; enabled reconnection is not a Bell violation.
