"""CP-instrument lift gate for the analytic frame-POVM tower.

The effect tower is projective, but an instrument is stronger than its POVM.
This gate distinguishes:

1. the square-root/Lueders instrument for one chosen deletion;
2. an arbitrary same-carrier CP instrument with a classical cap outcome;
3. simultaneous naturality for every possible cap deletion.

Every cap effect has rank one.  Therefore every CP operation realizing that
effect is necessarily Holevo/measure-prepare:

    I_i(A) = tr(sigma_i A) F_i.

This converts the universal retained-branch naturality problem into a finite
linear system in the post-measurement states sigma_i.  Infeasibility of the
relaxed system (allowing arbitrary real matrices, before Hermiticity or
positivity) is a rigorous obstruction to a same-carrier CP lift.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

from support_frame_povm_projective_tower_gate import frame_parent
from support_postprocessed_projective_descent_gate import (
    native_comparison,
    permutation_representation,
)
from support_two_cycle_shared_pair_descent_gate import max_abs


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_frame_povm_cp_instrument_lift_gate.json"
TOL = 1.0e-9


def psd_sqrt(matrix):
    symmetric = (matrix + matrix.T) / 2.0
    values, vectors = np.linalg.eigh(symmetric)
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.T


def deletion_comparison(n, deleted):
    """Coisometry H_(n+1)->H_n deleting one arbitrary source cap."""
    row = native_comparison(n)
    remaining = [index for index in range(n + 1) if index != deleted]
    permutation = remaining + [deleted]
    source_permutation = permutation_representation(
        row["source_rays"], permutation
    )
    return row["comparison"] @ source_permutation.T, remaining


def lueders_operation(effect, matrix):
    root = psd_sqrt(effect)
    return root @ matrix @ root


def lueders_naturality_residual(n, lam, deleted):
    source = frame_parent(n + 1, lam)["effects"]
    target = frame_parent(n, lam)["effects"]
    comparison, remaining = deletion_comparison(n, deleted)
    maximum = 0.0
    retained_rows = []
    for target_index, source_index in enumerate(remaining, start=1):
        branch_maximum = 0.0
        for a in range(n + 1):
            for b in range(n + 1):
                matrix = np.zeros((n + 1, n + 1))
                matrix[a, b] = 1.0
                descended = comparison @ lueders_operation(
                    source[source_index + 1], matrix
                ) @ comparison.T
                target_branch = lueders_operation(
                    target[target_index], comparison @ matrix @ comparison.T
                )
                branch_maximum = max(
                    branch_maximum, max_abs(descended - target_branch)
                )
        retained_rows.append(branch_maximum)
        maximum = max(maximum, branch_maximum)

    merged_maximum = 0.0
    for a in range(n + 1):
        for b in range(n + 1):
            matrix = np.zeros((n + 1, n + 1))
            matrix[a, b] = 1.0
            source_merged = (
                lueders_operation(source[0], matrix)
                + lueders_operation(source[deleted + 1], matrix)
            )
            descended = comparison @ source_merged @ comparison.T
            target_branch = lueders_operation(
                target[0], comparison @ matrix @ comparison.T
            )
            merged_maximum = max(
                merged_maximum, max_abs(descended - target_branch)
            )
    maximum = max(maximum, merged_maximum)
    return {
        "deleted": deleted,
        "retained_branch_residuals": retained_rows,
        "merged_null_residual": merged_maximum,
        "maximum_residual": maximum,
    }


def effect_descent_residual(n, lam, deleted):
    source = frame_parent(n + 1, lam)["effects"]
    target = frame_parent(n, lam)["effects"]
    comparison, remaining = deletion_comparison(n, deleted)
    retained = max(
        max_abs(
            comparison @ source[source_index + 1] @ comparison.T
            - target[target_index]
        )
        for target_index, source_index in enumerate(remaining, start=1)
    )
    merged = max_abs(
        comparison
        @ (source[0] + source[deleted + 1])
        @ comparison.T
        - target[0]
    )
    return max(retained, merged)


def state_layout(n, include_null):
    target_outcomes = list(range(0 if include_null else 1, n + 1))
    source_outcomes = list(range(0 if include_null else 1, n + 2))
    layout = []
    for level, dimension, outcomes in (
        ("target", n, target_outcomes),
        ("source", n + 1, source_outcomes),
    ):
        for outcome in outcomes:
            for row in range(dimension):
                for column in range(dimension):
                    layout.append((level, outcome, row, column))
    return layout, target_outcomes, source_outcomes


def unpack_states(vector, n, include_null, layout):
    target = {
        outcome: np.zeros((n, n))
        for outcome in range(0 if include_null else 1, n + 1)
    }
    source = {
        outcome: np.zeros((n + 1, n + 1))
        for outcome in range(0 if include_null else 1, n + 2)
    }
    for value, (level, outcome, row, column) in zip(vector, layout):
        (target if level == "target" else source)[outcome][row, column] = value
    return target, source


def rank_one_instrument_residual(vector, n, deletions, include_merge, layout):
    target_states, source_states = unpack_states(
        vector, n, include_merge, layout
    )
    residual = []

    # Unit trace is necessary for I_i(I)=F_i.  Hermiticity and positivity are
    # deliberately not imposed: failure of this relaxed system is stronger.
    for states in (target_states, source_states):
        for state in states.values():
            residual.append(float(np.trace(state)) - 1.0)

    source_effects = frame_parent(n + 1, 1.0)["effects"]
    target_effects = frame_parent(n, 1.0)["effects"]
    for deleted in deletions:
        comparison, remaining = deletion_comparison(n, deleted)
        for target_index, source_index in enumerate(remaining, start=1):
            source_state = source_states[source_index + 1]
            target_state = target_states[target_index]
            required_source = comparison.T @ target_state @ comparison
            residual.extend((source_state - required_source).ravel())

        if include_merge:
            for a in range(n + 1):
                for b in range(n + 1):
                    matrix = np.zeros((n + 1, n + 1))
                    matrix[a, b] = 1.0
                    source_value_null = float(
                        np.trace(source_states[0] @ matrix)
                    )
                    source_value_deleted = float(
                        np.trace(source_states[deleted + 1] @ matrix)
                    )
                    left = (
                        source_value_null
                        * comparison @ source_effects[0] @ comparison.T
                        + source_value_deleted
                        * comparison
                        @ source_effects[deleted + 1]
                        @ comparison.T
                    )
                    right_value = float(np.trace(
                        target_states[0]
                        @ (comparison @ matrix @ comparison.T)
                    ))
                    right = right_value * target_effects[0]
                    residual.extend((left - right).ravel())
    return np.asarray(residual)


def relaxed_rank_one_solve(n, deletions, include_merge):
    layout, _, _ = state_layout(n, include_merge)
    variable_count = len(layout)
    zero = np.zeros(variable_count)
    offset = rank_one_instrument_residual(
        zero, n, deletions, include_merge, layout
    )
    design = np.empty((len(offset), variable_count))
    for index in range(variable_count):
        unit = np.zeros(variable_count)
        unit[index] = 1.0
        design[:, index] = (
            rank_one_instrument_residual(
                unit, n, deletions, include_merge, layout
            )
            - offset
        )
    solution, _, rank, singular_values = np.linalg.lstsq(
        design, -offset, rcond=None
    )
    residual = design @ solution + offset
    target_states, source_states = unpack_states(
        solution, n, include_merge, layout
    )
    state_blocks = list(target_states.values()) + list(source_states.values())
    return {
        "deletions": list(deletions),
        "include_merged_null_branch": include_merge,
        "variable_count": variable_count,
        "equation_count": len(offset),
        "linear_rank": int(rank),
        "nullity": int(variable_count - rank),
        "maximum_relaxed_residual": max_abs(residual),
        "l2_relaxed_residual": float(np.linalg.norm(residual)),
        "least_norm_state_minimum_symmetric_eigenvalue": float(min(
            np.min(np.linalg.eigvalsh((state + state.T) / 2.0))
            for state in state_blocks
        )),
        "least_norm_state_maximum_asymmetry": float(max(
            max_abs(state - state.T) for state in state_blocks
        )),
        "smallest_nonzero_singular_value": float(
            min(value for value in singular_values if value > 1.0e-10)
        ),
    }


def main():
    n = 3
    lambdas = (1.0, 0.9, 0.5)
    effect_rows = []
    maximum_effect_residual = 0.0
    for lam in lambdas:
        for deleted in range(n + 1):
            residual = effect_descent_residual(n, lam, deleted)
            maximum_effect_residual = max(maximum_effect_residual, residual)
            effect_rows.append({
                "lambda": lam,
                "deleted": deleted,
                "residual": residual,
            })

    lueders_rows = [
        lueders_naturality_residual(n, lam, deleted)
        for lam in lambdas
        for deleted in range(n + 1)
    ]
    minimum_lueders_failure = min(
        row["maximum_residual"] for row in lueders_rows
    )

    retained_solve_rows = [
        relaxed_rank_one_solve(n, tuple(range(count)), False)
        for count in range(1, n + 2)
    ]
    full_single_delete = relaxed_rank_one_solve(n, (n,), True)
    full_all_delete = relaxed_rank_one_solve(
        n, tuple(range(n + 1)), True
    )

    single_retained_residual = retained_solve_rows[0][
        "maximum_relaxed_residual"
    ]
    all_retained_residual = retained_solve_rows[-1][
        "maximum_relaxed_residual"
    ]

    gates = {
        "frame_effects_descend_for_every_deleted_cap": (
            maximum_effect_residual < TOL
        ),
        "lambda_one_frame_effects_are_rank_one": all(
            np.linalg.matrix_rank(
                effect, tol=1.0e-8
            ) == 1
            for carrier in (frame_parent(3, 1.0), frame_parent(4, 1.0))
            for effect in carrier["effects"]
        ),
        "Lueders_instrument_fails_deletion_naturality": (
            minimum_lueders_failure > 1.0e-4
        ),
        "one_distinguished_deletion_has_a_relaxed_rank_one_lift": (
            single_retained_residual < TOL
            and full_single_delete["maximum_relaxed_residual"] < TOL
        ),
        "all_deletions_admit_compatible_retained_rank_one_operations": (
            all_retained_residual < TOL
        ),
        "all_deletions_obstruct_full_lambda_one_instrument": (
            full_all_delete["maximum_relaxed_residual"] > 1.0e-4
        ),
        "lambda_one_obstruction_is_localized_to_null_deleted_merge": (
            retained_solve_rows[-1]["maximum_relaxed_residual"] < TOL
            and full_all_delete["maximum_relaxed_residual"] > 1.0e-4
        ),
    }
    gates = {key: bool(value) for key, value in gates.items()}

    payload = {
        "gate": "same-carrier CP-instrument lift of the frame-POVM tower",
        "scope": (
            "minimal 4-to-3 carrier square with every possible cap deletion; "
            "retained cap operations are classified for every 0<lambda<=1, "
            "while the full-instrument obstruction proved here is specifically "
            "the rank-one null boundary lambda=1"
        ),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "rank-one effects reduce arbitrary CP cap branches to a linear Holevo-state problem"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "the tested object is the exact superoperator naturality square, not only POVM marginal descent"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "Lueders is only a control; the obstruction optimizes over every same-carrier CP operation by rank-one classification"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all four cap deletions are imposed and a one-deletion control isolates refoliation rather than labeling"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "the decisive residual is a deterministic inconsistent linear system, not statistical evidence"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "a distinguished-deletion measure/prepare lift is admitted and separated from the all-deletion theorem"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "an exact relaxed full-branch linear solution for all deletions would falsify the lambda-one obstruction"},
        ],
        "effect_descent_rows": effect_rows,
        "maximum_effect_descent_residual": maximum_effect_residual,
        "Lueders_rows": lueders_rows,
        "minimum_Lueders_failure": minimum_lueders_failure,
        "relaxed_retained_rank_one_solutions": retained_solve_rows,
        "relaxed_full_rank_one_single_deletion": full_single_delete,
        "relaxed_full_rank_one_all_deletions": full_all_delete,
        "interpretation": (
            "the frame POVMs form an all-n projective effect/record tower and "
            "their retained rank-one cap operations admit simultaneous "
            "all-deletion lifts.  At the maximal lambda=1 boundary, however, "
            "the null effect is also rank one and the deleted-cap/null merge "
            "has no same-carrier CP realization, already on 4-to-3, even after "
            "Hermiticity and positivity are relaxed.  Lambda<1 has a full-rank "
            "null effect and is not decided by this obstruction; alternatively "
            "an enlarged archive environment may retain deletion provenance"
        ),
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("=== FRAME-POVM CP-INSTRUMENT LIFT GATE ===")
    print(f"effect descent residual: {maximum_effect_residual:.3e}")
    print(
        "Lueders minimum failure: "
        f"{minimum_lueders_failure:.6e}"
    )
    print(
        "relaxed retained residuals by deletion count: "
        + ", ".join(
            f"{row['maximum_relaxed_residual']:.3e}"
            for row in retained_solve_rows
        )
    )
    print(
        "full rank-one single/all residual: "
        f"{full_single_delete['maximum_relaxed_residual']:.3e} / "
        f"{full_all_delete['maximum_relaxed_residual']:.3e}"
    )
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
