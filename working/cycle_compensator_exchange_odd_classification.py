"""Classify odd operators in the orientation-cycle compensator algebra.

This corrects a possible conflation in the first feedback-cylinder discussion.
The birth-order chart interchanger R_s has order three.  It is not itself an
involution permuting two geometric supports.  We therefore classify separately

* adjoint characters of the order-three chart connection R_s;
* parity under the certified antiunitary reflection J;
* parity under the unitary part S of J, which is only a diagnostic unless an
  independent physical support-swap action is derived.

All classifications are on the full Hermitian M6 orientation x cycle algebra.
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
I2 = np.eye(2, dtype=complex)
I3 = np.eye(3, dtype=complex)
I6 = np.eye(6, dtype=complex)
OMEGA = np.exp(2j * np.pi / 3)


def max_abs(value):
    return float(np.max(np.abs(np.asarray(value))))


def hermitian_basis(dimension):
    basis = []
    names = []
    for row in range(dimension):
        matrix = np.zeros((dimension, dimension), dtype=complex)
        matrix[row, row] = 1.0
        basis.append(matrix)
        names.append(f"D{row}")
    for row in range(dimension):
        for column in range(row + 1, dimension):
            real = np.zeros((dimension, dimension), dtype=complex)
            real[row, column] = real[column, row] = 1.0
            basis.append(real)
            names.append(f"R{row}{column}")
            imaginary = np.zeros((dimension, dimension), dtype=complex)
            imaginary[row, column] = -1j
            imaginary[column, row] = 1j
            basis.append(imaginary)
            names.append(f"I{row}{column}")
    return tuple(basis), tuple(names)


HERM_BASIS, HERM_NAMES = hermitian_basis(6)


def flatten_real(matrix):
    matrix = np.asarray(matrix)
    return np.concatenate([matrix.real.reshape(-1), matrix.imag.reshape(-1)])


def constraint_matrix(transformations, extra=None):
    """Real constraint columns for Hermitian coefficients."""
    columns = []
    for basis in HERM_BASIS:
        pieces = [flatten_real(action(basis)) for action in transformations]
        if extra is not None:
            pieces.append(np.asarray(extra(basis), dtype=float).reshape(-1))
        columns.append(np.concatenate(pieces))
    return np.column_stack(columns)


def nullspace(matrix):
    _u, singular, vh = np.linalg.svd(matrix, full_matrices=False)
    scale = singular[0] if len(singular) else 1.0
    rank = int(np.sum(singular > max(TOL * scale, 1.0e-11)))
    return vh[rank:].T, singular, rank


def nullity(transformations, extra=None):
    matrix = constraint_matrix(transformations, extra=extra)
    vectors, singular, rank = nullspace(matrix)
    return {
        "real_constraint_rank": rank,
        "real_Hermitian_dimension": 36 - rank,
        "smallest_singular_values": sorted(float(value) for value in singular)[:8],
    }, vectors


def matrix_from_coefficients(coefficients):
    return sum(
        (coefficient * basis
         for coefficient, basis in zip(coefficients, HERM_BASIS)),
        np.zeros((6, 6), dtype=complex),
    )


def combined_exchange_representatives():
    shift, clock = compensator.cycle_weyl()
    del shift
    representatives = {}
    for left, right in itertools.product(
        range(compensator.GROUP.order), repeat=2
    ):
        exponent = compensator.pairing_exponent(left, right)
        representatives.setdefault(
            exponent,
            compensator.combined_exchange(left, right, clock),
        )
    return tuple(representatives[index] for index in range(3))


def reflection_operators():
    orientation_swap = np.asarray([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    cycle_inversion = np.zeros((3, 3), dtype=complex)
    for value in range(3):
        cycle_inversion[(-value) % 3, value] = 1.0
    return np.kron(orientation_swap, cycle_inversion)


def partial_trace_cycle(matrix):
    tensor = matrix.reshape(2, 3, 2, 3)
    return np.einsum("iaja->ij", tensor)


def partial_trace_orientation(matrix):
    tensor = matrix.reshape(2, 3, 2, 3)
    return np.einsum("iaib->ab", tensor)


def diagonal_orientation_blocks(matrix):
    return np.concatenate([
        flatten_real(matrix[:3, :3]),
        flatten_real(matrix[3:, 3:]),
    ])


def classify_spaces(exchanges, reflection):
    nontrivial = exchanges[1]
    invariant_actions = tuple(
        lambda matrix, unitary=unitary: (
            unitary.conj().T @ matrix @ unitary - matrix
        )
        for unitary in exchanges
    )
    chart_odd_action = (
        lambda matrix: nontrivial.conj().T @ matrix @ nontrivial + matrix,
    )
    j_even = lambda matrix: reflection @ matrix.conj() @ reflection - matrix
    j_odd = lambda matrix: reflection @ matrix.conj() @ reflection + matrix
    s_even = lambda matrix: reflection @ matrix @ reflection - matrix
    s_odd = lambda matrix: reflection @ matrix @ reflection + matrix

    spaces = {}
    spaces["chart_invariant"] = nullity(invariant_actions)[0]
    spaces["chart_minus_one"] = nullity(chart_odd_action)[0]
    spaces["chart_invariant_and_J_even"] = nullity(
        invariant_actions + (j_even,)
    )[0]
    spaces["chart_invariant_and_J_odd"] = nullity(
        invariant_actions + (j_odd,)
    )[0]
    spaces["chart_invariant_and_unitary_S_even"] = nullity(
        invariant_actions + (s_even,)
    )[0]
    spaces["chart_invariant_and_unitary_S_odd"] = nullity(
        invariant_actions + (s_odd,)
    )[0]
    spaces["chart_invariant_J_odd_cycle_active"] = nullity(
        invariant_actions + (j_odd,),
        extra=lambda matrix: np.concatenate([
            flatten_real(partial_trace_cycle(matrix)),
            flatten_real(partial_trace_orientation(matrix)),
        ]),
    )[0]
    spaces["chart_invariant_J_odd_orientation_offdiagonal"] = nullity(
        invariant_actions + (j_odd,),
        extra=diagonal_orientation_blocks,
    )[0]
    return spaces


def named_candidates(exchanges, reflection):
    shift, _clock = compensator.cycle_weyl()
    raising = np.zeros((2, 2), dtype=complex)
    raising[0, 1] = 1.0
    charged = np.kron(raising, shift)
    a_even = charged + charged.conj().T
    b_quadrature = -1j * (charged - charged.conj().T)
    orientation_sign = np.kron(
        np.diag([1.0, -1.0]).astype(complex), I3
    )

    def row(name, matrix):
        return {
            "name": name,
            "trace": float(np.trace(matrix).real),
            "involution_residual": max_abs(matrix @ matrix - I6),
            "chart_invariance_residual": max(
                max_abs(unitary.conj().T @ matrix @ unitary - matrix)
                for unitary in exchanges
            ),
            "nontrivial_chart_minus_one_residual": max_abs(
                exchanges[1].conj().T @ matrix @ exchanges[1] + matrix
            ),
            "antiunitary_J_even_residual": max_abs(
                reflection @ matrix.conj() @ reflection - matrix
            ),
            "antiunitary_J_odd_residual": max_abs(
                reflection @ matrix.conj() @ reflection + matrix
            ),
            "unitary_S_even_residual": max_abs(
                reflection @ matrix @ reflection - matrix
            ),
            "unitary_S_odd_residual": max_abs(
                reflection @ matrix @ reflection + matrix
            ),
            "cycle_partial_trace_norm": float(np.linalg.norm(
                partial_trace_cycle(matrix)
            )),
            "orientation_partial_trace_norm": float(np.linalg.norm(
                partial_trace_orientation(matrix)
            )),
        }

    return tuple([
        row("A_real_compensator", a_even),
        row("B_imaginary_quadrature", b_quadrature),
        row("orientation_sector_sign", orientation_sign),
    ])


def explicit_j_odd_cycle_basis(exchanges, reflection):
    """Resolve the three-dimensional J-odd cycle-active space in Weyl words."""
    shift, clock = compensator.cycle_weyl()
    pauli = {
        "I": I2,
        "X": np.asarray([[0, 1], [1, 0]], dtype=complex),
        "Y": np.asarray([[0, -1j], [1j, 0]], dtype=complex),
        "Z": np.asarray([[1, 0], [0, -1]], dtype=complex),
    }
    candidates = []
    for pauli_name, orientation in pauli.items():
        for shift_power, clock_power in itertools.product(range(3), repeat=2):
            word = np.kron(
                orientation,
                np.linalg.matrix_power(shift, shift_power)
                @ np.linalg.matrix_power(clock, clock_power),
            )
            for quadrature, matrix in (
                ("Re", 0.5 * (word + word.conj().T)),
                ("Im", -0.5j * (word - word.conj().T)),
            ):
                if np.linalg.norm(matrix) < TOL:
                    continue
                chart = max(
                    max_abs(unitary.conj().T @ matrix @ unitary - matrix)
                    for unitary in exchanges
                )
                j_odd = max_abs(
                    reflection @ matrix.conj() @ reflection + matrix
                )
                cycle_active = max(
                    np.linalg.norm(partial_trace_cycle(matrix)),
                    np.linalg.norm(partial_trace_orientation(matrix)),
                )
                if chart < TOL and j_odd < TOL and cycle_active < TOL:
                    normalized = matrix / np.linalg.norm(matrix)
                    candidates.append({
                        "name": (
                            f"{quadrature}[{pauli_name} tensor "
                            f"X^{shift_power} Z^{clock_power}]"
                        ),
                        "matrix": matrix,
                        "normalized": normalized,
                        "spectrum": tuple(float(value) for value in
                                          np.linalg.eigvalsh(matrix)),
                    })

    selected = []
    columns = np.zeros((72, 0), dtype=float)
    for candidate in candidates:
        trial = np.column_stack([
            columns, flatten_real(candidate["normalized"])
        ])
        if np.linalg.matrix_rank(trial, tol=TOL) > columns.shape[1]:
            selected.append(candidate)
            columns = trial
        if len(selected) == 3:
            break
    gram = np.asarray([
        [np.trace(left["normalized"] @ right["normalized"]).real
         for right in selected]
        for left in selected
    ])
    invariant_actions = tuple(
        lambda matrix, unitary=unitary: (
            unitary.conj().T @ matrix @ unitary - matrix
        )
        for unitary in exchanges
    )
    j_odd = lambda matrix: reflection @ matrix.conj() @ reflection + matrix
    _space, exact_vectors = nullity(
        invariant_actions + (j_odd,),
        extra=lambda matrix: np.concatenate([
            flatten_real(partial_trace_cycle(matrix)),
            flatten_real(partial_trace_orientation(matrix)),
        ]),
    )
    exact_basis = []
    for column in range(exact_vectors.shape[1]):
        matrix = matrix_from_coefficients(exact_vectors[:, column])
        matrix /= np.linalg.norm(matrix)
        exact_basis.append(matrix)

    # Search whether the exact three-dimensional space contains a Hermitian
    # involution.  Scale is optimized analytically for each direction; a zero
    # residual would make sharpness a possible selector.
    from scipy.optimize import differential_evolution

    def best_scaled_involution(parameters):
        direction = sum(
            parameter * matrix
            for parameter, matrix in zip(parameters, exact_basis)
        )
        squared = direction @ direction
        denominator = np.vdot(squared, squared).real
        if denominator < 1.0e-20:
            return 10.0
        scale_squared = max(
            0.0, np.trace(squared).real / denominator
        )
        return float(np.linalg.norm(scale_squared * squared - I6))

    fit = differential_evolution(
        best_scaled_involution,
        [(-1.0, 1.0)] * len(exact_basis),
        seed=260700096, tol=1.0e-11, polish=True, workers=1,
    )
    direction = sum(
        parameter * matrix
        for parameter, matrix in zip(fit.x, exact_basis)
    )
    squared = direction @ direction
    scale_squared = max(
        0.0, np.trace(squared).real / max(np.vdot(squared, squared).real, 1e-30)
    )
    best_matrix = np.sqrt(scale_squared) * direction

    def sparse_entries(matrix):
        rows = []
        for row in range(6):
            for column in range(6):
                value = matrix[row, column]
                if abs(value) > 1.0e-8:
                    rows.append((
                        row, column,
                        round(float(value.real), 8),
                        round(float(value.imag), 8),
                    ))
        return tuple(rows)

    return {
        "candidate_word_count": len(candidates),
        "independent_basis": tuple({
            "name": item["name"],
            "spectrum": item["spectrum"],
        } for item in selected),
        "basis_rank": int(np.linalg.matrix_rank(columns, tol=TOL)),
        "normalized_Hilbert_Schmidt_gram": gram.tolist(),
        "sharp_involution_words": tuple(
            item["name"] for item in candidates
            if max_abs(item["matrix"] @ item["matrix"] - I6) < TOL
        ),
        "exact_nullspace_basis": tuple({
            "spectrum": tuple(float(value) for value in
                              np.linalg.eigvalsh(matrix)),
            "nonzero_entries_row_column_real_imag": sparse_entries(matrix),
        } for matrix in exact_basis),
        "best_involution_search": {
            "frobenius_residual": float(fit.fun),
            "coefficients_in_exact_basis": fit.x.tolist(),
            "spectrum": tuple(float(value) for value in
                              np.linalg.eigvalsh(best_matrix)),
            "involution_residual_max_entry": max_abs(
                best_matrix @ best_matrix - I6
            ),
        },
        "exact_general_form": (
            "B(t,z)=t*diag(1,-1/2,-1/2,-1,1/2,1/2) + O(z), where O_05=z, O_13=-z and Hermiticity supplies O_50=conj(z), O_31=-conj(z)"
        ),
        "exact_no_involution_certificate": (
            "B^2=I on isolated indices 2 and 4 requires t^2/4=1. The (0,5) block then has offdiagonal square entry (3t/2)z, forcing z=0. But its index-0 diagonal square is then t^2=4, not 1. Hence no cycle-active J-odd Hermitian involution exists."
        ),
    }


def main():
    exchanges = combined_exchange_representatives()
    reflection = reflection_operators()
    order_rows = []
    for exponent, unitary in enumerate(exchanges):
        eigenvalues = np.linalg.eigvals(unitary)
        order_rows.append({
            "pairing_exponent": exponent,
            "cube_residual": max_abs(
                np.linalg.matrix_power(unitary, 3) - I6
            ),
            "eigenvalues": tuple(
                (float(value.real), float(value.imag))
                for value in eigenvalues
            ),
        })

    # Complex adjoint-character dimensions.  R has eigenvalue multiplicities
    # (2,2,2), so each of the three Z3 adjoint characters has dimension 12.
    unitary = exchanges[1]
    adjoint_columns = []
    for row in range(6):
        for column in range(6):
            matrix = np.zeros((6, 6), dtype=complex)
            matrix[row, column] = 1.0
            adjoint_columns.append(
                (unitary.conj().T @ matrix @ unitary).reshape(-1)
            )
    adjoint = np.column_stack(adjoint_columns)
    complex_character_dimensions = {}
    for name, character in (
        ("1", 1.0), ("omega", OMEGA), ("omega_squared", OMEGA ** 2),
        ("minus_one", -1.0),
    ):
        rank = np.linalg.matrix_rank(
            adjoint - character * np.eye(36), tol=TOL
        )
        complex_character_dimensions[name] = 36 - int(rank)

    spaces = classify_spaces(exchanges, reflection)
    candidates = named_candidates(exchanges, reflection)
    odd_cycle_basis = explicit_j_odd_cycle_basis(exchanges, reflection)
    decision = {
        "birth_order_interchanger_has_order_three": all(
            row["cube_residual"] < TOL for row in order_rows
        ),
        "birth_order_interchanger_is_a_two_support_swap": False,
        "minus_one_adjoint_eigenspace_exists": (
            complex_character_dimensions["minus_one"] > 0
        ),
        "proposed_chart_exchange_odd_B_exists": (
            spaces["chart_minus_one"]["real_Hermitian_dimension"] > 0
        ),
        "J_odd_chart_invariant_operators_exist": (
            spaces["chart_invariant_and_J_odd"][
                "real_Hermitian_dimension"
            ] > 0
        ),
        "J_odd_cycle_active_operators_exist": (
            spaces["chart_invariant_J_odd_cycle_active"][
                "real_Hermitian_dimension"
            ] > 0
        ),
        "J_odd_cycle_active_sharp_involution_exists": False,
        "existing_rules_select_a_unique_J_odd_operator": (
            spaces["chart_invariant_and_J_odd"][
                "real_Hermitian_dimension"
            ] == 1
        ),
        "unitary_part_S_can_be_used_as_physical_support_swap_without_new_input": False,
        "previous_sharp_support_exchange_rejection_was_unconditional": False,
        "parameter_free_geometry_feedback_is_established": False,
    }
    output = {
        "experiment": "exchange-odd classification of the M6 orientation-cycle algebra",
        "chart_interchanger_orders": order_rows,
        "complex_adjoint_character_dimensions": complex_character_dimensions,
        "Hermitian_constraint_spaces": spaces,
        "named_candidates": candidates,
        "explicit_J_odd_cycle_active_basis": odd_cycle_basis,
        "decision": decision,
        "correction": (
            "The order-three chart interchanger transports two natural-order descriptions of the same geometry. It cannot be used as an involutive permutation of two distinct geometric supports. The complete-port inertness result remains exact, but the residual-one sharp-support assignment test was conditional on an unproved support-swap identification."
        ),
        "next": (
            "derive the actual action of causal automorphisms on the stage-four-to-five precursor-support orbits, then classify support-indexed positive effects; do not impose oddness under the chart connection"
        ),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "the order-three identity and exact linear nullspaces replace a growth simulation",
            },
            "2_observable_well_defined": {
                "status": "FLAG_RESOLVED",
                "note": "chart transport and geometric-support permutation are now explicitly separated",
            },
            "3_smuggled_assumptions": {
                "status": "FLAG_RESOLVED",
                "note": "the unitary part of antiunitary J is not promoted to an independent support symmetry",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "all three pairing sectors and the certified antiunitary action are classified",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "the proposed minus-one space has exact dimension zero rather than a small numerical coefficient",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "the absence of -1 follows simply from the Z3 order of the interchanger",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "a nonzero minus-one nullity or an independently derived support involution would reopen the proposed route",
            },
        },
    }
    path = HERE / "cycle_compensator_exchange_odd_classification.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("complex adjoint characters", complex_character_dimensions)
    print("Hermitian spaces", {
        key: value["real_Hermitian_dimension"]
        for key, value in spaces.items()
    })
    print("named candidates", candidates)
    print("J-odd cycle basis", odd_cycle_basis)
    print(json.dumps(decision, indent=2))
    print("saved", path)

    if complex_character_dimensions["minus_one"] != 0:
        raise AssertionError("order-three interchanger acquired a -1 character")
    if spaces["chart_minus_one"]["real_Hermitian_dimension"] != 0:
        raise AssertionError("nonzero Hermitian chart-odd operator found")


if __name__ == "__main__":
    main()
