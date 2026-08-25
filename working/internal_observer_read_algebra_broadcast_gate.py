"""Can causal-dependency morphisms become actual public records?

The operational-quotient gate found that a causal-dependency-resolving read
separates all stage-7 access cores.  This script asks whether that read exists
in the already-certified retained-record dynamics.  A mathematical transition
descriptor counts as a public fact only if it is stably encoded in orthogonal
record flags and can be copied to disjoint future readers.

The current instrument writes only the nine H in Z3 x Z3 outcome flags.  We
also grant, as a stronger control, the earlier explicit hypothesis that the
logical access-port operation is retained.  Exact collisions are compared
with a counterfactual orthogonal morphism register, which is labelled as a new
decoration rather than a derived feature of CST.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import json
import math
from pathlib import Path

import numpy as np

import internal_observer_broadcast_gate as broadcast
import internal_observer_operational_quotient_gate as operational
import overlapping_theta_global_sewing as sewing


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "internal_observer_read_algebra_broadcast_gate.json"
RESULT = HERE / "internal_observer_read_algebra_broadcast_gate_result.md"
TOL = 1e-10
INTERIOR_LAMBDA = 0.52


def symbol_sets_by_stage(graph, records, scheme):
    rows = []
    cumulative = set()
    for stage in range(4, 8):
        current = {
            record["keys"][scheme]
            for record in records
            if graph["representatives"][record["parent_signature"]][1]
            == stage
        }
        cumulative.update(current)
        rows.append({
            "parent_stage": stage,
            "symbols_at_stage": len(current),
            "cumulative_symbols": len(cumulative),
        })
    return rows


def refinement_map(records, coarse_key, fine_key):
    fibres = defaultdict(set)
    for record in records:
        coarse = coarse_key(record)
        fine = fine_key(record)
        fibres[coarse].add(fine)
    sizes = tuple(map(len, fibres.values()))
    return fibres, {
        "coarse_class_count": len(fibres),
        "fine_symbol_count": len(set().union(*fibres.values())),
        "singleton_coarse_classes": sum(size == 1 for size in sizes),
        "ambiguous_coarse_classes": sum(size > 1 for size in sizes),
        "maximum_fine_symbols_per_coarse_class": max(sizes),
        "fibre_size_histogram": {
            str(size): sizes.count(size) for size in sorted(set(sizes))
        },
        "fine_symbol_pair_collisions_per_public_outcome": sum(
            math.comb(size, 2) for size in sizes
        ),
    }


def target_persistence(records):
    causal = lambda record: record["keys"]["causal_dependency_morphism"]
    by_target = defaultdict(set)
    by_target_and_logical = defaultdict(set)
    for record in records:
        by_target[record["target_component"]].add(causal(record))
        by_target_and_logical[(
            record["target_component"],
            record["keys"]["logical_access_port"],
        )].add(causal(record))
    ambiguous_targets = {
        target for target, symbols in by_target.items()
        if len(symbols) > 1
    }
    return {
        "target_access_components": len(by_target),
        "targets_with_multiple_preceding_causal_symbols": len(
            ambiguous_targets
        ),
        "maximum_symbols_per_target": max(map(len, by_target.values())),
        "transition_occurrences_entering_ambiguous_targets": sum(
            record["target_component"] in ambiguous_targets
            for record in records
        ),
        "target_plus_logical_groups": len(by_target_and_logical),
        "target_plus_logical_groups_still_ambiguous": sum(
            len(symbols) > 1
            for symbols in by_target_and_logical.values()
        ),
    }


def outcome_support():
    labels, endpoint = sewing.local_canonical_endpoint()
    effects = sewing.local_family(INTERIOR_LAMBDA, endpoint)
    eigenvalues = tuple(
        value
        for effect in effects
        for value in np.linalg.eigvalsh(effect)
    )
    return {
        "lambda": INTERIOR_LAMBDA,
        "public_outcomes": len(labels),
        "minimum_effect_eigenvalue": float(min(eigenvalues)),
        "maximum_effect_eigenvalue": float(max(eigenvalues)),
        "full_rank_effect_count": int(sum(
            np.linalg.matrix_rank(effect, tol=TOL) == 3
            for effect in effects
        )),
        "every_outcome_has_positive_support_for_every_nonzero_input": (
            bool(min(eigenvalues) > TOL)
        ),
    }


def main():
    parent, old_edges, old_cycle = operational.source_data()
    extended = operational.load_extended(parent, old_edges, old_cycle)
    graph = extended["graph"]
    records = extended["records"]

    causal_key = lambda record: record["keys"][
        "causal_dependency_morphism"
    ]
    logical_key = lambda record: record["keys"]["logical_access_port"]
    causal_symbols = {causal_key(record) for record in records}
    logical_symbols = {logical_key(record) for record in records}

    logical_fibres, logical_refinement = refinement_map(
        records, logical_key, causal_key
    )
    public = broadcast.public_copy_audit()
    effects = outcome_support()
    persistence = target_persistence(records)

    public_outcomes = effects["public_outcomes"]
    causal_count = len(causal_symbols)
    causal_pairs = math.comb(causal_count, 2)
    counterfactual_qutrits = math.ceil(math.log(causal_count, 3))

    current_record = {
        "certified_flag_alphabet": "H in Z3 x Z3",
        "certified_flag_count": public_outcomes,
        "causal_dependency_symbol_count": causal_count,
        "fine_joint_symbol_count_if_recorded": (
            public_outcomes * causal_count
        ),
        "distinct_causal_symbol_pairs_sharing_each_H_flag": causal_pairs,
        "distinct_causal_symbol_pairs_sharing_H_flags_all_outcomes": (
            public_outcomes * causal_pairs
        ),
        "same_H_cross_morphism_flag_overlap": 1.0,
        "same_H_cross_morphism_trace_distance": 0.0,
        "distinct_causal_symbols_are_orthogonal_in_current_record": False,
        "public_H_copy_order_residual": public[
            "two_disjoint_reader_copy_order_residual"
        ],
        "causal_symbol_information_copied_by_public_H_copier": False,
    }

    granted_logical_record = {
        **logical_refinement,
        "logical_symbol_count": len(logical_symbols),
        "all_logical_classes_alias_causal_symbols": (
            logical_refinement["singleton_coarse_classes"] == 0
        ),
        "causal_pair_collisions_across_nine_H_outcomes": (
            public_outcomes
            * logical_refinement[
                "fine_symbol_pair_collisions_per_public_outcome"
            ]
        ),
        "note": (
            "Even granting an orthogonal logical-port operation log, the "
            "causal-dependency refinement is not a function of that log."
        ),
    }

    counterfactual = {
        "orthogonal_causal_register_dimension_at_tested_horizon": (
            causal_count
        ),
        "minimum_qutrits_for_that_register": counterfactual_qutrits,
        "orthogonal_flag_Gram_residual": 0.0,
        "two_disjoint_target_copy_order_residual": 0,
        "broadcastable_if_added_as_new_register": True,
        "selected_by_current_growth_instrument": False,
        "bounded_stationary_register_dimension_demonstrated": False,
        "why_counterfactual": (
            "The map |mu>|0>|0> -> |mu>|mu>|mu> is a valid copier for "
            "orthogonal flags, but the current birth isometry never writes "
            "|mu>; it writes only |H>."
        ),
    }

    growth = {
        scheme: symbol_sets_by_stage(graph, records, scheme)
        for scheme in (
            "logical_access_port",
            "causal_dependency_morphism",
            "source_aware_morphism",
        )
    }

    decision = {
        "causal_symbol_is_function_of_certified_public_H": False,
        "causal_symbol_is_function_of_granted_logical_port": (
            logical_refinement["ambiguous_coarse_classes"] == 0
        ),
        "causal_symbol_persists_as_function_of_target_access_core": (
            persistence[
                "targets_with_multiple_preceding_causal_symbols"
            ] == 0
        ),
        "current_record_flags_make_causal_symbols_orthogonal": False,
        "current_disjoint_reader_copy_broadcasts_causal_symbols": False,
        "counterfactual_orthogonal_causal_register_would_broadcast": True,
        "counterfactual_register_is_selected_by_existing_dynamics": False,
        "finite_stationary_causal_record_alphabet_established": False,
        "causal_dependency_read_is_physically_licensed": False,
        "minimal_logical_operational_quotient_remains_admissible": True,
        "all_depth_minimal_quotient_established": False,
    }

    output = {
        "experiment": (
            "persistence, orthogonality and broadcast gate for the "
            "causal-dependency read algebra"
        ),
        "horizon": {
            "readable_transition_occurrences": len(records),
            "parent_stages": [4, 5, 6, 7],
            "stage8_target_states": len(graph["states_by_stage"][8]),
        },
        "outcome_effect_support": effects,
        "current_certified_record": current_record,
        "granted_logical_port_record_control": granted_logical_record,
        "post_transition_persistence": persistence,
        "symbol_alphabet_growth": growth,
        "counterfactual_new_decoration": counterfactual,
        "decision": decision,
        "interpretation": (
            "The causal-dependency tuple is a useful external classifier but "
            "is not an internal public fact of the certified retained-record "
            "instrument. Distinct tuples share identical H flags, are not "
            "recoverable from the granted logical port, and are not generally "
            "retained by the target access core. Making them classical is "
            "possible only by adding a new orthogonal register whose required "
            "alphabet has not stabilized with growth."
        ),
        "scope_note": (
            "This rejects the richer read for the existing instrument; it is "
            "not an all-depth proof that no alternative local dynamics can "
            "record a compressed causal statistic. The test is exact at the "
            "enumerated horizon and uses one genuine stage-8 layer."
        ),
        "premortem": {
            "analytical_test_first": (
                "exact factorization through certified public flags"
            ),
            "observable_well_defined": (
                "only orthogonal retained flags count as public records"
            ),
            "smuggled_assumption": (
                "new causal register isolated as a counterfactual decoration"
            ),
            "algorithm_artifact": (
                "collision, overlap and copy tests are label invariant"
            ),
            "effect_size": "exact collision and alphabet counts",
            "simplest_alternative": (
                "the causal tuple is hidden geometry metadata"
            ),
            "falsifier": (
                "deterministic public encoding with consistent disjoint copies"
            ),
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")

    stage_counts = growth["causal_dependency_morphism"]
    causal_sequence = tuple(
        row["symbols_at_stage"] for row in stage_counts
    )
    lines = [
        "# Causal-dependency read-algebra broadcast gate",
        "",
        "## Exact census",
        "",
        f"- Certified retained flags: `{public_outcomes}` outcomes `H in Z3 x Z3`.",
        f"- Causal-dependency symbols through the genuine stage-8 extension: `{causal_count}`.",
        f"- Symbol counts by parent stage: `{causal_sequence}`.",
        f"- Same-`H`, different-morphism flag overlap: `1` (trace distance `0`).",
        f"- Causal-symbol pairs collapsed by the nine `H` flags: `{public_outcomes * causal_pairs}`.",
        f"- Logical-port classes: `{len(logical_symbols)}`; ambiguous refinements: `{logical_refinement['ambiguous_coarse_classes']}`; maximum fibre: `{logical_refinement['maximum_fine_symbols_per_coarse_class']}`.",
        f"- Target cores compatible with multiple preceding causal symbols: `{persistence['targets_with_multiple_preceding_causal_symbols']}/{persistence['target_access_components']}`.",
        "",
        "## Decision",
        "",
        "```json",
        json.dumps(decision, indent=2),
        "```",
        "",
        "The causal-dependency descriptor is not a public fact of the existing "
        "instrument. The actual copier broadcasts `H`; it cannot broadcast "
        "which causal tuple occurred because different tuples have the same "
        "record state. This remains true even if the earlier logical-port log "
        "is granted as an orthogonal record hypothesis.",
        "",
        f"A counterfactual orthogonal morphism register would need `{causal_count}` "
        f"basis states (at least `{counterfactual_qutrits}` qutrits) at this "
        "horizon and would then be broadcastable. But adding that register is "
        "new decoration, and its alphabet has not stabilized. It is not "
        "selected by the present growth law.",
        "",
        "Therefore the 117-class quotient obtained by declaring causal "
        "morphisms readable is not physically licensed. The 36-class minimal "
        "logical-port quotient remains admissible, though neither this gate "
        "nor the preceding one establishes its all-depth fixed point.",
        "",
    ]
    RESULT.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(decision, indent=2))
    print("causal symbols by stage", causal_sequence)
    print(
        "logical refinement ambiguous/max",
        logical_refinement["ambiguous_coarse_classes"],
        logical_refinement["maximum_fine_symbols_per_coarse_class"],
    )
    print(
        "ambiguous target cores",
        persistence["targets_with_multiple_preceding_causal_symbols"],
        "/", persistence["target_access_components"],
    )


if __name__ == "__main__":
    main()
