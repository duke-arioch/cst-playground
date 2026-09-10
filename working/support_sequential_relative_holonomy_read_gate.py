"""Sequential versus joint native publication, with retained fiber context.

Endpoint channel comparison only; causal availability times are different.
No new trigger, growth kernel, or prediction identifier is adopted.
"""
from __future__ import annotations

from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

import support_joint_cycle_common_future_read_gate as first

HERE = Path(__file__).resolve().parent
TOL = 3e-12


def geometry():
    rows = []
    for order in (("x", "y"), ("y", "x")):
        vertices, relations = ("a", "b"), set()
        for event in order:
            vertices, relations = first.resource.poset.append_event(vertices, relations, event, {"a", "b"})
        vertices, relations = first.resource.poset.append_event(vertices, relations, "r", set(vertices))
        old_edges = first.resource.covers(vertices, relations)
        parent_vertices = vertices
        vertices, relations = first.resource.poset.append_event(vertices, relations, "s", set(vertices))
        final_edges = first.resource.covers(vertices, relations)
        rows.append({"arm_order": order, "new_edges": sorted(final_edges - old_edges),
                     "cycle_rank_before": first.resource.beta(parent_vertices, old_edges),
                     "cycle_rank_after": first.resource.beta(vertices, final_edges),
                     "first_record_and_full_old_support_in_second_past": all((v, "s") in relations for v in parent_vertices),
                     "final_relations": sorted(relations)})
    return rows


def chart_and_record_controls():
    pairs = list(itertools.product(range(9), repeat=2))
    h = first.GROUP[[a for a, _ in pairs]]
    k = first.GROUP[[b for _, b in pairs]]
    chart_failures = 0
    for alpha, beta, shift in itertools.product((1, 2), range(3), first.GROUP):
        changed = (alpha * k + beta * h + shift) % 3
        inverse = (alpha * (changed - beta * h - shift)) % 3
        codes = 9 * first.gid(h) + first.gid(changed)
        chart_failures += len(set(codes.tolist())) != 81 or not np.array_equal(inverse, k)
        # The first register stays h, while the second is reindexed in its fiber.
        chart_failures += not np.array_equal(codes // 9, first.gid(h))
    shifted = (k - h) % 3
    uncontextualized_tv = F(int(np.count_nonzero(first.gid(k) != first.gid(shifted))), 81)
    # Diagnostic intervention only: translate bx by -g between reads.
    # It changes current h by +g but keeps k and historical R fixed.
    current_h = first.gid((h + np.array([1, 0])) % 3)
    old_h = first.gid(h)
    k_id = first.gid(k)
    sequential = np.bincount((81 * current_h + 9 * old_h + k_id), minlength=729) / 81
    delayed = np.bincount((81 * current_h + 9 * current_h + k_id), minlength=729) / 81
    intervention_tv = float(np.sum(np.abs(sequential - delayed)) / 2)
    return {"affine_fiber_charts": 54, "class_values_per_chart": 81,
            "chart_failures": chart_failures,
            "context_forgotten_source_pointer_TV": str(uncontextualized_tv),
            "intervening_translation_historical_record_TV": intervention_tv,
            "redundant_full_record_ambient_pairs": 9 * 81,
            "compatible_old_and_full_record_pairs": len({(a, 9 * a + b) for a, b in pairs}),
            "minimal_retained_pair_values": 9 * 9}


def scalar_dilation(psi_old):
    """Explicit complex arrays for one field coordinate, with native edges.

    All-input F3^2 equality is separately checked by native basis labels.
    Factorization into two coordinates is used only for the Haar diagnostics.
    """
    labels = np.array(list(itertools.product(range(3), repeat=6)))
    h = labels @ first.CYCLES[0] % 3
    k = labels @ first.CYCLES[1] % 3
    amplitudes = np.repeat(psi_old, 9) / 3
    first_copy = np.zeros((729, 3), dtype=complex)
    first_copy[np.arange(729), h] = amplitudes
    sequential = np.zeros((729, 3, 3), dtype=complex)
    # Preserve the entire old record axis; no re-preparation or overwriting.
    for r in range(3):
        sequential[np.arange(729), r, k] = first_copy[:, r]
    joint = np.zeros((729, 9), dtype=complex)
    joint_code = 3 * (labels @ first.CYCLES[0] % 3) + (labels @ first.CYCLES[1] % 3)
    joint[np.arange(729), joint_code] = amplitudes
    seq_leaf = sequential[:, None, :, :] * np.ones((1, 3, 1, 1)) / np.sqrt(3)
    joint_leaf = joint[:, None, :] * np.ones((1, 3, 1)) / np.sqrt(3)
    first_matrix = first_copy.reshape(81, 9, 3).transpose(1, 0, 2).reshape(9, -1)
    second_matrix = sequential.reshape(81, 9, 3, 3).transpose(1, 0, 2, 3).reshape(9, -1)
    leaf_matrix = seq_leaf.transpose(1, 0, 2, 3).reshape(3, -1)
    r_before = first_copy.T @ first_copy.conj()
    r_matrix = sequential.transpose(1, 0, 2).reshape(3, -1)
    return {"endpoint_state_residual": float(np.max(np.abs(seq_leaf.reshape(729, 3, 9) - joint_leaf))),
            "retained_record_residual": float(np.max(np.abs(r_before - r_matrix @ r_matrix.conj().T))),
            "norm_residual": abs(float(np.vdot(seq_leaf, seq_leaf).real) - 1),
            "old_new_edges_before": first_matrix @ first_matrix.conj().T,
            "old_new_edges_after": second_matrix @ second_matrix.conj().T,
            "fresh_leaf": leaf_matrix @ leaf_matrix.conj().T,
            "h_probabilities": np.sum(np.abs(first_copy) ** 2, axis=0),
            "hk_probabilities": np.sum(np.abs(sequential) ** 2, axis=0)}


def main():
    paths = geometry()
    old_codes = np.array(list(itertools.product(range(9), repeat=4)))
    new_codes = np.array(list(itertools.product(range(9), repeat=2)))
    old_values, new_values = first.GROUP[old_codes], first.GROUP[new_codes]
    native = np.empty((6561, 81, 6, 2), dtype=np.int8)
    native[:, :, :4, :] = old_values[:, None, :, :]
    native[:, :, 4:, :] = new_values[None, :, :, :]
    # Joint source reads use the full native cochain matrix.
    joint_hk = np.einsum("fe,abec->abfc", first.CYCLES, native) % 3
    joint_id = 9 * first.gid(joint_hk[:, :, 0]) + first.gid(joint_hk[:, :, 1])
    # Sequential reads use the earlier h and then the old/new relative read.
    h = first.gid(first.old_read(old_values))
    k = first.gid(((old_values[:, 0] - old_values[:, 2])[:, None, :]
                  + (new_values[:, 0] - new_values[:, 1])[None, :, :]) % 3)
    sequential_id = 9 * h[:, None] + k
    native_map_equal = np.array_equal(sequential_id, joint_id)
    per_parent_fibers = np.array_equal(np.sort(k, axis=1), np.broadcast_to(np.repeat(np.arange(9), 9), (6561, 81)))
    row_counts = np.bincount(joint_id.ravel(), minlength=81)
    exact_probability_per_joint_Haar = F(int(row_counts[0]), 9 ** 6)
    per_k_column_mass = 9 * 9 * F(1, 27) ** 2  # nine r-edge pairs, nine s-edge labels
    # Complex, nonuniform native input tests cylinder weights, beyond Haar.
    index = np.arange(6561)
    psi = (1 + index % 5) * np.exp(1j * (index % 31) / 9)
    psi /= np.linalg.norm(psi)
    expected_h = np.bincount(h, weights=np.abs(psi) ** 2, minlength=9)
    weights = np.broadcast_to((np.abs(psi) ** 2)[:, None] / 81, (6561, 81))
    full_probabilities = np.bincount(joint_id.ravel(), weights=weights.ravel(), minlength=81).reshape(9, 9)
    cylinder_residual = float(np.max(np.abs(full_probabilities.sum(axis=1) - expected_h)))

    haar = scalar_dilation(np.ones(81, dtype=complex) / 9)
    v = (1 + np.arange(81) % 4) * np.exp(1j * (np.arange(81) % 13) / 5)
    phase = scalar_dilation(v / np.linalg.norm(v))
    controls = chart_and_record_controls()
    coord0 = 3 * new_values[:, 0, 0] + new_values[:, 1, 0]
    coord1 = 3 * new_values[:, 0, 1] + new_values[:, 1, 1]
    def lift_pair(matrix):
        return matrix[coord0[:, None], coord0[None, :]] * matrix[coord1[:, None], coord1[None, :]]
    pair_before = lift_pair(haar["old_new_edges_before"])
    pair_after = lift_pair(haar["old_new_edges_after"])
    leaf = np.kron(haar["fresh_leaf"], haar["fresh_leaf"])
    shifts = []
    for shift in first.GROUP[1:]:
        destination = 9 * first.gid((new_values[:, 0] + shift) % 3) + new_codes[:, 1]
        pair_u = np.zeros((81, 81))
        pair_u[destination, np.arange(81)] = 1
        leaf_u = np.zeros((9, 9))
        leaf_u[first.gid((first.GROUP + shift) % 3), np.arange(9)] = 1
        shifts.append({"shift": shift.tolist(),
                       "first_reader_edge_pair_before": float(np.trace(pair_before @ pair_u).real),
                       "first_reader_edge_pair_after": float(np.trace(pair_after @ pair_u).real),
                       "second_reader_new_edge": float(np.trace(leaf @ leaf_u).real)})
    purities = {"six_edge_unread_after_first_Haar": float(np.sum(haar["h_probabilities"] ** 2) ** 2),
                "six_edge_unread_after_second_Haar": float(np.sum(haar["hk_probabilities"] ** 2) ** 2),
                "first_reader_edge_pair_after_second": float(np.trace(pair_after @ pair_after).real),
                "second_reader_new_edge": float(np.trace(leaf @ leaf).real)}
    source_path = HERE / "support_joint_cycle_common_future_read_gate.json"
    source = json.loads(source_path.read_text(encoding="utf-8"))
    checks = {
        "first_reader_certificate_passes": bool(source["all_checks_pass"]),
        "both_arm_orders_reach_same_second_reader_endpoint": paths[0]["final_relations"] == paths[1]["final_relations"],
        "second_reader_sees_first_record_and_both_cycles": all(p["first_record_and_full_old_support_in_second_past"] for p in paths),
        "second_reader_adds_one_tree_edge_not_a_cycle": all(p["new_edges"] == [("r", "s")] and (p["cycle_rank_before"], p["cycle_rank_after"]) == (2, 2) for p in paths),
        "all_native_source_basis_branch_labels_agree": native_map_equal,
        "all_branch_columns_normalize_without_record_deletion": per_parent_fibers and per_k_column_mass == F(1, 9) and 9 * per_k_column_mass == 1,
        "native_Haar_joint_outcomes_have_mass_one_over_81": bool(np.all(row_counts == 6561)) and exact_probability_per_joint_Haar == F(1, 81),
        "non_Haar_native_cylinder_weights_sum_to_first_record": cylinder_residual < TOL,
        "explicit_complex_endpoint_dilations_agree": max(haar["endpoint_state_residual"], phase["endpoint_state_residual"], haar["norm_residual"], phase["norm_residual"]) < TOL,
        "first_record_is_retained_unchanged": max(haar["retained_record_residual"], phase["retained_record_residual"]) < TOL,
        "relative_pointer_charts_are_reversible_and_preserve_first_record": controls["chart_failures"] == 0,
        "minimal_relative_encoding_avoids_redundant_full_record": controls["compatible_old_and_full_record_pairs"] == controls["minimal_retained_pair_values"] == 81 and controls["redundant_full_record_ambient_pairs"] == 729,
        "old_source_dephasing_refines_from_nine_to_81_sectors": abs(purities["six_edge_unread_after_first_Haar"] - 1 / 9) < TOL and abs(purities["six_edge_unread_after_second_Haar"] - 1 / 81) < TOL,
        "first_reader_edge_pair_loses_relative_coherence": abs(purities["first_reader_edge_pair_after_second"] - 1 / 9) < TOL and all(abs(s["first_reader_edge_pair_before"] - 1) < TOL and abs(s["first_reader_edge_pair_after"]) < TOL for s in shifts),
        "second_reader_new_edge_remains_pure_and_coherent": abs(purities["second_reader_new_edge"] - 1) < TOL and all(abs(s["second_reader_new_edge"] - 1) < TOL for s in shifts),
        "discarding_context_breaks_standalone_chart_identification": controls["context_forgotten_source_pointer_TV"] == "8/9",
        "endpoint_equality_is_not_intervention_equivalence": abs(controls["intervening_translation_historical_record_TV"] - 1) < TOL,
    }
    payload = {"status": "conditional sequential native read; endpoint equality, not causal-process equivalence; not adopted",
               "source_certificate_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
               "geometry": paths, "native_six_edge_basis_count": 9 ** 6,
               "second_reader_edge_factor_dimension": 9,
               "relative_outcomes": 9, "joint_retained_outcomes": 81,
               "exact_joint_Haar_mass": str(exact_probability_per_joint_Haar),
               "native_non_Haar_cylinder_residual": cylinder_residual,
               "complex_scalar_dilation_residual": phase["endpoint_state_residual"],
               "old_record_residual": phase["retained_record_residual"],
               "purities_Haar": purities, "shift_controls": shifts,
               "chart_and_intervention_controls": controls,
               "checks": checks, "all_checks_pass": all(checks.values())}
    (HERE / "support_sequential_relative_holonomy_read_gate.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Sequential relative read: {sum(checks.values())}/{len(checks)} checks")
    print(f"Native non-Haar cylinder residual: {cylinder_residual:.3e}")
    print("Purities:", purities)
    print("Controls:", controls)
    if not all(checks.values()):
        raise SystemExit("sequential relative read failed")


if __name__ == "__main__":
    main()
