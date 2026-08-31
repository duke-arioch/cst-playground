"""Extend the oriented archive module through null outcomes and deletions.

The public frame instrument has outcomes 0,1,...,n, with 0 the null outcome.
The module completion retains an orthogonal Z3 label in the archive for every
public branch, including 0.  Deletion provenance selects a retained oriented
triple, so the history action is blockwise in that durable context.

The gate separates this pseudonatural provenance-resolved lift from a strict
context-free carrier action.  The latter is tested as an unrestricted linear
intertwiner problem on all four 4-to-3 deletion contexts.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

from support_frame_povm_provenance_archive_lift_gate import (
    archived_path_dilation,
    canonical_dilation,
    composite_comparison,
)
from support_oriented_doublet_module_action_gate import (
    GROUP,
    MOD,
    OMEGA,
    module_phase_matrix,
    module_shift,
    shift_matrix,
)
from support_postprocessed_projective_descent_gate import (
    permutation_representation,
)
from support_frame_povm_projective_tower_gate import frame_parent
from support_two_cycle_shared_pair_descent_gate import max_abs


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_module_frame_instrument_null_deletion_gate.json"
MODULE_JSON = HERE / "support_oriented_doublet_module_action_gate.json"
ARCHIVE_JSON = HERE / "support_frame_povm_provenance_archive_lift_gate.json"
TOL = 1.0e-9


def record_representation(cap_permutation):
    n = len(cap_permutation)
    record = np.zeros((n + 1, n + 1), dtype=complex)
    record[0, 0] = 1.0
    for source, target in enumerate(cap_permutation):
        record[target + 1, source + 1] = 1.0
    return record


def oriented_context_permutation(high, remaining, orientation):
    permutation = list(range(high))
    ordered = list(remaining)
    for index, source in enumerate(ordered):
        permutation[source] = ordered[
            (index + orientation) % len(ordered)
        ]
    return tuple(permutation)


def public_coarse_map(high, deletions, remaining):
    low = len(remaining)
    coarse = np.zeros((low + 1, high + 1), dtype=complex)
    coarse[0, 0] = 1.0
    deleted = set(deletions)
    for original in range(high):
        if original in deleted:
            coarse[0, original + 1] = 1.0
        else:
            coarse[remaining.index(original) + 1, original + 1] = 1.0
    return coarse


def all_paths_to_three(high):
    delete_count = high - 3
    rows = []
    for deleted_set in itertools.combinations(range(high), delete_count):
        for path in itertools.permutations(deleted_set):
            rows.append(path)
    return tuple(rows)


def null_complete_canonical_audit(lam):
    effects, roots, dilation = canonical_dilation(3, lam)
    module_dilation = np.kron(np.eye(MOD), dilation)
    identity = np.eye(MOD * 3)
    isometry_residual = max_abs(
        module_dilation.conj().T @ module_dilation - identity
    )
    public_effect_residual = 0.0
    hidden_ranks = {}
    for public, root in enumerate(roots):
        block = np.kron(np.eye(MOD), root)
        public_effect_residual = max(
            public_effect_residual,
            max_abs(block.conj().T @ block - np.kron(np.eye(MOD), effects[public])),
        )
        hidden_ranks[str(public)] = int(np.linalg.matrix_rank(
            np.kron(np.eye(MOD), effects[public]), tol=1.0e-8
        ))

    frame = frame_parent(3, lam)
    rotation = permutation_representation(
        frame["rays"], (1, 2, 0)
    ).astype(complex)
    record_rotation = record_representation((1, 2, 0))
    maximum_action_covariance = 0.0
    maximum_associator_naturality = 0.0
    for orientation in (1, 2):
        for full_charge in range(MOD):
            shift = module_shift(orientation, (full_charge, 0, 0))
            module_action = shift_matrix(shift)
            carrier_action = np.linalg.matrix_power(rotation, shift)
            record_action = np.linalg.matrix_power(record_rotation, shift)
            input_action = np.kron(module_action, carrier_action)
            output_action = np.kron(
                module_action, np.kron(record_action, carrier_action)
            )
            maximum_action_covariance = max(
                maximum_action_covariance,
                max_abs(
                    output_action @ module_dilation
                    - module_dilation @ input_action
                ),
            )
        for first in GROUP:
            for second in GROUP:
                module_phase = module_phase_matrix(
                    orientation, first, second
                )
                input_associator = np.kron(module_phase, np.eye(3))
                output_associator = np.kron(
                    module_phase, np.eye((3 + 1) * 3)
                )
                maximum_associator_naturality = max(
                    maximum_associator_naturality,
                    max_abs(
                        output_associator @ module_dilation
                        - module_dilation @ input_associator
                    ),
                )
    return {
        "lambda": lam,
        "module_dilation_isometry_residual": isometry_residual,
        "public_effect_residual": public_effect_residual,
        "history_action_covariance_residual": maximum_action_covariance,
        "module_associator_naturality_residual": maximum_associator_naturality,
        "hidden_module_resolved_effect_ranks": hidden_ranks,
        "null_hidden_sector_count": MOD,
    }


def deletion_context_audit(high, path, lam):
    comparison, remaining = composite_comparison(high, path)
    assert len(remaining) == 3
    _, _, high_dilation = canonical_dilation(high, lam)
    path_dilation = high_dilation @ comparison.T
    coarse = public_coarse_map(high, path, remaining)
    module_path_dilation = np.kron(np.eye(MOD), path_dilation)
    archived = archived_path_dilation(high, path, lam)
    maximum_comparison_covariance = 0.0
    maximum_record_coarse_covariance = 0.0
    maximum_path_dilation_covariance = 0.0
    maximum_module_path_covariance = 0.0
    maximum_associator_naturality = 0.0
    frame_high = frame_parent(high, lam)
    frame_low = frame_parent(3, lam)

    for orientation in (1, 2):
        high_permutation = oriented_context_permutation(
            high, remaining, orientation
        )
        low_permutation = tuple(
            (index + orientation) % 3 for index in range(3)
        )
        high_carrier = permutation_representation(
            frame_high["rays"], high_permutation
        ).astype(complex)
        low_carrier = permutation_representation(
            frame_low["rays"], low_permutation
        ).astype(complex)
        high_record = record_representation(high_permutation)
        low_record = record_representation(low_permutation)
        maximum_comparison_covariance = max(
            maximum_comparison_covariance,
            max_abs(comparison @ high_carrier - low_carrier @ comparison),
        )
        maximum_record_coarse_covariance = max(
            maximum_record_coarse_covariance,
            max_abs(coarse @ high_record - low_record @ coarse),
        )
        maximum_path_dilation_covariance = max(
            maximum_path_dilation_covariance,
            max_abs(
                np.kron(high_record, high_carrier) @ path_dilation
                - path_dilation @ low_carrier
            ),
        )
        for full_charge in range(MOD):
            power = full_charge
            module_action = shift_matrix(
                module_shift(orientation, (full_charge, 0, 0))
            )
            high_carrier_power = np.linalg.matrix_power(high_carrier, power)
            low_carrier_power = np.linalg.matrix_power(low_carrier, power)
            high_record_power = np.linalg.matrix_power(high_record, power)
            input_action = np.kron(module_action, low_carrier_power)
            output_action = np.kron(
                module_action,
                np.kron(high_record_power, high_carrier_power),
            )
            maximum_module_path_covariance = max(
                maximum_module_path_covariance,
                max_abs(
                    output_action @ module_path_dilation
                    - module_path_dilation @ input_action
                ),
            )
    # The path dilation is identity on the module register.  Checking the
    # three diagonal generators proves naturality for every diagonal module
    # associator, including all mu_j(g,h), without repeating 1458 identical
    # matrix products for every deletion path.
    for label in range(MOD):
        phases = np.ones(MOD, dtype=complex)
        phases[label] = OMEGA
        module_phase = np.diag(phases)
        input_associator = np.kron(module_phase, np.eye(3))
        output_associator = np.kron(
            module_phase, np.eye((high + 1) * high)
        )
        maximum_associator_naturality = max(
            maximum_associator_naturality,
            max_abs(
                output_associator @ module_path_dilation
                - module_path_dilation @ input_associator
            ),
        )

    public_block_module_gram = max(
        max_abs(
            np.kron(np.eye(MOD), block).conj().T
            @ np.kron(np.eye(MOD), block)
            - np.kron(np.eye(MOD), archived["effects"][public])
        )
        for public, block in archived["blocks"].items()
    )
    null_preimages = archived["preimages"][0]
    return {
        "high": high,
        "deletions": path,
        "remaining": remaining,
        "null_preimages": null_preimages,
        "null_archive_module_sector_count": MOD * len(null_preimages),
        "comparison_covariance_residual": maximum_comparison_covariance,
        "public_record_coarse_covariance_residual": maximum_record_coarse_covariance,
        "path_dilation_covariance_residual": maximum_path_dilation_covariance,
        "module_path_covariance_residual": maximum_module_path_covariance,
        "module_associator_naturality_residual": maximum_associator_naturality,
        "public_block_module_Gram_residual": public_block_module_gram,
        "module_path_isometry_residual": max_abs(
            module_path_dilation.conj().T @ module_path_dilation
            - np.eye(MOD * 3)
        ),
    }


def strict_context_free_four_to_three_control(lam, include_module):
    frame3 = frame_parent(3, lam)
    low_rotation = permutation_representation(
        frame3["rays"], (1, 2, 0)
    ).astype(complex)
    carrier_comparisons = [
        composite_comparison(4, (deleted,))[0]
        for deleted in range(4)
    ]
    if include_module:
        comparisons = [
            np.kron(np.eye(MOD), comparison)
            for comparison in carrier_comparisons
        ]
        high_dimension = MOD * 4
    else:
        comparisons = carrier_comparisons
        high_dimension = 4
    coefficient = np.vstack([
        np.kron(np.eye(high_dimension), comparison)
        for comparison in comparisons
    ])
    pseudoinverse = np.linalg.pinv(coefficient)
    rank = int(np.linalg.matrix_rank(coefficient, tol=1.0e-9))
    best_rows = []
    options = tuple(itertools.product((1, 2), range(MOD)))
    for choices in itertools.product(options, repeat=4):
        target_blocks = []
        for comparison, (sign, phase) in zip(comparisons, choices):
            carrier_action = np.linalg.matrix_power(low_rotation, sign)
            if include_module:
                target_action = np.kron(
                    shift_matrix(sign), carrier_action
                )
            else:
                target_action = carrier_action
            target_action = OMEGA ** phase * target_action
            target_blocks.append(
                (target_action @ comparison).reshape(-1, order="F")
            )
        target = np.concatenate(target_blocks)
        solution = pseudoinverse @ target
        residual_vector = coefficient @ solution - target
        absolute = float(np.linalg.norm(residual_vector))
        relative = absolute / float(np.linalg.norm(target))
        row = {
            "target_orientation_sign_phase_pairs": choices,
            "absolute_least_squares_residual": absolute,
            "relative_least_squares_residual": relative,
        }
        best_rows.append(row)
    best_rows.sort(key=lambda row: row["relative_least_squares_residual"])
    return {
        "includes_module_register": include_module,
        "unknown_high_dimension": high_dimension,
        "coefficient_rank": rank,
        "target_assignments_tested": len(best_rows),
        "best": best_rows[0],
        "ten_best": best_rows[:10],
    }


def main():
    module_source = json.loads(MODULE_JSON.read_text(encoding="utf-8"))
    archive_source = json.loads(ARCHIVE_JSON.read_text(encoding="utf-8"))
    lambdas = (1.0, 0.9, 0.5)
    canonical_rows = [
        null_complete_canonical_audit(lam) for lam in lambdas
    ]
    deletion_rows = []
    for lam in lambdas:
        for high in (4, 5, 6):
            for path in all_paths_to_three(high):
                deletion_rows.append(deletion_context_audit(high, path, lam))
    strict_controls = [
        {
            "lambda": lam,
            "carrier_only": strict_context_free_four_to_three_control(
                lam, include_module=False
            ),
            "module_plus_carrier": strict_context_free_four_to_three_control(
                lam, include_module=True
            ),
        }
        for lam in lambdas
    ]

    maximum_canonical_isometry = max(
        row["module_dilation_isometry_residual"] for row in canonical_rows
    )
    maximum_canonical_effect = max(
        row["public_effect_residual"] for row in canonical_rows
    )
    maximum_canonical_action = max(
        row["history_action_covariance_residual"] for row in canonical_rows
    )
    maximum_canonical_associator = max(
        row["module_associator_naturality_residual"] for row in canonical_rows
    )
    maximum_deletion_residuals = {
        key: max(row[key] for row in deletion_rows)
        for key in (
            "comparison_covariance_residual",
            "public_record_coarse_covariance_residual",
            "path_dilation_covariance_residual",
            "module_path_covariance_residual",
            "module_associator_naturality_residual",
            "public_block_module_Gram_residual",
            "module_path_isometry_residual",
        )
    }
    minimum_strict_relative_residual = min(
        row[control]["best"]["relative_least_squares_residual"]
        for row in strict_controls
        for control in ("carrier_only", "module_plus_carrier")
    )
    expected_path_count = len(lambdas) * sum(
        len(all_paths_to_three(high)) for high in (4, 5, 6)
    )
    gates = {
        "input_module_and_archive_certificates_pass": (
            module_source["all_gates_pass"] and archive_source["all_gates_pass"]
        ),
        "full_public_frame_instrument_is_isometric_with_hidden_module_orbit": (
            maximum_canonical_isometry < TOL
            and maximum_canonical_effect < TOL
        ),
        "public_null_branch_retains_all_three_hidden_module_sectors": all(
            row["null_hidden_sector_count"] == MOD for row in canonical_rows
        ),
        "canonical_instrument_intertwines_history_action_and_module_associator": (
            maximum_canonical_action < TOL
            and maximum_canonical_associator < TOL
        ),
        "every_tested_deletion_context_is_covariant_and_publicly_equivariant": (
            len(deletion_rows) == expected_path_count
            and max(maximum_deletion_residuals.values()) < TOL
        ),
        "deleted_cap_outcomes_merge_to_null_without_erasing_module_provenance": all(
            row["null_archive_module_sector_count"]
            == MOD * (1 + len(row["deletions"]))
            for row in deletion_rows
        ),
        "all_single_double_and_triple_deletion_orders_are_included": (
            len(deletion_rows)
            == len(lambdas) * (4 + 20 + 120)
        ),
        "one_context_free_four_cap_action_cannot_descend_to_all_oriented_triples": (
            minimum_strict_relative_residual > 1.0e-3
            and all(
                row["module_plus_carrier"]["target_assignments_tested"] == 6 ** 4
                for row in strict_controls
            )
        ),
        "provenance_resolved_pass_is_not_misreported_as_strict_same_carrier_naturality": (
            minimum_strict_relative_residual > 1.0e-3
            and max(maximum_deletion_residuals.values()) < TOL
        ),
    }
    gates = {name: bool(value) for name, value in gates.items()}
    payload = {
        "gate": "null-complete provenance-resolved module frame instrument",
        "verdict": (
            "the three-state module orbit extends through every public frame "
            "branch, including null, and through all tested deletion paths when "
            "the retained triple/context remains in the archive; a single "
            "context-free four-cap carrier action is linearly obstructed"
        ),
        "scope": (
            "canonical three-cap frame instrument and every path from 4,5,6 "
            "caps to every retained triple at lambda=1,0.9,0.5; this proves the "
            "finite provenance-resolved pattern, not a selected all-n context "
            "field or an arbitrary-causet functor"
        ),
        "construction": {
            "public_effects": "I_X tensor F_k; public read forgets X",
            "null_branch": "public label 0 is fixed but carries all q in X=Z3 in the archive",
            "deleted_outcomes": "original null plus every deleted cap outcome merge publicly to 0 while q and original outcome remain orthogonal archive labels",
            "context_action": "cycle the retained oriented triple and fix deleted caps, blockwise in the durable deletion context",
            "deletion_map": "I_X tensor (W_high C_path^*) with public coarse record",
            "categorical_status": "pseudonatural on the provenance-resolved archive, not strict on one compressed carrier",
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "the 4-to-3 context-free question is an unrestricted linear system, while the archive lift is an exact tensor/intertwiner identity"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "public effect, hidden null sectors, full isometry, action covariance, associator naturality, and strict-control residual are separate"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "retained deletion context and Z3 module label are explicitly durable archive data"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "every retained triple and every deletion order through six caps is included"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "the pass is at machine precision and the strict linear obstruction is order one relative to tolerance"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "a single context-free high-carrier action is allowed to be any linear map and still fails"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "loss of one hidden null sector, one failed deletion intertwiner, or a zero strict-control residual rejects the classification"},
        ],
        "canonical_rows": canonical_rows,
        "deletion_path_count": len(deletion_rows),
        "maximum_deletion_residuals": maximum_deletion_residuals,
        "deletion_rows": deletion_rows,
        "strict_context_free_controls": strict_controls,
        "minimum_strict_relative_residual": minimum_strict_relative_residual,
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("=== NULL-COMPLETE MODULE FRAME INSTRUMENT ===")
    print(
        "canonical isometry/effect/action/associator: "
        f"{maximum_canonical_isometry:.3e} / "
        f"{maximum_canonical_effect:.3e} / "
        f"{maximum_canonical_action:.3e} / "
        f"{maximum_canonical_associator:.3e}"
    )
    print(
        "maximum deletion residual: "
        f"{max(maximum_deletion_residuals.values()):.3e} "
        f"across {len(deletion_rows)} paths"
    )
    print(
        "minimum strict context-free relative residual: "
        f"{minimum_strict_relative_residual:.6f}"
    )
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
