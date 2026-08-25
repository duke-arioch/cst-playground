"""Autopsy the closest bounded-alphabet conflicts."""

from __future__ import annotations

from collections import defaultdict
import json
from pathlib import Path

import stage8_h2_stationary_alphabet_gate as stationary


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "stage8_h2_stationary_collision_diagnostic.json"

FEATURES = ("f", "count", "relation_count", "joint_reader_count")
REDUCERS = ("signed_mod3", "mod2", "mod2", "zero_mod3")


def main():
    records = stationary.prepared_records()
    groups = defaultdict(list)
    for state, reduced, output in records:
        symbol = tuple(
            reduced[name][reducer]
            for name, reducer in zip(FEATURES, REDUCERS)
        )
        groups[(state, symbol)].append({
            "exact_f": reduced["f"]["exact_control"],
            "exact_core_new_count": reduced["count"]["exact_control"],
            "exact_relation_excess": reduced["relation_count"]["exact_control"],
            "exact_joint_reader_count": reduced["joint_reader_count"]["exact_control"],
            "output": repr(output),
        })
    conflicts = []
    for (state, symbol), rows in groups.items():
        outputs = {row["output"] for row in rows}
        if len(outputs) <= 1:
            continue
        unique_rows = {
            (
                row["exact_f"], row["exact_core_new_count"],
                row["exact_relation_excess"],
                row["exact_joint_reader_count"], row["output"],
            )
            for row in rows
        }
        conflicts.append({
            "state": repr(state),
            "bounded_symbol": repr(symbol),
            "distinct_output_count": len(outputs),
            "exact_rows": tuple({
                "exact_f": row[0],
                "exact_core_new_count": row[1],
                "exact_relation_excess": row[2],
                "exact_joint_reader_count": row[3],
                "output": row[4],
            } for row in sorted(unique_rows, key=repr)),
        })
    output = {
        "experiment": "closest stationary-alphabet collision autopsy",
        "features": FEATURES,
        "reducers": REDUCERS,
        "conflicting_key_count": len(conflicts),
        "conflicts": conflicts,
        "decision": {
            "all_conflicts_involve_multiple_exact_f_values": all(
                len({row["exact_f"] for row in conflict["exact_rows"]}) > 1
                for conflict in conflicts
            ),
            "geometry_alone_differs_within_conflicts": any(
                len({
                    (
                        row["exact_core_new_count"],
                        row["exact_relation_excess"],
                        row["exact_joint_reader_count"],
                    )
                    for row in conflict["exact_rows"]
                }) > 1
                for conflict in conflicts
            ),
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
