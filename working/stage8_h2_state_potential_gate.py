"""Test whether the exact normalized H^2 response is a state coboundary.

For q_e(t)=1+f_e t+g_e t^2 and parent normalization
Z_C(t)=sum_e p_e q_e(t), the physical response ratio is r_e=q_e/Z_C.
This gate builds the canonical joint-archive state graph, integrates r_e along
all paths, and demands exact path independence.  It also tests whether the
first two logarithmic state-potential coefficients have compact symmetric
state-feature formulae.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import itertools
import json
import pickle
from pathlib import Path

import completion_location_harmonic_generator_gate as harmonic
import joint_read_bell_family_no_go as bell
import higher_order_joint_read_pair_census as pair_census
import stage7_intrinsic_formula_search as feature_solver


HERE = Path(__file__).resolve().parent
SOLUTION_CACHE = HERE / "stage8_h2_order3_solution_cache.pkl"
GRAPH_CACHE = HERE / "stage8_marked_graph_cache.pkl"
OUTPUT = HERE / "stage8_h2_state_potential_gate.json"
HORIZON = 8


def poly_multiply(left, right):
    result = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, left_value in enumerate(left):
        for j, right_value in enumerate(right):
            result[i + j] += left_value * right_value
    while len(result) > 1 and not result[-1]:
        result.pop()
    return tuple(result)


def rational_equal(left_num, left_den, right_num, right_den):
    return poly_multiply(left_num, right_den) == poly_multiply(
        right_num, left_den
    )


def build_or_load_graph():
    if GRAPH_CACHE.exists():
        print("loading marked graph cache", flush=True)
        with GRAPH_CACHE.open("rb") as handle:
            return pickle.load(handle)
    previous = bell.MAX_PARENT_STAGE
    bell.MAX_PARENT_STAGE = HORIZON
    try:
        print("building marked graph through parent stage 8", flush=True)
        parent, old_edges, old_cycle, old_automorphisms, graph = bell.build_graph()
    finally:
        bell.MAX_PARENT_STAGE = previous
    cached = {
        "parent": parent,
        "old_edges": old_edges,
        "old_cycle": old_cycle,
        "old_automorphisms": old_automorphisms,
        "graph": graph,
    }
    with GRAPH_CACHE.open("wb") as handle:
        pickle.dump(cached, handle, protocol=pickle.HIGHEST_PROTOCOL)
    return cached


def joint_graph(cached, f_lookup, g_lookup):
    parent = cached["parent"]
    old_edges = cached["old_edges"]
    old_cycle = cached["old_cycle"]
    old_automorphisms = cached["old_automorphisms"]
    graph = cached["graph"]

    marked_to_joint = {}
    joint_representatives = {}
    stage_states = defaultdict(set)
    for marked, (mask, vertex_count, _completion) in graph[
        "representatives"
    ].items():
        joint = pair_census.joint_signature(
            mask, vertex_count, old_edges, old_cycle, old_automorphisms
        )
        marked_to_joint[marked] = joint
        joint_representatives.setdefault(joint, (mask, vertex_count))
        stage_states[vertex_count].add(joint)

    edges = []
    parent_normalizations = {}
    normalization_conflicts = []
    for marked_parent, transitions in graph["transitions"].items():
        mask, vertex_count, _completion = graph["representatives"][marked_parent]
        parent_joint = marked_to_joint[marked_parent]
        probabilities = harmonic.probabilities(
            mask, vertex_count,
            next(item for item in harmonic.baseline_specs()
                 if item["kind"] == "uniform"),
        )
        transition_data = []
        mean_f = Fraction(0)
        mean_g = Fraction(0)
        for transition in transitions:
            support = transition["support"]
            read_key = bell.read_class(
                mask, vertex_count, support, old_edges, old_cycle,
                old_automorphisms,
            )[0]
            f_value = f_lookup[read_key]
            g_value = g_lookup[read_key]
            probability = probabilities[support]
            mean_f += probability * f_value
            mean_g += probability * g_value
            transition_data.append((transition, read_key, f_value, g_value))
        normalization = (mean_f, mean_g)
        other = parent_normalizations.get(parent_joint)
        if other is not None and other != normalization:
            normalization_conflicts.append({
                "stage": vertex_count,
                "first": tuple(map(str, other)),
                "second": tuple(map(str, normalization)),
            })
        parent_normalizations.setdefault(parent_joint, normalization)
        for transition, read_key, f_value, g_value in transition_data:
            child_joint = marked_to_joint[transition["child"]]
            first_log_increment = f_value - mean_f
            second_log_increment = (
                g_value - f_value * f_value / 2
                - mean_g + mean_f * mean_f / 2
            )
            edges.append({
                "stage": vertex_count,
                "parent": parent_joint,
                "child": child_joint,
                "support": transition["support"],
                "read_class": read_key,
                "q": (Fraction(1), f_value, g_value),
                "z": (Fraction(1), mean_f, mean_g),
                "log1": first_log_increment,
                "log2": second_log_increment,
            })
    return {
        "parent": parent,
        "joint_representatives": joint_representatives,
        "stage_states": stage_states,
        "edges": edges,
        "normalization_conflicts": normalization_conflicts,
    }


def integrate(graph):
    potentials = {}
    component_roots = []
    collisions = 0
    conflict_counts = Counter()
    samples = []
    edges_by_stage = defaultdict(list)
    for edge in graph["edges"]:
        edges_by_stage[edge["stage"]].append(edge)

    roots = tuple(sorted(graph["stage_states"][bell.OLD_COUNT], key=repr))
    for root in roots:
        potentials[root] = {
            "log1": Fraction(0),
            "log2": Fraction(0),
            "num": (Fraction(1),),
            "den": (Fraction(1),),
        }
        component_roots.append(root)

    for stage in range(bell.OLD_COUNT, HORIZON + 1):
        for edge in edges_by_stage[stage]:
            parent_value = potentials.get(edge["parent"])
            if parent_value is None:
                conflict_counts["unreached_parent"] += 1
                continue
            candidate = {
                "log1": parent_value["log1"] + edge["log1"],
                "log2": parent_value["log2"] + edge["log2"],
                "num": poly_multiply(parent_value["num"], edge["q"]),
                "den": poly_multiply(parent_value["den"], edge["z"]),
            }
            existing = potentials.get(edge["child"])
            if existing is None:
                potentials[edge["child"]] = candidate
                continue
            collisions += 1
            failures = []
            if existing["log1"] != candidate["log1"]:
                failures.append("log_order_1")
            if existing["log2"] != candidate["log2"]:
                failures.append("log_order_2")
            if not rational_equal(
                existing["num"], existing["den"],
                candidate["num"], candidate["den"],
            ):
                failures.append("full_rational")
            for failure in failures:
                conflict_counts[failure] += 1
            if failures and len(samples) < 10:
                samples.append({
                    "stage": stage,
                    "support": edge["support"],
                    "failures": failures,
                    "existing_log1": str(existing["log1"]),
                    "candidate_log1": str(candidate["log1"]),
                    "existing_log2": str(existing["log2"]),
                    "candidate_log2": str(candidate["log2"]),
                })
    return potentials, {
        "root_count": len(roots),
        "assigned_state_count": len(potentials),
        "incoming_path_collision_count": collisions,
        "conflict_counts": dict(conflict_counts),
        "sample_conflicts": samples,
        "exact_coboundary_exists": not conflict_counts,
    }


def symmetric_state_features(mask, vertex_count, completions):
    c, d = completions
    raw = harmonic.state_features(mask, vertex_count, c, d)
    c_only = raw["c_only"]
    d_only = raw["d_only"]
    base = {
        "constant": Fraction(1),
        "stage": raw["stage"],
        "one_only": c_only + d_only,
        "one_only_imbalance_square": (c_only - d_only) ** 2,
        "both": raw["both"],
        "neither": raw["neither"],
        "new_relations": raw["new_relations"],
        "new_links": raw["new_links"],
        "mixed_links": raw["mixed_links"],
        "new_maxima": raw["new_maxima"],
        "total_relations": raw["total_relations"],
        "total_links": raw["total_links"],
        "total_maxima": raw["total_maxima"],
        "total_minima": raw["total_minima"],
        "interval_1": raw["interval_1"],
        "interval_2": raw["interval_2"],
    }
    return {key: Fraction(value) for key, value in base.items()}


def feature_models(state_vectors):
    archive_names = (
        "constant", "stage", "one_only", "one_only_imbalance_square",
        "both", "neither",
    )
    causal_names = tuple(next(iter(state_vectors.values())).keys())
    population_names = ("stage", "one_only", "both", "neither")
    result = {}
    for label, names in (
        ("archive_linear", archive_names),
        ("causal_linear", causal_names),
    ):
        result[label] = {
            state: {name: vector[name] for name in names if vector[name]}
            for state, vector in state_vectors.items()
        }
    quadratic = {}
    for state, vector in state_vectors.items():
        row = dict(result["causal_linear"][state])
        for left_index, left in enumerate(population_names):
            for right in population_names[left_index:]:
                value = vector[left] * vector[right]
                if value:
                    row[f"{left}*{right}"] = value
        quadratic[state] = row
    result["causal_plus_population_quadratic"] = quadratic
    return result


def fit_potentials(graph, potentials):
    completions = tuple(graph["parent"]["cycle_completers"])
    state_vectors = {
        state: symmetric_state_features(mask, vertex_count, completions)
        for state, (mask, vertex_count) in graph[
            "joint_representatives"
        ].items() if state in potentials
    }
    models = feature_models(state_vectors)
    results = []
    for model_name, vectors in models.items():
        names = tuple(sorted({
            name for vector in vectors.values() for name in vector
        }))
        row = {"model": model_name, "parameter_count": len(names)}
        for target_name in ("log1", "log2"):
            equations = tuple(
                (vectors[state], potentials[state][target_name])
                for state in vectors
            )
            parameters, audit = feature_solver.solve_parameters(
                equations, names
            )
            row[target_name] = {
                "audit": audit,
                "nonzero_parameters": None if parameters is None else {
                    name: str(value)
                    for name, value in parameters.items() if value
                },
            }
        results.append(row)
    return results


def main():
    with SOLUTION_CACHE.open("rb") as handle:
        solution = pickle.load(handle)
    cached = build_or_load_graph()
    graph = joint_graph(cached, solution["f_lookup"], solution["g_lookup"])
    print(
        "joint graph", len(graph["joint_representatives"]), "states",
        len(graph["edges"]), "edges", flush=True,
    )
    potentials, integration = integrate(graph)
    print("integration", integration, flush=True)
    fits = fit_potentials(graph, potentials) if integration[
        "exact_coboundary_exists"
    ] else []
    print("potential fits", fits, flush=True)

    stage_counts = {
        str(stage): len(states)
        for stage, states in sorted(graph["stage_states"].items())
    }
    value_audit = {
        "distinct_log1_values": len({
            value["log1"] for value in potentials.values()
        }),
        "distinct_log2_values": len({
            value["log2"] for value in potentials.values()
        }),
        "nonzero_log1_state_count": sum(
            bool(value["log1"]) for value in potentials.values()
        ),
        "nonzero_log2_state_count": sum(
            bool(value["log2"]) for value in potentials.values()
        ),
        "maximum_numerator_degree": max(
            (len(value["num"]) - 1 for value in potentials.values()),
            default=0,
        ),
        "maximum_denominator_degree": max(
            (len(value["den"]) - 1 for value in potentials.values()),
            default=0,
        ),
    }
    compact_log2 = next((
        row["model"] for row in fits
        if row["log2"]["audit"].get("consistent")
    ), None)
    output = {
        "experiment": "normalized H^2 response state-potential reconstruction",
        "transition_definition": (
            "r_e(t)=q_e(t)/Z_parent(t), q_e=1+f_e t+g_e t^2"
        ),
        "joint_state_counts_by_stage": stage_counts,
        "joint_state_count": len(graph["joint_representatives"]),
        "edge_count_before_deduplication": len(graph["edges"]),
        "normalization_conflicts_under_joint_quotient": (
            graph["normalization_conflicts"]
        ),
        "integration_audit": integration,
        "potential_value_audit": value_audit,
        "compact_state_feature_fits": fits,
        "decision": {
            "joint_quotient_normalization_well_defined": not graph[
                "normalization_conflicts"
            ],
            "normalized_transition_is_exact_coboundary": integration[
                "exact_coboundary_exists"
            ],
            "full_rational_path_independence_verified": (
                integration["conflict_counts"].get("full_rational", 0) == 0
            ),
            "compact_log2_state_potential_found": compact_log2 is not None,
            "compact_log2_model": compact_log2,
            "recursive_representation_is_compressive": bool(compact_log2),
        },
        "premortem": {
            "analytical_test_first": "exact graph integration",
            "observable_well_defined": "normalized physical transition ratio",
            "smuggled_assumption": "state-feature families are declared and nested",
            "algorithm_artifact": "all incoming paths are compared exactly",
            "effect_size": "exact rational identities",
            "simplest_alternative": (
                "integrability without compression is reported separately"
            ),
            "falsifier": "any quotient normalization or path conflict",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
