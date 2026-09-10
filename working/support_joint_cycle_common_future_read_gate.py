"""Native edge-archive append/read composition; conditional, not adopted.

Uses diagonal/sparse maps, never a density matrix of the 9^6 edge archive.
The pointer records only the old joint cycle, not the reader's new cycle.
"""
from __future__ import annotations

from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

import support_rank_one_closure_publication_process_gate as publication
import support_fresh_question_resource_audit as resource

HERE = Path(__file__).resolve().parent
TOL = 3e-12
EDGES = ((0, 2), (1, 2), (0, 3), (1, 3), (2, 4), (3, 4))
CYCLES = np.array([[1, -1, -1, 1, 0, 0], [1, 0, -1, 0, 1, -1]])
GROUP = np.array(publication.G, dtype=int)


def gid(values):
    return 3 * values[..., 0] + values[..., 1]


def old_read(values):
    return (values[:, 0] - values[:, 1] - values[:, 2] + values[:, 3]) % 3


def geometry():
    paths = []
    for order in (("x", "y"), ("y", "x")):
        vertices, relations = ("a", "b"), set()
        for event in order:
            vertices, relations = resource.poset.append_event(vertices, relations, event, {"a", "b"})
        old_edges = resource.covers(vertices, relations)
        arm_views = {event: {event} | {a for a, b in relations if b == event} for event in order}
        old_support = set(vertices)
        vertices, relations = resource.poset.append_event(vertices, relations, "r", old_support)
        new_edges = resource.covers(vertices, relations) - old_edges
        paths.append({"order": order, "final_relations": sorted(relations),
                      "new_edges": sorted(new_edges),
                      "old_cycle_rank": resource.beta(tuple(old_support), old_edges),
                      "final_cycle_rank": resource.beta(vertices, old_edges | new_edges),
                      "full_old_support_in_reader_past": all((v, "r") in relations for v in old_support),
                      "neither_arm_can_read_full_support": all(not old_support.issubset(v) for v in arm_views.values())})
    return paths


def covariance(old_values):
    scalar = np.array(list(itertools.product(range(3), repeat=6)), dtype=int)
    original_h = scalar @ CYCLES.T % 3
    charts = []
    for swap_roots, swap_arms in itertools.product((False, True), repeat=2):
        mapping = [1, 0, 2, 3, 4] if swap_roots else list(range(5))
        if swap_arms:
            mapping[2], mapping[3] = 3, 2
        pushed = np.empty_like(scalar)
        for old_index, (s, t) in enumerate(EDGES):
            new_index = EDGES.index((mapping[s], mapping[t]))
            pushed[:, new_index] = scalar[:, old_index]
        moved_h = pushed @ CYCLES.T % 3
        rows = []
        for column in range(2):
            solutions = [(a, b) for a, b in itertools.product(range(3), repeat=2)
                         if np.array_equal((a * original_h[:, 0] + b * original_h[:, 1]) % 3,
                                           moved_h[:, column])]
            assert len(solutions) == 1
            rows.append(solutions[0])
        charts.append({"swap_roots": swap_roots, "swap_arms": swap_arms,
                       "cycle_chart_matrix": rows,
                       "old_read_stays_old_with_pointer_relabeling": rows[0][1] == 0 and rows[0][0] != 0})
    gl_failures = 0
    h = old_read(old_values)
    for matrix in publication.gl2():
        m = np.array(matrix)
        moved = old_values @ m.T % 3
        gl_failures += not np.array_equal(old_read(moved), h @ m.T % 3)
    return {"graph_charts": charts, "scalar_assignments_per_chart": len(scalar),
            "internal_GL2_maps": len(publication.gl2()), "internal_covariance_failures": gl_failures}


def main():
    paths = geometry()
    old_codes = np.array(list(itertools.product(range(9), repeat=4)), dtype=int)
    new_codes = np.array(list(itertools.product(range(9), repeat=2)), dtype=int)
    old_values, new_values = GROUP[old_codes], GROUP[new_codes]
    h = gid(old_read(old_values))
    new_diff = (new_values[:, 0] - new_values[:, 1]) % 3
    k = gid(((old_values[:, 0] - old_values[:, 2])[:, None, :] + new_diff[None, :, :]) % 3)
    histogram_h = np.bincount(h, minlength=9)
    histogram_hk = np.bincount((9 * h[:, None] + k).ravel(), minlength=81)
    # These masks define the exact old-archive projectors on every basis state.
    masks = np.array([h == outcome for outcome in range(9)])
    partition_complete = bool(np.all(masks.sum(axis=0) == 1))
    row_indices = (np.arange(6561)[:, None] * 81 + np.arange(81)[None, :]) * 9 + h[:, None]
    sparse_support_injective = np.unique(row_indices).size == 9 ** 6
    exact_column_norm = 81 * F(1, 9) ** 2

    # Non-Haar witness; the column/partition proof above establishes the map
    # identity for all inputs, including entangled references.
    index = np.arange(6561)
    psi = (1 + index % 7) * np.exp(1j * (index % 29) / 7)
    psi /= np.linalg.norm(psi)
    appended = psi[:, None] * np.ones((1, 81)) / 9
    fresh = np.ones((81, 81), dtype=complex) / 81
    new_reduced = np.zeros_like(fresh)
    branch_probabilities = []
    conditional_new_residual = 0.0
    for mask in masks:
        branch = appended[mask, :]
        probability = float(np.vdot(branch, branch).real)
        branch_probabilities.append(probability)
        reduced = branch.T @ branch.conj()
        new_reduced += reduced
        conditional_new_residual = max(conditional_new_residual,
                                      float(np.max(np.abs(reduced / probability - fresh))))
    # Reader append V and old read P commute on every basis column because
    # h(a,b)=h(a). Explicitly verify the diagonal label on all 531441 outputs.
    direct_values = (
        np.einsum("e,aec->ac", CYCLES[0, :4], old_values)[:, None, :]
        + np.einsum("e,bec->bc", CYCLES[0, 4:], new_values)[None, :, :]
    ) % 3
    direct_label = gid(direct_values)
    before_label = np.repeat(h, 81).reshape(6561, 81)
    branch_factorization = np.array_equal(direct_label, before_label)

    # Reordering arm births only permutes their edge factors. Use named
    # edges when computing the pointer, not the chronological first arm.
    chronological_yx = old_values[:, [2, 3, 0, 1], :]
    yx_read = (chronological_yx[:, 2] - chronological_yx[:, 3]
               - chronological_yx[:, 0] + chronological_yx[:, 1]) % 3
    birth_pointer_failures = int(np.count_nonzero(np.any(yx_read != old_read(old_values), axis=1)))

    boundary = publication.oriented_boundary(range(5), EDGES)
    gauge_potentials = np.array(list(itertools.product(range(3), repeat=5)))
    gauge_edges = np.column_stack([(gauge_potentials[:, t] - gauge_potentials[:, s]) % 3 for s, t in EDGES])
    gauge_zero = bool(np.all(gauge_edges @ CYCLES.T % 3 == 0))
    chart = covariance(old_values)

    # Overpublication control, computed by partial trace in one field
    # coordinate, then lifted through the two independent coordinates of G.
    scalar_old = np.array(list(itertools.product(range(3), repeat=4)))
    scalar_new = np.array(list(itertools.product(range(3), repeat=2)))
    scalar_reduced = np.zeros((9, 9))
    for a in scalar_old:
        k_values = (a[0] - a[2] + scalar_new[:, 0] - scalar_new[:, 1]) % 3
        scalar_reduced += (k_values[:, None] == k_values[None, :]) / (3 ** 6)
    coordinate0 = 3 * new_values[:, 0, 0] + new_values[:, 1, 0]
    coordinate1 = 3 * new_values[:, 0, 1] + new_values[:, 1, 1]
    over_reduced = (scalar_reduced[coordinate0[:, None], coordinate0[None, :]] *
                    scalar_reduced[coordinate1[:, None], coordinate1[None, :]])
    diff_codes = gid(new_diff)
    expected_over = (diff_codes[:, None] == diff_codes[None, :]) / 81
    shifts = []
    for shift in GROUP[1:]:
        destination = 9 * gid((new_values[:, 0] + shift) % 3) + new_codes[:, 1]
        unitary = np.zeros((81, 81))
        unitary[destination, np.arange(81)] = 1
        shifts.append({"shift": shift.tolist(),
                       "old_only_read_expectation": float(np.trace(new_reduced @ unitary).real),
                       "both_cycles_read_expectation": float(np.trace(over_reduced @ unitary).real)})
    # Exact incidence support: delta q_x=b_x, delta q_y=b_y,
    # delta q_r=b_x+b_y. No independent conservation target is inserted.
    increments = {tuple(b.ravel()) + tuple(((b[0] + b[1]) % 3).tolist()) for b in new_values}
    old_unread_purity = sum((F(int(count), 6561) ** 2 for count in histogram_h), F(0))
    old_unread_distance = publication.trace_distance(np.eye(9) / 9, np.ones((9, 9)) / 9)
    zero_old = np.zeros((2, 4, 2), dtype=int)
    zero_old[1, 3, 0] = 1  # Change only the arm unavailable at x.
    premature_witness = old_read(zero_old).tolist()

    checks = {
        "actual_reader_appends_agree_after_both_arm_orders": paths[0]["final_relations"] == paths[1]["final_relations"],
        "reader_adds_two_edges_and_one_extra_cycle": all(p["new_edges"] == [("x", "r"), ("y", "r")] and (p["old_cycle_rank"], p["final_cycle_rank"]) == (1, 2) for p in paths),
        "old_question_is_available_at_reader_not_either_arm": all(p["full_old_support_in_reader_past"] and p["neither_arm_can_read_full_support"] for p in paths),
        "old_and_extra_holonomies_are_independent_gauge_cycles": resource.archive.rank_mod3(CYCLES.tolist()) == 2 and bool(np.all(boundary @ CYCLES.T % 3 == 0)) and gauge_zero,
        "all_old_basis_states_belong_to_one_record_branch": partition_complete,
        "retained_dilation_columns_are_orthogonal_and_normalized": sparse_support_injective and exact_column_norm == 1,
        "append_and_old_read_factorize_on_all_output_labels": branch_factorization,
        "non_Haar_witness_preserves_all_probability": abs(sum(branch_probabilities) - 1) < TOL,
        "new_edge_state_unchanged_in_every_conditioned_branch": conditional_new_residual < TOL and float(np.max(np.abs(new_reduced - fresh))) < TOL,
        "Haar_old_record_and_joint_cycle_histograms_are_uniform": bool(np.all(histogram_h == 729)) and bool(np.all(histogram_hk == 6561)),
        "old_unread_backaction_is_not_false_bare_projectivity": old_unread_purity == F(1, 9) and abs(old_unread_distance - 8 / 9) < TOL,
        "named_pointer_is_independent_of_arm_birth_order": birth_pointer_failures == 0,
        "graph_and_internal_chart_covariance_pass": all(c["old_read_stays_old_with_pointer_relabeling"] for c in chart["graph_charts"]) and chart["internal_covariance_failures"] == 0,
        "extra_cycle_shift_coherence_survives_old_only_publication": all(abs(s["old_only_read_expectation"] - 1) < TOL for s in shifts),
        "overpublication_control_dephases_new_memory": float(np.max(np.abs(over_reduced - expected_over))) < TOL and abs(float(np.trace(over_reduced @ over_reduced)) - 1 / 9) < TOL and all(abs(s["both_cycles_read_expectation"]) < TOL for s in shifts),
        "all_new_edge_assignments_have_distinct_supported_incidence_increments": len(increments) == 81,
        "premature_one_arm_read_has_explicit_counterexample": premature_witness == [[0, 0], [1, 0]],
    }
    sources = {}
    for stem in ("support_all_causet_edge_haar_state_gate", "support_rank_one_closure_publication_process_gate"):
        path = HERE / (stem + ".json")
        data = json.loads(path.read_text(encoding="utf-8"))
        sources[stem] = {"stored_pass": data["all_tests_pass"], "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    checks["stored_input_certificates_pass"] = all(s["stored_pass"] for s in sources.values())
    payload = {
        "status": "conditional native append/read protocol; not adopted; no new prediction identifier",
        "sources": sources, "geometry": paths,
        "dimensions": {"old_archive": 6561, "new_edges": 81, "child_archive": 531441, "pointer": 9},
        "all_native_old_assignments": len(old_codes), "all_native_child_assignments": 9 ** 6,
        "scalar_gauge_potentials": len(gauge_potentials),
        "old_record_Haar_probabilities": [str(F(int(count), 6561)) for count in histogram_h],
        "non_Haar_branch_probabilities": branch_probabilities,
        "conditional_new_state_residual": conditional_new_residual,
        "old_unread_Haar_purity": str(old_unread_purity),
        "old_unread_Haar_trace_distance": old_unread_distance,
        "new_edge_purity_old_only_read": float(np.trace(new_reduced @ new_reduced).real),
        "new_edge_purity_overpublication": float(np.trace(over_reduced @ over_reduced)),
        "shift_coherence_controls": shifts, "covariance": chart,
        "premature_read_witness": premature_witness,
        "checks": checks, "all_checks_pass": all(checks.values()),
    }
    (HERE / "support_joint_cycle_common_future_read_gate.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Native common-future read: {sum(checks.values())}/{len(checks)} checks")
    print(f"Conditioned fresh-state residual: {conditional_new_residual:.3e}")
    print(f"New-edge purity: old-only={payload['new_edge_purity_old_only_read']:.12f}, overpublication={payload['new_edge_purity_overpublication']:.12f}")
    print("Old unread purity:", old_unread_purity)
    print("Shift witness:", shifts[0])
    if not all(checks.values()):
        raise SystemExit("native common-future read failed")


if __name__ == "__main__":
    main()
