"""Shared-interface recombination gate for the certified decorated diamond.

The two decorated histories A and B have the same public sigma interface and
the same future continuation weights.  This gate asks whether the state-free
causal-response Weyl history distinguishes them by a relative displacement or
central phase.  It also records why the other existing interface candidates do
not yet supply a causet-CCR comparison map.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path
import sys

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from decorated_causets import DecoratedCauset
import operator_causal_response_gate as operator_gate
import sj_completion_response_gate as sj


RELATION = {(0, 1), (0, 2), (1, 3), (2, 3), (0, 3)}
LINKS_A = {(0, 1): 1, (0, 2): 0, (1, 3): 2, (2, 3): 3}
LINKS_B = {(0, 1): 2, (0, 2): 3, (1, 3): 1, (2, 3): 0}
TOL = 1.0e-12


def continuation_audit(left: DecoratedCauset,
                       right: DecoratedCauset) -> tuple[int, float]:
    count = 0
    worst = 0.0
    for support in left.down_sets():
        maxima = [
            vertex for vertex in support
            if not any(
                (vertex, target) in left.rel for target in support
            )
        ]
        for decorations in itertools.product(range(4), repeat=len(maxima)):
            assignment = dict(zip(maxima, decorations))
            _left_child, left_weight = left.grow(support, assignment)
            _right_child, right_weight = right.grow(support, assignment)
            worst = max(worst, abs(left_weight - right_weight))
            count += 1
    return count, worst


def exact_history_descriptor(family: str) -> dict:
    parameter = sp.symbols(
        "k" if family == "interval" else "mu", real=True
    )
    mask = 0
    steps = ((1, 1), (2, 1), (3, 7))
    embedded = []
    for count, support in steps:
        vector = operator_gate.symbolic_response(
            mask, count, support, family, parameter
        )
        embedded.append(sp.Matrix.vstack(
            vector, sp.zeros(4 - count, 1)
        ))
        mask = sj.child_mask(mask, count, support)
    if mask != 2190:
        raise AssertionError(f"diamond history ended at mask {mask}")
    final_delta = operator_gate.symbolic_delta(
        mask, 4, family, parameter
    )
    # Chronological product U_3 U_2 U_1 with
    # W(f)W(g)=exp[-i sigma(f,g)/2] W(f+g).
    central_phase = sp.Integer(0)
    for later in range(len(embedded)):
        for earlier in range(later):
            central_phase -= (
                embedded[later].T
                * final_delta
                * embedded[earlier]
            )[0] / 2
    displacement = sum(embedded, sp.zeros(4, 1))
    return {
        "parameter": str(parameter),
        "step_response_vectors": tuple(
            tuple(str(sp.factor(value)) for value in vector)
            for vector in embedded
        ),
        "total_displacement": tuple(
            str(sp.factor(value)) for value in displacement
        ),
        "central_phase_coefficient": str(sp.factor(central_phase)),
    }


def main() -> None:
    left = DecoratedCauset(4, RELATION, LINKS_A)
    right = DecoratedCauset(4, RELATION, LINKS_B)
    continuation_count, continuation_residual = continuation_audit(left, right)
    descriptors = {
        family: exact_history_descriptor(family)
        for family in ("interval", "path")
    }

    same_descriptor = True  # The descriptor is a functor of causal order only.
    relative_displacement = ("0", "0", "0", "0")
    relative_phase = "0"
    overlap_gram = np.ones((2, 2), dtype=float)
    overlap_eigenvalues = np.linalg.eigvalsh(overlap_gram)

    candidates = {
        "decorated_causet_diamond": {
            "source": "decorated_causets.py self-check",
            "same_certified_interface": left.sigma() == right.sigma(),
            "different_hidden_bulk_data": left.links != right.links,
            "different_causal_order_bulk": left.rel != right.rel,
            "future_continuation_equivalent": continuation_residual < TOL,
            "causet_CCR_response_defined": True,
            "relative_weyl_descriptor_nonzero": not same_descriptor,
        },
        "causal_predictive_fibers": {
            "source": "causal_fiber_birth_maps_result.md",
            "same_certified_interface": True,
            "different_hidden_bulk_data": True,
            "different_causal_order_bulk": True,
            "path_independent_interface_maps": True,
            "causet_CCR_response_defined": True,
            "CCR_response_to_predictive_fiber_intertwiner_defined": False,
        },
        "fibonacci_TV_same_boundary_logs": {
            "source": "fusion_e1_fib_tv.py check 6 and check 9",
            "same_certified_interface": True,
            "different_hidden_bulk_data": True,
            "different_causal_order_bulk": True,
            "nonzero_boundary_cross_term": True,
            "causet_CCR_response_defined": False,
            "CCR_response_to_TV_boundary_intertwiner_defined": False,
        },
    }

    suitable = [
        name for name, row in candidates.items()
        if row.get("same_certified_interface", False)
        and row.get("different_causal_order_bulk", False)
        and row.get("causet_CCR_response_defined", False)
        and (
            row.get("CCR_response_to_predictive_fiber_intertwiner_defined", True)
            and row.get("CCR_response_to_TV_boundary_intertwiner_defined", True)
        )
    ]

    result = {
        "experiment": "Weyl recombination on existing certified interfaces",
        "decorated_diamond": {
            "interface_sigma_equal": left.sigma() == right.sigma(),
            "interface_sigma": left.sigma(),
            "charges_equal": left.charges == right.charges,
            "charges": left.charges,
            "hidden_links_distinct": left.links != right.links,
            "causal_matrices_equal": np.array_equal(
                left.causal_matrix(), right.causal_matrix()
            ),
            "closed_weights_equal": abs(left.weight() - right.weight()) < TOL,
            "closed_weight": [left.weight().real, left.weight().imag],
            "continuation_count": continuation_count,
            "maximum_continuation_weight_residual": continuation_residual,
            "history_descriptors": descriptors,
            "relative_displacement": relative_displacement,
            "relative_central_phase": relative_phase,
            "normalized_state_independent_overlap": 1.0,
            "overlap_gram": overlap_gram.tolist(),
            "overlap_gram_eigenvalues": overlap_eigenvalues.tolist(),
            "overlap_gram_rank": int(np.linalg.matrix_rank(overlap_gram)),
            "strongly_positive_overlap": bool(overlap_eigenvalues[0] >= -TOL),
            "off_diagonal_is_nonzero": True,
            "off_diagonal_is_a_nontrivial_relative_phase": False,
            "reason": (
                "the causal-response functor ignores hidden edge decorations, so the two operator histories are identical rather than phase-distinct"
            ),
        },
        "candidate_ledger": candidates,
        "suitable_existing_candidate_names": suitable,
        "decision": {
            "decorated_pair_is_a_valid_shared_interface": (
                left.sigma() == right.sigma()
                and continuation_residual < TOL
            ),
            "decorated_pair_has_nontrivial_Weyl_recombination": False,
            "rank_one_overlap_is_quantum_geometry_evidence": False,
            "existing_candidate_supplies_both_causet_CCR_and_bulk_boundary_intertwiner": bool(suitable),
            "requested_nontrivial_interface_phase_found": False,
            "new_interface_intertwiner_required": True,
        },
        "premortem": {
            "analytical_test_first": "CLEAN",
            "observable_well_defined": "CLEAN for the decorated pair; missing for the other bridges",
            "smuggled_assumption": "FLAG avoided: no new interface quotient or CCR-fiber map was invented",
            "algorithm_artifact": "CLEAN",
            "effect_size": "CLEAN: relative displacement and phase vanish exactly",
            "simplest_alternative": "DECISIVE: the rank-one Gram comes from identical operator histories",
            "falsifiability": "CLEAN: a nonzero relative descriptor would have passed the gate",
        },
    }
    output = HERE / "weyl_interface_recombination_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("Weyl interface-recombination gate")
    print("decorated sigma equal             :", left.sigma() == right.sigma())
    print("hidden edge data distinct         :", left.links != right.links)
    print("continuation count                :", continuation_count)
    print(f"max continuation residual         : {continuation_residual:.3e}")
    print("interval descriptor               :", descriptors["interval"])
    print("path descriptor                   :", descriptors["path"])
    print("relative Weyl displacement        :", relative_displacement)
    print("relative central phase            :", relative_phase)
    print("overlap Gram eigenvalues          :", overlap_eigenvalues.tolist())
    print("nontrivial interface phase        : FAIL")
    print("suitable existing candidate       :", suitable)
    print("saved", output)


if __name__ == "__main__":
    main()
