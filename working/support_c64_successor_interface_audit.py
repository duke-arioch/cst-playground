"""Audit C64's existing maps on siblings versus one serial successor.

No new coefficients, adopted dynamics, or theorem identifier.  The naive
serial reuse is a deliberately tested candidate, NOT something C64 claims.
The sibling reuse is a conditional control, not an autonomous growth law.
"""
from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

import support_occasional_observer_future_append_square_gate as source

HERE = Path(__file__).resolve().parent
BASE = ("a", "b", *(f"t{i}" for i in source.TOPS))
BEFORE_G = BASE + ("o", "x")
IDENTITY = np.eye(source.DIMENSION, dtype=complex)
TOL = 2e-12


def parent(linked):
    cell = source.actual_append_square(0, linked)
    return BEFORE_G + ("g",), {tuple(pair) for pair in cell["final_relations"]}


def append_attempt(linked, h_linked, descendant):
    elements, relations = parent(linked)
    precursor = set(BASE) | {"o"}
    if descendant:
        precursor.add("g")
    if h_linked:
        precursor.add("x")
    try:
        _, updated = source.append_event(elements, relations, "h", precursor)
    except AssertionError as error:
        return {"legal": False, "reason": str(error)}
    return {
        "legal": True,
        "observer_record_in_h_past": ("o", "h") in updated,
        "old_base_in_h_past": all((event, "h") in updated for event in BASE),
        "anchor_in_h_past": ("x", "h") in updated,
        "g_in_h_past": ("g", "h") in updated,
    }


def roots(mechanism, record):
    if mechanism == "coherent":
        effect, _ = source.coherent_geometry_effect(0)
        return (source.positive_square_root(IDENTITY - effect),
                source.positive_square_root(effect))
    q = source.Q_NO_RECORD if record == 0 else (
        source.Q_IN if 0 in source.SUPPORTS[record - 1] else source.Q_OUT
    )
    return np.sqrt(1 - q) * IDENTITY, np.sqrt(q) * IDENTITY


def composition(mechanism, hazard):
    total = np.zeros_like(IDENTITY)
    legal = np.zeros_like(IDENTITY)
    forbidden = np.zeros_like(IDENTITY)
    sibling_commutator = 0.0
    first_stage_factorization_residual = 0.0
    global_output = source.coherent_global_output if mechanism == "coherent" else source.feedback_global_output
    for vector in IDENTITY:
        direct = global_output(vector, hazard, 0)
        factored = np.zeros_like(direct)
        for record, observer in enumerate(source.observation_kraus(hazard)):
            for outcome, root in enumerate(roots(mechanism, record)):
                factored[:, record, outcome] = root @ observer @ vector
        first_stage_factorization_residual = max(
            first_stage_factorization_residual, source.max_abs(direct - factored)
        )
    # Keep each observer outcome, each first geometry outcome, and each
    # proposed next outcome: 16 * 2 * 2 = 64 paths, no postselection.
    for record, observer in enumerate(source.observation_kraus(hazard)):
        branch_roots = roots(mechanism, record)
        for first, second in itertools.product((0, 1), repeat=2):
            path = branch_roots[second] @ branch_roots[first] @ observer
            effect = path.conj().T @ path
            total += effect
            if first == 1 and second == 0:
                forbidden += effect
            else:
                legal += effect
            opposite = branch_roots[first] @ branch_roots[second] @ observer
            sibling_commutator = max(sibling_commutator, source.max_abs(path - opposite))
    vector = np.ones(source.DIMENSION) / np.sqrt(source.DIMENSION)
    weight = float(np.vdot(vector, forbidden @ vector).real)
    return {
        "mechanism": mechanism,
        "hazard": hazard,
        "retained_paths": 64,
        "source_first_stage_factorization_residual": first_stage_factorization_residual,
        "complete_abstract_instrument_residual": source.max_abs(total - IDENTITY),
        "forbidden_serial_weight_uniform_input": weight,
        "legal_serial_weight_uniform_input": float(np.vdot(vector, legal @ vector).real),
        "forbidden_effect_minimum_eigenvalue": float(np.linalg.eigvalsh(forbidden).min()),
        "deficit_identity_residual": source.max_abs(legal + forbidden - IDENTITY),
        "sibling_branch_map_commutator_residual": sibling_commutator,
        "predicted_forbidden_weight": (0.09 + (52 / 375) * hazard)
            if mechanism == "coherent" else 0.24 - 0.08 * hazard,
    }


def sibling_square(first, second):
    elements, final = parent(False)
    base_relations = {(a, b) for a, b in final if a != "g" and b != "g"}
    precursors = {
        "g": set(BASE) | {"o"} | ({"x"} if first else set()),
        "h": set(BASE) | {"o"} | ({"x"} if second else set()),
    }
    endpoints = []
    for order in (("g", "h"), ("h", "g")):
        current, relation = BEFORE_G, base_relations
        for event in order:
            current, relation = source.append_event(current, relation, event, precursors[event])
        endpoints.append(relation)
    return endpoints[0] == endpoints[1]


def main():
    source_stem = "support_occasional_observer_future_append_square_gate"
    cert_path = HERE / (source_stem + ".json")
    cert = json.loads(cert_path.read_text(encoding="utf-8"))
    serial = [dict(g_linked=bool(g), h_linked=bool(h), **append_attempt(g, h, True))
              for g, h in itertools.product((0, 1), repeat=2)]
    siblings = [dict(g_linked=bool(g), h_linked=bool(h), **append_attempt(g, h, False))
                for g, h in itertools.product((0, 1), repeat=2)]
    rows = [composition(mechanism, hazard)
            for mechanism in ("coherent", "feedback") for hazard in source.HAZARDS]

    # Localization diagnostic: WITHOUT an inherited anchor pointer, the
    # unlinked g precursor B+o is invariant under all S6 top permutations.
    # Family covariance E_j -> E_pi(j) does not make E_j invariant there.
    swap = (1, 0, 2, 3, 4, 5)
    permutation = source.permutation_matrix(swap)
    effect, _ = source.coherent_geometry_effect(0)
    moved_effect, _ = source.coherent_geometry_effect(1)
    diagonal = source.diagonal_geometry_effect(0)
    coherent_defect = source.max_abs(permutation @ effect @ permutation.T - effect)
    feedback_defect = source.max_abs(permutation @ diagonal @ permutation.T - diagonal)
    family_residual = source.max_abs(permutation @ effect @ permutation.T - moved_effect)
    anchor_fixing_residual = 0.0
    for tail in itertools.permutations(range(1, 6)):
        p = source.permutation_matrix((0,) + tail)
        anchor_fixing_residual = max(anchor_fixing_residual, source.max_abs(p @ effect @ p.T - effect))
    full_past_controls = []
    for linked in (False, True):
        elements, relations = parent(linked)
        _, updated = source.append_event(elements, relations, "h", set(elements))
        full_past_controls.append(all((event, "h") in updated for event in elements))

    checks = {
        "source_certificate_passes": bool(cert["all_tests_pass"]),
        "branch_factorization_matches_source_dilations_on_entire_basis": all(row["source_first_stage_factorization_residual"] < TOL for row in rows),
        "serial_menu_has_three_legal_paths_not_four": [row["legal"] for row in serial] == [True, True, False, True],
        "all_legal_serial_targets_contain_old_support_and_observer": all(row["old_base_in_h_past"] and row["observer_record_in_h_past"] for row in serial if row["legal"]),
        "abstract_reuse_is_complete_on_all_record_branches": all(row["complete_abstract_instrument_residual"] < TOL for row in rows),
        "naive_serial_reuse_assigns_positive_weight_to_impossible_geometry": all(row["forbidden_effect_minimum_eigenvalue"] > 0.08 for row in rows),
        "dropping_impossible_branch_is_trace_decreasing": all(row["deficit_identity_residual"] < TOL and row["legal_serial_weight_uniform_input"] < 1 - TOL for row in rows),
        "forbidden_weights_match_analytic_formulas": all(abs(row["forbidden_serial_weight_uniform_input"] - row["predicted_forbidden_weight"]) < TOL for row in rows),
        "sibling_reuse_has_four_legal_refoliating_poset_squares": all(row["legal"] for row in siblings) and all(sibling_square(g, h) for g, h in itertools.product((0, 1), repeat=2)),
        "same_context_sibling_branch_maps_commute": all(row["sibling_branch_map_commutator_residual"] < TOL for row in rows),
        "topological_full_past_successor_exists_on_both_children": all(full_past_controls),
        "anchor_covariance_is_not_unpointed_precursor_invariance": coherent_defect > TOL and feedback_defect > TOL and family_residual < TOL,
        "marked_anchor_stabilizer_preserves_effect": anchor_fixing_residual < TOL,
    }
    payload = {
        "title": "C64 one-successor interface audit",
        "scope": "bounded source audit and deliberately naive reuse controls; no adopted extension or new theorem ID",
        "source": {"certificate": cert_path.name,
                   "certificate_sha256": hashlib.sha256(cert_path.read_bytes()).hexdigest(),
                   "implementation_sha256": hashlib.sha256((HERE / (source_stem + ".py")).read_bytes()).hexdigest()},
        "serial_successor_targets": serial,
        "sibling_targets": siblings,
        "composition_rows": rows,
        "anchor_localization_without_pointer": {
            "coherent_fixed_anchor_swap_defect": coherent_defect,
            "published_membership_fixed_anchor_swap_defect": feedback_defect,
            "simultaneous_anchor_covariance_residual": family_residual,
            "anchor_fixing_S5_residual": anchor_fixing_residual,
            "caveat": "diagnoses unpointed precursor interpretation only; a supplied causal pointer or joint regional instrument is a different declared implementation",
        },
        "missing_source_interfaces": [
            "context update specifying whether the old x-versus-future question stays pending, is consumed, or is replaced",
            "location and transport of anchor j, not merely causal availability of support record T",
            "second-parent CP branch family with domain/codomain and physical retained-record identifications",
            "eligibility/support rule and covariance for those updated contexts",
        ],
        "checks": checks,
        "all_checks_pass": all(checks.values()),
    }
    output = HERE / "support_c64_successor_interface_audit.json"
    output.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Audit checks: {sum(checks.values())}/{len(checks)}")
    for row in rows:
        print(f"{row['mechanism']} p={row['hazard']}: invalid serial weight={row['forbidden_serial_weight_uniform_input']:.9f}")
    print(f"Anchor defects: coherent={coherent_defect:.9f}, published={feedback_defect:.9f}")
    if not all(checks.values()):
        raise SystemExit("C64 successor interface audit failed")


if __name__ == "__main__":
    main()
