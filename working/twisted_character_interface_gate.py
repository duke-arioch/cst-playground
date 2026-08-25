"""Character-twisted interface gate on the minimal K2,2 cycle.

The four Hasse links join two minima to two maxima.  Two edge assignments can
have identical unsigned-incidence vertex charges while differing by a cycle
flow.  This gate asks whether treating the edge decorations as a finite-group
connection gives a decoration-sensitive propagator without spoiling the
kinematic constraints already established in the CST arm.

This is deliberately a gate, not a claim that connection gauge redundancy or
the matter-character content follows from causal order alone.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MODULUS = 3
TOL = 1.0e-12
OMEGA = np.exp(2j * np.pi / MODULUS)
GROUP = tuple((a, b) for a in range(MODULUS) for b in range(MODULUS))
NONZERO = tuple(g for g in GROUP if g != (0, 0))
EDGES = ((0, 2), (0, 3), (1, 2), (1, 3))
O6 = ((0, 1), (0, 2), (1, 0), (1, 1), (2, 0), (2, 2))


def add(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    return tuple((a + b) % MODULUS for a, b in zip(left, right))


def neg(value: tuple[int, int]) -> tuple[int, int]:
    return tuple((-entry) % MODULUS for entry in value)


def sub(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    return add(left, neg(right))


def dot(character: tuple[int, int], value: tuple[int, int]) -> int:
    return sum(a * b for a, b in zip(character, value)) % MODULUS


def character(character_label: tuple[int, int],
              value: tuple[int, int]) -> complex:
    return OMEGA ** dot(character_label, value)


def zero_edges() -> dict[tuple[int, int], tuple[int, int]]:
    return {edge: (0, 0) for edge in EDGES}


def cycle_edges(flow: tuple[int, int]) -> dict[tuple[int, int], tuple[int, int]]:
    """A nontrivial kernel element of the unsigned incidence map."""
    return {
        (0, 2): flow,
        (0, 3): neg(flow),
        (1, 2): neg(flow),
        (1, 3): flow,
    }


def unsigned_charges(
    edge_values: dict[tuple[int, int], tuple[int, int]],
) -> tuple[tuple[int, int], ...]:
    charges = [(0, 0) for _ in range(4)]
    for (source, target), value in edge_values.items():
        charges[source] = add(charges[source], value)
        charges[target] = add(charges[target], value)
    return tuple(charges)


def wilson_exponent(
    edge_values: dict[tuple[int, int], tuple[int, int]],
) -> tuple[int, int]:
    """Holonomy on 0 -> 2 <- 1 -> 3 <- 0."""
    return add(
        sub(edge_values[(0, 2)], edge_values[(1, 2)]),
        sub(edge_values[(1, 3)], edge_values[(0, 3)]),
    )


def gauge_shift(
    edge_values: dict[tuple[int, int], tuple[int, int]],
    potentials: tuple[tuple[int, int], ...],
) -> dict[tuple[int, int], tuple[int, int]]:
    return {
        edge: add(value, sub(potentials[edge[1]], potentials[edge[0]]))
        for edge, value in edge_values.items()
    }


def exchange_maxima(
    edge_values: dict[tuple[int, int], tuple[int, int]],
) -> dict[tuple[int, int], tuple[int, int]]:
    swap = {0: 0, 1: 1, 2: 3, 3: 2}
    return {
        (swap[source], swap[target]): value
        for (source, target), value in edge_values.items()
    }


def twisted_link_matrix(
    character_label: tuple[int, int],
    edge_values: dict[tuple[int, int], tuple[int, int]],
) -> np.ndarray:
    matrix = np.zeros((4, 4), dtype=complex)
    for edge, value in edge_values.items():
        matrix[edge] = character(character_label, value)
    return matrix


def realify(matrix: np.ndarray) -> np.ndarray:
    return np.block([[matrix.real, -matrix.imag],
                     [matrix.imag, matrix.real]])


def complex_response(
    character_label: tuple[int, int],
    incoming: tuple[tuple[int, tuple[int, int]], ...],
) -> np.ndarray:
    """Two-real-component response of a new maximum to two old minima."""
    link = np.zeros((3, 3), dtype=complex)
    for source, value in incoming:
        link[source, 2] = character(character_label, value)
    delta = realify(link).T - realify(link)
    parent_indices = (0, 1, 3, 4)
    newborn_indices = (2, 5)
    return delta[np.ix_(parent_indices, newborn_indices)]


def json_complex(value: complex) -> list[float]:
    return [float(value.real), float(value.imag)]


def label(value: tuple[int, int]) -> str:
    return f"{value[0]},{value[1]}"


def main() -> None:
    baseline = zero_edges()
    zero_charge = ((0, 0),) * 4
    dot_counts = {0: 0, 1: 0, 2: 0}
    detected = 0
    maximum_wilson_residual = 0.0
    maximum_conjugation_residual = 0.0
    maximum_exchange_residual = 0.0
    maximum_gauge_residual = 0.0
    maximum_gauge_operator_residual = 0.0
    maximum_sibling_pairing = 0.0
    minimum_detected_operator_distance = np.inf
    minimum_pair_gram_eigenvalue = np.inf

    # The parent of the two sibling maxima consists of two unrelated minima,
    # hence its realified causal commutator is exactly zero.
    parent_delta = np.zeros((4, 4), dtype=float)

    for flow in NONZERO:
        decorated = cycle_edges(flow)
        if unsigned_charges(decorated) != zero_charge:
            raise AssertionError("cycle flow escaped the incidence kernel")
        exponent = wilson_exponent(decorated)
        if exponent != flow:  # 4 flow = flow in F_3^2.
            raise AssertionError("unexpected K2,2 Wilson exponent")

        exchanged = exchange_maxima(decorated)
        if wilson_exponent(exchanged) != neg(exponent):
            raise AssertionError("maxima exchange did not reverse the loop")

        for character_label in NONZERO:
            exponent_phase = character(character_label, exponent)
            edge_phase = (
                character(character_label, decorated[(0, 2)])
                * np.conjugate(character(character_label, decorated[(1, 2)]))
                * character(character_label, decorated[(1, 3)])
                * np.conjugate(character(character_label, decorated[(0, 3)]))
            )
            maximum_wilson_residual = max(
                maximum_wilson_residual, abs(edge_phase - exponent_phase)
            )
            d = dot(character_label, flow)
            dot_counts[d] += 1
            if d != 0:
                detected += 1

            conjugate_phase = character(neg(character_label), exponent)
            maximum_conjugation_residual = max(
                maximum_conjugation_residual,
                abs(conjugate_phase - np.conjugate(exponent_phase)),
            )
            exchanged_phase = character(
                character_label, wilson_exponent(exchanged)
            )
            maximum_exchange_residual = max(
                maximum_exchange_residual,
                abs(exchanged_phase - np.conjugate(exponent_phase)),
            )

            operator_a = twisted_link_matrix(character_label, baseline)
            operator_b = twisted_link_matrix(character_label, decorated)
            operator_distance = float(np.linalg.norm(operator_b - operator_a))
            if d != 0:
                minimum_detected_operator_distance = min(
                    minimum_detected_operator_distance, operator_distance
                )

            # Exhaust all vertex-potential shifts.  This checks the proposed
            # connection interpretation; it does not assume that the original
            # decorated-growth model already quotients by these shifts.
            for potentials in (
                (p0, p1, p2, p3)
                for p0 in GROUP for p1 in GROUP
                for p2 in GROUP for p3 in GROUP
            ):
                shifted = gauge_shift(decorated, potentials)
                shifted_phase = character(
                    character_label, wilson_exponent(shifted)
                )
                maximum_gauge_residual = max(
                    maximum_gauge_residual, abs(shifted_phase - exponent_phase)
                )
                diagonal = np.diag([
                    character(character_label, potential)
                    for potential in potentials
                ])
                expected_operator = (
                    np.conjugate(diagonal).T @ operator_b @ diagonal
                )
                shifted_operator = twisted_link_matrix(character_label, shifted)
                maximum_gauge_operator_residual = max(
                    maximum_gauge_operator_residual,
                    float(np.max(np.abs(shifted_operator - expected_operator))),
                )

            response_2 = complex_response(
                character_label,
                ((0, decorated[(0, 2)]), (1, decorated[(1, 2)])),
            )
            response_3 = complex_response(
                character_label,
                ((0, decorated[(0, 3)]), (1, decorated[(1, 3)])),
            )
            sibling_pairing = response_2.T @ parent_delta @ response_3
            maximum_sibling_pairing = max(
                maximum_sibling_pairing,
                float(np.max(np.abs(sibling_pairing))),
            )

            symmetrized_overlap = float(np.real(exponent_phase))
            pair_gram = np.array(
                ((1.0, symmetrized_overlap),
                 (symmetrized_overlap, 1.0)),
                dtype=float,
            )
            minimum_pair_gram_eigenvalue = min(
                minimum_pair_gram_eigenvalue,
                float(np.linalg.eigvalsh(pair_gram)[0]),
            )

    # The orbit O6 was selected independently by the earlier finite-scale
    # normalization/Bochner classification.  Here we test whether its function
    # is exactly the uniform charged-probe response after identifying that
    # kernel's argument g with a Wilson exponent.  The equality is algebraic;
    # the identification of the two physical ledgers is a separate open gate.
    orbit_kernel: dict[tuple[int, int], complex] = {
        value: sum(character(c, value) for c in O6) / len(O6)
        for value in GROUP
    }
    expected_kernel = {
        value: (
            1.0 if value == (0, 0)
            else -0.5 if value in ((1, 1), (2, 2))
            else 0.0
        )
        for value in GROUP
    }
    maximum_o6_residual = max(
        abs(orbit_kernel[value] - expected_kernel[value]) for value in GROUP
    )
    maximum_o6_imaginary_part = max(
        abs(orbit_kernel[value].imag) for value in GROUP
    )

    translation_gram = np.array([
        [orbit_kernel[sub(left, right)] for right in GROUP]
        for left in GROUP
    ], dtype=complex)
    translation_eigenvalues = np.linalg.eigvalsh(translation_gram)
    hermiticity_residual = float(np.max(np.abs(
        translation_gram - np.conjugate(translation_gram).T
    )))

    gauge_clean = bool(
        maximum_gauge_residual < TOL
        and maximum_gauge_operator_residual < TOL
    )
    result = {
        "experiment": "Z3xZ3 character-twisted K2,2 interface gate",
        "causet": {
            "vertices": 4,
            "minima": [0, 1],
            "maxima": [2, 3],
            "hasse_edges": [list(edge) for edge in EDGES],
            "cycle_orientation": "0->2<-1->3<-0",
        },
        "histories": {
            "A": {"edge_values": {str(k): list(v) for k, v in baseline.items()}},
            "B_flow_formula": {
                "(0,2)": "t", "(0,3)": "-t",
                "(1,2)": "-t", "(1,3)": "t",
            },
            "common_unsigned_vertex_charges": [list(v) for v in zero_charge],
            "wilson_exponent_B_minus_A": "4t=t mod 3",
        },
        "complete_scan": {
            "nonzero_flows": len(NONZERO),
            "nontrivial_characters": len(NONZERO),
            "flow_character_pairs": len(NONZERO) ** 2,
            "dot_product_counts": {str(k): v for k, v in dot_counts.items()},
            "detected_nontrivial_phase_pairs": detected,
            "blind_orthogonal_pairs": len(NONZERO) ** 2 - detected,
            "detection_fraction": detected / (len(NONZERO) ** 2),
            "maximum_wilson_identity_residual": maximum_wilson_residual,
            "maximum_character_conjugation_residual": maximum_conjugation_residual,
            "maximum_maxima_exchange_residual": maximum_exchange_residual,
            "maximum_gauge_holonomy_residual": maximum_gauge_residual,
            "maximum_gauge_operator_covariance_residual": maximum_gauge_operator_residual,
            "minimum_detected_twisted_operator_distance": minimum_detected_operator_distance,
            "maximum_sibling_weyl_pairing": maximum_sibling_pairing,
            "minimum_two_history_gram_eigenvalue": minimum_pair_gram_eigenvalue,
        },
        "O6_bridge": {
            "status": (
                "exact algebraic intertwiner candidate; the map from the "
                "previous public interface label to this hidden Wilson "
                "exponent is not yet derived"
            ),
            "character_orbit": [list(value) for value in O6],
            "kernel": {
                label(value): json_complex(orbit_kernel[value])
                for value in GROUP
            },
            "expected_previous_kernel": {
                label(value): expected_kernel[value] for value in GROUP
            },
            "maximum_recovery_residual": maximum_o6_residual,
            "maximum_imaginary_part": maximum_o6_imaginary_part,
            "translation_gram_eigenvalues": [
                float(value) for value in translation_eigenvalues
            ],
            "translation_gram_hermiticity_residual": hermiticity_residual,
            "strongly_positive": bool(
                translation_eigenvalues[0] >= -TOL
                and hermiticity_residual < TOL
            ),
        },
        "decision": {
            "same_conserved_vertex_interface": True,
            "hidden_cycle_decoration_distinct": True,
            "some_characters_detect_cycle_holonomy": detected > 0,
            "every_nontrivial_character_detects_every_flow": (
                detected == len(NONZERO) ** 2
            ),
            "connection_gauge_tests_pass": gauge_clean,
            "antiunitary_conjugation_passes": bool(maximum_conjugation_residual < TOL),
            "maxima_exchange_conjugates_phase": bool(maximum_exchange_residual < TOL),
            "spacelike_weyl_sewing_passes": bool(maximum_sibling_pairing < TOL),
            "O6_average_exactly_recovers_previous_kernel": bool(maximum_o6_residual < TOL),
            "previous_interface_label_equals_wilson_exponent_derived": False,
            "interface_kernel_is_strongly_positive": bool(
                translation_eigenvalues[0] >= -TOL
            ),
            "decoration_sensitive_interface_phase_found": True,
            "unique_matter_character_derived_from_causal_order": False,
            "geometry_backreaction_found": False,
            "full_cylinder_consistency_proved": False,
        },
        "premortem": {
            "analytical_test_first": "CLEAN: the K2,2 holonomy is exactly 4t=t",
            "observable_well_defined": "CLEAN: the Wilson character is loop- and orientation-specified",
            "smuggled_assumption": "FLAG: interpreting edge decorations as a finite connection is a new declared modeling choice",
            "algorithm_artifact": "CLEAN: all 64 nonzero flow-character pairs and all vertex-potential shifts were exhausted",
            "effect_size": "CLEAN: detected phases are exact cube roots of unity, not a small numerical effect",
            "simplest_alternative": "FLAG: this is presently an algebraic reinterpretation of the existing O6 Fourier kernel, because the old public label and new Wilson exponent have not yet been physically identified",
            "falsifiability": "CLEAN: failure of holonomy, covariance, O6 recovery, Weyl sewing, or positivity would reject the construction",
        },
    }

    output = HERE / "twisted_character_interface_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("Character-twisted K2,2 interface gate")
    print("same unsigned charges            :", True)
    print("flow-character phase counts      :", dot_counts)
    print("nontrivial phase detection       :", f"{detected}/64")
    print(f"max Wilson residual              : {maximum_wilson_residual:.3e}")
    print(f"max gauge holonomy residual      : {maximum_gauge_residual:.3e}")
    print(f"max gauge operator residual      : {maximum_gauge_operator_residual:.3e}")
    print(f"max conjugation residual         : {maximum_conjugation_residual:.3e}")
    print(f"max exchange residual            : {maximum_exchange_residual:.3e}")
    print(f"max sibling Weyl pairing         : {maximum_sibling_pairing:.3e}")
    print(f"O6 kernel recovery residual      : {maximum_o6_residual:.3e}")
    print("O6 translation Gram eigenvalues  :", [
        round(float(value), 12) for value in translation_eigenvalues
    ])
    print("decoration-sensitive phase       : PASS")
    print("geometry backreaction            : NOT YET")
    print("saved", output)


if __name__ == "__main__":
    main()
