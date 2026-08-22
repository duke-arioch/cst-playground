"""Couple the three-cylinder operator triangle to the certified Weyl transport.

The gate separates three logically different demands:

1. functorial transport covariance, which is forced by the archive;
2. fixed-frame Weyl invariance, which would discard the transported frame; and
3. irreducibility of the read algebra, which would be an extra quantum axiom.

The commuting control is carried through every test.  This prevents ordinary
unitary covariance from being mistaken for a selector of noncommutativity.
"""

from __future__ import annotations

import importlib.util
import itertools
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
    "triangle_transport_source", "completion_location_three_cylinder_operator_gate.py"
)
archive = load_module("triangle_transport_archive", "weyl_archive_functor.py")


def max_abs(value):
    return float(np.max(np.abs(np.asarray(value))))


def adjoint(unitary, operator):
    return unitary @ operator @ unitary.conj().T


def matrix_span_dimension(matrices):
    if not matrices:
        return 0
    stacked = np.column_stack([matrix.reshape(-1) for matrix in matrices])
    return int(np.linalg.matrix_rank(stacked, tol=TOL))


def commutant_dimension(generators):
    """Complex dimension of {T: [T,G]=0 for every generator G}."""
    equations = []
    for generator in generators:
        equations.append(
            np.kron(generator.T, I3) - np.kron(I3, generator)
        )
    return 9 - int(np.linalg.matrix_rank(np.vstack(equations), tol=TOL))


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(0.5 * (operator + operator.conj().T))
    if values[0] < -TOL:
        raise ValueError("operator is not positive")
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def centered_triangle(realization):
    return (
        realization["first"],
        realization["second"],
        realization["shared"],
    )


def permutation_closure_residual(transformed, original):
    return min(
        max(max_abs(transformed[index] - original[target])
            for index, target in enumerate(permutation))
        for permutation in itertools.permutations(range(3))
    )


def audit_realization(name, realization):
    operators = centered_triangle(realization)
    exchange = realization["exchange"]
    labels = archive.LABELS
    weyl = archive.WEYL

    triangle_residual = max_abs(sum(operators))
    transport_triangle_residual = 0.0
    composition_residual = 0.0
    projective_product_residual = 0.0
    exchange_transport_residual = 0.0
    fixed_frame_residual = 0.0
    permutation_residuals = []
    orbit = []

    for label, unitary in zip(labels, weyl):
        transported = tuple(adjoint(unitary, operator) for operator in operators)
        orbit.extend(transported)
        transport_triangle_residual = max(
            transport_triangle_residual, max_abs(sum(transported))
        )
        fixed_frame_residual = max(
            fixed_frame_residual,
            *(max_abs(left - right)
              for left, right in zip(transported, operators)),
        )
        permutation_residuals.append(
            permutation_closure_residual(transported, operators)
        )

        inverse_label = tuple((-value) % 3 for value in label)
        inverse_unitary = weyl[labels.index(inverse_label)]
        # Completion exchange sends cylinder 7 <-> 11 and fixes 15.  It also
        # reverses both Weyl coordinates.  Global Weyl phases disappear in Ad.
        exchanged = (
            adjoint(exchange, transported[0]),
            adjoint(exchange, transported[1]),
            adjoint(exchange, transported[2]),
        )
        exchange_target = (
            adjoint(inverse_unitary, operators[1]),
            adjoint(inverse_unitary, operators[0]),
            adjoint(inverse_unitary, operators[2]),
        )
        exchange_transport_residual = max(
            exchange_transport_residual,
            *(max_abs(left - right)
              for left, right in zip(exchanged, exchange_target)),
        )

    for left_label, left_unitary in zip(labels, weyl):
        for right_label, right_unitary in zip(labels, weyl):
            total_label = archive.add(left_label, right_label)
            total_unitary = weyl[labels.index(total_label)]
            phase = archive.multiplication_phase(left_label, right_label)
            projective_product_residual = max(
                projective_product_residual,
                max_abs(left_unitary @ right_unitary - phase * total_unitary),
            )
            for operator in operators:
                sequential = adjoint(
                    left_unitary, adjoint(right_unitary, operator)
                )
                direct = adjoint(total_unitary, operator)
                composition_residual = max(
                    composition_residual, max_abs(sequential - direct)
                )

    twirls = tuple(
        sum(adjoint(unitary, operator) for unitary in weyl) / len(weyl)
        for operator in operators
    )
    twirl_to_trace_residual = max(
        max_abs(twirl - np.trace(operator) * I3 / 3.0)
        for twirl, operator in zip(twirls, operators)
    )
    twirled_response_norm = max(float(np.linalg.norm(twirl)) for twirl in twirls)

    # One strictly positive triangle instrument is enough to test that the
    # Lueder construction itself is natural under the transported frame.
    radii = [
        float(np.max(np.abs(np.linalg.eigvalsh(operator))))
        for operator in operators
    ]
    epsilon = 0.25 / max(radii)
    active_effects = tuple((I3 + epsilon * operator) / 3.0
                           for operator in operators)
    active_kraus = tuple(positive_sqrt(effect) for effect in active_effects)
    effect_completeness_residual = max_abs(sum(active_effects) - I3)
    lueder_completeness_residual = max_abs(
        sum(item.conj().T @ item for item in active_kraus) - I3
    )
    minimum_effect_eigenvalue = min(
        float(np.min(np.linalg.eigvalsh(effect))) for effect in active_effects
    )
    sqrt_covariance_residual = 0.0
    transported_lueder_residual = 0.0
    for unitary in weyl:
        transported_effects = tuple(
            adjoint(unitary, effect) for effect in active_effects
        )
        transported_kraus = tuple(
            positive_sqrt(effect) for effect in transported_effects
        )
        sqrt_covariance_residual = max(
            sqrt_covariance_residual,
            *(max_abs(found - adjoint(unitary, expected))
              for found, expected in zip(transported_kraus, active_kraus)),
        )
        transported_lueder_residual = max(
            transported_lueder_residual,
            max_abs(sum(item.conj().T @ item
                        for item in transported_kraus) - I3),
        )

    algebra_dimension = triangle.generated_algebra_dimension(operators[:2])
    commute_norm = float(np.linalg.norm(
        operators[0] @ operators[1] - operators[1] @ operators[0]
    ))
    orbit_pair_commutator_norm = 0.0
    for first in orbit:
        for second in orbit:
            orbit_pair_commutator_norm = max(
                orbit_pair_commutator_norm,
                float(np.linalg.norm(first @ second - second @ first)),
            )

    required_maximum_residual = max(
        triangle_residual,
        transport_triangle_residual,
        composition_residual,
        projective_product_residual,
        exchange_transport_residual,
        twirl_to_trace_residual,
        effect_completeness_residual,
        lueder_completeness_residual,
        sqrt_covariance_residual,
        transported_lueder_residual,
    )
    return {
        "name": name,
        "archive_required_transport": {
            "operator_triangle_residual": triangle_residual,
            "transported_triangle_residual": transport_triangle_residual,
            "projective_Weyl_product_residual": projective_product_residual,
            "adjoint_composition_residual": composition_residual,
            "completion_exchange_transport_square_residual": (
                exchange_transport_residual
            ),
            "minimum_test_effect_eigenvalue": minimum_effect_eigenvalue,
            "effect_completeness_residual": effect_completeness_residual,
            "Lueder_completeness_residual": lueder_completeness_residual,
            "positive_sqrt_transport_covariance_residual": (
                sqrt_covariance_residual
            ),
            "transported_Lueder_completeness_residual": (
                transported_lueder_residual
            ),
            "maximum_residual": required_maximum_residual,
            "pass": bool(
                required_maximum_residual < TOL
                and minimum_effect_eigenvalue > TOL
            ),
        },
        "fixed_frame_tests": {
            "Weyl_invariance_residual": fixed_frame_residual,
            "worst_best_three_outcome_permutation_residual": max(
                permutation_residuals
            ),
            "nonidentity_frames_with_no_exact_outcome_permutation": sum(
                residual > TOL for residual in permutation_residuals[1:]
            ),
            "Weyl_twirl_to_trace_residual": twirl_to_trace_residual,
            "twirled_centered_response_norm": twirled_response_norm,
            "nontrivial_fixed_frame_read_pass": bool(
                fixed_frame_residual < TOL and twirled_response_norm > TOL
            ),
        },
        "algebra_tests": {
            "first_second_commutator_frobenius_norm": commute_norm,
            "generated_algebra_dimension": algebra_dimension,
            "commutant_dimension": commutant_dimension(operators[:2]),
            "Weyl_adjoint_orbit_linear_span_dimension": (
                matrix_span_dimension(orbit)
            ),
            "maximum_cross_frame_orbit_commutator_frobenius_norm": (
                orbit_pair_commutator_norm
            ),
            "irreducible_read_postulate_pass": bool(
                algebra_dimension == 9
                and commutant_dimension(operators[:2]) == 1
            ),
        },
    }


def main():
    quantum = audit_realization(
        "exchange-covariant noncommuting qutrit triangle",
        triangle.weyl_qutrit_realization(),
    )
    commuting = audit_realization(
        "exchange-covariant diagonal commuting control",
        triangle.commuting_control(),
    )

    required_both_pass = (
        quantum["archive_required_transport"]["pass"]
        and commuting["archive_required_transport"]["pass"]
    )
    fixed_frame_kills_both = (
        not quantum["fixed_frame_tests"]["nontrivial_fixed_frame_read_pass"]
        and not commuting["fixed_frame_tests"]["nontrivial_fixed_frame_read_pass"]
        and quantum["fixed_frame_tests"]["twirled_centered_response_norm"] < TOL
        and commuting["fixed_frame_tests"]["twirled_centered_response_norm"] < TOL
    )
    irreducibility_separates = (
        quantum["algebra_tests"]["irreducible_read_postulate_pass"]
        and not commuting["algebra_tests"]["irreducible_read_postulate_pass"]
    )
    result = {
        "experiment": "three-cylinder triangle x support-Weyl transport gate",
        "certified_archive_input": {
            "group": "Z3 x Z3",
            "Weyl_convention": "W_(f,p)=X^f Z^p",
            "cocycle": "sigma(g,h)=omega^(p_g f_h)",
            "completion_exchange_action": "(f,p)->(-f,-p)",
        },
        "quantum_triangle": quantum,
        "commuting_control": commuting,
        "decision": {
            "functorial_transport_and_interchanger_squares": (
                "BOTH PASS" if required_both_pass else "FAIL"
            ),
            "three_public_cylinder_labels_close_under_full_Weyl_action": False,
            "discarding_the_frame_by_full_Weyl_invariance": (
                "KILLS BOTH CENTERED RESPONSES" if fixed_frame_kills_both
                else "UNRESOLVED"
            ),
            "irreducibility_would_select_M3": irreducibility_separates,
            "irreducibility_is_derived_by_archive_functoriality": False,
            "noncommutativity_selected_by_the_certified_combined_structure": False,
            "verdict": (
                "The projective Weyl cocycle is visible in vector transport but "
                "its phase cancels in adjoint transport of effects. Consequently "
                "the noncommuting triangle and the commuting control obey the same "
                "archive functoriality and completion-exchange squares. Demanding "
                "a fixed Weyl-invariant read instead twirls either centered response "
                "to zero. Only an additional irreducibility/faithful-read axiom "
                "selects M3, so this coupling does not yet derive quantum "
                "noncommutativity from CST."
            ),
        },
        "premortem": {
            "analytical_identity": (
                "Ad(W_g)Ad(W_h)=Ad(W_(g+h)) because the projective cocycle is central"
            ),
            "public_label_check": (
                "all six permutations of the three fixed cylinder outcomes were tested"
            ),
            "commuting_control": "carried through every archive-required square",
            "smuggled_assumption_check": (
                "irreducibility is reported as an optional postulate, not a consequence"
            ),
            "falsifier": (
                "selection required the commuting control to fail an independently certified archive square"
            ),
        },
        "pass": bool(
            required_both_pass and fixed_frame_kills_both
            and irreducibility_separates
        ),
    }
    output = HERE / "completion_location_triangle_weyl_transport_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    for row in (quantum, commuting):
        print(row["name"])
        print("  required transport:", row["archive_required_transport"])
        print("  fixed frame:", row["fixed_frame_tests"])
        print("  algebra:", row["algebra_tests"])
    print(json.dumps(result["decision"], indent=2))
    print("saved", output)
    if not result["pass"]:
        raise AssertionError("triangle/Weyl transport audit failed")


if __name__ == "__main__":
    main()
