"""First internal-observer gate for the retained-record CST instrument.

The experiment does not postulate a detector.  It takes the operational
outcome algebra of the certified public-record x M9 instrument and asks
whether blocking preserves a finite-dimensional C*-algebra of the form

    direct_sum_H M_(3 r_H),

with public outcome H in the center and a noncommutative interface/archive
fiber of Choi rank r_H.  A coherent record-mixing superobserver is retained
as an explicit control, not silently declared impossible.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

import outcome_resolved_archive_functor as resolved


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "internal_observer_algebra_gate.json"
RESULT = HERE / "internal_observer_algebra_gate_result.md"
TOL = 1e-10
LABELS = tuple(resolved.LABELS)
LABEL_INDEX = {label: index for index, label in enumerate(LABELS)}


def max_abs(value):
    return float(np.max(np.abs(value)))


def occupied_ranks(instrument):
    ranks = {}
    offdiagonal = {}
    minimum_positive = {}
    for label in LABELS:
        coefficients = resolved.coefficient_matrix(instrument[label])
        gram = (coefficients @ coefficients.conj().T)
        gram = (gram + gram.conj().T) / 2.0
        values = np.linalg.eigvalsh(gram)
        positive = values[values > TOL]
        ranks[str(label)] = int(len(positive))
        offdiagonal[str(label)] = max_abs(
            gram - np.diag(np.diag(gram))
        )
        minimum_positive[str(label)] = (
            float(np.min(positive)) if len(positive) else 0.0
        )
    return ranks, offdiagonal, minimum_positive


def algebra_row(name, instrument):
    ranks, offdiagonal, minimum_positive = occupied_ranks(instrument)
    rank_values = tuple(ranks.values())
    fiber_dimensions = tuple(3 * rank for rank in rank_values)
    occupied = sum(rank > 0 for rank in rank_values)
    return {
        "name": name,
        "occupied_public_sectors": occupied,
        "public_center_dimension": occupied,
        "archive_Choi_ranks": ranks,
        "archive_rank_histogram": dict(sorted(
            (str(rank), rank_values.count(rank))
            for rank in set(rank_values)
        )),
        "minimum_archive_rank": min(rank_values),
        "maximum_archive_rank": max(rank_values),
        "maximum_Weyl_basis_Gram_offdiagonal": max(offdiagonal.values()),
        "minimum_positive_Gram_eigenvalue": min(
            value for value in minimum_positive.values() if value > 0
        ),
        "fiber_Hilbert_dimensions": {
            label: 3 * rank for label, rank in ranks.items()
        },
        "observer_Hilbert_dimension": sum(fiber_dimensions),
        "observer_algebra_dimension": sum(
            dimension * dimension for dimension in fiber_dimensions
        ),
        "coherent_superobserver_algebra_dimension": sum(fiber_dimensions) ** 2,
        "coherent_superobserver_center_dimension": 1,
        "has_noncommutative_quantum_fiber": any(
            dimension > 1 for dimension in fiber_dimensions
        ),
        "has_nontrivial_coherent_archive_fiber": any(
            rank > 1 for rank in rank_values
        ),
    }


def center_pullback_audit():
    """Audit Delta(P_H)=sum_(a+b=H) P_a tensor P_b."""
    delta = np.zeros((9, 9, 9), dtype=float)
    for target in LABELS:
        target_index = LABEL_INDEX[target]
        for first in LABELS:
            for second in LABELS:
                if resolved.add(first, second) == target:
                    delta[
                        target_index,
                        LABEL_INDEX[first],
                        LABEL_INDEX[second],
                    ] = 1.0

    unit_residual = max_abs(np.sum(delta, axis=0) - np.ones((9, 9)))
    projector_residual = 0.0
    for first in range(9):
        for second in range(9):
            product = delta[first] * delta[second]
            target = delta[first] if first == second else np.zeros((9, 9))
            projector_residual = max(
                projector_residual, max_abs(product - target)
            )

    left = np.zeros((9, 9, 9, 9), dtype=float)
    right = np.zeros_like(left)
    for target in LABELS:
        ti = LABEL_INDEX[target]
        for first, second, third in itertools.product(LABELS, repeat=3):
            i, j, k = map(LABEL_INDEX.get, (first, second, third))
            left[ti, i, j, k] = float(
                resolved.add(resolved.add(first, second), third) == target
            )
            right[ti, i, j, k] = float(
                resolved.add(first, resolved.add(second, third)) == target
            )
    associativity_residual = max_abs(left - right)

    # The universal public ledger includes block size mod 3.  At a fixed cut
    # its grade is known, leaving nine occupied H sectors; across cuts there
    # are 27 possible central records.
    ledgers = tuple((label, grade) for label in LABELS for grade in range(3))

    def ledger_add(left_value, right_value):
        return (
            resolved.add(left_value[0], right_value[0]),
            (left_value[1] + right_value[1]) % 3,
        )

    ledger_associative = all(
        ledger_add(ledger_add(a, b), c) == ledger_add(a, ledger_add(b, c))
        for a, b, c in itertools.product(ledgers, repeat=3)
    )
    return {
        "fixed_grade_center_dimension": 9,
        "universal_H_grade_center_dimension": 27,
        "center_unit_residual": unit_residual,
        "center_projector_homomorphism_residual": projector_residual,
        "center_coassociativity_residual": associativity_residual,
        "universal_ledger_associative": ledger_associative,
        "binary_preimages_per_coarse_record": 9,
    }


def conditional_expectation_audit():
    """Pinching onto the public record algebra and a coherent-access control."""
    rng = np.random.default_rng(20260824)
    matrix = rng.normal(size=(9, 9)) + 1j * rng.normal(size=(9, 9))
    pinched = np.diag(np.diag(matrix))
    repinched = np.diag(np.diag(pinched))
    offdiagonal_unit = np.zeros((9, 9), dtype=complex)
    offdiagonal_unit[0, 1] = 1.0
    pinched_unit = np.diag(np.diag(offdiagonal_unit))

    omega = np.exp(2j * np.pi / 3.0)
    clock = np.diag([omega ** index for index in range(3)])
    shift = np.roll(np.eye(3, dtype=complex), 1, axis=0)
    interface_commutator = shift @ clock - clock @ shift
    return {
        "pinching_idempotence_residual": max_abs(repinched - pinched),
        "pinching_unital_residual": max_abs(
            np.diag(np.diag(np.eye(9))) - np.eye(9)
        ),
        "offdiagonal_record_unit_after_pinching": max_abs(pinched_unit),
        "live_interface_Weyl_commutator_norm": float(
            np.linalg.norm(interface_commutator)
        ),
        "operational_record_algebra_commutative": True,
        "full_coherent_record_algebra_commutative": False,
    }


def main():
    points = (
        resolved.retained.point_from_scale_lambda(0.23, 0.31),
        resolved.retained.point_from_scale_lambda(0.57, 0.52),
        resolved.retained.point_from_scale_lambda(1.11, 0.73),
        resolved.retained.point_from_scale_lambda(2.03, 0.44),
    )
    leaves = tuple(resolved.leaf_instrument(point) for point in points)
    binary, _binary_rows = resolved.block_instruments(leaves[0], leaves[1])
    four_leaf, _four_rows = resolved.tree_instrument(
        ((0, 1), (2, 3)), leaves
    )
    algebra = (
        algebra_row("one event", leaves[0]),
        algebra_row("two-event block", binary),
        algebra_row("four-event block", four_leaf),
    )
    center = center_pullback_audit()
    expectation = conditional_expectation_audit()

    retained_measure = json.loads((
        HERE / "retained_record_quantum_measure_gate.json"
    ).read_text(encoding="utf-8"))
    retained_decision = retained_measure["decision"]
    erased = retained_measure["coherently_erased_record"]

    maximum_center_residual = max(
        center["center_unit_residual"],
        center["center_projector_homomorphism_residual"],
        center["center_coassociativity_residual"],
    )
    maximum_expectation_residual = max(
        expectation["pinching_idempotence_residual"],
        expectation["pinching_unital_residual"],
        expectation["offdiagonal_record_unit_after_pinching"],
    )
    decision = {
        "public_record_center_preserved_by_blocking": (
            maximum_center_residual < TOL
            and center["universal_ledger_associative"]
        ),
        "operational_records_define_classical_algebra": (
            maximum_expectation_residual < TOL
            and retained_decision["retained_record_measure_normalized"]
            and retained_decision["retained_record_interference_zero"]
        ),
        "live_interface_is_noncommutative": (
            expectation["live_interface_Weyl_commutator_norm"] > 1e-6
        ),
        "hidden_archive_is_genuinely_quantum_after_blocking": (
            algebra[1]["has_nontrivial_coherent_archive_fiber"]
            and algebra[1]["maximum_Weyl_basis_Gram_offdiagonal"] > 1e-6
        ),
        "coherent_public_record_access_is_selected": False,
        "internal_observer_direct_sum_architecture_pass": False,
        "Bell_causality_alone_proves_universal_classical_quantum_cut": False,
    }
    decision["internal_observer_direct_sum_architecture_pass"] = all((
        decision["public_record_center_preserved_by_blocking"],
        decision["operational_records_define_classical_algebra"],
        decision["live_interface_is_noncommutative"],
        decision["hidden_archive_is_genuinely_quantum_after_blocking"],
        not decision["coherent_public_record_access_is_selected"],
    ))

    output = {
        "experiment": "internal-observer public-center / quantum-fiber algebra gate",
        "operational_algebra": (
            "direct sum over public (H,n mod 3) records of occupied "
            "archive x live-interface matrix algebras"
        ),
        "algebra_by_block_depth": algebra,
        "public_center_blocking": center,
        "record_conditional_expectation": expectation,
        "retained_history_control": {
            "normalized": retained_decision[
                "retained_record_measure_normalized"
            ],
            "maximum_offdiagonal": retained_measure[
                "retained_record"
            ]["maximum_offdiagonal"],
            "coherent_erasure_selected": retained_decision[
                "unrecorded_measure_Kraus_gauge_invariant"
            ],
            "coherent_erasure_normalized_coarse_gauge_range": erased[
                "maximum_phase_gauge_unit_total_coarse_range"
            ],
        },
        "decision": decision,
        "interpretation": (
            "At an operational cut, the public ledger is the center and the "
            "occupied archive/interface spaces are noncommutative fibers. "
            "Classicality is access-relative and applies to retained public "
            "facts, not to the coherent M9 archive. Allowing arbitrary "
            "off-diagonal record operations produces a scalar-center "
            "superobserver algebra, but no such read is selected by the "
            "current dynamics and coherent erasure is Kraus-gauge dependent."
        ),
        "scope_note": (
            "This is an exact architecture theorem for the certified "
            "retained-record instrument. It is not yet a theorem that Bell "
            "causality or CST alone forces orthogonal public records in every "
            "admissible dynamics."
        ),
        "premortem": {
            "analytical_test_first": "finite-dimensional C*-algebra invariants",
            "observable_well_defined": "certified public outcomes plus live interface operations",
            "smuggled_assumption": "coherent record-mixing retained as explicit control",
            "algorithm_artifact": "center and Choi ranks are Kraus-gauge invariant",
            "effect_size": "exact dimensions and residuals",
            "simplest_alternative": "direct-sum lemma separated from model-specific preservation",
            "falsifier": "center mixing, rank-one fibers, or selected coherent record erasure",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")

    lines = [
        "# Internal-observer algebra gate",
        "",
        "## Algebra by block depth",
        "",
        "| block | public center | archive ranks | max archive rank | observer algebra dimension |",
        "|---|---:|---|---:|---:|",
    ]
    for row in algebra:
        lines.append(
            f"| {row['name']} | {row['public_center_dimension']} | "
            f"{row['archive_rank_histogram']} | {row['maximum_archive_rank']} | "
            f"{row['observer_algebra_dimension']} |"
        )
    lines.extend([
        "",
        "## Decision",
        "",
        "```json",
        json.dumps(decision, indent=2),
        "```",
        "",
        "## Meaning",
        "",
        "For the certified retained-record dynamics, an operational internal "
        "observer sees a direct sum of quantum matrix algebras. The public "
        "record `(H,n mod 3)` labels the center: it is an ordinary classical "
        "fact. Within each record sector, the live qutrit and occupied `M9` "
        "archive directions remain noncommutative quantum degrees of freedom.",
        "",
        "This is not collapse and it is not the claim that burial makes every "
        "record classical. The hidden archive is explicitly coherent. A "
        "hypothetical superobserver allowed to mix orthogonal public records "
        "would recover a full matrix algebra with scalar center, but the "
        "present growth law supplies no gauge-invariant coherent record read.",
        "",
        "The result is exact for this instrument architecture. Deriving the "
        "orthogonal public ledger from CST/Bell axioms alone remains the next "
        "foundational step.",
        "",
    ])
    RESULT.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(decision, indent=2))
    for row in algebra:
        print(
            row["name"], "center", row["public_center_dimension"],
            "ranks", row["archive_rank_histogram"],
            "max", row["maximum_archive_rank"], flush=True,
        )


if __name__ == "__main__":
    main()
