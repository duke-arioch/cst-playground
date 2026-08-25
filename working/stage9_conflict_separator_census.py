"""Find bounded intrinsic refinements that separate stage-9 fixed conflicts.

The search is deliberately restricted to finite read-core descriptors already
motivated in the frontier work.  It does not use stage, birth labels, parent
identity, or the exact read-class key as an input.  Passing this census only
removes immutable old-row aliases; it does not establish a new transducer.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
import math
import pickle
from pathlib import Path

import completion_location_two_birth_sewing_gate as sewing
import local_kernel_group_scan as growth

import joint_read_bell_family_no_go as bell
import stage7_intrinsic_formula_search as intrinsic
import stage8_f_crdt_frontier_gate as frontier
import stage8_f_durable_memory_gate as durable
import stage8_f_frontier_field_ablation as ablation
import stage8_h2_finite_state_transducer_gate as transducer
import stage8_h2_state_potential_gate as potential_gate
import stage9_frozen_interface_census as frozen_census
import stage9_frozen_interface_first_order_gate as first_gate
import stage9_frozen_interface_l1_diamond_gate as diamond_gate


HERE = Path(__file__).resolve().parent
OCCURRENCES = HERE / "stage9_frozen_interface_occurrences.pkl"
OUTPUT = HERE / "stage9_conflict_separator_census.json"
CACHE = HERE / "stage9_conflict_separator_cache.pkl"

CANDIDATE_FIELDS = (
    "full_five_field_local_histogram",
    "local_zero_mod6_histogram",
    "old_access_histogram",
    "colored_edge_histogram",
    "colored_path2_histogram",
    "boundary_by_color_zero_mod6",
    "new_count_zero_mod6",
    "new_hasse_count_zero_mod6",
    "old_support_mask",
    "full_support",
)


def class_atoms(key):
    base = frontier.frontier_descriptor(key)
    relation, _cycle, support, boundary = key
    count = math.isqrt(len(relation))
    new = tuple(range(bell.OLD_COUNT, count))
    edges = tuple(
        edge for edge in intrinsic.hasse_edges(relation, count)
        if edge[0] in new and edge[1] in new
    )
    incoming = Counter(target for _source, target in edges)
    outgoing = Counter(source for source, _target in edges)
    local_zero_mod6 = frontier.residue_histogram(tuple(
        (
            int(
                relation[2 * count + vertex]
                and relation[3 * count + vertex]
            ),
            durable.zero_mod6(incoming[vertex]),
            durable.zero_mod6(outgoing[vertex]),
            durable.zero_mod6(boundary[vertex]),
        )
        for vertex in new
    ))
    return {
        "__exact_read_class_control": key,
        "full_five_field_local_histogram": base["local_type_histogram"],
        "local_zero_mod6_histogram": local_zero_mod6,
        "old_access_histogram": base["old_access_histogram"],
        "colored_edge_histogram": base["colored_edge_histogram"],
        "colored_path2_histogram": base["colored_path2_histogram"],
        "boundary_by_color_zero_mod6": base[
            "boundary_by_color_zero_mod6"
        ],
        "new_count_zero_mod6": base["new_count_zero_mod6"],
        "new_hasse_count_zero_mod6": durable.zero_mod6(len(edges)),
        "old_support_mask": base["old_support_mask"],
        "full_support": base["full_support"],
    }


def collect_conflicts(fixed_table, joint):
    diamond_gate._init_worker(fixed_table)
    conflicts = []
    stage = 8
    for parent_number, state in enumerate(
        sorted(joint["graph"]["stage_states"][stage], key=repr)
    ):
        mask, vertex_count = joint["graph"]["joint_representatives"][state]
        memory = transducer.state_labels(
            joint["potentials"][state]
        )["log_pair"]
        ideals = tuple(
            support for support, _maxima
            in sewing.transition_ideals(mask, vertex_count)
        )
        arms = {}
        child_masks = {}
        for support_a in ideals:
            _parent, _support, after = diamond_gate._diamond_arm((
                parent_number, mask, vertex_count, memory, ideals, support_a,
            ))
            arms[support_a] = after
            child_masks[support_a] = growth.child_mask(
                mask, vertex_count, support_a
            )
        for left_index, support_a in enumerate(ideals):
            for support_b in ideals[left_index + 1:]:
                left_key = arms[support_a][support_b]
                right_key = arms[support_b][support_a]
                left_value = first_gate.fixed_value(
                    fixed_table, "l1", left_key
                )
                right_value = first_gate.fixed_value(
                    fixed_table, "l1", right_key
                )
                if (
                    left_value is None or right_value is None
                    or left_value == right_value
                ):
                    continue
                conflicts.append({
                    "parent_number": parent_number,
                    "support_A": support_a,
                    "support_B": support_b,
                    "left": (
                        child_masks[support_a], vertex_count + 1,
                        support_b, left_key,
                    ),
                    "right": (
                        child_masks[support_b], vertex_count + 1,
                        support_a, right_key,
                    ),
                    "left_l1": left_value,
                    "right_l1": right_value,
                })
        if (parent_number + 1) % 500 == 0:
            print(
                "conflict parents", parent_number + 1, "/",
                len(joint["graph"]["stage_states"][stage]),
                "conflicts", len(conflicts), flush=True,
            )
    return tuple(conflicts)


def minimal_key_for_edge(data, frontiers, edge):
    memory = transducer.state_labels(
        data["potentials"][edge["parent"]]
    )["log_pair"]
    histogram = ablation.project_histogram(
        frontiers[edge["read_class"]]["local_type_histogram"],
        frozen_census.MINIMAL_INDICES, frozen_census.MODULUS,
    )
    return memory, histogram


def descriptor_tuple(atoms, fields):
    return tuple(atoms[field] for field in fields)


def main():
    with OCCURRENCES.open("rb") as handle:
        occurrence_data = pickle.load(handle)
    fixed_table = occurrence_data["fixed_table"]
    joint = transducer.load_joint_data()
    cached = potential_gate.build_or_load_graph()

    conflicts = collect_conflicts(fixed_table, joint)
    if len(conflicts) != 233:
        raise AssertionError(
            f"expected 233 fixed conflicts, found {len(conflicts)}"
        )
    conflict_keys = {
        arm[3]
        for conflict in conflicts
        for arm in (conflict["left"], conflict["right"])
    }

    with frontier.FRONTIER_CACHE.open("rb") as handle:
        stage8_frontiers = pickle.load(handle)
    atom_cache = {}
    training = defaultdict(list)
    seen_edges = set()
    for edge in joint["graph"]["edges"]:
        identity = (
            edge["parent"], edge["child"], edge["read_class"],
            edge["q"], edge["z"],
        )
        if identity in seen_edges:
            continue
        seen_edges.add(identity)
        minimal_key = minimal_key_for_edge(joint, stage8_frontiers, edge)
        if minimal_key not in conflict_keys:
            continue
        read_class = edge["read_class"]
        atoms = atom_cache.setdefault(read_class, class_atoms(read_class))
        training[minimal_key].append(atoms)

    old_edges = cached["old_edges"]
    old_cycle = cached["old_cycle"]
    old_automorphisms = cached["old_automorphisms"]
    arm_cache = {}
    for conflict_number, conflict in enumerate(conflicts, 1):
        for side in ("left", "right"):
            mask, vertex_count, support, minimal_key = conflict[side]
            identity = mask, vertex_count, support, minimal_key
            if identity in arm_cache:
                continue
            read_class = bell.read_class(
                mask, vertex_count, support, old_edges, old_cycle,
                old_automorphisms,
            )[0]
            atoms = atom_cache.setdefault(read_class, class_atoms(read_class))
            arm_cache[identity] = atoms
        if conflict_number % 50 == 0:
            print(
                "conflict descriptors", conflict_number, "/", len(conflicts),
                "unique arms", len(arm_cache), flush=True,
            )

    audits = []
    for field_count in range(1, len(CANDIDATE_FIELDS) + 1):
        for fields in combinations(CANDIDATE_FIELDS, field_count):
            training_signatures = {
                key: {
                    descriptor_tuple(atoms, fields) for atoms in rows
                }
                for key, rows in training.items()
            }
            unresolved = 0
            left_still_fixed = 0
            right_still_fixed = 0
            for conflict in conflicts:
                fixed_sides = []
                for side in ("left", "right"):
                    arm = conflict[side]
                    identity = arm[0], arm[1], arm[2], arm[3]
                    signature = descriptor_tuple(arm_cache[identity], fields)
                    fixed_sides.append(
                        signature in training_signatures.get(arm[3], set())
                    )
                left_still_fixed += int(fixed_sides[0])
                right_still_fixed += int(fixed_sides[1])
                unresolved += int(all(fixed_sides))
            audits.append({
                "fields": fields,
                "field_count": field_count,
                "unresolved_fixed_conflict_count": unresolved,
                "left_arm_still_fixed_count": left_still_fixed,
                "right_arm_still_fixed_count": right_still_fixed,
                "separates_all_immutable_conflicts": unresolved == 0,
            })

    passes = [row for row in audits if row["separates_all_immutable_conflicts"]]
    minimum = min((row["field_count"] for row in passes), default=None)
    minimal = [row for row in passes if row["field_count"] == minimum]
    minimal.sort(key=lambda row: (
        row["left_arm_still_fixed_count"] + row["right_arm_still_fixed_count"],
        row["fields"],
    ))
    singletons = [row for row in audits if row["field_count"] == 1]
    minimum_unresolved = min(
        row["unresolved_fixed_conflict_count"] for row in audits
    )
    best_failures = [
        row for row in audits
        if row["unresolved_fixed_conflict_count"] == minimum_unresolved
    ]
    best_failures.sort(key=lambda row: (row["field_count"], row["fields"]))

    exact_fields = ("__exact_read_class_control",)
    exact_training = {
        key: {descriptor_tuple(atoms, exact_fields) for atoms in rows}
        for key, rows in training.items()
    }
    exact_unresolved = 0
    exact_fixed_arms = 0
    for conflict in conflicts:
        fixed_sides = []
        for side in ("left", "right"):
            arm = conflict[side]
            identity = arm[0], arm[1], arm[2], arm[3]
            signature = descriptor_tuple(arm_cache[identity], exact_fields)
            fixed_sides.append(
                signature in exact_training.get(arm[3], set())
            )
        exact_fixed_arms += sum(map(int, fixed_sides))
        exact_unresolved += int(all(fixed_sides))
    exact_control = {
        "unresolved_fixed_conflict_count": exact_unresolved,
        "arm_occurrences_still_fixed_count": exact_fixed_arms,
        "separates_all_immutable_conflicts": exact_unresolved == 0,
    }

    cache_output = {
        "conflicts": conflicts,
        "arm_atoms": arm_cache,
        "training_atoms": dict(training),
    }
    with CACHE.open("wb") as handle:
        pickle.dump(cache_output, handle, protocol=pickle.HIGHEST_PROTOCOL)

    output = {
        "experiment": "bounded separator census for stage-9 fixed conflicts",
        "fixed_conflict_occurrence_count": len(conflicts),
        "distinct_minimal_keys_in_conflicts": len(conflict_keys),
        "unique_conflict_arm_occurrence_count": len(arm_cache),
        "stage8_training_occurrence_count_for_conflict_keys": sum(
            len(rows) for rows in training.values()
        ),
        "candidate_field_count": len(CANDIDATE_FIELDS),
        "tested_nonempty_field_subset_count": len(audits),
        "singleton_audits": singletons,
        "minimum_unresolved_conflicts_in_bounded_family": minimum_unresolved,
        "best_bounded_nonseparators": best_failures[:10],
        "all_bounded_fields_audit": next(
            row for row in audits
            if row["field_count"] == len(CANDIDATE_FIELDS)
        ),
        "exact_read_class_control": exact_control,
        "minimum_separator_field_count": minimum,
        "minimal_separators": minimal,
        "decision": {
            "some_bounded_separator_exists_in_declared_family": bool(passes),
            "single_field_separator_exists": any(
                row["field_count"] == 1 for row in passes
            ),
            "exact_read_class_itself_separates_conflicts": exact_control[
                "separates_all_immutable_conflicts"
            ],
            "full_frozen_sewing_retest_required": bool(passes),
        },
        "scope_note": (
            "A separator only prevents the 233 known conflicts from reusing "
            "incompatible stage-8 rows. It is post-hoc diagnostic evidence, "
            "not a stage-9 transducer pass. The winning vocabulary must be "
            "rerun on all stage-9 locality and diamond equations."
        ),
        "premortem": {
            "analytical_test_first": "exact set separation on known witnesses",
            "observable_well_defined": "canonical intrinsic read-core invariants",
            "smuggled_assumption": "candidate vocabulary is declared and bounded",
            "algorithm_artifact": "no stage, parent id, birth label, or exact class key",
            "effect_size": "exact unresolved-conflict counts",
            "simplest_alternative": "finite-horizon aliasing is the null",
            "falsifier": "one immutable conflict remains fixed on both arms",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(json.dumps(output, indent=2), flush=True)


if __name__ == "__main__":
    main()
