"""Finite Weyl/incidence braid search for the marked Hesse sewing square.

The passive record-only interchanger failed.  This gate permits a system action,
but only from the symmetry data already certified for the theta/Hesse core:

* independent magnetic translations of the two Z3^2 cycle coordinates;
* the six theta-path basis changes, acting diagonally on both coordinates; and
* the causal top-exchange incidence map.

For every such monomial system unitary W that stabilizes both marked endpoint
effects, the joint record unitary U is optimized exhaustively by Procrustes in

    A_i = W sum_j B_j U_ji.

No arbitrary full-space unitary is fitted.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import hesse_geometry_comparison_gate as hesse  # noqa: E402
import hesse_marked_core_sewing_gate as first_gate  # noqa: E402
import hesse_marked_core_stinespring_gate as stinespring  # noqa: E402
import hesse_unsharp_extension_gate as unsharp  # noqa: E402


MOD = 3
TOL = 1.0e-9


def max_abs(value):
    return float(np.max(np.abs(value)))


def json_default(value):
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(f"cannot serialize {type(value).__name__}")


def monomial_data(operator):
    """Return mapping, phases for U|old> = phase[old]|mapping[old]>."""
    magnitude = np.abs(operator)
    mapping = np.argmax(magnitude, axis=0)
    phases = operator[mapping, np.arange(operator.shape[1])]
    residual = max_abs(
        magnitude - hesse.permutation_matrix(mapping).real
    )
    if residual > TOL or max_abs(np.abs(phases) - 1.0) > TOL:
        raise AssertionError("candidate is not monomial")
    return np.asarray(mapping, dtype=int), np.asarray(phases, dtype=complex)


def monomial_matrix(mapping, phases):
    operator = np.zeros((len(mapping), len(mapping)), dtype=complex)
    operator[mapping, np.arange(len(mapping))] = phases
    return operator


def compose_monomials(left, right):
    """Data for left @ right."""
    map_l, phase_l = left
    map_r, phase_r = right
    return map_l[map_r], phase_r * phase_l[map_r]


def kron_monomials(first, second):
    map_a, phase_a = first
    map_b, phase_b = second
    size_b = len(map_b)
    mapping = np.asarray([
        map_a[a] * size_b + map_b[b]
        for a in range(len(map_a)) for b in range(size_b)
    ], dtype=int)
    phases = np.asarray([
        phase_a[a] * phase_b[b]
        for a in range(len(phase_a)) for b in range(len(phase_b))
    ], dtype=complex)
    return mapping, phases


def canonical_monomial_key(data):
    mapping, phases = data
    # Remove the physically irrelevant global phase before deduplication.
    normalized = phases / phases[0]
    rounded = tuple((round(float(value.real), 10), round(float(value.imag), 10))
                    for value in normalized)
    return tuple(mapping.tolist()), rounded


def magnetic_translation_symmetries(labels, comparison, shift, clock):
    label_to_index = {label: index for index, label in enumerate(labels)}
    symmetries = []
    effect = comparison.conj().T @ comparison
    for translation in labels:
        mapping = [
            label_to_index[((label[0] + translation[0]) % MOD,
                            (label[1] + translation[1]) % MOD)]
            for label in labels
        ]
        permutation = hesse.permutation_matrix(mapping)
        output = (
            np.linalg.matrix_power(shift, translation[0])
            @ np.linalg.matrix_power(clock, translation[1])
        )
        shifted = comparison @ permutation
        transported = output @ comparison
        phases = np.asarray([
            np.vdot(transported[:, column], shifted[:, column])
            / np.vdot(transported[:, column], transported[:, column])
            for column in range(9)
        ])
        # R P = W R D, hence P D* stabilizes E.
        symmetry = permutation @ np.diag(phases.conj())
        residual = max_abs(symmetry.conj().T @ effect @ symmetry - effect)
        if residual > TOL:
            raise AssertionError("magnetic translation failed its source covariance")
        symmetries.append((translation, monomial_data(symmetry)))
    return symmetries


def path_basis_symmetries(states, comparison):
    effect = comparison.conj().T @ comparison
    path_permutations = tuple(itertools.permutations(range(3)))
    h1_matrices = tuple(
        hesse.theta.induced_h1_matrix(permutation)
        for permutation in path_permutations
    )
    dual_matrices = tuple(
        hesse.theta.inverse_transpose_2x2(matrix) for matrix in h1_matrices
    )
    path_characters = ((1, 1), (0, 1), (0, 0))
    symmetries = []
    for index, matrix in enumerate(dual_matrices):
        output, _shift, residual = hesse.theta.find_intertwiner(
            path_characters, matrix
        )
        if output is None or residual > TOL:
            raise AssertionError("theta path change lacks its certified intertwiner")
        mapping = []
        for state in states:
            transformed = np.outer(output @ state, (output @ state).conj())
            distances = [
                max_abs(transformed - np.outer(target, target.conj()))
                for target in states
            ]
            mapping.append(int(np.argmin(distances)))
        permutation = hesse.permutation_matrix(mapping)
        transported = output @ comparison
        permuted = comparison @ permutation
        phases = np.asarray([
            np.vdot(permuted[:, column], transported[:, column])
            / np.vdot(permuted[:, column], permuted[:, column])
            for column in range(9)
        ])
        # O R = R P D, hence P D stabilizes E.
        symmetry = permutation @ np.diag(phases)
        source_residual = max_abs(symmetry.conj().T @ effect @ symmetry - effect)
        if source_residual > TOL:
            raise AssertionError("path-basis symmetry failed source covariance")
        symmetries.append((index, monomial_data(symmetry)))
    return symmetries


def conjugation_residual(effect, data):
    mapping, phases = data
    transported = (
        phases.conj()[:, None]
        * effect[np.ix_(mapping, mapping)]
        * phases[None, :]
    )
    return max_abs(transported - effect)


def left_apply_monomial(operator, data):
    mapping, phases = data
    result = np.zeros_like(operator)
    result[mapping, :] = phases[:, None] * operator
    return result


def procrustes_with_system(first, second, system_action):
    transformed = tuple(
        left_apply_monomial(operator, system_action) for operator in second
    )
    unitary, residual, unitary_check = stinespring.record_unitary_procrustes(
        first, transformed
    )
    return unitary, residual, unitary_check


def main():
    labels, states, shift, clock = hesse.hesse_states()
    comparison = np.column_stack(states) / np.sqrt(3.0)
    sharp_effect = comparison.conj().T @ comparison
    (_labels_check, sharp_check, top_swap,
     embedding, _intersection) = unsharp.build_geometry()
    if max_abs(sharp_effect - sharp_check) > TOL:
        raise AssertionError("source Hesse effects disagree")
    eta, reduced_d, _halmos = unsharp.optimal_reduced_d(sharp_effect)
    pair_target = unsharp.parent_effect(eta, sharp_effect)
    pair_effect = unsharp.child_effect_from_reduced(
        pair_target, reduced_d, top_swap, embedding
    )
    singleton = np.kron(sharp_effect, np.eye(9, dtype=complex))
    first, second = stinespring.path_kraus(singleton, pair_effect)

    translations = magnetic_translation_symmetries(
        labels, comparison, shift, clock
    )
    path_changes = path_basis_symmetries(states, comparison)
    top_swap_data = monomial_data(top_swap)

    candidates = {}
    for path_index, path_data in path_changes:
        diagonal_path = kron_monomials(path_data, path_data)
        for translation_g, magnetic_g in translations:
            for translation_h, magnetic_h in translations:
                independent_translation = kron_monomials(magnetic_g, magnetic_h)
                base = compose_monomials(diagonal_path, independent_translation)
                for swap_power in (0, 1):
                    data = base if swap_power == 0 else compose_monomials(
                        top_swap_data, base
                    )
                    key = canonical_monomial_key(data)
                    candidates.setdefault(key, {
                        "data": data,
                        "path_basis_index": path_index,
                        "translation_g": translation_g,
                        "translation_h": translation_h,
                        "top_swap_power": swap_power,
                    })

    rows = []
    stabilizer_rows = []
    for record in candidates.values():
        data = record["data"]
        singleton_residual = conjugation_residual(singleton, data)
        pair_residual = conjugation_residual(pair_effect, data)
        _unitary, residual, unitary_check = procrustes_with_system(
            first, second, data
        )
        row = {
            "path_basis_index": record["path_basis_index"],
            "translation_g": list(record["translation_g"]),
            "translation_h": list(record["translation_h"]),
            "top_swap_power": record["top_swap_power"],
            "singleton_effect_covariance_residual": singleton_residual,
            "pair_effect_covariance_residual": pair_residual,
            "record_unitary_residual": residual,
            "record_unitary_check": unitary_check,
        }
        rows.append(row)
        if max(singleton_residual, pair_residual) < TOL:
            stabilizer_rows.append(row)

    best_all = min(rows, key=lambda row: row["record_unitary_residual"])
    best_stabilizer = min(
        stabilizer_rows, key=lambda row: row["record_unitary_residual"]
    )
    exact_all = [row for row in rows if row["record_unitary_residual"] < TOL]
    exact_stabilizer = [
        row for row in stabilizer_rows if row["record_unitary_residual"] < TOL
    ]
    passive_identity = next(
        row for row in stabilizer_rows
        if row["path_basis_index"] == 0
        and row["translation_g"] == [0, 0]
        and row["translation_h"] == [0, 0]
        and row["top_swap_power"] == 0
    )

    checks = {
        "nine_magnetic_translations_certified": len(translations) == 9,
        "six_path_basis_changes_certified": len(path_changes) == 6,
        "identity_reproduces_record_only_gate": abs(
            passive_identity["record_unitary_residual"] - 0.1352900264134889
        ) < 1.0e-9,
        "all_optimized_record_matrices_are_unitary": max(
            row["record_unitary_check"] for row in rows
        ) < TOL,
        "symmetry_derived_exact_braid_exists": bool(exact_stabilizer),
    }

    result = {
        "experiment": "finite Hesse Weyl/incidence braided interchanger search",
        "candidate_family": {
            "local_magnetic_translations": len(translations),
            "theta_path_basis_changes": len(path_changes),
            "top_exchange_powers": 2,
            "raw_parameter_tuples": 6 * 9 * 9 * 2,
            "distinct_monomials_modulo_global_phase": len(candidates),
            "common_endpoint_stabilizers": len(stabilizer_rows),
            "definition": (
                "independent magnetic translations on g,h; diagonal theta-path "
                "basis change; optional causal top exchange"
            ),
        },
        "best_over_entire_natural_family": best_all,
        "best_common_endpoint_stabilizer": best_stabilizer,
        "common_endpoint_stabilizer_rows": stabilizer_rows,
        "passive_identity_control": passive_identity,
        "exact_braids_entire_family": len(exact_all),
        "exact_braids_common_stabilizer": len(exact_stabilizer),
        "checks": checks,
        "premortem": {
            "analytical_test_first": (
                "a finite group census plus exact 4x4 Procrustes; no full-space fit"
            ),
            "observable": (
                "full Stinespring isometry sewing, restricted to the already "
                "certified Weyl/incidence action"
            ),
            "smuggled_assumption": (
                "system actions are admitted only when generated by existing "
                "cycle translations, theta basis changes, and top exchange"
            ),
            "algorithm_artifact": "all finite group elements are enumerated modulo global phase",
            "effect_size": "best exact-family and endpoint-stabilizer residuals",
            "simplest_alternative": (
                "a smaller residual from a non-stabilizer is only a physical "
                "change of endpoint observable, not a valid braid"
            ),
            "falsifier": "one common-stabilizer element with residual below tolerance",
        },
        "decision": {
            "existing_Weyl_incidence_symmetry_supplies_braid": bool(exact_stabilizer),
            "arbitrary_unitary_search_performed": False,
            "if_no_braid": (
                "retire Hesse as direct overlapping growth backreaction; retain it "
                "as a boundary/comparison observable or rebuild it as newborn-only memory"
            ),
        },
    }
    output = HERE / "hesse_weyl_braided_interchanger_gate.json"
    output.write_text(
        json.dumps(result, indent=2, default=json_default) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, default=json_default))

    control_checks = {key: value for key, value in checks.items()
                      if key != "symmetry_derived_exact_braid_exists"}
    if not all(control_checks.values()):
        raise AssertionError("a Weyl/incidence braid source control failed")


if __name__ == "__main__":
    main()
