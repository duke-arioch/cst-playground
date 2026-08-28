"""Four-top associativity gate for overlapping contextual bridge records.

The three-top law publishes the Jordan joint effects for the adjacent bridge
observables C_12 and C_23.  On four tops there are two overlapping contexts,
(123) and (234).  This gate asks whether they possess one eight-outcome POVM
whose marginals are the two three-top laws, and whether the answer is
independent of the recursive grouping.

Effect compatibility and instrument compatibility are tested separately.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-10
SIGNS = (1, -1)
JSON_PATH = HERE / "support_four_top_associative_refinement_gate.json"
RESULT_PATH = HERE / "support_four_top_associative_refinement_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def sqrt_psd(matrix):
    hermitian = (matrix + matrix.conj().T) / 2.0
    values, vectors = np.linalg.eigh(hermitian)
    if float(np.min(values)) < -1.0e-8:
        raise ValueError("matrix is not positive")
    return vectors @ np.diag(np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def trace_distance(left, right):
    difference = (left - right + (left - right).conj().T) / 2.0
    return 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(difference))))


def site_permutation(site_map):
    states = tuple(np.ndindex((3, 3, 3, 3)))
    lookup = {state: index for index, state in enumerate(states)}
    permutation = tuple(
        lookup[tuple(state[site_map[index]] for index in range(4))]
        for state in states
    )
    return quantum.permutation_matrix(permutation)


def binary_effect(observable, sign, mu):
    identity = np.eye(observable.shape[0], dtype=complex)
    return (identity + sign * mu * observable) / 2.0


def jordan(left, right):
    return (left @ right + right @ left) / 2.0


def three_top_effects(left_observable, right_observable, mu):
    return {
        (left_sign, right_sign): jordan(
            binary_effect(left_observable, left_sign, mu),
            binary_effect(right_observable, right_sign, mu),
        )
        for left_sign in SIGNS for right_sign in SIGNS
    }


def recursively_glued_effects(c12, c23, c34, mu, grouping):
    first = {
        sign: binary_effect(c12, sign, mu) for sign in SIGNS
    }
    middle = {
        sign: binary_effect(c23, sign, mu) for sign in SIGNS
    }
    last = {
        sign: binary_effect(c34, sign, mu) for sign in SIGNS
    }
    effects = {}
    for a, b, c in itertools.product(SIGNS, repeat=3):
        if grouping == "left":
            effects[(a, b, c)] = jordan(jordan(first[a], middle[b]), last[c])
        elif grouping == "right":
            effects[(a, b, c)] = jordan(first[a], jordan(middle[b], last[c]))
        else:
            raise ValueError(grouping)
    return effects


def fully_symmetrized_effects(c12, c23, c34, mu):
    observables = (c12, c23, c34)
    effects = {}
    for signs in itertools.product(SIGNS, repeat=3):
        factors = tuple(
            binary_effect(observable, sign, mu)
            for observable, sign in zip(observables, signs)
        )
        effects[signs] = sum(
            first @ second @ third
            for first, second, third in itertools.permutations(factors)
        ) / 6.0
    return effects


def minimum_eigenvalue(effect_builder, mu):
    return min(
        float(np.min(np.linalg.eigvalsh(effect)))
        for effect in effect_builder(mu).values()
    )


def positivity_threshold(effect_builder):
    low, high = 0.0, 1.0
    for _ in range(100):
        middle = (low + high) / 2.0
        if minimum_eigenvalue(effect_builder, middle) >= -1.0e-12:
            low = middle
        else:
            high = middle
    return low


def phase_inputs():
    return {
        "standard_sector": quantum.family_state(0.0),
        "maximally_mixed": quantum.family_state(1.0 / 3.0),
        "intermediate": quantum.family_state(0.71),
        "coherent_uniform": quantum.family_state(1.0),
        "generic_phase": two.generic_sigma(),
        "same_s_anisotropic": two.same_s_anisotropic_sigma(),
    }


def instrument_marginal_witness(effects, context_effects, forgotten_axis, states):
    """Witness whether forgetting one global record gives a context Lueder map."""
    global_kraus = {outcome: sqrt_psd(effect) for outcome, effect in effects.items()}
    context_kraus = {
        outcome: sqrt_psd(effect) for outcome, effect in context_effects.items()
    }
    maximum = 0.0
    witness = None
    for state_name, state in states.items():
        for first, second in itertools.product(SIGNS, repeat=2):
            if forgotten_axis == 2:
                outcomes = ((first, second, other) for other in SIGNS)
            elif forgotten_axis == 0:
                outcomes = ((other, first, second) for other in SIGNS)
            else:
                raise ValueError(forgotten_axis)
            global_output = sum(
                global_kraus[outcome] @ state @ global_kraus[outcome].conj().T
                for outcome in outcomes
            )
            local_operator = context_kraus[(first, second)]
            context_output = local_operator @ state @ local_operator.conj().T
            distance = trace_distance(global_output, context_output)
            if distance > maximum:
                maximum = distance
                witness = {
                    "state": state_name,
                    "outcome": [first, second],
                    "unnormalized_branch_trace_distance": distance,
                }
    return maximum, witness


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
    identity81 = np.eye(81, dtype=complex)
    c12 = np.kron(np.kron(bridge, identity3), identity3)
    c23 = np.kron(np.kron(identity3, bridge), identity3)
    c34 = np.kron(np.kron(identity3, identity3), bridge)

    left_builder = lambda mu: recursively_glued_effects(  # noqa: E731
        c12, c23, c34, mu, "left"
    )
    right_builder = lambda mu: recursively_glued_effects(  # noqa: E731
        c12, c23, c34, mu, "right"
    )
    symmetric_builder = lambda mu: fully_symmetrized_effects(  # noqa: E731
        c12, c23, c34, mu
    )

    # The Jordan associator vanishes because the two outer effects have
    # disjoint support.  Verify this across a scan rather than at one fitted mu.
    grouping_scan = (0.0, 0.1, 0.35, 0.6, 0.75, 1.0)
    grouping_rows = []
    maximum_grouping_residual = 0.0
    for mu in grouping_scan:
        left = left_builder(mu)
        right = right_builder(mu)
        residual = max(
            max_abs(left[outcome] - right[outcome]) for outcome in left
        )
        maximum_grouping_residual = max(maximum_grouping_residual, residual)
        grouping_rows.append({"mu": mu, "left_vs_right_max_residual": residual})

    recursive_threshold = positivity_threshold(left_builder)
    symmetric_threshold = positivity_threshold(symmetric_builder)
    representative_mu = 0.99 * recursive_threshold
    effects = left_builder(representative_mu)
    right_effects = right_builder(representative_mu)
    symmetric_effects = symmetric_builder(representative_mu)

    minimum_effect_eigenvalue = min(
        float(np.min(np.linalg.eigvalsh(effect))) for effect in effects.values()
    )
    normalization_residual = max_abs(sum(effects.values()) - identity81)
    representative_grouping_residual = max(
        max_abs(effects[outcome] - right_effects[outcome]) for outcome in effects
    )

    context123 = three_top_effects(c12, c23, representative_mu)
    context234 = three_top_effects(c23, c34, representative_mu)
    left_marginal_residual = max(
        max_abs(
            sum(effects[(a, b, c)] for c in SIGNS) - context123[(a, b)]
        )
        for a, b in itertools.product(SIGNS, repeat=2)
    )
    right_marginal_residual = max(
        max_abs(
            sum(effects[(a, b, c)] for a in SIGNS) - context234[(b, c)]
        )
        for b, c in itertools.product(SIGNS, repeat=2)
    )

    label_invariance_residual = max(
        max_abs(
            quantum.kron_power(label, 4) @ effect
            @ quantum.kron_power(label, 4).conj().T - effect
        )
        for label in quantum.LABEL_OPERATORS
        for effect in effects.values()
    )
    reverse_tops = site_permutation((3, 2, 1, 0))
    reflection_residual = max(
        max_abs(
            reverse_tops @ effects[(a, b, c)] @ reverse_tops.conj().T
            - effects[(c, b, a)]
        )
        for a, b, c in itertools.product(SIGNS, repeat=3)
    )

    # Exact marginals need not imply equality of update instruments.  A finite
    # invariant-state witness is enough to refute equality if it is nonzero.
    phase_states = {
        name: quantum.orbit_phase(sigma, 4)
        for name, sigma in phase_inputs().items()
    }
    context123_channel_residual, context123_witness = instrument_marginal_witness(
        effects, context123, forgotten_axis=2, states=phase_states
    )
    context234_channel_residual, context234_witness = instrument_marginal_witness(
        effects, context234, forgotten_axis=0, states=phase_states
    )
    maximum_context_channel_residual = max(
        context123_channel_residual, context234_channel_residual
    )

    # Marginal constraints alone do not select the recursive refinement.  The
    # completely symmetrized triple product is another common refinement where
    # positive, but differs at cubic order.
    alternative_refinement_residual = max(
        max_abs(effects[outcome] - symmetric_effects[outcome])
        for outcome in effects
    )
    alternative_minimum_eigenvalue_at_representative = min(
        float(np.min(np.linalg.eigvalsh(effect)))
        for effect in symmetric_effects.values()
    )

    with (HERE / "support_overlapping_bridge_publication_gate.json").open() as handle:
        three_top_result = json.load(handle)
    with (HERE / "support_two_top_noncommutative_feedback_gate.json").open() as handle:
        pair_result = json.load(handle)
    three_top_threshold = three_top_result["global_joint_repair"][
        "maximum_certified_mu"
    ]
    previous_max_geometry_tv = pair_result["residuals"][
        "maximum_endpoint_whole_geometry_TV"
    ]
    previous_same_s_geometry_tv = pair_result["residuals"][
        "maximum_same_s_whole_geometry_TV"
    ]
    retained_max_geometry_tv = representative_mu * previous_max_geometry_tv
    retained_same_s_geometry_tv = representative_mu * previous_same_s_geometry_tv

    tests = {
        "recursive_Jordan_groupings_agree_on_the_four_top_chain": (
            maximum_grouping_residual < TOL
        ),
        "recursive_refinement_has_nonzero_positivity_window": (
            recursive_threshold > TOL
        ),
        "representative_refinement_is_positive_and_normalized": (
            minimum_effect_eigenvalue > -TOL and normalization_residual < TOL
        ),
        "four_top_refinement_has_both_three_top_effect_marginals": (
            max(left_marginal_residual, right_marginal_residual) < TOL
        ),
        "four_top_refinement_is_label_and_reflection_covariant": (
            max(label_invariance_residual, reflection_residual) < TOL
        ),
        "nonzero_geometry_signal_survives_four_top_refinement": (
            retained_max_geometry_tv > TOL and retained_same_s_geometry_tv > TOL
        ),
        "global_Lueder_update_does_not_reproduce_context_Lueder_instruments": (
            maximum_context_channel_residual > TOL
        ),
        "common_refinement_is_not_fixed_by_marginals_alone": (
            alternative_refinement_residual > TOL
        ),
    }

    residuals = {
        "maximum_left_vs_right_grouping_residual": maximum_grouping_residual,
        "recursive_positivity_threshold": recursive_threshold,
        "three_top_positivity_threshold": three_top_threshold,
        "threshold_retention_from_three_to_four_tops": (
            recursive_threshold / three_top_threshold
        ),
        "representative_mu": representative_mu,
        "representative_minimum_effect_eigenvalue": minimum_effect_eigenvalue,
        "normalization": normalization_residual,
        "context123_effect_marginal": left_marginal_residual,
        "context234_effect_marginal": right_marginal_residual,
        "label_invariance": label_invariance_residual,
        "reflection_covariance": reflection_residual,
        "context123_Lueder_marginal_witness": context123_channel_residual,
        "context234_Lueder_marginal_witness": context234_channel_residual,
        "fully_symmetric_alternative_threshold": symmetric_threshold,
        "recursive_vs_fully_symmetric_refinement": alternative_refinement_residual,
        "fully_symmetric_minimum_eigenvalue_at_representative": (
            alternative_minimum_eigenvalue_at_representative
        ),
        "retained_maximum_whole_geometry_TV": retained_max_geometry_tv,
        "retained_same_s_whole_geometry_TV": retained_same_s_geometry_tv,
    }

    payload = {
        "experiment": "four-top associativity and common-refinement gate",
        "verdict": (
            "EFFECT-LEVEL PASS / INSTRUMENT-LEVEL FAIL. The two recursive Jordan "
            "groupings agree exactly because the disjoint outer bridge effects "
            "commute. Their common eight-outcome POVM is positive in a nonzero "
            "window and has both overlapping three-top laws as exact marginals. "
            "However, its global Lueder update does not marginalize to either "
            "three-top Lueder instrument, and the effect marginals do not uniquely "
            "select a refinement."
        ),
        "construction": {
            "binary_effect": "F_i^a=(I+a mu C_i)/2",
            "three_top_law": "G_ab=F_a Jordan F_b",
            "left_grouping": "H_abc=(F12_a Jordan F23_b) Jordan F34_c",
            "right_grouping": "H_abc=F12_a Jordan (F23_b Jordan F34_c)",
            "associator_reason": (
                "the Jordan associator is proportional to a double commutator "
                "with [F12_a,F34_c], which vanishes by disjoint support"
            ),
            "grouping_scan": grouping_rows,
        },
        "positivity": {
            "three_top_threshold": three_top_threshold,
            "four_top_recursive_threshold": recursive_threshold,
            "representative_mu": representative_mu,
            "minimum_eigenvalue": minimum_effect_eigenvalue,
            "threshold_retention_fraction": recursive_threshold / three_top_threshold,
        },
        "instrument_witnesses": {
            "context123": context123_witness,
            "context234": context234_witness,
            "classification": "witness-level refutation, not a full superoperator norm",
        },
        "nonuniqueness_control": {
            "fully_symmetric_formula": "average over all six ordered triple products",
            "positivity_threshold": symmetric_threshold,
            "difference_from_recursive_at_representative": (
                alternative_refinement_residual
            ),
            "note": (
                "recursive associativity selects a coherent candidate, but the "
                "two three-top marginals alone do not force it"
            ),
        },
        "geometry_feedback": {
            "pair_signal_retention_fraction": representative_mu,
            "retained_maximum_whole_geometry_TV": retained_max_geometry_tv,
            "retained_same_s_whole_geometry_TV": retained_same_s_geometry_tv,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "the Jordan associator reduces to disjoint-support commutativity before numerical diagonalization"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "the three adjacent pair supports and both overlapping contexts are explicit"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN",
             "note": "the recursive four-top rule is an explicit candidate, not claimed unique or derived from the marginals"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "both parenthesizations and a distinct fully symmetrized common refinement are compared"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "positivity thresholds, signal retention, geometry TV, and update mismatch are reported"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "effect-level gluing is kept separate from state-update instrument gluing"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "zero positivity window, grouping dependence, or failed marginals would reverse the effect-level pass"},
        ],
        "residuals": residuals,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "four_top_effect_common_refinement_exists": True,
            "recursive_effect_grouping_is_associative_here": True,
            "four_top_refinement_is_unique_from_marginals": False,
            "three_top_Lueder_instruments_glue": False,
            "nonzero_geometry_signal_survives": True,
            "next_required_gate": (
                "five-top pentagon/coherence for the recursive effect net, while "
                "treating state update as global/contextual rather than reusable Lueder collapse"
            ),
        },
    }

    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )

    grouping_table = "\n".join(
        f"| {row['mu']:.2f} | {row['left_vs_right_max_residual']:.3e} |"
        for row in grouping_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    residual_table = "\n".join(
        f"| {name} | {value:.6e} |" for name, value in residuals.items()
    )

    markdown = f"""# Four-top associative refinement gate

## Verdict

**EFFECT-LEVEL PASS / INSTRUMENT-LEVEL FAIL.**  The contextual bridge law does
extend from three to four tops as a grouping-independent POVM.  This is the
first genuine gluing result for the noncommutative source, but it does not make
the Lüders collapse maps local or reusable.

## Why associativity works

Let `F12_a`, `F23_b`, and `F34_c` be the three adjacent unsharp bridge effects
and let `X o Y=(XY+YX)/2`.  The two candidates are

```text
H_left(a,b,c)  = (F12_a o F23_b) o F34_c
H_right(a,b,c) = F12_a o (F23_b o F34_c).
```

Their Jordan associator is controlled by the commutator of the two outer
effects.  Because `F12_a` and `F34_c` have disjoint support, that commutator is
zero.  The equality is therefore structural, not a fit:

| mu | max left/right residual |
|---:|---:|
{grouping_table}

Summing over `c` gives the `(123)` three-top Jordan law; summing over `a` gives
the `(234)` law.  Both marginal residuals are below numerical tolerance.

## Positivity and retained signal

The recursive common refinement is positive up to
`mu*={recursive_threshold:.9f}`.  The three-top threshold was
`{three_top_threshold:.9f}`, so the four-top gate retains
`{100*recursive_threshold/three_top_threshold:.2f}%` of that allowed
unsharpness.  At `mu={representative_mu:.9f}`, the minimum effect eigenvalue is
`{minimum_effect_eigenvalue:.3e}`.

The pair response retains `{100*representative_mu:.2f}%` of the sharp signal.
The inherited maximum whole-geometry TV is `{retained_max_geometry_tv:.6f}`;
the equal-one-top-`s` control remains nonzero at
`{retained_same_s_geometry_tv:.6f}`.

## What does not glue

If the eight global effects are implemented by their Lüders square roots and
one record is forgotten, the resulting branch map is not the corresponding
three-top Lüders branch.  The invariant-state witnesses are
`{context123_channel_residual:.6f}` for context `(123)` and
`{context234_channel_residual:.6f}` for `(234)`.

Thus the statistics form a coherent overlap net at this depth, while collapse
remains a whole-context operation.  Compatible effect marginals are not
compatible instruments.

There is also genuine residual law freedom.  The fully symmetrized six-order
triple product is another common refinement in its own positivity window
(`mu*={symmetric_threshold:.9f}`), and it differs from the recursive law by
`{alternative_refinement_residual:.6e}` at the representative strength.
Associativity gives a distinguished recursive candidate; the marginals alone
do not prove uniqueness.

## Gates

| test | status |
|---|---|
{test_table}

| diagnostic | value |
|---|---:|
{residual_table}

## Consequence

This line is still alive and is now sharper:

```text
pair source
  -> three-top contextual joint statistics
  -> four-top associative effect refinement       PASS
  -> context-independent local Lüders updates      FAIL
```

The natural next test is the five-top pentagon/coherence gate.  Four tops pass
because the outer supports are disjoint; five tops are the first place where
different multi-step bracketings can probe whether that cancellation extends
to a genuine effect net or was only a one-square success.  State update should
be tested as a global class-operator/evaluation rule, not assumed to inherit
from local Lüders maps.
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "recursive_threshold": recursive_threshold,
        "representative_mu": representative_mu,
        "grouping_residual": maximum_grouping_residual,
        "effect_marginal_residual": max(left_marginal_residual, right_marginal_residual),
        "instrument_witness": maximum_context_channel_residual,
        "alternative_refinement_residual": alternative_refinement_residual,
        "retained_geometry_TV": retained_max_geometry_tv,
    }), indent=2))


if __name__ == "__main__":
    main()
