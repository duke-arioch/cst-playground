# A conditional generative context model: Ki fission with identical instruments

## Result and adoption status

There is a complete conditional process in which contexts are genuinely born,
all contexts follow the same local quantum instrument, and normalization and
the native disjoint-order comparisons hold at arbitrary finite population
size and history length. Each born context eventually fissions almost surely.

The construction changes a discrete routing decision: **Ki turns its two
outputs into two separate singleton contexts**, rather than returning both
to one context. F keeps one context. No separate birth-probability parameter
is introduced: the existing charge-sensitive Ki/F instrument supplies that
branch probability.

This is a **separate candidate**, not an unchanged extension of the frozen
58-interface exchange law. The fixed core/spectator asymmetry and crossed
membership exchanges are not retained: every context uses the old core-local
instrument. The physical charge maps themselves are reused unchanged.

The model is not adopted as fundamental dynamics. Its routing choice,
restricted menu, inherited activity-budget ansatz, charge group, quantum
profiles and initial state are supplied assumptions. Inter-context live
reconnection is absent. Binary context ancestry is imposed by the routing;
it is not a derived geometry or an argument for a particular spacetime
dimension.

Seventeen exact checks pass. No optimizer, fitted probability or depth ladder
is used. The arbitrary-population result comes from the proof below; local
owner-diagram enumeration checks its nontrivial cases.

## 1. What context creation can mean at the existing signatures

First make a restricted kinematic classification. Suppose a context-changing
operation consumes entire input contexts; its outputs alone form the nonempty
replacement contexts; untouched contexts are unchanged. Ignore type/color
assignment and new identity names, counting only anonymous output partitions.
This is an explicitly chosen locality class, not a classification of every
possible partial-context reassignment.

| Signature | Whole input contexts | Possible change in context count |
| --- | --- | --- |
| T: 1 input, 1 output | 1 | 0 |
| S: 1 input, 2 outputs | 1 | 0 or +1 |
| F: 2 inputs, 1 output | 1 | 0 |
| F: 2 inputs, 1 output | 2 | -1 |
| Ki: 2 inputs, 2 outputs | 1 | 0 or +1 |
| Ki: 2 inputs, 2 outputs | 2 | -1 or 0 |
| Kc: 2 inputs, 2 outputs | 1 | 0 or +1 |
| Kc: 2 inputs, 2 outputs | 2 | -1 or 0 |

This follows by counting the one or two nonempty blocks available on at most
two output ports. Native owner legality remains an additional condition: Ki/F
have incomparable input owners, while Kc has co-owned inputs. The table does
not make all these moves compatible or positive.

The old invariant arose because it chose inheritance for S and within-context
Ki. The new candidate chooses the +1 option for within-context Ki. It retains
S's inheritance option. These alternatives are not related by an output-name
permutation; symmetry does not choose between them.

T can still advance one member of a paired context as before. Such partial
updates do not change membership in this candidate and are not covered by the
whole-context counting table. The table does not exclude other architectures
that intentionally reassign untouched partners.

## 2. The complete candidate, not just an enabled extra move

A finite state contains a marked causal archive, live charge carriers, a
partition into contexts of size one or two, and a positive activity budget
m_c for each context, with sum_c m_c=1. The live quantum state can be correlated
with all retained records and with other contexts.

Every context has the same rule:

| Local owner phase | Normalized local event coefficients | Context update |
| --- | --- | --- |
| Singleton | S with coefficient 1 | Both outputs stay in one context |
| Co-owned pair | T on either member, coefficient 1/2 each | Context unchanged |
| Comparable pair | T on the lower-owner member, coefficient 1 | Context unchanged |
| Incomparable pair | Ki coefficient 2/3; F coefficient 1/3 | Ki makes two contexts; F keeps one |

Multiply every local coefficient by m_c to obtain its global scalar
coefficient. Apply the unchanged native charge/record map, including the
existing profile on Ki/F. Unconsumed carriers and contexts are untouched.
S and F retain m_c. Ki retires its input context and gives each singleton
child budget m_c/2. All inter-context live Ki/F/Kc and every other excluded
native action have zero support.

A minimal seed is one co-owned two-carrier context with budget 1 and a supplied
quantum state. There is no initially privileged spectator type, no preferred
child that continues the old context, and no adjustable initial scheduler
share in this one-seed example. More general initial collections may have
supplied positive budgets summing to one.

For a single seed, each budget is 2^(-d), where d is its number of ancestral
context fissions. It is reconstructible from the native-operation log and
this routing rule. The algorithm does not need a separate recorded choice
between two Ki routing outcomes: the candidate always assigns Ki the fission
interpretation. This changes the old log semantics; the old Ki/T identifying
word is not imported unchanged into this model.

## 3. Scheduling budgets: reused mechanism, explicit price

The programme already established the conserved-budget method for arbitrary
unary spectator forests in
[the branching-forest theorem](branching_forest_fork_extension.md). It is
reused here, not counted as a fresh discovery. What is new in this assembly
is its use for a population of identical recurrent quantum instruments whose
Ki outcomes generate further instruments.

The budgets are auxiliary probability data, **not** Z3 x Z3 charge,
unsigned-incidence conservation, energy, or a derived clock. Their use as
occurrence weights is a model choice. Reconstruction from a past log also
does not prove access by every internal observer.

There is a useful necessity statement inside the local-score scheduling
ansatz. Let W be the sum of local scores, r a positive birth-action score,
t a positive disjoint spectator-action score, and D the change in W caused
by birth. Suppose the spectator action preserves total score and the two
raw event scores are unchanged by acting on disjoint inputs. The square
defect is

```text
(r/W)(t/(W+D)) - (t/W)(r/W) = -D r t / [W^2(W+D)].
```

Thus that square requires D=0 whenever both paths are positive. A parent
budget must be redistributed, not duplicated, in this ansatz. Combining
conservation with output-exchange symmetry and **no payload-dependent budget
distinction** gives equal halves. This does not classify every history law
or prohibit charge-dependent scheduling outside the ansatz.

The countercontrol chooses uniformly among current contexts instead. A Ki
fission in one context and a disjoint co-owned-arm T in another then have
scalar path weights 1/18 and 1/12. The quantum profile is the same positive
factor on both paths, so it cannot repair the mismatch. Uniform current-context
selection normalizes each row but fails the required comparison.

## 4. Quantum normalization and charge-sensitive context birth

The inherited active effects are

```text
E_Ki = I + M/4,   E_F = I - M/2,
M(q1,q2)=g(q1)g(q2),  g(0)=1, g(nonzero)=-1/8.
```

At an incomparable pair, (2/3)E_Ki+(1/3)E_F=I. The other local phase menus
are trace-preserving. Therefore the total effect for all events of context c
is m_c I on the global state, and summing over contexts gives I. This holds
for arbitrary entanglement and record correlations; it is not a classical
independence assumption. The next selected context has probability m_c.

Conditional on selecting an incomparable pair, the context-birth probability
is the existing response

```text
P(fission | local decision, rho) = 2/3 + Tr(rho M)/6.
31/48 <= P(fission | local decision, rho) <= 5/6.
```

Thus the delivered charge state changes a structural outcome that now changes
context count. No new continuous birth coupling is fitted. Nevertheless the
profile and the choice to interpret Ki this way are supplied, so this is not
a first-principles derivation of a unique growth law.

All native quantum maps conserve total live charge, and the change of context
partition leaves the carriers' charges untouched. Context count increases
at Ki without creating live charge. Fresh records remain retained. Context
count and charge are different quantities.

## 5. Composition proof at arbitrary population size

Every finite state has finitely many actions. One event increases context
count by at most one and live carrier count by at most one. All complete rows
are normalized; products define consistent finite-history probabilities and
their infinite discrete-event path measure. No terminal cap or conditioning
on survival is required.

For factor-disjoint event comparisons there are two positive cases:

1. **Different contexts.** Each action preserves the other context's data,
   local instrument, budget and coefficients. Fission conserves total budget,
   so it changes no global denominator. The scalar factors and disjoint native
   maps commute. The two endpoint partitions and budgets agree.
2. **The same context.** With at most two carriers the only positive disjoint
   pair is the two T events from a co-owned pair. Their local products are
   (1/2)*1 in both orders, multiplied by m_c squared. The endpoint data and
   native charge maps agree as in the old return mechanism.

Zero-support comparisons also matter. An inter-context action never becomes
within-context under a disjoint supported event: context fission consumes
its entire input context, and cannot be disjoint from an event using one of
those carriers. Other updates preserve the memberships of untouched carriers.
Excluded Kc remains excluded. A forbidden unary event on a paired carrier
does not become a singleton S through a disjoint return update. The remaining
within-context T zeros are the same fixed return-menu comparisons as before.
Thus a legal zero cannot give a one-sided positive native square.

These local cases apply to any finite number of contexts and arbitrary
cross-context owner ancestry, including shared owners. They do not require
an enumeration of every global population. The marked endpoint comparison
retains the existing native birth relabeling and record conventions; this
is not a new theorem about all possible continuum foliations.

The audit enumerates every labeled owner preorder on up to four carriers
with at most two live carriers per owner. There are 1, 4, 28 and 342 such
diagrams for one through four carriers. Combining the one- and two-context
size cases gives 407 local fixtures, including supplied diagrams not required
to be reachable from the seed. Tests cover 60,849 local charge-effect columns
and 16,325 native squares: 835 positive, 15,490 zero, including 168 positive
shared-owner comparisons. These test the local proof, not a time-depth trend.

## 6. Contexts genuinely continue being born

An actual native seed history is T(A), T(B), Ki(A,B), beginning with a co-owned
pair in one context. It ends with two singleton contexts of budgets 1/2 each.
Both have positive S continuations. Their S events commute with scalar path
mass 1/4, even though the two input carriers share the Ki owner. Neither child
is frozen or assigned a privileged continuation role.

There is also a general almost-sure statement. Fix a born context of budget
m>0. Until its own fission, this budget stays fixed and its probability of
selection at each global event is m. Other contexts' births preserve that
probability, regardless of their number and of quantum correlations.

At most four selections of the context reach and execute a Ki/F decision:
S from a singleton, the two arm advances, then the decision. A failed fission
(F) returns to a singleton and repeats the same bound. Each decision has
conditional fission probability at least 31/48. Hence

```text
E[context selections until fission] <= 192/31
E[global events until its fission] <= 192/(31m).
```

The bounds apply under arbitrary intervening histories. Each born context
therefore fissions in finite event count almost surely. Induction on a finite
ancestral address, followed by a countable intersection, shows that every
finite node in the specified binary context genealogy is born and fissions
almost surely. Context count is consequently unbounded along almost every
infinite history.

There is no bound uniform over generation: descendant budgets decrease, and
the global waiting bound increases. This is discrete event count, not proper
time or an expansion rate. No finite-time explosion or cosmological scaling
claim is inferred.

Most importantly, the eventual binary genealogy was chosen by the fission
rule. Charges affect finite-event branch frequencies and internal histories;
the appearance of a binary genealogy is not evidence that those charges
selected a spacetime topology from competing possibilities.

## 7. Reconnection and other limits

After the first fission, let both singleton children undergo S. One output
from each child then has an owner incomparable to the other's. A Ki or F
between them is native-legal but remains zero in the candidate because the
inputs belong to different contexts. The verifier retains this control.
Cross-context Kc at a shared-owner boundary is likewise not admitted.

The signature table shows that F could reduce two complete singleton contexts
to one, and Ki/Kc could also repartition two consumed contexts. It does not
supply compatible positive coefficients or a general reconnection rule.
Simply adding pair rates and renormalizing reintroduces the same denominator
and support-comparison problems. No universal impossibility is claimed.

The present model is therefore a branching population, with native internal
reconvergences, inherited quantum correlations and shared ancestry, but no
later live reconnection between distinct contexts. It is not full native
support, not general interacting geometry, and not quantum gravity.

## 8. Programme decision and reproducibility

The earlier context-count invariant has been crossed by an explicitly declared
change of routing, with a complete compatible law rather than an isolated
allowed birth. The fixed core/spectator distinction is unnecessary for this
alternative generative example. However, this does not preserve or supersede
the original exchange law: it removes its exchange mechanism and changes what
Ki does to future membership.

Keep both constructions and their assumptions separate. Do not run deeper
tree simulations to establish birth or composition again; those questions
are settled for the candidate. The next distinct architecture question is
whether context birth can coexist with inter-context reconnection under one
consistent law, or whether another explicitly priced ingredient is needed.
No reconnection mechanism is adopted here.

The older budget method is credited rather than rediscovered. The
premortem keeps a constructed conditional model separate from derived physics;
the documentation records the support zeros and changed assumptions alongside
the positive construction.

| Check | Status | Reason |
| --- | --- | --- |
| Analytical first | CLEAN | Partition counting, conserved budgets and local squares precede population simulations |
| Observable defined | CLEAN | Context count is a defined partition property, not a geometric dimension |
| Hidden assumptions | CLEAN | Ki fission, identical profiles, restricted support and auxiliary scheduling are explicit proposals |
| Algorithm artifact | CLEAN | Complete local comparisons include zeros and shared owners; uniform-choice failure is retained |
| Effect size | CLEAN | Exact positivity and lifetime bounds, not a measured physical expansion rate |
| Simplest explanation | CLEAN | Binary ancestry follows the chosen rule and is not advertised as emergent spacetime |
| Falsifiability | CLEAN | A normalization, zero-square, charge, budget or offspring-fairness failure would reject the construction |

All seven checks are clean for this conditional interpretation. None selects
the routing or scheduling ansatz as a fundamental law.

[Verifier](support_generative_context_fission.py) and
[exact output](support_generative_context_fission.json): 17 checks pass.
Native CP/charge columns are rerun; previous reconstruction and older forest
source hashes are verified. The old probability-law optimizer and historical
forest census are not rerun or represented as new work. No old certified
file is overwritten.

Run with the existing dependencies, without -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_generative_context_fission.py
```
