"""Causal boundary-rotation gate for the pointed-double modular S matrix.

The timelike-core construction gives an oriented torus boundary together with
a canonical temporal cohomology class tau.  Its kernel is the meridian line.
This gate asks whether a genuine causal boundary endomorphism can realize the
mapping-class generator that becomes the D(Z3) modular S matrix.

There are two deliberately separated layers.

1. Topological control: on a two-holonomy torus basis |m,l>, the matrix

       J = [[0,-1],[1,0]]

   exchanges the two cycles.  After Fourier transforming the longitude label
   l to its character c, its permutation representation is exactly the
   pointed-double S matrix on |m,c>.

2. Causal gate: every endomorphism of the timelike-core boundary must preserve
   tau, hence ker(tau).  Over F3, J has characteristic polynomial x^2+1,
   which is irreducible, so it has no invariant line.  The gate exhausts GL(2,3),
   the full meridian-line stabilizer, the exact tau-preserving oriented group,
   and the C3 framing shears already present in the causal crown certificate.

The result therefore distinguishes an abstract topological rotation from a
causal operation.  It does not assume that the pointed-double bridge is
physically selected.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
P = 3
OMEGA = np.exp(2j * np.pi / P)


def det_mod(matrix: np.ndarray) -> int:
    return int((matrix[0, 0] * matrix[1, 1] - matrix[0, 1] * matrix[1, 0]) % P)


def matrix_key(matrix: np.ndarray) -> tuple[int, ...]:
    return tuple(int(value) for value in np.asarray(matrix).reshape(-1))


def matmul_mod(left: np.ndarray, right: np.ndarray) -> np.ndarray:
    return np.asarray(left @ right, dtype=int) % P


def matrix_power_mod(matrix: np.ndarray, exponent: int) -> np.ndarray:
    result = np.eye(2, dtype=int)
    base = np.asarray(matrix, dtype=int) % P
    while exponent:
        if exponent & 1:
            result = matmul_mod(result, base)
        base = matmul_mod(base, base)
        exponent //= 2
    return result


def matrix_order(matrix: np.ndarray) -> int:
    identity = np.eye(2, dtype=int)
    power = identity.copy()
    for order in range(1, 49):
        power = matmul_mod(power, matrix)
        if np.array_equal(power, identity):
            return order
    raise AssertionError("GL(2,3) element order exceeded group size")


def enumerate_gl2() -> list[np.ndarray]:
    return [
        np.asarray(values, dtype=int).reshape(2, 2)
        for values in itertools.product(range(P), repeat=4)
        if det_mod(np.asarray(values, dtype=int).reshape(2, 2)) != 0
    ]


def projective_lines() -> list[tuple[int, int]]:
    representatives = set()
    for vector in itertools.product(range(P), repeat=2):
        if vector == (0, 0):
            continue
        first_nonzero = next(value for value in vector if value)
        inverse = pow(first_nonzero, -1, P)
        representatives.add(tuple((inverse * value) % P for value in vector))
    return sorted(representatives)


def canonical_line(vector: np.ndarray) -> tuple[int, int]:
    values = tuple(int(value % P) for value in vector)
    first_nonzero = next(value for value in values if value)
    inverse = pow(first_nonzero, -1, P)
    return tuple((inverse * value) % P for value in values)


def invariant_lines(matrix: np.ndarray) -> list[tuple[int, int]]:
    rows = []
    for line in projective_lines():
        image = matmul_mod(matrix, np.asarray(line, dtype=int).reshape(2, 1)).reshape(2)
        if canonical_line(image) == line:
            rows.append(line)
    return rows


def inverse_mod(matrix: np.ndarray) -> np.ndarray:
    determinant = det_mod(matrix)
    inverse_determinant = pow(determinant, -1, P)
    return (
        inverse_determinant
        * np.asarray(
            [
                [matrix[1, 1], -matrix[0, 1]],
                [-matrix[1, 0], matrix[0, 0]],
            ],
            dtype=int,
        )
    ) % P


def permutation_representation(matrix: np.ndarray) -> np.ndarray:
    """Permutation action |x> -> |A x> on the two-holonomy basis."""
    labels = list(itertools.product(range(P), repeat=2))
    index = {label: position for position, label in enumerate(labels)}
    result = np.zeros((P * P, P * P), dtype=complex)
    for column, label in enumerate(labels):
        image = tuple(
            int(value)
            for value in matmul_mod(matrix, np.asarray(label).reshape(2, 1)).reshape(2)
        )
        result[index[image], column] = 1.0
    return result


def partial_fourier() -> np.ndarray:
    """Map holonomy amplitudes (m,l) to mixed amplitudes (m,c)."""
    labels = list(itertools.product(range(P), repeat=2))
    result = np.zeros((P * P, P * P), dtype=complex)
    for row, (meridian, charge) in enumerate(labels):
        for column, (source_meridian, longitude) in enumerate(labels):
            if meridian == source_meridian:
                result[row, column] = OMEGA ** (-charge * longitude) / np.sqrt(P)
    return result


def pointed_double_s() -> np.ndarray:
    labels = list(itertools.product(range(P), repeat=2))
    result = np.zeros((P * P, P * P), dtype=complex)
    for row, (flux, charge) in enumerate(labels):
        for column, (other_flux, other_charge) in enumerate(labels):
            result[row, column] = (
                OMEGA ** (-(charge * other_flux + other_charge * flux)) / P
            )
    return result


def projective_residual(left: np.ndarray, right: np.ndarray) -> float:
    overlap = np.vdot(left, right)
    phase = 1.0 if abs(overlap) < 1e-15 else overlap / abs(overlap)
    return float(np.max(np.abs(left - np.conjugate(phase) * right)))


def hilbert_schmidt_fidelity(left: np.ndarray, right: np.ndarray) -> float:
    dimension = left.shape[0]
    return float(abs(np.vdot(left, right)) / dimension)


def load_source_certificates() -> dict:
    timelike = json.loads((HERE / "timelike_core_peripheral_gate.json").read_text())
    crown = json.loads((HERE / "crown3_annular_twist_gate.json").read_text())
    pointed = json.loads(
        (HERE / "support_cst_pointed_double_boundary_functor_gate.json").read_text()
    )
    return {
        "timelike": timelike,
        "crown": crown,
        "pointed": pointed,
    }


def main() -> None:
    sources = load_source_certificates()
    gl2 = enumerate_gl2()
    lines = projective_lines()
    identity = np.eye(2, dtype=int)
    minus_identity = (-identity) % P
    meridian = (1, 0)
    tau = np.asarray([0, 1], dtype=int)

    # The positive topological control.
    modular_exchange = np.asarray([[0, -1], [1, 0]], dtype=int) % P
    fourier = partial_fourier()
    target_s = pointed_double_s()
    exchange_unitary = fourier @ permutation_representation(modular_exchange) @ fourier.conj().T

    # Search every torus homology automorphism, rather than assuming J is unique.
    gl_rows = []
    for matrix in gl2:
        mixed = fourier @ permutation_representation(matrix) @ fourier.conj().T
        row = {
            "matrix": np.asarray(matrix, dtype=int).tolist(),
            "determinant": det_mod(matrix),
            "order": matrix_order(matrix),
            "invariant_lines": [list(line) for line in invariant_lines(matrix)],
            "pointed_S_projective_residual": projective_residual(target_s, mixed),
            "pointed_S_hilbert_schmidt_fidelity": hilbert_schmidt_fidelity(target_s, mixed),
        }
        gl_rows.append(row)

    exact_s_rows = [row for row in gl_rows if row["pointed_S_projective_residual"] < 1e-12]

    # Generous causal superclass: preserve the meridian line but not necessarily
    # tau, its orientation, or the torus orientation.
    meridian_stabilizer = [
        matrix for matrix in gl2 if meridian in invariant_lines(matrix)
    ]

    # Actual oriented timelike-core endomorphisms must preserve both tau and
    # orientation.  They are exactly the three longitude shears.
    exact_tau_oriented = [
        matrix
        for matrix in gl2
        if np.array_equal((tau @ matrix) % P, tau)
        and det_mod(matrix) == 1
    ]

    oriented_shifts = sorted(
        {
            int(row["boundary_shift"] // 2) % P
            for row in sources["timelike"]["frame_groupoid_closures"]["rows"]
            if int(row["orientation_sign"]) == 1
        }
    )
    certified_frame_shears = [
        np.asarray([[1, shift], [0, 1]], dtype=int) for shift in oriented_shifts
    ]

    def mixed_metrics(matrices: list[np.ndarray]) -> list[dict]:
        return [
            {
                "matrix": matrix.tolist(),
                "order": matrix_order(matrix),
                "pointed_S_projective_residual": projective_residual(
                    target_s,
                    fourier @ permutation_representation(matrix) @ fourier.conj().T,
                ),
                "pointed_S_hilbert_schmidt_fidelity": hilbert_schmidt_fidelity(
                    target_s,
                    fourier @ permutation_representation(matrix) @ fourier.conj().T,
                ),
            }
            for matrix in matrices
        ]

    # Basis-independent control: all conjugates of J have the same irreducible
    # characteristic polynomial and therefore no invariant F3 line.
    conjugacy_class = {
        matrix_key(matmul_mod(matmul_mod(change, modular_exchange), inverse_mod(change)))
        for change in gl2
    }
    conjugacy_matrices = [np.asarray(key, dtype=int).reshape(2, 2) for key in sorted(conjugacy_class)]

    # Source assertions keep the new theorem tied to actual prior causal data.
    timelike_peripheral = sources["timelike"]["peripheral_result"]
    pointed_decision = sources["pointed"]["decision"]
    source_checks = {
        "oriented_closures_are_tori": bool(
            sources["timelike"]["frame_groupoid_closures"]["oriented_closures_are_tori"]
        ),
        "causal_meridian_is_tau_kernel": bool(
            timelike_peripheral["meridian_is_kernel_of_temporal_class"]
        ),
        "longitude_torsor_has_three_frames": int(
            timelike_peripheral["longitude_torsor_size_over_F3"]
        ) == P,
        "crown_oriented_seam_group_is_C3": bool(
            sources["crown"]["decision"]["oriented_seam_group_is_C3"]
        ),
        "pointed_double_candidate_S_already_compresses": bool(
            pointed_decision[
                "the_positive_normalized_correspondence_compresses_candidate_S_and_transport_T_exactly"
            ]
        ),
        "pointed_double_physical_S_previously_underived": not bool(
            pointed_decision["bare_CST_has_now_derived_a_physical_modular_S_cylinder"]
        ),
    }

    exact_tau_metrics = mixed_metrics(exact_tau_oriented)
    frame_metrics = mixed_metrics(certified_frame_shears)
    stabilizer_metrics = mixed_metrics(meridian_stabilizer)

    result = {
        "experiment": "causal timelike-boundary rotation versus pointed-double modular S",
        "premortem": {
            "analytical_test_first": "CLEAN: finite GL(2,3) classification precedes any larger causet census.",
            "observable_well_defined": "CLEAN: induced action on intrinsic H1 and the conditional mixed flux-character representation.",
            "smuggled_assumption": "CLEAN: the Fourier/pointed-double dictionary is retained as a conditional bridge; causal existence is tested independently.",
            "algorithm_artifact": "CLEAN: all 48 invertible homology maps and all four projective lines are exhausted.",
            "effect_size": "CLEAN: exact finite-field existence test with floating residuals only for the unitary representation.",
            "simplest_alternative": "CLEAN: the unpolarized topological torus rotation is an explicit positive control.",
            "falsifier": "A tau-preserving causal map in the modular-exchange conjugacy class would falsify the obstruction.",
        },
        "source_certificates": source_checks,
        "finite_field": {
            "p": P,
            "GL2_size": len(gl2),
            "projective_lines": [list(line) for line in lines],
        },
        "topological_positive_control": {
            "exchange_matrix_J": modular_exchange.tolist(),
            "determinant": det_mod(modular_exchange),
            "order": matrix_order(modular_exchange),
            "J_squared": matrix_power_mod(modular_exchange, 2).tolist(),
            "minus_identity": minus_identity.tolist(),
            "invariant_lines": [list(line) for line in invariant_lines(modular_exchange)],
            "partial_fourier_unitarity_residual": float(
                np.max(np.abs(fourier @ fourier.conj().T - np.eye(P * P)))
            ),
            "mixed_representation_equals_pointed_S_residual": float(
                np.max(np.abs(exchange_unitary - target_s))
            ),
            "pointed_S_unitarity_residual": float(
                np.max(np.abs(target_s @ target_s.conj().T - np.eye(P * P)))
            ),
            "exact_GL2_implementers_of_pointed_S": exact_s_rows,
        },
        "basis_independent_obstruction": {
            "J_characteristic_polynomial": "x^2 + 1 over F3",
            "minus_one_is_nonsquare_in_F3": True,
            "J_conjugacy_class_size": len(conjugacy_matrices),
            "all_J_conjugates_have_no_invariant_F3_line": all(
                not invariant_lines(matrix) for matrix in conjugacy_matrices
            ),
            "J_conjugacy_class": [matrix.tolist() for matrix in conjugacy_matrices],
        },
        "causal_temporal_polarization": {
            "tau_row": tau.tolist(),
            "meridian_kernel_line": list(meridian),
            "full_meridian_line_stabilizer_size": len(meridian_stabilizer),
            "exact_tau_and_orientation_preserving_size": len(exact_tau_oriented),
            "exact_tau_and_orientation_preserving_matrices": [
                matrix.tolist() for matrix in exact_tau_oriented
            ],
            "certified_oriented_crown_frame_shifts": oriented_shifts,
            "certified_oriented_crown_frame_matrices": [
                matrix.tolist() for matrix in certified_frame_shears
            ],
            "certified_frame_group_equals_exact_tau_group": {
                matrix_key(matrix) for matrix in certified_frame_shears
            }
            == {matrix_key(matrix) for matrix in exact_tau_oriented},
            "best_full_line_stabilizer_S_residual": min(
                row["pointed_S_projective_residual"] for row in stabilizer_metrics
            ),
            "best_full_line_stabilizer_S_fidelity": max(
                row["pointed_S_hilbert_schmidt_fidelity"] for row in stabilizer_metrics
            ),
            "exact_tau_group_metrics": exact_tau_metrics,
            "certified_frame_metrics": frame_metrics,
        },
        "decision": {
            "abstract_torus_cycle_exchange_exists": True,
            "abstract_exchange_becomes_pointed_double_S_after_partial_Fourier": (
                float(np.max(np.abs(exchange_unitary - target_s))) < 1e-12
            ),
            "modular_exchange_preserves_any_F3_line": bool(
                invariant_lines(modular_exchange)
            ),
            "any_S_like_conjugate_preserves_a_causal_temporal_line": any(
                invariant_lines(matrix) for matrix in conjugacy_matrices
            ),
            "any_tau_preserving_oriented_map_realizes_pointed_S": any(
                row["pointed_S_projective_residual"] < 1e-12
                for row in exact_tau_metrics
            ),
            "any_certified_crown_frame_realizes_pointed_S": any(
                row["pointed_S_projective_residual"] < 1e-12
                for row in frame_metrics
            ),
            "physical_modular_S_as_timelike_boundary_endomorphism_derived": False,
            "classification": "NO-GO WITHIN THE TIMELIKE-CORE CAUSAL BOUNDARY CATEGORY",
            "verdict": (
                "The ordinary torus quarter-turn J becomes exactly the pointed-double "
                "D(Z3) modular S matrix after Fourier transforming longitude holonomy "
                "to the dual charge/provenance label. But the causal timelike core "
                "canonically preserves ker(tau), while J and every conjugate of J have "
                "no invariant F3 line. The actual oriented crown frames exhaust the "
                "three tau-preserving shears and none realizes S. Therefore modular S "
                "is available only after forgetting or changing the causal temporal "
                "polarization; it is not a causal boundary evolution of the present model."
            ),
            "scope": (
                "This excludes all invertible endomorphisms preserving the existing "
                "timelike-core temporal class, not arbitrary noninvertible cobordisms, "
                "coherent sums over causal polarizations, or an infrared theory in "
                "which tau has become unobservable."
            ),
            "next": (
                "Test the minimal polarization-forgetting/group-averaging construction: "
                "does summing over the four temporal lines yield a composable quotient "
                "on which J is physical and Q_f remains well defined? A pass makes modular "
                "S emergent after causal information is discarded; a failure leaves it "
                "as an external Euclidean/TQFT bridge."
            ),
        },
        "all_tests_pass": (
            all(source_checks.values())
            and float(np.max(np.abs(exchange_unitary - target_s))) < 1e-12
            and len(exact_s_rows) == 1
            and len(meridian_stabilizer) == 12
            and len(exact_tau_oriented) == 3
            and all(not invariant_lines(matrix) for matrix in conjugacy_matrices)
            and not any(
                row["pointed_S_projective_residual"] < 1e-12
                for row in exact_tau_metrics
            )
        ),
    }

    assert all(source_checks.values())
    assert len(gl2) == 48
    assert len(lines) == 4
    assert det_mod(modular_exchange) == 1
    assert matrix_order(modular_exchange) == 4
    assert np.array_equal(matrix_power_mod(modular_exchange, 2), minus_identity)
    assert not invariant_lines(modular_exchange)
    assert np.max(np.abs(exchange_unitary - target_s)) < 1e-12
    assert len(exact_s_rows) == 1
    assert exact_s_rows[0]["matrix"] == modular_exchange.tolist()
    assert len(meridian_stabilizer) == 12
    assert len(exact_tau_oriented) == 3
    assert result["causal_temporal_polarization"][
        "certified_frame_group_equals_exact_tau_group"
    ]
    assert all(not invariant_lines(matrix) for matrix in conjugacy_matrices)
    assert not result["decision"]["any_tau_preserving_oriented_map_realizes_pointed_S"]
    assert result["all_tests_pass"]

    output_path = HERE / "support_causal_modular_s_boundary_rotation_gate.json"
    output_path.write_text(json.dumps(result, indent=2) + "\n")

    print("Causal modular-S boundary-rotation gate")
    print("========================================")
    print(f"GL(2,3) maps exhausted:                 {len(gl2)}")
    print(f"Projective temporal lines:              {len(lines)}")
    print(f"J order / invariant lines:              {matrix_order(modular_exchange)} / {len(invariant_lines(modular_exchange))}")
    print(f"J -> pointed S residual:                {np.max(np.abs(exchange_unitary - target_s)):.3e}")
    print(f"Exact GL2 implementers of S:            {len(exact_s_rows)}")
    print(f"Meridian-line stabilizer size:          {len(meridian_stabilizer)}")
    print(f"Exact tau+orientation group size:       {len(exact_tau_oriented)}")
    print(f"Certified crown framing shifts:         {oriented_shifts}")
    print(f"Best line-stabilizer S residual:         {result['causal_temporal_polarization']['best_full_line_stabilizer_S_residual']:.6f}")
    print(f"Best line-stabilizer S fidelity:         {result['causal_temporal_polarization']['best_full_line_stabilizer_S_fidelity']:.6f}")
    print("Physical causal modular S:              NO")
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()
