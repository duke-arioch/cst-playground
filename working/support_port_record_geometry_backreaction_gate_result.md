# Port-record geometry-backreaction gate

## Verdict

**PASS: A NONZERO, LOCAL, MEASUREMENT-MEDIATED QUANTUM-TO-CAUSAL-GEOMETRY
CHANNEL EXISTS IN THE FOUR-PORT MODEL.**

A sharp bridge outcome at one schedule-matching edge can alter later port-pair
selection without changing the probability of its spacelike complementary
edge. The effect is not created by a state-dependent global normalizer: every
kernel has total unnormalized weight six exactly.

This is genuine backreaction in the limited but operationally sharp sense

```text
four-qutrit carrier -> physical bridge instrument -> durable record
                     -> later append-pair distribution.
```

It is not yet a coherent path integral over geometries. It is an objective
quantum instrument followed by classical causal feedback.

## The derived response direction

For one recorded matching edge `e`, its stabilizer has three pair orbits:

```text
same edge             multiplicity 1    response +4
disjoint complement  multiplicity 1    response  0
crossing pairs        multiplicity 4    response -1 each.
```

Bell locality fixes the complement response to zero. Constant total weight
then fixes `+4 + 4(-1)=0`. The corresponding constraint space is
one-dimensional; only the overall scale remains.

For the two causally latest sharp heads `r_e in {0,+1,-1}` of the schedule
matching,

```text
p(q | r) = [1 + gamma sum_e r_e h_e(q)] / 6.
```

Positivity for every two-head state holds exactly for
`|gamma| <= 1/4`; immediately outside that interval the minimum probability
is negative. The sign is outcome-label convention, so the physical free
magnitude may be taken as `0 <= gamma <= 1/4`. No present axiom selects it.

## Locality and composition

All 24 port permutations, including their induced schedule and record
permutations, give covariance residual
`0.000e+00`. A record on `e` leaves its disjoint
complement at probability `1/6` exactly. Conversely, a naive boost followed by
global normalization leaks the outcome to the complement; that rejected
control has signal `0.013913`.

Two complementary sharp births close the entire record-resolved square:

```text
geometry residual              0.000e+00
path-probability residual       0.000e+00
weighted quantum-state residual 2.169e-19
```

The pair-selection law plus the quantum record instruments is trace preserving
to residual `6.661e-16`. Thus the classical feedback
does not merely condition an analyst's posterior; the record is a physical
output register in the append law.

## A state changes unread future geometry

At maximal allowed coupling `gamma=1/4`, the coherent carrier has sharp-record
mean `2 sqrt(2)/3`, whereas `I81/81` has mean zero. After marginalizing the
published outcome, their next-pair geometry distributions have exact total
variation distance

```text
TV(coherent geometry, dark geometry) = sqrt(2)/9 = 0.157134840.
```

Conditioned positive and negative records differ by TV `1/3`. Fair records and
failed closures do not update an active sharp head, so random publication alone
cannot counterfeit this signal.

This answers the previous gate's open question positively: quantum carrier
state can affect the causal append distribution while normalization, symmetry,
Bell locality, and DGC all survive.

## Why the memory remains append-only and bounded at the read

The full record log is never rewritten. For either edge of the fixed schedule
matching, successive sharp records are causally ordered; the active feedback
value is simply the unique latest one. A depth-5
census over `23328`
schedule histories finds causal-order residual
`0.000e+00`.
There are always two active head slots, although the durable audit log grows.

This policy is load-bearing. Summing every historical outcome is unbounded and
already produces a negative weight after two adverse records at the endpoint.

## What has and has not been obtained

```text
obtained    nonzero state-dependent geometry, exact local normalization,
            S4 covariance, Bell-local spectators, disjoint DGC, bounded reads

not fixed   |gamma|, the four-port genesis state, active versus dark boundary
            state, scalable port number, continuum or Einstein dynamics

not claimed coherent quantum superposition of causal-set geometries
```

The important conceptual change is real: the earlier model was quantum matter
or process memory on a classical random causet. This extension is a small
semiclassical quantum causal growth law. It does not yet show that this is the
unique or infrared-correct law.

`tau` remains the separate history-presentation coordinate; neither the bridge
record nor `gamma` is identified with it.

## Gates

| test | status |
|---|---|
| locality_and_constant_total_leave_a_unique_nonzero_response_direction | PASS |
| record_conditioned_pair_kernel_is_positive_for_abs_gamma_at_most_one_quarter | PASS |
| one_quarter_positivity_bound_is_sharp | PASS |
| pair_kernel_is_exactly_normalized_without_a_state_dependent_denominator | PASS |
| backreaction_kernel_is_jointly_S4_port_schedule_record_covariant | PASS |
| disjoint_complement_is_blind_to_the_record | PASS |
| a_selected_matching_edge_is_blind_to_the_complement_record | PASS |
| naive_globally_normalized_boost_is_correctly_rejected_as_nonlocal | PASS |
| pair_selection_plus_bridge_record_is_a_complete_quantum_instrument | PASS |
| disjoint_backreacting_births_reach_the_same_geometry | PASS |
| disjoint_record_resolved_path_probabilities_close | PASS |
| disjoint_weighted_quantum_branches_close | PASS |
| coherent_and_dark_carriers_produce_distinct_unread_future_geometry | PASS |
| record_conditioned_geometry_TV_is_one_third_at_maximal_coupling | PASS |
| fair_or_failed_reads_do_not_fake_an_active_head | PASS |
| same_edge_sharp_heads_form_a_causal_append_only_chain | PASS |
| active_feedback_read_has_exactly_two_slots | PASS |
| unbounded_historical_sum_is_correctly_rejected | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The response space, normalization, positivity bound, and one-step effect are exact finite calculations. |
| Observable well-defined | CLEAN | The observable is the physical next-pair distribution after marginalizing a durable bridge record. |
| Smuggled assumption | FLAG PRICED | The response magnitude `|gamma|` and latest-sharp-head feedback rule are new dynamics, stated explicitly. |
| Physical vs algorithmic | CLEAN | All disjoint birth orders close; only causal record ancestry changes a pair weight. |
| Effect size | CLEAN | The maximal coherent/dark next-geometry TV is the exact nonzero value `sqrt(2)/9`. |
| Simplest alternative | CLEAN | The result is classified as measurement-mediated feedback, not emergent gravity or a coherent geometry sum. |
| Falsifiability | CLEAN | Nonconstant normalization, complement signaling, negative weights inside the bound, or a nonclosing disjoint square would reject it. |

Reproduction:

```text
python working/support_port_record_geometry_backreaction_gate.py
```
