"""Test a bounded CRDT-like dependency frontier for the first-order f sector.

Aggregate reader-current counts leave eight signed-Z6 conflicts.  This follow-
up retains bounded histograms of local operation types and colored dependency
motifs.  Histogram multiplicities are reduced mod 6, so the alphabet has a
fixed codomain even when the read core grows.  The hypothesis is post-hoc and
requires next-horizon validation if it passes.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import json
import math
import pickle
from pathlib import Path

import stage7_intrinsic_formula_search as intrinsic
import stage8_f_durable_memory_gate as durable
import stage8_h2_finite_state_transducer_gate as transducer


HERE = Path(__file__).resolve().parent
FRONTIER_CACHE = HERE / "stage8_reader_frontier_cache.pkl"
DESCRIPTOR_CACHE = HERE / "stage8_reader_current_descriptor_cache.pkl"
OUTPUT = HERE / "stage8_f_crdt_frontier_gate.json"


def relation_value(relation, count, source, target):
    return bool(relation[source * count + target])


def residue_histogram(values, modulus=6):
    counts = Counter(values)
    return tuple(sorted(
        (key, count % modulus)
        for key, count in counts.items() if count % modulus
    ))


def frontier_descriptor(key):
    relation, _cycle, support, boundary = key
    count = math.isqrt(len(relation))
    new = tuple(range(4, count))
    edges = tuple(
        edge for edge in intrinsic.hasse_edges(relation, count)
        if edge[0] in new and edge[1] in new
    )
    reader = {
        vertex: relation_value(relation, count, 2, vertex)
        and relation_value(relation, count, 3, vertex)
        for vertex in new
    }
    incoming = Counter(target for _source, target in edges)
    outgoing = Counter(source for source, _target in edges)

    local_types = []
    old_access_types = []
    for vertex in new:
        old_mask = sum(
            (1 << old)
            for old in range(4)
            if relation_value(relation, count, old, vertex)
        )
        local_types.append((
            int(reader[vertex]),
            incoming[vertex] % 2,
            outgoing[vertex] % 2,
            int(boundary[vertex] > 0),
            boundary[vertex] % 3,
        ))
        old_access_types.append((int(reader[vertex]), old_mask))

    colored_edges = [
        (int(reader[source]), int(reader[target]))
        for source, target in edges
    ]
    adjacency = set(edges)
    colored_paths = []
    for source, middle in edges:
        for other_middle, target in edges:
            if other_middle != middle:
                continue
            colored_paths.append((
                int(reader[source]), int(reader[middle]), int(reader[target])
            ))

    boundary_by_color = (
        sum(boundary[vertex] for vertex in new if not reader[vertex]),
        sum(boundary[vertex] for vertex in new if reader[vertex]),
    )
    return {
        "local_type_histogram": residue_histogram(local_types),
        "old_access_histogram": residue_histogram(old_access_types),
        "colored_edge_histogram": residue_histogram(colored_edges),
        "colored_path2_histogram": residue_histogram(colored_paths),
        "boundary_by_color_zero_mod6": tuple(
            durable.zero_mod6(value) for value in boundary_by_color
        ),
        "new_count_zero_mod6": durable.zero_mod6(len(new)),
        "old_support_mask": support & 0b1111,
        "full_support": support == (1 << count) - 1,
    }


def load_frontiers(keys):
    if FRONTIER_CACHE.exists():
        with FRONTIER_CACHE.open("rb") as handle:
            result = pickle.load(handle)
        if keys <= result.keys():
            return result
    result = {}
    for number, key in enumerate(keys, 1):
        if number % 2000 == 0:
            print("frontiers", number, "/", len(keys), flush=True)
        result[key] = frontier_descriptor(key)
    with FRONTIER_CACHE.open("wb") as handle:
        pickle.dump(result, handle, protocol=pickle.HIGHEST_PROTOCOL)
    return result


def input_symbols(parent_labels, formula_f, frontier, read_class):
    formula_sector = durable.signed_z6(formula_f)
    l1 = parent_labels["log_pair"][0]
    logpair = parent_labels["log_pair"]
    vertex_frontier = (
        frontier["local_type_histogram"],
        frontier["old_access_histogram"],
    )
    dependency_frontier = (
        frontier["colored_edge_histogram"],
        frontier["colored_path2_histogram"],
        frontier["boundary_by_color_zero_mod6"],
    )
    support_frontier = (
        frontier["new_count_zero_mod6"],
        frontier["old_support_mask"],
        frontier["full_support"],
    )
    return {
        "formula_local_types": (
            formula_sector, frontier["local_type_histogram"],
        ),
        "formula_old_access": (
            formula_sector, frontier["old_access_histogram"],
        ),
        "formula_l1_local_types": (
            l1, formula_sector, frontier["local_type_histogram"],
        ),
        "l1_local_types": (l1, frontier["local_type_histogram"]),
        "logpair_local_types": (
            logpair, frontier["local_type_histogram"],
        ),
        "formula_l1_old_access": (
            l1, formula_sector, frontier["old_access_histogram"],
        ),
        "local_types_only": (frontier["local_type_histogram"],),
        "old_access_only": (frontier["old_access_histogram"],),
        "formula_frontier": (formula_sector, vertex_frontier),
        "formula_l1_frontier": (l1, formula_sector, vertex_frontier),
        "formula_logpair_frontier": (
            logpair, formula_sector, vertex_frontier,
        ),
        "formula_frontier_dependencies": (
            formula_sector, vertex_frontier, dependency_frontier,
        ),
        "formula_l1_frontier_dependencies": (
            l1, formula_sector, vertex_frontier, dependency_frontier,
        ),
        "formula_logpair_frontier_dependencies": (
            logpair, formula_sector, vertex_frontier, dependency_frontier,
        ),
        "formula_frontier_full": (
            formula_sector, vertex_frontier, dependency_frontier,
            support_frontier,
        ),
        "formula_l1_frontier_full": (
            l1, formula_sector, vertex_frontier, dependency_frontier,
            support_frontier,
        ),
        "formula_logpair_frontier_full": (
            logpair, formula_sector, vertex_frontier, dependency_frontier,
            support_frontier,
        ),
        "exact_read_class_control": repr(read_class),
    }


def audit(records, input_kind, output_kind):
    table = defaultdict(set)
    edge_counts = Counter()
    for record in records:
        key = record["inputs"][input_kind]
        table[key].add(record["outputs"][output_kind])
        edge_counts[key] += 1
    conflicts = {key: values for key, values in table.items() if len(values) > 1}
    return {
        "input_kind": input_kind,
        "output_kind": output_kind,
        "input_alphabet_size": len(table),
        "conflicting_key_count": len(conflicts),
        "conflicting_edge_count": sum(edge_counts[key] for key in conflicts),
        "deterministic": not conflicts,
        "sample_conflicts": tuple({
            "input": repr(key)[:1000],
            "outputs": tuple(repr(value) for value in values),
        } for key, values in list(conflicts.items())[:8]),
    }


def main():
    data = transducer.load_joint_data()
    graph = data["graph"]
    potentials = data["potentials"]
    read_classes = {edge["read_class"] for edge in graph["edges"]}
    frontiers = load_frontiers(read_classes)
    with DESCRIPTOR_CACHE.open("rb") as handle:
        reader_descriptors = pickle.load(handle)

    records = []
    seen = set()
    for edge in graph["edges"]:
        edge_key = (
            edge["parent"], edge["child"], edge["read_class"],
            edge["q"], edge["z"],
        )
        if edge_key in seen:
            continue
        seen.add(edge_key)
        read_class = edge["read_class"]
        parent_labels = transducer.state_labels(potentials[edge["parent"]])
        child_labels = transducer.state_labels(potentials[edge["child"]])
        records.append({
            "inputs": input_symbols(
                parent_labels,
                reader_descriptors[read_class]["formula_f"],
                frontiers[read_class], read_class,
            ),
            "outputs": {
                "parity": int(Fraction(edge["q"][1]) % 2),
                "signed_z6": durable.signed_z6(edge["q"][1]),
                "exact_f": durable.fraction_key(edge["q"][1]),
                "exact_f_and_child_l1": (
                    durable.fraction_key(edge["q"][1]),
                    child_labels["log_pair"][0],
                ),
            },
        })
    print("records", len(records), "classes", len(read_classes), flush=True)
    audits = []
    for input_kind in records[0]["inputs"]:
        for output_kind in records[0]["outputs"]:
            row = audit(records, input_kind, output_kind)
            audits.append(row)
            print(
                input_kind, output_kind, row["conflicting_key_count"],
                flush=True,
            )

    noncontrol = tuple(
        name for name in records[0]["inputs"]
        if name != "exact_read_class_control"
    )
    output = {
        "experiment": "bounded CRDT-like dependency frontier for f",
        "deduplicated_edge_record_count": len(records),
        "intrinsic_read_class_count": len(read_classes),
        "determinism_audits": audits,
        "decision": {
            "frontier_predicts_parity": any(
                row["input_kind"] in noncontrol
                and row["output_kind"] == "parity" and row["deterministic"]
                for row in audits
            ),
            "frontier_predicts_signed_z6": any(
                row["input_kind"] in noncontrol
                and row["output_kind"] == "signed_z6" and row["deterministic"]
                for row in audits
            ),
            "frontier_predicts_exact_f": any(
                row["input_kind"] in noncontrol
                and row["output_kind"] == "exact_f" and row["deterministic"]
                for row in audits
            ),
            "frontier_closes_exact_l1_update": any(
                row["input_kind"] in noncontrol
                and row["output_kind"] == "exact_f_and_child_l1"
                and row["deterministic"]
                for row in audits
            ),
        },
        "interpretive_status": (
            "Post-hoc dependency-frontier hypothesis motivated by the eight "
            "aggregate-incidence conflicts."
        ),
        "scope_note": (
            "Every histogram category and multiplicity residue has a fixed "
            "finite codomain. A pass is finite-horizon evidence only."
        ),
        "premortem": {
            "analytical_test_first": "exact collision census",
            "observable_well_defined": "canonical colored read-core motifs",
            "smuggled_assumption": "post-hoc frontier explicitly labeled",
            "algorithm_artifact": "no birth index or global stage",
            "effect_size": "exact conflict counts",
            "simplest_alternative": "exact read-class control",
            "falsifier": "one repeated frontier key with different f",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
