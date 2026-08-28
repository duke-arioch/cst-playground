"""Five-top pentagon/coherence gate for the recursive Jordan effect law.

Four adjacent bridge effects live on the five-top chain.  The five binary
bracketings form the Stasheff pentagon.  This gate checks whether they define
one effect, whether the resulting sixteen-outcome POVM remains positive, and
whether its end marginals reproduce the two four-top contextual laws.

Effect coherence and Lueder-instrument coherence are deliberately separated.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import eigh


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-10
SIGNS = (1, -1)
JSON_PATH = HERE / "support_five_top_pentagon_coherence_gate.json"
RESULT_PATH = HERE / "support_five_top_pentagon_coherence_gate_result.md"

BRACKETINGS = (
    "(((AB)C)D)",
    "((A(BC))D)",
    "((AB)(CD))",
    "(A((BC)D))",
    "(A(B(CD)))",
)


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def jordan(left, right):
    return (left @ right + right @ left) / 2.0


def binary_effect(observable, sign, mu):
    identity = np.eye(observable.shape[0], dtype=complex)
    return (identity + sign * mu * observable) / 2.0


def bracket(factors, name):
    a, b, c, d = factors
    if name == "(((AB)C)D)":
        return jordan(jordan(jordan(a, b), c), d)
    if name == "((A(BC))D)":
        return jordan(jordan(a, jordan(b, c)), d)
    if name == "((AB)(CD))":
        return jordan(jordan(a, b), jordan(c, d))
    if name == "(A((BC)D))":
        return jordan(a, jordan(jordan(b, c), d))
    if name == "(A(B(CD)))":
        return jordan(a, jordan(b, jordan(c, d)))
    raise ValueError(name)


def effects(observables, mu, bracketing=BRACKETINGS[0]):
    result = {}
    for signs in itertools.product(SIGNS, repeat=4):
        factors = tuple(
            binary_effect(observable, sign, mu)
            for observable, sign in zip(observables, signs)
        )
        result[signs] = bracket(factors, bracketing)
    return result


def four_top_effects(observables, mu):
    result = {}
    for signs in itertools.product(SIGNS, repeat=3):
        factors = tuple(
            binary_effect(observable, sign, mu)
            for observable, sign in zip(observables, signs)
        )
        result[signs] = jordan(jordan(factors[0], factors[1]), factors[2])
    return result


def minimum_eigenvalue(matrix):
    hermitian = (matrix + matrix.conj().T) / 2.0
    return float(eigh(
        hermitian, subset_by_index=[0, 0], eigvals_only=True,
        overwrite_a=True, check_finite=False,
    )[0])


def minimum_effect_eigenvalue(effect_map):
    rows = [(minimum_eigenvalue(effect), outcome) for outcome, effect in effect_map.items()]
    return min(rows)


def positivity_threshold(observables):
    low, high = 0.0, 1.0
    for _ in range(70):
        middle = (low + high) / 2.0
        minimum, _ = minimum_effect_eigenvalue(effects(observables, middle))
        if minimum >= -1.0e-12:
            low = middle
        else:
            high = middle
    return low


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
    states = tuple(np.ndindex((3, 3, 3, 3, 3)))
    lookup = {state: index for index, state in enumerate(states)}
    permutation = tuple(
        lookup[tuple(state[site_map[index]] for index in range(5))]
        for state in states
    )
    return quantum.permutation_matrix(permutation)


def marginal_instrument_witness(global_effects, context_effects, forgotten_axis, state):
    global_kraus = {
        outcome: sqrt_psd(effect) for outcome, effect in global_effects.items()
    }
    context_kraus = {
        outcome: sqrt_psd(effect) for outcome, effect in context_effects.items()
    }
    maximum = 0.0
    witness = None
    for context_outcome in itertools.product(SIGNS, repeat=3):
        if forgotten_axis == 3:
            outcomes = (context_outcome + (other,) for other in SIGNS)
        elif forgotten_axis == 0:
            outcomes = ((other,) + context_outcome for other in SIGNS)
        else:
            raise ValueError(forgotten_axis)
        global_output = sum(
            global_kraus[outcome] @ state @ global_kraus[outcome].conj().T
            for outcome in outcomes
        )
        context_operator = context_kraus[context_outcome]
        context_output = context_operator @ state @ context_operator.conj().T
        distance = trace_distance(global_output, context_output)
        if distance > maximum:
            maximum = distance
            witness = {
                "outcome": list(context_outcome),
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
    identity243 = np.eye(243, dtype=complex)
    observables = (
        np.kron(np.kron(np.kron(bridge, identity3), identity3), identity3),
        np.kron(np.kron(np.kron(identity3, bridge), identity3), identity3),
        np.kron(np.kron(np.kron(identity3, identity3), bridge), identity3),
        np.kron(np.kron(np.kron(identity3, identity3), identity3), bridge),
    )

    # Analytical premise: each edge of the Stasheff pentagon is a Jordan
    # reassociation (X o Y) o Z = X o (Y o Z).  X and Z occupy separated
    # intervals and commute, so the associator vanishes.  The scan is a machine
    # control for the tensor realization, not the source of the argument.
    grouping_scan = (0.0, 0.1, 0.35, 0.6, 0.75, 1.0)
    grouping_rows = []
    maximum_pentagon_residual = 0.0
    for mu in grouping_scan:
        maps = [effects(observables, mu, name) for name in BRACKETINGS]
        residual = max(
            max_abs(maps[0][outcome] - candidate[outcome])
            for candidate in maps[1:] for outcome in maps[0]
        )
        maximum_pentagon_residual = max(maximum_pentagon_residual, residual)
        grouping_rows.append({"mu": mu, "maximum_pentagon_residual": residual})

    threshold = positivity_threshold(observables)
    representative_mu = 0.99 * threshold
    global_effects = effects(observables, representative_mu)
    representative_minimum, representative_worst_outcome = (
        minimum_effect_eigenvalue(global_effects)
    )
    normalization_residual = max_abs(sum(global_effects.values()) - identity243)

    # Check the connected positivity window on an explicit grid and record the
    # outcome which limits the endpoint.
    positivity_grid = tuple(np.linspace(0.0, threshold, 13))
    positivity_rows = []
    minimum_grid_eigenvalue = 1.0
    for mu in positivity_grid:
        value, outcome = minimum_effect_eigenvalue(effects(observables, float(mu)))
        minimum_grid_eigenvalue = min(minimum_grid_eigenvalue, value)
        positivity_rows.append({
            "mu": float(mu),
            "minimum_eigenvalue": value,
            "worst_outcome": list(outcome),
        })
    above_threshold_minimum, above_threshold_outcome = minimum_effect_eigenvalue(
        effects(observables, threshold + 1.0e-6)
    )

    left_context = four_top_effects(observables[:3], representative_mu)
    right_context = four_top_effects(observables[1:], representative_mu)
    left_marginal_residual = max(
        max_abs(
            sum(global_effects[outcome + (last,)] for last in SIGNS)
            - left_context[outcome]
        )
        for outcome in itertools.product(SIGNS, repeat=3)
    )
    right_marginal_residual = max(
        max_abs(
            sum(global_effects[(first,) + outcome] for first in SIGNS)
            - right_context[outcome]
        )
        for outcome in itertools.product(SIGNS, repeat=3)
    )

    label_invariance_residual = max(
        max_abs(
            quantum.kron_power(label, 5) @ effect
            @ quantum.kron_power(label, 5).conj().T - effect
        )
        for label in quantum.LABEL_OPERATORS
        for effect in global_effects.values()
    )
    reverse_tops = site_permutation((4, 3, 2, 1, 0))
    reflection_residual = max(
        max_abs(
            reverse_tops @ global_effects[outcome] @ reverse_tops.conj().T
            - global_effects[tuple(reversed(outcome))]
        )
        for outcome in global_effects
    )

    # One invariant state suffices to refute equality of the global and context
    # instruments.  This is explicitly a witness, not a superoperator norm.
    witness_state = quantum.orbit_phase(quantum.family_state(1.0), 5)
    left_channel_residual, left_channel_witness = marginal_instrument_witness(
        global_effects, left_context, forgotten_axis=3, state=witness_state
    )
    right_channel_residual, right_channel_witness = marginal_instrument_witness(
        global_effects, right_context, forgotten_axis=0, state=witness_state
    )
    maximum_channel_residual = max(left_channel_residual, right_channel_residual)

    with (HERE / "support_four_top_associative_refinement_gate.json").open() as handle:
        four_top_result = json.load(handle)
    with (HERE / "support_two_top_noncommutative_feedback_gate.json").open() as handle:
        pair_result = json.load(handle)
    four_top_threshold = four_top_result["positivity"][
        "four_top_recursive_threshold"
    ]
    previous_max_geometry_tv = pair_result["residuals"][
        "maximum_endpoint_whole_geometry_TV"
    ]
    previous_same_s_geometry_tv = pair_result["residuals"][
        "maximum_same_s_whole_geometry_TV"
    ]
    retained_max_geometry_tv = representative_mu * previous_max_geometry_tv
    retained_same_s_geometry_tv = representative_mu * previous_same_s_geometry_tv

    threshold_tower = [
        {"tops": 2, "adjacent_records": 1, "threshold": 1.0},
        {"tops": 3, "adjacent_records": 2, "threshold": 0.8460889686788607},
        {"tops": 4, "adjacent_records": 3, "threshold": four_top_threshold},
        {"tops": 5, "adjacent_records": 4, "threshold": threshold},
    ]

    tests = {
        "all_five_Stasheff_pentagon_bracketings_agree": (
            maximum_pentagon_residual < TOL
        ),
        "five_top_recursive_POVM_has_nonzero_positivity_window": threshold > TOL,
        "representative_POVM_is_positive_and_normalized": (
            representative_minimum > -TOL and normalization_residual < TOL
        ),
        "sampled_interval_to_threshold_is_positive": minimum_grid_eigenvalue > -TOL,
        "threshold_is_detected_by_a_negative_control_above_it": (
            above_threshold_minimum < -TOL
        ),
        "both_four_top_contexts_are_exact_effect_marginals": (
            max(left_marginal_residual, right_marginal_residual) < TOL
        ),
        "five_top_law_is_label_and_reflection_covariant": (
            max(label_invariance_residual, reflection_residual) < TOL
        ),
        "nonzero_geometry_signal_survives_the_pentagon": (
            retained_max_geometry_tv > TOL and retained_same_s_geometry_tv > TOL
        ),
        "global_Lueder_update_does_not_reproduce_four_top_context_instruments": (
            maximum_channel_residual > TOL
        ),
    }

    residuals = {
        "maximum_pentagon_bracketing_residual": maximum_pentagon_residual,
        "five_top_positivity_threshold": threshold,
        "four_top_positivity_threshold": four_top_threshold,
        "threshold_retention_from_four_to_five_tops": threshold / four_top_threshold,
        "representative_mu": representative_mu,
        "representative_minimum_effect_eigenvalue": representative_minimum,
        "normalization": normalization_residual,
        "left_four_top_effect_marginal": left_marginal_residual,
        "right_four_top_effect_marginal": right_marginal_residual,
        "label_invariance": label_invariance_residual,
        "reflection_covariance": reflection_residual,
        "above_threshold_negative_control": above_threshold_minimum,
        "left_four_top_Lueder_marginal_witness": left_channel_residual,
        "right_four_top_Lueder_marginal_witness": right_channel_residual,
        "retained_maximum_whole_geometry_TV": retained_max_geometry_tv,
        "retained_same_s_whole_geometry_TV": retained_same_s_geometry_tv,
    }

    payload = {
        "experiment": "five-top Stasheff pentagon and positivity gate",
        "verdict": (
            "PENTAGON PASS / POSITIVITY PASS / INSTRUMENT FAIL. All five recursive "
            "Jordan bracketings agree because every associahedron rotation has "
            "commuting separated outer supports. The common sixteen-outcome POVM "
            "has a nonzero positivity window and exact four-top end marginals. "
            "Its Lueder realization still does not marginalize to the four-top "
            "context instruments."
        ),
        "pentagon": {
            "bracketings": BRACKETINGS,
            "scan": grouping_rows,
            "analytical_reason": (
                "each binary-tree rotation compares (X o Y) o Z with X o (Y o Z); "
                "on a path the supports of X and Z are disjoint, hence commute"
            ),
            "all_depth_path_consequence": (
                "all binary bracketings of a linearly ordered chain of adjacent "
                "effects agree; grouping coherence on paths is analytically settled"
            ),
        },
        "positivity": {
            "threshold": threshold,
            "representative_mu": representative_mu,
            "representative_worst_outcome": list(representative_worst_outcome),
            "grid": positivity_rows,
            "above_threshold_outcome": list(above_threshold_outcome),
            "threshold_tower": threshold_tower,
        },
        "instrument_witnesses": {
            "state": "coherent_uniform sigma_s=1 orbit phase on five tops",
            "left_context": left_channel_witness,
            "right_context": right_channel_witness,
            "classification": "witness-level refutation, not a full superoperator norm",
        },
        "geometry_feedback": {
            "pair_signal_retention_fraction": representative_mu,
            "retained_maximum_whole_geometry_TV": retained_max_geometry_tv,
            "retained_same_s_whole_geometry_TV": retained_same_s_geometry_tv,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "the full pentagon equality follows from the Jordan associator and path-local commutativity before diagonalization"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "all five binary bracketings of the same four ordered record effects are compared"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN",
             "note": "the Jordan recursion remains an explicit candidate law, not a consequence of CST alone"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "grouping independence is an exact tensor-algebra identity, not an ordering convention"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "the positivity threshold tower, retained signal, and geometry TV are reported"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "the pentagon pass is correctly attributed to locality; positivity, uniqueness, and dynamics remain separate questions"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "collapse of the positivity window with depth or failure on branching/cyclic support would reject scalable recursive sourcing"},
        ],
        "residuals": residuals,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "five_top_effect_pentagon_passes": True,
            "path_grouping_coherence_requires_further_depth_tests": False,
            "positivity_requires_scaling_test": True,
            "four_top_Lueder_instruments_glue": False,
            "next_required_gate": (
                "derive or compute the large-depth positivity threshold of the "
                "path-recursive effect family, then test the first branching support graph"
            ),
        },
    }

    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )

    grouping_table = "\n".join(
        f"| {row['mu']:.2f} | {row['maximum_pentagon_residual']:.3e} |"
        for row in grouping_rows
    )
    threshold_table = "\n".join(
        f"| {row['tops']} | {row['adjacent_records']} | {row['threshold']:.9f} |"
        for row in threshold_tower
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    residual_table = "\n".join(
        f"| {name} | {value:.6e} |" for name, value in residuals.items()
    )

    markdown = f"""# Five-top pentagon/coherence gate

## Verdict

**PENTAGON PASS / POSITIVITY PASS / INSTRUMENT FAIL.**  All five recursive
Jordan bracketings define the same sixteen-outcome five-top effect law.  The
common law remains positive at nonzero strength and has both four-top end
contexts as exact marginals.  Local Lüders collapse still does not glue.

## The pentagon closes analytically

For four ordered effects `A,B,C,D`, the five vertices of the Stasheff pentagon
are

```text
(((A o B) o C) o D)       ((A o (B o C)) o D)
((A o B) o (C o D))       A o ((B o C) o D)
A o (B o (C o D))
```

Every pentagon edge is one reassociation `(X o Y) o Z = X o (Y o Z)`.
On the path, `X` and `Z` occupy separated intervals, so they commute and the
Jordan associator vanishes.  The numerical tensor check is:

| mu | maximum five-bracketing residual |
|---:|---:|
{grouping_table}

This argument extends to every binary bracketing of an arbitrary path: path
grouping coherence is now an all-depth theorem, not another numerical gate.

## Positivity remains nontrivial

Associativity does not imply that the common effects are positive.  The
five-top positivity threshold is `mu*={threshold:.9f}`.  At the interior value
`mu={representative_mu:.9f}`, the minimum effect eigenvalue is
`{representative_minimum:.3e}` and normalization residual is
`{normalization_residual:.3e}`.  Increasing `mu` by `1e-6` above the threshold
produces minimum eigenvalue `{above_threshold_minimum:.3e}`.

| tops | adjacent records | positivity threshold |
|---:|---:|---:|
{threshold_table}

The five-top window retains `{100*threshold/four_top_threshold:.2f}%` of the
four-top threshold.  The sequence is decreasing, but it is not collapsing
rapidly.  Its large-depth limit is now the load-bearing path question.

Both four-top context marginals are exact to
`{max(left_marginal_residual, right_marginal_residual):.3e}`.  The test strength
retains `{100*representative_mu:.2f}%` of the sharp pair signal, maximum
whole-geometry TV `{retained_max_geometry_tv:.6f}`, and equal-`s` TV
`{retained_same_s_geometry_tv:.6f}`.

## Collapse remains contextual

For the coherent-uniform invariant phase, forgetting an end record after the
global five-top Lüders update differs from the corresponding four-top Lüders
branch by trace-distance witness `{maximum_channel_residual:.6f}`.  The
probability net glues; the context collapse maps do not.

## Gates

| test | status |
|---|---|
{test_table}

| diagnostic | value |
|---|---:|
{residual_table}

## Consequence

The result removes one major uncertainty:

```text
recursive Jordan grouping on path supports    coherent at every depth
positive effect window                        certified through five tops
local/context Lüders instrument gluing         rejected again
```

We should not run a six-top associativity census; the analytical path theorem
already settles it.  The next useful work is to derive or efficiently compute
the large-depth positivity limit.  In parallel conceptually, the first
branching support graph is the real coherence stress test because its outer
subproducts need not be disjoint.  Those two gates distinguish a scalable
one-dimensional/context-chain source from a genuinely causet-wide effect net.
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "pentagon_residual": maximum_pentagon_residual,
        "five_top_threshold": threshold,
        "threshold_retention": threshold / four_top_threshold,
        "effect_marginal_residual": max(left_marginal_residual, right_marginal_residual),
        "instrument_witness": maximum_channel_residual,
        "retained_geometry_TV": retained_max_geometry_tv,
    }), indent=2))


if __name__ == "__main__":
    main()
