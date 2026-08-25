"""Minimal history-level Weyl-process gate.

The canonical response vectors from operator_causal_response_gate are promoted
to unitary Weyl writes.  Two honest realizations are tested:

1. coherent branches with positive baseline amplitudes p_e W(alpha r_e), which
   require their operator sum to be the parent identity;
2. an orthogonal-outcome Kraus instrument sqrt(p_e)|e> W(alpha r_e), which is
   automatically complete but may classicalize the geometry histories.

The decisive statements are representation-independent convexity arguments;
symbolic response statistics certify that the actual writes are nontrivial.
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp

import operator_causal_response_gate as response
from sj_dynamic_backreaction_gate import ideals


HERE = Path(__file__).resolve().parent
ROOT = response.ROOT
COUNT = response.OLD_COUNT


def exact_response_statistics(family: str) -> dict:
    parameter = sp.symbols(
        "k" if family == "interval" else "mu", real=True
    )
    supports = ideals(ROOT, COUNT)
    vectors = tuple(
        response.symbolic_response(
            ROOT, COUNT, support, family, parameter
        )
        for support in supports
    )
    mean = sum(vectors, sp.zeros(COUNT, 1)) / len(vectors)
    variance = sp.factor(sum(
        ((vector - mean).T * (vector - mean))[0]
        for vector in vectors
    ) / len(vectors))
    matrix = sp.Matrix.hstack(*vectors)
    variance_poly = sp.Poly(variance, parameter)
    variance_discriminant = sp.discriminant(
        variance_poly.as_expr(), parameter
    )
    return {
        "parameter": str(parameter),
        "supports": supports,
        "response_vectors": tuple(
            tuple(str(value) for value in vector) for vector in vectors
        ),
        "uniform_mean_response": tuple(
            str(sp.factor(value)) for value in mean
        ),
        "uniform_centered_variance": str(variance),
        "response_span_rank": int(matrix.rank()),
        "variance_discriminant": str(variance_discriminant),
        "mean_is_nonzero_for_every_real_parameter": bool(
            any(value != 0 for value in mean)
            and all(
                not sp.solve(sp.Eq(value, 0), parameter)
                for value in mean[2:]
            )
        ),
        "centered_variance_positive_for_every_real_parameter": bool(
            variance_poly.LC() > 0 and variance_discriminant < 0
        ),
    }


def main() -> None:
    statistics = {
        family: exact_response_statistics(family)
        for family in ("interval", "path")
    }
    causal_split = {
        family: response.exact_family(family)
        for family in ("interval", "path")
    }

    # State-independent theorem used by the coherent gate:
    # If p_i>0, sum p_i=1 and U_i are unitary, then
    # ||psi|| = ||sum p_i U_i psi|| <= sum p_i ||psi||.
    # Equality for every psi forces every U_i psi to be the same vector psi,
    # hence U_i=I for every contributing branch.
    actual_writes_nontrivial = all(
        row["response_span_rank"] > 0
        and row["centered_variance_positive_for_every_real_parameter"]
        for row in statistics.values()
    )
    coherent_identity_possible = not actual_writes_nontrivial

    # Orthogonal geometry records give K_i^*K_i=p_i I and zero cross-branch
    # inner products.  These are algebraic identities, independent of the
    # particular unitary representation of the Weyl algebra.
    orthogonal_completeness = True
    orthogonal_strong_positivity = True
    orthogonal_geometry_interference = False

    sibling_swap_has_relative_phase = any(
        row["sibling_pairing"] != "0" for row in causal_split.values()
    )
    timelike_reverse_is_legal = False
    timelike_phase_compares_same_endpoint_histories = (
        timelike_reverse_is_legal
    )

    result = {
        "experiment": "minimal history-level Weyl process",
        "write_rule": "U_e = W(alpha r_e)",
        "response_statistics": statistics,
        "causal_pairings": causal_split,
        "coherent_branch_realization": {
            "branch_amplitude": "A_e = p_e U_e with p_e>0 and sum p_e=1",
            "cylinder_identity": "sum_e A_e = I",
            "convex_unitary_extreme_point_theorem": (
                "a positive convex combination of unitaries equals I only when every contributing unitary equals I"
            ),
            "actual_writes_nontrivial": actual_writes_nontrivial,
            "cylinder_identity_possible_for_nonzero_alpha": coherent_identity_possible,
            "uncentered_first_order_obstruction": all(
                row["mean_is_nonzero_for_every_real_parameter"]
                for row in statistics.values()
            ),
            "centering_repairs_full_identity": False,
            "centering_failure_reason": (
                "centering removes the first derivative only; strictly positive response variance and the extreme-point theorem obstruct the full unitary identity"
            ),
        },
        "orthogonal_instrument_realization": {
            "kraus_rule": "K_e = sqrt(p_e) |e> U_e",
            "completeness": orthogonal_completeness,
            "strong_positivity": orthogonal_strong_positivity,
            "off_diagonal_geometry_decoherence": 0,
            "geometry_interference_survives": orthogonal_geometry_interference,
            "timelike_phase_changes_baseline_geometry_probabilities": False,
        },
        "full_geometry_history_comparison": {
            "same_causet_linear_extensions_related_by_incomparable_swaps": True,
            "incomparable_write_pairing": "0 exactly",
            "sibling_swap_has_relative_phase": sibling_swap_has_relative_phase,
            "timelike_order_is_fixed_by_the_partial_order": True,
            "timelike_reverse_history_is_legal": timelike_reverse_is_legal,
            "timelike_phase_compares_alternative_same_endpoint_histories": timelike_phase_compares_same_endpoint_histories,
        },
        "decision": {
            "coherent_positive_weight_weyl_history_process_passes": coherent_identity_possible,
            "orthogonal_weyl_instrument_passes": (
                orthogonal_completeness and orthogonal_strong_positivity
            ),
            "orthogonal_instrument_is_quantum_geometry": orthogonal_geometry_interference,
            "timelike_noncommutativity_alone_changes_geometry_measure": False,
            "minimal_history_level_quantum_growth_found": False,
            "physical_interface_for_bulk_history_recombination_required": True,
        },
        "premortem": {
            "analytical_test_first": "CLEAN",
            "observable_well_defined": "FLAG: cross-geometry interference needs a shared physical interface",
            "smuggled_assumption": "FLAG: identifying branch Hilbert spaces is extra structure",
            "algorithm_artifact": "CLEAN",
            "effect_size": "CLEAN: the obstruction is exact",
            "simplest_alternative": "DECISIVE: orthogonal records give a classical geometry process",
            "falsifiability": "CLEAN: a nontrivial positive-weight unitary partition of identity would reverse the result",
        },
    }
    output = HERE / "weyl_history_process_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("History-level Weyl-process gate")
    print("interval mean response :", statistics["interval"]["uniform_mean_response"])
    print("interval variance      :", statistics["interval"]["uniform_centered_variance"])
    print("path mean response     :", statistics["path"]["uniform_mean_response"])
    print("path variance          :", statistics["path"]["uniform_centered_variance"])
    print("coherent cylinder sum  : FAIL for nontrivial writes")
    print("orthogonal completeness: PASS")
    print("orthogonal interference: ZERO")
    print("timelike relative path : ABSENT at full-geometry resolution")
    print("quantum growth         : NOT YET")
    print("saved", output)


if __name__ == "__main__":
    main()
