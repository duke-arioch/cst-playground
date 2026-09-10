# Native contact renewal: possible from one seed, still confined to contexts

## Decision

**A supplied native growth rule can create new contexts and renew contacts
indefinitely from one seed, with complete normalized quantum instruments and
native disjoint-order consistency. It does not yet solve fresh inter-context
contact.** The successful contacts remain internal to inherited contexts.

This is a separate candidate, not an unchanged extension of the
[pending-contact mixture](joint_pending_contact_completion.md). It neither
replenishes that mixture's inter-context matching edges nor supplies its
missing activation law. It answers a narrower existence question: native
event-based renewal does not intrinsically require a finite contact list,
a prepared multi-context cut, or inconsistent resetting of remote weights.

The important remaining distinction is **fresh events versus fresh partners**.
This construction gives arbitrarily many fresh interacting event versions,
including within newly born contexts. It does not allow carriers belonging
to established different contexts to choose one another as new partners.

Do not run more contact-renewal depth tests. The next architecture question
must be birth plus context reassignment/exchange under one law, with those
interfaces treated jointly. The earlier fixed exchange model and this
generative example are not automatically compatible pieces of that law.

## 1. Prior results and the changed assumptions

The old [regenerative pair component](regenerative_pair_component.md)
already established repeated internal contacts. Renewal itself is not a new
discovery. The [fission candidate](generative_context_fission_model.md) gave
identical contexts and unbounded context birth, but broke the parent pairing
at Ki. The pending-matching construction supplied initially possible
inter-context contacts but exhausted its finite list.

Here we combine internal regeneration and event-based offspring creation
in a different way. A logical arm advance is now a real native **S**, not
T: one output continues the parent's pair and the other starts a new context.
All contexts, including new children, have the same instrument.

The supplied choices are substantial and explicit:

- Replace the two paired-arm T events by S events.
- For an S on a paired arm, route S0 back into the parent context and S1
  into a new singleton context.
- Internal Ki retains its paired context rather than fissioning it.
- Track positive activity budgets on individual live endpoints, summing
  to the context budget and globally to one.
- Split the consumed endpoint's activity budget in fractions eta and
  1-eta between its continued and new-context outputs, for 0<eta<1.
- Retain the inherited active Ki/F instrument, group and profile.
- Forbid all cross-context binary operations and all other excluded events.

No eta is fitted or selected. The test values 1/2 and 1/3 are exact controls;
the proof treats the entire open interval. Selecting S0 is a supplied output
convention, **not** derived from the native S map's output symmetry. This
round does not certify an output-exchange-invariant replacement for that
future routing. These assumptions are not being adopted as fundamental law.

The endpoint budgets are auxiliary scheduling data, not charge, energy,
distance or a physical clock. Given the seed, eta and routing convention,
they are updated deterministically from the operation log. No extra physical
matching record or global activation event is appended.

## 2. Complete row and context updates

Each context contains one or two live carriers. Let M be the sum of its
endpoint activity budgets. Its contribution to the global row is:

| Phase | Scalar coefficient(s) | Update |
| --- | --- | --- |
| Singleton | S: M | Put both outputs in its paired context, budget M/2 each |
| Co-owned pair | S on either arm: M/2 each | Continue S0 in parent; S1 founds a child context |
| Comparable owners | S on lower-owner arm: M | Same branch-emission routing |
| Incomparable owners | Ki: 2M/3; F: M/3 | Ki keeps pair; F gives one singleton in the same context |

For an arm S whose consumed endpoint has budget b, the continued endpoint
gets eta*b and the emitted child gets (1-eta)*b. The untouched endpoint's
budget is unchanged. Every other context is unchanged. F combines the two
endpoint budgets; Ki preserves them.

There is a closed local budget/owner invariant. Co-owned and incomparable
pairs have equal endpoint budgets. In a comparable pair, the upper-owner
endpoint has eta times the lower endpoint's budget. A co-owned pair with
budgets M/2,M/2 becomes comparable after the first arm S, with budgets
eta*M/2,M/2. Advancing the lower arm then makes the owners incomparable
and the two retained budgets equal again. Ki and F return to allowed phases.

The invariant restricts admissible supplied states; it is not claimed for
arbitrary independently assigned endpoint budgets. It holds from the single
seed and is preserved by every positive event. Cross-context causal ancestry
is otherwise unrestricted in the local proof and fixture tests.

## 3. The nontrivial bookkeeping check: use the consumed endpoint's budget

Start with a co-owned parent of mass M. After both independent arm splits,
the final budgets are

```text
parent context:       eta*M,
child emitted by A:   (1-eta)*M/2,
child emitted by B:   (1-eta)*M/2.
```

These agree in either order. Both scalar path products are

```text
(M/2) * [(1+eta)M/2] = (1+eta)M^2/4.
```

An apparently simpler whole-context allocation would fail. If each emission
gave its child (1-eta) of the *current whole-context* budget, the first child
would get (1-eta)M and the second eta(1-eta)M. Swapping the independent
emissions swaps those unequal allocations between the A and B children.
Their difference is (1-eta)^2 M>0. These budgets affect subsequent event
probabilities, so the disagreement is not removed by relabeling birth order.

This rejects that allocation recipe, not every possible whole-context
scheduler. Endpoint-local allocation is sufficient in the present model.
The key point is that data assigned by independent births must commute,
not only the two scalar probability products.

## 4. Quantum normalization and arbitrary-population composition

S has identity effect even though it is not the identity channel: it creates
two charged outputs and retains its input record. The active contacts obey

```text
E_Ki = I + M_charge/4,
E_F  = I - M_charge/2,
(2/3)E_Ki + (1/3)E_F = I.
```

Here M_charge denotes the inherited charge-profile operator, not the
activity budget M. Each context's complete event effect is its activity
budget times I. Total activity is conserved under every update, so summing
all contexts gives I on any global input state, including entangled states
and correlations with retained records.

The native maps conserve total live physical charge. A context's charge need
not be separately conserved: an arm S can deliver some of its input charge
to the new child. Even a zero-charge input can split into nonzero x and -x.
Counting the same charge in both live outputs and archived records would be
incorrect; the retained provenance does not constitute another live charge.

For disjoint events in different contexts, each action preserves the other's
current data, budget, menu and native map. New child creation changes no
global denominator because total activity remains one. Within one context,
the only positive disjoint pair is the two S emissions from co-owned arms.
Their scalar products and final budgets agree by the calculation above.
The native positive-root S maps act on disjoint input factors, including
the shared-owner case, and agree with the inherited record conventions.

Zero comparisons also close. A binary action whose two untouched inputs
belong to different contexts cannot become internal after a disjoint event:
emission moves only descendants of its consumed input, and contacts never
merge contexts. T and Kc stay excluded. S on an upper comparable arm is
excluded; after the lower S the pair is incomparable, where S remains
excluded, so no one-sided positive S/S path appears. The remaining cases
are unchanged phase-menu cases. The verifier checks these against the full
native menu, not just pairs of positive actions.

Thus the complete marked process is consistent at all finite history
lengths and any finite population. Native order comparisons and equality
of fixed-phase Kraus columns imply equality on matrix units, not merely
charge-basis probabilities. This is the stated native comparison contract,
not a new Bell-causality or general refoliation theorem.

## 5. Contacts are renewed from an actual single seed

Start with one live carrier R, one context, budget one and a supplied quantum
state. Its S creates the pair A=S0(R), B=S1(R). Those carriers can each S in
either order. Their S0 outputs remain in the parent context; the two S1
outputs are new singleton contexts. The continued owners are now incomparable,
so their Ki/F contact has positive weight. There is no finite contact list
in the initial data and no later cut where the law changes.

After either contact outcome the parent repeats the same mechanism: Ki
returns a co-owned pair, while F returns a singleton which first S-splits
into a co-owned pair. Every emitted child starts from the same singleton
rule, prepares its own pair and can execute its own contacts. The verifier
replays a parent Ki and a child's F from the actual single-seed history.

The child's first preparation and the rest of the parent's evolution are
checked with the child already present at their common cut. There is no
claim to commute an event on a newborn input before that input's birth.
All comparisons across that birth are already covered by the native menu
and local state-update proof from the original seed.

## 6. General renewal, not a long-run observation

Consider a context just after a contact, with activity budget M. It is either
singleton or co-owned. In at most four of its own selections it prepares
its pair if necessary, emits two child contexts, and performs its next
Ki/F contact. During this cycle its budget is at least eta*M>0. Remote
growth never changes its selection probability. Consequently

```text
E[global events to the next completed cycle] <= 4/(eta*M).
```

After that cycle, its retained budget is eta*M and its two children each
have budget (1-eta)M/2. Any fixed finite number of cycles therefore completes
almost surely. Taking a countable intersection shows that every born context
completes infinitely many cycles almost surely. Each cycle produces two
children, and no context is removed; context count tends to infinity.

The conditional probabilities at each contact remain uniformly bounded:
P(Ki)>=31/48 and P(F)>=1/6 for every allowed density matrix. Thus both kinds
occur infinitely often along each context's contact sequence almost surely;
independence of successive quantum states is not required. The argument uses
conditional bounds, not repeated preparation or a state reset.

There is no uniform event-time bound across cycles: a retained context's
budget after k complete cycles is eta^k times its initial budget. These are
global discrete event counts, not proper times or expansion rates. No
continuum limit, critical exponent, or finite-physical-time claim follows.

## 7. Why the original inter-context problem remains open

Keep the previous meaning of **context**: an inherited group of one or two
live carriers carrying a local instrument. Do not rename the two arms as
separate contexts merely to call their eventual Ki an inter-context contact.

In this construction every binary event consumes inputs from one context.
After emission, the child's future cannot feed back into the parent's
context, nor can two established children exchange carriers. The current
partition is inherited, enlarged by new child blocks, never merged or
crossed. This is an immediate support invariant of the supplied rule, not
a new theorem that physics prohibits such exchanges.

An explicit legal zero exposes the limitation. After the two parent arm S
events, a continued output of A and the emitted child of B have incomparable
owners. Their cross Ki is native-legal but has coefficient zero because
they are in different contexts. It remains a limitation even though each
context has infinitely many future contacts of its own and the quantum
state can correlate the groups.

This is consequently a branching family of internally interacting contexts,
not a sustained network of inter-context contacts. The new events and new
child instruments are real; new partner freedom has not been derived.

The previous pending-matching construction allows an initial inter-context
contact but exhausts its supply. This construction renews internal contacts
and births forever but retains context confinement. Together they locate
the missing joint construction; they cannot be spliced together without
checking the boundary and exchange squares that separately constrained them.

## 8. Programme decision and audit

The requested fresh **inter-context** eligibility mechanism is still open.
The narrower positive result shows that native renewal and unbounded context
creation can coexist from one seed. We should stop framing the difficulty
as an inability to replenish contacts in any sense. In these constructions
it is the compatibility of growth with **partner reassignment across inherited
groups** that has not been established.

The next meaningful target is a joint birth/exchange rule with an explicit
positive cross-context witness from the original seed. The old fixed exchange
model is evidence that crossing is possible on another support, not permission
to import its coefficients unchanged here. More renewal depth tests or
selection of eta would not solve that problem. This candidate is not adopted
as fundamental dynamics or promoted to geometry.

[Verifier](support_native_contact_renewal.py) and
[exact output](support_native_contact_renewal.json): fourteen checks pass.
The exact local audit covers 814 owner/budget fixtures and 32,650 native
comparisons: 1,670 positive and 30,980 zero, including 336 positive
shared-owner squares. There are 43,254 active-effect column checks and 810
direct new-birth/continuation input-column comparisons with 65,610 nonzero
entries. The all-length and all-eta conclusions rest on the analytic proof,
not extrapolation from the two control fractions or local owner diagrams.

An initial implementation mistakenly reused a mutated budget dictionary
between alternative actions. Successor partition validation caught it before
any certificate was produced; each alternative now starts from a fresh copy.
The complete audit above was rerun after that correction. No previous
certified source or result was overwritten.

The native column, charge and character checks are rerun. The preceding
pending-contact certificate and its listed source hashes are checked, not
its whole census rerun. The ordinary regenerative phase menu and native
maps are inherited; the S-emission routing and endpoint budget rule are new.
The old pair's reduced stationary-charge result does not carry over because
physical S now sends charge to children.

| Premortem check | Status | Scope |
| --- | --- | --- |
| Analytical first | CLEAN | Solve local routing and budget squares before any population simulation |
| Observable defined | CLEAN | Native contacts, emitted contexts and inherited grouping, not a geometric metric |
| Hidden assumptions | CLEAN | Changed S/T menu, S0 selection, eta, budgets and closed-context support are explicit |
| Algorithm artifact | CLEAN | Final activity allocations and full native maps agree, not only scalar path weights |
| Effect size | CLEAN | Exact positive witnesses and conditional all-length bounds; no physical-time claim |
| Simpler explanation | CLEAN | Repeated internal contacts are not mislabeled as new inter-context partnerships |
| Falsifiability | CLEAN | A failed budget/square invariant or renewal premise rejects the scoped construction |

The premortem prevents replacing the requested inter-context mechanism by
a renamed internal one. The documentation skill records the positive renewal
theorem and the remaining confinement together. No literature-novelty,
selected law, additional physical charge, Bell-causality, geometry or QG
claim is added.

Run without -O, with the existing dependencies:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_native_contact_renewal.py
```
