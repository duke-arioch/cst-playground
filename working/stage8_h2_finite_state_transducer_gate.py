"""Test finite-state compression of the exact H^2 state potential.

The non-tautological question is whether the current potential level plus a
small intrinsic read symbol predicts both g and the next potential level.  The
response coefficient g itself is excluded from candidate inputs and included
only in a control alphabet.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import json
import math
import pickle
from pathlib import Path

import stage7_intrinsic_formula_search as read_features
import stage8_h2_state_potential_gate as potential_gate


HERE = Path(__file__).resolve().parent
SOLUTION_CACHE = HERE / "stage8_h2_order3_solution_cache.pkl"
JOINT_CACHE = HERE / "stage8_h2_joint_potential_cache.pkl"
OUTPUT = HERE / "stage8_h2_finite_state_transducer_gate.json"


def fraction_key(value):
    return value.numerator, value.denominator


def load_joint_data():
    if JOINT_CACHE.exists():
        print("loading joint potential cache", flush=True)
        with JOINT_CACHE.open("rb") as handle:
            return pickle.load(handle)
    with SOLUTION_CACHE.open("rb") as handle:
        solution = pickle.load(handle)
    cached = potential_gate.build_or_load_graph()
    graph = potential_gate.joint_graph(
        cached, solution["f_lookup"], solution["g_lookup"]
    )
    potentials, integration = potential_gate.integrate(graph)
    if not integration["exact_coboundary_exists"]:
        raise AssertionError("cannot build transducer from nonintegrable data")
    result = {
        "graph": graph,
        "potentials": potentials,
        "integration": integration,
    }
    with JOINT_CACHE.open("wb") as handle:
        pickle.dump(result, handle, protocol=pickle.HIGHEST_PROTOCOL)
    return result


def read_summary(key):
    relation, _cycle, support, boundary = key
    count = math.isqrt(len(relation))
    edges = read_features.hasse_edges(relation, count)
    new = tuple(range(4, count))
    new_edges = tuple(
        (source, target) for source, target in edges
        if source in new and target in new
    )
    new_in = {
        vertex: sum(target == vertex for _source, target in new_edges)
        for vertex in new
    }
    new_out = {
        vertex: sum(source == vertex for source, _target in new_edges)
        for vertex in new
    }
    joint_readers = tuple(
        vertex for vertex in new
        if relation[2 * count + vertex] and relation[3 * count + vertex]
    )
    old_past_profiles = tuple(sorted(
        tuple(
            old for old in range(4)
            if relation[old * count + vertex]
        )
        for vertex in new
    ))
    return {
        "count": count,
        "support_size": support.bit_count(),
        "full_support": support == (1 << count) - 1,
        "boundary_total": sum(boundary),
        "boundary_multiset": tuple(sorted(boundary)),
        "new_boundary_multiset": tuple(sorted(boundary[4:])),
        "relation_count": sum(relation),
        "hasse_count": len(edges),
        "new_relation_count": sum(
            relation[source * count + target]
            for source in new for target in new
        ),
        "new_hasse_count": len(new_edges),
        "joint_reader_count": len(joint_readers),
        "new_in_multiset": tuple(sorted(new_in.values())),
        "new_out_multiset": tuple(sorted(new_out.values())),
        "old_past_profiles": old_past_profiles,
    }


def input_symbols(edge, summary):
    f_value = edge["q"][1]
    g_value = edge["q"][2]
    f_key = fraction_key(f_value)
    return {
        "f_only": (f_key,),
        "f_core": (
            f_key, summary["count"], summary["support_size"],
            summary["full_support"],
        ),
        "f_minimal_counts": (
            f_key, summary["count"], summary["new_hasse_count"],
            summary["joint_reader_count"],
        ),
        "f_incidence_counts": (
            f_key, summary["count"], summary["support_size"],
            summary["full_support"], summary["boundary_total"],
            summary["relation_count"], summary["hasse_count"],
            summary["new_relation_count"], summary["new_hasse_count"],
            summary["joint_reader_count"],
        ),
        "f_local_multisets": (
            f_key, summary["count"], summary["support_size"],
            summary["full_support"], summary["boundary_total"],
            summary["boundary_multiset"], summary["new_boundary_multiset"],
            summary["new_in_multiset"], summary["new_out_multiset"],
            summary["old_past_profiles"],
        ),
        "exact_read_class": repr(edge["read_class"]),
        "response_pair_control": (f_key, fraction_key(g_value)),
    }


def state_labels(potential):
    return {
        "log2_only": fraction_key(potential["log2"]),
        "log_pair": (
            fraction_key(potential["log1"]),
            fraction_key(potential["log2"]),
        ),
    }


def determinism_audit(records, state_kind, input_kind):
    table = defaultdict(set)
    edge_counts = Counter()
    input_values = set()
    states = set()
    parent_states = set()
    child_states = set()
    for record in records:
        state = record["parent_states"][state_kind]
        child = record["child_states"][state_kind]
        symbol = record["inputs"][input_kind]
        output = fraction_key(record["g"])
        table[(state, symbol)].add((output, child))
        edge_counts[(state, symbol)] += 1
        input_values.add(symbol)
        parent_states.add(state)
        child_states.add(child)
        states.update((state, child))
    conflicts = {
        key: values for key, values in table.items() if len(values) > 1
    }
    conflicting_edges = sum(edge_counts[key] for key in conflicts)
    samples = []
    for (state, symbol), values in list(conflicts.items())[:5]:
        samples.append({
            "state": repr(state),
            "symbol": repr(symbol)[:500],
            "distinct_outputs": len(values),
            "outputs": tuple(repr(value) for value in list(values)[:5]),
        })
    deterministic_table = {
        key: next(iter(values)) for key, values in table.items()
        if len(values) == 1
    }
    action_signatures = defaultdict(list)
    by_input = defaultdict(dict)
    for (state, symbol), value in deterministic_table.items():
        by_input[symbol][state] = value
    for symbol, action in by_input.items():
        signature = tuple(sorted(
            ((repr(state), repr(value)) for state, value in action.items())
        ))
        action_signatures[signature].append(symbol)
    return {
        "state_kind": state_kind,
        "input_kind": input_kind,
        "state_count": len(states),
        "observed_parent_state_count": len(parent_states),
        "observed_child_state_count": len(child_states),
        "terminal_child_only_state_count": len(child_states - parent_states),
        "raw_input_alphabet_size": len(input_values),
        "observed_table_entry_count": len(table),
        "conflicting_key_count": len(conflicts),
        "conflicting_edge_count": conflicting_edges,
        "deterministic": not conflicts,
        "sample_conflicts": samples,
        "observed_action_equivalence_class_count": len(action_signatures),
    }, deterministic_table, input_values, states


def minimize_states(table, input_values, states):
    """Minimize a deterministic partial Mealy machine on observed transitions."""
    blocks = {state: 0 for state in states}
    iterations = 0
    while True:
        signatures = {}
        new_blocks = {}
        for state in states:
            transitions = []
            for symbol in input_values:
                value = table.get((state, symbol))
                if value is None:
                    continue
                output, child = value
                transitions.append((repr(symbol), output, blocks[child]))
            signature = tuple(sorted(transitions, key=repr))
            if signature not in signatures:
                signatures[signature] = len(signatures)
            new_blocks[state] = signatures[signature]
        iterations += 1
        if all(new_blocks[state] == blocks[state] for state in states):
            break
        blocks = new_blocks
    block_sizes = Counter(blocks.values())
    return {
        "original_state_count": len(states),
        "minimized_state_count": len(block_sizes),
        "partition_refinement_iterations": iterations,
        "block_size_histogram": dict(Counter(block_sizes.values())),
    }


def main():
    data = load_joint_data()
    graph = data["graph"]
    potentials = data["potentials"]
    summaries = {}
    records = []
    seen_edges = set()
    for edge in graph["edges"]:
        edge_key = (
            edge["parent"], edge["child"], edge["read_class"],
            edge["q"], edge["z"],
        )
        if edge_key in seen_edges:
            continue
        seen_edges.add(edge_key)
        read_key = edge["read_class"]
        if read_key not in summaries:
            summaries[read_key] = read_summary(read_key)
        records.append({
            "parent_states": state_labels(potentials[edge["parent"]]),
            "child_states": state_labels(potentials[edge["child"]]),
            "g": edge["q"][2],
            "inputs": input_symbols(edge, summaries[read_key]),
        })
    print(
        "transducer records", len(records), "read classes", len(summaries),
        flush=True,
    )

    audits = []
    successful = []
    tables = {}
    for state_kind in ("log2_only", "log_pair"):
        for input_kind in (
            "f_only", "f_core", "f_minimal_counts", "f_incidence_counts",
            "f_local_multisets", "exact_read_class",
            "response_pair_control",
        ):
            audit, table, inputs, states = determinism_audit(
                records, state_kind, input_kind
            )
            audits.append(audit)
            print("audit", audit, flush=True)
            if audit["deterministic"]:
                minimization = minimize_states(table, inputs, states)
                audit["state_minimization"] = minimization
                successful.append((state_kind, input_kind))
                tables[(state_kind, input_kind)] = (
                    table, inputs, states
                )

    noncontrol = [
        pair for pair in successful
        if pair[1] not in ("exact_read_class", "response_pair_control")
    ]
    audit_lookup = {
        (audit["state_kind"], audit["input_kind"]): audit
        for audit in audits
    }
    selected = min(
        noncontrol,
        key=lambda pair: (
            audit_lookup[pair]["raw_input_alphabet_size"],
            audit_lookup[pair]["state_minimization"]["minimized_state_count"],
        ),
    ) if noncontrol else (successful[0] if successful else None)
    combined_levels = len({
        record["parent_states"]["log_pair"] for record in records
    } | {
        record["child_states"]["log_pair"] for record in records
    })
    output = {
        "experiment": "finite-state transducer compression of exact H^2 potential",
        "deduplicated_edge_record_count": len(records),
        "exact_read_class_count": len(summaries),
        "combined_potential_level_count": combined_levels,
        "nested_determinism_audits": audits,
        "successful_state_input_pairs": successful,
        "selected_smallest_noncontrol_or_control": selected,
        "decision": {
            "some_noncontrol_compact_input_is_deterministic": bool(noncontrol),
            "four_scalar_input_is_deterministic": any(
                input_kind == "f_minimal_counts"
                for _state_kind, input_kind in successful
            ),
            "exact_read_class_control_is_deterministic": any(
                input_kind == "exact_read_class"
                for _state_kind, input_kind in successful
            ),
            "response_pair_control_is_deterministic": any(
                input_kind == "response_pair_control"
                for _state_kind, input_kind in successful
            ),
            "finite_state_compression_route_passes": bool(noncontrol),
        },
        "minimal_count_input_definition": (
            "(f, stage size, new-new Hasse-edge count, joint-reader count)"
        ),
        "scope_note": (
            "The automata are minimized on the observed finite-horizon partial "
            "transition table. Missing transitions are not extrapolated; in "
            "particular, child-only stage-9 levels merge behaviorally because "
            "their outgoing transitions have not yet been constructed."
        ),
        "premortem": {
            "analytical_test_first": "exact determinism and partition refinement",
            "observable_well_defined": "canonical potential levels and intrinsic reads",
            "smuggled_assumption": "nested input alphabets are declared model choices",
            "algorithm_artifact": "duplicate marked edges are removed before testing",
            "effect_size": "exact conflict counts",
            "simplest_alternative": "g-containing input is control only",
            "falsifier": "same state and compact input producing different g/next state",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
