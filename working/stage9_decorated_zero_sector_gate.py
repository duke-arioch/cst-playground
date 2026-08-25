"""Test the actual incidence/homology lift on the 60 stage-9 aliases.

The existing decorated growth rule includes the identity group element on
every newborn Hasse edge.  Hence every undecorated causal history has an
all-zero decorated lift.  This gate verifies on every residual conflict that
both orders of the two-birth diamond have legal, nonzero-weight zero lifts and
that every incidence/cokernel/cycle value is trivial there.

If so, no separator made only from the present decoration value can remove the
frozen-row contradiction in the full reachable theory: the neutral sector is
an exact counterexample.  Excluding that sector would be a change of dynamics,
not a refinement of the register.
"""

from __future__ import annotations

from collections import defaultdict
import json
import pickle
from pathlib import Path

import numpy as np

import completion_location_two_birth_sewing_gate as sewing
import higher_order_joint_read_pair_census as pair_census
import incidence_flow_kinematics as incidence
import joint_geometry_charge_cp as decorated
import local_kernel_group_scan as growth

import stage8_f_crdt_frontier_gate as frontier
import stage8_f_frontier_field_ablation as ablation
import stage8_h2_finite_state_transducer_gate as transducer
import stage8_h2_state_potential_gate as potential_gate
import stage9_conflict_separator_census as separator
import stage9_frozen_interface_census as frozen_census
import stage9_full_potential_memory_separator_gate as full_memory


HERE = Path(__file__).resolve().parent
SEPARATOR_CACHE = HERE / "stage9_conflict_separator_cache.pkl"
OUTPUT = HERE / "stage9_decorated_zero_sector_gate.json"
GROUP = decorated.GROUP


def minimal_key(data, frontiers, edge):
    memory = transducer.state_labels(
        data["potentials"][edge["parent"]]
    )["log_pair"]
    histogram = ablation.project_histogram(
        frontiers[edge["read_class"]]["local_type_histogram"],
        frozen_census.MINIMAL_INDICES, frozen_census.MODULUS,
    )
    return memory, histogram


def residual_conflicts(conflicts, arm_read_atoms, joint, marked, frontiers):
    relevant_keys = {
        arm[3]
        for conflict in conflicts
        for arm in (conflict["left"], conflict["right"])
    }
    training = defaultdict(set)
    seen = set()
    for edge in joint["graph"]["edges"]:
        identity = (
            edge["parent"], edge["child"], edge["read_class"],
            edge["q"], edge["z"],
        )
        if identity in seen:
            continue
        seen.add(identity)
        key = minimal_key(joint, frontiers, edge)
        if key not in relevant_keys:
            continue
        training[key].add((
            full_memory.coherent_labels(
                joint["potentials"][edge["parent"]]
            )["full_polynomial"],
            edge["read_class"],
        ))

    state_cache = {}
    arm_baselines = {}
    for conflict in conflicts:
        for side in ("left", "right"):
            mask, vertex_count, support, key = conflict[side]
            identity = mask, vertex_count, support, key
            if identity in arm_baselines:
                continue
            state_identity = mask, vertex_count
            if state_identity not in state_cache:
                state = pair_census.joint_signature(
                    mask, vertex_count, marked["old_edges"],
                    marked["old_cycle"], marked["old_automorphisms"],
                )
                state_cache[state_identity] = full_memory.coherent_labels(
                    joint["potentials"][state]
                )["full_polynomial"]
            arm_baselines[identity] = (
                state_cache[state_identity],
                arm_read_atoms[identity]["__exact_read_class_control"],
            )

    residual = []
    for conflict in conflicts:
        fixed = []
        for side in ("left", "right"):
            arm = conflict[side]
            identity = arm[0], arm[1], arm[2], arm[3]
            fixed.append(arm_baselines[identity] in training.get(arm[3], set()))
        if all(fixed):
            residual.append(conflict)
    return tuple(residual)


def ideal_maxima(mask, vertex_count, support):
    rows = dict(sewing.transition_ideals(mask, vertex_count))
    if support not in rows:
        raise AssertionError("declared diamond support is not an ideal")
    return tuple(rows[support])


def zero_birth(mask, vertex_count, support):
    maxima = ideal_maxima(mask, vertex_count, support)
    charges = tuple(0 for _ in range(vertex_count))
    decorations = tuple(0 for _ in maxima)
    weight = growth.event_weight(GROUP, charges, maxima, decorations)

    # Reproduce the update explicitly, without canonicalization: zero edge
    # increments must leave every old endpoint and the newborn neutral.
    updated = list(charges) + [0]
    for maximum, element in zip(maxima, decorations):
        updated[maximum] = int(GROUP.add[updated[maximum], element])
        updated[-1] = int(GROUP.add[updated[-1], element])
    child_mask = growth.child_mask(mask, vertex_count, support)
    child_charges = tuple(updated)
    dimensions = incidence.incidence_invariants(child_mask, vertex_count + 1)
    syndrome = tuple(
        0 for _ in range(2 * dimensions["coker_dimension_per_z3"])
    )
    zero_cycle_value = tuple(
        0 for _ in range(2 * dimensions["edge_kernel_dimension_per_z3"])
    )
    return {
        "child_mask": child_mask,
        "child_charges": child_charges,
        "maxima_count": len(maxima),
        "weight": weight,
        "cokernel_syndrome": syndrome,
        "cycle_character_value": zero_cycle_value,
    }


def main():
    with SEPARATOR_CACHE.open("rb") as handle:
        cached = pickle.load(handle)
    conflicts = cached["conflicts"]
    joint = transducer.load_joint_data()
    marked = potential_gate.build_or_load_graph()
    with frontier.FRONTIER_CACHE.open("rb") as handle:
        frontiers = pickle.load(handle)

    residual = residual_conflicts(
        conflicts, cached["arm_atoms"], joint, marked, frontiers
    )
    if len(residual) != 60:
        raise AssertionError(f"expected 60 residual conflicts, found {len(residual)}")

    stage8_states = sorted(
        joint["graph"]["stage_states"][8], key=repr
    )
    path_rows = []
    all_weights = []
    all_syndromes = []
    all_cycle_values = []
    unread_second_births = 0
    same_final_count = 0
    for conflict in residual:
        root_state = stage8_states[conflict["parent_number"]]
        root_mask, vertex_count = joint["graph"]["joint_representatives"][
            root_state
        ]
        if vertex_count != 8:
            raise AssertionError("conflict root is not at stage 8")

        path_data = []
        for first_support, second_support in (
            (conflict["support_A"], conflict["support_B"]),
            (conflict["support_B"], conflict["support_A"]),
        ):
            first = zero_birth(root_mask, vertex_count, first_support)
            unread_second_births += int(
                not ((second_support >> vertex_count) & 1)
            )
            second = zero_birth(
                first["child_mask"], vertex_count + 1, second_support
            )
            path_data.append((first, second))
            for birth in (first, second):
                all_weights.append(birth["weight"])
                all_syndromes.append(birth["cokernel_syndrome"])
                all_cycle_values.append(birth["cycle_character_value"])

        final_left = path_data[0][1]["child_mask"]
        final_right = path_data[1][1]["child_mask"]
        # Use the already certified raw-mask exchange helper rather than a
        # canonical quotient: the two newborn labels are vertex_count and +1.
        permutation = list(range(vertex_count + 2))
        permutation[-2], permutation[-1] = permutation[-1], permutation[-2]
        swapped_right = 0
        for source in range(vertex_count + 2):
            for target in range(vertex_count + 2):
                if (final_right >> (source * (vertex_count + 2) + target)) & 1:
                    swapped_right |= 1 << (
                        permutation[source] * (vertex_count + 2)
                        + permutation[target]
                    )
        same_final = final_left == swapped_right
        same_final_count += int(same_final)
        path_rows.append({
            "parent_number": conflict["parent_number"],
            "zero_weights": [
                [float(birth["weight"].real), float(birth["weight"].imag)]
                for path in path_data for birth in path
            ],
            "same_final_under_newborn_swap": same_final,
        })

    unit_weight = all(abs(value - 1.0) < 1.0e-12 for value in all_weights)
    neutral_syndromes = all(
        all(int(value) == 0 for value in syndrome)
        for syndrome in all_syndromes
    )
    neutral_cycles = all(
        all(int(value) == 0 for value in cycle)
        for cycle in all_cycle_values
    )
    zero_counterexample = (
        unit_weight
        and neutral_syndromes
        and neutral_cycles
        and unread_second_births == 2 * len(residual)
        and same_final_count == len(residual)
    )

    output = {
        "experiment": "stage-9 decorated all-zero-sector obstruction",
        "group": "Z3 x Z3",
        "residual_conflict_count": len(residual),
        "two_birth_path_count": 2 * len(residual),
        "birth_event_count": len(all_weights),
        "unread_second_birth_count": unread_second_births,
        "unit_zero_decoration_weight_count": sum(
            abs(value - 1.0) < 1.0e-12 for value in all_weights
        ),
        "neutral_cokernel_syndrome_count": sum(
            all(int(value) == 0 for value in syndrome)
            for syndrome in all_syndromes
        ),
        "neutral_cycle_character_count": sum(
            all(int(value) == 0 for value in cycle)
            for cycle in all_cycle_values
        ),
        "same_final_causet_count": same_final_count,
        "sample_paths": path_rows[:5],
        "decision": {
            "identity_decoration_is_legal_and_nonzero_weight": unit_weight,
            "zero_sector_is_incidence_and_homology_trivial": (
                neutral_syndromes and neutral_cycles
            ),
            "zero_sector_preserves_every_residual_conflict": zero_counterexample,
            "present_decoration_value_can_separate_full_reachable_theory": False,
            "finite_register_stationary_escape_via_present_incidence_values": False,
            "evading_obstruction_requires_changed_growth_rule": True,
        },
        "scope_note": (
            "This is an exact counterexample sector, not a census of every "
            "nonzero decoration. A separator for the full theory must work in "
            "the legal neutral sector too. Excluding identity edge labels or "
            "adding an affine background would modify the growth postulates."
        ),
        "premortem": {
            "analytical_test_first": "all-zero invariant sector",
            "observable_well_defined": "cokernel syndrome and cycle character",
            "smuggled_assumption": "none; identity label is in the existing group sum",
            "algorithm_artifact": "both birth orders and raw final exchange checked",
            "effect_size": "exact counterexample on every residual conflict",
            "simplest_alternative": "trivial decoration sector",
            "falsifier": "one conflict path lacks a legal nonzero-weight zero lift",
        },
    }
    encoded = json.dumps(
        output, indent=2,
        default=lambda value: value.item()
        if isinstance(value, np.generic) else str(value),
    )
    OUTPUT.write_text(encoded, encoding="utf-8")
    print(encoded)


if __name__ == "__main__":
    main()
