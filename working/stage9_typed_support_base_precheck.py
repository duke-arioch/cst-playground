"""Precheck the six-state qualitative-support base on the marked archive graph."""

from __future__ import annotations

from collections import Counter
import json
from pathlib import Path

import qualitative_support_automaton as qualitative
import stage8_h2_finite_state_transducer_gate as transducer


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "stage9_typed_support_base_precheck.json"


def induced_mask(mask, vertex_count, vertices):
    vertices = tuple(vertices)
    count = len(vertices)
    result = 0
    for source_index, source in enumerate(vertices):
        for target_index, target in enumerate(vertices):
            if (mask >> (source * vertex_count + target)) & 1:
                result |= 1 << (source_index * count + target_index)
    return result


def main():
    joint = transducer.load_joint_data()
    graph = joint["graph"]
    whole_rows = {}
    relative_rows = {}
    for stage in range(4, 10):
        whole = Counter()
        relative = Counter()
        for state in graph["stage_states"][stage]:
            mask, vertex_count = graph["joint_representatives"][state]
            whole[qualitative.structural_type(mask, vertex_count)] += 1
            new_count = vertex_count - 4
            if not new_count:
                relative["T0"] += 1
            else:
                new_mask = induced_mask(
                    mask, vertex_count, range(4, vertex_count)
                )
                relative[
                    qualitative.structural_type(new_mask, new_count)
                ] += 1
        whole_rows[str(stage)] = dict(sorted(whole.items()))
        relative_rows[str(stage)] = dict(sorted(relative.items()))

    whole_types = {
        key for row in whole_rows.values() for key in row
    }
    late_relative_types = {
        key for stage in ("8", "9") for key in relative_rows[stage]
    }
    output = {
        "experiment": "qualitative-support typed-base precheck on marked archive growth",
        "whole_causet_type_counts": whole_rows,
        "post_archive_induced_region_type_counts": relative_rows,
        "decision": {
            "whole_causet_six_type_base_is_nontrivial": len(whole_types) > 1,
            "whole_causet_base_collapses_to_T4": whole_types == {"T4"},
            "proposed_whole_causet_typed_fiber_gate_rejected": (
                whole_types == {"T4"}
            ),
            "post_archive_region_has_all_six_types_by_stage8": (
                late_relative_types == {"T1", "T2", "T3", "T4", "T5", "T6"}
            ),
            "archive_relative_base_requires_new_lumpability_proof": True,
        },
        "scope_note": (
            "The six structural types were proved for unmarked whole causets. "
            "The fixed K2,2 archive forces every marked whole causet into T4. "
            "Deleting the archive exposes a nontrivial diagnostic type, but "
            "that induced-region type discards old-to-new boundary attachment "
            "and has not yet been proved to form a quotient of marked growth."
        ),
        "premortem": {
            "analytical_test_first": "direct type census before fiber construction",
            "observable_well_defined": "whole-causet control; relative type labelled diagnostic",
            "smuggled_assumption": "caught: unmarked theorem cannot be imported unchanged",
            "algorithm_artifact": "canonical marked representatives",
            "effect_size": "exact type populations",
            "simplest_alternative": "fixed archive itself explains T4 collapse",
            "falsifier": "more than one whole-causet type occurs",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
