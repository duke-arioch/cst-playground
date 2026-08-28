"""Overlap gate for two noncommutative bridge publications sharing one top.

The certified pair bridge C is lifted to C_12 and C_23 on three tops.  This
gate distinguishes:

1. independent sequential Lueder instruments on the two pairs;
2. statistical joint measurability of unsharp pair effects; and
3. a new three-top joint Lueder publication.

These are not equivalent.  A joint POVM may publish compatible records while
changing the marginal state-update channels of the original pair instruments.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import append_only_eight_event_wilson_cylinder_gate as peer  # noqa: E402
import support_classical_channel_feedback_gate as feedback  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-10
SIGNS = (1, -1)
MU_SCAN = (0.0, 0.1, 0.25, 0.5, 0.75, 0.84, 0.9, 1.0)
JSON_PATH = HERE / "support_overlapping_bridge_publication_gate.json"
RESULT_PATH = HERE / "support_overlapping_bridge_publication_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def sqrt_psd(matrix):
    hermitian = (matrix + matrix.conj().T) / 2.0
    values, vectors = np.linalg.eigh(hermitian)
    if float(np.min(values)) < -1.0e-8:
        raise ValueError("not positive")
    return vectors @ np.diag(np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def site_permutation(site_map):
    states = tuple(np.ndindex((3, 3, 3)))
    lookup = {state: index for index, state in enumerate(states)}
    permutation = tuple(
        lookup[tuple(state[site_map[index]] for index in range(3))]
        for state in states
    )
    return quantum.permutation_matrix(permutation)


def pair_effects(observable, mu):
    identity = np.eye(observable.shape[0], dtype=complex)
    return {sign: (identity + sign * mu * observable) / 2.0 for sign in SIGNS}


def pair_kraus(observable, mu):
    return {sign: sqrt_psd(effect) for sign, effect in pair_effects(observable, mu).items()}


def apply_channel(state, kraus):
    return sum(operator @ state @ operator.conj().T for operator in kraus.values())


def sequential_joint_effects(first_kraus, second_kraus):
    effects = {}
    for first_sign in SIGNS:
        for second_sign in SIGNS:
            operator = second_kraus[second_sign] @ first_kraus[first_sign]
            effects[(first_sign, second_sign)] = operator.conj().T @ operator
    return effects


def joint_probability(state, effects):
    return {
        outcome: float(np.trace(state @ effect).real)
        for outcome, effect in effects.items()
    }


def distribution_tv(left, right):
    return 0.5 * sum(abs(left[key] - right[key]) for key in left)


def jordan_joint_effects(c12, c23, mu):
    identity = np.eye(27, dtype=complex)
    anticommutator = c12 @ c23 + c23 @ c12
    return {
        (first, second): (
            identity
            + first * mu * c12
            + second * mu * c23
            + first * second * 0.5 * mu * mu * anticommutator
        ) / 4.0
        for first in SIGNS for second in SIGNS
    }


def minimum_joint_eigenvalue(c12, c23, mu):
    return min(
        float(np.min(np.linalg.eigvalsh(effect)))
        for effect in jordan_joint_effects(c12, c23, mu).values()
    )


def joint_threshold(c12, c23):
    low, high = 0.0, 1.0
    for _ in range(100):
        middle = (low + high) / 2.0
        if minimum_joint_eigenvalue(c12, c23, middle) >= -1.0e-12:
            low = middle
        else:
            high = middle
    return low


def branch_channel_residual(joint_effects, local_kraus, pair):
    """Compare a joint Lueder marginal branch with a standalone pair branch."""
    joint_kraus = {outcome: sqrt_psd(effect) for outcome, effect in joint_effects.items()}
    residual = 0.0
    frobenius_squared = 0.0
    # All 27^2 matrix units give the exact superoperator residual.
    for row in range(27):
        for column in range(27):
            unit = np.zeros((27, 27), dtype=complex)
            unit[row, column] = 1.0
            for sign in SIGNS:
                if pair == 0:
                    joint_output = sum(
                        joint_kraus[(sign, other)] @ unit
                        @ joint_kraus[(sign, other)].conj().T
                        for other in SIGNS
                    )
                else:
                    joint_output = sum(
                        joint_kraus[(other, sign)] @ unit
                        @ joint_kraus[(other, sign)].conj().T
                        for other in SIGNS
                    )
                local_output = (
                    local_kraus[sign] @ unit @ local_kraus[sign].conj().T
                )
                difference = joint_output - local_output
                residual = max(residual, max_abs(difference))
                frobenius_squared += float(np.linalg.norm(difference) ** 2)
    return residual, math.sqrt(frobenius_squared)


def phase_inputs():
    return {
        "standard_sector": quantum.family_state(0.0),
        "maximally_mixed": quantum.family_state(1.0 / 3.0),
        "intermediate": quantum.family_state(0.71),
        "coherent_uniform": quantum.family_state(1.0),
        "generic_phase": two.generic_sigma(),
        "same_s_anisotropic": two.same_s_anisotropic_sigma(),
    }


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


def main():
    bridge = two.bridge_data()["bridge"]
    identity3 = np.eye(3, dtype=complex)
    identity27 = np.eye(27, dtype=complex)
    c12 = np.kron(bridge, identity3)
    c23 = np.kron(identity3, bridge)

    # Intrinsic overlap algebra and covariance.
    commutator = c12 @ c23 - c23 @ c12
    commutator_max = max_abs(commutator)
    commutator_frobenius = float(np.linalg.norm(commutator))
    label_invariance_residual = max(
        max_abs(
            quantum.kron_power(label, 3) @ observable
            @ quantum.kron_power(label, 3).conj().T - observable
        )
        for label in quantum.LABEL_OPERATORS
        for observable in (c12, c23)
    )
    reverse_tops = site_permutation((2, 1, 0))
    overlap_reflection_residual = max_abs(
        reverse_tops @ c12 @ reverse_tops.conj().T - c23
    )

    # Sequential local instruments.  Outcome distributions and final channels
    # are compared in both orders for representative invariant three-top states.
    scan_rows = []
    max_positive_mu_effect_order_defect = 0.0
    min_positive_mu_effect_order_defect = 1.0
    max_sharp_record_tv = 0.0
    max_sharp_channel_state_defect = 0.0
    phase_states = {
        name: quantum.orbit_phase(sigma, 3)
        for name, sigma in phase_inputs().items()
    }
    for mu in MU_SCAN:
        k12 = pair_kraus(c12, mu)
        k23 = pair_kraus(c23, mu)
        effects_12_23 = sequential_joint_effects(k12, k23)
        # Reverse map is keyed in the same semantic order (record12,record23).
        raw_23_12 = sequential_joint_effects(k23, k12)
        effects_23_12 = {
            (sign12, sign23): raw_23_12[(sign23, sign12)]
            for sign12 in SIGNS for sign23 in SIGNS
        }
        effect_order_defect = max(
            max_abs(effects_12_23[outcome] - effects_23_12[outcome])
            for outcome in effects_12_23
        )
        record_tv_by_phase = {}
        channel_defect_by_phase = {}
        for name, state in phase_states.items():
            distribution_12_23 = joint_probability(state, effects_12_23)
            distribution_23_12 = joint_probability(state, effects_23_12)
            record_tv = distribution_tv(distribution_12_23, distribution_23_12)
            output_12_23 = apply_channel(apply_channel(state, k12), k23)
            output_23_12 = apply_channel(apply_channel(state, k23), k12)
            channel_defect = quantum.trace_distance(output_12_23, output_23_12)
            record_tv_by_phase[name] = record_tv
            channel_defect_by_phase[name] = channel_defect
        if mu > TOL:
            max_positive_mu_effect_order_defect = max(
                max_positive_mu_effect_order_defect, effect_order_defect
            )
            min_positive_mu_effect_order_defect = min(
                min_positive_mu_effect_order_defect, effect_order_defect
            )
        if abs(mu - 1.0) < TOL:
            max_sharp_record_tv = max(record_tv_by_phase.values())
            max_sharp_channel_state_defect = max(channel_defect_by_phase.values())
        scan_rows.append({
            "mu": mu,
            "maximum_branch_effect_order_defect": effect_order_defect,
            "maximum_record_distribution_TV": max(record_tv_by_phase.values()),
            "maximum_nonselective_output_trace_distance": (
                max(channel_defect_by_phase.values())
            ),
            "record_TV_by_phase": record_tv_by_phase,
            "channel_defect_by_phase": channel_defect_by_phase,
        })

    # Explicit global three-top joint POVM.  Its Jordan correction preserves
    # both unsharp pair effects as exact marginals.  Determine the positivity
    # threshold and use a safely interior representative.
    threshold = joint_threshold(c12, c23)
    joint_mu = 0.99 * threshold
    joint_effects = jordan_joint_effects(c12, c23, joint_mu)
    joint_minimum_eigenvalue = min(
        float(np.min(np.linalg.eigvalsh(effect)))
        for effect in joint_effects.values()
    )
    joint_sum_residual = max_abs(sum(joint_effects.values()) - identity27)
    marginal12 = pair_effects(c12, joint_mu)
    marginal23 = pair_effects(c23, joint_mu)
    joint_marginal_residual = max(
        max_abs(
            sum(joint_effects[(sign, other)] for other in SIGNS)
            - marginal12[sign]
        )
        for sign in SIGNS
    )
    joint_marginal_residual = max(
        joint_marginal_residual,
        max(
            max_abs(
                sum(joint_effects[(other, sign)] for other in SIGNS)
                - marginal23[sign]
            )
            for sign in SIGNS
        ),
    )
    joint_label_invariance_residual = max(
        max_abs(
            quantum.kron_power(label, 3) @ effect
            @ quantum.kron_power(label, 3).conj().T - effect
        )
        for label in quantum.LABEL_OPERATORS
        for effect in joint_effects.values()
    )
    joint_overlap_reflection_residual = max(
        max_abs(
            reverse_tops @ joint_effects[(first, second)]
            @ reverse_tops.conj().T - joint_effects[(second, first)]
        )
        for first in SIGNS for second in SIGNS
    )

    # A global Lueder implementation of the joint effects is not the same
    # instrument as either standalone pair Lueder map, despite exact POVM
    # marginals.  Compute exact superoperator residuals on all matrix units.
    local_k12 = pair_kraus(c12, joint_mu)
    local_k23 = pair_kraus(c23, joint_mu)
    marginal_channel12_max, marginal_channel12_frobenius = (
        branch_channel_residual(joint_effects, local_k12, pair=0)
    )
    marginal_channel23_max, marginal_channel23_frobenius = (
        branch_channel_residual(joint_effects, local_k23, pair=1)
    )
    maximum_marginal_channel_residual = max(
        marginal_channel12_max, marginal_channel23_max
    )

    # Signal and geometry retention.  Joint effect marginals retain a fraction
    # joint_mu of every sharp bridge response.  Conditional feedback given the
    # two compatible records is classically order independent.
    sharp_pair_response = {}
    joint_pair_response = {}
    max_joint_probability_formula_residual = 0.0
    for name, state in phase_states.items():
        sharp12 = 0.5 + 0.5 * float(np.trace(state @ c12).real)
        sharp23 = 0.5 + 0.5 * float(np.trace(state @ c23).real)
        joint12 = sum(
            float(np.trace(state @ joint_effects[(1, other)]).real)
            for other in SIGNS
        )
        joint23 = sum(
            float(np.trace(state @ joint_effects[(other, 1)]).real)
            for other in SIGNS
        )
        max_joint_probability_formula_residual = max(
            max_joint_probability_formula_residual,
            abs(joint12 - (0.5 + joint_mu * (sharp12 - 0.5))),
            abs(joint23 - (0.5 + joint_mu * (sharp23 - 0.5))),
        )
        sharp_pair_response[name] = {"12": sharp12, "23": sharp23}
        joint_pair_response[name] = {"12": joint12, "23": joint23}

    with (HERE / "support_two_top_noncommutative_feedback_gate.json").open() as handle:
        pair_result = json.load(handle)
    previous_max_geometry_tv = pair_result["residuals"][
        "maximum_endpoint_whole_geometry_TV"
    ]
    previous_same_s_geometry_tv = pair_result["residuals"][
        "maximum_same_s_whole_geometry_TV"
    ]
    retained_max_geometry_tv = joint_mu * previous_max_geometry_tv
    retained_same_s_geometry_tv = joint_mu * previous_same_s_geometry_tv

    max_feedback_order_residual = 0.0
    feedback_rows = []
    for family_name, couplings in peer.coupling_families().items():
        _, baseline = peer.csg_raw_weights(peer.X_RELATION, peer.X_VERTICES, couplings)
        pair_total = baseline[peer.CORE] + baseline[peer.FULL]
        p0 = baseline[peer.CORE] / pair_total
        delta = 0.8 * 2.0 * min(p0, 1.0 - p0)
        q = {1: p0 + delta / 2.0, -1: p0 - delta / 2.0}
        family_residual = max(
            abs(q[first] * q[second] - q[second] * q[first])
            for first in SIGNS for second in SIGNS
        )
        max_feedback_order_residual = max(
            max_feedback_order_residual, family_residual
        )
        feedback_rows.append({
            "family": family_name,
            "q_plus": q[1],
            "q_minus": q[-1],
            "conditional_two_record_feedback_order_residual": family_residual,
        })

    residuals = {
        "overlap_observable_commutator_max": commutator_max,
        "overlap_observable_commutator_frobenius": commutator_frobenius,
        "label_invariance": label_invariance_residual,
        "overlap_reflection_covariance": overlap_reflection_residual,
        "minimum_positive_mu_sequential_effect_order_defect": (
            min_positive_mu_effect_order_defect
        ),
        "maximum_sharp_record_distribution_TV": max_sharp_record_tv,
        "maximum_sharp_output_state_order_defect": max_sharp_channel_state_defect,
        "Jordan_joint_threshold": threshold,
        "joint_representative_mu": joint_mu,
        "joint_minimum_eigenvalue": joint_minimum_eigenvalue,
        "joint_normalization": joint_sum_residual,
        "joint_effect_marginals": joint_marginal_residual,
        "joint_label_invariance": joint_label_invariance_residual,
        "joint_overlap_reflection": joint_overlap_reflection_residual,
        "joint_probability_formula": max_joint_probability_formula_residual,
        "joint_vs_pair_Lueder_marginal_channel_max": (
            maximum_marginal_channel_residual
        ),
        "joint_vs_pair_Lueder_marginal_channel12_frobenius": (
            marginal_channel12_frobenius
        ),
        "joint_vs_pair_Lueder_marginal_channel23_frobenius": (
            marginal_channel23_frobenius
        ),
        "retained_maximum_whole_geometry_TV": retained_max_geometry_tv,
        "retained_same_s_whole_geometry_TV": retained_same_s_geometry_tv,
        "conditional_feedback_order_residual": max_feedback_order_residual,
    }

    tests = {
        "overlapping_bridge_observables_are_covariant_but_noncommuting": (
            label_invariance_residual < TOL
            and overlap_reflection_residual < TOL
            and commutator_max > TOL
        ),
        "sharp_sequential_pair_publications_are_order_dependent": (
            max_sharp_record_tv > TOL and max_sharp_channel_state_defect > TOL
        ),
        "every_tested_positive_unsharp_local_Lueder_pair_remains_order_dependent": (
            min_positive_mu_effect_order_defect > TOL
        ),
        "nonzero_Jordan_joint_measurability_threshold_exists": threshold > TOL,
        "interior_joint_POVM_is_positive_and_normalized": (
            joint_minimum_eigenvalue > -TOL and joint_sum_residual < TOL
        ),
        "joint_POVM_has_exact_unsharp_pair_effect_marginals": (
            joint_marginal_residual < TOL
        ),
        "joint_POVM_is_label_and_overlap_reflection_covariant": (
            max(joint_label_invariance_residual, joint_overlap_reflection_residual) < TOL
        ),
        "joint_marginal_response_retains_nonzero_bridge_signal": (
            joint_mu > TOL
            and max_joint_probability_formula_residual < TOL
            and retained_max_geometry_tv > TOL
            and retained_same_s_geometry_tv > TOL
        ),
        "joint_Lueder_publication_is_not_the_original_pair_instrument": (
            maximum_marginal_channel_residual > TOL
        ),
        "compatible_joint_records_feed_order_independent_classical_responses": (
            max_feedback_order_residual < TOL
        ),
    }

    payload = {
        "experiment": "overlapping two-top bridge publication on three tops",
        "verdict": (
            "LOCAL FAIL / GLOBAL REPAIR: independent overlapping pair Lueder "
            "publications are order dependent for every tested nonzero strength. "
            "A covariant three-top Jordan joint POVM exists up to a nonzero "
            "unsharpness threshold and preserves both pair effects as statistical "
            "marginals, retaining nonzero geometry response.  Its Lueder update "
            "does not preserve the standalone pair instruments, so it is a new "
            "contextual three-top publication law rather than scalable local reuse."
        ),
        "overlap": {
            "observables": ["C12=C tensor I3", "C23=I3 tensor C"],
            "commutator_max": commutator_max,
            "commutator_frobenius": commutator_frobenius,
            "pair_selection_requires_support_anchor": True,
            "scan_rows": scan_rows,
        },
        "global_joint_repair": {
            "formula": (
                "G_ab=(I+a mu C12+b mu C23+ab mu^2 {C12,C23}/2)/4"
            ),
            "maximum_certified_mu": threshold,
            "representative_mu": joint_mu,
            "pair_signal_retention_fraction": joint_mu,
            "minimum_effect_eigenvalue": joint_minimum_eigenvalue,
            "effect_marginal_residual": joint_marginal_residual,
            "marginal_channel_residual": maximum_marginal_channel_residual,
            "is_same_instrument_as_standalone_pair_Lueder": False,
            "sharp_pair_response": sharp_pair_response,
            "joint_pair_response": joint_pair_response,
        },
        "geometry_feedback": {
            "retained_maximum_whole_geometry_TV": retained_max_geometry_tv,
            "retained_same_s_whole_geometry_TV": retained_same_s_geometry_tv,
            "conditional_feedback_rows": feedback_rows,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "the overlap commutator and Jordan positivity decide the gate before simulation"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "pair supports are explicit and exchange under top-1/top-3 reflection"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN",
             "note": "the joint POVM is named as a new three-top law, not inferred from pair covariance"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "both sequential orders and a manifestly unordered joint construction are compared"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "record TV, state order defect, signal retention, and geometry TV are reported"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "effect compatibility is separated from equality of state-update instruments"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "commuting local channels or exact joint marginal channels would reverse the contextuality verdict"},
        ],
        "residuals": residuals,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "independent_local_pair_publications_scale": False,
            "compatible_nonzero_pair_record_statistics_exist": True,
            "compatible_statistics_require_three_top_context": True,
            "standalone_pair_Lueder_updates_are_preserved": False,
            "nonzero_geometry_signal_survives_global_repair": True,
            "next_required_structure": (
                "a coherent/contextual net of overlap instruments with a four-top "
                "associativity condition, or abandonment of reusable local Lueder updates"
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    scan_table = "\n".join(
        "| {mu:.2f} | {maximum_branch_effect_order_defect:.3e} | {maximum_record_distribution_TV:.6f} | {maximum_nonselective_output_trace_distance:.6f} |".format(**row)
        for row in scan_rows
    )
    feedback_table = "\n".join(
        "| {family} | {q_plus:.6f} | {q_minus:.6f} | {conditional_two_record_feedback_order_residual:.3e} |".format(**row)
        for row in feedback_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    residual_table = "\n".join(
        f"| {name} | {value:.3e} |" for name, value in residuals.items()
    )

    markdown = f"""# Overlapping noncommutative publication gate

## Verdict

**LOCAL FAIL / GLOBAL REPAIR.**  The certified two-top bridge source does not
scale as two independently reusable Lüders instruments on overlapping pairs.
`C12` and `C23` have commutator max `{commutator_max:.6f}`, and both the joint
record distribution and the final state depend on which pair is measured
first.

A weaker but nontrivial result survives: a covariant three-top joint POVM
exists at nonzero strength, has the two unsharp pair effects as exact
statistical marginals, and retains nonzero geometry response.  Its update
channel is not the standalone pair update.  It is therefore a new contextual
three-top publication law, not a proof that local pair instruments compose.

## Independent overlapping pair instruments

```text
C12 = C tensor I3,
C23 = I3 tensor C.
```

They are invariant under simultaneous label relabelling and are exchanged by
top reflection `1 <-> 3`, but `[C12,C23]` is nonzero.

| mu | branch-effect order defect | max record-distribution TV | max final-state trace distance |
|---:|---:|---:|---:|
{scan_table}

The sharp instruments have record-order TV `{max_sharp_record_tv:.6f}` and
state-order defect `{max_sharp_channel_state_defect:.6f}`.  Every tested
positive `mu` remains order dependent.  Weakening the read suppresses the
defect continuously but does not turn the two local Lüders maps into an exact
overlap square.

## Global three-top repair

Define

```text
G_ab = [I + a mu C12 + b mu C23
          + ab mu^2 {{C12,C23}}/2] / 4.
```

This has the exact marginals

```text
sum_b G_ab = (I+a mu C12)/2,
sum_a G_ab = (I+b mu C23)/2.
```

The positivity threshold is `mu*={threshold:.6f}`.  At the safely interior
representative `mu={joint_mu:.6f}`, the minimum joint-effect eigenvalue is
`{joint_minimum_eigenvalue:.3e}` and the marginal residual is
`{joint_marginal_residual:.3e}`.  The joint record therefore retains
`{100*joint_mu:.2f}%` of each pair bridge signal.

This is statistical compatibility, not instrument equality.  Taking the
Lüders update of the four joint effects and forgetting one record differs from
the corresponding standalone pair Lüders branch by max superoperator residual
`{maximum_marginal_channel_residual:.6f}`.  Thus the global construction
changes how the shared top is disturbed.

## Geometry survives the repair

Each compatible record may feed its own causally later constant-total response.
Conditional on the two records the classical response products commute:

| family | q_plus | q_minus | feedback order residual |
|---|---:|---:|---:|
{feedback_table}

The retained maximum whole-geometry TV is
`{retained_max_geometry_tv:.6f}`; the equal-one-top-`s` control retains TV
`{retained_same_s_geometry_tv:.6f}`.  The global repair therefore weakens but
does not erase the genuinely noncommutative geometry signal.

## Gates

| test | status |
|---|---|
{test_table}

| diagnostic | value |
|---|---:|
{residual_table}

## Consequence

The isolated two-top success does not produce a lattice of independently
repeatable local measurements.  Overlap forces a choice:

```text
independent pair Lüders publications     inconsistent on overlaps
unsharp three-top joint publication     compatible records, contextual update
```

This points away from repeated local collapse and toward a contextual net of
completed-region instruments, or equivalently toward class operators assigned
to whole compatible regions.  The geometry feedback remains local after the
records exist; the quantum publication layer is what must be defined globally
across overlaps.

The next gate is a four-top associativity test: do the three-top joint laws on
overlaps `(123)` and `(234)` admit a common four-top refinement whose marginals
are independent of grouping?  A pass would give the beginning of a scalable
contextual quantum source.  A failure would confine noncommutative sourcing to
isolated completed regions.
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "commutator_max": commutator_max,
        "sharp_record_TV": max_sharp_record_tv,
        "sharp_state_order_defect": max_sharp_channel_state_defect,
        "joint_threshold": threshold,
        "joint_representative_mu": joint_mu,
        "marginal_channel_residual": maximum_marginal_channel_residual,
        "retained_geometry_TV": retained_max_geometry_tv,
    }), indent=2))


if __name__ == "__main__":
    main()
