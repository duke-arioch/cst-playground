"""Symmetry-selection gate for the finite append-only physical ledger.

The physical quotient is K=F_3^2, represented on l2(K).  Several symmetry
notions are deliberately kept separate:

* the causal top action (label inversion),
* additive ledger automorphisms GL(2,3),
* affine classical relabelings AGL(2,3),
* canonical magnetic translations from the Weyl cocycle, and
* the full affine monomial stabilizer of the Hesse projector.

For each action we compute the exact finite group size, the complex operator
commutant dimension, the number of diagonal weight orbits, and whether the
Hesse effect is invariant.  The point is to test selection, not covariance
alone: a commutant of dimension greater than one leaves dynamical freedom.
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

from append_only_hesse_cech_descent_gate import (  # noqa: E402
    MOD,
    OMEGA,
    gl2,
    hesse_frame,
    permutation_matrix,
)


TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def determinant_mod(matrix):
    return int(round(np.linalg.det(matrix))) % MOD


def affine_key(matrix, translation):
    return (
        tuple(int(value) for value in np.asarray(matrix).reshape(-1) % MOD),
        tuple(int(value) for value in np.asarray(translation) % MOD),
    )


def affine_mapping(labels, matrix, translation):
    index = {label: position for position, label in enumerate(labels)}
    return tuple(
        index[tuple((matrix @ np.asarray(label, dtype=int)
                     + np.asarray(translation, dtype=int)) % MOD)]
        for label in labels
    )


def pure_affine_operator(labels, matrix, translation):
    return permutation_matrix(affine_mapping(labels, matrix, translation))


def magnetic_translation(labels, translation):
    """Canonical input action induced by X^a Z^b X^q Z^p."""
    mapping = affine_mapping(labels, np.eye(2, dtype=int), translation)
    first, second = translation
    phases = np.asarray([
        OMEGA ** (second * label[0]) for label in labels
    ], dtype=complex)
    return permutation_matrix(mapping) @ np.diag(phases)


def hesse_monomial_lift(effect, labels, matrix, translation):
    """Return a monomial lift stabilizing effect, or None if none exists.

    For M=P diag(d), invariance requires
    conj(d_i) E[sigma(i),sigma(j)] d_j = E[i,j].  The Hesse Gram graph is
    complete off the diagonal, so one reference row determines all phases.
    """
    mapping = affine_mapping(labels, matrix, translation)
    reference = 0
    phases = np.ones(len(labels), dtype=complex)
    for position in range(len(labels)):
        numerator = effect[reference, position]
        denominator = effect[mapping[reference], mapping[position]]
        if abs(denominator) < TOL:
            return None
        phases[position] = numerator / denominator
        if abs(abs(phases[position]) - 1.0) > TOL:
            return None
        phases[position] /= abs(phases[position])
    operator = permutation_matrix(mapping) @ np.diag(phases)
    residual = max_abs(operator.conj().T @ effect @ operator - effect)
    if residual > TOL:
        return None
    return operator


def commutant_data(operators):
    """Kernel of the summed commutator Gram matrix on 9x9 operators."""
    dimension = operators[0].shape[0]
    identity = np.eye(dimension, dtype=complex)
    gram = np.zeros((dimension * dimension, dimension * dimension), dtype=complex)
    for operator in operators:
        # Column-major vec: vec(XU-UX)=(U^T tensor I-I tensor U)vec(X).
        constraint = (
            np.kron(operator.T, identity)
            - np.kron(identity, operator)
        )
        gram += constraint.conj().T @ constraint
    values, vectors = np.linalg.eigh(gram)
    scale = max(1.0, float(np.max(np.abs(values))))
    mask = values < TOL * scale
    basis = tuple(
        vectors[:, position].reshape((dimension, dimension), order="F")
        for position in np.flatnonzero(mask)
    )
    return {
        "dimension": int(np.sum(mask)),
        "minimum_excluded_eigenvalue": float(
            np.min(values[~mask]) if np.any(~mask) else 0.0
        ),
        "basis": basis,
    }


def span_residual(operator, basis):
    vector = np.asarray(operator).reshape(-1, order="F")
    residual = vector.copy()
    for element in basis:
        basis_vector = element.reshape(-1, order="F")
        residual -= np.vdot(basis_vector, vector) * basis_vector
    return float(np.linalg.norm(residual))


def effect_invariance_residual(effect, operators):
    return max(
        max_abs(operator.conj().T @ effect @ operator - effect)
        for operator in operators
    )


def point_orbit_count(mappings):
    remaining = set(range(len(mappings[0])))
    orbit_sizes = []
    while remaining:
        seed = next(iter(remaining))
        orbit = {mapping[seed] for mapping in mappings}
        # The supplied sets are groups (or have the same point orbits as their
        # generated groups), so one pass is sufficient; close defensively.
        changed = True
        while changed:
            expanded = orbit | {
                mapping[position]
                for mapping in mappings for position in tuple(orbit)
            }
            changed = expanded != orbit
            orbit = expanded
        remaining -= orbit
        orbit_sizes.append(len(orbit))
    return tuple(sorted(orbit_sizes, reverse=True))


def operator_mapping(operator):
    return tuple(int(np.argmax(np.abs(operator[:, column])))
                 for column in range(operator.shape[1]))


def projective_closure_residual(lifts, affine_lookup):
    worst = 0.0
    keys = tuple(lifts)
    for first_key in keys:
        first_matrix = np.asarray(first_key[0], dtype=int).reshape(2, 2)
        first_translation = np.asarray(first_key[1], dtype=int)
        first = lifts[first_key]
        for second_key in keys:
            second_matrix = np.asarray(second_key[0], dtype=int).reshape(2, 2)
            second_translation = np.asarray(second_key[1], dtype=int)
            product_matrix = first_matrix @ second_matrix % MOD
            product_translation = (
                first_matrix @ second_translation + first_translation
            ) % MOD
            target_key = affine_key(product_matrix, product_translation)
            target = affine_lookup[target_key]
            product = first @ lifts[second_key]
            overlap = np.vdot(target, product)
            phase = overlap / abs(overlap)
            worst = max(worst, max_abs(product - phase * target))
    return worst


def main():
    labels, _states, comparison, _parity = hesse_frame()
    effect = comparison.conj().T @ comparison
    identity = np.eye(len(labels), dtype=complex)
    all_ones = np.ones((len(labels), len(labels)), dtype=complex)

    linear_maps = gl2()
    translations = labels
    affine_rows = tuple(
        (matrix, translation)
        for matrix in linear_maps for translation in translations
    )
    symplectic_rows = tuple(
        (matrix, translation)
        for matrix, translation in affine_rows
        if determinant_mod(matrix) == 1
    )

    minus_identity = (-np.eye(2, dtype=int)) % MOD
    top_operators = (
        identity,
        pure_affine_operator(labels, minus_identity, (0, 0)),
    )
    gl_operators = tuple(
        pure_affine_operator(labels, matrix, (0, 0))
        for matrix in linear_maps
    )
    agl_operators = tuple(
        pure_affine_operator(labels, matrix, translation)
        for matrix, translation in affine_rows
    )
    magnetic_operators = tuple(
        magnetic_translation(labels, translation)
        for translation in translations
    )
    magnetic_parity_operators = tuple(
        parity @ magnetic
        for parity in top_operators for magnetic in magnetic_operators
    )

    hesse_lifts = {}
    failed_lift_determinants = []
    for matrix, translation in affine_rows:
        lift = hesse_monomial_lift(effect, labels, matrix, translation)
        if lift is None:
            failed_lift_determinants.append(determinant_mod(matrix))
        else:
            hesse_lifts[affine_key(matrix, translation)] = lift
    hesse_operators = tuple(hesse_lifts.values())

    candidate_operators = {
        "causal_top_image": top_operators,
        "additive_ledger_GL": gl_operators,
        "affine_classical_AGL": agl_operators,
        "canonical_magnetic_translations": magnetic_operators,
        "magnetic_plus_top_parity": magnetic_parity_operators,
        "Hesse_monomial_affine_stabilizer": hesse_operators,
    }

    candidate_rows = {}
    commutants = {}
    for name, operators in candidate_operators.items():
        data = commutant_data(operators)
        commutants[name] = data
        mappings = tuple(operator_mapping(operator) for operator in operators)
        candidate_rows[name] = {
            "operator_count": len(operators),
            "point_orbit_sizes": point_orbit_count(mappings),
            "diagonal_weight_dimension": len(point_orbit_count(mappings)),
            "operator_commutant_dimension": data["dimension"],
            "minimum_excluded_commutant_gram_eigenvalue": (
                data["minimum_excluded_eigenvalue"]
            ),
            "Hesse_effect_invariance_residual": effect_invariance_residual(
                effect, operators
            ),
            "Hesse_effect_commutant_span_residual": span_residual(
                effect, data["basis"]
            ),
        }

    # Intersect classical affine invariance with the Hesse monomial lift.
    combined_data = commutant_data(agl_operators + hesse_operators)

    # Identify the two-dimensional commutants explicitly.
    agl_basis_matrix = np.column_stack((
        identity.reshape(-1, order="F"),
        all_ones.reshape(-1, order="F"),
    ))
    hesse_basis_matrix = np.column_stack((
        effect.reshape(-1, order="F"),
        (identity - effect).reshape(-1, order="F"),
    ))

    def subspace_fit_residual(basis_matrix, computed_basis):
        target, _ = np.linalg.qr(basis_matrix)
        computed = np.column_stack([
            value.reshape(-1, order="F") for value in computed_basis
        ])
        return float(np.linalg.norm(
            computed - target @ target.conj().T @ computed
        ))

    agl_span_residual = subspace_fit_residual(
        agl_basis_matrix, commutants["affine_classical_AGL"]["basis"]
    )
    hesse_span_residual = subspace_fit_residual(
        hesse_basis_matrix,
        commutants["Hesse_monomial_affine_stabilizer"]["basis"],
    )

    # The Hesse effect is a sharp rank-three projector.  Within span(E,I-E),
    # every invariant Hermitian effect is a E + b(I-E), 0<=a,b<=1.  Fixed
    # trace still leaves a line; sharp rank three selects E only.
    effect_eigenvalues = np.linalg.eigvalsh(effect)
    projector_residual = max_abs(effect @ effect - effect)
    invariant_effect_examples = {
        "sharp_Hesse": effect,
        "unsharp_example": 0.70 * effect + 0.20 * (identity - effect),
        "same_trace_partner": (
            0.50 * effect + 0.30 * (identity - effect)
        ),
    }
    invariant_example_rows = {}
    for name, candidate in invariant_effect_examples.items():
        spectrum = np.linalg.eigvalsh(candidate)
        invariant_example_rows[name] = {
            "trace": float(np.trace(candidate).real),
            "minimum_eigenvalue": float(np.min(spectrum)),
            "maximum_eigenvalue": float(np.max(spectrum)),
            "Hesse_group_invariance_residual": effect_invariance_residual(
                candidate, hesse_operators
            ),
        }
    fixed_trace_pair_distance = float(np.linalg.norm(
        invariant_effect_examples["unsharp_example"]
        - invariant_effect_examples["same_trace_partner"]
    ))

    # Reynolds average: classical affine invariance washes the Hesse projector
    # into span(I,J), while the Hesse group preserves it exactly.
    def reynolds(operator, group):
        return sum(
            (unitary.conj().T @ operator @ unitary for unitary in group),
            np.zeros_like(operator),
        ) / len(group)

    agl_average = reynolds(effect, agl_operators)
    hesse_average = reynolds(effect, hesse_operators)
    agl_washout_relative = float(
        np.linalg.norm(agl_average - effect) / np.linalg.norm(effect)
    )
    hesse_preservation_residual = max_abs(hesse_average - effect)

    closure_residual = projective_closure_residual(hesse_lifts, hesse_lifts)
    failed_determinant_histogram = {
        str(value): failed_lift_determinants.count(value)
        for value in sorted(set(failed_lift_determinants))
    }

    result = {
        "experiment": (
            "automorphism/naturality commutant selection on the finite "
            "append-only quotient ledger"
        ),
        "ledger": {
            "field": "F3",
            "physical_labels": 9,
            "Hilbert_dimension": 9,
            "Hesse_effect_rank": int(np.sum(effect_eigenvalues > 0.5)),
            "Hesse_projector_residual": projector_residual,
        },
        "candidate_symmetry_actions": candidate_rows,
        "Hesse_affine_lift": {
            "all_affine_maps": len(affine_rows),
            "symplectic_affine_maps": len(symplectic_rows),
            "monomial_stabilizers_found": len(hesse_operators),
            "failed_lift_determinant_histogram": failed_determinant_histogram,
            "projective_closure_residual": closure_residual,
            "commutant_equals_span_E_and_complement_residual": (
                hesse_span_residual
            ),
        },
        "classical_affine_action": {
            "commutant_equals_span_identity_and_all_ones_residual": (
                agl_span_residual
            ),
            "Hesse_Reynolds_washout_relative_Frobenius": agl_washout_relative,
        },
        "combined_classical_and_Hesse_requirements": {
            "intersection_commutant_dimension": combined_data["dimension"],
            "interpretation": (
                "requiring both representations as fixed symmetries leaves "
                "only scalar effects"
            ),
        },
        "Hesse_invariant_effect_family": {
            "general_form": "a E_H + b (I-E_H), with 0<=a,b<=1",
            "fixed_trace_leaves_one_parameter": True,
            "fixed_trace_pair_Frobenius_distance": fixed_trace_pair_distance,
            "sharp_rank_three_selects_E_H_conditionally": True,
            "examples": invariant_example_rows,
        },
        "premortem": {
            "analytical_test_first": (
                "commutants are kernels of exact finite linear systems"
            ),
            "observable": (
                "operator-commutant dimension and invariant-effect cone"
            ),
            "smuggled_assumption": (
                "no automorphism group is declared fundamental; nested "
                "classical, magnetic, and Hesse lifts are compared"
            ),
            "algorithm_artifact": (
                "all finite group elements are exhausted; no sampling"
            ),
            "effect_size": (
                "dimensions and residuals are algebraic, not statistical"
            ),
            "simplest_alternative": (
                "lambda freedom is simply the two-block commutant"
            ),
            "falsifier": (
                "a one-dimensional Hesse commutant or a unique positive "
                "normalized effect would establish symmetry selection"
            ),
        },
    }

    result["gates"] = {
        "causal_top_symmetry_does_not_select_dynamics": (
            candidate_rows["causal_top_image"]["operator_commutant_dimension"]
            > 2
        ),
        "canonical_magnetic_symmetry_does_not_select_Hesse_projector": (
            candidate_rows["canonical_magnetic_translations"]
            ["operator_commutant_dimension"] > 2
            and candidate_rows["canonical_magnetic_translations"]
            ["Hesse_effect_invariance_residual"] < TOL
        ),
        "full_Hesse_lift_has_exactly_two_effect_blocks": (
            len(hesse_operators) == len(symplectic_rows)
            and candidate_rows["Hesse_monomial_affine_stabilizer"]
            ["operator_commutant_dimension"] == 2
            and hesse_span_residual < TOL
            and closure_residual < TOL
        ),
        "Hesse_symmetry_leaves_visibility_freedom": (
            all(row["Hesse_group_invariance_residual"] < TOL
                for row in invariant_example_rows.values())
        ),
        "classical_affine_and_Hesse_symmetry_are_incompatible_nontrivially": (
            candidate_rows["affine_classical_AGL"]
            ["operator_commutant_dimension"] == 2
            and agl_span_residual < TOL
            and agl_washout_relative > 0.1
            and combined_data["dimension"] == 1
        ),
    }
    result["all_gates_pass"] = all(result["gates"].values())
    result["decision"] = (
        "symmetry narrows but does not uniquely select the dynamics; the "
        "canonical chain/Weyl symmetries leave a larger commutant, while the "
        "extra Hesse lift reduces it to a two-block visibility family"
    )

    output_path = HERE / "append_only_symmetry_commutant_gate.json"
    output_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
