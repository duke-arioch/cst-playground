"""Global event-completeness gate for raw decorated CST birth amplitudes."""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(value) for value in item)
                 for item in joint.ELEMENTS)
TOL = 1.0e-10


def max_abs(value):
    value = np.asarray(value)
    return float(np.max(np.abs(value))) if value.size else 0.0


def events(state):
    mask, charges = state
    n = len(charges)
    for ideal, maxima in growth.ideals_and_maxelts(mask, n):
        for decorations in itertools.product(
                range(GROUP.order), repeat=len(maxima)):
            yield ideal, maxima, decorations, growth.event_weight(
                GROUP, charges, maxima, decorations
            )


def event_strength(state):
    return float(sum(abs(weight) ** 2
                     for _ideal, _maxima, _decorations, weight in events(state)))


def child_state(state, ideal, maxima, decorations):
    mask, charges = state
    n = len(charges)
    raw_mask = growth.child_mask(mask, n, ideal)
    canonical_mask, permutation, automorphisms = growth.canon_poset(
        raw_mask, n + 1
    )
    raw = list(charges) + [0]
    newborn = 0
    for parent, decoration in zip(maxima, decorations):
        raw[parent] = int(GROUP.add[raw[parent], decoration])
        newborn = int(GROUP.add[newborn, decoration])
    raw[n] = newborn
    canonical_charges = growth.canonical_charge(
        raw, permutation, automorphisms, GROUP.order
    )
    return canonical_mask, canonical_charges


def chain_global_operator(chain_mask):
    parents = [
        (chain_mask, (charge, charge)) for charge in range(GROUP.order)
    ]
    event_labels = sorted({
        (ideal, tuple(decorations))
        for state in parents
        for ideal, _maxima, decorations, _weight in events(state)
    })
    child_lookup = {}
    raw_rows = []
    for parent_index, state in enumerate(parents):
        for ideal, maxima, decorations, weight in events(state):
            child = child_state(state, ideal, maxima, decorations)
            key = (ideal, tuple(decorations))
            raw_rows.append((key, parent_index, child, weight))
            child_lookup.setdefault(child, len(child_lookup))

    operators = {
        label: np.zeros((len(child_lookup), len(parents)), dtype=complex)
        for label in event_labels
    }
    for label, parent_index, child, weight in raw_rows:
        operators[label][child_lookup[child], parent_index] += weight
    completeness = sum(
        operator.conj().T @ operator for operator in operators.values()
    )
    return parents, operators, completeness


def stage_strength_rows(states):
    values = [event_strength(state) for state in states]
    by_geometry = {}
    for state, value in zip(states, values):
        by_geometry.setdefault(str(state[0]), []).append(value)
    return {
        "state_count": len(states),
        "minimum": min(values),
        "maximum": max(values),
        "range": max(values) - min(values),
        "distinct_rounded": sorted({round(value, 12) for value in values}),
        "by_geometry": {
            geometry: {
                "count": len(rows),
                "minimum": min(rows),
                "maximum": max(rows),
                "range": max(rows) - min(rows),
            }
            for geometry, rows in by_geometry.items()
        },
    }


def main():
    raw_chain = growth.child_mask(0, 1, 1)
    chain_mask, _permutation, _automorphisms = growth.canon_poset(
        raw_chain, 2
    )
    parents, operators, completeness = chain_global_operator(chain_mask)
    diagonal = np.diag(completeness).real
    offdiagonal = completeness - np.diag(np.diag(completeness))
    best_scalar = float(np.trace(completeness).real / len(parents))
    scalar_residual = max_abs(completeness - best_scalar * np.eye(len(parents)))
    direct_strengths = np.asarray([event_strength(state) for state in parents])

    generated, _transfers, _counts = growth.build_growth(GROUP, 3)
    stage_rows = {
        str(stage): stage_strength_rows(generated[stage])
        for stage in (1, 2, 3)
    }

    # Analytic fixed-geometry obstruction.  On the chain there is one empty
    # support and two one-parent supports.  Charge-independent nonnegative CSG
    # coefficients give a0+(a1+a2)Z(q); constancy with active linked births
    # requires Z(0)=Z(q!=0), which is false.
    one_link_strengths = []
    for charge in range(GROUP.order):
        one_link_strengths.append(float(sum(
            abs(growth.event_weight(
                GROUP, (charge,), (0,), (decoration,)
            )) ** 2
            for decoration in range(GROUP.order)
        )))
    neutral_link = one_link_strengths[0]
    nonneutral_link = one_link_strengths[1]
    csg_obstruction = abs(neutral_link - nonneutral_link)

    # Global state-normalization square for the V causet: after the first
    # child, the intermediate parent is a chain carrying (phi,phi).  Normalize
    # by the sum over every legal next birth, rather than by the selected mark
    # family alone.
    initial_state = (0, (0,))
    initial_strength = event_strength(initial_state)
    raw_path_residual = 0.0
    normalized_amplitude_residual = 0.0
    normalized_probability_residual = 0.0
    witness = None
    for first in range(GROUP.order):
        first_weight = growth.event_weight(GROUP, (0,), (0,), (first,))
        first_chain = (chain_mask, (first, first))
        first_chain_strength = event_strength(first_chain)
        for second in range(GROUP.order):
            second_weight = growth.event_weight(
                GROUP, (first, first), (0,), (second,)
            )
            reverse_first = growth.event_weight(
                GROUP, (0,), (0,), (second,)
            )
            reverse_chain = (chain_mask, (second, second))
            reverse_chain_strength = event_strength(reverse_chain)
            reverse_second = growth.event_weight(
                GROUP, (second, second), (0,), (first,)
            )
            raw_left = first_weight * second_weight
            raw_right = reverse_first * reverse_second
            raw_path_residual = max(
                raw_path_residual, abs(raw_left - raw_right)
            )
            left = raw_left / np.sqrt(
                initial_strength * first_chain_strength
            )
            right = raw_right / np.sqrt(
                initial_strength * reverse_chain_strength
            )
            amplitude_defect = abs(left - right)
            probability_defect = abs(abs(left) ** 2 - abs(right) ** 2)
            if amplitude_defect > normalized_amplitude_residual:
                normalized_amplitude_residual = amplitude_defect
                witness = {
                    "first_mark": list(ELEMENTS[first]),
                    "second_mark": list(ELEMENTS[second]),
                    "left_amplitude": [float(left.real), float(left.imag)],
                    "right_amplitude": [float(right.real), float(right.imag)],
                    "left_probability": float(abs(left) ** 2),
                    "right_probability": float(abs(right) ** 2),
                    "left_intermediate_total": first_chain_strength,
                    "right_intermediate_total": reverse_chain_strength,
                }
            normalized_probability_residual = max(
                normalized_probability_residual, probability_defect
            )

    scalar_complete = scalar_residual < TOL
    decision = {
        "global_chain_completeness_operator_diagonal": bool(
            max_abs(offdiagonal) < TOL
        ),
        "global_chain_completeness_is_scalar": bool(scalar_complete),
        "stage_only_normalization_exists_through_stage3": bool(all(
            row["range"] < TOL for row in stage_rows.values()
        )),
        "positive_charge_independent_CSG_weights_can_repair_chain": False,
        "raw_V_square": bool(raw_path_residual < TOL),
        "globally_normalized_V_square": bool(
            normalized_amplitude_residual < TOL
        ),
        "external_no_event_completion_avoided": True,
        "global_event_completeness_gate": False,
    }
    result = {
        "experiment": "global decorated-CST event completeness",
        "chain_completeness_operator": {
            "parent_dimension": len(parents),
            "event_Kraus_count": len(operators),
            "child_dimension": next(iter(operators.values())).shape[0],
            "offdiagonal_residual": max_abs(offdiagonal),
            "diagonal_vs_direct_strength_residual": max_abs(
                diagonal - direct_strengths
            ),
            "diagonal": diagonal.tolist(),
            "best_scalar": best_scalar,
            "best_scalar_residual": scalar_residual,
        },
        "reachable_stage_strengths": stage_rows,
        "positive_CSG_weight_obstruction": {
            "one_link_Z_neutral": neutral_link,
            "one_link_Z_nonneutral": nonneutral_link,
            "difference": csg_obstruction,
            "chain_formula": "a_empty+(a_left+a_full) Z(q)",
            "constant_with_active_linked_births": False,
            "reason": (
                "nonnegative a_left+a_full can vanish only when both marked "
                "linked birth families are suppressed"
            ),
        },
        "globally_normalized_shared_parent_square": {
            "initial_total_strength": initial_strength,
            "raw_amplitude_residual": raw_path_residual,
            "normalized_amplitude_residual": normalized_amplitude_residual,
            "normalized_probability_residual": normalized_probability_residual,
            "worst_witness": witness,
        },
        "decision": decision,
        "premortem": {
            "analytical_test_first": (
                "the fixed chain formula proves positive geometry-only weights "
                "cannot remove charge dependence"
            ),
            "observable": (
                "sum K_e^dagger K_e over every legal raw birth record"
            ),
            "new_assumption": (
                "no rejection/no-event Kraus or external clock is inserted"
            ),
            "algorithm": "exact reachable-state enumeration",
            "effect_size": "operator and V-square residuals reported",
            "alternative_explanation": (
                "raw V-square control isolates normalization, not amplitudes"
            ),
            "falsifier": (
                "non-scalar completeness inside one geometry rejects a "
                "stage-only Markov normalization"
            ),
        },
        "interpretation": (
            "Summing all legal births removes neither charge dependence nor "
            "the path defect.  The raw amplitudes remain covariant, but their "
            "squared norm is not a CSG-style stage scalar.  Operator-valued "
            "normalization reproduces the same intermediate-state defect; a "
            "no-event completion would add new clock dynamics."
        ),
    }
    output = HERE / "global_event_completeness_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("chain completeness offdiag/scalar", max_abs(offdiagonal),
          scalar_residual)
    print("chain diagonal", diagonal)
    print("stage ranges", {key: row["range"] for key, row in stage_rows.items()})
    print("one-link neutral/nonneutral", neutral_link, nonneutral_link)
    print("raw/global V square", raw_path_residual,
          normalized_amplitude_residual, normalized_probability_residual)
    print(json.dumps(decision, indent=2))
    print("saved", output)


if __name__ == "__main__":
    main()
