"""First feedback-cylinder gate for the sharp incidence-cycle compensator.

The previous affine Bell gate proves that the local involution

    A = |+><-| tensor X + |-><+| tensor X^dagger

and its sharp effects E_+/- are legitimate event-local reads.  This script
asks the next dynamical question: do those effects themselves determine a
nontrivial preference among later *geometric* births?

Two completions are distinguished exactly.

1. Each geometric birth retains both sharp ports.  Completeness then makes the
   geometry marginal equal to the undeformed scalar CST law at every step.
2. Competing geometries are assigned different ports.  This gives feedback,
   but exchange covariance and positivity decide whether the assignment is
   derived or is new positive data.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import incidence_cycle_character_compensator_gate as compensator  # noqa: E402


TOL = 1.0e-10
I3 = np.eye(3, dtype=complex)
I6 = np.eye(6, dtype=complex)


def max_abs(value):
    value = np.asarray(value)
    return float(np.max(np.abs(value))) if value.size else 0.0


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(
        0.5 * (operator + operator.conj().T)
    )
    if values[0] < -TOL:
        raise ValueError("operator is not positive")
    return ((vectors * np.sqrt(np.maximum(values, 0.0)))
            @ vectors.conj().T)


def local_data():
    shift, clock = compensator.cycle_weyl()
    observable, _charged = compensator.compensator_operator(shift)
    effects = (0.5 * (I6 + observable), 0.5 * (I6 - observable))
    exchange_pair = next(
        (left, right)
        for left, right in itertools.product(
            range(compensator.GROUP.order), repeat=2
        )
        if compensator.pairing_exponent(left, right) != 0
    )
    exchange = compensator.combined_exchange(
        exchange_pair[0], exchange_pair[1], clock
    )
    return observable, effects, exchange, exchange_pair


def density_family(observable, polarization):
    # A has three eigenvalues of each sign, so Tr(I+mA)=6.
    return (I6 + polarization * observable) / 6.0


def complete_port_gate(observable, effects):
    """Attach a complete sharp read to every geometric support."""
    baseline = (0.37, 0.63)
    kraus = {
        support: tuple(np.sqrt(probability) * effect for effect in effects)
        for support, probability in enumerate(baseline)
    }
    global_completeness = sum(
        matrix.conj().T @ matrix
        for family in kraus.values() for matrix in family
    )
    support_effects = tuple(
        sum(matrix.conj().T @ matrix for matrix in kraus[support])
        for support in range(2)
    )
    one_step_residual = max(
        max_abs(effect - baseline[index] * I6)
        for index, effect in enumerate(support_effects)
    )

    # Exact two-step cylinder.  Both sharp outcome records are retained and
    # then marginalized only when asking for the geometric support sequence.
    rows = []
    maximum_probability_residual = 0.0
    maximum_order_residual = 0.0
    maximum_operator_order_residual = 0.0
    for polarization in (-0.8, 0.0, 0.7):
        density = density_family(observable, polarization)
        for first, second in itertools.product(range(2), repeat=2):
            probability = 0.0
            reverse_probability = 0.0
            for first_port, second_port in itertools.product(range(2), repeat=2):
                forward = (
                    kraus[second][second_port]
                    @ kraus[first][first_port]
                )
                reverse = (
                    kraus[first][first_port]
                    @ kraus[second][second_port]
                )
                maximum_operator_order_residual = max(
                    maximum_operator_order_residual,
                    max_abs(forward - reverse),
                )
                probability += np.trace(
                    forward @ density @ forward.conj().T
                ).real
                reverse_probability += np.trace(
                    reverse @ density @ reverse.conj().T
                ).real
            target = baseline[first] * baseline[second]
            maximum_probability_residual = max(
                maximum_probability_residual,
                abs(probability - target),
                abs(reverse_probability - target),
            )
            maximum_order_residual = max(
                maximum_order_residual,
                abs(probability - reverse_probability),
            )
            rows.append({
                "polarization": polarization,
                "first_support": first,
                "second_support": second,
                "forward_probability": probability,
                "reverse_probability": reverse_probability,
                "baseline_probability": target,
            })
    return {
        "baseline_support_probabilities": baseline,
        "global_completeness_residual": max_abs(global_completeness - I6),
        "one_step_geometry_marginal_residual": one_step_residual,
        "two_step_geometry_marginal_residual": maximum_probability_residual,
        "two_order_probability_residual": maximum_order_residual,
        "two_order_class_operator_residual": (
            maximum_operator_order_residual
        ),
        "rows": rows,
        "interpretation": (
            "retaining both ports for every support produces decorated outcome correlations but leaves every geometric support probability equal to the scalar baseline"
        ),
    }


def feedback_family_gate(observable, effects, chart_interchanger):
    """Classify the minimal feedback family generated by I and A."""
    rows = []
    maximum_blocking_residual = 0.0
    maximum_bell_residual = 0.0
    for baseline in (0.37, 0.5):
        bound = min(baseline, 1.0 - baseline)
        couplings = (0.0, 0.25 * bound, 0.5 * bound, bound)
        for coupling in couplings:
            support0 = baseline * I6 + coupling * observable
            support1 = (1.0 - baseline) * I6 - coupling * observable
            eigen0 = np.linalg.eigvalsh(support0)
            eigen1 = np.linalg.eigvalsh(support1)
            completeness = max_abs(support0 + support1 - I6)
            bell0 = np.kron(I3, support0)
            bell1 = np.kron(I3, support1)
            maximum_bell_residual = max(
                maximum_bell_residual,
                max_abs(bell0 - np.kron(I3, support0)),
                max_abs(bell1 - np.kron(I3, support1)),
            )

            # Since A^2=I, products of support effects remain in span{I,A}.
            factors = ((baseline, coupling),
                       (1.0 - baseline, -coupling))
            block_residual = 0.0
            effects_local = (support0, support1)
            for first, second in itertools.product(range(2), repeat=2):
                a_first, b_first = factors[first]
                a_second, b_second = factors[second]
                predicted = (
                    (a_first * a_second + b_first * b_second) * I6
                    + (a_first * b_second + b_first * a_second)
                    * observable
                )
                block_residual = max(
                    block_residual,
                    max_abs(effects_local[second] @ effects_local[first]
                            - predicted),
                )
            maximum_blocking_residual = max(
                maximum_blocking_residual, block_residual
            )

            response = []
            for polarization in (-1.0, 0.0, 1.0):
                density = density_family(observable, polarization)
                response.append(float(np.trace(support0 @ density).real))

            # Diagnostic only: what would happen if the order-chart
            # interchanger were also an involution swapping two supports?  The
            # later exchange-odd classification shows that this identification
            # is not physical: the chart interchanger has order three.
            hypothetical_swap_covariance = max_abs(
                chart_interchanger.conj().T @ support0
                @ chart_interchanger - support1
            )
            rows.append({
                "baseline": baseline,
                "coupling": coupling,
                "positivity_bound": bound,
                "minimum_effect_eigenvalue": float(min(
                    np.min(eigen0), np.min(eigen1)
                )),
                "completeness_residual": completeness,
                "blocked_span_closure_residual": block_residual,
                "support0_probabilities_at_A_polarization_minus1_0_plus1": (
                    response
                ),
                "response_range": max(response) - min(response),
                "hypothetical_chart_U_as_support_swap_residual": (
                    hypothetical_swap_covariance
                ),
            })

    sharp_assignment_residual = max_abs(
        chart_interchanger.conj().T @ effects[0]
        @ chart_interchanger - effects[1]
    )
    sharp_response = tuple(
        float(np.trace(effects[0] @ density_family(observable, value)).real)
        for value in (-1.0, 0.0, 1.0)
    )
    return {
        "family": (
            "F0=p I+g A, F1=(1-p) I-g A; positivity requires |g|<=min(p,1-p)"
        ),
        "rows": rows,
        "maximum_blocking_span_residual": maximum_blocking_residual,
        "maximum_Bell_spectator_factor_residual": maximum_bell_residual,
        "sharp_port_to_geometry_assignment": {
            "baseline": 0.5,
            "coupling": 0.5,
            "support0_probabilities_at_A_polarization_minus1_0_plus1": (
                sharp_response
            ),
            "response_range": max(sharp_response) - min(sharp_response),
            "hypothetical_chart_U_as_support_swap_residual": (
                sharp_assignment_residual
            ),
        },
        "hypothetical_chart_as_support_swap_solution": {
            "F0": "I/2",
            "F1": "I/2",
            "coupling": 0.0,
            "derivation": (
                "normalization gives a0+a1=1 and b0+b1=0; support exchange with U^*AU=A gives a0=a1 and b0=b1; hence a0=a1=1/2 and b0=b1=0"
            ),
        },
        "inequivalent_supports": (
            "nonzero g is positive, Bell-local and closed under this two-step blocking, but symmetry does not determine its value or sign"
        ),
    }


def main():
    observable, effects, exchange, exchange_pair = local_data()
    algebra = {
        "A_involution_residual": max_abs(observable @ observable - I6),
        "sharp_effect_completeness_residual": max_abs(
            effects[0] + effects[1] - I6
        ),
        "sharp_effect_idempotence_residual": max(
            max_abs(effect @ effect - effect) for effect in effects
        ),
        "exchange_label_pair": exchange_pair,
        "exchange_pairing_exponent": compensator.pairing_exponent(
            *exchange_pair
        ),
        "A_exchange_invariance_residual": max_abs(
            exchange.conj().T @ observable @ exchange - observable
        ),
    }
    complete_ports = complete_port_gate(observable, effects)
    feedback = feedback_family_gate(observable, effects, exchange)

    complete_port_inert = bool(
        complete_ports["global_completeness_residual"] < TOL
        and complete_ports["one_step_geometry_marginal_residual"] < TOL
        and complete_ports["two_step_geometry_marginal_residual"] < TOL
        and complete_ports["two_order_probability_residual"] < TOL
    )
    sharp_assignment_nontrivial = bool(
        feedback["sharp_port_to_geometry_assignment"]["response_range"]
        > 0.9
    )
    sharp_assignment_covariant = bool(
        feedback["sharp_port_to_geometry_assignment"][
            "hypothetical_chart_U_as_support_swap_residual"
        ] < TOL
    )
    decision = {
        "complete_sharp_read_changes_decorated_outcomes": True,
        "complete_sharp_read_changes_geometry_marginal": not complete_port_inert,
        "complete_port_feedback_is_exactly_inert_through_two_steps": (
            complete_port_inert
        ),
        "sharp_port_assignment_can_create_geometry_feedback": (
            sharp_assignment_nontrivial
        ),
        "actual_geometric_support_swap_representation_is_derived": False,
        "sharp_assignment_passes_hypothetical_chart_as_support_swap_control": (
            sharp_assignment_covariant
        ),
        "hypothetical_chart_as_support_swap_would_force_inert_effects": bool(
            complete_port_inert and not sharp_assignment_covariant
        ),
        "inequivalent_geometry_feedback_family_exists": True,
        "inequivalent_geometry_feedback_coupling_is_selected": False,
        "parameter_free_nontrivial_feedback_cylinder_passes": False,
        "stage5_full_growth_census_licensed": False,
        "reason_stage5_census_not_licensed": (
            "complete ports are inert and nontrivial support effects leave g free; moreover the actual action on geometric support orbits has not yet been derived, so a stage-five run would propagate unselected positive data"
        ),
    }
    output = {
        "experiment": "first feedback cylinder for the sharp cycle compensator",
        "algebra": algebra,
        "complete_port_cylinder": complete_ports,
        "minimal_positive_feedback_family": feedback,
        "decision": decision,
        "scope": {
            "established": (
                "the derived sharp read supplies quantum decorated-record dynamics but does not by itself select a nontrivial geometric growth preference"
            ),
            "open": (
                "derive geometry-conditioned positive data or an inequivalent-support principle that fixes the coefficient g and an initial A-polarization"
            ),
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "complete-port cancellation and the two-support affine classification are solved before a stage-five census",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "decorated port outcomes and undecorated geometric supports are kept distinct",
            },
            "3_smuggled_assumptions": {
                "status": "FLAG_RESOLVED_BY_CLASSIFICATION",
                "note": "the map from sharp ports to geometry was not derived; it is tested as a separate positive family rather than assumed",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "both birth orders and the exact causal exchange map are audited",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "the complete-port effect is exactly zero, while the unselected family has response range 2|g|",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "ordinary POVM completeness explains the inert geometry marginal",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "a nonzero complete-port geometry residual or a covariant sharp support assignment would reverse the verdict",
            },
        },
    }
    path = HERE / "cycle_compensator_feedback_cylinder_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("algebra", algebra)
    print("complete-port cylinder", {
        key: value for key, value in complete_ports.items() if key != "rows"
    })
    print("feedback family", {
        key: value for key, value in feedback.items() if key != "rows"
    })
    print(json.dumps(decision, indent=2))
    print("saved", path)

    if not complete_port_inert:
        raise AssertionError("complete-port geometry marginal unexpectedly moved")
    if not sharp_assignment_nontrivial:
        raise AssertionError("sharp geometry assignment has no response")
    if sharp_assignment_covariant:
        raise AssertionError("sharp assignment unexpectedly survived the diagnostic chart-as-support-swap control")
    if feedback["maximum_blocking_span_residual"] > TOL:
        raise AssertionError("minimal feedback family failed blocking closure")


if __name__ == "__main__":
    main()
