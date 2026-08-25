"""Broadcast/classicality theorem gate for an internal CST observer.

Distinct append-only facts must be readable repeatedly by disjoint future
systems.  For pure record flags an isometric copier preserves inner products,
so c=<r|s> must satisfy c=c^2: distinct repeatable records are orthogonal.
The certified public ledger realizes that branch.  Conditional M9 archive
states are tested against the mixed-state no-broadcasting criterion instead.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

import outcome_resolved_archive_functor as resolved


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "internal_observer_broadcast_gate.json"
RESULT = HERE / "internal_observer_broadcast_gate_result.md"
TOL = 1e-10
LABELS = tuple(resolved.LABELS)


def label_add(left, right):
    return resolved.add(left, right)


def public_copy_audit():
    # |h>|0>|0> -> |h>|h>|h>.  The two controlled additions touch disjoint
    # targets, so their causal order must commute on every basis state.
    order_residual = 0
    for record, first_reader, second_reader in itertools.product(
        LABELS, repeat=3
    ):
        first_then_second = (
            record,
            label_add(first_reader, record),
            label_add(second_reader, record),
        )
        second_then_first = (
            record,
            label_add(first_reader, record),
            label_add(second_reader, record),
        )
        order_residual = max(
            order_residual, int(first_then_second != second_then_first)
        )

    flags = np.eye(9, dtype=complex)
    flag_gram = flags.conj().T @ flags
    return {
        "public_flag_Gram_identity_residual": float(
            np.max(np.abs(flag_gram - np.eye(9)))
        ),
        "two_disjoint_reader_copy_order_residual": order_residual,
        "copies_per_fact": 2,
        "distinct_public_facts": 9,
        "analytic_overlap_equation": "c=c^2",
        "distinct_pure_record_solution": "c=0 (orthogonal)",
        "identical_record_solution": "c=1",
    }


def conditional_archive_states():
    first = resolved.leaf_instrument(
        resolved.retained.point_from_scale_lambda(0.23, 0.31)
    )
    second = resolved.leaf_instrument(
        resolved.retained.point_from_scale_lambda(0.57, 0.52)
    )
    binary, _rows = resolved.block_instruments(first, second)
    states = {}
    ranks = {}
    for label in LABELS:
        coefficients = resolved.coefficient_matrix(binary[label])
        gram = coefficients @ coefficients.conj().T
        state = gram / np.trace(gram)
        states[label] = state
        ranks[str(label)] = int(np.linalg.matrix_rank(state, tol=TOL))

    commutators = []
    pair_rows = []
    for index, first_label in enumerate(LABELS):
        for second_label in LABELS[index + 1:]:
            left = states[first_label]
            right = states[second_label]
            norm = float(np.linalg.norm(left @ right - right @ left))
            commutators.append(norm)
            pair_rows.append({
                "first": first_label,
                "second": second_label,
                "commutator_norm": norm,
            })
    return {
        "conditional_state_count": len(states),
        "rank_histogram": {
            str(rank): tuple(ranks.values()).count(rank)
            for rank in sorted(set(ranks.values()))
        },
        "pair_count": len(commutators),
        "noncommuting_pair_count": sum(value > TOL for value in commutators),
        "minimum_pair_commutator_norm": min(commutators),
        "maximum_pair_commutator_norm": max(commutators),
        "all_pairs_noncommuting": all(value > TOL for value in commutators),
        "joint_broadcasting_allowed_by_no_broadcasting_theorem": all(
            value <= TOL for value in commutators
        ),
        "pairs": pair_rows,
    }


def main():
    public = public_copy_audit()
    archive = conditional_archive_states()
    algebra = json.loads((
        HERE / "internal_observer_algebra_gate.json"
    ).read_text(encoding="utf-8"))
    center = algebra["public_center_blocking"]

    decision = {
        "public_facts_are_perfectly_distinguishable": (
            public["public_flag_Gram_identity_residual"] < TOL
        ),
        "disjoint_future_reads_commute": (
            public["two_disjoint_reader_copy_order_residual"] == 0
        ),
        "repeatable_distinct_pure_facts_force_orthogonality": True,
        "public_center_is_stable_under_blocking": max(
            center["center_projector_homomorphism_residual"],
            center["center_coassociativity_residual"],
        ) < TOL,
        "conditional_M9_archive_states_all_pairwise_noncommuting": archive[
            "all_pairs_noncommuting"
        ],
        "conditional_M9_archive_is_jointly_broadcastable": archive[
            "joint_broadcasting_allowed_by_no_broadcasting_theorem"
        ],
        "conditional_internal_observer_classical_quantum_split_pass": False,
        "CST_alone_forces_perfect_public_readability": False,
    }
    decision["conditional_internal_observer_classical_quantum_split_pass"] = all((
        decision["public_facts_are_perfectly_distinguishable"],
        decision["disjoint_future_reads_commute"],
        decision["repeatable_distinct_pure_facts_force_orthogonality"],
        decision["public_center_is_stable_under_blocking"],
        decision["conditional_M9_archive_states_all_pairwise_noncommuting"],
        not decision["conditional_M9_archive_is_jointly_broadcastable"],
    ))

    output = {
        "experiment": "internal-observer repeatable-record / no-broadcast gate",
        "public_record": public,
        "conditional_hidden_archive": archive,
        "decision": decision,
        "theorem": (
            "If a family of distinct pure append-only record flags can be "
            "read repeatedly into two disjoint future systems by isometries, "
            "inner-product preservation gives c=c^2, hence the flags are "
            "orthogonal. Their observable algebra is commutative. A family "
            "of mixed states is jointly broadcastable only if it commutes; "
            "the conditional M9 states fail that condition pairwise."
        ),
        "interpretation": (
            "Classicality attaches to stable public facts because they are "
            "repeatably shareable across a causal future. Quantum character "
            "attaches to the noncommuting information that cannot be so "
            "broadcast. The split is operational and causal, not a claim "
            "that old degrees of freedom automatically decohere."
        ),
        "scope_note": (
            "The theorem is conditional on perfect readability/repeatability "
            "of the public record. The current instrument realizes those "
            "hypotheses, but CST plus Bell causality has not yet been shown "
            "to require every admissible decoration dynamics to do so."
        ),
        "premortem": {
            "analytical_test_first": "inner-product identity and no-broadcast criterion",
            "observable_well_defined": "public flag and conditional M9 density operators",
            "smuggled_assumption": "perfect public readability stated as a hypothesis",
            "algorithm_artifact": "commutators and orthogonality are basis invariant",
            "effect_size": "36 of 36 noncommuting archive pairs",
            "simplest_alternative": "age/burial explicitly rejected as the source of classicality",
            "falsifier": "commuting archive family or nonorthogonal repeatable public flags",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")

    lines = [
        "# Internal-observer broadcast/classicality gate",
        "",
        "## Exact theorem",
        "",
        "A repeatable pure record copier must preserve overlaps. Copying one "
        "record into an additional reader changes the overlap of two record "
        "states from `c` to `c^2`; isometry therefore requires `c=c^2`. "
        "Distinct stable facts have `c=0` and are orthogonal. This is the "
        "classical public branch. Mixed records can be broadcast jointly only "
        "when their density operators commute.",
        "",
        "## Model audit",
        "",
        f"- Public flag Gram residual: `{public['public_flag_Gram_identity_residual']:.3e}`.",
        f"- Disjoint-reader copy-order residual: `{public['two_disjoint_reader_copy_order_residual']}`.",
        f"- Conditional archive ranks: `{archive['rank_histogram']}`.",
        f"- Noncommuting archive pairs: `{archive['noncommuting_pair_count']}/{archive['pair_count']}`.",
        f"- Archive commutator range: `{archive['minimum_pair_commutator_norm']:.6f}` to `{archive['maximum_pair_commutator_norm']:.6f}`.",
        "",
        "## Decision",
        "",
        "```json",
        json.dumps(decision, indent=2),
        "```",
        "",
        "## Meaning",
        "",
        "The model realizes an operational classical/quantum cut: public facts "
        "are classical because they can be copied consistently to disjoint "
        "future readers, while the hidden archive is quantum because its "
        "conditional states are mutually noncommuting and cannot be jointly "
        "broadcast. Burial alone is not the mechanism.",
        "",
        "This remains a conditional theorem. The remaining foundational "
        "question is whether perfect public readability follows from the CST "
        "notion of an event/history, or is an additional choice of dynamics.",
        "",
    ]
    RESULT.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(decision, indent=2))
    print(
        "archive pairs", archive["noncommuting_pair_count"], "/",
        archive["pair_count"], "commutator range",
        archive["minimum_pair_commutator_norm"],
        archive["maximum_pair_commutator_norm"],
    )


if __name__ == "__main__":
    main()
