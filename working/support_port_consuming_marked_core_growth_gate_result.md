# Four-port marked-core growth gate

## Verdict

**PORT-CONSUMING AUGMENTED CST PASS / ACTIVE RECURRENCE CONDITIONAL ON THE
BOUNDARY STATE.**

The frozen interface pieces compose in a small, explicit model. One genesis
event emits four physical boundary-token lines. Each birth chooses one of the
six unordered port pairs uniformly, consumes their current tips, and replaces
both tips at the newborn event. The selected tips and their cut register are
the marked read core. If their owners are incomparable, the newborn is their
intrinsic two-parent common future and the bridge read is available.

The four qutrit carriers persist along the token lines. A closure whose
`K4`-edge color equals the durable schedule `lambda` receives the bridge
Lüders instrument; every other transition writes a fair binary record. No
fresh internal state is silently prepared at a birth.

## Why four ports solve the coloring/serialization interface

The six edges of `K4` split canonically into three perfect matchings. Every
port permutation in `S4` induces a permutation of those three colors, with
maximum joint port/color covariance residual
`3.747e-16`. Thus the ternary schedule is a
covariant quotient of the physical port register, not a named external color.

Disjoint port pairs consume disjoint resources. Their decorated final states
and path probabilities agree in both birth orders, and their full Kraus
families commute with residual `0.000e+00`.
Overlapping pairs share a token: after the first event, the second marked core
has changed and the second event lies in its causal future. It is therefore a
physical serialization, not a failed spacelike DGC square.

The port log gives an exact local bound:

```text
maximum Hasse indegree  = 2
maximum Hasse outdegree = 2
```

The depth-6 exhaustive census visits
`55987` history nodes and
finds no violation.

## Frozen Stinespring interface

The bridge Kraus maps act on the selected pair, tensor the identity on the two
unread ports, and write orthogonal records. Trace preservation, recorded
isometry, label covariance, and unread-archive residuals are all below
`1.110e-15`. The carrier dimension is
`81 -> 81`: this is the retained-record/cone-Q transport pattern, not the
earlier repeated fresh-support ansatz.

## Exact recurrence theorem

The causal geometry reduces to the preorder of the four current tips. From
genesis there are `28`
reachable states and a unique stationary law. The exact transfer calculation
gives

```text
two-parent closure frequency       = 4/25
closure frequency in each color    = 4/75
subleading eigenvalue modulus      = 0.166667
```

For the coherent carrier, a relevant sharp/fair read has `D^2=2/9` and the
bridge expectation is QND. Hence every schedule pair obeys, almost surely,

```text
A_N/N -> 16/675,
limsup (1/N) log |V_N| <= -8/675.
```

This is the recurrence result the previous identifiability gate could not
state: activity is now an actual decorated-growth functional, not birth-index
time imposed on a fixed support.

The maximally mixed completion has zero initial sharp/fair bias and is fixed by
the nonselective channel. This statement is deliberately nonselective. It does
not imply pathwise `A_N=0` after records are retained and the same ports are
remeasured: the all-depth feedback gate shows that QND records sort its bridge
spectral sectors and generate later predictive activity. The augmented
dynamics still does not select the active boundary state.

## Scope and price

This is a complete finite toy process, not yet a realistic cosmology:

```text
derived inside the model    normalization, bounded degree, DGC squares,
                            CP transport, exact recurrence rate
declared new structure      four physical port lines and their genesis state
free boundary datum         internal four-qutrit state / record policy
still classical             unread pair-selection geometry marginal
```

The fixed four-port frontier will strongly constrain width and continuum
behavior. Its purpose is to establish the missing CST-to-quantum growth
interface with no hidden clock. Geometry backreaction and scalable port number
remain later gates.

`tau` is untouched: it remains the separate `K_tau` history-presentation
coordinate. The active/dark port-carrier choice must not be renamed `tau`
without an additional coupling law.

## Gates

| test | status |
|---|---|
| six_pair_transition_law_is_positive_and_normalized | PASS |
| K4_one_factorization_is_covariant_under_all_S4_port_permutations | PASS |
| disjoint_port_births_reach_the_same_decorated_state_with_equal_path_weight | PASS |
| overlapping_port_births_change_the_marked_core_and_are_causally_serialized | PASS |
| port_consumption_bounds_Hasse_in_and_out_degree_by_two | PASS |
| recorded_local_bridge_maps_are_CPTP_isometries_with_orthogonal_records | PASS |
| bridge_instrument_is_label_and_joint_port_color_covariant | PASS |
| unread_port_carriers_are_exact_archive_spectators | PASS |
| disjoint_closure_instruments_commute_outcome_by_outcome_for_all_inputs | PASS |
| disjoint_record_resolved_quantum_square_closes | PASS |
| tip_preorder_chain_has_a_unique_stationary_law | PASS |
| stationary_two_parent_closure_frequency_is_exactly_four_over_25 | PASS |
| stationary_closure_colors_are_exactly_uniform_four_over_75 | PASS |
| coherent_schedule_pair_activity_rate_is_exactly_16_over_675 | PASS |
| coherent_bridge_record_distance_is_exactly_sqrt2_over_3_and_QND | PASS |
| maximally_mixed_completion_is_nonselectively_invariant | PASS |
| no_fresh_internal_state_is_prepared_at_each_birth | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The 28-state exact preorder transfer replaces a long simulation. |
| Observable well-defined | CLEAN | Activity is attached to intrinsic two-parent port closures and durable records. |
| Smuggled assumption | FLAG PRICED | Four physical ports and their initial carrier state are new boundary structure. |
| Physical vs algorithmic | CLEAN | Disjoint orders close; overlapping token use creates a causal dependency rather than using birth index. |
| Effect size | CLEAN | The coherent activity rate is the exact nonzero rational `16/675`. |
| Simplest alternative | CLEAN | The construction is openly a bounded-width quantum circuit on a causet, not yet emergent spacetime. |
| Falsifiability | CLEAN | Loss of stationary closures, a nonzero DGC residual, or failure of the degree-two bound would reject it. |

Reproduction:

```text
python working/support_port_consuming_marked_core_growth_gate.py
```
