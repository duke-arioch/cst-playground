"""Whole-history phase/geometry decoherence-functional gate.

Tests the proposed Gram law

    D_sigma(h,h') = sqrt(p_h p_h') Tr[rho_sigma V_h'^† V_h]

on the minimal two-shape completed-region weights.  Strong positivity is
automatic, but normalization, the fixed CSG diagonal, physical transport
derivability, and the distinction between a bulk geometry law and a final cap
instrument are tested separately.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

import support_phase_response_ledger as phase
import support_quantum_exchangeable_phase_gate as quantum


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_whole_history_phase_geometry_functional_gate.json"
MD_PATH = HERE / "support_whole_history_phase_geometry_functional_gate_result.md"
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def minimum_eigenvalue(matrix):
    matrix = (np.asarray(matrix) + np.asarray(matrix).conj().T) / 2.0
    return float(np.min(np.linalg.eigvalsh(matrix)))


def quantum_measure(kernel):
    ones = np.ones(kernel.shape[0], dtype=complex)
    value = ones.conj() @ kernel @ ones
    assert abs(value.imag) < 100 * TOL
    return float(value.real)


def generic_sigma():
    seed = np.asarray([
        [1.0, 0.20 + 0.10j, -0.10],
        [0.30, 0.80, 0.15 - 0.20j],
        [0.10j, -0.25, 0.65],
    ], dtype=complex)
    sigma = seed @ seed.conj().T
    return sigma / np.trace(sigma)


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def main():
    with (HERE / "append_only_common_future_transfer_gate.json").open() as handle:
        common_future = json.load(handle)
    with (HERE / "append_only_six_event_wilson_transfer_gate.json").open() as handle:
        wilson = json.load(handle)
    with (HERE / "append_only_cut_wilson_exchange_square_gate.json").open() as handle:
        exchange = json.load(handle)
    with (HERE / "support_completed_carrier_commutant_gate.json").open() as handle:
        completed = json.load(handle)

    # The two nonisomorphic completed-region shapes have classical weights
    # 1/4 and 3/4.  Use a top three-cycle as the strongest natural cubic
    # transport control.  It is not claimed to be a derived shape transport.
    probabilities = np.asarray((1.0 / 4.0, 3.0 / 4.0))
    root_probabilities = np.sqrt(probabilities)
    cycle = phase.basis_permutation(3, (2, 0, 1))
    cycle_inverse = cycle.conj().T
    unitary_residual = max_abs(cycle.conj().T @ cycle - np.eye(27))
    assert unitary_residual < TOL

    state_sigmas = {
        "standard_sector": quantum.family_state(0.0),
        "maximally_mixed": quantum.family_state(1.0 / 3.0),
        "coherent_uniform": quantum.family_state(1.0),
        "generic_phase": generic_sigma(),
    }
    states = {
        name: quantum.orbit_phase(sigma, 3)
        for name, sigma in state_sigmas.items()
    }

    group = tuple(
        quantum.permutation_matrix(permutation)
        for permutation in quantum.canonical_group(3)
    )
    maximum_state_invariance_residual = max(
        max_abs(operator @ state - state @ operator)
        for state in states.values() for operator in group
    )
    assert maximum_state_invariance_residual < TOL

    # Candidate single whole-history functional.  Its diagonal is the exact
    # CSG two-shape distribution and it is PSD as an operator Gram.  The total
    # measure is not normalized when the desired real interference is nonzero.
    candidate_rows = []
    maximum_diagonal_residual = 0.0
    minimum_candidate_eigenvalue = float("inf")
    minimum_normalization_failure = float("inf")
    for name, state in states.items():
        overlap = np.trace(state @ cycle)
        cubic = float(np.trace(state_sigmas[name] @ state_sigmas[name] @ state_sigmas[name]).real)
        overlap_formula_residual = abs(overlap - cubic)
        cross = root_probabilities[0] * root_probabilities[1] * overlap
        kernel = np.asarray([
            [probabilities[0], np.conj(cross)],
            [cross, probabilities[1]],
        ], dtype=complex)
        total_measure = quantum_measure(kernel)
        normalization_residual = abs(total_measure - 1.0)
        diagonal_residual = max_abs(np.diag(kernel).real - probabilities)
        candidate_minimum = minimum_eigenvalue(kernel)
        normalized_kernel = kernel / total_measure
        normalized_diagonal_residual = max_abs(
            np.diag(normalized_kernel).real - probabilities
        )
        predicted_total = 1.0 + 2.0 * math.sqrt(
            probabilities[0] * probabilities[1]
        ) * float(overlap.real)
        assert abs(total_measure - predicted_total) < TOL
        assert overlap_formula_residual < TOL
        candidate_rows.append({
            "phase": name,
            "cubic_overlap_real": float(overlap.real),
            "cubic_overlap_imag": float(overlap.imag),
            "overlap_equals_Tr_sigma_cubed_residual": overlap_formula_residual,
            "minimum_kernel_eigenvalue": candidate_minimum,
            "exact_CSG_diagonal_residual": diagonal_residual,
            "total_quantum_measure": total_measure,
            "normalization_residual": normalization_residual,
            "diagonal_residual_after_global_normalization": (
                normalized_diagonal_residual
            ),
        })
        maximum_diagonal_residual = max(maximum_diagonal_residual, diagonal_residual)
        minimum_candidate_eigenvalue = min(minimum_candidate_eigenvalue, candidate_minimum)
        minimum_normalization_failure = min(
            minimum_normalization_failure, normalization_residual
        )
    assert maximum_diagonal_residual < TOL
    assert minimum_candidate_eigenvalue > -TOL
    assert minimum_normalization_failure > 1.0e-2

    # Exact two-history theorem: fixed diagonal plus normalization requires the
    # real cross term to vanish.  This removes the only interference
    # contribution to the quantum measure of the union.
    normalization_cross_coefficient = 2.0 * math.sqrt(
        probabilities[0] * probabilities[1]
    )
    assert normalization_cross_coefficient > 0.8

    # A complete +/- cap instrument repairs normalization by placing opposite
    # cross terms in complementary outcomes.  It is strongly positive,
    # cylinder-consistent, and phase-sensitive, but unread recovery returns the
    # classical shape mixture.  This is boundary measurement, not future growth.
    spectator_probabilities = np.asarray((0.2, 0.3, 0.5))
    spectator_kernel = np.diag(spectator_probabilities)
    coarse = np.kron(np.eye(2), np.ones((1, 3)))
    cap_rows = []
    maximum_cap_completeness = 0.0
    minimum_cap_eigenvalue = float("inf")
    maximum_cylinder_residual = 0.0
    maximum_unread_residual = 0.0
    for name, state in states.items():
        overlap = np.trace(state @ cycle)
        cross = root_probabilities[0] * root_probabilities[1] * overlap
        coherent = 0.5 * np.asarray([
            [probabilities[0], np.conj(cross)],
            [cross, probabilities[1]],
        ], dtype=complex)
        anti = 0.5 * np.asarray([
            [probabilities[0], -np.conj(cross)],
            [-cross, probabilities[1]],
        ], dtype=complex)
        unread = coherent + anti
        classical = np.diag(probabilities)
        coherent_probability = quantum_measure(coherent)
        anti_probability = quantum_measure(anti)
        completeness_residual = max_abs(unread - classical)
        cylinder_residual = max(
            max_abs(coarse @ np.kron(kernel, spectator_kernel) @ coarse.T - kernel)
            for kernel in (coherent, anti)
        )
        local_minimum = min(
            minimum_eigenvalue(coherent), minimum_eigenvalue(anti)
        )
        assert abs(coherent_probability + anti_probability - 1.0) < TOL
        assert completeness_residual < TOL
        assert cylinder_residual < TOL
        assert local_minimum > -TOL
        cap_rows.append({
            "phase": name,
            "coherent_cap_probability": coherent_probability,
            "anti_cap_probability": anti_probability,
            "probability_sum_residual": abs(
                coherent_probability + anti_probability - 1.0
            ),
            "unread_classical_shape_recovery_residual": completeness_residual,
            "minimum_outcome_kernel_eigenvalue": local_minimum,
            "neutral_spectator_cylinder_residual": cylinder_residual,
        })
        maximum_cap_completeness = max(
            maximum_cap_completeness, completeness_residual
        )
        minimum_cap_eigenvalue = min(minimum_cap_eigenvalue, local_minimum)
        maximum_cylinder_residual = max(
            maximum_cylinder_residual, cylinder_residual
        )
        maximum_unread_residual = max(maximum_unread_residual, completeness_residual)

    # Audit whether a nontrivial shape-relative V_h is already derived.
    transport_inventory = {
        "five_event_common_future": {
            "loop_holonomy_residual": common_future["summary"][
                "maximum_loop_holonomy_residual"
            ],
            "classification": "flat DGC/refoliation comparison",
            "supplies_cubic_shape_transport": False,
        },
        "six_event_neutral_wilson": {
            "joint_gram_factorization_residual": wilson["factorization"][
                "joint_gram_factorization_residual"
            ],
            "shared_amplitude_rank": wilson["factorization"][
                "shared_amplitude_rank"
            ],
            "classification": "Wilson memory factorizes from chain/V geometry",
            "supplies_cubic_shape_transport": False,
        },
        "cut_wilson_exchange_square": {
            "arm_transport_commutant_dimension": exchange["observability"][
                "arm_transport_commutant_dimension"
            ],
            "fixed_coherent_arm_effect_residual": exchange["observability"][
                "fixed_coherent_arm_effect_residual"
            ],
            "classification": "projective transport is kinematic; invariant arm effects are diagonal",
            "supplies_cubic_shape_transport": False,
        },
        "completed_qutrit_carrier": {
            "internal_factorization_residual": completed["reachability"][
                "Kt_sector_internal_factorization_residual"
            ],
            "classification": "history/cap transport is identity on the internal qutrit",
            "supplies_cubic_shape_transport": False,
        },
    }
    assert transport_inventory["five_event_common_future"]["loop_holonomy_residual"] < TOL
    assert transport_inventory["six_event_neutral_wilson"]["joint_gram_factorization_residual"] < TOL
    assert transport_inventory["six_event_neutral_wilson"]["shared_amplitude_rank"] == 1
    assert transport_inventory["cut_wilson_exchange_square"]["arm_transport_commutant_dimension"] == 2
    assert transport_inventory["cut_wilson_exchange_square"]["fixed_coherent_arm_effect_residual"] > 0.8
    assert transport_inventory["completed_qutrit_carrier"]["internal_factorization_residual"] < TOL

    result = {
        "experiment": "whole-history phase/geometry Gram functional",
        "verdict": (
            "the proposed single decoherence functional is strongly positive "
            "and has the exact CSG diagonal, but every nonzero real cubic cross "
            "term breaks normalization; global renormalization breaks the CSG "
            "diagonal, while the minimal normalized completion is a complementary "
            "final-cap instrument whose unread geometry remains classical; no "
            "derived shape-relative cubic transport V_h exists in the current tower"
        ),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "the two-history normalization identity decides the proposed formula"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "nonisomorphic internal shapes sharing one completed boundary are separated from distinct final universes"},
            {"check": "3. Smuggled assumptions", "status": "FLAG CAUGHT",
             "note": "the top three-cycle is a control; no existing law assigns it as relative transport between the two shapes"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "normalization, positivity, and cylinder identities are exact finite matrices"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "normalization failures are order one, not numerical drift"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "the normalized repair is exactly a final boundary instrument, not bulk backreaction"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "a derived nonidentity shape transport satisfying one-outcome normalization and fixed diagonal would reverse the verdict"},
        ],
        "candidate_single_functional": {
            "formula": "D_sigma(h,h')=sqrt(p_h p_h') Tr[rho_sigma V_h'^dagger V_h]",
            "shape_probabilities": probabilities,
            "relative_transport_control": "V_C=I, V_V=three-top cycle",
            "relative_transport_is_derived": False,
            "transport_unitarity_residual": unitary_residual,
            "maximum_state_invariance_residual": maximum_state_invariance_residual,
            "rows": candidate_rows,
            "minimum_kernel_eigenvalue": minimum_candidate_eigenvalue,
            "maximum_exact_CSG_diagonal_residual": maximum_diagonal_residual,
            "minimum_normalization_failure": minimum_normalization_failure,
            "normalization_cross_coefficient": normalization_cross_coefficient,
            "strong_positivity_passes": True,
            "normalization_passes": False,
            "global_renormalization_preserves_CSG_diagonal": False,
        },
        "two_history_normalization_theorem": {
            "formula": "mu(Omega)=1+2 sqrt(p(1-p)) Re Tr(rho V_1^dagger V_0)",
            "fixed_diagonal_and_normalization_require": "Re overlap=0",
            "consequence": "the same real cross term needed for geometry-event interference must vanish",
        },
        "minimal_complete_cap_instrument": {
            "construction": "D_plus/minus=(1/2)[diag(p) +/- cubic cross terms]",
            "rows": cap_rows,
            "minimum_outcome_kernel_eigenvalue": minimum_cap_eigenvalue,
            "maximum_probability_completeness_residual": maximum_cap_completeness,
            "maximum_unread_classical_recovery_residual": maximum_unread_residual,
            "maximum_neutral_spectator_cylinder_residual": maximum_cylinder_residual,
            "phase_sensitive": True,
            "changes_unread_geometry_distribution": False,
            "classification": "valid completed-boundary measurement, not a future geometry law",
        },
        "derived_transport_inventory": transport_inventory,
        "decision": {
            "proposed_single_functional_strongly_positive": True,
            "proposed_single_functional_normalized": False,
            "proposed_single_functional_preserves_CSG_diagonal_after_normalization": False,
            "complete_phase_sensitive_cap_instrument_exists": True,
            "complete_instrument_changes_unread_geometry": False,
            "existing_transports_supply_nontrivial_shape_relative_cubic_Vh": False,
            "quantum_causal_geometry_backreaction_derived": False,
            "new_whole_history_law_installed": False,
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n")

    candidate_table = "\n".join(
        f"| {row['phase']} | {row['cubic_overlap_real']:.6f} | "
        f"{row['total_quantum_measure']:.6f} | "
        f"{row['normalization_residual']:.6f} | "
        f"{row['diagonal_residual_after_global_normalization']:.6f} |"
        for row in candidate_rows
    )
    cap_table = "\n".join(
        f"| {row['phase']} | {row['coherent_cap_probability']:.6f} | "
        f"{row['anti_cap_probability']:.6f} | "
        f"{row['unread_classical_shape_recovery_residual']:.3e} |"
        for row in cap_rows
    )

    md = fr"""# Whole-history phase/geometry functional gate

## Verdict

**The proposed Gram law is strongly positive but not normalized.  Its minimal
normalized completion is a boundary instrument, not geometric backreaction.**

For histories with fixed CSG weights, the proposal was

\[
 D_\sigma(h,h')=\sqrt{{p_hp_{{h'}}}}
 \operatorname{{Tr}}\!\left(\rho_\sigma V_{{h'}}^\dagger V_h\right).
\]

Strong positivity is automatic because this is an operator Gram matrix.  But
for two histories of weights `p` and `1-p`, its total quantum measure is

\[
 \mu(\Omega)=1+2\sqrt{{p(1-p)}}
 \operatorname{{ReTr}}(\rho_\sigma V_1^\dagger V_0).
\]

Therefore exact normalization and the fixed CSG diagonal require the real
cross term to vanish.  That is precisely the term needed to change the measure
of a coarse event containing both histories.

## Cubic control

Using the completed-region shape weights `(1/4,3/4)`, set `V_C=I` and take
`V_V` to be the three-top cyclic permutation.  This is the strongest simple
cubic control because

\[
 \operatorname{{Tr}}(\rho_3(\sigma)V_V)=\operatorname{{Tr}}(\sigma^3).
\]

It is deliberately **not** claimed as a derived shape transport.

| phase | cubic overlap | total measure | normalization failure | CSG-diagonal error after normalization |
|---|---:|---:|---:|---:|
{candidate_table}

Every kernel is positive and has the exact pre-normalization CSG diagonal.
But even the smallest normalization failure is
`{minimum_normalization_failure:.6f}`.  Dividing by the total repairs one axiom
only by violating the other.

## The lawful repair is a cap instrument

The cross term can be placed with opposite signs in two complementary outcome
kernels,

\[
 D_\pm={{1\over2}}
 \begin{{pmatrix}}
 p & \pm\sqrt{{p(1-p)}}c^*\\
 \pm\sqrt{{p(1-p)}}c & 1-p
 \end{{pmatrix}}.
\]

Both kernels are positive; their probabilities sum to one, and forgetting the
outcome gives exactly `diag(p,1-p)`:

| phase | coherent-cap probability | anti-cap probability | unread recovery residual |
|---|---:|---:|---:|
{cap_table}

The worst neutral-spectator cylinder residual is
`{maximum_cylinder_residual:.3e}`.  Thus the construction is a valid
phase-sensitive completed-boundary measurement.  It does not change the
unread causal-geometry distribution and hence does not supply bulk
backreaction.

## The required transport is also missing

The current transport inventory closes the remaining loophole:

```text
five-event common future     -> flat refoliation holonomy
neutral six-event Wilson     -> geometry x Wilson Gram factorization
cut/Wilson exchange square   -> projective gauge transport; invariant arm reads diagonal
completed qutrit Q and caps  -> identity on the internal qutrit.
```

No derived map assigns the three-cycle, or any other nonidentity qutrit
operator, as relative transport between the two causal shapes.  Adding one
would reintroduce the arbitrary phase-to-geometry channel classified in the
previous 480-dimensional obstruction.

## Consequence

The whole-history proposal does not yet cross the boundary to quantum causal
geometry:

```text
operator Gram pairing             -> strong positivity for free
one complete geometry functional  -> normalization fails when response is nonzero
complementary cap outcomes         -> normalized quantum boundary physics
unread/future causal geometry      -> classical CSG distribution
```

This corrects the proposed ansatz rather than merely returning another null
fit.  A successful whole-history theory needs a physically derived family of
class operators satisfying a completeness/cylinder identity before the state
is inserted.  Neither arbitrary off-diagonal kernels nor a state-dependent
global normalization is acceptable.

No relative shape transport, cap interpretation, or non-Markov growth law was
installed.
"""
    MD_PATH.write_text(md)
    print(json.dumps(serializable(result), indent=2))


if __name__ == "__main__":
    main()
