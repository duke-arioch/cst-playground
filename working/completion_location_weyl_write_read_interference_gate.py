"""Can an intrinsic Weyl write-exchange loop be read by cylinder growth?

Two incidence/archive writes W_g and W_h can occur in either order.  Their
products differ by the certified central Weyl commutator phase.  This gate asks
whether the later three-cylinder POVM can see that phase, with and without a
complete order interferometer.  No interferometer port is discarded.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 1.0e-10
I3 = np.eye(3, dtype=complex)


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


triangle = load_module(
    "write_read_triangle", "completion_location_three_cylinder_operator_gate.py"
)
archive = load_module("write_read_archive", "weyl_archive_functor.py")
harmonic = triangle.harmonic


def max_abs(value):
    return float(np.max(np.abs(np.asarray(value))))


def born(effect, operator, state):
    value = np.trace(effect @ operator @ state @ operator.conj().T)
    if abs(value.imag) > 1.0e-8:
        raise AssertionError("Born weight acquired an imaginary part")
    return float(value.real)


def test_states():
    states = [I3 / 3.0]
    for index in range(3):
        vector = I3[:, index]
        states.append(np.outer(vector, vector.conj()))
    fourier = np.fft.fft(I3, axis=0) / np.sqrt(3.0)
    for index in range(3):
        vector = fourier[:, index]
        states.append(np.outer(vector, vector.conj()))
    rng = np.random.default_rng(260700096)
    for _ in range(12):
        matrix = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        state = matrix @ matrix.conj().T
        states.append(state / np.trace(state))
    return tuple(states)


def root_effects(baseline, realization):
    probabilities = harmonic.probabilities(
        triangle.factor.PARENT_MASK, harmonic.OLD_COUNT, baseline
    )
    operators = triangle.operator_assignment(probabilities, realization)
    epsilon = 0.5 * triangle.positivity_bound(operators)
    effects = {}
    for support, probability in probabilities.items():
        perturbation = operators.get(support, np.zeros((3, 3), dtype=complex))
        effects[support] = float(probability) * (I3 + epsilon * perturbation)
    return effects, epsilon


def audit_realization(name, realization):
    states = test_states()
    labels = archive.LABELS
    weyl = archive.WEYL

    maximum_effect_completeness_residual = 0.0
    minimum_effect_eigenvalue = np.inf
    maximum_order_output_state_residual = 0.0
    maximum_retained_record_marginal_residual = 0.0
    maximum_port_factorization_residual = 0.0
    maximum_complete_port_marginal_residual = 0.0
    maximum_conditional_cylinder_residual = 0.0
    maximum_port_cylinder_correlation = 0.0
    maximum_projective_loop_residual = 0.0
    nontrivial_loop_count = 0
    largest_order_port_probability_shift = 0.0
    tested_cells = 0

    baseline_rows = []
    for baseline in harmonic.baseline_specs():
        effects, epsilon = root_effects(baseline, realization)
        completeness = sum(effects.values())
        effect_residual = max_abs(completeness - I3)
        minimum = min(
            float(np.min(np.linalg.eigvalsh(effect)))
            for effect in effects.values()
        )
        maximum_effect_completeness_residual = max(
            maximum_effect_completeness_residual, effect_residual
        )
        minimum_effect_eigenvalue = min(minimum_effect_eigenvalue, minimum)

        row_maximum = 0.0
        for left_label, left in zip(labels, weyl):
            for right_label, right in zip(labels, weyl):
                forward = left @ right
                reverse = right @ left
                phase = (
                    archive.multiplication_phase(left_label, right_label)
                    / archive.multiplication_phase(right_label, left_label)
                )
                maximum_projective_loop_residual = max(
                    maximum_projective_loop_residual,
                    max_abs(forward - phase * reverse),
                )
                if abs(phase - 1.0) > TOL:
                    nontrivial_loop_count += 1

                plus_factor = abs(phase + 1.0) ** 2 / 4.0
                minus_factor = abs(phase - 1.0) ** 2 / 4.0
                largest_order_port_probability_shift = max(
                    largest_order_port_probability_shift,
                    abs(plus_factor - 1.0),
                    abs(minus_factor),
                )
                plus_operator = (forward + reverse) / 2.0
                minus_operator = (forward - reverse) / 2.0

                for state in states:
                    forward_state = forward @ state @ forward.conj().T
                    reverse_state = reverse @ state @ reverse.conj().T
                    maximum_order_output_state_residual = max(
                        maximum_order_output_state_residual,
                        max_abs(forward_state - reverse_state),
                    )

                    base_weights = np.asarray([
                        born(effect, reverse, state)
                        for effect in effects.values()
                    ])
                    forward_weights = np.asarray([
                        born(effect, forward, state)
                        for effect in effects.values()
                    ])
                    retained_weights = 0.5 * (
                        forward_weights + base_weights
                    )
                    retained_residual = max_abs(
                        retained_weights - base_weights
                    )
                    maximum_retained_record_marginal_residual = max(
                        maximum_retained_record_marginal_residual,
                        retained_residual,
                    )

                    plus_weights = np.asarray([
                        born(effect, plus_operator, state)
                        for effect in effects.values()
                    ])
                    minus_weights = np.asarray([
                        born(effect, minus_operator, state)
                        for effect in effects.values()
                    ])
                    factor_residual = max(
                        max_abs(plus_weights - plus_factor * base_weights),
                        max_abs(minus_weights - minus_factor * base_weights),
                    )
                    maximum_port_factorization_residual = max(
                        maximum_port_factorization_residual,
                        factor_residual,
                    )
                    complete_residual = max_abs(
                        plus_weights + minus_weights - base_weights
                    )
                    maximum_complete_port_marginal_residual = max(
                        maximum_complete_port_marginal_residual,
                        complete_residual,
                    )

                    # A port can see the phase, but conditioned cylinder
                    # statistics remain identical because the joint weights
                    # factor as p(port|g,h) p(cylinder|final archive state).
                    for port_weights, port_factor in (
                        (plus_weights, plus_factor),
                        (minus_weights, minus_factor),
                    ):
                        port_probability = float(np.sum(port_weights))
                        if port_probability > TOL:
                            conditional = port_weights / port_probability
                            base_conditional = base_weights / np.sum(base_weights)
                            conditional_residual = max_abs(
                                conditional - base_conditional
                            )
                            correlation = max_abs(
                                port_weights
                                - port_probability * base_conditional
                            )
                            maximum_conditional_cylinder_residual = max(
                                maximum_conditional_cylinder_residual,
                                conditional_residual,
                            )
                            maximum_port_cylinder_correlation = max(
                                maximum_port_cylinder_correlation,
                                correlation,
                            )
                            row_maximum = max(
                                row_maximum, conditional_residual
                            )
                    tested_cells += 1

        baseline_rows.append({
            **triangle.sewing.serializable_baseline(baseline),
            "epsilon": epsilon,
            "effect_completeness_residual": effect_residual,
            "minimum_effect_eigenvalue": minimum,
            "maximum_conditional_cylinder_residual": row_maximum,
        })

    required_maximum_residual = max(
        maximum_effect_completeness_residual,
        maximum_order_output_state_residual,
        maximum_retained_record_marginal_residual,
        maximum_port_factorization_residual,
        maximum_complete_port_marginal_residual,
        maximum_conditional_cylinder_residual,
        maximum_port_cylinder_correlation,
        maximum_projective_loop_residual,
    )
    return {
        "name": name,
        "baselines": baseline_rows,
        "test_states": len(states),
        "ordered_write_pairs_per_baseline": len(labels) ** 2,
        "tested_state_pair_baseline_cells": tested_cells,
        "nontrivial_ordered_write_pairs_counted_with_baseline_multiplicity": (
            nontrivial_loop_count
        ),
        "maximum_projective_loop_residual": maximum_projective_loop_residual,
        "maximum_order_output_density_residual": (
            maximum_order_output_state_residual
        ),
        "maximum_retained_record_cylinder_marginal_residual": (
            maximum_retained_record_marginal_residual
        ),
        "largest_order_port_probability_shift_from_trivial_loop": (
            largest_order_port_probability_shift
        ),
        "maximum_complete_port_factorization_residual": (
            maximum_port_factorization_residual
        ),
        "maximum_complete_port_cylinder_marginal_residual": (
            maximum_complete_port_marginal_residual
        ),
        "maximum_conditional_cylinder_distribution_residual": (
            maximum_conditional_cylinder_residual
        ),
        "maximum_order_port_cylinder_correlation": (
            maximum_port_cylinder_correlation
        ),
        "minimum_effect_eigenvalue": minimum_effect_eigenvalue,
        "maximum_required_residual": required_maximum_residual,
        "pass": bool(
            required_maximum_residual < TOL
            and minimum_effect_eigenvalue > TOL
            and largest_order_port_probability_shift > 0.5
            and nontrivial_loop_count > 0
        ),
    }


def main():
    quantum = audit_realization(
        "noncommuting M3 cylinder triangle",
        triangle.weyl_qutrit_realization(),
    )
    commuting = audit_realization(
        "diagonal commuting cylinder control",
        triangle.commuting_control(),
    )
    result = {
        "experiment": "Weyl write-exchange loop x later cylinder-read interference",
        "analytic_identity": {
            "write_orders": "U=W_g W_h, V=W_h W_g",
            "central_loop": "U=chi(g,h)V",
            "archive_output": "U rho U^dagger = V rho V^dagger",
            "complete_interferometer": (
                "L_+/-=(U+/-V)/2, so p(s,+/-)=|chi+/-1|^2 p(s)/4"
            ),
            "consequence": (
                "the order port detects chi but factorizes from every later archive-only cylinder POVM"
            ),
        },
        "quantum_triangle": quantum,
        "commuting_control": commuting,
        "decision": {
            "intrinsic_Weyl_write_loop_exists": True,
            "loop_has_order_one_interferometer_signal": True,
            "later_noncommuting_cylinder_read_detects_loop_phase": False,
            "complete_ports_change_cylinder_growth_marginal": False,
            "commuting_control_is_excluded": False,
            "reason": (
                "the Weyl commutator is central, so the order degree of freedom factorizes from the final archive state"
            ),
            "what_would_be_new_physics": (
                "discarding/postselecting an order port, identifying a port with a geometric child, or supplying a joint order-archive effect"
            ),
            "verdict": (
                "The write loop carries a genuine phase and a complete order interferometer can read it, but the phase cannot backreact through the existing cylinder POVM. The noncommuting triangle and commuting control give the same null geometric result."
            ),
        },
        "premortem": {
            "analytical_test_first": "CLEAN: central factorization proved and enumerated",
            "observable": "CLEAN: complete cylinder marginal is the physical decision observable",
            "smuggled_assumption": "CLEAN: no port discarded or geometrically reinterpreted",
            "algorithmic_artifact": "CLEAN: all finite group pairs are exact",
            "effect_size": "CLEAN: port signal is order one while cylinder redistribution is zero",
            "simplest_alternative": "CLEAN: phase lives only in the order factor",
            "falsifier": "CLEAN: any nonzero complete-port cylinder redistribution",
        },
        "pass": bool(quantum["pass"] and commuting["pass"]),
    }
    output = HERE / "completion_location_weyl_write_read_interference_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    for row in (quantum, commuting):
        print(row["name"])
        print("  max residual:", row["maximum_required_residual"])
        print("  order-port shift:",
              row["largest_order_port_probability_shift_from_trivial_loop"])
        print("  cylinder marginal:",
              row["maximum_complete_port_cylinder_marginal_residual"])
        print("  port/cylinder correlation:",
              row["maximum_order_port_cylinder_correlation"])
    print(json.dumps(result["decision"], indent=2))
    print("saved", output)
    if not result["pass"]:
        raise AssertionError("write/read interference gate failed")


if __name__ == "__main__":
    main()
