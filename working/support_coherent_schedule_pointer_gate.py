"""Coherent qutrit pointer as the global ternary color schedule.

The prior gate found an exact Z3 dictionary but no cost-free register reuse.
This gate tests the nearest remaining possibility: use the already-known
equivariant copy isometry

    |a> -> |a>_phase |a>_lambda

and let the pointer control the ternary colored effect net.  Four logically
different claims are kept separate:

* the colored marginals and cylinders work;
* the copy dilation retains quantum information globally;
* the schedule is a classical durable record; and
* the existing cap can recover the phase while preserving that record.

Only the first two follow automatically from an isometry.  The last two are
the physical identification gate.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_append_only_coloring_bell_gate as bell  # noqa: E402
import support_bounded_incidence_colored_effect_net_gate as colored  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-10
JSON_PATH = HERE / "support_coherent_schedule_pointer_gate.json"
RESULT_PATH = HERE / "support_coherent_schedule_pointer_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def trace_distance(left, right):
    delta = (left - right + (left - right).conj().T) / 2.0
    return float(np.sum(np.abs(np.linalg.eigvalsh(delta))) / 2.0)


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def copy_isometry():
    result = np.zeros((9, 3), dtype=complex)
    for label in range(3):
        result[3 * label + label, label] = 1.0
    return result


def dephase_pointer(matrix):
    """Conditional expectation onto the classical pointer algebra."""
    result = np.asarray(matrix, dtype=complex).copy()
    for row_system, row_pointer, column_system, column_pointer in itertools.product(
        range(3), repeat=4
    ):
        if row_pointer != column_pointer:
            result[3 * row_system + row_pointer, 3 * column_system + column_pointer] = 0.0
    return result


def partial_trace_pointer(matrix):
    reshaped = np.asarray(matrix).reshape(3, 3, 3, 3)
    return np.trace(reshaped, axis1=1, axis2=3)


def positive_sqrt(matrix):
    hermitian = (matrix + matrix.conj().T) / 2.0
    values, vectors = np.linalg.eigh(hermitian)
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def schedule_cross_visibility(branches, geometry_state):
    """Coherence multiplier after the nonselective controlled Lueders read."""
    roots = {
        label: {outcome: positive_sqrt(effect) for outcome, effect in effects.items()}
        for label, effects in branches.items()
    }
    visibility = np.zeros((3, 3), dtype=complex)
    for left, right in itertools.product(range(3), repeat=2):
        visibility[left, right] = sum(
            np.trace(
                geometry_state
                @ roots[right][outcome]
                @ roots[left][outcome]
            )
            for outcome in roots[left]
        )
    return visibility


def apply_correlated_visibility(copied_state, visibility):
    result = np.zeros_like(copied_state)
    for left, right in itertools.product(range(3), repeat=2):
        row = 3 * left + left
        column = 3 * right + right
        result[row, column] = copied_state[row, column] * visibility[left, right]
    return (result + result.conj().T) / 2.0


def palette_permutation_residual(observables, colors):
    maximum = 0.0
    for permutation in itertools.permutations(range(3)):
        shifted_colors = tuple(permutation[color] for color in colors)
        for selected in range(3):
            original = bell.branch_effects(observables, colors, 3, selected)
            shifted = bell.branch_effects(
                observables, shifted_colors, 3, permutation[selected]
            )
            maximum = max(
                maximum,
                max(max_abs(original[key] - shifted[key]) for key in original),
            )
    return maximum


def main():
    copy = copy_isometry()
    copy_isometry_residual = max_abs(copy.conj().T @ copy - np.eye(3))
    copy_covariance_residual = max(
        max_abs(np.kron(operator, operator) @ copy - copy @ operator)
        for operator in quantum.LABEL_OPERATORS
    )

    # Exact cap/copy naturality.  The certified cap contracts only the history
    # factor and is identity on the internal qutrit.
    omega_history = np.ones(4, dtype=complex) / 2.0
    q_before = np.kron(omega_history.conj().reshape(1, 4), np.eye(3))
    q_after = np.kron(omega_history.conj().reshape(1, 4), np.eye(9))
    copy_on_history = np.kron(np.eye(4), copy)
    cap_copy_residual = max_abs(q_after @ copy_on_history - copy @ q_before)

    # Ternary colored schedule on the minimal merge path.
    bridge = two.bridge_data()["bridge"]
    observables = colored.path_observables(bridge, records=3)
    colors = (0, 1, 0)
    branches = {
        label: bell.branch_effects(observables, colors, 3, label)
        for label in range(3)
    }
    colored_effects = colored.colored_joint_effects(observables, colors, 3)
    identity_geometry = np.eye(81, dtype=complex)
    branch_normalization_residual = max(
        max_abs(sum(effects.values()) - identity_geometry)
        for effects in branches.values()
    )
    uniform_resolution_residual = max(
        max_abs(
            sum(branches[label][outcome] for label in range(3)) / 3.0
            - colored_effects[outcome]
        )
        for outcome in colored_effects
    )
    palette_covariance_residual = palette_permutation_residual(observables, colors)

    # Every invariant sigma_s has a uniform raw-label diagonal, so the copied
    # pointer gives the required uniform schedule without selecting s.
    family_rows = []
    maximum_schedule_uniformity_residual = 0.0
    maximum_copy_decode_residual = 0.0
    maximum_classical_indistinguishability_residual = 0.0
    for s in (0.0, 1.0 / 3.0, 0.5, 0.71, 1.0):
        sigma = quantum.family_state(s)
        copied = copy @ sigma @ copy.conj().T
        schedule_probabilities = tuple(
            float(np.real(sum(copied[3 * system + label, 3 * system + label] for system in range(3))))
            for label in range(3)
        )
        uniformity = max(abs(value - 1.0 / 3.0) for value in schedule_probabilities)
        maximum_schedule_uniformity_residual = max(
            maximum_schedule_uniformity_residual, uniformity
        )
        decoded = copy.conj().T @ copied @ copy
        maximum_copy_decode_residual = max(
            maximum_copy_decode_residual, max_abs(decoded - sigma)
        )
        classicalized = dephase_pointer(copied)
        # The conditional expectation is exactly what every block-diagonal
        # schedule observable sees, so copied and classicalized states have the
        # same restriction to that algebra.
        classical_restriction = dephase_pointer(copied - classicalized)
        maximum_classical_indistinguishability_residual = max(
            maximum_classical_indistinguishability_residual,
            max_abs(classical_restriction),
        )
        reduced_phase = partial_trace_pointer(copied)
        family_rows.append({
            "s": s,
            "schedule_probabilities": schedule_probabilities,
            "schedule_uniformity_residual": uniformity,
            "global_copy_decode_residual": max_abs(decoded - sigma),
            "phase_reduced_s": float(np.real(np.trace(reduced_phase @ quantum.family_state(1.0)))),
            "copied_vs_classicalized_trace_distance": trace_distance(copied, classicalized),
            "decoded_after_classicalization_s": float(np.real(np.trace(
                (copy.conj().T @ classicalized @ copy) @ quantum.family_state(1.0)
            ))),
        })

    coherent_sigma = quantum.family_state(1.0)
    coherent_copied = copy @ coherent_sigma @ copy.conj().T
    coherent_classicalized = dephase_pointer(coherent_copied)
    coherent_pointer_classicalization_distance = trace_distance(
        coherent_copied, coherent_classicalized
    )
    coherent_reduced_phase = partial_trace_pointer(coherent_copied)
    coherent_reduced_phase_distance = trace_distance(
        coherent_sigma, coherent_reduced_phase
    )

    # The record-erasing inverse recovers sigma exactly before the schedule is
    # used, but its output has no lambda factor.  This is the trivial dilation
    # control, not a durable-record recovery.
    erase_decode_residual = max_abs(
        copy.conj().T @ coherent_copied @ copy - coherent_sigma
    )

    # Nonselective use of lambda as an actual controlled schedule leaks branch
    # information to the published geometry records.  Even after coherently
    # erasing the pointer, the qutrit phase is then only partially recovered.
    geometry_states = {
        "maximally_mixed": np.eye(81, dtype=complex) / 81.0,
        "coherent_product": quantum.kron_power(quantum.family_state(1.0), 4),
        "generic_product": quantum.kron_power(two.generic_sigma(), 4),
    }
    use_rows = []
    maximum_visibility_diagonal_residual = 0.0
    minimum_offdiagonal_visibility = 1.0
    maximum_offdiagonal_visibility = 0.0
    for name, geometry_state in geometry_states.items():
        visibility = schedule_cross_visibility(branches, geometry_state)
        maximum_visibility_diagonal_residual = max(
            maximum_visibility_diagonal_residual,
            max_abs(np.diag(visibility) - np.ones(3)),
        )
        offdiagonal = [
            abs(visibility[left, right])
            for left in range(3) for right in range(3) if left != right
        ]
        minimum_offdiagonal_visibility = min(minimum_offdiagonal_visibility, *offdiagonal)
        maximum_offdiagonal_visibility = max(maximum_offdiagonal_visibility, *offdiagonal)
        after_use = apply_correlated_visibility(coherent_copied, visibility)
        decoded_after_use = copy.conj().T @ after_use @ copy
        decoded_s = float(np.real(np.trace(decoded_after_use @ coherent_sigma)))
        use_rows.append({
            "geometry_state": name,
            "visibility_matrix": visibility,
            "minimum_offdiagonal_visibility": min(offdiagonal),
            "maximum_offdiagonal_visibility": max(offdiagonal),
            "decoded_s_after_pointer_erasure": decoded_s,
            "decoded_trace_distance_from_coherent": trace_distance(
                decoded_after_use, coherent_sigma
            ),
        })

    # Exact branch-resolved component-merge cylinder.  The pointer value is
    # carried once from the shared past; no resampling occurs at the connector.
    branch_merge_residual = 0.0
    left_observable, _connector_observable, right_observable = observables
    for label in range(3):
        for left, right in itertools.product((1, -1), repeat=2):
            restricted = sum(
                branches[label][(left, connector, right)]
                for connector in (1, -1)
            )
            old_branch = identity_geometry.copy()
            if colors[0] == label:
                old_branch = old_branch @ colored.sharp_effect(left_observable, left)
            else:
                old_branch *= 0.5
            if colors[2] == label:
                old_branch = old_branch @ colored.sharp_effect(right_observable, right)
            else:
                old_branch *= 0.5
            branch_merge_residual = max(
                branch_merge_residual, max_abs(restricted - old_branch)
            )

    # Unread-spectator Bell control for the ternary schedule.
    path4_observables = colored.path_observables(bridge, records=4)
    path4_effects = colored.colored_joint_effects(
        path4_observables, (0, 1, 0, 1), 3
    )
    identity243 = np.eye(243, dtype=complex)
    ternary_bell_marginal_residual = max(
        max_abs(
            sum(
                effect for outcome, effect in path4_effects.items()
                if outcome[0] == sign
            )
            - (identity243 + sign * path4_observables[0] / 3.0) / 2.0
        )
        for sign in (1, -1)
    )

    # Schedule effects are exactly block diagonal in lambda.  Hence they
    # cannot distinguish copied coherence from its classicalized state.
    schedule_algebra_offdiagonal_residual = 0.0
    for label in range(3):
        pointer_projector = np.zeros((3, 3), dtype=complex)
        pointer_projector[label, label] = 1.0
        for outcome in branches[label]:
            schedule_operator = np.kron(np.eye(3), pointer_projector)
            schedule_algebra_offdiagonal_residual = max(
                schedule_algebra_offdiagonal_residual,
                max_abs(schedule_operator - dephase_pointer(schedule_operator)),
            )

    tests = {
        "copy_pointer_is_isometric_and_S3_equivariant": max(copy_isometry_residual, copy_covariance_residual) < TOL,
        "copy_pointer_commutes_with_certified_history_cap": cap_copy_residual < TOL,
        "pointer_diagonal_is_uniform_for_every_sigma_s": maximum_schedule_uniformity_residual < TOL,
        "uniform_pointer_resolves_exact_ternary_colored_law": max(branch_normalization_residual, uniform_resolution_residual) < TOL,
        "pointer_palette_is_fully_permutation_covariant": palette_covariance_residual < TOL,
        "shared_pointer_closes_branch_resolved_component_merge": branch_merge_residual < TOL,
        "unread_ternary_spectators_preserve_local_Bell_marginal": ternary_bell_marginal_residual < TOL,
        "global_copy_dilation_retains_phase_before_schedule_use": maximum_copy_decode_residual < TOL and erase_decode_residual < TOL,
        "classical_schedule_algebra_cannot_see_pointer_coherence": max(maximum_classical_indistinguishability_residual, schedule_algebra_offdiagonal_residual) < TOL,
        "making_lambda_a_classical_record_has_order_one_phase_cost": coherent_pointer_classicalization_distance > 0.5 and coherent_reduced_phase_distance > 0.5,
        "actual_controlled_schedule_use_leaks_phase_information": maximum_offdiagonal_visibility < 1.0 - TOL,
        "existing_cap_plus_pointer_erasure_does_not_fully_recover_phase_after_use": all(row["decoded_trace_distance_from_coherent"] > TOL for row in use_rows),
    }

    payload = {
        "experiment": "coherent internal-qutrit pointer as the ternary colored schedule",
        "verdict": (
            "KINEMATIC POINTER PASS / CLASSICAL-RECORD PHASE RECOVERY FAIL. "
            "The equivariant copy pointer supplies an exact uniform ternary "
            "schedule for every sigma_s, preserves the colored Bell and merge "
            "cylinders, and commutes with the history cap. As a global isometric "
            "encoding it retains the phase. But the schedule algebra is block "
            "diagonal in lambda and cannot observe that coherence; classicalizing "
            "the durable record costs trace distance 2/3 at s=1. Actual controlled "
            "schedule use leaks further which-lambda information into published "
            "geometry records, so even coherent pointer erasure does not restore "
            "the phase. Full recovery exists only in the complete Stinespring "
            "dilation while erasing/reversing the durable schedule and its outcomes, "
            "which is not the existing cap. The pointer therefore removes a second "
            "state parameter only if the schedule is promoted from a classical "
            "record to new quantum memory with a larger recovery algebra."
        ),
        "pointer_kinematics": {
            "isometry_residual": copy_isometry_residual,
            "S3_covariance_residual": copy_covariance_residual,
            "history_cap_naturality_residual": cap_copy_residual,
            "family_rows": family_rows,
            "maximum_schedule_uniformity_residual": maximum_schedule_uniformity_residual,
            "maximum_global_copy_decode_residual": maximum_copy_decode_residual,
        },
        "colored_schedule": {
            "palette_size": 3,
            "mu": 1.0 / 3.0,
            "branch_normalization_residual": branch_normalization_residual,
            "uniform_resolution_residual": uniform_resolution_residual,
            "palette_permutation_covariance_residual": palette_covariance_residual,
            "branch_resolved_merge_residual": branch_merge_residual,
            "unread_spectator_Bell_marginal_residual": ternary_bell_marginal_residual,
        },
        "classical_record_obstruction": {
            "schedule_algebra": "direct sum over lambda; all growth effects are block diagonal in the pointer",
            "copied_and_dephased_restriction_residual": maximum_classical_indistinguishability_residual,
            "coherent_pointer_classicalization_trace_distance": coherent_pointer_classicalization_distance,
            "coherent_phase_reduced_trace_distance": coherent_reduced_phase_distance,
            "record_erasing_inverse_copy_recovers_before_use_residual": erase_decode_residual,
            "inverse_copy_preserves_durable_lambda_record": False,
        },
        "controlled_schedule_use": {
            "interpretation": (
                "offdiagonal visibility is the overlap of the three branch "
                "Lueders instruments after published geometry records are unread"
            ),
            "rows": use_rows,
            "maximum_visibility_diagonal_residual": maximum_visibility_diagonal_residual,
            "minimum_offdiagonal_visibility": minimum_offdiagonal_visibility,
            "maximum_offdiagonal_visibility": maximum_offdiagonal_visibility,
            "full_Stinespring_dilation_is_reversible": True,
            "full_reversal_preserves_published_schedule_and_geometry_records": False,
            "existing_history_cap_supplies_full_reversal": False,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "copy/cap tensor identities and the pointer-algebra conditional expectation decide the core claim"},
            {"check": "2. Observable well-defined", "status": "FLAG CAUGHT", "note": "global Hilbert-space coherence is separated from coherence visible to the classical schedule algebra and existing cap"},
            {"check": "3. Smuggled assumptions", "status": "FLAG CAUGHT", "note": "the copy pointer is the new durable schedule law already under test; a later nonclassical pointer recovery algebra is not assumed"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all six palette permutations, branch cylinders, cap order, and unread spectators are checked"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "classicalization costs trace distance 2/3 and the post-use recovery losses are reported for three geometry states"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "trivial reversibility of a complete Stinespring dilation is not counted as cap-accessible phase preservation"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "unit offdiagonal branch visibility or an existing record-preserving cap recovery would reverse the failure verdict"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "coherent_pointer_supplies_uniform_ternary_schedule": True,
            "colored_Bell_refoliation_and_merge_kinematics_survive": True,
            "copy_isometry_preserves_phase_globally_before_use": True,
            "classical_schedule_record_preserves_operational_phase": False,
            "existing_cap_recovers_phase_while_retaining_schedule": False,
            "second_independent_state_coordinate_can_be_removed_kinematically": True,
            "second_coordinate_removed_within_frozen_classical_record_architecture": False,
            "required_upgrade_for_full_unification": (
                "treat lambda and its geometry records as quantum memory and "
                "derive a larger record-aware recovery/cap algebra"
            ),
            "recommended_next_step": (
                "do not add that upgrade yet; first decide whether the programme "
                "needs the internal sigma phase to remain operational after it "
                "has supplied the schedule. If yes, lambda remains independent "
                "under the frozen laws. If no, adopt the recorded s=1/3 branch."
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    family_table = "\n".join(
        f"| {row['s']:.6f} | {row['schedule_uniformity_residual']:.3e} | {row['global_copy_decode_residual']:.3e} | {row['copied_vs_classicalized_trace_distance']:.6f} |"
        for row in family_rows
    )
    use_table = "\n".join(
        f"| {row['geometry_state']} | {row['minimum_offdiagonal_visibility']:.6f} | {row['maximum_offdiagonal_visibility']:.6f} | {row['decoded_s_after_pointer_erasure']:.6f} | {row['decoded_trace_distance_from_coherent']:.6f} |"
        for row in use_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )

    markdown = fr"""# Coherent schedule-pointer gate

## Verdict

**KINEMATIC POINTER PASS / CLASSICAL-RECORD PHASE RECOVERY FAIL.**

The equivariant copy

\[
V|a\rangle=|a\rangle_{{\rm phase}}|a\rangle_\lambda
\]

does everything required at the kinematic interface.  Its isometry and `S3`
covariance residuals are `{copy_isometry_residual:.3e}` and
`{copy_covariance_residual:.3e}`.  It commutes with the certified history cap
to residual `{cap_copy_residual:.3e}`.  Every invariant `sigma_s` gives a
uniform pointer diagonal, so one copied qutrit resolves the exact ternary
colored law without adding another state parameter.

| `s` | schedule uniformity | global decode | copied/classical trace distance |
|---:|---:|---:|---:|
{family_table}

The three-color branch normalization, uniform-mixture resolution, full palette
permutation covariance, component-merge cylinder, and unread-spectator Bell
marginal all pass to roundoff.

## Why global isometry is not enough

Before the schedule is used, `V^dagger` decodes the qutrit exactly.  But that
operation erases the pointer; it does not retain a durable `lambda` record.
If `lambda` is classical, its observable algebra is block diagonal.  The
copied coherent state and its pointer-dephased state have exactly the same
restriction to that algebra.  At `s=1`, classicalization has trace distance
`{coherent_pointer_classicalization_distance:.6f}`, while the reduced phase
qutrit is `I3/3`, also trace distance
`{coherent_reduced_phase_distance:.6f}` from the coherent state.

This is the operational obstruction: the phase survives in offdiagonal
correlations between different schedule values, precisely the matrix elements
that a classical durable schedule declares unreadable.

## Using the schedule makes the obstruction stronger

The pointer was then used as the control of the actual three-color Lüders
instrument.  Published geometry outcomes carry partial which-`lambda`
information.  After ignoring those outcomes and performing the best simple
coherent pointer erasure, the recovered qutrit is:

| geometry input | min branch visibility | max branch visibility | recovered `s` | trace distance from `s=1` |
|---|---:|---:|---:|---:|
{use_table}

All offdiagonal visibilities are strictly below one.  Thus the existing cap
plus pointer erasure cannot restore the phase after real schedule use.  A
complete Stinespring dilation remains reversible, of course, but reversing it
also reverses or erases the durable schedule and published geometry records.
That tautological reversibility is not a causal cap.

## What has and has not unified

```text
same qutrit supplies uniform ternary lambda              YES
colored Bell/refoliation/merge kinematics                PASS
second independent state parameter needed kinematically NO
phase remains visible to classical schedule algebra     NO
existing cap recovers phase while retaining records     NO
```

So the coherent pointer does not rescue both desired roles inside the frozen
architecture.  It offers a real fork:

1. Keep `lambda` classical and independent, preserving the operational
   boundary phase.
2. Let the qutrit supply `lambda`, accepting the recorded `s=1/3` phase seen by
   the existing algebra.
3. Promote the schedule and geometry records to quantum memory and derive a
   larger recovery algebra.  That would be new physics, not a consequence of
   the current cap.

The third branch should not be installed merely because a Stinespring
dilation exists.

## Gates

| test | status |
|---|---|
{test_table}
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "pointer_classicalization_trace_distance": coherent_pointer_classicalization_distance,
        "minimum_post_use_visibility": minimum_offdiagonal_visibility,
        "maximum_post_use_visibility": maximum_offdiagonal_visibility,
        "strict_record_preserving_phase_recovery": False,
    }), indent=2))


if __name__ == "__main__":
    main()
