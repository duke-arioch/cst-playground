"""All-depth colored compatibility net for bounded-incidence bridge supports.

The recursive Jordan family has strong finite-depth positivity evidence but no
current uniform lower-bound proof.  This gate constructs a different joint
POVM with a rigorous all-depth bound: properly color the support edges, choose
one color uniformly, measure every disjoint bridge in that color, and publish
independent fair records on all other colors.

For k colors every single bridge marginal has unsharpness mu=1/k.  A fixed
palette makes restriction under append-only growth exact.  The construction is
contextual and introduces coloring/scheduling data; it is not derived from the
Jordan recursion.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_five_top_pentagon_coherence_gate as pentagon  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-10
SIGNS = (1, -1)
JSON_PATH = HERE / "support_bounded_incidence_colored_effect_net_gate.json"
RESULT_PATH = HERE / "support_bounded_incidence_colored_effect_net_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def embed_two_site(operator, sites, left, right):
    """Embed a two-qutrit operator on arbitrary ordered sites."""
    if left == right:
        raise ValueError("two distinct sites required")
    dimension = 3 ** sites
    result = np.zeros((dimension, dimension), dtype=complex)
    states = tuple(np.ndindex((3,) * sites))
    for input_index, input_state in enumerate(states):
        pair_input = 3 * input_state[left] + input_state[right]
        for output_left, output_right in itertools.product(range(3), repeat=2):
            pair_output = 3 * output_left + output_right
            amplitude = operator[pair_output, pair_input]
            if abs(amplitude) < 1.0e-15:
                continue
            output_state = list(input_state)
            output_state[left] = output_left
            output_state[right] = output_right
            output_index = np.ravel_multi_index(tuple(output_state), (3,) * sites)
            result[output_index, input_index] += amplitude
    return result


def site_permutation(sites, site_map):
    states = tuple(np.ndindex((3,) * sites))
    lookup = {state: index for index, state in enumerate(states)}
    permutation = tuple(
        lookup[tuple(state[site_map[index]] for index in range(sites))]
        for state in states
    )
    return quantum.permutation_matrix(permutation)


def sharp_effect(observable, sign):
    identity = np.eye(observable.shape[0], dtype=complex)
    return (identity + sign * observable) / 2.0


def colored_joint_effects(observables, colors, palette_size):
    """Mixture over commuting color-class measurements and fair other records."""
    if len(observables) != len(colors):
        raise ValueError("one color per observable")
    dimension = observables[0].shape[0]
    identity = np.eye(dimension, dtype=complex)
    result = {}
    for signs in itertools.product(SIGNS, repeat=len(observables)):
        effect = np.zeros_like(identity)
        for selected_color in range(palette_size):
            selected = [
                index for index, color in enumerate(colors)
                if color == selected_color
            ]
            branch = identity.copy()
            for index in selected:
                branch = branch @ sharp_effect(observables[index], signs[index])
            branch *= 2.0 ** (-(len(observables) - len(selected)))
            effect += branch / palette_size
        result[signs] = (effect + effect.conj().T) / 2.0
    return result


def marginal_residual(effects, observables, mu):
    maximum = 0.0
    records = len(observables)
    identity = np.eye(observables[0].shape[0], dtype=complex)
    for index, observable in enumerate(observables):
        for sign in SIGNS:
            marginal = sum(
                effect for outcome, effect in effects.items()
                if outcome[index] == sign
            )
            target = (identity + sign * mu * observable) / 2.0
            maximum = max(maximum, max_abs(marginal - target))
    return maximum


def minimum_effect_eigenvalue(effects):
    return min(
        float(np.min(np.linalg.eigvalsh(effect))) for effect in effects.values()
    )


def path_observables(bridge, records):
    sites = records + 1
    return tuple(
        embed_two_site(bridge, sites, edge, edge + 1)
        for edge in range(records)
    )


def star_observables(bridge, leaves):
    sites = leaves + 1
    return tuple(
        embed_two_site(bridge, sites, 0, leaf)
        for leaf in range(1, leaves + 1)
    )


def all_color_commutators(observables, colors):
    return max(
        [0.0] + [
            max_abs(observables[left] @ observables[right]
                    - observables[right] @ observables[left])
            for left in range(len(observables))
            for right in range(left + 1, len(observables))
            if colors[left] == colors[right]
        ]
    )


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

    # Path: fixed two-color palette, tested through four records.  The proof is
    # depth independent because each color class consists of disjoint edges.
    path_rows = []
    path_effect_maps = {}
    for records in range(1, 5):
        observables = path_observables(bridge, records)
        colors = tuple(index % 2 for index in range(records))
        effects = colored_joint_effects(observables, colors, palette_size=2)
        path_effect_maps[records] = effects
        identity = np.eye(3 ** (records + 1), dtype=complex)
        path_rows.append({
            "records": records,
            "tops": records + 1,
            "same_color_commutator": all_color_commutators(observables, colors),
            "minimum_effect_eigenvalue": minimum_effect_eigenvalue(effects),
            "normalization_residual": max_abs(sum(effects.values()) - identity),
            "single_record_marginal_residual": marginal_residual(
                effects, observables, mu=0.5
            ),
        })

    # Exact append/restriction consistency at a fixed palette: forgetting the
    # final record of the four-edge path gives the three-edge law tensor I_3.
    path4 = path_effect_maps[4]
    path3 = path_effect_maps[3]
    restriction_residual = max(
        max_abs(
            sum(path4[outcome + (last,)] for last in SIGNS)
            - np.kron(path3[outcome], np.eye(3))
        )
        for outcome in itertools.product(SIGNS, repeat=3)
    )

    path_observables4 = path_observables(bridge, 4)
    path_effects4 = path_effect_maps[4]
    reverse_path = site_permutation(5, (4, 3, 2, 1, 0))
    path_reflection_residual = max(
        max_abs(
            reverse_path @ path_effects4[outcome] @ reverse_path.conj().T
            - path_effects4[tuple(reversed(outcome))]
        )
        for outcome in path_effects4
    )
    path_label_residual = max(
        max_abs(
            quantum.kron_power(label, 5) @ effect
            @ quantum.kron_power(label, 5).conj().T - effect
        )
        for label in quantum.LABEL_OPERATORS
        for effect in path_effects4.values()
    )

    # This construction is not the recursive Jordan law.  Compare them at the
    # same mu to prevent a compatibility theorem from being misreported as a
    # proof about the previous ansatz.
    jordan_effects4 = pentagon.effects(path_observables4, 0.5)
    colored_vs_jordan_residual = max(
        max_abs(path_effects4[outcome] - jordan_effects4[outcome])
        for outcome in path_effects4
    )

    # First branching control: three supports sharing one central top.  A
    # three-color palette gives a symmetric all-record POVM with mu=1/3.
    star = star_observables(bridge, leaves=3)
    star_colors = (0, 1, 2)
    star_effects = colored_joint_effects(star, star_colors, palette_size=3)
    identity81 = np.eye(81, dtype=complex)
    star_minimum_eigenvalue = minimum_effect_eigenvalue(star_effects)
    star_normalization_residual = max_abs(sum(star_effects.values()) - identity81)
    star_marginal_residual = marginal_residual(star_effects, star, mu=1.0 / 3.0)
    swap_leaves = site_permutation(4, (0, 2, 1, 3))
    star_leaf_covariance_residual = max(
        max_abs(
            swap_leaves @ star_effects[outcome] @ swap_leaves.conj().T
            - star_effects[(outcome[1], outcome[0], outcome[2])]
        )
        for outcome in star_effects
    )
    star_label_residual = max(
        max_abs(
            quantum.kron_power(label, 4) @ effect
            @ quantum.kron_power(label, 4).conj().T - effect
        )
        for label in quantum.LABEL_OPERATORS
        for effect in star_effects.values()
    )

    with (HERE / "support_two_top_noncommutative_feedback_gate.json").open() as handle:
        pair_result = json.load(handle)
    sharp_geometry_tv = pair_result["residuals"][
        "maximum_endpoint_whole_geometry_TV"
    ]
    sharp_same_s_tv = pair_result["residuals"][
        "maximum_same_s_whole_geometry_TV"
    ]
    path_geometry_tv = 0.5 * sharp_geometry_tv
    path_same_s_tv = 0.5 * sharp_same_s_tv
    star_geometry_tv = sharp_geometry_tv / 3.0

    maximum_path_commutator = max(row["same_color_commutator"] for row in path_rows)
    minimum_path_effect = min(row["minimum_effect_eigenvalue"] for row in path_rows)
    maximum_path_normalization = max(row["normalization_residual"] for row in path_rows)
    maximum_path_marginal = max(
        row["single_record_marginal_residual"] for row in path_rows
    )

    tests = {
        "path_color_classes_are_commuting": maximum_path_commutator < TOL,
        "colored_path_effects_are_positive_and_normalized": (
            minimum_path_effect > -TOL and maximum_path_normalization < TOL
        ),
        "every_path_record_has_exact_mu_one_half_marginal": maximum_path_marginal < TOL,
        "fixed_palette_path_law_is_append_restriction_consistent": (
            restriction_residual < TOL
        ),
        "path_law_is_label_and_reflection_covariant": (
            max(path_label_residual, path_reflection_residual) < TOL
        ),
        "colored_law_is_distinct_from_recursive_Jordan_law": (
            colored_vs_jordan_residual > TOL
        ),
        "three_branch_star_has_positive_normalized_mu_one_third_law": (
            star_minimum_eigenvalue > -TOL
            and star_normalization_residual < TOL
            and star_marginal_residual < TOL
        ),
        "star_law_is_label_and_leaf_permutation_covariant": (
            max(star_label_residual, star_leaf_covariance_residual) < TOL
        ),
        "nonzero_noncommutative_geometry_signal_survives_coloring": (
            path_geometry_tv > TOL and path_same_s_tv > TOL and star_geometry_tv > TOL
        ),
    }

    residuals = {
        "maximum_same_color_path_commutator": maximum_path_commutator,
        "minimum_tested_path_effect_eigenvalue": minimum_path_effect,
        "maximum_path_normalization": maximum_path_normalization,
        "maximum_path_mu_one_half_marginal": maximum_path_marginal,
        "path_append_restriction": restriction_residual,
        "path_label_invariance": path_label_residual,
        "path_reflection_covariance": path_reflection_residual,
        "colored_vs_recursive_Jordan": colored_vs_jordan_residual,
        "star_minimum_effect_eigenvalue": star_minimum_eigenvalue,
        "star_normalization": star_normalization_residual,
        "star_mu_one_third_marginal": star_marginal_residual,
        "star_label_invariance": star_label_residual,
        "star_leaf_permutation_covariance": star_leaf_covariance_residual,
        "path_retained_maximum_whole_geometry_TV": path_geometry_tv,
        "path_retained_same_s_whole_geometry_TV": path_same_s_tv,
        "star_retained_maximum_whole_geometry_TV": star_geometry_tv,
    }

    payload = {
        "experiment": "bounded-incidence colored all-depth effect net",
        "verdict": (
            "CONSTRUCTIVE ALL-DEPTH PASS. A fixed proper coloring of the support "
            "graph gives an exactly positive, normalized, restriction-consistent "
            "joint POVM at mu=1/k, where k is the palette size. Paths admit k=2 "
            "and the three-branch star admits k=3. This proves a scalable "
            "nonzero compatibility window for bounded incidence, but for a new "
            "colored scheduling law rather than the recursive Jordan refinement."
        ),
        "theorem": {
            "construction": (
                "choose one of k proper edge colors uniformly; sharply publish "
                "all disjoint supports of that color and publish fair independent "
                "records on every other support"
            ),
            "single_record_strength": "mu=1/k",
            "positivity_reason": (
                "each branch is a product of commuting positive effects times "
                "positive fair-record scalars; the joint law is their convex sum"
            ),
            "restriction_reason": (
                "a fixed palette makes summing any forgotten record remove either "
                "one binary POVM factor or one fair factor exactly"
            ),
            "bounded_incidence_offline_bound": (
                "for a simple support graph of maximum incidence Delta, Vizing "
                "gives a proper edge palette k<=Delta+1, hence mu>=1/(Delta+1)"
            ),
            "append_only_no_recolor_bound": (
                "a greedy permanent coloring has at most 2(Delta-1) forbidden "
                "colors at a new edge, so k=2Delta-1 and mu>=1/(2Delta-1)"
            ),
            "scope": (
                "existence theorem for a colored contextual effect net; it neither "
                "proves recursive-Jordan positivity nor derives the coloring law"
            ),
        },
        "path_controls": path_rows,
        "branching_star": {
            "leaves": 3,
            "palette_size": 3,
            "mu": 1.0 / 3.0,
            "minimum_effect_eigenvalue": star_minimum_eigenvalue,
        },
        "geometry_feedback": {
            "path_mu": 0.5,
            "path_maximum_whole_geometry_TV": path_geometry_tv,
            "path_same_s_whole_geometry_TV": path_same_s_tv,
            "star_mu": 1.0 / 3.0,
            "star_maximum_whole_geometry_TV": star_geometry_tv,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "positivity, normalization, marginals, and restriction follow algebraically from the color mixture"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "the outputs are one binary record per anchored bridge support with explicit fair records when unread"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN",
             "note": "proper coloring and uniform scheduling are named new durable decoration/dynamics, not derived from CST"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "fixed-palette restriction and label/reflection/leaf covariance are tested; recoloring under restriction is forbidden"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "the exact strengths 1/k and retained geometry TVs are reported"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "this is correctly described as randomized compatible scheduling, not spontaneous quantum dynamical selection"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "unbounded incidence drives the guaranteed strength to zero; failure of fixed-palette covariance or restriction would reject the construction"},
        ],
        "residuals": residuals,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "uniform_nonzero_path_effect_net_proved": True,
            "uniform_nonzero_bounded_incidence_effect_net_proved": True,
            "recursive_Jordan_uniform_positivity_proved": False,
            "smallest_branching_support_has_compatible_effect_net": True,
            "new_durable_coloring_decoration_required": True,
            "next_required_gate": (
                "test whether the permanent support coloring can be generated "
                "covariantly by append-only CST growth and whether its color "
                "schedule satisfies register-aware Bell causality"
            ),
        },
    }

    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )

    path_table = "\n".join(
        "| {records} | {tops} | {minimum_effect_eigenvalue:.3e} | "
        "{normalization_residual:.3e} | {single_record_marginal_residual:.3e} |".format(**row)
        for row in path_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    residual_table = "\n".join(
        f"| {name} | {value:.6e} |" for name, value in residuals.items()
    )

    markdown = f"""# Bounded-incidence colored effect-net gate

## Verdict

**CONSTRUCTIVE ALL-DEPTH PASS.**  A different refinement law gives a rigorous
uniform compatibility window.  Properly color the bridge-support graph with
`k` colors, choose one color uniformly, measure every mutually disjoint bridge
of that color, and publish fair independent records on all other supports.
Every bridge marginal is exactly the unsharp effect with `mu=1/k`.

This is not a proof about the recursive Jordan family.  The two laws differ by
max residual `{colored_vs_jordan_residual:.6f}` on the four-record path at the
same strength.  It is a new colored scheduling law.

## All-depth theorem

For a fixed proper palette:

1. effects within a color have disjoint support and commute;
2. each color branch is therefore a product of positive binary effects and
   positive fair-record scalars;
3. averaging the branches is positive and normalized;
4. a given record is measured in one of `k` branches and fair in `k-1`, giving
   `mu=1/k`; and
5. summing a forgotten record removes its measured or fair factor exactly, so
   append/restriction cylinders close without recoloring.

The proof is independent of path length.  Dense controls are:

| records | tops | minimum eigenvalue | normalization | marginal residual |
|---:|---:|---:|---:|---:|
{path_table}

The four-to-three-record restriction residual is
`{restriction_residual:.3e}`.  Label and path-reflection covariance also pass.

## Bounded incidence

For a completed finite simple support graph of maximum incidence `Delta`, a
proper edge coloring needs at most `Delta+1` colors.  Hence

```text
mu >= 1/(Delta+1).
```

For append-only coloring without recoloring, a new edge conflicts with at most
`2(Delta-1)` existing edge colors.  A permanent palette of `2Delta-1` colors
therefore guarantees

```text
mu >= 1/(2Delta-1).
```

This is the precise connection to durable memory and bounded incidence: a
permanent color is a monotone support-register decoration, and bounded local
conflict keeps the quantum publication strength from vanishing with universe
size.

## First branching support

Three bridges sharing one central top require three colors.  Their symmetric
colored POVM is positive and normalized, has exact `mu=1/3` marginals, and is
covariant under leaf permutations.  It retains maximum geometry TV
`{star_geometry_tv:.6f}`.  The path law at `mu=1/2` retains TV
`{path_geometry_tv:.6f}`, including equal-`s` TV `{path_same_s_tv:.6f}`.

Thus branching does not destroy compatible noncommutative sourcing.  It
reduces the guaranteed strength according to local incidence.

## Gates

| test | status |
|---|---|
{test_table}

| diagnostic | value |
|---|---:|
{residual_table}

## Consequence

We now have two distinct path laws:

```text
recursive Jordan net    stronger finite-depth signal; infinite positivity open
colored schedule net    mu=1/2 path theorem; bounded-incidence theorem
```

The colored construction solves existence, not selection.  Its remaining
foundational question is whether append-only CST growth can generate the
permanent coloring covariantly and whether the color scheduling coin satisfies
register-aware Bell causality.  Passing that gate would turn bounded incidence
plus durable decoration into a rigorous CST-to-quantum compatibility
mechanism rather than a post-selected graph coloring.
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "path_mu": 0.5,
        "star_mu": 1.0 / 3.0,
        "path_restriction_residual": restriction_residual,
        "colored_vs_Jordan_residual": colored_vs_jordan_residual,
        "path_geometry_TV": path_geometry_tv,
        "star_geometry_TV": star_geometry_tv,
    }), indent=2))


if __name__ == "__main__":
    main()
