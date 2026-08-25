"""Find minimal incidence-count alphabets for the exact H^2 transducer.

This is a predeclared ablation of the ten scalar entries in the successful
``f_incidence_counts`` symbol.  The response coefficient g is never an input.
Every subset containing f is tested against exact (g, next-state) outputs.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations
import json
from pathlib import Path

import stage8_h2_finite_state_transducer_gate as transducer


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "stage8_h2_transducer_feature_ablation.json"

FEATURE_NAMES = (
    "f",
    "count",
    "support_size",
    "full_support",
    "boundary_total",
    "relation_count",
    "hasse_count",
    "new_relation_count",
    "new_hasse_count",
    "joint_reader_count",
)


def build_records():
    data = transducer.load_joint_data()
    summaries = {}
    records = []
    seen_edges = set()
    for edge in data["graph"]["edges"]:
        edge_key = (
            edge["parent"], edge["child"], edge["read_class"],
            edge["q"], edge["z"],
        )
        if edge_key in seen_edges:
            continue
        seen_edges.add(edge_key)
        read_key = edge["read_class"]
        if read_key not in summaries:
            summaries[read_key] = transducer.read_summary(read_key)
        symbol = transducer.input_symbols(
            edge, summaries[read_key]
        )["f_incidence_counts"]
        records.append((
            transducer.state_labels(
                data["potentials"][edge["parent"]]
            )["log_pair"],
            symbol,
            (
                transducer.fraction_key(edge["q"][2]),
                transducer.state_labels(
                    data["potentials"][edge["child"]]
                )["log_pair"],
            ),
        ))
    return records


def audit_subset(records, indices):
    table = {}
    alphabet = set()
    conflict_edges = 0
    first_conflict = None
    for state, full_symbol, output in records:
        symbol = tuple(full_symbol[index] for index in indices)
        alphabet.add(symbol)
        key = state, symbol
        previous = table.get(key)
        if previous is None:
            table[key] = output
        elif previous != output:
            conflict_edges += 1
            if first_conflict is None:
                first_conflict = {
                    "state": repr(state),
                    "symbol": repr(symbol),
                    "first_output": repr(previous),
                    "second_output": repr(output),
                }
    return {
        "deterministic": conflict_edges == 0,
        "alphabet_size": len(alphabet),
        "observed_table_entry_count": len(table),
        "conflicting_revisit_count": conflict_edges,
        "first_conflict": first_conflict,
    }


def main():
    records = build_records()
    optional = tuple(range(1, len(FEATURE_NAMES)))
    audits = []
    deterministic = []
    for optional_count in range(len(optional) + 1):
        print("testing optional feature count", optional_count, flush=True)
        for chosen in combinations(optional, optional_count):
            indices = (0,) + chosen
            audit = audit_subset(records, indices)
            row = {
                "features": tuple(FEATURE_NAMES[index] for index in indices),
                "feature_count": len(indices),
                **audit,
            }
            audits.append(row)
            if audit["deterministic"]:
                deterministic.append(row)

    minimum_count = min(
        (row["feature_count"] for row in deterministic), default=None
    )
    minimal = [
        row for row in deterministic if row["feature_count"] == minimum_count
    ]
    omission = {}
    full_indices = tuple(range(len(FEATURE_NAMES)))
    for omitted in full_indices:
        indices = tuple(index for index in full_indices if index != omitted)
        omission[FEATURE_NAMES[omitted]] = audit_subset(records, indices)

    output = {
        "experiment": "exact feature ablation of the incidence-count transducer input",
        "deduplicated_edge_record_count": len(records),
        "declared_features": FEATURE_NAMES,
        "tested_subset_count": len(audits),
        "deterministic_subset_count": len(deterministic),
        "minimum_deterministic_feature_count": minimum_count,
        "minimum_deterministic_subsets": minimal,
        "single_feature_omission_audits": omission,
        "deterministic_count_by_feature_count": dict(Counter(
            row["feature_count"] for row in deterministic
        )),
        "all_subset_audits": audits,
        "decision": {
            "proper_subset_passes": any(
                row["feature_count"] < len(FEATURE_NAMES)
                for row in deterministic
            ),
            "small_scalar_alphabet_found": (
                minimum_count is not None and minimum_count <= 6
            ),
        },
        "scope_note": (
            "This is an exhaustive subset search within the ten predeclared "
            "scalar incidence/count reads, not across arbitrary functions of them."
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
