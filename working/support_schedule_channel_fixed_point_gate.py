"""Fixed points and spectrum of the qutrit channel induced by schedule use.

After copying the internal label to lambda, applying the lambda-controlled
colored Lueders instrument, forgetting the geometry outcome, and coherently
erasing the pointer, the internal qutrit channel is

    Phi_F(sigma) = F o sigma,

where o is entrywise product and F is the branch-overlap correlation matrix.
This makes the complete spectral classification analytical: |a><b| is an
eigenoperator with eigenvalue F_ab.

The gate checks path and star supports and separates convergence of the
uniform-diagonal invariant family from uniqueness on the full state space.
It also explicitly verifies that the independent history kernel K_tau is not
changed or selected by this internal channel.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import minimal_cst_quantum_toy_robustness_gate as minimal  # noqa: E402
import support_append_only_coloring_bell_gate as bell  # noqa: E402
import support_bounded_incidence_colored_effect_net_gate as colored  # noqa: E402
import support_coherent_schedule_pointer_gate as pointer  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-9
JSON_PATH = HERE / "support_schedule_channel_fixed_point_gate.json"
RESULT_PATH = HERE / "support_schedule_channel_fixed_point_gate_result.md"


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


def apply_channel(matrix, correlation, repetitions=1):
    multiplier = np.asarray(correlation, dtype=complex) ** repetitions
    result = np.asarray(matrix, dtype=complex) * multiplier
    return (result + result.conj().T) / 2.0


def internal_s(matrix):
    return float(np.real(np.trace(matrix @ quantum.family_state(1.0))))


def twirl(matrix):
    return sum(
        operator @ matrix @ operator.conj().T
        for operator in quantum.LABEL_OPERATORS
    ) / len(quantum.LABEL_OPERATORS)


def partial_trace_internal(matrix):
    return np.trace(np.asarray(matrix).reshape(4, 3, 4, 3), axis1=1, axis2=3)


def channel_row(context, geometry_name, correlation):
    values = np.linalg.eigvalsh((correlation + correlation.conj().T) / 2.0)
    diagonal_residual = pointer.max_abs(np.diag(correlation) - np.ones(3))
    offdiagonal = [
        abs(correlation[left, right])
        for left in range(3) for right in range(3) if left != right
    ]
    upper_pairs = [
        correlation[left, right]
        for left, right in itertools.combinations(range(3), 2)
    ]
    fixed_operator_dimension = sum(
        abs(correlation[left, right] - 1.0) < TOL
        for left, right in itertools.product(range(3), repeat=2)
    )

    family_rows = []
    for s_value in (1.0 / 3.0, 0.5, 0.71, 1.0):
        state = quantum.family_state(s_value)
        output = apply_channel(state, correlation)
        output_s = internal_s(output)
        family_target = quantum.family_state(output_s)
        family_rows.append({
            "input_s": s_value,
            "output_s": output_s,
            "distance_from_sigma_s_family": pointer.trace_distance(output, family_target),
            "twirled_family_residual": pointer.trace_distance(twirl(output), family_target),
        })

    repeated_rows = []
    coherent = quantum.family_state(1.0)
    recorded = np.eye(3, dtype=complex) / 3.0
    for repetitions in (0, 1, 2, 4, 8, 16, 32, 64, 128, 256):
        output = coherent if repetitions == 0 else apply_channel(
            coherent, correlation, repetitions
        )
        repeated_rows.append({
            "uses": repetitions,
            "s": internal_s(output),
            "trace_distance_to_I3_over_3": pointer.trace_distance(output, recorded),
        })

    return {
        "context": context,
        "geometry_state": geometry_name,
        "correlation_matrix": correlation,
        "minimum_correlation_eigenvalue": float(np.min(values)),
        "maximum_correlation_eigenvalue": float(np.max(values)),
        "diagonal_residual": diagonal_residual,
        "minimum_offdiagonal_modulus": min(offdiagonal),
        "maximum_offdiagonal_modulus": max(offdiagonal),
        "offdiagonal_spread": float(np.ptp(np.real(upper_pairs))),
        "superoperator_fixed_dimension": int(fixed_operator_dimension),
        "fixed_algebra": "all raw-label diagonal matrices" if fixed_operator_dimension == 3 else "larger than diagonal",
        "family_rows": family_rows,
        "repeated_use": repeated_rows,
    }


def main():
    bridge = two.bridge_data()["bridge"]
    contexts = {
        "path_010": (colored.path_observables(bridge, 3), (0, 1, 0)),
        "star_012": (colored.star_observables(bridge, 3), (0, 1, 2)),
    }
    geometry_states = {
        "maximally_mixed": np.eye(81, dtype=complex) / 81.0,
        "coherent_product": quantum.kron_power(quantum.family_state(1.0), 4),
        "generic_product": quantum.kron_power(two.generic_sigma(), 4),
    }

    rows = []
    for context, (observables, colors) in contexts.items():
        branches = {
            label: bell.branch_effects(observables, colors, 3, label)
            for label in range(3)
        }
        for geometry_name, geometry_state in geometry_states.items():
            correlation = pointer.schedule_cross_visibility(branches, geometry_state)
            rows.append(channel_row(context, geometry_name, correlation))

    minimum_correlation_eigenvalue = min(
        row["minimum_correlation_eigenvalue"] for row in rows
    )
    maximum_diagonal_residual = max(row["diagonal_residual"] for row in rows)
    maximum_contraction = max(row["maximum_offdiagonal_modulus"] for row in rows)
    minimum_contraction = min(row["minimum_offdiagonal_modulus"] for row in rows)
    fixed_dimensions = {row["superoperator_fixed_dimension"] for row in rows}

    path_rows = [row for row in rows if row["context"] == "path_010"]
    star_rows = [row for row in rows if row["context"] == "star_012"]
    maximum_path_family_escape = max(
        family["distance_from_sigma_s_family"]
        for row in path_rows for family in row["family_rows"]
    )
    maximum_star_family_escape = max(
        family["distance_from_sigma_s_family"]
        for row in star_rows for family in row["family_rows"]
    )
    maximum_twirled_family_residual = max(
        family["twirled_family_residual"]
        for row in rows for family in row["family_rows"]
    )
    maximum_star_offdiagonal_spread = max(row["offdiagonal_spread"] for row in star_rows)
    minimum_path_offdiagonal_spread = min(row["offdiagonal_spread"] for row in path_rows)
    maximum_256_distance = max(
        row["repeated_use"][-1]["trace_distance_to_I3_over_3"] for row in rows
    )

    # History K_tau is a different tensor factor.  The internal channel changes
    # neither its diagonal nor its offdiagonal coherence.
    history_factor_residual = 0.0
    history_offdiagonal_residual = 0.0
    sample_correlation = path_rows[1]["correlation_matrix"]
    for tau in (0.0, 0.25, 0.5, 0.75, 1.0):
        history = minimal.evaluation_kernel(np.ones(4), tau)
        for s_value in (1.0 / 3.0, 0.71, 1.0):
            sigma = quantum.family_state(s_value)
            output_sigma = apply_channel(sigma, sample_correlation)
            joint_after = np.kron(history, output_sigma)
            history_after = partial_trace_internal(joint_after)
            history_factor_residual = max(
                history_factor_residual, pointer.max_abs(history_after - history)
            )
            before_offdiagonal = history - np.diag(np.diag(history))
            after_offdiagonal = history_after - np.diag(np.diag(history_after))
            history_offdiagonal_residual = max(
                history_offdiagonal_residual,
                pointer.max_abs(after_offdiagonal - before_offdiagonal),
            )

    # Exact coherent-star control: all pair visibilities are 1/2 and the
    # invariant family map is s'=(1+(3s-1)/2)/3.
    coherent_star = next(
        row for row in star_rows if row["geometry_state"] == "coherent_product"
    )
    coherent_star_exact_residual = max(
        abs(coherent_star["correlation_matrix"][left, right] - 0.5)
        for left, right in itertools.combinations(range(3), 2)
    )
    coherent_star_formula_residual = max(
        abs(
            family["output_s"]
            - (1.0 + 0.5 * (3.0 * family["input_s"] - 1.0)) / 3.0
        )
        for family in coherent_star["family_rows"]
    )

    tests = {
        "every_overlap_matrix_is_a_positive_correlation_matrix": minimum_correlation_eigenvalue > -TOL and maximum_diagonal_residual < TOL,
        "every_schedule_channel_is_CPTP_unital_Schur_dephasing": minimum_correlation_eigenvalue > -TOL and maximum_diagonal_residual < TOL,
        "full_fixed_operator_algebra_is_exactly_three_dimensional_diagonal": fixed_dimensions == {3},
        "all_offdiagonal_qutrit_coherences_are_strictly_contracted": maximum_contraction < 1.0 - TOL,
        "uniform_diagonal_states_converge_to_I3_over_3_under_repetition": maximum_256_distance < 1.0e-7,
        "symmetric_star_closes_on_sigma_s_family": maximum_star_family_escape < 1.0e-8 and maximum_star_offdiagonal_spread < 1.0e-8,
        "asymmetric_path_generically_exits_sigma_s_family": maximum_path_family_escape > 0.05 and minimum_path_offdiagonal_spread > 0.1,
        "S3_twirl_returns_outputs_to_sigma_s_family_but_is_extra_operation": maximum_twirled_family_residual < TOL,
        "coherent_star_has_exact_one_half_visibility_map": max(coherent_star_exact_residual, coherent_star_formula_residual) < 1.0e-8,
        "internal_schedule_channel_leaves_history_K_tau_exactly_unchanged": max(history_factor_residual, history_offdiagonal_residual) < TOL,
    }

    payload = {
        "experiment": "fixed points and spectrum of the schedule-induced internal qutrit channel",
        "verdict": (
            "EINSELECTION ATTRACTOR PASS / UNIQUE GLOBAL STATE FAIL / TAU "
            "DELETION FAIL. Every tested schedule-use channel is the CPTP unital "
            "Schur multiplier Phi_F(sigma)=F o sigma with positive correlation "
            "matrix F, unit diagonal, and all offdiagonal moduli strictly below "
            "one. Its fixed operator algebra is exactly the three-dimensional "
            "raw-label diagonal algebra. Thus repeated use kills every raw-label "
            "coherence and sends every uniform-diagonal state, including all "
            "sigma_s, to I3/3. It does not select among arbitrary diagonal states. "
            "The symmetric star closes on the sigma_s family; the asymmetric path "
            "generates additional anisotropic coherence coordinates before they "
            "decay. An S3 twirl closes that family but is an extra operation. The "
            "history kernel K_tau is unchanged exactly because it is a separate "
            "tensor factor, so no parameter of M(s,mu,tau) is deleted by this gate."
        ),
        "analytical_classification": {
            "channel": "Phi_F(|a><b|)=F_ab |a><b|",
            "CPTP_condition": "F is positive semidefinite with F_aa=1",
            "superoperator_spectrum": "the nine entries F_ab",
            "fixed_algebra_when_all_offdiagonal_moduli_are_below_one": "C^3, the raw-label diagonal algebra",
            "uniform_diagonal_attractor": "I3/3",
            "arbitrary_state_limit": "diag(sigma), not universally I3/3",
            "time_dependent_extension": "products of the successive F_ab; coherence dies whenever every pair product tends to zero",
        },
        "channel_rows": rows,
        "summary": {
            "minimum_correlation_eigenvalue": minimum_correlation_eigenvalue,
            "minimum_offdiagonal_contraction": minimum_contraction,
            "maximum_offdiagonal_contraction": maximum_contraction,
            "fixed_operator_dimensions": sorted(fixed_dimensions),
            "maximum_path_distance_from_sigma_s_family": maximum_path_family_escape,
            "maximum_star_distance_from_sigma_s_family": maximum_star_family_escape,
            "maximum_twirled_family_residual": maximum_twirled_family_residual,
            "maximum_distance_to_I3_over_3_after_256_uses": maximum_256_distance,
            "history_K_tau_factor_residual": history_factor_residual,
            "history_K_tau_offdiagonal_residual": history_offdiagonal_residual,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "the Schur form supplies the complete superoperator spectrum and fixed algebra"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "full qutrit density matrices are compared; s alone is reported only as one projection"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN WITH SCOPE", "note": "the geometry input and inherited Lueders schedule instrument are named; S3 twirling is a control, not installed dynamics"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "asymmetric path and symmetric star separate coloring-pattern anisotropy from universal dephasing"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "contraction factors and finite-use convergence are reported rather than only the asymptotic limit"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the fixed diagonal simplex prevents the I3/3 attractor from being overclaimed as a unique vacuum"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "an offdiagonal unit eigenvalue, nonpositive F, or changed K_tau would reverse the corresponding conclusions"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "schedule_use_derives_raw_label_einselection": True,
            "schedule_use_selects_unique_qutrit_state_on_full_state_space": False,
            "schedule_use_selects_I3_over_3_within_uniform_diagonal_sector_asymptotically": True,
            "single_effective_internal_s_is_closed_on_all_supports": False,
            "symmetric_star_has_single_s_closure": True,
            "asymmetric_path_requires_full_qutrit_state_or_extra_twirl": True,
            "history_tau_is_derived_or_changed": False,
            "parameter_tau_in_M_s_mu_tau_is_deleted": False,
            "architectural_consequence": (
                "repeated classical scheduling can dynamically justify the "
                "recorded internal endpoint in the invariant sector, but it "
                "does not choose the global history evaluation state and does "
                "not remove the full diagonal boundary simplex"
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    row_table = "\n".join(
        f"| {row['context']} | {row['geometry_state']} | {row['minimum_offdiagonal_modulus']:.6f} | {row['maximum_offdiagonal_modulus']:.6f} | {row['offdiagonal_spread']:.6f} | {row['superoperator_fixed_dimension']} | {row['repeated_use'][-1]['trace_distance_to_I3_over_3']:.3e} |"
        for row in rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    markdown = rf"""# Schedule-channel fixed-point gate

## Verdict

**EINSELECTION ATTRACTOR PASS / UNIQUE GLOBAL STATE FAIL / `tau` DELETION
FAIL.**

The induced qutrit channel has the exact Schur form

\[
\Phi_F(|a\rangle\langle b|)=F_{{ab}}|a\rangle\langle b|.
\]

Every tested `F` is positive semidefinite with unit diagonal, so the channel is
CPTP and unital.  The nine matrix units are already its eigenoperators.  All
offdiagonal eigenvalues have modulus below one, while the three diagonal units
have eigenvalue one.  Therefore

```text
fixed operator algebra = all raw-label diagonal matrices = C^3.
```

Repeated schedule use kills every raw-label coherence.  It sends every state
with uniform diagonal—including all previously classified `sigma_s`—to
`I3/3`, but sends a general state to its own diagonal rather than selecting a
unique vacuum.

| support | geometry input | min `|F_ab|` | max `|F_ab|` | pair spread | fixed dim | distance to `I3/3` after 256 uses |
|---|---|---:|---:|---:|---:|---:|
{row_table}

## Symmetric versus asymmetric support

On the three-leg star, all three offdiagonal multipliers agree.  For the
coherent product they are exactly `1/2`, and the invariant family closes as

\[
s'={{1+\frac12(3s-1)\over3}}.
\]

On the path `(0,1,0)`, the three pair multipliers differ.  A generic output is
not a member of the one-parameter `sigma_s` family; the maximum trace distance
from the state inferred only from its reported `s` is
`{maximum_path_family_escape:.6f}`.  Twirling returns it to that family, but
twirling is an additional operation, not part of the colored schedule law.

Thus the fixed coloring creates transient relational anisotropy before all
coherences decay.  A single effective `s` is sufficient on symmetric supports
but not on the full append-only support category.

## Why `tau` remains free

The history evaluation kernel `K_tau` is a separate tensor factor.  Applying
the internal schedule channel leaves its complete matrix—including every
offdiagonal history entry—unchanged with residual
`{max(history_factor_residual, history_offdiagonal_residual):.3e}`.  The
schedule therefore derives an internal-qutrit einselection flow, not the
history coherence coordinate of `M(s,mu,tau)`.

## Architectural result

The useful simplification is narrower than deleting `tau`:

```text
finite schedule use       predicts an internal dephasing channel
repeated use              selects I3/3 inside the uniform-diagonal sector
arbitrary initial state   retains its diagonal probabilities
history K_tau             exactly unchanged
```

This is a real dynamical derivation of the recorded internal endpoint under
repeated scheduling, conditional on the inherited Lüders instrument.  It is
not a unique cosmological-state theorem.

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
        "fixed_operator_dimensions": sorted(fixed_dimensions),
        "offdiagonal_contraction_range": [minimum_contraction, maximum_contraction],
        "maximum_path_family_escape": maximum_path_family_escape,
        "maximum_256_distance": maximum_256_distance,
        "history_tau_residual": max(history_factor_residual, history_offdiagonal_residual),
    }), indent=2))


if __name__ == "__main__":
    main()
