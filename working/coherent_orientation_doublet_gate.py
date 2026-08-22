"""Minimal coherent conjugate-orientation doublet gate.

The smallest multi-leg enlargement of the Weyl qutrit pairs the two certified
conjugate projective sectors.  A public mark g acts as

    D_g = |+><+| tensor W_g + |-><-| tensor conjugate(W_g).

The orientation leg is retained coherently.  We classify the effects allowed
by all exchange interchangers before attempting a growth fit.  A coherent
off-diagonal effect must survive this classification; otherwise the doublet
is only a classical mixture or a chart-dependent boundary read.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402
import causal_s3_charge_cocycle_classification as causal_s3  # noqa: E402


GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(value) for value in item)
                 for item in joint.ELEMENTS)
OMEGA = np.exp(2j * np.pi / 3)
TOL = 1.0e-10
IDENTITY3 = np.eye(3, dtype=complex)
IDENTITY6 = np.eye(6, dtype=complex)


def weyl_operators():
    shift = np.roll(IDENTITY3, 1, axis=0)
    clock = np.diag([1.0, OMEGA, OMEGA ** 2]).astype(complex)
    plus = tuple(
        np.linalg.matrix_power(shift, f_value)
        @ np.linalg.matrix_power(clock, p_value)
        for f_value, p_value in ELEMENTS
    )
    minus = tuple(operator.conj() for operator in plus)
    return plus, minus


def direct_sum(left, right):
    result = np.zeros((left.shape[0] + right.shape[0],
                       left.shape[1] + right.shape[1]), dtype=complex)
    result[:left.shape[0], :left.shape[1]] = left
    result[left.shape[0]:, left.shape[1]:] = right
    return result


def doublet_operators(plus, minus):
    return tuple(direct_sum(left, right)
                 for left, right in zip(plus, minus))


def exchange_phase(left_label, right_label):
    f_left, p_left = ELEMENTS[left_label]
    f_right, p_right = ELEMENTS[right_label]
    exponent = (p_left * f_right - p_right * f_left) % 3
    return OMEGA ** exponent


def exchange_operator(left_label, right_label):
    phase = exchange_phase(left_label, right_label)
    return direct_sum(phase * IDENTITY3, phase.conjugate() * IDENTITY3)


def matrix_commutant_dimension(matrices, dimension):
    identity = np.eye(dimension, dtype=complex)
    constraints = []
    for matrix in matrices:
        constraints.append(
            np.kron(identity, matrix) - np.kron(matrix.T, identity)
        )
    stacked = np.vstack(constraints)
    singular_values = np.linalg.svd(stacked, compute_uv=False)
    scale = singular_values[0] if len(singular_values) else 1.0
    rank = int(np.sum(singular_values > max(TOL * scale, 1.0e-12)))
    return {
        "constraint_rank": rank,
        "complex_dimension": dimension * dimension - rank,
        "smallest_singular_values": sorted(
            float(value) for value in singular_values
        )[:8],
    }


def intertwiner_dimension(left, right):
    constraints = []
    for left_matrix, right_matrix in zip(left, right):
        constraints.append(
            np.kron(np.eye(3), left_matrix)
            - np.kron(right_matrix.T, np.eye(3))
        )
    stacked = np.vstack(constraints)
    singular_values = np.linalg.svd(stacked, compute_uv=False)
    scale = singular_values[0]
    rank = int(np.sum(singular_values > max(TOL * scale, 1.0e-12)))
    return {
        "constraint_rank": rank,
        "complex_dimension": 9 - rank,
        "smallest_singular_value": float(np.min(singular_values)),
    }


def projective_and_exchange_audit(plus, minus, doublet):
    projective_plus = 0.0
    projective_minus = 0.0
    exchange_residual = 0.0
    nontrivial_phases = set()
    for left_label, right_label in itertools.product(
        range(GROUP.order), repeat=2
    ):
        f_left, p_left = ELEMENTS[left_label]
        f_right, _p_right = ELEMENTS[right_label]
        product = int(GROUP.add[left_label, right_label])
        multiplier = OMEGA ** ((p_left * f_right) % 3)
        projective_plus = max(projective_plus, float(np.max(np.abs(
            plus[left_label] @ plus[right_label]
            - multiplier * plus[product]
        ))))
        projective_minus = max(projective_minus, float(np.max(np.abs(
            minus[left_label] @ minus[right_label]
            - multiplier.conjugate() * minus[product]
        ))))

        interchanger = exchange_operator(left_label, right_label)
        exchange_residual = max(exchange_residual, float(np.max(np.abs(
            doublet[left_label] @ doublet[right_label]
            - interchanger
            @ doublet[right_label] @ doublet[left_label]
        ))))
        phase = exchange_phase(left_label, right_label)
        if abs(phase - 1.0) > TOL:
            nontrivial_phases.add((round(float(phase.real), 12),
                                   round(float(phase.imag), 12)))
    return {
        "plus_projective_residual": projective_plus,
        "minus_projective_residual": projective_minus,
        "exchange_interchanger_residual": exchange_residual,
        "nontrivial_exchange_phases": sorted(nontrivial_phases),
    }


def bicharacter_audit():
    hexagon_residual = 0.0
    braid_residual = 0.0
    for first, second, third in itertools.product(
        range(GROUP.order), repeat=3
    ):
        first_plus_second = int(GROUP.add[first, second])
        second_plus_third = int(GROUP.add[second, third])
        hexagon_residual = max(
            hexagon_residual,
            abs(exchange_phase(first_plus_second, third)
                - exchange_phase(first, third)
                * exchange_phase(second, third)),
            abs(exchange_phase(first, second_plus_third)
                - exchange_phase(first, second)
                * exchange_phase(first, third)),
        )
        left_braid = (
            exchange_operator(first, second)
            @ exchange_operator(first, third)
            @ exchange_operator(second, third)
        )
        right_braid = (
            exchange_operator(second, third)
            @ exchange_operator(first, third)
            @ exchange_operator(first, second)
        )
        braid_residual = max(braid_residual, float(np.max(np.abs(
            left_braid - right_braid
        ))))
    return {
        "bicharacter_hexagon_residual": float(hexagon_residual),
        "three_event_braid_residual": float(braid_residual),
    }


def j_audit(doublet):
    swap = np.block([
        [np.zeros((3, 3)), IDENTITY3],
        [IDENTITY3, np.zeros((3, 3))],
    ]).astype(complex)
    residual = max(float(np.max(np.abs(
        swap @ operator.conj() @ swap - operator
    ))) for operator in doublet)
    return swap, residual


def raw_mark_probabilities():
    strengths = np.asarray([
        abs(growth.event_weight(GROUP, (0,), (0,), (label,))) ** 2
        for label in range(GROUP.order)
    ])
    return strengths / strengths.sum()


def channel_audit(plus, minus, doublet, probabilities):
    superoperator = sum(
        probability * np.kron(operator.conj(), operator)
        for probability, operator in zip(probabilities, doublet)
    )
    eigenvalues = np.linalg.eigvals(superoperator)
    fixed_dimension = int(sum(abs(value - 1.0) < TOL
                              for value in eigenvalues))

    mixed = sum(
        probability * np.kron(right.conj(), left)
        for probability, left, right in zip(probabilities, plus, minus)
    )
    mixed_eigenvalues = np.linalg.eigvals(mixed)
    mixed_radius = float(max(abs(value) for value in mixed_eigenvalues))
    return {
        "full_channel_fixed_space_dimension": fixed_dimension,
        "orientation_offdiagonal_spectral_radius": mixed_radius,
        "orientation_coherence_is_fixed": bool(abs(mixed_radius - 1.0) < TOL),
        "largest_full_channel_eigenvalue_moduli": sorted(
            (float(abs(value)) for value in eigenvalues), reverse=True
        )[:8],
    }


def coherent_boundary_audit(doublet):
    plus_x = np.asarray([1.0, 1.0], dtype=complex) / math.sqrt(2)
    orientation_projector = np.outer(plus_x, plus_x.conj())
    effect = np.kron(orientation_projector, IDENTITY3)
    state = np.kron(orientation_projector, IDENTITY3 / 3.0)

    factors = np.asarray([
        np.trace(effect @ operator @ state @ operator.conj().T).real
        for operator in doublet
    ])
    exchange_effect_residual = 0.0
    maximum_order_probability_difference = 0.0
    witness = None
    for left_label, right_label in itertools.product(
        range(GROUP.order), repeat=2
    ):
        interchanger = exchange_operator(left_label, right_label)
        exchange_effect_residual = max(
            exchange_effect_residual,
            float(np.max(np.abs(
                interchanger.conj().T @ effect @ interchanger - effect
            ))),
        )
        left_path = doublet[left_label] @ doublet[right_label]
        right_path = doublet[right_label] @ doublet[left_label]
        left_probability = float(np.trace(
            effect @ left_path @ state @ left_path.conj().T
        ).real)
        right_probability = float(np.trace(
            effect @ right_path @ state @ right_path.conj().T
        ).real)
        difference = abs(left_probability - right_probability)
        if difference > maximum_order_probability_difference:
            maximum_order_probability_difference = difference
            witness = {
                "left_label": left_label,
                "right_label": right_label,
                "left_element": list(ELEMENTS[left_label]),
                "right_element": list(ELEMENTS[right_label]),
                "left_then_right_probability": left_probability,
                "right_then_left_probability": right_probability,
            }

    line = (0, 3, 6)
    line_residual = max(abs(factors[label] - 1.0) for label in line)
    transverse = tuple(label for label in range(GROUP.order)
                       if label not in line)
    transverse_residual = max(abs(factors[label] - 0.5)
                              for label in transverse)
    explicit_actions = causal_s3.causal_actions(swapped=False)
    explicit_action_residual = max(
        abs(factors[action[label]] - factors[label])
        for action in explicit_actions for label in range(GROUP.order)
    )
    stored_orbit_residual = max(
        float(np.ptp(factors[list(orbit)])) for orbit in GROUP.aut_orbits
    )
    return {
        "single_event_probability_factors": factors.tolist(),
        "exact_action_line_indices_including_zero": list(line),
        "line_factor_residual_from_one": float(line_residual),
        "transverse_factor_residual_from_one_half": float(
            transverse_residual
        ),
        "explicit_causal_action_covariance_residual": float(
            explicit_action_residual
        ),
        "stored_coordinate_swapped_orbit_residual": stored_orbit_residual,
        "maximum_exchange_effect_residual": exchange_effect_residual,
        "maximum_unrepaired_order_probability_difference": float(
            maximum_order_probability_difference
        ),
        "order_probability_witness": witness,
        "interpretation": (
            "the offdiagonal orientation read creates interference, but is not an observable on the sewn cylinder"
        ),
    }


def retained_leg_control(doublet, probabilities):
    state = IDENTITY6 / 6.0
    effect = IDENTITY6
    factors = np.asarray([
        np.trace(effect @ operator @ state @ operator.conj().T).real
        for operator in doublet
    ])
    dressed = probabilities * factors
    dressed /= dressed.sum()
    return {
        "event_probability_factors": factors.tolist(),
        "maximum_factor_residual_from_one": float(np.max(np.abs(
            factors - 1.0
        ))),
        "dressed_probability_residual_from_raw": float(np.max(np.abs(
            dressed - probabilities
        ))),
    }


def main():
    plus, minus = weyl_operators()
    doublet = doublet_operators(plus, minus)
    projective = projective_and_exchange_audit(plus, minus, doublet)
    bicharacter = bicharacter_audit()
    swap, j_residual = j_audit(doublet)

    exchange_operators = tuple({
        exchange_phase(left, right): exchange_operator(left, right)
        for left, right in itertools.product(range(GROUP.order), repeat=2)
    }.values())
    exchange_commutant = matrix_commutant_dimension(exchange_operators, 6)
    joint_commutant = matrix_commutant_dimension(
        exchange_operators + doublet, 6
    )
    conjugate_intertwiner = intertwiner_dimension(plus, minus)
    self_intertwiner = intertwiner_dimension(plus, plus)

    # In the two-dimensional joint commutant, Hermitian effects are
    # diag(a I3,b I3).  Antiunitary J swaps a and b, leaving only a=b.
    j_invariant_joint_effect_dimension = int(
        joint_commutant["complex_dimension"] == 2 and j_residual < TOL
    )

    probabilities = raw_mark_probabilities()
    channel = channel_audit(plus, minus, doublet, probabilities)
    coherent = coherent_boundary_audit(doublet)
    retained = retained_leg_control(doublet, probabilities)

    scalar_gate = json.loads((
        HERE / "causal_s3_orbit_stationarity_gate.json"
    ).read_text(encoding="utf-8"))
    inherited_scalar_failure = bool(
        not scalar_gate["decision"][
            "resolved_horizon3_sign_gate_licenses_fit"
        ]
        and min(coherent["single_event_probability_factors"]) > TOL
    )

    decision = {
        "conjugate_orientation_doublet_is_exactly_sewn": bool(
            projective["exchange_interchanger_residual"] < TOL
            and bicharacter["bicharacter_hexagon_residual"] < TOL
            and bicharacter["three_event_braid_residual"] < TOL
        ),
        "antiunitary_J_exchanges_orientations": j_residual < TOL,
        "exchange_invariant_effects_are_orientation_block_diagonal": (
            exchange_commutant["complex_dimension"] == 18
        ),
        "nonzero_linear_intertwiner_between_conjugate_projective_sectors_exists": (
            conjugate_intertwiner["complex_dimension"] > 0
        ),
        "fully_covariant_J_invariant_effect_space_is_scalar": (
            j_invariant_joint_effect_dimension == 1
        ),
        "retained_orientation_leg_changes_probabilities": (
            retained["dressed_probability_residual_from_raw"] > TOL
        ),
        "coherent_orientation_read_changes_single_event_weights": bool(
            np.ptp(coherent["single_event_probability_factors"]) > 0.1
        ),
        "coherent_read_is_covariant_under_explicit_causal_action": (
            coherent["explicit_causal_action_covariance_residual"] < TOL
        ),
        "stored_coordinate_swapped_orbits_are_valid_for_phase_sensitive_read": (
            coherent["stored_coordinate_swapped_orbit_residual"] < TOL
        ),
        "coherent_orientation_read_is_sewing_invariant": (
            coherent["maximum_exchange_effect_residual"] < TOL
        ),
        "intrinsic_channel_preserves_orientation_coherence": channel[
            "orientation_coherence_is_fixed"
        ],
        "coherent_single_event_reweighting_inherits_positive_scalar_H3_failure": (
            inherited_scalar_failure
        ),
        "minimal_stationary_coherent_doublet_repairs_dynamics": False,
        "context_dependent_intertwiner_or_chart_read_needed_next": True,
    }
    output = {
        "experiment": "minimal coherent conjugate-orientation Weyl doublet",
        "tensor": (
            "D_g=|+><+| tensor W_g + |-><-| tensor conjugate(W_g)"
        ),
        "orientation_interchanger": (
            "R(g,h)=diag(chi(g,h) I3, conjugate(chi(g,h)) I3), "
            "chi=omega^(p_g f_h-p_h f_g)"
        ),
        "projective_and_exchange_audit": projective,
        "bicharacter_and_braid_audit": bicharacter,
        "antiunitary_J_residual": j_residual,
        "effect_classification": {
            "exchange_commutant": exchange_commutant,
            "exchange_commutant_interpretation": (
                "M3 direct-sum M3; every offdiagonal orientation block is forbidden"
            ),
            "joint_transport_exchange_commutant": joint_commutant,
            "joint_commutant_interpretation": (
                "C direct-sum C; adding J leaves only the scalar identity"
            ),
            "J_invariant_joint_effect_real_dimension": (
                j_invariant_joint_effect_dimension
            ),
        },
        "intertwiner_classification": {
            "plus_to_plus": self_intertwiner,
            "minus_to_plus": conjugate_intertwiner,
            "interpretation": (
                "a covariant linear eraser may retain one orientation but cannot coherently identify both"
            ),
        },
        "raw_mark_probabilities": probabilities.tolist(),
        "intrinsic_archive_channel": channel,
        "retained_leg_control": retained,
        "coherent_boundary_control": coherent,
        "inherited_scalar_gate": {
            "positive_two_orbit_stationarity_is_analytically_forbidden": (
                inherited_scalar_failure
            ),
            "source": "causal_s3_orbit_stationarity_gate.json",
        },
        "decision": decision,
        "scope": {
            "closed": (
                "the minimal stationary conjugate-orientation doublet with a single cylinder effect respecting every certified exchange interchanger"
            ),
            "not_closed": [
                "a causal-context-dependent inter-sector intertwiner",
                "a chart-dependent effect transported as part of the cylinder data",
                "a larger fusion leg whose exchange action has an offdiagonal invariant",
            ],
            "cost_of_enlargement": (
                "each surviving option changes the intertwiner/read law, not merely the Weyl carrier multiplicity"
            ),
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "exchange commutants and intertwiners are classified before any CST fit",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "a physical cylinder effect must be invariant under every exchange comparison map",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "the orientation doublet and coherent boundary control are separately labelled as carrier enlargement and added read",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "all 81 label exchanges are audited rather than choosing one ordering or coordinate chart",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "exact commutant dimensions, spectral radius and maximum exchange residuals are reported",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "the orthogonally retained-leg classical-mixture control is computed explicitly",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "a nonzero invariant offdiagonal effect or conjugate-sector intertwiner would reopen the minimal doublet",
            },
        },
    }
    path = HERE / "coherent_orientation_doublet_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("projective/exchange", projective)
    print("J residual", j_residual)
    print("exchange commutant", exchange_commutant)
    print("joint commutant", joint_commutant)
    print("intertwiners self/conjugate", self_intertwiner,
          conjugate_intertwiner)
    print("channel", channel)
    print("retained", retained)
    print("coherent", coherent)
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
