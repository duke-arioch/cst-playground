# Intrinsic laminar-cap-forest gate

## Verdict

**BARE RECONVERGENCE LAMINARITY FAIL / CONSUMING BLOCK-FOREST REPAIR PASS.**

Bare CST does not make exact-two-parent reconvergences into a laminar family.
There is an even earlier ownership warning: on four events, two spacelike tops
can have the same parents `{a,b}`.  Their regions are equal and hence
set-laminar, but both cannot consume the same unknown quantum inputs.  Genuine
non-nested overlap first appears on five events, with three incomparable events
`a,b,c` and two incomparable
future events

```text
x with Hasse parents {a,b},
y with Hasse parents {b,c}.
```

The candidate regions overlap on `b` but neither contains the other.  This is
true whether the cap region is defined as just the two-parent support or as the
full strict causal past.  An exhaustive naturally-labelled poset census
confirms that no smaller causet has this obstruction.

| events | posets | with >=2 caps | shared-input conflicts | nonlaminar parent supports | nonlaminar pasts |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 | 0 |
| 2 | 2 | 0 | 0 | 0 | 0 |
| 3 | 7 | 0 | 0 | 0 | 0 |
| 4 | 40 | 1 | 1 | 0 | 0 |
| 5 | 357 | 46 | 37 | 16 | 8 |
| 6 | 4824 | 1383 | 1004 | 608 | 409 |

These counts are a counterexample census, not a probability distribution on
causets.

## Why an immediate intrinsic selector fails

The witness has an automorphism exchanging `a<->c` and `x<->y` while fixing
`b`.  Its only deterministic invariant candidate subsets are the empty set and
`{x,y}`; the latter is nonlaminar.  Therefore no nonempty deterministic,
automorphism-covariant laminar admission rule exists.

A greedy shared-parent consumption rule accepts `x` when order is `x,y` and
accepts `y` when order is `y,x`.  The undecorated final causet is identical,
but the durable active-cap records have TV `1`.  Independent local
half-coins accept both with probability `1/4`.  A deferred fair joint choice is
covariant and laminar, but it is a new common-future transaction and shared
coin, not an intrinsic immediate rule.

## Consuming partition repair

The minimal positive structure is a durable linear block handle:

```text
active state = partition of atomic record events;
cap move     = consume two complete active blocks and publish their union;
history      = append-only forest of those unions.
```

Every historical block family is laminar by induction.  Exhausting every
ordered binary merge history through six leaves gives

| leaves | ordered histories | every history laminar | max reservoir residual |
|---:|---:|---|---:|
| 1 | 1 | yes | 0 |
| 2 | 1 | yes | 0 |
| 3 | 3 | yes | 0 |
| 4 | 18 | yes | 0 |
| 5 | 180 | yes | 0 |
| 6 | 2700 | yes | 0 |

Disjoint block merges commute exactly.  Proposals sharing a block are not
spacelike moves: the first consumes the shared handle and the next merge acts
on the resulting composite.  The two serializations `(ab)c` and `a(bc)` reach
the same final partition, and weighted-reservoir associativity makes their
external representative laws identical at TV `0`.
The complete transition relation is relabeling covariant.

At the classical ownership level this is a monotone partition-coarsening
ledger, closely analogous to union-find or a grow-only equivalence-relation
CRDT.  At the quantum level the actual cap channels remain serialized, so no
unknown carrier is copied.

## Consequence

The cap schedule is not hidden once linear ownership is made physical:
disjoint moves are refoliations, while overlapping moves share a resource and
their serialization belongs to the causal history.  Different serializations
have the same external reservoir state, but need not be the same microscopic
log.

What bare CST fails to provide is precisely the linear resource declaration.
Thus the bounded-incidence/token intuition has acquired a sharper role: a
token is not merely a computational convenience; it certifies exclusive block
ownership and turns candidate overlaps into causal serialization.

The surviving architecture is

```text
bare causal events
 + atomic record/block handles
 + consuming union events
 -> intrinsic laminar merge forest
 -> weighted-reservoir CPTP caps
 -> classical coarse record feedback to growth.
```

The probability law choosing among currently legal consuming merges remains
dynamics and is not selected by this gate.

## Gates

| test | status |
|---|---|
| four_event_duplicate_cap_witness_has_two_equal_candidate_regions | PASS |
| equal_regions_are_set_laminar_but_have_a_shared_input_consumption_conflict | PASS |
| five_event_witness_is_a_valid_finite_causet | PASS |
| witness_has_exactly_the_two_expected_two_parent_reconvergences | PASS |
| two_parent_supports_are_nonlaminar_in_the_witness | PASS |
| full_strict_past_regions_are_also_nonlaminar_in_the_witness | PASS |
| exhaustive_census_finds_no_nonlaminar_two_cap_poset_below_five_events | PASS |
| exhaustive_census_confirms_five_events_are_sufficient | PASS |
| exhaustive_census_confirms_shared_input_consumption_conflict_at_four_events | PASS |
| witness_has_an_automorphism_exchanging_the_two_candidate_caps | PASS |
| no_nonempty_deterministic_covariant_laminar_admission_exists_on_the_witness | PASS |
| greedy_consumption_reaches_the_same_bare_final_causet_in_both_orders | PASS |
| greedy_consumption_has_record_resolved_growth_order_TV_one | PASS |
| deferred_fair_joint_resolution_is_covariant_and_laminar | PASS |
| independent_local_half_coins_violate_capacity_with_probability_one_quarter | PASS |
| all_consuming_active_states_through_six_leaves_are_partitions | PASS |
| all_historical_consuming_block_families_through_six_leaves_are_laminar | PASS |
| every_consuming_merge_history_through_six_leaves_has_exact_uniform_reservoir_output | PASS |
| disjoint_consuming_merges_commute_exactly | PASS |
| overlapping_merge_proposals_are_serialized_to_the_same_final_partition | PASS |
| reservoir_associativity_erases_the_external_overlap_serialization_order | PASS |
| consuming_partition_transition_relation_is_fully_relabeling_covariant | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The five-event obstruction and its automorphism are exact; the census only confirms minimality. |
| Observable well-defined | CLEAN | Both two-parent supports and full strict-past read regions are tested and fail laminarity. |
| Smuggled assumptions | FLAG PRICED | Linear block ownership and consumption repair the gate but are decorations, not consequences of the partial order. |
| Physical vs algorithmic | CLEAN | Greedy birth order is explicitly rejected at TV 1; the surviving transition relation is relabeling covariant. |
| Effect size | CLEAN | The obstruction occurs at the minimal five-event causet and greedy record disagreement is maximal. |
| Simplest alternative | CLEAN | Ordinary shared-resource contention fully explains the failure; no quantum mechanism is invoked. |
| Falsifiability | CLEAN | A nonempty deterministic invariant laminar subset of the witness or a nonlaminar consuming history would overturn the result. |

Reproduction:

```text
python working/support_intrinsic_laminar_cap_forest_gate.py
```
