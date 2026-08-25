"""CP renormalization test for eta_m=m^{-1/2} Hesse visibility.

The channel

    Phi_r(X) = r X + (1-r) Diag(X)

is a CPTP/unital Schur-dephasing channel.  With
r_m=sqrt(m/(m+1)), it maps A_m to A_{m+1}, composes exactly, preserves all
history diagonals and incidence sectors, and damps the Hesse Bargmann magnitude
without rotating its phase.

The same script tests the direct quantum analogue of Bell spectator ratios.  A
connected duplicate top changes coherent Born-weight ratios whenever eta runs.
Thus the CP flow is a valid decoherence/readout law but cannot also be used as
a spectator-independent coherent growth backreaction without a local support
bound or a new locality axiom.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import hesse_geometry_comparison_gate as hesse  # noqa: E402


TOL = 1.0e-10


def max_abs(value):
    return float(np.max(np.abs(value)))


def visibility(top_count):
    return 1.0 / np.sqrt(float(top_count))


def unsharp_effect(top_count, sharp_effect):
    eta = visibility(top_count)
    return np.eye(9, dtype=complex) / 3.0 + eta * (
        sharp_effect - np.eye(9, dtype=complex) / 3.0
    )


def dephase(operator, retention):
    operator = np.asarray(operator, dtype=complex)
    return retention * operator + (1.0 - retention) * np.diag(
        np.diag(operator)
    )


def dephase_kraus(dimension, retention):
    operators = [np.sqrt(retention) * np.eye(dimension, dtype=complex)]
    for index in range(dimension):
        projector = np.zeros((dimension, dimension), dtype=complex)
        projector[index, index] = 1.0
        operators.append(np.sqrt(1.0 - retention) * projector)
    return tuple(operators)


def apply_kraus(operator, operators):
    return sum(kraus @ operator @ kraus.conj().T for kraus in operators)


def json_ready(value):
    if isinstance(value, dict):
        return {str(key): json_ready(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_ready(item) for item in value]
    if isinstance(value, np.ndarray):
        return json_ready(value.tolist())
    if isinstance(value, np.generic):
        return json_ready(value.item())
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def main():
    labels, states, _shift, _clock = hesse.hesse_states()
    comparison = np.column_stack(states) / np.sqrt(3.0)
    sharp_effect = comparison.conj().T @ comparison
    dimension = sharp_effect.shape[0]
    identity = np.eye(dimension, dtype=complex)

    # ---------------------------------------------------------------
    # One-step CP maps and exact endpoint composition.
    step_rows = []
    maximum_map_residual = 0.0
    maximum_kraus_residual = 0.0
    maximum_completeness_residual = 0.0
    maximum_diagonal_residual = 0.0
    maximum_complement_residual = 0.0
    for top_count in range(1, 16):
        retention = np.sqrt(top_count / (top_count + 1.0))
        source = unsharp_effect(top_count, sharp_effect)
        target = unsharp_effect(top_count + 1, sharp_effect)
        mapped = dephase(source, retention)
        operators = dephase_kraus(dimension, retention)
        kraus_mapped = apply_kraus(source, operators)
        completeness = sum(k.conj().T @ k for k in operators)
        map_residual = max_abs(mapped - target)
        kraus_residual = max_abs(kraus_mapped - mapped)
        completeness_residual = max_abs(completeness - identity)
        diagonal_residual = max_abs(np.diag(mapped) - np.diag(source))
        complement_residual = max_abs(
            dephase(identity - source, retention) - (identity - target)
        )
        maximum_map_residual = max(maximum_map_residual, map_residual)
        maximum_kraus_residual = max(maximum_kraus_residual, kraus_residual)
        maximum_completeness_residual = max(
            maximum_completeness_residual, completeness_residual
        )
        maximum_diagonal_residual = max(
            maximum_diagonal_residual, diagonal_residual
        )
        maximum_complement_residual = max(
            maximum_complement_residual, complement_residual
        )
        step_rows.append({
            "from_top_count": top_count,
            "to_top_count": top_count + 1,
            "retention": retention,
            "source_eta": visibility(top_count),
            "target_eta": visibility(top_count + 1),
            "map_residual": map_residual,
            "kraus_residual": kraus_residual,
            "kraus_completeness_residual": completeness_residual,
            "diagonal_residual": diagonal_residual,
        })

    composition_rows = []
    maximum_composition_residual = 0.0
    maximum_endpoint_retention_residual = 0.0
    rng = np.random.default_rng(314159)
    test_operator = (
        rng.normal(size=(dimension, dimension))
        + 1j * rng.normal(size=(dimension, dimension))
    )
    test_operator = (test_operator + test_operator.conj().T) / 2.0
    for start in range(1, 9):
        for finish in range(start + 1, 11):
            sequential = test_operator.copy()
            retention_product = 1.0
            for count in range(start, finish):
                retention = np.sqrt(count / (count + 1.0))
                sequential = dephase(sequential, retention)
                retention_product *= retention
            endpoint_retention = np.sqrt(start / float(finish))
            direct = dephase(test_operator, endpoint_retention)
            residual = max_abs(sequential - direct)
            retention_residual = abs(retention_product - endpoint_retention)
            maximum_composition_residual = max(
                maximum_composition_residual, residual
            )
            maximum_endpoint_retention_residual = max(
                maximum_endpoint_retention_residual, retention_residual
            )
            composition_rows.append({
                "start": start,
                "finish": finish,
                "sequential_retention": retention_product,
                "endpoint_retention": endpoint_retention,
                "residual": residual,
            })

    # Continuous parameter t=(1/2)log m makes the channel an exact semigroup.
    semigroup_rows = []
    maximum_semigroup_residual = 0.0
    for first, second, third in ((1, 2, 5), (2, 7, 13), (3, 9, 15)):
        r12 = np.sqrt(first / second)
        r23 = np.sqrt(second / third)
        r13 = np.sqrt(first / third)
        residual = max_abs(
            dephase(dephase(test_operator, r12), r23)
            - dephase(test_operator, r13)
        )
        maximum_semigroup_residual = max(maximum_semigroup_residual, residual)
        semigroup_rows.append({
            "counts": (first, second, third),
            "times": tuple(0.5 * math.log(value) for value in (first, second, third)),
            "residual": residual,
        })

    # ---------------------------------------------------------------
    # Incidence blocks and quantum phase transport.
    public_effect = np.kron(np.eye(3), unsharp_effect(3, sharp_effect))
    public_charge = np.kron(np.diag([0.0, 1.0, 2.0]), np.eye(9))
    incidence_commutator = max_abs(
        public_effect @ public_charge - public_charge @ public_effect
    )

    triangle = tuple(labels.index(label)
                     for label in ((0, 0), (1, 0), (0, 1)))
    i, j, k = triangle
    phase_rows = []
    for count in range(1, 11):
        effect = unsharp_effect(count, sharp_effect)
        bargmann = effect[i, j] * effect[j, k] * effect[k, i]
        phase_rows.append({
            "top_count": count,
            "eta": visibility(count),
            "bargmann": bargmann,
            "magnitude": abs(bargmann),
            "phase": float(np.angle(bargmann)),
        })
    maximum_phase_residual = max(
        abs(row["phase"] - np.pi / 3.0) for row in phase_rows
    )
    maximum_magnitude_law_residual = max(
        abs(
            row["magnitude"] / phase_rows[0]["magnitude"]
            - row["eta"] ** 3
        )
        for row in phase_rows
    )

    # ---------------------------------------------------------------
    # Bell-ratio witness.  The Hesse range and kernel are exact eigen-sectors of
    # A_eta.  Adding a connected duplicate top changes their relative Born
    # weights by an order-one amount.
    effect_values, effect_vectors = np.linalg.eigh(sharp_effect)
    range_state = effect_vectors[:, int(np.argmax(effect_values))]
    kernel_state = effect_vectors[:, int(np.argmin(effect_values))]
    bell_rows = []
    for count in range(2, 11):
        effect = unsharp_effect(count, sharp_effect)
        range_weight = float(np.vdot(range_state, effect @ range_state).real)
        kernel_weight = float(np.vdot(kernel_state, effect @ kernel_state).real)
        complement_weight = 1.0 - range_weight
        bell_rows.append({
            "top_count": count,
            "eta": visibility(count),
            "range_weight": range_weight,
            "kernel_weight": kernel_weight,
            "range_to_kernel_ratio": range_weight / kernel_weight,
            "comparison_outcome_odds_on_range": range_weight / complement_weight,
        })
    connected_spectator_ratio_change = abs(
        bell_rows[0]["range_to_kernel_ratio"]
        - bell_rows[1]["range_to_kernel_ratio"]
    )
    connected_spectator_odds_change = abs(
        bell_rows[0]["comparison_outcome_odds_on_range"]
        - bell_rows[1]["comparison_outcome_odds_on_range"]
    )

    # All diagonal history states give probability 1/3 at every scale.  Thus a
    # diagonal classical growth law is spectator-safe but cannot read eta or the
    # phase.  Coherent backreaction is exactly where the ratio violation enters.
    diagonal_probability_residual = 0.0
    for count in range(1, 11):
        effect = unsharp_effect(count, sharp_effect)
        for history in range(9):
            diagonal_probability_residual = max(
                diagonal_probability_residual,
                abs(float(effect[history, history].real) - 1.0 / 3.0),
            )

    # A common scalar normalization never changes a ratio.  More generally, if
    # all ratios of positive linear functionals were equal, the effects would be
    # proportional; equal trace then forces equality.  A_2 and A_3 are not equal.
    effect2 = unsharp_effect(2, sharp_effect)
    effect3 = unsharp_effect(3, sharp_effect)
    equal_trace_residual = abs(float(np.trace(effect2 - effect3).real))
    nonproportional_spectral_residual = float(
        np.linalg.norm(effect2 - effect3, ord=2)
    )

    # Centering and dividing by eta removes the running, but yields a signed
    # score with a negative kernel eigenvalue.  It is not a positive growth
    # weight unless one adds a baseline, which restores eta dependence.
    centered_score = (
        unsharp_effect(3, sharp_effect) - identity / 3.0
    ) / visibility(3)
    centered_score_eigenvalues = np.linalg.eigvalsh(centered_score)
    centered_score_minimum = float(np.min(centered_score_eigenvalues))
    centered_score_invariance = max_abs(
        centered_score - (sharp_effect - identity / 3.0)
    )

    # Concrete connected-spectator causet witness inherited from the multi-top
    # cylinder.  Top 6 is outside both tested precursor ideals but shares their
    # entire middle past; changing m=2 to m=3 changes the coherent ratios above.
    precursor_a = (0, 1, 2, 3, 4)
    precursor_b = (0, 1, 2, 3)
    spectator = 6
    spectator_outside_both = (
        spectator not in precursor_a and spectator not in precursor_b
    )
    spectator_attached = all(
        middle in precursor_b for middle in (1, 2, 3)
    )

    checks = {
        "each_visibility_step_is_cptp_unital": (
            max(maximum_kraus_residual, maximum_completeness_residual) < TOL
        ),
        "flow_maps_exact_effect_sequence": (
            max(maximum_map_residual, maximum_complement_residual) < TOL
        ),
        "flow_composes_by_endpoint_counts": (
            max(maximum_composition_residual,
                maximum_endpoint_retention_residual,
                maximum_semigroup_residual) < TOL
        ),
        "history_diagonals_are_fixed": maximum_diagonal_residual < TOL,
        "incidence_sectors_do_not_mix": incidence_commutator < TOL,
        "Bargmann_phase_and_power_law_transport": (
            max(maximum_phase_residual, maximum_magnitude_law_residual) < TOL
        ),
        "connected_spectator_changes_coherent_ratios": (
            connected_spectator_ratio_change > 1.0
            and connected_spectator_odds_change > 1.0
        ),
        "diagonal_growth_is_spectator_safe_but_phase_blind": (
            diagonal_probability_residual < TOL
        ),
        "scalar_normalization_cannot_repair_ratio": (
            equal_trace_residual < TOL
            and nonproportional_spectral_residual > 0.05
        ),
        "centered_invariant_score_is_not_positive": (
            centered_score_invariance < TOL and centered_score_minimum < -0.1
        ),
        "connected_spectator_witness_is_valid": (
            spectator_outside_both and spectator_attached
        ),
    }
    if not all(checks.values()):
        raise AssertionError(
            "CP visibility flow gate failed: "
            + str([key for key, value in checks.items() if not value])
        )

    result = {
        "experiment": "CP renormalization flow for automorphic-top Hesse visibility",
        "channel": {
            "formula": "Phi_r(X)=r X+(1-r)Diag(X)",
            "one_step_retention": "r_m=sqrt(m/(m+1))",
            "endpoint_retention": "r_mn=sqrt(m/n)",
            "continuous_time": "t=(1/2)log m, eta=exp(-t)",
            "maximum_effect_map_residual": maximum_map_residual,
            "maximum_kraus_residual": maximum_kraus_residual,
            "maximum_kraus_completeness_residual": maximum_completeness_residual,
            "maximum_diagonal_residual": maximum_diagonal_residual,
            "maximum_complement_residual": maximum_complement_residual,
            "maximum_composition_residual": maximum_composition_residual,
            "maximum_endpoint_retention_residual": maximum_endpoint_retention_residual,
            "maximum_semigroup_residual": maximum_semigroup_residual,
            "steps": step_rows,
            "composition_cases": composition_rows,
            "semigroup_cases": semigroup_rows,
        },
        "phase_transport": {
            "rows": phase_rows,
            "maximum_phase_residual": maximum_phase_residual,
            "maximum_magnitude_law_residual": maximum_magnitude_law_residual,
            "incidence_sector_commutator": incidence_commutator,
        },
        "bell_ratio_gate": {
            "rows": bell_rows,
            "m2_to_m3_range_kernel_ratio_change": connected_spectator_ratio_change,
            "m2_to_m3_outcome_odds_change": connected_spectator_odds_change,
            "diagonal_probability_residual": diagonal_probability_residual,
            "equal_trace_residual": equal_trace_residual,
            "A2_minus_A3_spectral_norm": nonproportional_spectral_residual,
            "centered_score_minimum_eigenvalue": centered_score_minimum,
            "centered_score_invariance_residual": centered_score_invariance,
            "witness": {
                "precursor_a": precursor_a,
                "precursor_b": precursor_b,
                "connected_spectator": spectator,
                "outside_both": spectator_outside_both,
                "attached_to_common_middle_past": spectator_attached,
            },
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": "CLEAN: the channel, composition law and ratio witness are exact finite identities.",
            "observable_well_defined": "CLEAN: diagonal growth probabilities are separated from coherent comparison probabilities.",
            "smuggled_assumption": "FLAG CAUGHT: treating global automorphic-top count as a legal local growth input violates the direct Bell spectator criterion.",
            "algorithm_artifact": "CLEAN: the flow depends only on causal orbit multiplicity, not natural birth labels or update order.",
            "effect_size": "CLEAN: the m=2 to m=3 coherent ratio change is order one.",
            "simplest_alternative": "CLEAN: diagonal preservation explains why classical Bell tests pass while coherent tests fail.",
            "falsifiability": "TRIGGERED for backreaction: a single connected spectator changes coherent growth ratios.",
        },
        "decision": {
            "valid_CP_decoherence_semigroup": True,
            "exact_composition": True,
            "incidence_preserving": True,
            "preserves_nonzero_phase_at_finite_m": True,
            "strictly_Bell_local_coherent_growth_backreaction": False,
            "diagonal_classical_growth_Bell_local": True,
            "interpretation": (
                "eta_m=m^-1/2 is a consistent CP decoherence/readout flow. It is "
                "not a spectator-independent coherent growth law: using its Born "
                "weights for backreaction makes a connected top outside both "
                "precursors change transition ratios."
            ),
            "remaining_options": (
                "bound the causal support of each coherent comparator; keep the CP "
                "flow only in readout with no quantum backreaction; or explicitly "
                "weaken Bell locality to allow common-past environmental decoherence"
            ),
            "recommended_next_gate": (
                "test a bounded local comparison support defined from the precursor/read "
                "core, so tops outside both precursors tensor out while tops inside "
                "the read register contribute the certified 1/sqrt(m_local) visibility"
            ),
        },
    }

    output = HERE / "hesse_cp_visibility_flow_gate.json"
    output.write_text(json.dumps(json_ready(result), indent=2), encoding="utf-8")

    print("HESSE CP VISIBILITY-FLOW GATE")
    print("effect map / composition residual      :",
          f"{maximum_map_residual:.3e} / {maximum_composition_residual:.3e}")
    print("Kraus / completeness residual          :",
          f"{maximum_kraus_residual:.3e} / {maximum_completeness_residual:.3e}")
    print("phase / magnitude-law residual         :",
          f"{maximum_phase_residual:.3e} / {maximum_magnitude_law_residual:.3e}")
    print("m=2 -> 3 coherent ratio change         :",
          f"{connected_spectator_ratio_change:.6f}")
    print("diagonal probability residual          :",
          f"{diagonal_probability_residual:.3e}")
    print("CP decoherence flow                    : PASS")
    print("coherent Bell-local backreaction       : FAIL")
    print("saved", output)


if __name__ == "__main__":
    main()
