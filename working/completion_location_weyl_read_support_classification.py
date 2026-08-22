"""Classify Weyl-mode visibility allowed by the three-cylinder read lattice.

The raw CST census says which completion records a precursor can access, but
does not assign qutrit subalgebras to those records.  This script separates an
unconditional completeness lemma from the conditional minimal model in which
each single-completion read is a subgroup-spanned Weyl *-subalgebra.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 1.0e-10
I2 = np.eye(2, dtype=int)


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


archive = load_module("read_support_archive", "weyl_archive_functor.py")
triangle = load_module(
    "read_support_triangle", "completion_location_three_cylinder_operator_gate.py"
)


def max_abs(value):
    return float(np.max(np.abs(np.asarray(value))))


def det2(matrix):
    return int(round(np.linalg.det(matrix))) % MOD


def matmul(left, right):
    return (np.asarray(left, dtype=int) @ np.asarray(right, dtype=int)) % MOD


def apply(matrix, vector):
    return tuple(int(value) for value in (
        np.asarray(matrix, dtype=int) @ np.asarray(vector, dtype=int)
    ) % MOD)


def canonical_line(vector):
    vector = tuple(value % MOD for value in vector)
    if vector == (0, 0):
        raise ValueError("zero vector has no projective line")
    pivot = next(value for value in vector if value)
    inverse = 1 if pivot == 1 else 2
    representative = tuple((inverse * value) % MOD for value in vector)
    return representative


LINE_REPRESENTATIVES = tuple(sorted({
    canonical_line(vector)
    for vector in itertools.product(range(MOD), repeat=2)
    if vector != (0, 0)
}))
LINE_NAMES = {
    (0, 1): "second_axis",
    (1, 0): "first_axis",
    (1, 1): "diamond_diagonal",
    (1, 2): "anti_diagonal",
}
DIAMOND_LINE = (1, 1)


def line_elements(representative):
    return {
        (0, 0),
        representative,
        tuple((2 * value) % MOD for value in representative),
    }


def gl2():
    matrices = []
    for entries in itertools.product(range(MOD), repeat=4):
        matrix = np.asarray(entries, dtype=int).reshape(2, 2)
        if det2(matrix) != 0:
            matrices.append(matrix)
    return tuple(matrices)


GL2 = gl2()
INVOLUTIONS = tuple(
    matrix for matrix in GL2
    if np.array_equal(matmul(matrix, matrix), I2 % MOD)
)


def matrix_text(matrix):
    return tuple(tuple(int(value) for value in row) for row in matrix)


def line_image(matrix, representative):
    return canonical_line(apply(matrix, representative))


def exchange_involutions(first, second):
    return tuple(
        matrix for matrix in INVOLUTIONS
        if line_image(matrix, first) == second
        and line_image(matrix, second) == first
    )


def line_generators(representative):
    operator = archive.WEYL[archive.LABELS.index(representative)]
    even = operator + operator.conj().T
    odd = (operator - operator.conj().T) / 1j
    return even, odd


def span_dimension(matrices):
    stacked = np.column_stack([matrix.reshape(-1) for matrix in matrices])
    return int(np.linalg.matrix_rank(stacked, tol=TOL))


def algebra_audit(first, second):
    first_generators = line_generators(first)
    second_generators = line_generators(second)
    generated = triangle.generated_algebra_dimension(
        first_generators + second_generators
    )
    canonical_commutator = float(np.linalg.norm(
        first_generators[0] @ second_generators[0]
        - second_generators[0] @ first_generators[0]
    ))
    return {
        "first_read_operator_system_dimension": span_dimension(
            (np.eye(3),) + first_generators
        ),
        "second_read_operator_system_dimension": span_dimension(
            (np.eye(3),) + second_generators
        ),
        "joint_generated_algebra_dimension": generated,
        "canonical_even_generator_commutator_norm": canonical_commutator,
    }


def pair_rows():
    rows = []
    for first in LINE_REPRESENTATIVES:
        for second in LINE_REPRESENTATIVES:
            involutions = exchange_involutions(first, second)
            distinct = first != second
            diamond_visible = DIAMOND_LINE in (first, second)
            algebra = algebra_audit(first, second)
            rows.append({
                "first_read_line": LINE_NAMES[first],
                "first_representative": first,
                "second_read_line": LINE_NAMES[second],
                "second_representative": second,
                "single_read_lines_distinct": distinct,
                "diamond_mode_visible_to_a_single_read": diamond_visible,
                "diamond_response_allowed_by_completeness": diamond_visible,
                "noncommutativity_forced_if_both_centered_reads_nonzero": (
                    distinct
                ),
                "exchange_involution_count": len(involutions),
                "orientation_preserving_exchange_count": sum(
                    det2(matrix) == 1 for matrix in involutions
                ),
                "orientation_reversing_exchange_count": sum(
                    det2(matrix) == 2 for matrix in involutions
                ),
                "exchange_involutions": [
                    matrix_text(matrix) for matrix in involutions
                ],
                **algebra,
            })
    return rows


def find_matrix(entries):
    target = np.asarray(entries, dtype=int) % MOD
    return next(matrix for matrix in GL2 if np.array_equal(matrix, target))


def intertwiner_rows(source_action, target_action):
    rows = []
    first_axis = (1, 0)
    second_axis = (0, 1)
    for matrix in GL2:
        if not np.array_equal(
            matmul(matrix, source_action),
            matmul(target_action, matrix),
        ):
            continue
        first_image = canonical_line(apply(matrix, first_axis))
        second_image = canonical_line(apply(matrix, second_axis))
        rows.append({
            "matrix": matrix_text(matrix),
            "determinant": det2(matrix),
            "first_completion_image": LINE_NAMES[first_image],
            "second_completion_image": LINE_NAMES[second_image],
            "image_pair_contains_diamond_line": (
                DIAMOND_LINE in (first_image, second_image)
            ),
            "image_lines_distinct": first_image != second_image,
        })
    return rows


def main():
    rows = pair_rows()
    distinct_rows = [row for row in rows if row["single_read_lines_distinct"]]
    same_rows = [row for row in rows if not row["single_read_lines_distinct"]]
    responding_quantum = [
        row for row in distinct_rows
        if row["diamond_response_allowed_by_completeness"]
    ]
    inert_quantum = [
        row for row in distinct_rows
        if not row["diamond_response_allowed_by_completeness"]
    ]

    inversion = find_matrix(((2, 0), (0, 2)))
    coordinate_swap = find_matrix(((0, 1), (1, 0)))
    theta_reflection = find_matrix(((0, 2), (2, 0)))
    causal_intertwiners = intertwiner_rows(
        coordinate_swap, theta_reflection
    )
    axis_pair = next(
        row for row in rows
        if row["first_representative"] == (1, 0)
        and row["second_representative"] == (0, 1)
    )
    diagonal_axis_pair = next(
        row for row in rows
        if row["first_representative"] == DIAMOND_LINE
        and row["second_representative"] == (1, 0)
    )

    maximum_line_algebra_residual = max(
        abs(row["first_read_operator_system_dimension"] - 3)
        for row in rows
    )
    distinct_full_failures = sum(
        row["joint_generated_algebra_dimension"] != 9
        for row in distinct_rows
    )
    same_commutator_failures = sum(
        row["canonical_even_generator_commutator_norm"] > TOL
        for row in same_rows
    )
    distinct_commutator_failures = sum(
        row["canonical_even_generator_commutator_norm"] < TOL
        for row in distinct_rows
    )

    result = {
        "experiment": "completion-read to Weyl-subalgebra support classification",
        "unconditional_CST_layer": {
            "root_read_patterns": {
                "7": "first completion only",
                "11": "second completion only",
                "15": "both completions",
            },
            "what_is_derived": (
                "Boolean access to the relevant completion record and operator completeness"
            ),
            "what_is_not_derived": (
                "a homomorphism from that Boolean access lattice to qutrit Weyl subalgebras"
            ),
            "completeness_support_theorem": (
                "Writing the centered weighted effects as A_7+A_11+A_15=0 gives A_15=-(A_7+A_11). Therefore a Weyl mode invisible to both single-completion reads cannot appear only in the both-completion response."
            ),
            "consequence_for_diamond_mode": (
                "the (1,1) diamond mode responds iff at least one single-completion read is assigned access to its Weyl line"
            ),
        },
        "conditional_minimal_closed_read_model": {
            "axiom": (
                "each nontrivial single-completion read is a minimal subgroup-spanned Weyl *-subalgebra (one of four qutrit MASAs)"
            ),
            "Weyl_lines": [
                {"name": LINE_NAMES[line], "representative": line,
                 "elements": sorted(line_elements(line))}
                for line in LINE_REPRESENTATIVES
            ],
            "GL2_size": len(GL2),
            "involution_count": len(INVOLUTIONS),
            "ordered_line_assignments": len(rows),
            "same_line_assignments": len(same_rows),
            "distinct_line_assignments": len(distinct_rows),
            "responding_noncommutative_assignments": len(responding_quantum),
            "inert_noncommutative_assignments": len(inert_quantum),
            "responding_commuting_same_line_assignments": sum(
                row["diamond_response_allowed_by_completeness"]
                for row in same_rows
            ),
            "classification_rows": rows,
            "theorems": {
                "same_line": (
                    "the two reads generate one three-dimensional MASA and commute"
                ),
                "distinct_lines": (
                    "the two MASAs generate M3; any two nonzero centered Hermitian line elements fail to commute"
                ),
                "response": (
                    "diamond backreaction occurs exactly in assignments containing the diamond line"
                ),
            },
        },
        "named_controls": {
            "existing_triangle_exchange_inversion": {
                "matrix": matrix_text(inversion),
                "line_action": {
                    LINE_NAMES[line]: LINE_NAMES[line_image(inversion, line)]
                    for line in LINE_REPRESENTATIVES
                },
                "interpretation": (
                    "fixes every Weyl line and therefore cannot itself identify two distinct completion reads with complementary MASAs"
                ),
            },
            "coordinate_swap": {
                "matrix": matrix_text(coordinate_swap),
                "determinant": det2(coordinate_swap),
                "first_axis_image": LINE_NAMES[
                    line_image(coordinate_swap, (1, 0))
                ],
                "second_axis_image": LINE_NAMES[
                    line_image(coordinate_swap, (0, 1))
                ],
                "axis_model_diamond_response": axis_pair[
                    "diamond_response_allowed_by_completeness"
                ],
                "axis_model_generates_M3": (
                    axis_pair["joint_generated_algebra_dimension"] == 9
                ),
                "interpretation": (
                    "the theta P/Q clock-shift identification is quantum but Fourier-transverse to the diamond mode"
                ),
            },
            "responding_quantum_example": {
                "first_line": diagonal_axis_pair["first_read_line"],
                "second_line": diagonal_axis_pair["second_read_line"],
                "exchange_involutions": diagonal_axis_pair[
                    "exchange_involutions"
                ],
                "generates_M3": (
                    diagonal_axis_pair["joint_generated_algebra_dimension"] == 9
                ),
                "diamond_response": diagonal_axis_pair[
                    "diamond_response_allowed_by_completeness"
                ],
                "interpretation": (
                    "a responding noncommutative assignment exists, but selecting its relative line alignment is extra data"
                ),
            },
            "equivariant_linear_incidence_bridge": {
                "completion_exchange": matrix_text(coordinate_swap),
                "theta_support_reflection": matrix_text(theta_reflection),
                "intertwiner_count": len(causal_intertwiners),
                "intertwiners": causal_intertwiners,
                "all_send_completion_axes_to_theta_axes": all(
                    {
                        row["first_completion_image"],
                        row["second_completion_image"],
                    } == {"first_axis", "second_axis"}
                    for row in causal_intertwiners
                ),
                "any_contains_diamond_line": any(
                    row["image_pair_contains_diamond_line"]
                    for row in causal_intertwiners
                ),
                "interpretation": (
                    "conditional on a linear exchange-equivariant identification of completion records with the theta P/Q support plane, every allowed map selects the inert complementary-axis orbit"
                ),
            },
        },
        "audit": {
            "maximum_single_line_dimension_residual": (
                maximum_line_algebra_residual
            ),
            "distinct_pairs_failing_to_generate_M3": distinct_full_failures,
            "same_pair_nonzero_canonical_commutator_failures": (
                same_commutator_failures
            ),
            "distinct_pair_zero_canonical_commutator_failures": (
                distinct_commutator_failures
            ),
        },
        "decision": {
            "both_only_diamond_mode_allowed_by_completeness": False,
            "raw_CST_read_lattice_selects_a_Weyl_line_assignment": False,
            "minimal_distinct_read_algebras_force_M3": True,
            "minimal_distinct_read_algebras_force_diamond_response": False,
            "responding_quantum_assignments_exist": True,
            "inert_quantum_assignments_exist": True,
            "current_theta_clock_shift_alignment_responds": False,
            "equivariant_linear_completion_to_theta_bridge_responds": any(
                row["image_pair_contains_diamond_line"]
                for row in causal_intertwiners
            ),
            "conditional_inertness_under_linear_exchange_equivariant_bridge": (
                len(causal_intertwiners) > 0
                and not any(row["image_pair_contains_diamond_line"]
                            for row in causal_intertwiners)
            ),
            "general_inertness_theorem_from_current_postulates": False,
            "missing_datum": (
                "whether the linear exchange-equivariant completion-to-theta incidence bridge is a physical identification rather than merely the minimal candidate"
            ),
            "verdict": (
                "Completeness forbids the joint diamond mode from entering through the both-only cylinder. A response requires one single-completion read to carry the diamond Weyl line. Distinct minimal read algebras force noncommutative M3, but the raw access lattice does not choose their alignment. Moreover, all four linear maps intertwining completion exchange with the certified theta reflection select the complementary axes and are inert. A responding alignment therefore lies outside the minimal exchange-equivariant bridge."
            ),
        },
        "premortem": {
            "analytical_test_first": "exact support theorem",
            "observable": "Hilbert-Schmidt mode visibility",
            "smuggled_assumption": (
                "raw read lattice separated from conditional subalgebra closure"
            ),
            "algorithmic_artifact": "complete finite F3 census",
            "effect_size": "support zero/nonzero",
            "simplest_alternative": "relative Weyl alignment remains free",
            "falsifier": "derive the missing incidence functor",
        },
        "pass": bool(
            len(GL2) == 48
            and len(LINE_REPRESENTATIVES) == 4
            and len(rows) == 16
            and len(responding_quantum) == 6
            and len(inert_quantum) == 6
            and maximum_line_algebra_residual == 0
            and distinct_full_failures == 0
            and same_commutator_failures == 0
            and distinct_commutator_failures == 0
            and len(causal_intertwiners) == 4
            and not any(row["image_pair_contains_diamond_line"]
                        for row in causal_intertwiners)
        ),
    }
    output = HERE / "completion_location_weyl_read_support_classification.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("GL2/involutions/lines", len(GL2), len(INVOLUTIONS),
          len(LINE_REPRESENTATIVES))
    print("line assignments same/distinct", len(same_rows), len(distinct_rows))
    print("distinct responding/inert", len(responding_quantum),
          len(inert_quantum))
    print("audit", result["audit"])
    print(json.dumps(result["decision"], indent=2))
    print("saved", output)
    if not result["pass"]:
        raise AssertionError("Weyl read-support classification audit failed")


if __name__ == "__main__":
    main()
