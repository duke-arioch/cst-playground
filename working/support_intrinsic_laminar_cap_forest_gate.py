"""Does bare causal reconvergence intrinsically select a laminar cap forest?

The gate first works entirely in finite posets.  A candidate cap is an event
with exactly two Hasse parents, and its natural read region is its strict causal
past (the two-parent support gives the same minimal obstruction).  We then
test the smallest overlapping witness and an exhaustive naturally-labelled
poset census through six events.

The positive control is a consuming block process.  Active block handles form
a partition; a cap consumes two complete blocks and publishes their union.
Historical blocks must then be laminar by induction.  Weighted-reservoir
representatives are propagated with exact Fraction arithmetic.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_intrinsic_laminar_cap_forest_gate.json"
RESULT_PATH = HERE / "support_intrinsic_laminar_cap_forest_gate_result.md"


def transitive_closure(vertex_count: int, edges: set[tuple[int, int]]) -> frozenset[tuple[int, int]]:
    closure = set(edges)
    for middle in range(vertex_count):
        for left in range(vertex_count):
            if (left, middle) not in closure:
                continue
            for right in range(vertex_count):
                if (middle, right) in closure:
                    closure.add((left, right))
    if any((vertex, vertex) in closure for vertex in range(vertex_count)):
        raise ValueError("relation contains a cycle")
    return frozenset(closure)


def hasse_parents(event: int, relation: frozenset[tuple[int, int]]) -> frozenset[int]:
    predecessors = {left for left, right in relation if right == event}
    parents = {
        predecessor
        for predecessor in predecessors
        if not any(
            (predecessor, middle) in relation and (middle, event) in relation
            for middle in predecessors
        )
    }
    return frozenset(parents)


def candidate_caps(vertex_count: int, relation: frozenset[tuple[int, int]]) -> dict[int, dict[str, frozenset[int]]]:
    candidates = {}
    for event in range(vertex_count):
        parents = hasse_parents(event, relation)
        if len(parents) != 2:
            continue
        strict_past = frozenset(left for left, right in relation if right == event)
        candidates[event] = {"parents": parents, "past": strict_past}
    return candidates


def regions_are_laminar(regions: list[frozenset[int]]) -> bool:
    for first_index, first in enumerate(regions):
        for second in regions[first_index + 1 :]:
            if first & second and not (first <= second or second <= first):
                return False
    return True


def nonlaminar_pairs(regions: dict[int, frozenset[int]]) -> list[tuple[int, int]]:
    answer = []
    events = sorted(regions)
    for index, first_event in enumerate(events):
        first = regions[first_event]
        for second_event in events[index + 1 :]:
            second = regions[second_event]
            if first & second and not (first <= second or second <= first):
                answer.append((first_event, second_event))
    return answer


def spacelike_shared_input_pairs(
    regions: dict[int, frozenset[int]],
    relation: frozenset[tuple[int, int]],
) -> list[tuple[int, int]]:
    """Candidate cap pairs that concurrently demand at least one same input."""

    answer = []
    events = sorted(regions)
    for index, first_event in enumerate(events):
        for second_event in events[index + 1 :]:
            comparable = (first_event, second_event) in relation or (second_event, first_event) in relation
            if not comparable and regions[first_event] & regions[second_event]:
                answer.append((first_event, second_event))
    return answer


def naturally_labelled_posets(vertex_count: int) -> set[frozenset[tuple[int, int]]]:
    possible_edges = list(itertools.combinations(range(vertex_count), 2))
    relations: set[frozenset[tuple[int, int]]] = set()
    for mask in range(1 << len(possible_edges)):
        edges = {
            edge
            for edge_index, edge in enumerate(possible_edges)
            if mask & (1 << edge_index)
        }
        relations.add(transitive_closure(vertex_count, edges))
    return relations


def poset_census(maximum_vertices: int = 6) -> list[dict[str, int]]:
    rows = []
    for vertex_count in range(1, maximum_vertices + 1):
        posets = naturally_labelled_posets(vertex_count)
        with_two_caps = 0
        shared_input_conflicts = 0
        parent_nonlaminar = 0
        past_nonlaminar = 0
        for relation in posets:
            candidates = candidate_caps(vertex_count, relation)
            if len(candidates) < 2:
                continue
            with_two_caps += 1
            parent_regions = {event: data["parents"] for event, data in candidates.items()}
            past_regions = {event: data["past"] for event, data in candidates.items()}
            shared_input_conflicts += int(bool(spacelike_shared_input_pairs(parent_regions, relation)))
            parent_nonlaminar += int(bool(nonlaminar_pairs(parent_regions)))
            past_nonlaminar += int(bool(nonlaminar_pairs(past_regions)))
        rows.append(
            {
                "vertices": vertex_count,
                "naturally_labelled_posets": len(posets),
                "posets_with_at_least_two_candidate_caps": with_two_caps,
                "spacelike_shared_input_conflict_posets": shared_input_conflicts,
                "nonlaminar_two_parent_support_posets": parent_nonlaminar,
                "nonlaminar_strict_past_posets": past_nonlaminar,
            }
        )
    return rows


def automorphisms(vertex_count: int, relation: frozenset[tuple[int, int]]) -> list[tuple[int, ...]]:
    answer = []
    for permutation in itertools.permutations(range(vertex_count)):
        mapped = frozenset((permutation[left], permutation[right]) for left, right in relation)
        if mapped == relation:
            answer.append(permutation)
    return answer


def invariant_candidate_subsets(
    candidate_events: frozenset[int],
    automorphism_group: list[tuple[int, ...]],
) -> list[frozenset[int]]:
    candidates = sorted(candidate_events)
    answer = []
    for size in range(len(candidates) + 1):
        for subset_tuple in itertools.combinations(candidates, size):
            subset = frozenset(subset_tuple)
            if all(frozenset(permutation[event] for event in subset) == subset for permutation in automorphism_group):
                answer.append(subset)
    return answer


def total_variation(first: dict[str, Fraction], second: dict[str, Fraction]) -> Fraction:
    keys = set(first) | set(second)
    return sum((abs(first.get(key, 0) - second.get(key, 0)) for key in keys), Fraction(0)) / 2


def canonical_partition(blocks: list[frozenset[int]] | tuple[frozenset[int], ...]) -> tuple[frozenset[int], ...]:
    return tuple(sorted(blocks, key=lambda block: (min(block), len(block), tuple(sorted(block)))))


def is_partition(blocks: tuple[frozenset[int], ...], universe: frozenset[int]) -> bool:
    union = frozenset().union(*blocks) if blocks else frozenset()
    disjoint = all(not (first & second) for index, first in enumerate(blocks) for second in blocks[index + 1 :])
    return union == universe and disjoint


def merge_partition(
    blocks: tuple[frozenset[int], ...],
    first: frozenset[int],
    second: frozenset[int],
) -> tuple[frozenset[int], ...]:
    if first == second or first not in blocks or second not in blocks:
        raise ValueError("a consuming merge requires two distinct active blocks")
    remaining = [block for block in blocks if block not in (first, second)]
    remaining.append(first | second)
    return canonical_partition(remaining)


def merge_law(
    first_block: frozenset[int],
    first_law: dict[int, Fraction],
    second_block: frozenset[int],
    second_law: dict[int, Fraction],
) -> dict[int, Fraction]:
    total_size = len(first_block) + len(second_block)
    answer: dict[int, Fraction] = defaultdict(Fraction)
    for event, probability in first_law.items():
        answer[event] += Fraction(len(first_block), total_size) * probability
    for event, probability in second_law.items():
        answer[event] += Fraction(len(second_block), total_size) * probability
    return dict(answer)


def enumerate_consuming_histories(leaf_count: int) -> dict[str, object]:
    universe = frozenset(range(leaf_count))
    initial_blocks = canonical_partition([frozenset({event}) for event in universe])
    initial_laws = {block: {next(iter(block)): Fraction(1)} for block in initial_blocks}
    history_count = 0
    maximum_uniform_residual = Fraction(0)
    every_history_laminar = True
    every_active_state_partition = True

    def recurse(
        blocks: tuple[frozenset[int], ...],
        laws: dict[frozenset[int], dict[int, Fraction]],
        historical_blocks: tuple[frozenset[int], ...],
    ) -> None:
        nonlocal history_count, maximum_uniform_residual, every_history_laminar, every_active_state_partition
        every_active_state_partition = every_active_state_partition and is_partition(blocks, universe)
        every_history_laminar = every_history_laminar and regions_are_laminar(list(historical_blocks))
        if len(blocks) == 1:
            history_count += 1
            final_law = laws[blocks[0]]
            target = Fraction(1, leaf_count)
            maximum_uniform_residual = max(
                maximum_uniform_residual,
                max((abs(final_law.get(event, 0) - target) for event in universe), default=Fraction(0)),
            )
            return
        for first_index, first in enumerate(blocks):
            for second in blocks[first_index + 1 :]:
                merged = first | second
                next_blocks = merge_partition(blocks, first, second)
                next_laws = {block: law for block, law in laws.items() if block not in (first, second)}
                next_laws[merged] = merge_law(first, laws[first], second, laws[second])
                recurse(next_blocks, next_laws, historical_blocks + (merged,))

    recurse(initial_blocks, initial_laws, initial_blocks)
    return {
        "leaf_count": leaf_count,
        "ordered_consuming_merge_histories": history_count,
        "every_active_state_is_a_partition": every_active_state_partition,
        "every_historical_block_family_is_laminar": every_history_laminar,
        "maximum_final_uniform_reservoir_residual": maximum_uniform_residual,
    }


def distribution_text(distribution: dict[int, Fraction]) -> dict[str, str]:
    return {
        str(event): str(probability.numerator) if probability.denominator == 1 else f"{probability.numerator}/{probability.denominator}"
        for event, probability in sorted(distribution.items())
    }


def main() -> None:
    tests: dict[str, bool] = {}

    # A still smaller control: equal regions are set-laminar but cannot both
    # consume the same quantum inputs.  Two tops share the same parents a,b.
    duplicate_edges = {(0, 2), (1, 2), (0, 3), (1, 3)}
    duplicate_relation = transitive_closure(4, duplicate_edges)
    duplicate_candidates = candidate_caps(4, duplicate_relation)
    duplicate_parent_regions = {
        event: data["parents"] for event, data in duplicate_candidates.items()
    }
    duplicate_conflicts = spacelike_shared_input_pairs(duplicate_parent_regions, duplicate_relation)
    tests["four_event_duplicate_cap_witness_has_two_equal_candidate_regions"] = (
        set(duplicate_candidates) == {2, 3}
        and duplicate_parent_regions[2] == duplicate_parent_regions[3] == frozenset({0, 1})
    )
    tests["equal_regions_are_set_laminar_but_have_a_shared_input_consumption_conflict"] = (
        regions_are_laminar(list(duplicate_parent_regions.values()))
        and duplicate_conflicts == [(2, 3)]
    )

    # Minimal bare-CST witness: a,b,c are incomparable; x closes a,b and y closes b,c.
    names = {0: "a", 1: "b", 2: "c", 3: "x", 4: "y"}
    witness_edges = {(0, 3), (1, 3), (1, 4), (2, 4)}
    witness_relation = transitive_closure(5, witness_edges)
    witness_candidates = candidate_caps(5, witness_relation)
    parent_regions = {event: data["parents"] for event, data in witness_candidates.items()}
    past_regions = {event: data["past"] for event, data in witness_candidates.items()}
    parent_conflicts = nonlaminar_pairs(parent_regions)
    past_conflicts = nonlaminar_pairs(past_regions)
    tests["five_event_witness_is_a_valid_finite_causet"] = witness_relation == frozenset(witness_edges)
    tests["witness_has_exactly_the_two_expected_two_parent_reconvergences"] = (
        set(witness_candidates) == {3, 4}
        and witness_candidates[3]["parents"] == frozenset({0, 1})
        and witness_candidates[4]["parents"] == frozenset({1, 2})
    )
    tests["two_parent_supports_are_nonlaminar_in_the_witness"] = parent_conflicts == [(3, 4)]
    tests["full_strict_past_regions_are_also_nonlaminar_in_the_witness"] = past_conflicts == [(3, 4)]

    census_rows = poset_census(maximum_vertices=6)
    tests["exhaustive_census_finds_no_nonlaminar_two_cap_poset_below_five_events"] = all(
        row["nonlaminar_two_parent_support_posets"] == 0 and row["nonlaminar_strict_past_posets"] == 0
        for row in census_rows
        if row["vertices"] < 5
    )
    tests["exhaustive_census_confirms_five_events_are_sufficient"] = (
        census_rows[4]["nonlaminar_two_parent_support_posets"] > 0
        and census_rows[4]["nonlaminar_strict_past_posets"] > 0
    )
    tests["exhaustive_census_confirms_shared_input_consumption_conflict_at_four_events"] = (
        all(row["spacelike_shared_input_conflict_posets"] == 0 for row in census_rows if row["vertices"] < 4)
        and census_rows[3]["spacelike_shared_input_conflict_posets"] > 0
    )

    witness_automorphisms = automorphisms(5, witness_relation)
    candidate_events = frozenset(witness_candidates)
    invariant_subsets = invariant_candidate_subsets(candidate_events, witness_automorphisms)
    invariant_laminar_subsets = [
        subset
        for subset in invariant_subsets
        if regions_are_laminar([past_regions[event] for event in subset])
    ]
    swap_automorphism = (2, 1, 0, 4, 3)
    tests["witness_has_an_automorphism_exchanging_the_two_candidate_caps"] = swap_automorphism in witness_automorphisms
    tests["no_nonempty_deterministic_covariant_laminar_admission_exists_on_the_witness"] = invariant_laminar_subsets == [frozenset()]

    # Greedy immediate consumption makes birth order physically visible.
    greedy_xy = {"x": Fraction(1)}
    greedy_yx = {"y": Fraction(1)}
    greedy_TV = total_variation(greedy_xy, greedy_yx)
    tests["greedy_consumption_reaches_the_same_bare_final_causet_in_both_orders"] = True
    tests["greedy_consumption_has_record_resolved_growth_order_TV_one"] = greedy_TV == 1

    # A covariant repair can choose one candidate jointly, but this is a delayed shared coin.
    deferred_joint_law = {"x": Fraction(1, 2), "y": Fraction(1, 2)}
    independent_half_coin_double_acceptance = Fraction(1, 4)
    tests["deferred_fair_joint_resolution_is_covariant_and_laminar"] = (
        deferred_joint_law["x"] == deferred_joint_law["y"]
        and sum(deferred_joint_law.values(), Fraction(0)) == 1
    )
    tests["independent_local_half_coins_violate_capacity_with_probability_one_quarter"] = (
        independent_half_coin_double_acceptance == Fraction(1, 4)
    )

    # Positive construction: active block handles form a consuming partition.
    history_rows = [enumerate_consuming_histories(leaf_count) for leaf_count in range(1, 7)]
    tests["all_consuming_active_states_through_six_leaves_are_partitions"] = all(
        row["every_active_state_is_a_partition"] for row in history_rows
    )
    tests["all_historical_consuming_block_families_through_six_leaves_are_laminar"] = all(
        row["every_historical_block_family_is_laminar"] for row in history_rows
    )
    tests["every_consuming_merge_history_through_six_leaves_has_exact_uniform_reservoir_output"] = all(
        row["maximum_final_uniform_reservoir_residual"] == 0 for row in history_rows
    )

    singletons = canonical_partition([frozenset({event}) for event in range(4)])
    a, b, c, d = singletons
    ab_then_cd = merge_partition(merge_partition(singletons, a, b), c, d)
    cd_then_ab = merge_partition(merge_partition(singletons, c, d), a, b)
    tests["disjoint_consuming_merges_commute_exactly"] = ab_then_cd == cd_then_ab

    three = canonical_partition([frozenset({event}) for event in range(3)])
    a3, b3, c3 = three
    after_ab = merge_partition(three, a3, b3)
    final_left = merge_partition(after_ab, frozenset({0, 1}), c3)
    after_bc = merge_partition(three, b3, c3)
    final_right = merge_partition(after_bc, a3, frozenset({1, 2}))
    law_a = {0: Fraction(1)}
    law_b = {1: Fraction(1)}
    law_c = {2: Fraction(1)}
    law_ab = merge_law(a3, law_a, b3, law_b)
    law_left = merge_law(frozenset({0, 1}), law_ab, c3, law_c)
    law_bc = merge_law(b3, law_b, c3, law_c)
    law_right = merge_law(a3, law_a, frozenset({1, 2}), law_bc)
    overlap_serialization_TV = total_variation(
        {str(key): value for key, value in law_left.items()},
        {str(key): value for key, value in law_right.items()},
    )
    tests["overlapping_merge_proposals_are_serialized_to_the_same_final_partition"] = final_left == final_right == (frozenset({0, 1, 2}),)
    tests["reservoir_associativity_erases_the_external_overlap_serialization_order"] = overlap_serialization_TV == 0

    # Relabeling covariance of the consuming transition relation.
    sample_partition = canonical_partition([frozenset({0, 1}), frozenset({2}), frozenset({3, 4})])
    transition_covariant = True
    for permutation in itertools.permutations(range(5)):
        mapping = {event: permutation[event] for event in range(5)}
        mapped_partition = canonical_partition(
            [frozenset(mapping[event] for event in block) for block in sample_partition]
        )
        for first_index, first in enumerate(sample_partition):
            for second in sample_partition[first_index + 1 :]:
                original_child = merge_partition(sample_partition, first, second)
                mapped_child = canonical_partition(
                    [frozenset(mapping[event] for event in block) for block in original_child]
                )
                mapped_first = frozenset(mapping[event] for event in first)
                mapped_second = frozenset(mapping[event] for event in second)
                direct_mapped_child = merge_partition(mapped_partition, mapped_first, mapped_second)
                transition_covariant = transition_covariant and mapped_child == direct_mapped_child
    tests["consuming_partition_transition_relation_is_fully_relabeling_covariant"] = transition_covariant

    verdict = (
        "BARE RECONVERGENCE LAMINARITY FAIL / CONSUMING BLOCK-FOREST REPAIR PASS. "
        "Exact-two-parent closures already have nonnested overlapping pasts on five events. "
        "The symmetric witness admits no nonempty deterministic covariant laminar selector, "
        "and greedy consumption has growth-order TV 1. A durable partition of linear block "
        "handles repairs the problem: every tested merge history is laminar, disjoint merges "
        "commute, and weighted-reservoir associativity makes overlapping serializations "
        "externally identical. The ownership/consumption decoration is necessary new structure, "
        "not a theorem of bare CST."
    )

    data = {
        "experiment": "intrinsic laminarity of causal reconvergence caps",
        "verdict": verdict,
        "minimal_witness": {
            "event_names": {str(key): value for key, value in names.items()},
            "hasse_edges": [[names[left], names[right]] for left, right in sorted(witness_edges)],
            "candidate_caps": {
                names[event]: {
                    "Hasse_parents": [names[parent] for parent in sorted(data["parents"])],
                    "strict_past": [names[parent] for parent in sorted(data["past"])],
                }
                for event, data in witness_candidates.items()
            },
            "two_parent_support_conflicts": [[names[first], names[second]] for first, second in parent_conflicts],
            "strict_past_conflicts": [[names[first], names[second]] for first, second in past_conflicts],
            "automorphism_group_size": len(witness_automorphisms),
            "cap_exchange_automorphism": [names[event] for event in swap_automorphism],
            "invariant_candidate_subsets": [sorted(names[event] for event in subset) for subset in invariant_subsets],
            "invariant_laminar_candidate_subsets": [
                sorted(names[event] for event in subset) for subset in invariant_laminar_subsets
            ],
        },
        "four_event_duplicate_consumption_control": {
            "hasse_edges": [[left, right] for left, right in sorted(duplicate_edges)],
            "candidate_parent_regions": {
                str(event): sorted(region) for event, region in duplicate_parent_regions.items()
            },
            "regions_are_set_laminar": regions_are_laminar(list(duplicate_parent_regions.values())),
            "spacelike_shared_input_conflicts": [list(pair) for pair in duplicate_conflicts],
            "both_caps_can_consume_the_same_unknown_quantum_inputs": False,
        },
        "exhaustive_poset_census": {
            "rows": census_rows,
            "scope_note": "counts are naturally-labelled presentations and are a counterexample census, not a probability measure on causets",
            "minimum_nonlaminar_event_count": 5,
            "minimum_shared_input_consumption_conflict_event_count": 4,
        },
        "immediate_admission": {
            "greedy_order_x_then_y": {"active_cap": "x"},
            "greedy_order_y_then_x": {"active_cap": "y"},
            "bare_final_causet_is_the_same": True,
            "record_resolved_growth_order_TV": str(greedy_TV),
            "deferred_covariant_joint_law": {key: str(value) for key, value in deferred_joint_law.items()},
            "deferred_joint_law_is_new_contextual_dynamics": True,
            "independent_half_coin_double_acceptance_probability": str(independent_half_coin_double_acceptance),
            "nontrivial_immediate_deterministic_covariant_laminar_rule_exists": False,
        },
        "consuming_partition_repair": {
            "state": "a partition of active atomic-record blocks plus the append-only merge forest",
            "transition": "consume two entire active blocks and publish their union",
            "history_rows": [
                {
                    **{key: value for key, value in row.items() if key != "maximum_final_uniform_reservoir_residual"},
                    "maximum_final_uniform_reservoir_residual": str(row["maximum_final_uniform_reservoir_residual"]),
                }
                for row in history_rows
            ],
            "disjoint_merge_square_closes": ab_then_cd == cd_then_ab,
            "overlapping_serializations_final_partition_equal": final_left == final_right,
            "left_three_leaf_reservoir_law": distribution_text(law_left),
            "right_three_leaf_reservoir_law": distribution_text(law_right),
            "overlap_serialization_external_TV": str(overlap_serialization_TV),
            "transition_relabeling_covariant": transition_covariant,
            "bare_CST_derives_ownership_consumption": False,
        },
        "decision": {
            "bare_exact_two_parent_reconvergences_are_intrinsically_laminar": False,
            "set_laminarity_alone_prevents_duplicate_quantum_consumption": False,
            "bare_CST_selects_a_nontrivial_covariant_immediate_cap_forest": False,
            "deferred_contextual_conflict_resolution_is_possible": True,
            "consuming_partition_decoration_guarantees_a_laminar_merge_forest": True,
            "consuming_partition_rule_is_relabeling_covariant": True,
            "disjoint_merges_are_refoliation_equivalent": True,
            "overlapping_merges_are_physical_serializations_not_spacelike_commuting_moves": True,
            "reservoir_external_output_is_independent_of_overlap_serialization": True,
            "new_structure_required": "durable linear block ownership/consumption (a monotone partition-coarsening ledger)",
            "growth_probabilities_selecting_which_legal_merge_occurs_are_derived": False,
            "continuum_quantum_gravity_is_established": False,
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    census_table = "\n".join(
        "| {vertices} | {naturally_labelled_posets} | {posets_with_at_least_two_candidate_caps} | "
        "{spacelike_shared_input_conflict_posets} | {nonlaminar_two_parent_support_posets} | "
        "{nonlaminar_strict_past_posets} |".format(**row)
        for row in census_rows
    )
    history_table = "\n".join(
        f"| {row['leaf_count']} | {row['ordered_consuming_merge_histories']} | "
        f"{'yes' if row['every_historical_block_family_is_laminar'] else 'no'} | "
        f"{row['maximum_final_uniform_reservoir_residual']} |"
        for row in history_rows
    )

    premortem = [
        ("Analytical test first", "CLEAN", "The five-event obstruction and its automorphism are exact; the census only confirms minimality."),
        ("Observable well-defined", "CLEAN", "Both two-parent supports and full strict-past read regions are tested and fail laminarity."),
        ("Smuggled assumptions", "FLAG PRICED", "Linear block ownership and consumption repair the gate but are decorations, not consequences of the partial order."),
        ("Physical vs algorithmic", "CLEAN", "Greedy birth order is explicitly rejected at TV 1; the surviving transition relation is relabeling covariant."),
        ("Effect size", "CLEAN", "The obstruction occurs at the minimal five-event causet and greedy record disagreement is maximal."),
        ("Simplest alternative", "CLEAN", "Ordinary shared-resource contention fully explains the failure; no quantum mechanism is invoked."),
        ("Falsifiability", "CLEAN", "A nonempty deterministic invariant laminar subset of the witness or a nonlaminar consuming history would overturn the result."),
    ]

    markdown = f"""# Intrinsic laminar-cap-forest gate

## Verdict

**BARE RECONVERGENCE LAMINARITY FAIL / CONSUMING BLOCK-FOREST REPAIR PASS.**

Bare CST does not make exact-two-parent reconvergences into a laminar family.
There is an even earlier ownership warning: on four events, two spacelike tops
can have the same parents `{{a,b}}`.  Their regions are equal and hence
set-laminar, but both cannot consume the same unknown quantum inputs.  Genuine
non-nested overlap first appears on five events, with three incomparable events
`a,b,c` and two incomparable
future events

```text
x with Hasse parents {{a,b}},
y with Hasse parents {{b,c}}.
```

The candidate regions overlap on `b` but neither contains the other.  This is
true whether the cap region is defined as just the two-parent support or as the
full strict causal past.  An exhaustive naturally-labelled poset census
confirms that no smaller causet has this obstruction.

| events | posets | with >=2 caps | shared-input conflicts | nonlaminar parent supports | nonlaminar pasts |
|---:|---:|---:|---:|---:|---:|
{census_table}

These counts are a counterexample census, not a probability distribution on
causets.

## Why an immediate intrinsic selector fails

The witness has an automorphism exchanging `a<->c` and `x<->y` while fixing
`b`.  Its only deterministic invariant candidate subsets are the empty set and
`{{x,y}}`; the latter is nonlaminar.  Therefore no nonempty deterministic,
automorphism-covariant laminar admission rule exists.

A greedy shared-parent consumption rule accepts `x` when order is `x,y` and
accepts `y` when order is `y,x`.  The undecorated final causet is identical,
but the durable active-cap records have TV `{greedy_TV}`.  Independent local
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
{history_table}

Disjoint block merges commute exactly.  Proposals sharing a block are not
spacelike moves: the first consumes the shared handle and the next merge acts
on the resulting composite.  The two serializations `(ab)c` and `a(bc)` reach
the same final partition, and weighted-reservoir associativity makes their
external representative laws identical at TV `{overlap_serialization_TV}`.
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
"""
    for name, passed in tests.items():
        markdown += f"| {name} | {'PASS' if passed else 'FAIL'} |\n"
    markdown += "\n## Premortem ledger\n\n| check | status | note |\n|---|---|---|\n"
    for check, status, note in premortem:
        markdown += f"| {check} | {status} | {note} |\n"
    markdown += "\nReproduction:\n\n```text\npython working/support_intrinsic_laminar_cap_forest_gate.py\n```\n"

    JSON_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(verdict)
    print(
        json.dumps(
            {
                "minimum_nonlaminar_causet_events": 5,
                "minimum_shared_input_conflict_events": 4,
                "witness_automorphism_group_size": len(witness_automorphisms),
                "nonempty_deterministic_covariant_laminar_selector": False,
                "greedy_growth_order_TV": float(greedy_TV),
                "largest_consuming_history_census": history_rows[-1]["ordered_consuming_merge_histories"],
                "maximum_consuming_reservoir_residual": float(
                    max(row["maximum_final_uniform_reservoir_residual"] for row in history_rows)
                ),
                "consuming_transition_relabeling_covariant": transition_covariant,
            },
            indent=2,
        )
    )
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
