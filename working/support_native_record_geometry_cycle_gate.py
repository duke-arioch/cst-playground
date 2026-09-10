"""Conditional native record -> geometry -> unread cycle protocol.

Prescribed three-slot menu, not an autonomous/all-child growth law.
Record-controlled geometry statistics are classical feedback. No QG claim.
"""
from __future__ import annotations

from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

import support_sequential_relative_holonomy_read_gate as sequential

HERE = Path(__file__).resolve().parent
first = sequential.first
resource = first.resource
TOL = 4e-12


def past_tuple(vertices, relations):
    return tuple(sum(1 << j for j, u in enumerate(vertices) if (u, v) in relations)
                 for v in vertices)


def build(branch, arm_order=("u", "v"), spectator=False):
    vertices = ("a", "b", "x", "y", "r", "s")
    relations = set(map(tuple, sequential.geometry()[0]["final_relations"]))
    base = set(vertices)
    if spectator:
        vertices, relations = resource.poset.append_event(vertices, relations, "z", set())
    initial_edges = resource.covers(vertices, relations)
    rows = []
    for index, event in enumerate((*arm_order, "w")):
        if index == 0 or (index == 1 and branch == "fork"):
            precursor = base
        elif index == 1:
            precursor = base | {arm_order[0]}
        else:
            precursor = base | set(arm_order)
        parent = past_tuple(vertices, relations)
        mask = sum(1 << j for j, v in enumerate(vertices) if v in precursor)
        assert mask in resource.archive.downsets(parent)
        vertices, relations = resource.poset.append_event(vertices, relations, event, precursor)
        row = resource.archive.transition_row(parent, mask, past_tuple(vertices, relations))
        rows.append({"event": event, "precursor": sorted(precursor), **row})
    edges = resource.covers(vertices, relations)
    return {"vertices": vertices, "relations": sorted(relations),
            "new_edges": sorted(edges - initial_edges),
            "edge_count": len(edges), "relation_count": len(relations),
            "cycle_rank": resource.beta(vertices, edges), "appends": rows,
            "records_in_every_newborn_past": all((r, e) in relations for r in ("r", "s") for e in ("u", "v", "w"))}


def main():
    chain, fork = build("chain"), build("fork")
    swapped = build("fork", ("v", "u"))
    spectator = {b: build(b, spectator=True) for b in ("chain", "fork")}
    pairs = np.array(list(itertools.product(range(9), repeat=2)))
    h, k = first.GROUP[pairs[:, 0]], first.GROUP[pairs[:, 1]]
    p = np.where(pairs[:, 0] == 0, 4 / 5, 1 / 5)
    coeff = np.stack((np.sqrt(p), np.sqrt(1 - p)))
    dims = (9 ** len(chain["new_edges"]), 9 ** len(fork["new_edges"]))
    # Exact source/record labels are preserved; normalized edge preparations
    # are the only new archive factors. Distinct record input columns remain
    # orthogonal, so diagonal column norms certify the full isometry.
    column_norms = sum(d * (coeff[i] / np.sqrt(d)) ** 2 for i, d in enumerate(dims))
    completeness = float(np.max(np.abs(column_norms - 1)))
    rng = np.random.default_rng(81023)
    psi = rng.normal(size=(81, 3)) + 1j * rng.normal(size=(81, 3))
    psi /= np.linalg.norm(psi)
    outputs = [coeff[i, :, None, None] * psi[:, :, None]
               * np.ones((1, 1, d)) / np.sqrt(d) for i, d in enumerate(dims)]
    input_diag = np.sum(np.abs(psi) ** 2, axis=1)
    output_diag = sum(np.sum(np.abs(v) ** 2, axis=(1, 2)) for v in outputs)
    # A reference operation commutes with the archive/record instrument.
    unitary, _ = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))
    spectator_residual = 0.0
    for i, d in enumerate(dims):
        before = coeff[i, :, None, None] * (psi @ unitary.T)[:, :, None] / np.sqrt(d)
        after = np.einsum("ab,nbc->nac", unitary, outputs[i])
        spectator_residual = max(spectator_residual, float(np.max(np.abs(before - after))))
    geometry_prob = np.array([np.vdot(v, v).real for v in outputs])
    classical_prob = np.array([p @ input_diag, (1 - p) @ input_diag])

    chart_failures = 0
    for alpha, beta, gamma in itertools.product((1, 2), range(3), first.GROUP):
        new_k = first.gid((alpha * k + beta * h + gamma) % 3)
        permutation = 9 * pairs[:, 0] + new_k
        chart_failures += not np.array_equal(p[permutation], p)
    gl_failures = 0
    for matrix in first.publication.gl2():
        new_h = first.gid(h @ np.array(matrix).T % 3)
        gl_failures += not np.array_equal(p, np.where(new_h == 0, 4 / 5, 1 / 5))

    # Actual new fork edges: su,sv,uw,vw. One new gauge-invariant loop.
    assert set(fork["new_edges"]) == {("s", "u"), ("s", "v"), ("u", "w"), ("v", "w")}
    edges = ((0, 1), (0, 2), (1, 3), (2, 3))
    cycle = np.array([1, -1, 1, -1])
    boundary = np.zeros((4, 4), dtype=int)
    for j, (a, b) in enumerate(edges):
        boundary[j, a], boundary[j, b] = 1, -1
    assignments = np.array(list(itertools.product(range(9), repeat=4)))
    values = first.GROUP[assignments]
    ell = first.gid(np.einsum("e,nec->nc", cycle, values) % 3)
    counts = np.bincount(ell, minlength=9)
    # Condition on BOTH earlier fork-arm edge values; cap Haar labels still
    # supply all nine loop values uniformly, rather than merely a uniform
    # unconditional histogram inherited from earlier state correlations.
    conditional_counts = np.array([np.bincount(ell[i:i + 81], minlength=9)
                                   for i in range(0, 6561, 81)])
    shifts = []
    for shift in first.GROUP[1:]:
        changed = assignments.copy()
        changed[:, 2] = first.gid((values[:, 2] + shift) % 3)
        destination = changed @ np.array([729, 81, 9, 1])
        shifts.append({"shift": shift.tolist(),
                       "unread_Haar_expectation": F(len(set(destination.tolist())), 6561),
                       "after_optional_loop_publication": F(int(np.count_nonzero(ell[destination] == ell)), 6561),
                       "expected_loop_translation": bool(np.array_equal(ell[destination], first.gid((first.GROUP[ell] + shift) % 3)))})
    # A separate OPTIONAL faithful loop copy, not part of the geometry rule.
    copy = np.zeros((6561, 9))
    copy[np.arange(6561), ell] = 1 / 81
    pointer = copy.T @ copy
    optional_purity = float(np.trace(pointer @ pointer))
    haar_chain = F(1, 9) * F(4, 5) + F(8, 9) * F(1, 5)
    haar_fork = 1 - haar_chain
    biased_fork = haar_fork * dims[1] / (haar_chain * dims[0] + haar_fork * dims[1])
    # Removing the response contrast leaves both legal branches: no law
    # selection can be inferred from archive support or cycle cardinality.
    null_coeff = np.sqrt(np.full((2, 81), 0.5))
    source_path = HERE / "support_sequential_relative_holonomy_read_gate.json"
    source = json.loads(source_path.read_text(encoding="utf-8"))
    appends = chain["appends"] + fork["appends"]
    checks = {
        "stored_sequential_source_certificate_passes": bool(source["all_checks_pass"]),
        "both_options_see_both_located_records": chain["records_in_every_newborn_past"] and fork["records_in_every_newborn_past"],
        "equal_vertex_count_distinct_unlabeled_geometries": len(chain["vertices"]) == len(fork["vertices"]) == 9 and chain["relation_count"] != fork["relation_count"],
        "chain_adds_three_edges_and_no_cycle": len(chain["new_edges"]) == 3 and chain["cycle_rank"] == 2,
        "fork_adds_four_edges_and_one_cycle": len(fork["new_edges"]) == 4 and fork["cycle_rank"] == 3,
        "fork_cycle_is_created_at_cap_not_either_arm": [a["fresh_cycle_rank"] for a in fork["appends"]] == [0, 0, 1],
        "both_fork_birth_orders_have_same_endpoint": fork["relations"] == swapped["relations"] and fork["new_edges"] == swapped["new_edges"],
        "disconnected_spectator_changes_neither_precursors_nor_motif": all(spectator[b]["new_edges"] == obj["new_edges"] and spectator[b]["appends"][-1]["precursor"] == obj["appends"][-1]["precursor"] for b, obj in (("chain", chain), ("fork", fork))),
        "all_six_appends_preserve_old_edges_and_incidence_support": all(a["old_edges_persist"] and a["new_edges_are_exact_precursor_maximal_star"] and a["new_star_incidence_rank"] == a["new_edge_count"] for a in appends),
        "archive_preparation_normalizes_separately_in_each_geometry": all(a["normalized_Haar_fiber_mass"] == 1 for a in appends) and dims == (729, 6561),
        "native_record_branch_map_is_complete": completeness < TOL,
        "all_old_record_diagonal_probabilities_are_preserved": float(np.max(np.abs(output_diag - input_diag))) < TOL,
        "arbitrary_entangled_reference_commutes_with_instrument": spectator_residual < TOL,
        "geometry_statistics_equal_classical_record_feedback": float(np.max(np.abs(geometry_prob - classical_prob))) < TOL,
        "all_54_relative_charts_preserve_response": chart_failures == 0,
        "all_48_internal_linear_charts_preserve_response": gl_failures == 0 and len(first.publication.gl2()) == 48,
        "fresh_loop_is_vertex_gauge_invariant": bool(np.all(cycle @ boundary == 0)),
        "all_6561_fork_cochains_give_uniform_loop_fibers": bool(np.all(counts == 729)),
        "cap_preparation_is_uniform_even_conditioned_on_both_arm_labels": bool(np.all(conditional_counts == 9)),
        "fresh_loop_shift_coherence_survives_old_record_feedback": all(s["unread_Haar_expectation"] == 1 and s["expected_loop_translation"] for s in shifts),
        "optional_new_loop_read_removes_that_coherence": all(s["after_optional_loop_publication"] == 0 for s in shifts) and abs(optional_purity - 1 / 9) < TOL,
        "chosen_Haar_response_is_four_fifteenths_vs_eleven_fifteenths": (haar_chain, haar_fork) == (F(4, 15), F(11, 15)),
        "raw_archive_multiplicity_control_changes_the_law": biased_fork == F(99, 103) and biased_fork != haar_fork,
        "blind_response_is_also_normalized_no_parameter_selection": bool(np.max(np.abs(np.sum(null_coeff ** 2, axis=0) - 1)) < TOL),
    }
    payload = {"status": "conditional native-record finite geometry protocol; not adopted; no new prediction ID",
               "source_certificate_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
               "geometry": {"chain": chain, "fork": fork}, "archive_extension_dimensions": dims,
               "response": {"P_chain_zero_R": "4/5", "P_chain_nonzero_R": "1/5", "uses_second_record": False},
               "Haar_probabilities": {"chain": haar_chain, "fork": haar_fork},
               "raw_multiplicity_biased_fork_control": biased_fork,
               "residuals": {"completeness": completeness, "retained_record_diagonals": float(np.max(np.abs(output_diag - input_diag))), "reference_commutation": spectator_residual, "classical_feedback": float(np.max(np.abs(geometry_prob - classical_prob)))},
               "fresh_loop_fiber_counts": counts.tolist(), "fresh_loop_shift_controls": shifts,
               "optional_loop_read_unread_purity": optional_purity,
               "checks": checks, "all_checks_pass": all(checks.values())}
    (HERE / "support_native_record_geometry_cycle_gate.json").write_text(json.dumps(payload, indent=2, default=resource.archive.serializable), encoding="utf-8")
    print(f"Native record geometry/cycle protocol: {sum(checks.values())}/{len(checks)} checks")
    print("Haar geometry probabilities:", payload["Haar_probabilities"])
    print("Residuals:", payload["residuals"])
    for name, passed in checks.items():
        if not passed:
            print("FAILED:", name)
    if not all(checks.values()):
        raise SystemExit("native record geometry/cycle gate failed")


if __name__ == "__main__":
    main()
