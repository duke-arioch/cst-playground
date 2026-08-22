"""Boundary-observable gate for the surviving marked K2,2 response.

Simple observables are assigned to the canonical stage-seven marked causets
from ``completion_location_harmonic_generator_gate`` and propagated backward
with the scalar baseline law.  The resulting conditional expectations are
harmonic by construction.  Each candidate is then tested for

* exact proportionality to the derived seven-component stage-four response;
* zero potential difference on every unread transition through stage six.

Single observables are the selection test.  Predeclared dictionary spans are
reported separately as diagnostics: a fitted combination can identify which
terminal distinctions are sufficient, but is not a selected boundary state.
"""

from __future__ import annotations

from fractions import Fraction
import json
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import completion_location_harmonic_generator_gate as harmonic  # noqa: E402
import completion_location_three_birth_functorial_gate as three_birth  # noqa: E402
import completion_location_two_birth_sewing_gate as sewing  # noqa: E402
import stage4_to5_cycle_support_orbit_census as census  # noqa: E402


PARENT_MASK = harmonic.PARENT_MASK
TERMINAL_STAGE = harmonic.MAX_PARENT_STAGE + 1


PREDICATE_NAMES = (
    "any_c_only_future",
    "any_d_only_future",
    "any_common_future",
    "c_future_strictly_larger",
    "c_future_not_smaller",
    "any_c_only_maximal_frontier",
    "any_common_maximal_frontier",
    "all_new_events_above_c",
)

COUNT_NAMES = (
    "c_only_count",
    "d_only_count",
    "common_future_count",
    "c_minus_d_count",
    "new_relation_count",
    "interval_1_count",
)

MASS_NAMES = (
    "next_archive_read_mass",
    "next_c_not_d_precursor_mass",
    "next_c_and_d_precursor_mass",
    "next_reconstruct_without_c_mass",
)

ALL_NONTRIVIAL_NAMES = PREDICATE_NAMES + COUNT_NAMES + MASS_NAMES

DICTIONARY_GROUPS = {
    "existence_predicates": PREDICATE_NAMES,
    "marked_future_counts": COUNT_NAMES,
    "next_step_probability_masses": MASS_NAMES,
    "predicates_plus_counts": PREDICATE_NAMES + COUNT_NAMES,
    "all_predeclared_observables": ALL_NONTRIVIAL_NAMES,
}


def boundary_baseline_specs():
    """Extend the earlier controls by one positive coupling for stage 7->8."""
    extension = {
        "transitive_percolation_t_1_over_2": Fraction(1, 2) ** 7,
        "transitive_percolation_t_1": Fraction(1),
        "transitive_percolation_t_2": Fraction(2) ** 7,
        "generic_positive_1_2_3_5_7_11_13": Fraction(17),
        "generic_positive_3_1_4_1_5_9_2": Fraction(6),
    }
    result = []
    for baseline in harmonic.baseline_specs():
        if baseline["kind"] == "uniform":
            result.append(baseline)
            continue
        result.append({
            **baseline,
            "couplings": baseline["couplings"] + (
                extension[baseline["name"]],
            ),
        })
    return tuple(result)


def terminal_observables(graph, signature, baseline, parent):
    mask, vertex_count, completion = graph["representatives"][signature]
    if vertex_count != TERMINAL_STAGE:
        raise AssertionError("terminal observable evaluated off the horizon")
    completions = tuple(parent["cycle_completers"])
    other = next(item for item in completions if item != completion)
    features = graph["features"][signature]
    maxima = set(census.maximal_vertices(mask, vertex_count))
    new_vertices = tuple(range(harmonic.OLD_COUNT, vertex_count))

    c_only_maximal = any(
        vertex in maxima
        and harmonic.relation(mask, vertex_count, completion, vertex)
        and not harmonic.relation(mask, vertex_count, other, vertex)
        for vertex in new_vertices
    )
    common_maximal = any(
        vertex in maxima
        and harmonic.relation(mask, vertex_count, completion, vertex)
        and harmonic.relation(mask, vertex_count, other, vertex)
        for vertex in new_vertices
    )

    p = harmonic.probabilities(mask, vertex_count, baseline)
    edges, cycle = three_birth.embedded_old_cycle(
        PARENT_MASK, mask, vertex_count
    )
    read_mass = Fraction(0)
    c_not_d_mass = Fraction(0)
    c_and_d_mass = Fraction(0)
    reconstruct_without_c_mass = Fraction(0)
    for support, _maxima in sewing.transition_ideals(mask, vertex_count):
        includes_c = bool((support >> completion) & 1)
        includes_d = bool((support >> other) & 1)
        readable = three_birth.old_cycle_readable(
            mask, vertex_count, support, edges, cycle, completion
        )
        if readable:
            read_mass += p[support]
        if includes_c and not includes_d:
            c_not_d_mass += p[support]
        if includes_c and includes_d:
            c_and_d_mass += p[support]
        if readable and not includes_c:
            reconstruct_without_c_mass += p[support]

    c_only = features["c_only"]
    d_only = features["d_only"]
    common = features["both"]
    result = {
        "constant_zero_response_control": Fraction(1),
        "any_c_only_future": Fraction(c_only > 0),
        "any_d_only_future": Fraction(d_only > 0),
        "any_common_future": Fraction(common > 0),
        "c_future_strictly_larger": Fraction(c_only > d_only),
        "c_future_not_smaller": Fraction(c_only >= d_only),
        "any_c_only_maximal_frontier": Fraction(c_only_maximal),
        "any_common_maximal_frontier": Fraction(common_maximal),
        "all_new_events_above_c": Fraction(
            all(
                harmonic.relation(mask, vertex_count, completion, vertex)
                for vertex in new_vertices
            )
        ),
        "c_only_count": c_only,
        "d_only_count": d_only,
        "common_future_count": common,
        "c_minus_d_count": c_only - d_only,
        "new_relation_count": features["new_relations"],
        "interval_1_count": features["interval_1"],
        "next_archive_read_mass": read_mass,
        "next_c_not_d_precursor_mass": c_not_d_mass,
        "next_c_and_d_precursor_mass": c_and_d_mass,
        "next_reconstruct_without_c_mass": reconstruct_without_c_mass,
    }
    return result


def backward_potentials(graph, terminal_values, baseline):
    potentials = {
        name: {
            signature: values[name]
            for signature, values in terminal_values.items()
        }
        for name in terminal_values[next(iter(terminal_values))]
    }
    for stage in range(TERMINAL_STAGE - 1, 3, -1):
        for signature in graph["states_by_stage"][stage]:
            mask, vertex_count, _completion = graph["representatives"][
                signature
            ]
            p = harmonic.probabilities(mask, vertex_count, baseline)
            for name in potentials:
                potentials[name][signature] = sum(
                    p[transition["support"]]
                    * potentials[name][transition["child"]]
                    for transition in graph["transitions"][signature]
                )
    return potentials


def transition_differences(graph, potential):
    result = []
    for stage in range(4, harmonic.MAX_PARENT_STAGE + 1):
        for parent_signature in graph["states_by_stage"][stage]:
            for transition in graph["transitions"][parent_signature]:
                result.append({
                    "stage": stage,
                    "parent": parent_signature,
                    "support": transition["support"],
                    "readable": transition["readable"],
                    "difference": (
                        potential[transition["child"]]
                        - potential[parent_signature]
                    ),
                })
    return result


def seed_target(graph, baseline, first_g):
    completion, root = graph["root_raw"][0]
    mask, vertex_count, _ = graph["representatives"][root]
    p = harmonic.probabilities(mask, vertex_count, baseline)
    return root, {
        transition["support"]: (
            first_g[(PARENT_MASK, completion, transition["support"])]
            / p[transition["support"]]
        )
        for transition in graph["transitions"][root]
    }


def single_observable_audit(graph, name, potential, target, root):
    differences = transition_differences(graph, potential)
    root_differences = {
        row["support"]: row["difference"]
        for row in differences if row["parent"] == root
    }
    nonzero_targets = tuple(
        support for support, value in target.items() if value
    )
    candidate_scales = tuple(
        root_differences[support] / target[support]
        for support in nonzero_targets
    )
    ray_match = bool(
        candidate_scales
        and candidate_scales[0] != 0
        and all(value == candidate_scales[0] for value in candidate_scales)
        and all(
            root_differences[support] == 0
            for support, value in target.items() if not value
        )
    )
    unread_violations = tuple(
        row for row in differences
        if not row["readable"] and row["difference"] != 0
    )
    return {
        "observable": name,
        "seed_ray_match": ray_match,
        "seed_scale_if_matched": (
            str(candidate_scales[0]) if ray_match else None
        ),
        "unread_locality_violation_count": len(unread_violations),
        "passes_seed_and_all_unread_locality": (
            ray_match and not unread_violations
        ),
        "first_unread_violation": (
            {
                "stage": unread_violations[0]["stage"],
                "support": unread_violations[0]["support"],
                "difference": str(unread_violations[0]["difference"]),
            }
            if unread_violations else None
        ),
    }


def dictionary_rows(graph, potentials, target, root, names,
                    maximum_locality_stage):
    rows = []
    root_transitions = graph["transitions"][root]
    for transition in root_transitions:
        support = transition["support"]
        coefficients = {}
        for column, name in enumerate(names):
            value = (
                potentials[name][transition["child"]]
                - potentials[name][root]
            )
            if value:
                coefficients[column] = value
        rows.append((coefficients, target[support], "seed_ray_unit_scale"))

    for stage in range(4, maximum_locality_stage + 1):
        for parent_signature in graph["states_by_stage"][stage]:
            for transition in graph["transitions"][parent_signature]:
                if transition["readable"]:
                    continue
                coefficients = {}
                for column, name in enumerate(names):
                    value = (
                        potentials[name][transition["child"]]
                        - potentials[name][parent_signature]
                    )
                    if value:
                        coefficients[column] = value
                rows.append((
                    coefficients, Fraction(0),
                    f"unread_locality_stage_{stage}",
                ))
    return rows


def feasibility(rows, variable_count):
    rank, augmented = sewing.exact_ranks(rows, variable_count)
    return {
        "equation_count": len(rows),
        "coefficient_rank": rank,
        "augmented_rank": augmented,
        "consistent": rank == augmented,
        "affine_dimension": variable_count - rank if rank == augmented else None,
    }


def dictionary_audit(graph, potentials, target, root, names):
    seed_only = feasibility(
        dictionary_rows(graph, potentials, target, root, names, 3),
        len(names),
    )
    root_locality = feasibility(
        dictionary_rows(graph, potentials, target, root, names, 4),
        len(names),
    )
    training = feasibility(
        dictionary_rows(graph, potentials, target, root, names, 5),
        len(names),
    )
    full = feasibility(
        dictionary_rows(
            graph, potentials, target, root, names,
            harmonic.MAX_PARENT_STAGE,
        ),
        len(names),
    )
    return {
        "observable_count": len(names),
        "observables": names,
        "seed_span": seed_only,
        "seed_plus_root_unread_locality": root_locality,
        "training_through_stage_5_locality": training,
        "full_through_stage_6_locality": full,
        "passes_full_dictionary_span": full["consistent"],
        "selected_single_boundary_condition": False,
    }


def first_incremental_locality_gap(graph, potentials, target, root, names):
    """Order-dependent diagnostic locating the first added unread edge gap."""
    rows = dictionary_rows(graph, potentials, target, root, names, 3)
    for stage in range(4, harmonic.MAX_PARENT_STAGE + 1):
        for parent_signature in sorted(
            graph["states_by_stage"][stage], key=repr
        ):
            for transition in sorted(
                graph["transitions"][parent_signature],
                key=lambda item: item["support"],
            ):
                if transition["readable"]:
                    continue
                coefficients = {}
                for column, name in enumerate(names):
                    value = (
                        potentials[name][transition["child"]]
                        - potentials[name][parent_signature]
                    )
                    if value:
                        coefficients[column] = value
                rows.append((coefficients, Fraction(0), "incremental_locality"))
                result = feasibility(rows, len(names))
                if not result["consistent"]:
                    mask, vertex_count, completion = graph["representatives"][
                        parent_signature
                    ]
                    child_mask, _child_count, _child_completion = graph[
                        "representatives"
                    ][transition["child"]]
                    return {
                        "stage": stage,
                        "parent_mask": mask,
                        "parent_vertex_count": vertex_count,
                        "completion": completion,
                        "unread_support": transition["support"],
                        "child_mask": child_mask,
                        "rank_at_gap": result["coefficient_rank"],
                        "augmented_rank_at_gap": result["augmented_rank"],
                        "note": (
                            "first gap in deterministic row order; this locates the obstruction but is not a unique minimal certificate"
                        ),
                    }
    return None


def main():
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    parent = next(
        row for row in source["stage4"]["cyclic_parent_rows"]
        if row["parent_mask"] == PARENT_MASK
    )
    old_edges = census.hasse_edges(PARENT_MASK, harmonic.OLD_COUNT)
    old_cycle = census.cycle_basis(old_edges, harmonic.OLD_COUNT)[0]
    graph = harmonic.build_marked_state_graph(
        parent, old_edges, old_cycle
    )
    first_g = sewing.first_coefficients(
        source["stage4"]["cyclic_parent_rows"]
    )

    baseline_rows = []
    for baseline in boundary_baseline_specs():
        terminal_values = {
            signature: terminal_observables(
                graph, signature, baseline, parent
            )
            for signature in graph["states_by_stage"][TERMINAL_STAGE]
        }
        potentials = backward_potentials(
            graph, terminal_values, baseline
        )
        root, target = seed_target(graph, baseline, first_g)
        single_rows = [
            single_observable_audit(
                graph, name, potentials[name], target, root
            )
            for name in (
                "constant_zero_response_control",
                *ALL_NONTRIVIAL_NAMES,
            )
        ]
        dictionary_rows_result = [
            {
                "dictionary": group_name,
                **dictionary_audit(
                    graph, potentials, target, root, names
                ),
                "first_incremental_locality_gap": (
                    first_incremental_locality_gap(
                        graph, potentials, target, root, names
                    )
                ),
            }
            for group_name, names in DICTIONARY_GROUPS.items()
        ]
        baseline_rows.append({
            **sewing.serializable_baseline(baseline),
            "single_observable_results": single_rows,
            "dictionary_span_results": dictionary_rows_result,
            "single_observables_passing": tuple(
                row["observable"] for row in single_rows
                if row["passes_seed_and_all_unread_locality"]
            ),
            "dictionaries_passing_full_span": tuple(
                row["dictionary"] for row in dictionary_rows_result
                if row["passes_full_dictionary_span"]
            ),
        })

    universal_single = tuple(
        name for name in ALL_NONTRIVIAL_NAMES
        if all(
            name in row["single_observables_passing"]
            for row in baseline_rows
        )
    )
    universal_dictionary = tuple(
        group_name for group_name in DICTIONARY_GROUPS
        if all(
            group_name in row["dictionaries_passing_full_span"]
            for row in baseline_rows
        )
    )
    decision = {
        "single_predeclared_boundary_observables_passing_every_baseline": universal_single,
        "predeclared_dictionary_spans_passing_every_baseline": universal_dictionary,
        "simple_boundary_observable_selects_feedback": bool(universal_single),
        "boundary_dictionary_is_sufficient_but_not_selected": (
            bool(universal_dictionary) and not universal_single
        ),
        "if_no_single_or_dictionary_passes": (
            "the tested simple terminal order observables do not explain the harmonic boundary freedom; enrich persistent state before enlarging the terminal dictionary"
        ),
        "finite_horizon_only": True,
    }
    output = {
        "experiment": "simple boundary observables for marked K2,2 feedback",
        "terminal_stage": TERMINAL_STAGE,
        "terminal_marked_state_count": len(
            graph["states_by_stage"][TERMINAL_STAGE]
        ),
        "single_observable_count_including_constant_control": (
            len(ALL_NONTRIVIAL_NAMES) + 1
        ),
        "dictionary_groups": DICTIONARY_GROUPS,
        "stage_7_to_8_coupling_extension": {
            baseline["name"]: (
                str(baseline["couplings"][-1])
                if baseline["kind"] == "csg" else "uniform"
            )
            for baseline in boundary_baseline_specs()
        },
        "baseline_rows": baseline_rows,
        "decision": decision,
        "scope": (
            "finite stage-seven boundary conditions propagated exactly backward; single observables are selection tests, while fitted dictionary spans are diagnostic only"
        ),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "all backward expectations and ray/locality comparisons are exact rational calculations",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "terminal observables use only canonical marked causets, the old H1 line, and the completion event",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN_WITH_EXPLICIT_BOUNDARY_CANDIDATES",
                "note": "each predicate is a proposed state choice, not a consequence of CST",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "natural labels are quotiented before observables are assigned",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "exact ray membership is tested; no finite-horizon magnitude is extrapolated",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "single predicates and the constant zero-response control precede fitted dictionary spans",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "any seed-ray mismatch or unread transition response rejects a single candidate",
            },
        },
    }
    path = HERE / "completion_location_boundary_observable_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    for row in baseline_rows:
        print(row["name"])
        print(" single passes", row["single_observables_passing"])
        print(" dictionary passes", row["dictionaries_passing_full_span"])
        for item in row["dictionary_span_results"]:
            print("  ", item["dictionary"], "seed/root/train/full",
                  item["seed_span"]["consistent"],
                  item["seed_plus_root_unread_locality"]["consistent"],
                  item["training_through_stage_5_locality"]["consistent"],
                  item["full_through_stage_6_locality"]["consistent"],
                  "rank/aug",
                  item["full_through_stage_6_locality"]["coefficient_rank"],
                  item["full_through_stage_6_locality"]["augmented_rank"])
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
