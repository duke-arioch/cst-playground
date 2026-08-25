"""Test archive-supported incidence state on the 60 residual stage-9 aliases.

The primary candidates are bounded structural registers that could be updated
at the old archive endpoints or on their causal future.  Global size/count
features are reported only as prohibited controls.  No actual edge-decoration
value is present in these undecorated witnesses, so this is a register-carrier
census, not a decorated-sector dynamics test.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from itertools import combinations
import json
import pickle
from pathlib import Path

import completion_location_harmonic_generator_gate as harmonic
import higher_order_joint_read_pair_census as pair_census
import stage4_to5_cycle_support_orbit_census as causal_census

import stage8_f_crdt_frontier_gate as frontier
import stage8_f_frontier_field_ablation as ablation
import stage8_h2_finite_state_transducer_gate as transducer
import stage8_h2_state_potential_gate as potential_gate
import stage9_conflict_separator_census as separator
import stage9_frozen_interface_census as frozen_census
import stage9_full_potential_memory_separator_gate as full_memory


HERE = Path(__file__).resolve().parent
SEPARATOR_CACHE = HERE / "stage9_conflict_separator_cache.pkl"
OUTPUT = HERE / "stage9_supported_state_separator_census.json"

SUPPORTED_FIELDS = (
    "old_hasse_degree_multiset_z6",
    "completion_hasse_degree_pair_z6",
    "archive_future_profile_z6",
    "old_ancestry_histogram_z6",
    "archive_incident_edge_histogram_z6",
    "archive_component_incidence_dimensions_z6",
    "archive_cycle_excess_z6",
)

PROHIBITED_CONTROLS = (
    "vertex_count_z6",
    "full_hasse_count_z6",
    "full_relation_count_z6",
    "full_incidence_dimensions_exact",
)


def z6(value):
    value = int(value)
    return int(value == 0), value % 6


def rank_mod3(rows, column_count):
    work = [dict(row) for row in rows]
    pivot_row = 0
    for column in range(column_count):
        pivot = next((
            index for index in range(pivot_row, len(work))
            if work[index].get(column, 0) % 3
        ), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        inverse = pow(work[pivot_row][column] % 3, -1, 3)
        work[pivot_row] = {
            key: value * inverse % 3
            for key, value in work[pivot_row].items()
            if value * inverse % 3
        }
        for index, row in enumerate(work):
            if index == pivot_row or not row.get(column, 0):
                continue
            factor = row[column] % 3
            for key, value in work[pivot_row].items():
                updated = (row.get(key, 0) - factor * value) % 3
                if updated:
                    row[key] = updated
                else:
                    row.pop(key, None)
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


def incidence_dimensions(vertices, edges):
    ordered = tuple(sorted(vertices))
    index = {vertex: position for position, vertex in enumerate(ordered)}
    selected_edges = tuple(
        edge for edge in edges if edge[0] in index and edge[1] in index
    )
    rows = [defaultdict(int) for _vertex in ordered]
    for column, (source, target) in enumerate(selected_edges):
        rows[index[source]][column] = 1
        rows[index[target]][column] = 1
    rank = rank_mod3(rows, len(selected_edges))
    return len(ordered), len(selected_edges), rank, len(selected_edges) - rank, len(ordered) - rank


def archive_component(vertex_count, edges):
    adjacency = defaultdict(set)
    for source, target in edges:
        adjacency[source].add(target)
        adjacency[target].add(source)
    seen = set(range(4))
    queue = deque(seen)
    while queue:
        vertex = queue.popleft()
        for neighbor in adjacency[vertex]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return tuple(sorted(seen))


def state_atoms(mask, vertex_count, completions):
    edges = tuple(causal_census.hasse_edges(mask, vertex_count))
    relation_count = sum(
        harmonic.relation(mask, vertex_count, source, target)
        for source in range(vertex_count) for target in range(vertex_count)
    )
    incident = Counter()
    old_degree = Counter()
    for source, target in edges:
        if source < 4:
            old_degree[source] += 1
            incident[("old-new" if target >= 4 else "old-old")] += 1
        if target < 4:
            old_degree[target] += 1
            incident[("new-old" if source >= 4 else "old-old-target")] += 1

    c, d = completions
    future = Counter()
    ancestry = Counter()
    for vertex in range(4, vertex_count):
        above_c = harmonic.relation(mask, vertex_count, c, vertex)
        above_d = harmonic.relation(mask, vertex_count, d, vertex)
        category = (
            "both" if above_c and above_d else
            "c_only" if above_c else "d_only" if above_d else "neither"
        )
        future[category] += 1
        old_past = sum(
            harmonic.relation(mask, vertex_count, old, vertex)
            for old in range(4)
        )
        ancestry[(int(above_c) + int(above_d), old_past)] += 1

    component = archive_component(vertex_count, edges)
    component_dims = incidence_dimensions(component, edges)
    full_dims = incidence_dimensions(range(vertex_count), edges)
    old_cycle_dimension = 1
    archive_cycle_excess = max(component_dims[3] - old_cycle_dimension, 0)
    completion_degrees = tuple(sorted(z6(old_degree[item]) for item in (c, d)))
    c_only, d_only = sorted((future["c_only"], future["d_only"]))
    return {
        "old_hasse_degree_multiset_z6": tuple(sorted(
            z6(old_degree[old]) for old in range(4)
        )),
        "completion_hasse_degree_pair_z6": completion_degrees,
        "archive_future_profile_z6": (
            tuple(sorted((z6(c_only), z6(d_only)))),
            z6(future["both"]), z6(future["neither"]),
        ),
        "old_ancestry_histogram_z6": tuple(sorted(
            (category, count % 6)
            for category, count in ancestry.items() if count % 6
        )),
        "archive_incident_edge_histogram_z6": tuple(sorted(
            (category, count % 6)
            for category, count in incident.items() if count % 6
        )),
        "archive_component_incidence_dimensions_z6": tuple(
            z6(value) for value in component_dims
        ),
        "archive_cycle_excess_z6": z6(archive_cycle_excess),
        "vertex_count_z6": z6(vertex_count),
        "full_hasse_count_z6": z6(len(edges)),
        "full_relation_count_z6": z6(relation_count),
        "full_incidence_dimensions_exact": full_dims,
        "__archive_component_vertices": component,
    }


def descriptor(atoms, fields):
    return tuple(atoms[field] for field in fields)


def minimal_key(data, frontiers, edge):
    memory = transducer.state_labels(
        data["potentials"][edge["parent"]]
    )["log_pair"]
    histogram = ablation.project_histogram(
        frontiers[edge["read_class"]]["local_type_histogram"],
        frozen_census.MINIMAL_INDICES, frozen_census.MODULUS,
    )
    return memory, histogram


def main():
    with SEPARATOR_CACHE.open("rb") as handle:
        cached_conflicts = pickle.load(handle)
    conflicts = cached_conflicts["conflicts"]
    arm_read_atoms = cached_conflicts["arm_atoms"]
    joint = transducer.load_joint_data()
    marked = potential_gate.build_or_load_graph()
    completions = tuple(marked["parent"]["cycle_completers"])
    with frontier.FRONTIER_CACHE.open("rb") as handle:
        stage8_frontiers = pickle.load(handle)

    relevant_keys = {
        arm[3]
        for conflict in conflicts
        for arm in (conflict["left"], conflict["right"])
    }
    training = defaultdict(list)
    seen = set()
    for edge in joint["graph"]["edges"]:
        identity = (
            edge["parent"], edge["child"], edge["read_class"],
            edge["q"], edge["z"],
        )
        if identity in seen:
            continue
        seen.add(identity)
        key = minimal_key(joint, stage8_frontiers, edge)
        if key not in relevant_keys:
            continue
        mask, vertex_count = joint["graph"]["joint_representatives"][
            edge["parent"]
        ]
        training[key].append({
            "baseline": (
                full_memory.coherent_labels(
                    joint["potentials"][edge["parent"]]
                )["full_polynomial"],
                edge["read_class"],
            ),
            "state": state_atoms(mask, vertex_count, completions),
        })

    state_cache = {}
    arm_data = {}
    for conflict in conflicts:
        for side in ("left", "right"):
            mask, vertex_count, support, key = conflict[side]
            identity = mask, vertex_count, support, key
            if identity in arm_data:
                continue
            state_identity = mask, vertex_count
            if state_identity not in state_cache:
                state = pair_census.joint_signature(
                    mask, vertex_count, marked["old_edges"],
                    marked["old_cycle"], marked["old_automorphisms"],
                )
                state_cache[state_identity] = (
                    full_memory.coherent_labels(
                        joint["potentials"][state]
                    )["full_polynomial"],
                    state_atoms(mask, vertex_count, completions),
                )
            polynomial, atoms = state_cache[state_identity]
            read_class = arm_read_atoms[identity][
                "__exact_read_class_control"
            ]
            arm_data[identity] = {
                "baseline": (polynomial, read_class),
                "state": atoms,
                "support": support,
                "vertex_count": vertex_count,
            }

    # Restrict to the conflicts that survive exact read + full potential.
    baseline_training = {
        key: {row["baseline"] for row in rows}
        for key, rows in training.items()
    }
    residual_conflicts = []
    for conflict in conflicts:
        fixed = []
        for side in ("left", "right"):
            arm = conflict[side]
            identity = arm[0], arm[1], arm[2], arm[3]
            fixed.append(
                arm_data[identity]["baseline"]
                in baseline_training.get(arm[3], set())
            )
        if all(fixed):
            residual_conflicts.append(conflict)
    if len(residual_conflicts) != 60:
        raise AssertionError(
            f"expected 60 residual conflicts, found {len(residual_conflicts)}"
        )

    audits = []
    for field_count in range(1, len(SUPPORTED_FIELDS) + 1):
        for fields in combinations(SUPPORTED_FIELDS, field_count):
            signatures = {
                key: {
                    (row["baseline"], descriptor(row["state"], fields))
                    for row in rows
                }
                for key, rows in training.items()
            }
            unresolved = 0
            fixed_arms = 0
            for conflict in residual_conflicts:
                fixed_sides = []
                for side in ("left", "right"):
                    arm = conflict[side]
                    identity = arm[0], arm[1], arm[2], arm[3]
                    row = arm_data[identity]
                    signature = row["baseline"], descriptor(
                        row["state"], fields
                    )
                    fixed_sides.append(
                        signature in signatures.get(arm[3], set())
                    )
                fixed_arms += sum(map(int, fixed_sides))
                unresolved += int(all(fixed_sides))
            audits.append({
                "fields": fields,
                "field_count": field_count,
                "unresolved_conflict_count": unresolved,
                "arm_occurrences_still_fixed_count": fixed_arms,
                "separates_all_residual_conflicts": unresolved == 0,
            })

    passes = [row for row in audits if row["separates_all_residual_conflicts"]]
    minimum = min((row["field_count"] for row in passes), default=None)
    minimal = [row for row in passes if row["field_count"] == minimum]
    minimal.sort(key=lambda row: (
        row["arm_occurrences_still_fixed_count"], row["fields"],
    ))

    controls = []
    for field in PROHIBITED_CONTROLS:
        fields = (field,)
        signatures = {
            key: {
                (row["baseline"], descriptor(row["state"], fields))
                for row in rows
            }
            for key, rows in training.items()
        }
        unresolved = 0
        for conflict in residual_conflicts:
            fixed_sides = []
            for side in ("left", "right"):
                arm = conflict[side]
                identity = arm[0], arm[1], arm[2], arm[3]
                row = arm_data[identity]
                fixed_sides.append((
                    row["baseline"], descriptor(row["state"], fields)
                ) in signatures.get(arm[3], set()))
            unresolved += int(all(fixed_sides))
        controls.append({
            "field": field,
            "unresolved_conflict_count": unresolved,
            "separates_all_residual_conflicts": unresolved == 0,
            "admissible_as_physical_register": False,
        })

    # Every residual arm is the second leg of a commuting two-birth diamond.
    # If its precursor support omits the first newborn (the final vertex of the
    # stage-9 parent), that vertex is an unread spectator for this transition.
    # A descriptor that separates an old row only by seeing that vertex is not
    # an admissible register-aware refinement, even if it is archive-connected.
    residual_identities = {
        (arm[0], arm[1], arm[2], arm[3])
        for conflict in residual_conflicts
        for arm in (conflict["left"], conflict["right"])
    }
    unread_intermediate_count = sum(
        not ((row["support"] >> (row["vertex_count"] - 1)) & 1)
        for identity, row in arm_data.items()
        if identity in residual_identities
    )
    residual_arm_count = len(residual_identities)
    successful_singletons = {
        row["fields"][0]
        for row in audits
        if row["field_count"] == 1 and row["separates_all_residual_conflicts"]
    }
    spectator_clock_audit = []
    for field in sorted(successful_singletons):
        if field in {"archive_future_profile_z6", "old_ancestry_histogram_z6"}:
            reads_unread_intermediate = residual_arm_count
            reads_outside_support = residual_arm_count
            reason = "descriptor enumerates every post-archive vertex"
        elif field == "archive_component_incidence_dimensions_z6":
            reads_unread_intermediate = sum(
                row["vertex_count"] - 1
                in row["state"]["__archive_component_vertices"]
                for identity, row in arm_data.items()
                if identity in residual_identities
            )
            reads_outside_support = sum(
                bool(
                    set(row["state"]["__archive_component_vertices"])
                    - {
                        vertex for vertex in range(row["vertex_count"])
                        if (row["support"] >> vertex) & 1
                    }
                )
                for identity, row in arm_data.items()
                if identity in residual_identities
            )
            reason = (
                "archive-connected component extends outside the transition "
                "precursor support"
            )
        else:
            reads_unread_intermediate = None
            reads_outside_support = None
            reason = "not analytically classified"
        spectator_clock_audit.append({
            "field": field,
            "residual_arm_occurrence_count": residual_arm_count,
            "unread_intermediate_occurrence_count": unread_intermediate_count,
            "descriptor_reads_unread_intermediate_count": reads_unread_intermediate,
            "descriptor_reads_outside_support_count": reads_outside_support,
            "rejected_by_register_aware_bell_causality": (
                reads_outside_support == residual_arm_count
            ),
            "reason": reason,
        })

    admissible_passes = [
        row for row in spectator_clock_audit
        if not row["rejected_by_register_aware_bell_causality"]
    ]

    output = {
        "experiment": "archive-supported incidence state separator census",
        "input_fixed_conflict_count": len(conflicts),
        "exact_read_full_potential_residual_conflict_count": len(
            residual_conflicts
        ),
        "supported_candidate_field_count": len(SUPPORTED_FIELDS),
        "tested_supported_subset_count": len(audits),
        "singleton_supported_audits": [
            row for row in audits if row["field_count"] == 1
        ],
        "minimum_supported_separator_field_count": minimum,
        "minimal_supported_separators": minimal,
        "spectator_clock_audit": spectator_clock_audit,
        "prohibited_global_controls": controls,
        "decision": {
            "structural_supported_separator_exists": bool(passes),
            "single_supported_field_suffices": any(
                row["field_count"] == 1 for row in passes
            ),
            "apparent_structural_pass_rejected_as_spectator_clock": (
                bool(successful_singletons) and not admissible_passes
            ),
            "admissible_supported_separator_exists": bool(admissible_passes),
            "decorated_value_test_still_required": True,
            "actual_incidence_character_value_tested": False,
        },
        "scope_note": (
            "The witnesses are undecorated. These fields test whether a "
            "bounded archive-supported incidence carrier is structurally "
            "available; they do not assign or transport an actual Z3xZ3 "
            "incidence character. The successful structural descriptors are "
            "inadmissible because they read the first newborn even though it "
            "is absent from the second transition's support. Global count "
            "controls are diagnostic only."
        ),
        "premortem": {
            "analytical_test_first": "exact separator membership",
            "observable_well_defined": "canonical archive-relative incidence",
            "smuggled_assumption": "structural carrier is not called a register value",
            "algorithm_artifact": "stage/vertex count excluded from primary family",
            "effect_size": "exact unresolved-conflict counts",
            "simplest_alternative": "global size controls reported separately",
            "falsifier": "one residual conflict remains fixed on both arms",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(json.dumps(output, indent=2), flush=True)


if __name__ == "__main__":
    main()
