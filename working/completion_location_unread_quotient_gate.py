"""Unread-edge quotient and minimal-register gate.

Read locality requires a scalar archive-coupled potential to be equal across
every transition whose precursor cannot read the old H1 archive.  This script
therefore contracts all such transitions in the canonical marked-causet graph.

It tests whether the quotient has a simple interpretation by auditing

* component counts and finite-group/homology numerology;
* uniqueness of reverse unread normal forms;
* ambiguity of the number of archive-reading births leading to one causet;
* linear invariants in the predeclared intrinsic feature dictionary;
* exact recovery of the previous 67-dimensional harmonic solution family.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import json
import math
import sys
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import completion_location_harmonic_generator_gate as harmonic  # noqa: E402
import completion_location_two_birth_sewing_gate as sewing  # noqa: E402
import stage4_to5_cycle_support_orbit_census as census  # noqa: E402


PARENT_MASK = harmonic.PARENT_MASK


class DisjointSet:
    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0] * size

    def find(self, item):
        while self.parent[item] != item:
            self.parent[item] = self.parent[self.parent[item]]
            item = self.parent[item]
        return item

    def union(self, left, right):
        left = self.find(left)
        right = self.find(right)
        if left == right:
            return
        if self.rank[left] < self.rank[right]:
            left, right = right, left
        self.parent[right] = left
        if self.rank[left] == self.rank[right]:
            self.rank[left] += 1


def descriptor(graph, signature):
    mask, vertex_count, completion = graph["representatives"][signature]
    return {
        "stage": vertex_count,
        "mask": mask,
        "completion": completion,
    }


def is_power(value, base):
    if value < 1:
        return False
    while value % base == 0:
        value //= base
    return value == 1


def build_quotient(graph):
    state_keys = tuple(sorted(
        graph["representatives"],
        key=lambda signature: (
            graph["representatives"][signature][1], repr(signature)
        ),
    ))
    state_index = {signature: index for index, signature in enumerate(state_keys)}
    dsu = DisjointSet(len(state_keys))
    unread_edges = []
    readable_edges = []
    incoming_unread = defaultdict(set)
    for stage in range(4, harmonic.MAX_PARENT_STAGE + 1):
        for parent_signature in graph["states_by_stage"][stage]:
            for transition in graph["transitions"][parent_signature]:
                edge = (parent_signature, transition["child"], transition["support"])
                if transition["readable"]:
                    readable_edges.append(edge)
                else:
                    unread_edges.append(edge)
                    incoming_unread[transition["child"]].add(parent_signature)
                    dsu.union(
                        state_index[parent_signature],
                        state_index[transition["child"]],
                    )

    root_to_states = defaultdict(list)
    for signature in state_keys:
        root_to_states[dsu.find(state_index[signature])].append(signature)
    ordered_roots = sorted(
        root_to_states,
        key=lambda root: min(state_index[item] for item in root_to_states[root]),
    )
    component_of = {}
    components = []
    for component_id, root in enumerate(ordered_roots):
        members = tuple(sorted(
            root_to_states[root], key=lambda item: state_index[item]
        ))
        components.append(members)
        for signature in members:
            component_of[signature] = component_id
    return {
        "state_keys": state_keys,
        "state_index": state_index,
        "unread_edges": tuple(unread_edges),
        "readable_edges": tuple(readable_edges),
        "incoming_unread": incoming_unread,
        "components": tuple(components),
        "component_of": component_of,
    }


def reverse_unread_normal_forms(graph, quotient):
    normal_forms = {}
    for stage in range(4, harmonic.MAX_PARENT_STAGE + 2):
        for signature in graph["states_by_stage"][stage]:
            parents = quotient["incoming_unread"].get(signature, set())
            if not parents:
                normal_forms[signature] = frozenset((signature,))
            else:
                normal_forms[signature] = frozenset().union(
                    *(normal_forms[parent] for parent in parents)
                )
    return normal_forms


def readable_log_counts(graph):
    _completion, root = graph["root_raw"][0]
    counts = {signature: set() for signature in graph["representatives"]}
    counts[root].add(0)
    for stage in range(4, harmonic.MAX_PARENT_STAGE + 1):
        for parent_signature in graph["states_by_stage"][stage]:
            for transition in graph["transitions"][parent_signature]:
                increment = int(transition["readable"])
                counts[transition["child"]].update(
                    value + increment for value in counts[parent_signature]
                )
    return {signature: frozenset(values) for signature, values in counts.items()}


def component_summary(graph, quotient, normal_forms, log_counts):
    rows = []
    for component_id, members in enumerate(quotient["components"]):
        stages = tuple(
            graph["representatives"][signature][1] for signature in members
        )
        component_normal_forms = frozenset().union(
            *(normal_forms[signature] for signature in members)
        )
        component_log_counts = frozenset().union(
            *(log_counts[signature] for signature in members)
        )
        minimum_stage = min(stages)
        minimum_members = tuple(
            signature for signature in members
            if graph["representatives"][signature][1] == minimum_stage
        )
        rows.append({
            "component_id": component_id,
            "state_count": len(members),
            "minimum_stage": minimum_stage,
            "maximum_stage": max(stages),
            "stage_counts": {
                str(stage): stages.count(stage) for stage in sorted(set(stages))
            },
            "minimum_stage_state_count": len(minimum_members),
            "reverse_unread_normal_form_count": len(component_normal_forms),
            "readable_log_counts": tuple(sorted(component_log_counts)),
            "readable_log_count_ambiguous": len(component_log_counts) > 1,
            "representative_minimum_state": descriptor(
                graph, minimum_members[0]
            ),
        })
    return rows


def histogram(values):
    return {
        str(key): count for key, count in sorted(Counter(values).items())
    }


def feature_invariant_audit(graph, quotient):
    results = []
    for basis_name, feature_names in harmonic.FEATURE_BASES.items():
        rows = []
        for parent_signature, child_signature, _support in quotient["unread_edges"]:
            coefficients = {}
            for column, name in enumerate(feature_names):
                value = (
                    graph["features"][child_signature][name]
                    - graph["features"][parent_signature][name]
                )
                if value:
                    coefficients[column] = value
            rows.append((coefficients, Fraction(0), "unread_feature_difference"))
        rank, augmented = sewing.exact_ranks(rows, len(feature_names))
        if rank != augmented:
            raise AssertionError("homogeneous invariant system became inconsistent")
        nullity = len(feature_names) - rank
        matrix = sp.Matrix([
            [
                sp.Rational(
                    graph["features"][child_signature][name].numerator
                    - graph["features"][parent_signature][name].numerator,
                    1,
                )
                for name in feature_names
            ]
            for parent_signature, child_signature, _support
            in quotient["unread_edges"]
        ])
        # All features are integral in this gate.  Normalize SymPy's rational
        # nullspace vectors to primitive integer coefficient tuples.
        invariant_vectors = []
        for vector in matrix.nullspace():
            denominator_lcm = 1
            for value in vector:
                denominator_lcm = math.lcm(
                    denominator_lcm, int(value.q)
                )
            integers = [int(value * denominator_lcm) for value in vector]
            divisor = 0
            for value in integers:
                divisor = math.gcd(divisor, abs(value))
            if divisor:
                integers = [value // divisor for value in integers]
            first_nonzero = next((value for value in integers if value), 1)
            if first_nonzero < 0:
                integers = [-value for value in integers]
            invariant_vectors.append(tuple(integers))

        labels = {}
        for signature in quotient["state_keys"]:
            labels[signature] = tuple(
                sum(
                    Fraction(coefficient)
                    * graph["features"][signature][name]
                    for coefficient, name in zip(vector, feature_names)
                )
                for vector in invariant_vectors
            )
        label_to_components = defaultdict(set)
        for signature, label in labels.items():
            label_to_components[label].add(
                quotient["component_of"][signature]
            )
        effective_vectors = []
        for vector_index, vector in enumerate(invariant_vectors):
            values = {label[vector_index] for label in labels.values()}
            if len(values) <= 1:
                continue
            effective_vectors.append({
                "coefficients": {
                    name: coefficient
                    for name, coefficient in zip(feature_names, vector)
                    if coefficient
                },
                "distinct_value_count": len(values),
            })
        terminal_stage = harmonic.MAX_PARENT_STAGE + 1
        results.append({
            "basis": basis_name,
            "feature_count": len(feature_names),
            "unread_difference_rank": rank,
            "linear_invariant_nullity_including_constant": nullity,
            "nonconstant_linear_invariant_dimension": max(0, nullity - 1),
            "effective_nonconstant_basis_vector_count": len(effective_vectors),
            "effective_nonconstant_basis_vectors": effective_vectors,
            "distinct_joint_invariant_labels_all_states": len(set(labels.values())),
            "distinct_joint_invariant_labels_terminal_stage": len({
                labels[signature]
                for signature in graph["states_by_stage"][terminal_stage]
            }),
            "joint_invariant_label_separates_every_component": all(
                len(component_ids) == 1
                for component_ids in label_to_components.values()
            ),
            "maximum_components_sharing_one_invariant_label": max(
                len(component_ids)
                for component_ids in label_to_components.values()
            ),
        })
    return results


def quotient_harmonic_rows(graph, quotient, parent, first_g, baseline):
    component_of = quotient["component_of"]
    component_count = len(quotient["components"])
    completion, root = graph["root_raw"][0]
    root_mask, root_stage, _ = graph["representatives"][root]
    root_p = harmonic.probabilities(root_mask, root_stage, baseline)
    rows = []
    for transition in graph["transitions"][root]:
        coefficients = {}
        child_column = component_of[transition["child"]]
        root_column = component_of[root]
        coefficients[child_column] = coefficients.get(
            child_column, Fraction(0)
        ) + 1
        coefficients[root_column] = coefficients.get(
            root_column, Fraction(0)
        ) - 1
        coefficients = {
            column: value for column, value in coefficients.items() if value
        }
        support = transition["support"]
        rhs = first_g[(PARENT_MASK, completion, support)] / root_p[support]
        rows.append((coefficients, rhs, "seed"))

    for stage in range(4, harmonic.MAX_PARENT_STAGE + 1):
        for parent_signature in graph["states_by_stage"][stage]:
            mask, vertex_count, _completion = graph["representatives"][
                parent_signature
            ]
            p = harmonic.probabilities(mask, vertex_count, baseline)
            coefficients = {
                component_of[parent_signature]: Fraction(1)
            }
            for transition in graph["transitions"][parent_signature]:
                column = component_of[transition["child"]]
                coefficients[column] = coefficients.get(
                    column, Fraction(0)
                ) - p[transition["support"]]
            coefficients = {
                column: value for column, value in coefficients.items() if value
            }
            rows.append((coefficients, Fraction(0), f"harmonic_stage_{stage}"))
    rank, augmented = sewing.exact_ranks(rows, component_count)
    return {
        **sewing.serializable_baseline(baseline),
        "quotient_variable_count": component_count,
        "equation_count": len(rows),
        "coefficient_rank": rank,
        "augmented_rank": augmented,
        "consistent": rank == augmented,
        "affine_dimension": component_count - rank if rank == augmented else None,
    }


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
    graph = harmonic.build_marked_state_graph(parent, old_edges, old_cycle)
    quotient = build_quotient(graph)
    normal_forms = reverse_unread_normal_forms(graph, quotient)
    log_counts = readable_log_counts(graph)
    component_rows = component_summary(
        graph, quotient, normal_forms, log_counts
    )
    feature_rows = feature_invariant_audit(graph, quotient)
    first_g = sewing.first_coefficients(
        source["stage4"]["cyclic_parent_rows"]
    )
    baseline_rows = [
        quotient_harmonic_rows(
            graph, quotient, parent, first_g, baseline
        )
        for baseline in harmonic.baseline_specs()
    ]

    component_of = quotient["component_of"]
    readable_self_loops = sum(
        component_of[parent_signature] == component_of[child_signature]
        for parent_signature, child_signature, _support
        in quotient["readable_edges"]
    )
    distinct_readable_component_edges = {
        (component_of[parent_signature], component_of[child_signature])
        for parent_signature, child_signature, _support
        in quotient["readable_edges"]
        if component_of[parent_signature] != component_of[child_signature]
    }
    stage_component_counts = {
        str(stage): len({
            component_of[signature]
            for signature in graph["states_by_stage"][stage]
        })
        for stage in sorted(graph["states_by_stage"])
    }
    ambiguous_states = tuple(
        signature for signature, values in log_counts.items()
        if len(values) > 1
    )
    multiple_normal_form_states = tuple(
        signature for signature, values in normal_forms.items()
        if len(values) > 1
    )
    terminal_stage = harmonic.MAX_PARENT_STAGE + 1
    terminal_components = {
        component_of[signature]
        for signature in graph["states_by_stage"][terminal_stage]
    }
    component_count = len(quotient["components"])
    all_dimensions = tuple(row["affine_dimension"] for row in baseline_rows)
    normal_form_stage_matches_read_count = all(
        len(normal_forms[signature]) == 1
        and len(log_counts[signature]) == 1
        and (
            graph["representatives"][next(iter(normal_forms[signature]))][1]
            - harmonic.OLD_COUNT
        ) == next(iter(log_counts[signature]))
        for signature in quotient["state_keys"]
    )
    unique_normal_forms = {
        next(iter(values)) for values in normal_forms.values()
        if len(values) == 1
    }
    normal_form_stage_histogram = histogram(
        graph["representatives"][signature][1]
        for signature in unique_normal_forms
    )
    terminal_read_count_histogram = histogram(
        next(iter(log_counts[signature]))
        for signature in graph["states_by_stage"][terminal_stage]
        if len(log_counts[signature]) == 1
    )
    dependency_overheads = []
    for signature in unique_normal_forms:
        if len(log_counts[signature]) != 1:
            continue
        core_size = (
            graph["representatives"][signature][1] - harmonic.OLD_COUNT
        )
        dependency_overheads.append(
            core_size - next(iter(log_counts[signature]))
        )
    readable_count_equals_completion_future_size = all(
        len(log_counts[signature]) == 1
        and next(iter(log_counts[signature])) == (
            graph["features"][signature]["c_only"]
            + graph["features"][signature]["both"]
        )
        for signature in quotient["state_keys"]
    )

    decision = {
        "unread_edge_component_count": component_count,
        "all_states_have_unique_reverse_unread_normal_form": not multiple_normal_form_states,
        "states_with_multiple_reverse_unread_normal_forms": len(multiple_normal_form_states),
        "canonical_causets_with_ambiguous_readable_log_count": len(ambiguous_states),
        "terminal_causets_with_ambiguous_readable_log_count": sum(
            len(log_counts[signature]) > 1
            for signature in graph["states_by_stage"][terminal_stage]
        ),
        "quotient_is_power_of_Z3_sector_count": is_power(component_count, 3),
        "terminal_component_count_is_power_of_Z3_sector_count": is_power(
            len(terminal_components), 3
        ),
        "quotient_harmonic_dimensions": all_dimensions,
        "quotient_exactly_recovers_previous_67_dimensional_family": all(
            dimension == 67 for dimension in all_dimensions
        ),
        "small_intrinsic_linear_invariant_found": any(
            row["nonconstant_linear_invariant_dimension"] > 0
            for row in feature_rows
        ),
        "small_intrinsic_invariants_classify_all_components": any(
            row["joint_invariant_label_separates_every_component"]
            for row in feature_rows
        ),
        "small_unique_unread_reduced_core_register_supported": (
            not multiple_normal_form_states
        ),
        "history_log_register_required_if_read_count_ambiguous": bool(
            ambiguous_states
        ),
        "unread_normal_form_stage_equals_old_archive_plus_readable_birth_count": normal_form_stage_matches_read_count,
        "component_label_is_unique_unread_compacted_read_skeleton": (
            not multiple_normal_form_states
            and normal_form_stage_matches_read_count
        ),
        "component_label_is_unique_dependency_closed_access_core": (
            not multiple_normal_form_states
        ),
        "some_irreducible_cores_retain_unread_causal_dependencies": any(
            value > 0 for value in dependency_overheads
        ),
        "readable_birth_count_equals_number_of_new_events_above_completion": readable_count_equals_completion_future_size,
    }
    output = {
        "experiment": "unread-edge quotient and minimal persistent register",
        "state_count": len(quotient["state_keys"]),
        "unread_transition_count": len(quotient["unread_edges"]),
        "readable_transition_count": len(quotient["readable_edges"]),
        "component_count": component_count,
        "minimum_binary_bits_to_name_components": math.ceil(
            math.log2(component_count)
        ),
        "stage_component_counts": stage_component_counts,
        "terminal_component_count": len(terminal_components),
        "component_size_histogram": histogram(
            row["state_count"] for row in component_rows
        ),
        "component_normal_form_count_histogram": histogram(
            row["reverse_unread_normal_form_count"] for row in component_rows
        ),
        "component_readable_log_ambiguity_count": sum(
            row["readable_log_count_ambiguous"] for row in component_rows
        ),
        "state_readable_log_count_cardinality_histogram": histogram(
            len(values) for values in log_counts.values()
        ),
        "unique_normal_form_stage_histogram": normal_form_stage_histogram,
        "terminal_readable_birth_count_histogram": terminal_read_count_histogram,
        "irreducible_core_unread_dependency_overhead_histogram": histogram(
            dependency_overheads
        ),
        "readable_transition_self_loop_count_after_quotient": readable_self_loops,
        "distinct_nontrivial_readable_component_edges": len(
            distinct_readable_component_edges
        ),
        "feature_invariant_audit": feature_rows,
        "baseline_quotient_harmonic_rows": baseline_rows,
        "first_multi_normal_form_state_examples": tuple(
            {
                "state": descriptor(graph, signature),
                "normal_form_count": len(normal_forms[signature]),
                "normal_forms": tuple(
                    descriptor(graph, item)
                    for item in list(normal_forms[signature])[:4]
                ),
            }
            for signature in multiple_normal_form_states[:5]
        ),
        "first_ambiguous_read_log_state_examples": tuple(
            {
                "state": descriptor(graph, signature),
                "possible_readable_birth_counts": tuple(
                    sorted(log_counts[signature])
                ),
            }
            for signature in ambiguous_states[:10]
        ),
        "component_rows": component_rows,
        "decision": decision,
        "scope": (
            "finite canonical marked-causet graph through stage seven; quotient is forced by exact unread-transition equalities, while physical interpretation of component labels is tested rather than assumed"
        ),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "components, normal forms, path-count ambiguity and ranks are exact finite graph calculations",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "only transitions previously classified as unable to read the old H1 archive are contracted",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "the quotient follows from locality; its interpretation as a physical register is a falsifiable hypothesis",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "nodes are canonical marked causets and all newborn natural labels are quotiented",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "stage-resolved finite counts are reported without continuum extrapolation",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "unique normal forms and low-dimensional feature invariants are required before calling the quotient a small register",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "multiple normal forms, ambiguous readable logs or only the constant feature invariant reject a simple state-derived register",
            },
        },
    }
    path = HERE / "completion_location_unread_quotient_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("states unread readable", output["state_count"],
          output["unread_transition_count"],
          output["readable_transition_count"])
    print("components / stage / terminal", component_count,
          stage_component_counts, len(terminal_components))
    print("normal form histogram", output[
        "component_normal_form_count_histogram"
    ])
    print("ambiguous log states", len(ambiguous_states), "terminal",
          decision["terminal_causets_with_ambiguous_readable_log_count"])
    print("log cardinality histogram", output[
        "state_readable_log_count_cardinality_histogram"
    ])
    print("feature invariants", feature_rows)
    print("quotient baselines", tuple(
        (row["name"], row["coefficient_rank"], row["augmented_rank"],
         row["affine_dimension"])
        for row in baseline_rows
    ))
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
