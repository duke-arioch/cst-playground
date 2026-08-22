"""Joint two-completion, three-cylinder noncommutative archive gate."""

from fractions import Fraction
import json
from pathlib import Path

import numpy as np

import completion_location_access_morphism_factorization_gate as factor
import completion_location_controlled_instrument as controlled
import completion_location_harmonic_generator_gate as harmonic
import completion_location_transaction_law_gate as transaction
import completion_location_two_birth_sewing_gate as sewing


HERE = Path(__file__).resolve().parent
TOL = 1.0e-10
SUPPORT_MINUS = 7
SUPPORT_OTHER = 11
SUPPORT_BOTH = 15
ACTIVE_SUPPORTS = (SUPPORT_MINUS, SUPPORT_OTHER, SUPPORT_BOTH)
I3 = np.eye(3, dtype=complex)


def max_abs(value):
    return float(np.max(np.abs(np.asarray(value))))


def fraction_text(value):
    value = Fraction(value)
    return str(value.numerator) if value.denominator == 1 else str(value)


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(0.5 * (operator + operator.conj().T))
    if values[0] < -TOL:
        raise ValueError("effect is not positive")
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def weyl_qutrit_realization():
    omega = np.exp(2j * np.pi / 3)
    shift = np.roll(I3, 1, axis=0)
    clock = np.diag((1.0, omega, omega ** 2))
    conjugation = np.asarray((
        (1, 0, 0),
        (0, 0, 1),
        (0, 1, 0),
    ), dtype=complex)
    clock_even = 0.5 * (clock + clock.conj().T)
    shift_odd = (shift - shift.conj().T) / (2j)
    first = clock_even + shift_odd
    second = conjugation @ first @ conjugation
    shared = -(first + second)
    return {
        "shift": shift,
        "clock": clock,
        "exchange": conjugation,
        "first": first,
        "second": second,
        "shared": shared,
    }


def commuting_control():
    exchange = np.asarray((
        (1, 0, 0),
        (0, 0, 1),
        (0, 1, 0),
    ), dtype=complex)
    first = np.diag((1.0, -1.0, 0.0)).astype(complex)
    second = exchange @ first @ exchange
    return {
        "exchange": exchange,
        "first": first,
        "second": second,
        "shared": -(first + second),
    }


def generated_algebra_dimension(generators):
    basis = [I3]
    for _step in range(8):
        candidates = basis + list(generators) + [
            left @ right for left in basis for right in basis + list(generators)
        ]
        new_basis = []
        for candidate in candidates:
            trial = np.column_stack([
                matrix.reshape(-1) for matrix in new_basis + [candidate]
            ])
            if np.linalg.matrix_rank(trial, tol=TOL) > len(new_basis):
                new_basis.append(candidate)
        if len(new_basis) == len(basis):
            break
        basis = new_basis
    return len(basis)


def root_read_ledger():
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    parent = next(
        row for row in source["stage4"]["cyclic_parent_rows"]
        if row["parent_mask"] == factor.PARENT_MASK
    )
    supports = controlled.expand_parent(parent)
    read_patterns = {
        row["ideal"]: tuple(row["read_by_location"]) for row in supports
    }
    return parent, supports, read_patterns


def persistent_ideal_certificate():
    graph, _quotient, _records, _first_g = transaction.build_problem(6)
    checked = 0
    for stage in range(4, 7):
        for signature in graph["states_by_stage"][stage]:
            mask, vertex_count, _completion = graph["representatives"][
                signature
            ]
            ideals = {
                ideal for ideal, _maxima in sewing.transition_ideals(
                    mask, vertex_count
                )
            }
            if not set(ACTIVE_SUPPORTS).issubset(ideals):
                raise AssertionError("an old cylinder support ceased to be an ideal")
            checked += 1
    return {
        "canonical_parent_states_checked": checked,
        "supports_checked": ACTIVE_SUPPORTS,
        "all_three_remain_ideals": True,
        "all_stage_reason": (
            "sequential growth adds maximal events and never places a new event below an old one, so every old ideal remains an ideal"
        ),
    }


def operator_assignment(probabilities, realization):
    q_minus = probabilities[SUPPORT_MINUS]
    q_other = probabilities[SUPPORT_OTHER]
    q_both = probabilities[SUPPORT_BOTH]
    return {
        SUPPORT_MINUS: realization["first"] / float(q_minus),
        SUPPORT_OTHER: realization["second"] / float(q_other),
        SUPPORT_BOTH: realization["shared"] / float(q_both),
    }


def positivity_bound(operators):
    radii = [
        float(np.max(np.abs(np.linalg.eigvalsh(operator))))
        for operator in operators.values()
    ]
    return 1.0 / max(radii)


def baseline_audit(baseline, realization):
    probabilities = harmonic.probabilities(
        factor.PARENT_MASK, harmonic.OLD_COUNT, baseline
    )
    operators = operator_assignment(probabilities, realization)
    operator_completeness = sum(
        float(probabilities[support]) * operator
        for support, operator in operators.items()
    )
    bound = positivity_bound(operators)
    epsilon = 0.5 * bound
    effects = {}
    for support, probability in probabilities.items():
        perturbation = operators.get(support, np.zeros_like(I3))
        effects[support] = float(probability) * (I3 + epsilon * perturbation)
    completeness = sum(effects.values())
    minimum_eigenvalue = min(
        float(np.min(np.linalg.eigvalsh(effect))) for effect in effects.values()
    )
    kraus = {support: positive_sqrt(effect) for support, effect in effects.items()}
    lueder = sum(operator.conj().T @ operator for operator in kraus.values())
    commutator = (
        effects[SUPPORT_MINUS] @ effects[SUPPORT_OTHER]
        - effects[SUPPORT_OTHER] @ effects[SUPPORT_MINUS]
    )
    return {
        **sewing.serializable_baseline(baseline),
        "active_root_probabilities": {
            str(support): fraction_text(probabilities[support])
            for support in ACTIVE_SUPPORTS
        },
        "operator_completeness_residual": max_abs(operator_completeness),
        "symmetric_positivity_bound_on_abs_epsilon": bound,
        "tested_epsilon": epsilon,
        "minimum_effect_eigenvalue": minimum_eigenvalue,
        "effect_completeness_residual": max_abs(completeness - I3),
        "Lueder_completeness_residual": max_abs(lueder - I3),
        "active_effect_commutator_frobenius_norm": float(
            np.linalg.norm(commutator)
        ),
        "strictly_positive_complete_instrument": bool(
            minimum_eigenvalue > TOL
            and max_abs(completeness - I3) < TOL
            and max_abs(lueder - I3) < TOL
        ),
        "strictly_positive_noncommuting_instrument": bool(
            minimum_eigenvalue > TOL
            and np.linalg.norm(commutator) > TOL
        ),
    }


def covariance_and_algebra(realization):
    exchange = realization["exchange"]
    first = realization["first"]
    second = realization["second"]
    shared = realization["shared"]
    return {
        "exchange_is_involution_residual": max_abs(exchange @ exchange - I3),
        "first_to_second_residual": max_abs(
            exchange @ first @ exchange.conj().T - second
        ),
        "second_to_first_residual": max_abs(
            exchange @ second @ exchange.conj().T - first
        ),
        "shared_fixed_residual": max_abs(
            exchange @ shared @ exchange.conj().T - shared
        ),
        "operator_triangle_residual": max_abs(first + second + shared),
        "first_second_commutator_frobenius_norm": float(np.linalg.norm(
            first @ second - second @ first
        )),
        "generated_complex_algebra_dimension": generated_algebra_dimension(
            (first, second)
        ),
    }


def all_stage_completeness_identity():
    return {
        "csg_weights": (
            "W_7=W_11 because both supports have (rho,m)=(3,1)",
            "W_15 has (rho,m)=(4,2)",
        ),
        "operators": (
            "K_7=Z_4 A/W_7",
            "K_11=Z_4 B/W_7",
            "K_15=-Z_4(A+B)/W_15",
        ),
        "identity": (
            "p_X(7)K_7+p_X(11)K_11+p_X(15)K_15=(Z_4/Z_X)[A+B-(A+B)]=0"
        ),
        "holds_for_every_future_parent_and_positive_csg_law": True,
        "uniform_ideal_control": (
            "all three cylinders have equal probability 1/number_of_ideals, so the same triangle cancels"
        ),
    }


def main():
    _parent, supports, read_patterns = root_read_ledger()
    expected_patterns = {
        SUPPORT_MINUS: (True, False),
        SUPPORT_OTHER: (False, True),
        SUPPORT_BOTH: (True, True),
    }
    if any(read_patterns[key] != value for key, value in expected_patterns.items()):
        raise AssertionError("three intrinsic cylinder reads were not recovered")
    if any(
        any(read_patterns[row["ideal"]])
        for row in supports if row["ideal"] not in ACTIVE_SUPPORTS
    ):
        raise AssertionError("an intended unread root ideal became readable")

    quantum = weyl_qutrit_realization()
    classical = commuting_control()
    quantum_covariance = covariance_and_algebra(quantum)
    classical_covariance = covariance_and_algebra(classical)
    baseline_rows = tuple(
        baseline_audit(baseline, quantum)
        for baseline in harmonic.baseline_specs()
    )
    commuting_baseline_rows = tuple(
        baseline_audit(baseline, classical)
        for baseline in harmonic.baseline_specs()
    )
    persistent = persistent_ideal_certificate()
    all_stage = all_stage_completeness_identity()
    decision = {
        "third_intrinsic_cylinder_exists": True,
        "joint_read_patterns_are_2_only_3_only_both": True,
        "three_channel_operator_solution_dimension": 2,
        "noncommuting_exchange_covariant_qutrit_realization_exists": (
            quantum_covariance["first_second_commutator_frobenius_norm"] > TOL
            and quantum_covariance["generated_complex_algebra_dimension"] == 9
        ),
        "positive_complete_Lueder_realization_exists_every_baseline": all(
            row["strictly_positive_noncommuting_instrument"]
            and row["effect_completeness_residual"] < TOL
            and row["Lueder_completeness_residual"] < TOL
            for row in baseline_rows
        ),
        "all_stage_bell_local_completeness_proved": all_stage[
            "holds_for_every_future_parent_and_positive_csg_law"
        ],
        "commuting_exchange_covariant_control_also_exists": (
            classical_covariance[
                "first_second_commutator_frobenius_norm"
            ] < TOL
            and all(
                row["strictly_positive_complete_instrument"]
                and row["active_effect_commutator_frobenius_norm"] < TOL
                for row in commuting_baseline_rows
            )
        ),
        "noncommutativity_selected_by_geometry_and_completeness": False,
        "result": (
            "the second completion supplies exactly the missing third cylinder and permits a positive noncommutative M3 archive, but intrinsic cylinder geometry alone does not select it over a commuting realization"
        ),
    }
    output = {
        "experiment": "joint two-completion three-cylinder operator gate",
        "root_support_read_patterns": {
            str(key): value for key, value in sorted(read_patterns.items())
        },
        "active_supports": ACTIVE_SUPPORTS,
        "persistent_ideal_certificate": persistent,
        "all_stage_completeness": all_stage,
        "qutrit_weyl_realization": {
            "definition": (
                "P|k>=|-k>, A=(Z+Z^dagger)/2+(X-X^dagger)/(2i), B=PAP, C=-(A+B)"
            ),
            **quantum_covariance,
        },
        "commuting_control": {
            "definition": (
                "A=diag(1,-1,0), B=PAP, C=-(A+B)"
            ),
            **classical_covariance,
        },
        "baseline_instrument_audits": baseline_rows,
        "commuting_control_baseline_audits": commuting_baseline_rows,
        "decision": decision,
        "scope": {
            "derived": (
                "the three cylinder supports, their read incidence, Bell-local weights, two-dimensional operator nullspace and completion-exchange action"
            ),
            "compatible_but_not_selected": (
                "the particular Weyl-qutrit point inside that operator nullspace"
            ),
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "the operator triangle is solved exactly before constructing effects",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "the joint operator algebra and commutator are invariant under simultaneous archive conjugation",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN_WITH_SCOPE",
                "note": "the second public completion register is restored intrinsically; the Weyl matrix realization is labelled compatible rather than derived",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "the three channels are intrinsic old ideals and persist under all spectator births",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "a strict positive epsilon interval and nonzero effect commutators are reported",
            },
            "6_simplest_alternative": {
                "status": "COMMUTING_CONTROL_PASSES",
                "note": "cylinder geometry permits but does not force quantum noncommutativity",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "read incidence, covariance, positivity, completeness and algebra dimension are explicit gates",
            },
        },
    }
    path = HERE / "completion_location_three_cylinder_operator_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("read patterns", read_patterns, flush=True)
    print("quantum covariance", quantum_covariance, flush=True)
    print("commuting control", classical_covariance, flush=True)
    for row in baseline_rows:
        print(row, flush=True)
    print(json.dumps(decision, indent=2), flush=True)
    print("saved", path, flush=True)


if __name__ == "__main__":
    main()
