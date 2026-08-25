"""Post-hoc signed-Z6 follow-up to the stationary alphabet screen.

The preregistered screen's closest failure aliased f=-1 and f=-4 under signed
Z3; parity separates them.  This motivates the Chinese-remainder combination
Z2 x Z3 ~= Z6.  Because the hypothesis was suggested by the same data, a pass
here is exploratory and requires next-horizon validation.
"""

from __future__ import annotations

import json
from pathlib import Path

import stage8_h2_stationary_alphabet_gate as stationary
import stage8_h2_transducer_feature_ablation as ablation


HERE = Path(__file__).resolve().parent
ABLATION = HERE / "stage8_h2_transducer_feature_ablation.json"
OUTPUT = HERE / "stage8_h2_z6_stationary_followup_gate.json"

COUNT_REDUCERS = ("presence", "cap2", "mod2", "mod3", "zero_mod3")


def add_f_codes(records):
    for _state, reduced, _output in records:
        value = reduced["f"]["exact_control"]
        sign = (value > 0) - (value < 0)
        reduced["f"]["signed_mod6"] = (sign, abs(value) % 6)
        reduced["f"]["mod6"] = value % 6
    return records


def products_for(features, f_reducer):
    products = [(f_reducer,)]
    for name in features[1:]:
        alternatives = (
            ("boolean",) if name == "full_support" else COUNT_REDUCERS
        )
        products = [
            prefix + (value,)
            for prefix in products for value in alternatives
        ]
    return products


def main():
    prior = json.loads(ABLATION.read_text(encoding="utf-8"))
    feature_sets = tuple(
        tuple(row["features"])
        for row in prior["minimum_deterministic_subsets"]
    )
    records = add_f_codes(stationary.prepared_records())
    audits = []
    passes = []
    for features in feature_sets:
        for f_reducer in ("signed_mod6", "mod6"):
            for reducers in products_for(features, f_reducer):
                result = stationary.audit(records, features, reducers)
                row = {
                    "features": features,
                    "reducers": reducers,
                    **result,
                }
                audits.append(row)
                if result["deterministic"]:
                    passes.append(row)
    passes.sort(key=lambda row: (
        row["alphabet_size"], row["observed_table_entry_count"],
        row["features"], row["reducers"],
    ))
    output = {
        "experiment": "post-hoc signed-Z6 stationary alphabet follow-up",
        "deduplicated_edge_record_count": len(records),
        "candidate_encoding_count": len(audits),
        "deterministic_candidate_count": len(passes),
        "best_passes": passes[:50],
        "decision": {
            "signed_z6_candidate_passes": any(
                row["reducers"][0] == "signed_mod6" for row in passes
            ),
            "signless_z6_candidate_passes": any(
                row["reducers"][0] == "mod6" for row in passes
            ),
            "independent_validation_required": bool(passes),
        },
        "interpretive_status": (
            "Exploratory: Z6 was proposed after inspecting the signed-Z3 "
            "collision and is not independently validated on this horizon."
        ),
        "falsifier": (
            "Any repeated stage-9 (memory,signed-Z6 control) key with a "
            "different exact (g,next-memory) output."
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
