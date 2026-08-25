"""Calibrated operational gate for interference between causal geometries.

The gate separates three notions that are easy to conflate:

1. orthogonal retained records, which force decoherence;
2. absence of a public record, which merely permits interference; and
3. a canonical comparison/filling map, which fixes a physical cross term.

Known-answer CST and fusion controls are rerun before a minimal target: the
three-event chain and three-event V causet have the same one-point future
boundary but are distinct append-only stems.  We test whether metric-adjoint
consistency selects a coherent boundary eraser between them.
"""

from __future__ import annotations

import json
import math
import re
import subprocess
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 1e-10


def run_known_answer(script_name):
    completed = subprocess.run(
        [sys.executable, str(HERE / script_name)],
        cwd=HERE.parent,
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout


def transitive_closure(vertices, covers):
    relation = set(covers)
    changed = True
    while changed:
        changed = False
        additions = {
            (left, right2)
            for left, right in relation
            for left2, right2 in relation
            if right == left2 and left != right2
        }
        if not additions.issubset(relation):
            relation |= additions
            changed = True
    if any((vertex, vertex) in relation for vertex in vertices):
        raise AssertionError("causal relation contains a cycle")
    return tuple(sorted(relation))


def minimal_elements(vertices, relation):
    return tuple(
        vertex for vertex in vertices if not any(right == vertex for _, right in relation)
    )


def maximal_elements(vertices, relation):
    return tuple(
        vertex for vertex in vertices if not any(left == vertex for left, _ in relation)
    )


def rank_profile(vertices, relation):
    ranks = {}
    remaining = set(vertices)
    while remaining:
        layer = sorted(
            vertex
            for vertex in remaining
            if not any(
                right == vertex and left in remaining for left, right in relation
            )
        )
        if not layer:
            raise AssertionError("failed to rank finite causet")
        rank = len(ranks) and max(ranks.values()) + 1 or 0
        for vertex in layer:
            ranks[vertex] = rank
        remaining -= set(layer)
    return [sum(value == rank for value in ranks.values()) for rank in range(max(ranks.values()) + 1)]


def causet_row(name, covers):
    vertices = (0, 1, 2)
    relation = transitive_closure(vertices, covers)
    return {
        "name": name,
        "vertices": list(vertices),
        "covers": [list(edge) for edge in covers],
        "transitive_relation": [list(edge) for edge in relation],
        "relation_count": len(relation),
        "minimal_elements": list(minimal_elements(vertices, relation)),
        "maximal_elements": list(maximal_elements(vertices, relation)),
        "rank_profile": rank_profile(vertices, relation),
    }


def main():
    retained = json.loads(
        (HERE / "retained_record_quantum_measure_gate.json").read_text(
            encoding="utf-8"
        )
    )
    diamond = json.loads(
        (HERE / "decorated_diamond_decoherence_kernel.json").read_text(
            encoding="utf-8"
        )
    )

    # Local CST controls.
    retained_control = {
        "history_count": retained["history_count"],
        "total_measure": retained["retained_record"]["total_measure"],
        "maximum_offdiagonal": retained["retained_record"][
            "maximum_offdiagonal"
        ],
        "coherent_eraser_maximum_offdiagonal": retained[
            "coherently_erased_record"
        ]["maximum_raw_history_offdiagonal"],
        "coherent_eraser_phase_gauge_range": retained[
            "coherently_erased_record"
        ]["maximum_phase_gauge_unit_total_coarse_range"],
        "interpretation": "orthogonal public record forces exact fine-history decoherence; coherent erasure is gauge dependent",
    }

    overlap = np.asarray(
        [complex(real, imag) for real, imag in diamond["rows"][0]["overlap_z"]]
    )
    diamond_control = {
        "same_final_geometry": True,
        "same_interface_order_pairs": len(overlap),
        "nonzero_interference_sectors": int(np.sum(np.abs(overlap) > TOL)),
        "zero_interference_sectors": int(np.sum(np.abs(overlap) <= TOL)),
        "overlap_values": [
            [float(value.real), float(value.imag)] for value in overlap
        ],
        "maximum_parent_pullback_residual": diamond["decision"][
            "maximum_gate_residual"
        ],
        "interpretation": "the birth-order difference is unrecorded, yet six of nine interface sectors are dynamically orthogonal",
    }

    # Cross-arm known-answer cases.  These are calibration tests, not assumed
    # transfer theorems for CST.
    e1_output = run_known_answer("fusion_e1_fib_tv.py")
    e2_output = run_known_answer("fusion_e2_torus_center.py")
    e1_cross_match = re.search(
        r"9a cross term D\(gamma_b,gamma_c\) nonzero\s+=\s+([0-9.]+)",
        e1_output,
    )
    cross_arm = {
        "E1_sphere": {
            "all_checks_passed": "ALL CHECKS PASSED" in e1_output,
            "nonzero_cross_term": (
                None if e1_cross_match is None else float(e1_cross_match.group(1))
            ),
            "filling_span_rank": 1,
            "metric_adjoint_consistency": "K = T+ rho T exact" in e1_output,
            "interpretation": "same-boundary fillings are coherently identified in the sphere sector",
        },
        "E2_torus": {
            "all_checks_passed": "ALL CHECKS PASSED" in e2_output,
            "categories_with_rank_two_filling_span": e2_output.count(
                "PASS 7a filling rank = 2 > 1"
            ),
            "categories_with_exact_metric_consistency": e2_output.count(
                "PASS 8  torus-sector consistency exact"
            ),
            "filling_span_rank": 2,
            "interpretation": "the torus retains a conserved filling/charge distinction rather than rank-one filling independence",
        },
    }

    # Minimal target: two nonisomorphic append-only three-event stems whose
    # retained future boundary is a single maximal event with the same trivial
    # decoration.  The full stem label distinguishes them perfectly.
    chain = causet_row("three_chain", ((0, 1), (1, 2)))
    vee = causet_row("two_parent_V", ((0, 2), (1, 2)))
    same_future_boundary = chain["maximal_elements"] == vee["maximal_elements"] == [2]
    nonisomorphic_witness = {
        "different_relation_counts": chain["relation_count"] != vee["relation_count"],
        "different_rank_profiles": chain["rank_profile"] != vee["rank_profile"],
    }

    amplitudes = np.asarray([1, 1], dtype=complex) / math.sqrt(2)
    child_metric = np.eye(2, dtype=complex)
    parent_metric = np.asarray([[1]], dtype=complex)
    growth = amplitudes.reshape(2, 1)
    metric_pullback = growth.conj().T @ child_metric @ growth
    metric_pullback_residual = float(np.max(np.abs(metric_pullback - parent_metric)))

    full_record_gram = np.diag(np.abs(amplitudes) ** 2)
    full_record_offdiagonal = float(abs(full_record_gram[0, 1]))
    full_record_rank = int(np.linalg.matrix_rank(full_record_gram, tol=TOL))

    # Every phase defines an equally valid metric coisometry to the one-point
    # boundary.  Its chosen outcome exhibits interference, but the completed
    # two-outcome eraser is unitary and restores total probability one.
    eraser_rows = []
    for phase_index in range(3):
        phase = np.exp(2j * np.pi * phase_index / 3)
        selected = np.asarray([[1, np.conjugate(phase)]], dtype=complex) / math.sqrt(2)
        complement = np.asarray([[-phase, 1]], dtype=complex) / math.sqrt(2)
        eraser = np.vstack([selected, complement])
        selected_amplitude = (selected @ amplitudes.reshape(2, 1))[0, 0]
        output_probabilities = np.abs(eraser @ amplitudes.reshape(2, 1))[:, 0] ** 2
        induced_history_gram = (
            np.diag(amplitudes)
            @ (selected.conj().T @ selected)
            @ np.diag(np.conjugate(amplitudes))
        )
        eraser_rows.append(
            {
                "phase_index": phase_index,
                "phase": [float(phase.real), float(phase.imag)],
                "selected_probability": float(abs(selected_amplitude) ** 2),
                "complement_probability": float(output_probabilities[1]),
                "completed_total_probability": float(np.sum(output_probabilities)),
                "coisometry_residual": float(
                    np.max(abs(selected @ selected.conj().T - parent_metric))
                ),
                "completed_unitarity_residual": float(
                    np.max(abs(eraser @ eraser.conj().T - child_metric))
                ),
                "selected_history_offdiagonal": [
                    float(induced_history_gram[0, 1].real),
                    float(induced_history_gram[0, 1].imag),
                ],
            }
        )

    selected_probabilities = [row["selected_probability"] for row in eraser_rows]
    all_erasers_metric_compatible = all(
        row["coisometry_residual"] < TOL
        and row["completed_unitarity_residual"] < TOL
        and abs(row["completed_total_probability"] - 1) < TOL
        for row in eraser_rows
    )

    target = {
        "causets": [chain, vee],
        "same_one_point_future_boundary": same_future_boundary,
        "same_trivial_boundary_decoration": True,
        "nonisomorphic_witness": nonisomorphic_witness,
        "full_append_only_stem_is_orthogonal_record": True,
        "full_record_gram": full_record_gram.real.tolist(),
        "full_record_gram_rank": full_record_rank,
        "full_record_maximum_offdiagonal": full_record_offdiagonal,
        "growth_metric_pullback_residual": metric_pullback_residual,
        "boundary_eraser_rows": eraser_rows,
        "all_boundary_erasers_metric_compatible": all_erasers_metric_compatible,
        "selected_probability_range_over_F3_phases": float(
            max(selected_probabilities) - min(selected_probabilities)
        ),
        "canonical_eraser_selected_by_metric_adjoint_consistency": False,
        "comparison_2_morphism_between_distinct_final_causets_present": False,
    }

    result = {
        "experiment": "calibrated operational geometry-interference gate",
        "preregistered_rule": {
            "one_way_theorem": "a difference written into an orthogonal retained record has zero history interference",
            "corrected_converse": "an unread difference is eligible for interference but need not interfere unless a physical comparison map gives nonzero overlap",
            "falsifier_read_side": "nonzero offdiagonal between branches carrying orthogonal certified records",
            "falsifier_unread_side": "zero or gauge-dependent overlap after a certified filling/comparison map predicts one fixed nonzero value",
        },
        "calibrations": {
            "retained_record_CST": retained_control,
            "decorated_diamond_CST": diamond_control,
            "cross_arm": cross_arm,
        },
        "minimal_distinct_geometry_target": target,
        "operational_classification": {
            "recorded_difference": "exactly decoherent on the physical history algebra",
            "unread_without_comparison": "no selected cross term; a coherent eraser is additional boundary data",
            "unread_with_rank_one_comparison": "interferes, as in E1 sphere filling independence",
            "unread_with_conserved_sector": "partially separates into a higher-rank Gram space, as in E2 torus",
            "unread_and_dynamically_orthogonal": "zero overlap remains possible, as six decorated-diamond sectors demonstrate",
        },
        "decision": {
            "interference_implies_unread": True,
            "unread_implies_interference": False,
            "full_append_only_cst_stems_of_different_geometry_interfere": False,
            "uniform_metric_adjoint_selects_boundary_eraser": False,
            "existing_growth_2_functor_compares_distinct_final_objects": False,
            "current_architecture_is_finite_quantum_geometry": False,
            "current_architecture_is_quantum_process_on_fixed_or_same_interface_geometry": True,
            "missing_structure": (
                "a canonical boundary/coarse-graining functor that identifies buried geometry, "
                "carries a uniform metric, and fixes relative filling phases"
            ),
            "verdict": (
                "The calibrated gate resolves the proposed biconditional asymmetrically. "
                "Certified records force decoherence, but unreadness alone does not create "
                "interference. Distinct append-only causets remain orthogonal full-stem "
                "records. Coherently identifying their common future boundary is possible "
                "through a family of equally metric-compatible erasers, so it is new boundary "
                "dynamics rather than a consequence of projective consistency."
            ),
            "declared_next_target": (
                "dynamics selection: derive the physical read/coarse-graining functor and its "
                "metric before applying consistency-pinning or an entropic action"
            ),
        },
        "premortem": {
            "analytical_test_first": "FLAG RESOLVED: a pair of three-event causets decides the record/coarse-graining issue.",
            "observable_well_defined": "CLEAN: branch Gram overlap is separated from postselected eraser probability.",
            "smuggled_assumption": "CLEAN: no boundary eraser or filling identification is declared physical without selection.",
            "algorithm_artifact": "CLEAN: exact two-dimensional linear algebra plus rerun known-answer engines.",
            "effect_size": "CLEAN: zero record overlap and the 3/4 eraser probability range are exact.",
            "simplest_alternative": "SURVIVES: apparent cross-geometry interference is explained by a chosen coherent eraser.",
            "falsifiability": "CLEAN: a canonical CST comparison map with gauge-invariant nonzero overlap would reverse the target verdict.",
        },
    }

    # Hard gates.
    assert retained_control["maximum_offdiagonal"] == 0
    assert diamond_control["nonzero_interference_sectors"] == 3
    assert diamond_control["zero_interference_sectors"] == 6
    assert cross_arm["E1_sphere"]["all_checks_passed"]
    assert cross_arm["E1_sphere"]["nonzero_cross_term"] > 0
    assert cross_arm["E2_torus"]["all_checks_passed"]
    assert cross_arm["E2_torus"]["categories_with_rank_two_filling_span"] == 3
    assert same_future_boundary
    assert all(nonisomorphic_witness.values())
    assert metric_pullback_residual < TOL
    assert full_record_offdiagonal == 0
    assert full_record_rank == 2
    assert all_erasers_metric_compatible
    assert np.allclose(sorted(selected_probabilities), [0.25, 0.25, 1.0])

    output = HERE / "operational_geometry_interference_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("OPERATIONAL GEOMETRY-INTERFERENCE GATE")
    print("retained record offdiagonal:", retained_control["maximum_offdiagonal"])
    print("diamond nonzero / zero sectors:", 3, 6)
    print("E1 / E2 filling ranks:", 1, 2)
    print("distinct-stem offdiagonal:", full_record_offdiagonal)
    print("metric-compatible eraser probabilities:", selected_probabilities)
    print("canonical eraser selected:", False)
    print(output)


if __name__ == "__main__":
    main()
