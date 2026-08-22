"""Projective-contraction gate for decorated-CST future metrics.

The full positive cone cannot contract across distinct public stems because
causal relations and incomparabilities persist.  This script verifies that
support obstruction and then computes exact Birkhoff coefficients inside the
nine-state charge fibre over the public two-event chain.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import global_event_completeness_gate as global_gate  # noqa: E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


GROUP = joint.GROUP
TOL = 1.0e-14


def transition_matrix(states, stage):
    parents = states[stage]
    children = states[stage + 1]
    child_index = {state: index for index, state in enumerate(children)}
    matrix = np.zeros((len(parents), len(children)), dtype=float)
    for parent_index, state in enumerate(parents):
        for ideal, maxima, decorations, weight in global_gate.events(state):
            child = global_gate.child_state(
                state, ideal, maxima, decorations
            )
            matrix[parent_index, child_index[child]] += abs(weight) ** 2
    return matrix


def charge_orbit_map():
    result = {}
    for orbit_index, orbit in enumerate(GROUP.aut_orbits):
        for charge in orbit:
            result[int(charge)] = orbit_index
    return result


ORBIT = charge_orbit_map()


def bell_vertex_signatures(mask, n):
    hasse = growth.hasse_mask(mask, n)
    rows = []
    for vertex in range(n):
        ancestor_count = sum(
            (mask >> (ancestor * n + vertex)) & 1
            for ancestor in range(n)
        )
        maximal_parent_count = sum(
            (hasse >> (parent * n + vertex)) & 1
            for parent in range(n)
        )
        rows.append((int(ancestor_count), int(maximal_parent_count)))
    return tuple(rows)


def state_signature(state, mode):
    mask, charges = state
    n = len(charges)
    h_sigma = joint.vertex_shapes(mask, n)
    bell = bell_vertex_signatures(mask, n)
    if mode == "full_state":
        return int(mask), tuple(int(charge) for charge in charges)
    if mode == "exact_geometry":
        return (int(mask),)
    if mode == "h_sigma_geometry":
        return tuple(sorted(int(shape) for shape in h_sigma))
    if mode == "bell_geometry":
        return tuple(sorted(bell))
    if mode == "charge_orbit_multiset":
        return tuple(sorted(ORBIT[int(charge)] for charge in charges))
    if mode == "h_sigma_charge_orbit":
        return tuple(sorted(
            (int(shape), ORBIT[int(charge)])
            for shape, charge in zip(h_sigma, charges)
        ))
    if mode == "bell_charge_orbit":
        return tuple(sorted(
            (int(varpi), int(maxima), ORBIT[int(charge)])
            for (varpi, maxima), charge in zip(bell, charges)
        ))
    raise ValueError(mode)


MODES = (
    "full_state",
    "exact_geometry",
    "h_sigma_geometry",
    "bell_geometry",
    "charge_orbit_multiset",
    "h_sigma_charge_orbit",
    "bell_charge_orbit",
)
LOCAL_MODES = MODES[1:]


def lump_columns(matrix, terminal_states, mode):
    signatures = [state_signature(state, mode) for state in terminal_states]
    unique = sorted(set(signatures), key=repr)
    index = {signature: column for column, signature in enumerate(unique)}
    lumped = np.zeros((matrix.shape[0], len(unique)), dtype=float)
    for source_column, signature in enumerate(signatures):
        lumped[:, index[signature]] += matrix[:, source_column]
    return lumped, unique


def raw_child(state, ideal, maxima, decorations):
    mask, charges = state
    n = len(charges)
    child_mask = growth.child_mask(mask, n, ideal)
    child_charges = list(charges) + [0]
    newborn = 0
    for parent, decoration in zip(maxima, decorations):
        child_charges[parent] = int(GROUP.add[
            child_charges[parent], decoration
        ])
        newborn = int(GROUP.add[newborn, decoration])
    child_charges[n] = newborn
    return child_mask, tuple(child_charges)


def local_signature_bundle(mask, charges, geometry_cache):
    n = len(charges)
    geometry = geometry_cache.get(mask)
    if geometry is None:
        geometry = (
            int(growth.canon_poset(mask, n)[0]),
            joint.vertex_shapes(mask, n),
            bell_vertex_signatures(mask, n),
        )
        geometry_cache[mask] = geometry
    exact_geometry, h_sigma, bell = geometry
    orbits = tuple(ORBIT[int(charge)] for charge in charges)
    return {
        "exact_geometry": (exact_geometry,),
        "h_sigma_geometry": tuple(sorted(int(shape) for shape in h_sigma)),
        "bell_geometry": tuple(sorted(bell)),
        "charge_orbit_multiset": tuple(sorted(orbits)),
        "h_sigma_charge_orbit": tuple(sorted(
            (int(shape), orbit) for shape, orbit in zip(h_sigma, orbits)
        )),
        "bell_charge_orbit": tuple(sorted(
            (int(varpi), int(maxima), orbit)
            for (varpi, maxima), orbit in zip(bell, orbits)
        )),
    }


def extend_lumped_one_horizon(parent_future, parent_states):
    """Map stage-two futures to invariant stage-five signatures directly."""
    accumulators = {mode: {} for mode in LOCAL_MODES}
    geometry_cache = {}
    raw_event_count = 0
    for parent_index, state in enumerate(parent_states):
        prefix = parent_future[:, parent_index]
        if not np.any(prefix > TOL):
            continue
        for ideal, maxima, decorations, weight in global_gate.events(state):
            raw_event_count += 1
            child_mask, child_charges = raw_child(
                state, ideal, maxima, decorations
            )
            bundle = local_signature_bundle(
                child_mask, child_charges, geometry_cache
            )
            contribution = prefix * abs(weight) ** 2
            for mode, signature in bundle.items():
                row = accumulators[mode].get(signature)
                if row is None:
                    accumulators[mode][signature] = contribution.copy()
                else:
                    row += contribution

    output = {}
    for mode, rows in accumulators.items():
        signatures = sorted(rows, key=repr)
        output[mode] = (
            np.column_stack([rows[signature] for signature in signatures]),
            signatures,
        )
    return output, raw_event_count, len(geometry_cache)


def serial_state(state):
    mask, charges = state
    return [int(mask), [int(charge) for charge in charges]]


def birkhoff_diagnostics(matrix, row_indices, row_states, signatures):
    rows = matrix[np.asarray(row_indices)]
    active = np.any(rows > TOL, axis=0)
    rows = rows[:, active]
    active_signatures = [signature for signature, keep
                         in zip(signatures, active) if keep]
    supports = rows > TOL
    mismatch_count = 0
    worst_delta = 0.0
    worst_pair = None
    exclusive_witness = None

    for left in range(len(row_indices)):
        for right in range(left + 1, len(row_indices)):
            left_support = supports[left]
            right_support = supports[right]
            mismatch = np.logical_xor(left_support, right_support)
            if np.any(mismatch):
                mismatch_count += 1
                if exclusive_witness is None:
                    column = int(np.flatnonzero(mismatch)[0])
                    exclusive_witness = {
                        "left_state": serial_state(row_states[row_indices[left]]),
                        "right_state": serial_state(row_states[row_indices[right]]),
                        "terminal_signature": repr(active_signatures[column]),
                        "left_weight": float(rows[left, column]),
                        "right_weight": float(rows[right, column]),
                    }
                continue
            common = left_support & right_support
            if not np.any(common):
                mismatch_count += 1
                continue
            log_ratio = np.log(rows[left, common] / rows[right, common])
            delta = float(np.max(log_ratio) - np.min(log_ratio))
            if delta > worst_delta:
                worst_delta = delta
                worst_pair = {
                    "left_state": serial_state(row_states[row_indices[left]]),
                    "right_state": serial_state(row_states[row_indices[right]]),
                    "log_ratio_range": delta,
                }

    pair_count = len(row_indices) * (len(row_indices) - 1) // 2
    infinite = mismatch_count > 0
    diameter = math.inf if infinite else worst_delta
    coefficient = 1.0 if infinite else math.tanh(worst_delta / 4.0)
    support_sizes = np.sum(supports, axis=1)
    common_support = int(np.sum(np.all(supports, axis=0)))
    return {
        "row_count": len(row_indices),
        "terminal_class_count": len(signatures),
        "active_terminal_class_count": len(active_signatures),
        "row_pair_count": pair_count,
        "support_mismatch_pair_count": mismatch_count,
        "common_support_count": common_support,
        "minimum_row_support": int(np.min(support_sizes)),
        "maximum_row_support": int(np.max(support_sizes)),
        "projective_diameter": "infinity" if infinite else diameter,
        "birkhoff_contraction_coefficient": coefficient,
        "strict_contraction": bool(coefficient < 1.0 - 1.0e-12),
        "exclusive_support_witness": exclusive_witness,
        "worst_finite_pair": worst_pair,
    }


def analytic_public_stem_obstruction():
    return {
        "statement": (
            "existing relations and incomparabilities between old events are "
            "permanent under sequential growth"
        ),
        "chain_excludes_future_antichain": True,
        "antichain_excludes_future_total_chain": True,
        "consequence": (
            "the all-geometry future-support matrix has permanent exclusive "
            "columns, infinite projective diameter, and coefficient one"
        ),
    }


def main():
    states, _transfers, _events = growth.build_growth(GROUP, 4)
    b23 = transition_matrix(states, 2)
    b34 = transition_matrix(states, 3)
    future = {
        3: b23,
        4: b23 @ b34,
    }

    stage2_states = states[2]
    geometry_blocks = {}
    for index, state in enumerate(stage2_states):
        geometry_blocks.setdefault(int(state[0]), []).append(index)
    chain_mask = max(geometry_blocks, key=lambda mask: len(geometry_blocks[mask]))
    chain_rows = geometry_blocks[chain_mask]
    all_rows = list(range(len(stage2_states)))
    if len(chain_rows) != GROUP.order:
        raise AssertionError("expected nine-state chain fibre")

    results = {}
    for horizon, matrix in future.items():
        terminal_states = states[horizon]
        horizon_rows = {}
        for mode in MODES:
            lumped, signatures = lump_columns(matrix, terminal_states, mode)
            horizon_rows[mode] = {
                "unconditioned_all_public_geometries": birkhoff_diagnostics(
                    lumped, all_rows, stage2_states, signatures
                ),
                "conditioned_two_event_chain_fibre": birkhoff_diagnostics(
                    lumped, chain_rows, stage2_states, signatures
                ),
            }
        results[str(horizon)] = horizon_rows

    horizon5_lumped, horizon5_events, horizon5_geometry_count = (
        extend_lumped_one_horizon(future[4], states[4])
    )
    results["5"] = {}
    for mode in LOCAL_MODES:
        lumped, signatures = horizon5_lumped[mode]
        results["5"][mode] = {
            "unconditioned_all_public_geometries": birkhoff_diagnostics(
                lumped, all_rows, stage2_states, signatures
            ),
            "conditioned_two_event_chain_fibre": birkhoff_diagnostics(
                lumped, chain_rows, stage2_states, signatures
            ),
        }

    full_unconditioned = [
        results[str(horizon)][mode]["unconditioned_all_public_geometries"]
        for horizon in (3, 4) for mode in MODES
    ]
    chain_rows_result = [
        results[str(horizon)][mode]["conditioned_two_event_chain_fibre"]
        for horizon in (3, 4) for mode in MODES
    ] + [
        results["5"][mode]["conditioned_two_event_chain_fibre"]
        for mode in LOCAL_MODES
    ]
    strict_chain = {
        mode: [
            results[str(horizon)][mode]
            ["conditioned_two_event_chain_fibre"]
            ["birkhoff_contraction_coefficient"]
            for horizon in (3, 4)
        ]
        for mode in MODES
    }
    for mode in LOCAL_MODES:
        strict_chain[mode].append(
            results["5"][mode]["conditioned_two_event_chain_fibre"]
            ["birkhoff_contraction_coefficient"]
        )

    decision = {
        "unconditioned_all_geometry_uniform_contraction": bool(all(
            row["strict_contraction"] for row in full_unconditioned
        )),
        "analytic_public_stem_obstruction_verified": bool(all(
            not results[str(horizon)]["exact_geometry"]
            ["unconditioned_all_public_geometries"]["strict_contraction"]
            for horizon in (3, 4)
        )),
        "some_chain_conditioned_read_strictly_contracts": bool(any(
            row["strict_contraction"] for row in chain_rows_result
        )),
        "all_established_local_chain_reads_strictly_contract": bool(all(
            results[str(horizon)][mode]
            ["conditioned_two_event_chain_fibre"]["strict_contraction"]
            for horizon in (3, 4, 5)
            for mode in MODES if mode != "full_state"
        )),
        "chain_contraction_strengthens_with_horizon": bool(all(
            all(right < left - 1.0e-12
                for left, right in zip(values, values[1:]))
            for mode, values in strict_chain.items()
            if mode != "full_state"
        )),
        "unique_global_harmonic_ray_selected": False,
        "public_stem_conditioned_harmonic_bundle_supported": False,
    }
    # The bundle claim requires every established local/covariant chain read to
    # contract at both horizons; set it only after all diagnostics are known.
    decision["public_stem_conditioned_harmonic_bundle_supported"] = bool(
        decision["all_established_local_chain_reads_strictly_contract"]
    )

    output = {
        "experiment": "Birkhoff projective contraction of future completion",
        "group": GROUP.name,
        "reachable_state_counts": {
            str(stage): len(states[stage]) for stage in range(1, 5)
        },
        "stage2_geometry_blocks": {
            str(mask): len(indices) for mask, indices in geometry_blocks.items()
        },
        "conditioned_chain_mask": chain_mask,
        "horizon5_direct_local_signature_accumulation": {
            "raw_stage4_events": horizon5_events,
            "distinct_raw_child_geometry_masks": horizon5_geometry_count,
            "stage5_canonical_state_space_enumerated": False,
        },
        "read_classes": {
            "full_state": "all canonical decorated terminal states",
            "exact_geometry": "public unlabeled causet geometry",
            "h_sigma_geometry": "multiset of established radius-two h_sigma reads",
            "bell_geometry": "multiset of exact Bell-local (varpi,m) reads",
            "charge_orbit_multiset": "multiset of exact stabilizer charge orbits",
            "h_sigma_charge_orbit": "joint local h_sigma/charge-orbit multiset",
            "bell_charge_orbit": "joint Bell-local/charge-orbit multiset",
        },
        "analytic_all_stage_obstruction": analytic_public_stem_obstruction(),
        "birkhoff_results": results,
        "chain_coefficient_by_horizon": strict_chain,
        "decision": decision,
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "persistent public order relations analytically force coefficient one before the finite census",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "Birkhoff diameter is projectively invariant and the conditioning key is public causet geometry",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "the tested read classes are the existing h_sigma, Bell-local and exact stabilizer-orbit ledgers",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "all signatures are intrinsic and invariant under canonical relabeling",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "exact coefficients and support mismatches are reported, not fitted slopes",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "public-stem persistence is separated from hidden-fibre memory",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "coefficient one inside the fixed chain fibre rejects uniform hidden-state forgetting",
            },
        },
    }
    path = HERE / "harmonic_projective_contraction_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("states", output["reachable_state_counts"])
    print("stage2 blocks", output["stage2_geometry_blocks"])
    print("chain coefficients")
    for mode, values in strict_chain.items():
        print(" ", mode, values)
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
