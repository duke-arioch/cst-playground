# Append-only coloring and Bell gate

## Verdict

**CONDITIONAL PASS.**  Permanent stochastic coloring is a valid append-only,
covariant local rule on disjoint read closures.  It is not a globally
coordination-free CRDT: overlapping color writes are order dependent and need
a joint contextual transaction or a physical serialization.  The quantum
schedule passes the unread-spectator Bell gate only when its color choice is an
explicit durable shared-past register.

## Permanent stochastic coloring

A new support edge reads only the colors incident at its two endpoints and
chooses uniformly from the fixed palette complement.  This rule is natural
under endpoint exchange, support-graph automorphisms, and palette
permutations.  The edge-to-color entry is immutable.

For disjoint new edges, both orders give exactly the same joint law and their
grow-only maps merge by set union.  The order residual and disjoint-spectator
residual are both zero.  This is the precise CRDT regime:

```text
disjoint read closures       commutative grow-only writes
overlapping read closures    coordination required
```

## The overlap negative control

With initial allowed sets `(3, 4)` and `(1, 4)`, the two
greedy orders differ by TV `0.250000`.  Therefore greedy coloring
cannot be refoliated across a shared support.

Choosing uniformly from all jointly proper color pairs repairs exchange
covariance exactly, but differs from either sequential rule by at least TV
`0.166667`.  As in the quantum publication gate,
overlap requires a new contextual law rather than reuse of the isolated local
operation.

## Register-aware Bell causality

On the four-record colored path, summing every unread spectator gives the
local `mu=1/2` bridge effect with residual
`0.000e+00`.  Feeding its published record into local
core/full geometry leaves the response joint law and Bell ratios unchanged;
the ratio residual is `5.551e-17`.

Conditioned spectator records or schedule values are not ignored—they enlarge
the declared read closure.  Bell causality applies after everything outside
that closure is marginalized.

## The schedule is a real register

The colored POVM decomposes exactly into two normalized schedule branches,
`lambda=0,1`.  Their uniform average reconstructs the joint law with residual
`0.000e+00`.  On a product phase, the shared schedule
produces distant record mutual information
`1.056903e-06` bits.

That correlation is not signaling if `lambda` is a durable common cause in the
shared causal past.  Without such a register, "choose one color globally" is
an unexplained nonlocal coordination instruction.  The gate therefore does
not derive the schedule from local coloring alone.

## Gates

| test | status |
|---|---|
| single_edge_stochastic_coloring_is_palette_and_endpoint_covariant | PASS |
| disjoint_color_writes_are_refoliation_independent | PASS |
| disjoint_immutable_assignments_form_a_commutative_grow_only_merge | PASS |
| disjoint_spectators_do_not_change_color_transition_law | PASS |
| overlapping_greedy_writes_fail_the_order_independence_negative_control | PASS |
| overlapping_contextual_batch_coloring_is_exchange_covariant | PASS |
| contextual_overlap_repair_is_not_reusable_single_edge_greedy_dynamics | PASS |
| unread_quantum_spectators_preserve_local_geometry_Bell_ratios | PASS |
| explicit_schedule_register_resolves_the_global_color_mixture | PASS |
| schedule_register_has_nontrivial_distant_operational_content | PASS |

| diagnostic | value |
|---|---:|
| palette_permutation_covariance | 0.000000e+00 |
| endpoint_exchange_covariance | 0.000000e+00 |
| disjoint_write_order | 0.000000e+00 |
| grow_only_merge_commutator | 0.000000e+00 |
| disjoint_color_spectator | 0.000000e+00 |
| overlapping_greedy_write_TV | 2.500000e-01 |
| overlapping_greedy_write_max | 2.500000e-01 |
| overlap_context_exchange_covariance | 0.000000e+00 |
| overlap_context_vs_nearest_sequential_TV | 1.666667e-01 |
| quantum_unread_spectator_marginal | 0.000000e+00 |
| spectator_extended_geometry_joint | 0.000000e+00 |
| register_aware_Bell_ratio | 5.551115e-17 |
| schedule_branch_normalization | 0.000000e+00 |
| schedule_average_reconstruction | 0.000000e+00 |
| distant_record_mutual_information_bits | 1.056903e-06 |

## Consequence

The colored construction is now dynamically sharper:

```text
permanent colors             local append-only decoration
disjoint assignment merge   CRDT/refoliation pass
overlapping assignments      contextual transaction or serialization
quantum color schedule       explicit shared-past register required
unread spectator Bell gate  pass
```

The remaining foundational choice is where the schedule register lives.
A genesis/boundary seed gives one global common cause and exact cylinders but
adds a cosmological state variable.  Component-local schedules are more local,
but their behavior when components merge is not yet certified.  That
genesis-versus-component merge gate is the next decisive test.
