"""Compose the first- and second-order bounded frontier machines.

Test whether current durable memory (L1,L2) plus a bounded projection of the
local operation histogram predicts the complete exact update

    (f, g, next L1, next L2).

All nonempty subsets of the five local category fields and multiplicity moduli
2, 3, and 6 are audited exactly.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations
import json
import pickle
from pathlib import Path

import stage8_f_durable_memory_gate as durable
import stage8_f_frontier_field_ablation as ablation
import stage8_h2_finite_state_transducer_gate as transducer


HERE = Path(__file__).resolve().parent
FRONTIER_CACHE = HERE / "stage8_reader_frontier_cache.pkl"
OUTPUT = HERE / "stage8_fg_composite_frontier_gate.json"


def audit(records, indices, modulus, output_kind):
    table = defaultdict(set)
    edge_counts = Counter()
    for record in records:
        histogram = ablation.project_histogram(
            record["histogram"], indices, modulus
        )
        key = record["memory"], histogram
        output = record["outputs"][output_kind]
        table[key].add(output)
        edge_counts[key] += 1
    conflicts = {key: values for key, values in table.items() if len(values) > 1}
    return {
        "input_alphabet_size": len(table),
        "conflicting_key_count": len(conflicts),
        "conflicting_edge_count": sum(edge_counts[key] for key in conflicts),
        "deterministic": not conflicts,
        "sample_conflicts": tuple({
            "input": repr(key)[:1000],
            "outputs": tuple(repr(value) for value in values),
        } for key, values in list(conflicts.items())[:5]),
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
        )["log_pair"]
        child = transducer.state_labels(
            data["potentials"][edge["child"]]
        )["log_pair"]
        f_value = durable.fraction_key(edge["q"][1])
        g_value = durable.fraction_key(edge["q"][2])
        records.append({
            "memory": parent,
            "histogram": frontiers[edge["read_class"]]["local_type_histogram"],
            "outputs": {
                "fg": (f_value, g_value),
                "next_memory": child,
                "complete_update": (f_value, g_value, child),
            },
        })

    audits = []
    for field_count in range(1, len(ablation.FIELD_NAMES) + 1):
        for indices in combinations(range(len(ablation.FIELD_NAMES)), field_count):
            fields = tuple(ablation.FIELD_NAMES[index] for index in indices)
            for modulus in (2, 3, 6):
                for output_kind in ("fg", "next_memory", "complete_update"):
                    row = {
                        "fields": fields,
                        "field_count": field_count,
                        "histogram_multiplicity_modulus": modulus,
                        "output_kind": output_kind,
                        **audit(records, indices, modulus, output_kind),
                    }
                    audits.append(row)

    complete_passes = [
        row for row in audits
        if row["output_kind"] == "complete_update" and row["deterministic"]
    ]
    minimum_fields = min(
        (row["field_count"] for row in complete_passes), default=None
    )
    minimal = [
        row for row in complete_passes
        if row["field_count"] == minimum_fields
    ]
    minimal.sort(key=lambda row: (
        row["input_alphabet_size"],
        row["histogram_multiplicity_modulus"], row["fields"],
    ))
    output = {
        "experiment": "composed bounded first/second-order frontier dynamics",
        "deduplicated_edge_record_count": len(records),
        "durable_memory": "(L1,L2)",
        "tested_model_count": len(audits),
        "minimum_fields_for_complete_update": minimum_fields,
        "minimal_complete_update_models": minimal,
        "all_audits": audits,
        "decision": {
            "bounded_frontier_predicts_complete_fg_memory_update": bool(
                complete_passes
            ),
            "proper_field_subset_suffices": (
                minimum_fields is not None
                and minimum_fields < len(ablation.FIELD_NAMES)
            ),
            "modulus_2_suffices": any(
                row["histogram_multiplicity_modulus"] == 2
                for row in complete_passes
            ),
            "modulus_3_suffices": any(
                row["histogram_multiplicity_modulus"] == 3
                for row in complete_passes
            ),
            "modulus_6_suffices": any(
                row["histogram_multiplicity_modulus"] == 6
                for row in complete_passes
            ),
        },
        "scope_note": (
            "This is an exact finite-horizon transducer factorization through "
            "parent stage 8. The local histogram is recomputed from each read "
            "core; it is not claimed to be an additive persistent state."
        ),
        "premortem": {
            "analytical_test_first": "exact determinism and field ablation",
            "observable_well_defined": "canonical memory and local histogram",
            "smuggled_assumption": "none beyond declared finite vocabulary",
            "algorithm_artifact": "no global stage or birth index",
            "effect_size": "exact conflicts",
            "simplest_alternative": "first/second-order outputs audited separately",
            "falsifier": "same memory/histogram with different complete update",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
