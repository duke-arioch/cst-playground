# Operational system specification: capabilities, events and composition

**Working draft, 2026-09-04.** This organizes existing interfaces and missing
contracts. It does not adopt a new cosmological model or interaction.

## 1. Organizing idea and requirements

Treat an elementary event as the occurrence of a permitted local interaction.
The causal order records dependencies between occurrences. Operations specify
what happens to supplied inputs; live systems supply resources to later
operations. Some interactions also create durable readable records.

This is compatible with our causet dependency-history interpretation, not a
theorem that the universe is a computer. No external clock, scheduler or
programmer is assumed. Effective geometry must eventually be extracted from
the process, not supplied by the analogy.

The system must distinguish five questions:

1. **Type:** which input and output systems can an operation connect?
2. **Access:** can the inputs actually meet at the interaction site?
3. **Enabling:** are the required resources and conditions satisfied?
4. **Dynamics:** which enabled interaction occurs, with what amplitude or rate?
5. **Record:** what information becomes accessible afterward?

Requirements are explicit resource accounting, complete quantum outcomes,
appropriate symmetry, and composition without hidden access to a global past.
We have answers on specific interfaces, not one selected answer to all five.

## 2. Status vocabulary

| Status | Meaning |
|---|---|
| Contract | Established identity or obstruction under the source's hypotheses |
| Benchmark | Constructed process with supplied state, representation, support or weights |
| Candidate | Algebraic map or interface without a complete physical implementation/composition certificate |
| Open | Required choice or construction not yet supplied |

An algebraic contract does not certify local implementability. A benchmark
pass does not derive its inputs or certify a different model. This document
adds no prediction IDs, numerical gates or fundamental event types.

## 3. Layers and data types

These are conceptual components, not a universal tensor-factorization claim.
Gauge constraints and shared histories can obstruct factorization; the latest
two-layer benchmark supplies a particular one explicitly.

| Component | Content | Access and status |
|---|---|---|
| Causal history C | Events, partial order and explicitly supplied marks | Dependency structure, not a database every event can query |
| Native archive A(C) | Edge quantum factors and their decorations | Persistent factors; being in a future event's past does not grant arbitrary local control |
| Live interface Q | Carriers and their owners/tips | Exclusive resources in the port benchmark, not identified with fresh edge factors |
| Retained records R | Published outcome/pointer registers | Copyable in the declared classical basis when delivered; not automatically available everywhere |
| Derived views V | Incidence q=B_plus a, loop observables, support summaries | Not independent memories; physical publication is a separate operation |
| Environment/sink E | Merge provenance, retired context, purification partners | Explicit global accounting even when inaccessible to an observer |
| State Omega | Quantum state and correlations on a chosen interface | Not assumed to factorize; boundary-state choices are not dynamical laws |
| Operation law L | Signatures, maps, enabling and selection rules | Several conditional constructions; no unique selected law |

At a fixed marked C, the current two-layer benchmark uses

```text
H(C) = A(C) tensor Q tensor R_old
A(C) = tensor_(e in Hasse(C)) l2(F3^2)
Q = four persistent qutrits.
```

This is a fixture. Nine decoration labels do not mean nine operations or event
species. Four ports and three matching colors are not inferred fundamental
counts. Additional environments are explicit when a dilation needs them.

Three different contracts often called conservation must remain separate:

- **Native consistency:** q belongs to the image of B_plus because it is
  computed from edges. This does not conserve the naive vertex-charge sum.
- **Symmetry compatibility:** representations match through a specified map.
  Suitable intertwiners preserve sectors; channel covariance alone is weaker.
- **Resource accounting:** a consumed live input cannot also serve a competing
  operation as an independent copy. Its historical producing event persists.

None of these selects an energy, clock rate or continuum conservation law.

## 4. Events are not automatically complete classical audit records

Distinguish a causal occurrence, our formal description of a possible history,
and a physical system recording an outcome. Only the third is an accessible
audit entry. Orthogonal records of alternatives remove interference in the
description that ignores those records. Making every event a complete
classical log of its alternative would therefore add a physical assumption.

An event may transport or coherently transform information without publishing
its value. An observer is an internal process/subsystem with an accessible
read algebra and memory, not every event by definition. A specified read
interaction is observer-like; repeated memory-bearing interactions can form
a larger observer process. Consciousness is not a prerequisite in this usage.

There is also an open **granularity contract**: an arbitrary decomposition of
one channel into mathematical functions must not automatically add physical
events. We must specify elementary event-generating interactions and any
allowed refinements. A causal birth, an algebraic simplification and a
software helper call are not interchangeable. Equivalent endpoint channels
alone do not identify their causal implementations.

## 5. Contract template for every proposed operation

```text
name / capability family:
status and source:
input types and gauge representations:
input owners, locations and delivery routes:
access: consume / retain / classical read / coherent control:
enabling condition:
map or instrument, with every outcome:
output types, owners and representations:
event/edge update, if any:
records and environment retained:
conservation and covariance obligations:
independent-operation composition rule:
shared-input conflict rule:
selection weight/amplitude/rate: supplied / derived / unspecified
falsifier and remaining assumptions:
```

Quantum outcome maps must be completely positive and linear on density
operators; their sum is trace preserving for a complete instrument. A
conditioned branch is not a deterministic operation. Reversible descriptions
include ancillas and provenance. An unknown quantum state is not a classical
argument that can be inspected or copied without a specified interaction.

## 6. Capability families, not a fixed list of event species

| Family | Input -> output capability | Current position |
|---|---|---|
| Extend support | Legal precursor and preparation -> new maximal event and edge factors | Native append contract; preparation and selection remain choices |
| Continue/transport | Owned live input -> successor-owned output | Port benchmark; not an encoding into each new Hasse edge |
| Join/reconverge | Delivered arms -> common-future interaction | Geometry capability exists; joining does not itself deliver all historical data |
| Merge payloads | Data systems -> aggregate plus provenance | Exact-sum contract, not synonymous with joining or deletion |
| Distribute/split | Specified input -> several owned outputs | Route factors, prepare ancillas, encode entanglement or copy a classical register: distinct operations |
| Coherent transform/route | Accessible quantum data -> transformed data | Relative-mode map is algebraically valid; shared-past local implementation remains missing |
| Publish/read | Accessible observable and pointer -> correlated outcome branches | Complete maps on specified supports; access and activation still need contracts |
| Control from a record | Delivered proposition -> specified operation choice | Located-record growth benchmark with supplied laws and domain |
| Retire/change access | Active system -> retained sink and reduced accessible interface | Conditional construction, not deletion or deterministic coherent contraction |
| Native/carrier exchange | Edges and gauge-represented carriers -> correlated outputs | Missing local interface; neutral-carrier Haar baseline supplies no variable native input |

One elementary event may combine capabilities; one capability may require
several causally ordered events. An exact aggregate cannot reversibly replace
all decomposition information without retaining that information somewhere.
Splitting is not arbitrary-state cloning. "Cohere" is not a generic inverse
of an unread measurement: restoring subsystem coherence generally requires
the relevant correlations/environment or a conditioned operation. A terminal
contraction cannot simply be renamed a deterministic local merge.

## 7. Three concrete contract cards

### A. Executable two-layer birth

**Benchmark.** Inputs are the current marked causet, selected owned port pair,
schedule, native archive and older records. Pair tips determine the precursor.
Availability enables the candidate; a supplied uniform 1/6 weight selects
among the six pairs. Outputs are a new event, updated tips, one or two Haar
edge factors, the updated carrier system and a binary record.

```text
J_(p,r) = (1/sqrt(6)) (V_p tensor K_(p,r) tensor I_Rold).
```

All branches are retained. Older archive factors and records are acted on by
identity; current incidence views acquire the new-star increment. Disjoint
pairs commute after event/record renaming. Overlapping pairs change ownership
and the next precursor. Geometry selection is state blind in this benchmark,
although carrier outcomes can depend on carrier state.

Source: [two-layer composition](two_layer_archive_carrier_model.md).

### B. Native loop publication with missing delivery

**Archive instrument, incomplete local implementation.** Publishing
h=a-b+c-d requires the relevant information at the interaction site. Fresh
c,d and independent neutral carriers lack the old contribution a-b. A global
loop projector is not a transport protocol. Delivered records, covariant
messages or coherent encoding would change the input contract, each with
preparation and composition costs.

Sources: [transport](two_reader_transport_model.md) and
[newborn interface](newborn_native_interface_audit.md).

### C. Next specification target: a vertex intertwiner

**Open, not adopted charged matter.** Inputs and outputs carry explicitly
named representations, owners and delivery routes, including every ancilla,
new edge factor and provenance/environment output. For a closed isometry T,
with all relevant boundary gauges g accounted for, require

```text
T U_in(g) = U_out(g) T,       T* T = I.
```

For finite abelian character representations, compatible total input and
output characters must match, with orientations and dual representations
explicit. This classifies possible blocks, not their amplitudes, the species
of carriers, the origin of their inputs or the selected occurrence. Quantum
information may reside in multiplicity spaces. Native incidence consistency
is checked separately; it is not replaced by this symmetry equation.

A covariant open channel needs an environment contract and cannot silently
replace the closed equation. The desired first deliverable is a signature
table: allowed input/output combinations, obstructions and necessary retained
resources. Only then choose a small map and test local access and composition.

## 8. Input availability: enabling versus occurrence

Input availability can constrain operations intrinsically, without an external
clock checking the universe. Candidates may require a causal configuration,
owned live systems, a delivered record or a particular representation sector.
An absent resource cannot be replaced by a query of the global history.

However, availability alone does not determine which competing operation
consumes a shared input, whether an enabled operation must eventually happen,
how coherent alternatives are weighted, or what happens at a dead end.
"Every enabled operation fires" requires a conflict and composition rule.
Fairness, waiting times and selection probabilities are separate assumptions.
This does not require an external scheduler; it identifies an intrinsic law
that is still missing.

Classical type/record guards differ from "inspect an unknown quantum state
and decide if ready." Quantum guards require effects/instruments or coherent
controls, with backaction and any no-operation branch included. Attaching
arbitrary amplitudes to legal classical transitions does not supply a
normalized quantum growth law or a comparison space for different outputs.

### Events or the reality they create as inputs?

A useful working answer is **an accessible causal boundary with state**.
Causal configuration establishes dependencies; delivered physical systems
carry quantum information and records. We need not choose between the bare
poset alone and a second unexplained reality behind it.

An effective geometric quantity would initially be a derived observable. If
we instead add it as an independent control variable, it needs its own state
and update rule. Existence in the global mathematical description does not
imply accessibility at an event.

## 9. Composition and continuation obligations

```text
typed resources + delivered state/records
                    |
               enabled menu
                    |
          selection/evolution rule       [not uniquely selected]
                    |
              local operation
               /          \
       live outputs      retained history/records
               \          /
           next accessible interfaces
```

Audit each candidate for:

1. Sequential matching of spaces, representations, ownership and preparation.
2. Complete normalized outcomes, including failure/no-read branches.
3. Independent interchange, with record branches and endpoint identification.
4. Shared-resource conflicts: shared-past support is not independent access.
5. Historical accounting, including merge provenance and inaccessible sinks.
6. Distinct symmetry tests: vertex gauge, port exchange, decoration
   automorphisms and refoliation are not the same check.
7. Continuation: outputs really provide inputs for later operations. Report
   dead ends and repeatedly trivial sectors, rather than adding a hidden reset.
8. Granularity/refinement: any replacement of an event by smaller operations
   preserves the claimed observables and history semantics.

The CSG Bell ratio is not imposed on every new category by default. If used,
state it as an additional contract. Neither ordinary no-signalling nor a
disjoint-port square proves that ratio automatically.

## 10. Work order and destination

The next objective is a small typed set of operations whose outputs supply
each other's inputs without undocumented resources, not another geometry
curve. Recommended order:

1. Classify minimal vertex representation signatures and retained resources,
   including neutral-carrier controls.
2. Select one signature, verify local implementation, and ask whether it can
   create variable input for a later read.
3. Compose a short preparation -> transport/exchange -> optional read example,
   retaining every branch and reference system.
4. Identify where input availability leaves competing choices; assess
   selection rules explicitly rather than silently retaining fixture weights.

These are proposed tasks, not completed constructions. Failure of a minimal
signature should inform the capability specification, not prompt an arbitrary
growth-weight adjustment. Nontrivial initial native sectors and delivery of
already published invariant records remain alternative routes; nothing here
selects charged carriers over those alternatives.

Geometry remains downstream: a defined process, intrinsic observables of its
generated structures/states, and then evidence for geometric or scaling
behavior. An operation vocabulary alone does not establish spacetime or QG.

## Sources and maintenance

- [Native archive/views](all_causet_edge_haar_state_process_theorem.md)
- [Augmented composition](two_layer_archive_carrier_model.md)
- [Current interface classification](newborn_native_interface_audit.md)
- [Failed fresh-edge/live-port identification](native_live_port_bridge_audit.md)
- [Coherent routing/locality limits](relative_mode_coherent_routing.md)
- [Addressed transport costs](two_reader_transport_model.md)
- [Exact-sum provenance](covariant_exact_sum_channel_purity_theorem.md)
- [Located-record control](located_record_open_growth_assembly.md)
- [Retirement versus contraction](polarization_retirement_operational_modularity_theorem.md)
- [Programme ledger](exact_sum_coarse_graining_programme_regroup.md)

Older phrases such as "public incidence" or "irreversible event" require
these distinctions: a derived view is not automatically a published register,
and occurrence is not synonymous with measurement. This specification does
not retrospectively alter source theorems or merge alternative constructions.

The system-design skill supplied the interface/ownership/composition format;
the documentation skill supplied status and source organization. No numerical
experiment or new physical mechanism was introduced for this draft.
