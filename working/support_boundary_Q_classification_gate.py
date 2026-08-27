"""Classify the minimal CST boundary comparison functor Q.

The two nonisomorphic D3 support-carrier shapes are each granted the strongest
common quantum boundary content already forced by the cocycle: one irreducible
qutrit.  We then classify every projectively covariant coisometry from their
direct sum to one boundary qutrit.  Nonuniqueness in this favorable reduction
is a certificate that the currently frozen data do not select Q.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_boundary_Q_classification_gate.json"
MD_PATH = HERE / "support_boundary_Q_classification_gate_result.md"
OMEGA = np.exp(2j * np.pi / 3)
TOL = 1.0e-10


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def nullity(matrix, tolerance=TOL):
    singular = np.linalg.svd(matrix, compute_uv=False)
    return int(np.count_nonzero(singular < tolerance)), singular


def qutrit_weyl():
    shift = np.roll(np.eye(3, dtype=complex), 1, axis=0)
    clock = np.diag((1.0, OMEGA, OMEGA ** 2))
    return shift, clock


def intertwiner_system(codomain_generators, domain_generators):
    # Column-major vec identity:
    # vec(Q D - U Q) = (D^T kron I - I kron U) vec(Q).
    rows = []
    codomain_dimension = codomain_generators[0].shape[0]
    domain_dimension = domain_generators[0].shape[0]
    for codomain, domain in zip(codomain_generators, domain_generators):
        rows.append(
            np.kron(domain.T, np.eye(codomain_dimension))
            - np.kron(np.eye(domain_dimension), codomain)
        )
    return np.vstack(rows)


def comparison_map(first_modulus, second_modulus, phase):
    identity = np.eye(3, dtype=complex)
    second = second_modulus * np.exp(-1j * phase)
    q = np.hstack((first_modulus * identity, second * identity))
    complement = np.hstack((-second.conjugate() * identity,
                            first_modulus * identity))
    return q, complement


def phase_row(phase, first_modulus, second_modulus, generators):
    q, complement = comparison_map(
        first_modulus, second_modulus, phase
    )
    unitary = np.vstack((q, complement))
    domain_generators = tuple(
        np.kron(np.eye(2), generator) for generator in generators
    )
    covariance = max(
        max_abs(q @ domain - generator @ q)
        for generator, domain in zip(generators, domain_generators)
    )
    effect = q.conj().T @ q
    eigenvalues = np.linalg.eigvalsh(effect)

    qutrit_state = np.asarray((1.0, 0.0, 0.0), dtype=complex)
    shape_coherent_state = np.concatenate((
        first_modulus * qutrit_state,
        second_modulus * qutrit_state,
    ))
    output = q @ shape_coherent_state
    probability = float(np.real(output.conj() @ output))
    return {
        "phase_radians": phase,
        "phase_over_pi": phase / math.pi,
        "coisometry_residual": max_abs(q @ q.conj().T - np.eye(3)),
        "complete_unitary_residual": max_abs(
            unitary @ unitary.conj().T - np.eye(6)
        ),
        "projective_qutrit_covariance_residual": covariance,
        "effect_minimum_eigenvalue": float(eigenvalues.min()),
        "effect_maximum_eigenvalue": float(eigenvalues.max()),
        "effect_rank": int(np.linalg.matrix_rank(effect, tol=TOL)),
        "selected_boundary_probability_on_coherent_shape_control": probability,
        "strong_filling_pin_residual": float(np.linalg.norm(
            output - qutrit_state
        )),
        "effect": effect,
    }


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        if np.iscomplexobj(value):
            return [[
                [float(item.real), float(item.imag)] for item in row
            ] for row in value]
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    return value


def main():
    support_record = json.loads(
        (HERE / "support_record_cylinder_tower_gate.json").read_text(
            encoding="utf-8"
        )
    )
    shape_counts = support_record["D3_unlabeled_causal_shapes"]
    first_count = shape_counts["three_partial"]
    second_count = shape_counts["full_plus_two_partial"]
    total = first_count + second_count
    first_modulus = math.sqrt(first_count / total)
    second_modulus = math.sqrt(second_count / total)

    shift, clock = qutrit_weyl()
    generators = (shift, clock)
    domain_generators = tuple(
        np.kron(np.eye(2), generator) for generator in generators
    )
    system = intertwiner_system(generators, domain_generators)
    intertwiner_nullity, singular = nullity(system)

    commutant_system = intertwiner_system(generators, generators)
    qutrit_commutant_dimension, commutant_singular = nullity(
        commutant_system
    )

    phases = (0.0, 2.0 * math.pi / 3.0, 4.0 * math.pi / 3.0, math.pi)
    phase_rows = [
        phase_row(phase, first_modulus, second_modulus, generators)
        for phase in phases
    ]
    effect_distances = {}
    for left in range(len(phase_rows)):
        for right in range(left + 1, len(phase_rows)):
            effect_distances[f"{left}-{right}"] = float(np.linalg.norm(
                phase_rows[left]["effect"] - phase_rows[right]["effect"]
            ))

    # A neutral spectator tensors with Q and cannot reduce the phase family.
    q_test, _ = comparison_map(
        first_modulus, second_modulus, phases[1]
    )
    spectator_q = np.kron(q_test, np.eye(2))
    spectator_residual = max_abs(
        spectator_q @ spectator_q.conj().T - np.eye(6)
    )

    probabilities = [
        row["selected_boundary_probability_on_coherent_shape_control"]
        for row in phase_rows
    ]

    # Gate assertions: the conclusion requires both mathematical admissibility
    # and an observable distinction between admissible comparisons.
    assert (first_count, second_count) == (6, 18)
    assert qutrit_commutant_dimension == 1
    assert intertwiner_nullity == 2
    assert all(row["coisometry_residual"] < TOL for row in phase_rows)
    assert all(row["complete_unitary_residual"] < TOL for row in phase_rows)
    assert all(
        row["projective_qutrit_covariance_residual"] < TOL
        for row in phase_rows
    )
    assert all(row["effect_minimum_eigenvalue"] > -TOL for row in phase_rows)
    assert all(row["effect_rank"] == 3 for row in phase_rows)
    assert abs(probabilities[0] - 1.0) < TOL
    assert abs(probabilities[1] - 7.0 / 16.0) < TOL
    assert abs(probabilities[2] - 7.0 / 16.0) < TOL
    assert abs(probabilities[3] - 1.0 / 4.0) < TOL
    assert min(effect_distances.values()) > 1.0
    assert spectator_residual < TOL

    result = {
        "gate": "nonunique_boundary_comparison_family",
        "scope": "optimistic common-qutrit reduction of the two D3 support shapes",
        "raw_support_carrier_dimensions": {
            "D4_full_M3xM3xM2xM2xM2": 72,
            "D3_three_partial_M3xM2xM2xM2": 24,
            "D3_full_plus_two_partial_M3xM3xM2xM2": 36,
            "rectangular_append_isometries_supplied_by_current_support_package": False,
        },
        "common_boundary_qutrit": {
            "dimension": 3,
            "Weyl_commutant_complex_dimension": qutrit_commutant_dimension,
            "commutant_smallest_singular_values": sorted(
                float(value) for value in commutant_singular
            )[:3],
        },
        "shape_multiplicity": {
            "three_partial_histories": first_count,
            "full_plus_two_partial_histories": second_count,
            "cylinder_fixed_moduli": [first_modulus, second_modulus],
            "shape_action": "two trivial multiplicity copies after internal same-object coherence",
        },
        "covariant_intertwiner_space": {
            "domain_dimension": 6,
            "codomain_dimension": 3,
            "linear_system_shape": list(system.shape),
            "complex_dimension": intertwiner_nullity,
            "expected_normal_form": "Q=[a I3, b I3]",
            "smallest_singular_values": sorted(
                float(value) for value in singular
            )[:5],
        },
        "coisometric_family": {
            "normalization": "|a|^2+|b|^2=1",
            "before_cylinder_moduli": "CP1 family after quotienting global phase",
            "after_cylinder_moduli": "U1 relative-phase family",
            "relative_phase_selected_by_existing_constraints": False,
            "cube_root_and_opposite_phase_controls": phase_rows,
            "effect_Frobenius_distances": effect_distances,
            "continuous_control_probability_range": [
                (second_modulus ** 2 - first_modulus ** 2) ** 2,
                1.0,
            ],
            "tested_probability_range": [min(probabilities), max(probabilities)],
            "neutral_spectator_coisometry_residual": spectator_residual,
        },
        "reflection_orientation_doublet": {
            "action_on_relative_phase": "phi -> -phi",
            "conjugate_pair_has_same_selected_probability": True,
            "reflection_removes_continuous_or_discrete_choice": False,
        },
        "recorded_control": {
            "boundary_dimension": 6,
            "comparison": "identity on the direct sum of the two qutrit sectors",
            "cross_shape_interference": 0.0,
            "status": "strongly positive but no filling identification",
        },
        "strong_filling_pin": {
            "condition": "Q_phi (sqrt(1/4),sqrt(3/4)) tensor |psi> = |psi>",
            "selected_phase": 0.0,
            "is_derived_from_public_record_or_metric_data": False,
            "interpretation": "This condition would select Q, but it assumes the coherent filling state whose derivation is the problem.",
        },
        "decision": {
            "Q_exists": True,
            "Q_unique_up_to_boundary_gauge": False,
            "surviving_modulus": "one relative U(1) phase after cylinder magnitudes; at least the three displayed cube-root choices",
            "record_axiom_selects_Q": False,
            "metric_coisometry_selects_Q": False,
            "qutrit_projective_covariance_selects_Q": False,
            "fusion_TV_data_can_calibrate_but_not_be_imported_as_CST_derivation": True,
            "next_required_input": "a causal filling-independence/evaluation law or independently derived positive boundary state",
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "Schur intertwiner nullity and coisometry solve the classification without a large cylinder scan."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "Distinct Q are compared by their effects and completed boundary probabilities, not by basis phases alone."},
            {"check": "3. Smuggled assumptions", "status": "CLEAN AFTER REDUCTION", "note": "The common-qutrit reduction is explicitly favorable to uniqueness; raw 24/36-to-72 append maps are reported as absent."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "Nullities, covariance, coisometry, and effect distances are basis invariant."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "Allowed comparison probabilities span 1/4 to 1, an order-one ambiguity."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "Ordinary multiplicity-space phase freedom explains the family without invoking new topology."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "A one-dimensional intertwiner space after fixing boundary gauge, or a derived filling pin, would have selected Q."},
        ],
    }

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    MD_PATH.write_text(
        f"""# Minimal boundary-functor Q classification

## Verdict

**Q exists, but the frozen CST data do not select it.**

Grant each of the two nonisomorphic D3 support shapes the strongest common
boundary content already forced by the cocycle: the unique irreducible qutrit.
The qutrit Weyl commutant is scalar, but the domain contains two copies.
Solving the full projective intertwiner equations gives complex dimension
{intertwiner_nullity} and the exact normal form

```text
Q = [a I3, b I3].
```

Coisometry imposes `|a|^2+|b|^2=1`.  The 6:18 cylinder multiplicities fix

```text
|a| = 1/2,   |b| = sqrt(3)/2,
```

but leave one relative `U(1)` phase.  Every member is projectively covariant,
has a positive rank-three effect, admits a complete orthogonal complement, and
tensors with a neutral spectator.  Reflection sends `phi` to `-phi` and does
not select it.

On the coherent shape control, the allowed comparison probability ranges from
`1/4` to `1`.  The cube-root controls give `1` for `phi=0` and `7/16` for the
two conjugate nontrivial phases.  These are different physical effects, not a
boundary-basis gauge.

The extra condition `Q|w>=|boundary>` selects `phi=0`, but it is exactly a
filling-independence postulate: it assumes the coherent cross-geometry state
that Q was meant to derive.  Metric coisometry, the record axiom, qutrit
covariance, reflection doubling, completeness, and spectator locality do not
imply it.

## Scope

This is deliberately favorable to uniqueness.  The raw carriers actually have
dimensions 24 and 36 and complete into dimension 72; the support package does
not yet supply the required rectangular append isometries.  Nonuniqueness after
collapsing both shapes to their common irreducible qutrit is therefore a clean
lower-level obstruction, not a claim to have classified every raw map.

The fusion arm correctly identifies the kind of missing object: a filling
evaluation/boundary state.  Its TV Gram is a calibration, not yet a CST
derivation.  The next new premise would have to derive the filling pin from
causal data or openly adopt a positive boundary state.
""",
        encoding="utf-8",
    )
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
