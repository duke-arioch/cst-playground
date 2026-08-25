"""Exhaustively ablate the five fields of the bounded operation histogram."""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations
import json
import pickle
from pathlib import Path

import stage8_f_durable_memory_gate as durable
import stage8_h2_finite_state_transducer_gate as transducer


HERE = Path(__file__).resolve().parent
FRONTIER_CACHE = HERE / "stage8_reader_frontier_cache.pkl"
OUTPUT = HERE / "stage8_f_frontier_field_ablation.json"

FIELD_NAMES = (
    "joint_reader",
    "new_hasse_in_parity",
    "new_hasse_out_parity",
    "boundary_present",
    "boundary_mod3",
)


def project_histogram(histogram, indices, modulus):
    counts = Counter()
    for category, residue in histogram:
        projected = tuple(category[index] for index in indices)
        counts[projected] = (counts[projected] + residue) % modulus
    return tuple(sorted(
        (category, residue)
        for category, residue in counts.items() if residue
    ))


def audit(records, indices, modulus, include_l1, include_child):
    table = defaultdict(set)
    edges = Counter()
    for record in records:
        histogram = project_histogram(record["histogram"], indices, modulus)
        key = (record["l1"], histogram) if include_l1 else histogram
        output = record["exact_f"]
        if include_child:
            output = output, record["child_l1"]
        table[key].add(output)
        edges[key] += 1
    conflicts = {key: values for key, values in table.items() if len(values) > 1}
    return {
        "include_l1_memory": include_l1,
        "include_child_l1_output": include_child,
        "input_alphabet_size": len(table),
        "conflicting_key_count": len(conflicts),
        "conflicting_edge_count": sum(edges[key] for key in conflicts),
        "deterministic": not conflicts,
    }


def main():
    data = transducer.load_joint_data()
    with FRONTIER_CACHE.open("rb") as handle:
        frontiers = pickle.load(handle)
    records = []
    seen = set()
    for edge in data["graph"]["edges"]:
        edge_key = (
            edge["parent"], edge["child"], edge["read_class"],
            edge["q"], edge["z"],
        )
        if edge_key in seen:
            continue
        seen.add(edge_key)
        parent = transducer.state_labels(
            data["potentials"][edge["parent"]]
        )["log_pair"][0]
        child = transducer.state_labels(
            data["potentials"][edge["child"]]
        )["log_pair"][0]
        records.append({
            "histogram": frontiers[edge["read_class"]]["local_type_histogram"],
            "l1": parent,
            "child_l1": child,
            "exact_f": durable.fraction_key(edge["q"][1]),
        })

    rows = []
    for field_count in range(1, len(FIELD_NAMES) + 1):
        for indices in combinations(range(len(FIELD_NAMES)), field_count):
            for modulus in (2, 3, 6):
                for include_l1, include_child in (
                    (False, False), (True, False), (True, True)
                ):
                    row = {
                        "fields": tuple(
                            FIELD_NAMES[index] for index in indices
                        ),
                        "field_count": field_count,
                        "histogram_multiplicity_modulus": modulus,
                        **audit(
                            records, indices, modulus,
                            include_l1, include_child,
                        ),
                    }
                    rows.append(row)
    f_passes = [
        row for row in rows
        if not row["include_l1_memory"]
        and not row["include_child_l1_output"]
        and row["deterministic"]
    ]
    update_passes = [
        row for row in rows
        if row["include_l1_memory"]
        and row["include_child_l1_output"]
        and row["deterministic"]
    ]
    minimum_f = min((row["field_count"] for row in f_passes), default=None)
    minimum_update = min(
        (row["field_count"] for row in update_passes), default=None
    )
    output = {
        "experiment": "bounded operation-histogram field ablation",
        "deduplicated_edge_record_count": len(records),
        "declared_fields": FIELD_NAMES,
        "tested_histogram_multiplicity_moduli": (2, 3, 6),
        "tested_model_count": len(rows),
        "minimum_fields_for_exact_f": minimum_f,
        "minimum_fields_for_exact_f_and_l1_update": minimum_update,
        "minimal_exact_f_models": [
            row for row in f_passes if row["field_count"] == minimum_f
        ],
        "minimal_update_models": [
            row for row in update_passes
            if row["field_count"] == minimum_update
        ],
        "all_audits": rows,
        "decision": {
            "proper_field_subset_predicts_exact_f": (
                minimum_f is not None and minimum_f < len(FIELD_NAMES)
            ),
            "proper_field_subset_closes_l1_update": (
                minimum_update is not None
                and minimum_update < len(FIELD_NAMES)
            ),
            "modulus_2_alone_closes_l1_update": any(
                row["histogram_multiplicity_modulus"] == 2
                for row in update_passes
            ),
            "modulus_3_alone_closes_l1_update": any(
                row["histogram_multiplicity_modulus"] == 3
                for row in update_passes
            ),
            "modulus_6_closes_l1_update": any(
                row["histogram_multiplicity_modulus"] == 6
                for row in update_passes
            ),
        },
        "scope_note": (
            "The category-field subset search is exhaustive. Histogram "
            "multiplicities use the predeclared divisors 2, 3, and 6."
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
