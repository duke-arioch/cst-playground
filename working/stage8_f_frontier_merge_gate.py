"""Test recursive merge/confluence of the bounded operation frontier.

For each two-birth diamond A,B, compare the accumulated histogram payloads

    H(A) + H(B after A)  and  H(B) + H(A after B)

in the finite histogram group.  Also extract the reclassification correction

    C = H(B after A)-H(B) = H(A after B)-H(A)

and test whether C is a deterministic function of the unordered operation pair,
with and without durable L1 memory.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import json
import pickle
from pathlib import Path

import completion_location_two_birth_sewing_gate as sewing
import local_kernel_group_scan as growth

import joint_read_bell_family_no_go as bell
import stage8_h2_finite_state_transducer_gate as transducer


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
FRONTIER_CACHE = HERE / "stage8_reader_frontier_cache.pkl"
OUTPUT = HERE / "stage8_f_frontier_merge_gate.json"

REGISTER_SPECS = {
    "minimal_four_field_mod6": ((0, 1, 2, 4), 6),
    "full_five_field_mod6": ((0, 1, 2, 3, 4), 6),
    "minimal_four_field_mod2": ((0, 1, 2, 4), 2),
    "minimal_four_field_mod3": ((0, 1, 2, 4), 3),
}


def project_histogram(histogram, indices, modulus):
    counts = Counter()
    for category, residue in histogram:
        projected = tuple(category[index] for index in indices)
        counts[projected] = (counts[projected] + residue) % modulus
    return tuple(sorted(
        (category, residue)
        for category, residue in counts.items() if residue
    ))


def combine(left, right, modulus, right_scale=1):
    counts = Counter(dict(left))
    for category, residue in right:
        counts[category] = (
            counts[category] + right_scale * residue
        ) % modulus
    return tuple(sorted(
        (category, residue)
        for category, residue in counts.items() if residue
    ))


def unordered_pair(left, right):
    return tuple(sorted((left, right), key=repr))


def main():
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    with FRONTIER_CACHE.open("rb") as handle:
        frontiers = pickle.load(handle)
    joint_data = transducer.load_joint_data()
    potentials = joint_data["potentials"]

    audits = {
        name: {
            "comparison_count": 0,
            "merge_violation_count": 0,
            "nonzero_symmetric_correction_count": 0,
            "asymmetric_correction_count": 0,
            "correction_histogram": Counter(),
            "correction_by_pair": defaultdict(set),
            "correction_by_l1_pair": defaultdict(set),
            "stage_counts": Counter(),
            "stage_violations": Counter(),
            "samples": [],
        }
        for name in REGISTER_SPECS
    }

    for base_stage in range(bell.OLD_COUNT, 8):
        for parent_number, parent in enumerate(
            problem["ledger"]["parents"][base_stage]
        ):
            mask = parent["parent_mask"]
            ideals = tuple(
                support for support, _maxima
                in sewing.transition_ideals(mask, base_stage)
            )
            parent_classes = {
                support: bell.read_class(
                    mask, base_stage, support,
                    problem["old_edges"], problem["old_cycle"],
                    problem["old_automorphisms"],
                )[0]
                for support in ideals
            }
            after = {}
            for support in ideals:
                child = growth.child_mask(mask, base_stage, support)
                after[support] = {
                    other: bell.read_class(
                        child, base_stage + 1, other,
                        problem["old_edges"], problem["old_cycle"],
                        problem["old_automorphisms"],
                    )[0]
                    for other in ideals
                }
            parent_signature = parent["parent_signature"]
            l1 = transducer.state_labels(
                potentials[parent_signature]
            )["log_pair"][0]

            for left_index, support_a in enumerate(ideals):
                for support_b in ideals[left_index + 1:]:
                    keys = {
                        "a": parent_classes[support_a],
                        "b": parent_classes[support_b],
                        "b_after_a": after[support_a][support_b],
                        "a_after_b": after[support_b][support_a],
                    }
                    for name, (indices, modulus) in REGISTER_SPECS.items():
                        values = {
                            label: project_histogram(
                                frontiers[key]["local_type_histogram"],
                                indices, modulus,
                            )
                            for label, key in keys.items()
                        }
                        left = combine(
                            values["a"], values["b_after_a"], modulus
                        )
                        right = combine(
                            values["b"], values["a_after_b"], modulus
                        )
                        correction_left = combine(
                            values["b_after_a"], values["b"],
                            modulus, right_scale=-1,
                        )
                        correction_right = combine(
                            values["a_after_b"], values["a"],
                            modulus, right_scale=-1,
                        )
                        row = audits[name]
                        row["comparison_count"] += 1
                        row["stage_counts"][base_stage] += 1
                        symmetric = correction_left == correction_right
                        merged = left == right
                        if not merged:
                            row["merge_violation_count"] += 1
                            row["stage_violations"][base_stage] += 1
                        if not symmetric:
                            row["asymmetric_correction_count"] += 1
                        elif correction_left:
                            row["nonzero_symmetric_correction_count"] += 1
                        row["correction_histogram"][repr(correction_left)] += 1
                        pair = unordered_pair(values["a"], values["b"])
                        row["correction_by_pair"][pair].add(correction_left)
                        row["correction_by_l1_pair"][(l1, pair)].add(
                            correction_left
                        )
                        if (not merged or not symmetric) and len(row["samples"]) < 8:
                            row["samples"].append({
                                "base_stage": base_stage,
                                "parent_number": parent_number,
                                "support_a": support_a,
                                "support_b": support_b,
                                "h_a": repr(values["a"]),
                                "h_b": repr(values["b"]),
                                "h_b_after_a": repr(values["b_after_a"]),
                                "h_a_after_b": repr(values["a_after_b"]),
                                "left_sum": repr(left),
                                "right_sum": repr(right),
                                "correction_left": repr(correction_left),
                                "correction_right": repr(correction_right),
                            })

    serialized = []
    for name, row in audits.items():
        pair_conflicts = {
            key: values for key, values in row["correction_by_pair"].items()
            if len(values) > 1
        }
        memory_conflicts = {
            key: values
            for key, values in row["correction_by_l1_pair"].items()
            if len(values) > 1
        }
        serialized.append({
            "register": name,
            "field_indices": REGISTER_SPECS[name][0],
            "multiplicity_modulus": REGISTER_SPECS[name][1],
            "comparison_count": row["comparison_count"],
            "merge_violation_count": row["merge_violation_count"],
            "asymmetric_correction_count": row["asymmetric_correction_count"],
            "nonzero_symmetric_correction_count": (
                row["nonzero_symmetric_correction_count"]
            ),
            "distinct_correction_count": len(row["correction_histogram"]),
            "most_common_corrections": tuple(
                {"correction": value, "count": count}
                for value, count in row["correction_histogram"].most_common(12)
            ),
            "operation_pair_count": len(row["correction_by_pair"]),
            "operation_pair_conflict_count": len(pair_conflicts),
            "l1_operation_pair_count": len(row["correction_by_l1_pair"]),
            "l1_operation_pair_conflict_count": len(memory_conflicts),
            "comparison_counts_by_base_stage": dict(row["stage_counts"]),
            "violation_counts_by_base_stage": dict(row["stage_violations"]),
            "sample_violations": row["samples"],
            "merge_is_path_independent": row["merge_violation_count"] == 0,
            "reclassification_correction_is_symmetric": (
                row["asymmetric_correction_count"] == 0
            ),
            "correction_is_function_of_operation_pair": not pair_conflicts,
            "correction_is_function_of_l1_and_operation_pair": (
                not memory_conflicts
            ),
        })

    minimal = next(
        row for row in serialized
        if row["register"] == "minimal_four_field_mod6"
    )
    output = {
        "experiment": "bounded operation-frontier merge homomorphism",
        "register_audits": serialized,
        "decision": {
            "minimal_mod6_histogram_merges_path_independently": minimal[
                "merge_is_path_independent"
            ],
            "minimal_mod6_reclassification_is_symmetric": minimal[
                "reclassification_correction_is_symmetric"
            ],
            "minimal_mod6_correction_is_pair_local": minimal[
                "correction_is_function_of_operation_pair"
            ],
            "minimal_mod6_correction_is_pair_local_with_l1": minimal[
                "correction_is_function_of_l1_and_operation_pair"
            ],
            "incremental_frontier_model_passes": all((
                minimal["merge_is_path_independent"],
                minimal["reclassification_correction_is_symmetric"],
                minimal["correction_is_function_of_l1_and_operation_pair"],
            )),
        },
        "scope_note": (
            "The gate tests additive histogram payloads on every two-birth "
            "diamond through base stage 7. It does not yet prove an all-depth "
            "merge law or stage-9 persistence."
        ),
        "premortem": {
            "analytical_test_first": "exact finite-group diamond identities",
            "observable_well_defined": "canonical read-class histograms",
            "smuggled_assumption": "additive merge declared as tested ansatz",
            "algorithm_artifact": "both growth orders compared",
            "effect_size": "exact violation and correction counts",
            "simplest_alternative": "context-dependent correction audited",
            "falsifier": "one unequal diamond sum or ambiguous correction",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
