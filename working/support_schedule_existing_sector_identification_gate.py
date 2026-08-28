"""Can the global colored schedule reuse an existing CST sector?

The component-merge gate requires one schedule shared from the boundary.  This
gate compares three proposed hosts for it:

1. the incidence/homology Z3 ledger;
2. the constructive history-cone evaluation state; and
3. the free internal boundary qutrit.

The distinction between an algebraic match and a physically available register
is kept explicit.  In particular, a cycle qutrit that first appears at stage 4
cannot silently be used as a genesis register.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_bounded_incidence_colored_effect_net_gate as colored  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-10
JSON_PATH = HERE / "support_schedule_existing_sector_identification_gate.json"
RESULT_PATH = HERE / "support_schedule_existing_sector_identification_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def trace_distance(left, right):
    singular = np.linalg.svd(left - right, compute_uv=False)
    return float(0.5 * np.sum(singular))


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


def add(left, right, modulus):
    return tuple((x + y) % modulus for x, y in zip(left, right))


def homomorphisms_z3_squared(codomain_modulus):
    """Exhaust all maps Z3^2 -> Z_m with f(0)=0 and retain homomorphisms."""
    elements = tuple(itertools.product(range(3), repeat=2))
    zero = (0, 0)
    nonzero = tuple(element for element in elements if element != zero)
    result = []
    for values in itertools.product(range(codomain_modulus), repeat=len(nonzero)):
        function = {zero: 0, **dict(zip(nonzero, values))}
        if all(
            function[add(left, right, 3)]
            == (function[left] + function[right]) % codomain_modulus
            for left in elements
            for right in elements
        ):
            result.append(function)
    return result


def causal_middle_swap(element):
    """The certified action [[2,1],[0,1]] on the Hesse H1 summand."""
    first, second = element
    return ((2 * first + second) % 3, second)


def conditional_color_effects(observables, colors, selected_color):
    """Effects conditional on a particular durable schedule value."""
    identity = np.eye(observables[0].shape[0], dtype=complex)
    result = {}
    for signs in itertools.product(colored.SIGNS, repeat=len(observables)):
        selected = [
            index for index, color in enumerate(colors)
            if color == selected_color
        ]
        effect = identity.copy()
        for index in selected:
            effect = effect @ colored.sharp_effect(observables[index], signs[index])
        effect *= 2.0 ** (-(len(observables) - len(selected)))
        result[signs] = (effect + effect.conj().T) / 2.0
    return result


def ternary_colored_checks(bridge):
    path_rows = []
    effect_maps = {}
    for records in range(1, 5):
        observables = colored.path_observables(bridge, records)
        colors = tuple(index % 2 for index in range(records))
        effects = colored.colored_joint_effects(observables, colors, palette_size=3)
        effect_maps[records] = effects
        identity = np.eye(3 ** (records + 1), dtype=complex)
        path_rows.append({
            "records": records,
            "minimum_effect_eigenvalue": colored.minimum_effect_eigenvalue(effects),
            "normalization_residual": max_abs(sum(effects.values()) - identity),
            "mu_one_third_marginal_residual": colored.marginal_residual(
                effects, observables, mu=1.0 / 3.0
            ),
        })

    restriction_residual = max(
        max_abs(
            sum(effect_maps[4][outcome + (last,)] for last in colored.SIGNS)
            - np.kron(effect_maps[3][outcome], np.eye(3))
        )
        for outcome in itertools.product(colored.SIGNS, repeat=3)
    )

    # Resolve the uniform schedule through the invariant character h -> h_2.
    group = tuple(itertools.product(range(3), repeat=2))
    observables3 = colored.path_observables(bridge, 3)
    colors3 = (0, 1, 0)
    resolved = {
        element: conditional_color_effects(observables3, colors3, element[1])
        for element in group
    }
    averaged = {
        outcome: sum(resolved[element][outcome] for element in group) / len(group)
        for outcome in resolved[group[0]]
    }
    target = colored.colored_joint_effects(observables3, colors3, palette_size=3)
    character_resolution_residual = max(
        max_abs(averaged[outcome] - target[outcome]) for outcome in target
    )

    # A simultaneous palette and schedule shift must be a pure relabelling.
    palette_covariance_residual = 0.0
    for shift in range(3):
        shifted_colors = tuple((color + shift) % 3 for color in colors3)
        for selected in range(3):
            original = conditional_color_effects(observables3, colors3, selected)
            shifted = conditional_color_effects(
                observables3, shifted_colors, (selected + shift) % 3
            )
            palette_covariance_residual = max(
                palette_covariance_residual,
                max(max_abs(original[key] - shifted[key]) for key in original),
            )

    star = colored.star_observables(bridge, leaves=3)
    star_effects = colored.colored_joint_effects(star, (0, 1, 2), palette_size=3)
    star_identity = np.eye(81, dtype=complex)

    return {
        "path_rows": path_rows,
        "path_restriction_residual": restriction_residual,
        "character_resolution_residual": character_resolution_residual,
        "palette_covariance_residual": palette_covariance_residual,
        "star_minimum_effect_eigenvalue": colored.minimum_effect_eigenvalue(star_effects),
        "star_normalization_residual": max_abs(sum(star_effects.values()) - star_identity),
        "star_mu_one_third_marginal_residual": colored.marginal_residual(
            star_effects, star, mu=1.0 / 3.0
        ),
    }


def cone_and_qutrit_checks():
    identity3 = np.eye(3, dtype=complex)
    plus = np.ones(3, dtype=complex) / np.sqrt(3.0)
    p_plus = np.outer(plus, plus.conj())
    omega = np.ones(4, dtype=complex) / 2.0
    q_map = np.kron(omega.reshape(1, 4), identity3)

    cone_residual = 0.0
    cone_rows = []
    raw_label_rows = []
    central_rows = []
    for visibility in (0.0, 0.25, 0.5, 0.75, 1.0):
        sigma = (1.0 - visibility) * identity3 / 3.0 + visibility * p_plus

        for history_visibility in (0.0, 0.5, 1.0):
            kernel = (
                (1.0 - history_visibility) * np.eye(4) / 4.0
                + history_visibility * np.outer(omega, omega.conj())
            )
            output = q_map @ np.kron(kernel, sigma) @ q_map.conj().T
            probability = float(np.real(np.trace(output)))
            conditioned = output / probability
            residual = max_abs(conditioned - sigma)
            cone_residual = max(cone_residual, residual)
            cone_rows.append({
                "history_visibility": history_visibility,
                "internal_visibility": visibility,
                "contraction_probability": probability,
                "conditioned_state_residual": residual,
            })

        label_probabilities = tuple(float(np.real(sigma[index, index])) for index in range(3))
        dephased = np.diag(np.diag(sigma))
        input_s = float(np.real(np.vdot(plus, sigma @ plus)))
        output_s = float(np.real(np.vdot(plus, dephased @ plus)))
        raw_label_rows.append({
            "internal_visibility": visibility,
            "schedule_probabilities": label_probabilities,
            "schedule_uniformity_residual": max(abs(value - 1.0 / 3.0) for value in label_probabilities),
            "input_s": input_s,
            "post_publication_s": output_s,
            "state_trace_distance": trace_distance(sigma, dephased),
        })
        central_rows.append({
            "internal_visibility": visibility,
            "p_plus_probability": input_s,
            "p_perp_probability": 1.0 - input_s,
            "binary_uniformity_residual": abs(input_s - 0.5),
        })

    return {
        "cone_factorization_residual": cone_residual,
        "cone_rows": cone_rows,
        "raw_label_publication": raw_label_rows,
        "central_qnd_read": central_rows,
        "maximum_raw_label_schedule_uniformity_residual": max(
            row["schedule_uniformity_residual"] for row in raw_label_rows
        ),
        "maximum_raw_label_phase_disturbance": max(
            row["state_trace_distance"] for row in raw_label_rows
        ),
        "coherent_endpoint_s_loss": raw_label_rows[-1]["input_s"] - raw_label_rows[-1]["post_publication_s"],
        "central_read_is_uniform_only_at_visibility": 0.25,
        "state_preserving_uniform_coin_effects": "E_lambda=I3/3",
        "state_preserving_uniform_coin_depends_on_qutrit": False,
    }


def main():
    hom_z2 = homomorphisms_z3_squared(2)
    hom_z3 = homomorphisms_z3_squared(3)
    nontrivial_z3 = [function for function in hom_z3 if len(set(function.values())) > 1]
    invariant_z3 = [
        function for function in nontrivial_z3
        if all(function[causal_middle_swap(element)] == function[element] for element in function)
    ]

    selected_character = {(a, b): b for a, b in itertools.product(range(3), repeat=2)}
    fiber_counts = {
        value: sum(result == value for result in selected_character.values())
        for value in range(3)
    }
    direct_sum_transport_violations = sum(
        int(final_record[1] != selected_character[u])
        for u in selected_character
        for spectator in range(3)
        for final_record in [(u[0], u[1], spectator)]
    )
    automorphism_residual = max(
        abs(selected_character[causal_middle_swap(element)] - selected_character[element])
        for element in selected_character
    )

    bridge = two.bridge_data()["bridge"]
    colored_checks = ternary_colored_checks(bridge)
    cone_checks = cone_and_qutrit_checks()

    with (HERE / "incidence_cycle_character_compensator_gate.json").open() as handle:
        cycle_gate = json.load(handle)
    first_cycle_stage = cycle_gate["growth_cycle_census"]["first_stage_with_nonzero_H1"]
    with (HERE / "append_only_homology_pushforward_gate.json").open() as handle:
        homology_gate = json.load(handle)
    inherited_pushforward_residual = homology_gate["pushforward"]["enumerated_record_residual"]
    with (HERE / "support_two_top_noncommutative_feedback_gate.json").open() as handle:
        pair_gate = json.load(handle)
    sharp_geometry_tv = pair_gate["residuals"]["maximum_endpoint_whole_geometry_TV"]
    sharp_same_s_tv = pair_gate["residuals"]["maximum_same_s_whole_geometry_TV"]

    maximum_path_minimum_eigenvalue = min(
        row["minimum_effect_eigenvalue"] for row in colored_checks["path_rows"]
    )
    maximum_path_normalization = max(
        row["normalization_residual"] for row in colored_checks["path_rows"]
    )
    maximum_path_marginal = max(
        row["mu_one_third_marginal_residual"] for row in colored_checks["path_rows"]
    )

    tests = {
        "no_nontrivial_binary_character_of_existing_z3_squared_ledger": len(hom_z2) == 1,
        "nontrivial_ternary_characters_exist": len(hom_z3) == 9 and len(nontrivial_z3) == 8,
        "causal_automorphism_preserves_a_nontrivial_ternary_character": len(invariant_z3) == 2 and automorphism_residual == 0,
        "selected_character_is_uniform_on_uniform_ledger_state": fiber_counts == {0: 3, 1: 3, 2: 3},
        "character_survives_certified_direct_sum_spectator_transport": direct_sum_transport_violations == 0 and inherited_pushforward_residual == 0,
        "ternary_path_law_is_positive_normalized_and_mu_one_third": maximum_path_minimum_eigenvalue > -TOL and maximum_path_normalization < TOL and maximum_path_marginal < TOL,
        "ternary_path_restriction_and_palette_covariance_pass": max(colored_checks["path_restriction_residual"], colored_checks["palette_covariance_residual"]) < TOL,
        "uniform_character_resolution_equals_ternary_colored_law": colored_checks["character_resolution_residual"] < TOL,
        "ternary_star_law_is_positive_normalized_and_mu_one_third": colored_checks["star_minimum_effect_eigenvalue"] > -TOL and max(colored_checks["star_normalization_residual"], colored_checks["star_mu_one_third_marginal_residual"]) < TOL,
        "homology_register_fails_genesis_availability_gate": first_cycle_stage == 4,
        "cone_completion_transports_but_does_not_select_internal_state": cone_checks["cone_factorization_residual"] < TOL,
        "raw_qutrit_label_gives_uniform_schedule_but_disturbs_phase": cone_checks["maximum_raw_label_schedule_uniformity_residual"] < TOL and cone_checks["maximum_raw_label_phase_disturbance"] > 0.5,
        "central_qnd_binary_read_is_not_generically_uniform": max(row["binary_uniformity_residual"] for row in cone_checks["central_qnd_read"]) > 0.4,
    }

    payload = {
        "experiment": "existing-sector identification for the global colored schedule",
        "verdict": (
            "ALGEBRAIC Z3 MATCH / STRICT PHYSICAL REUSE FAIL. Replacing the binary "
            "schedule by a ternary palette phase makes it an exact character of "
            "the existing Z3^2 ledger and retains a positive all-depth mu=1/3 "
            "effect net. But the actual homology qutrit first exists at stage 4, "
            "the history cone acts as identity on the internal qutrit and selects "
            "no schedule, and publishing the internal raw qutrit label dephases "
            "the free quantum phase. Thus the frozen architecture cannot identify "
            "lambda with an existing register at zero cost. A no-new-state-parameter "
            "branch exists only by choosing the recorded-label lift s=1/3 and using "
            "its durable label record as lambda; otherwise lambda remains an extra "
            "classical boundary coordinate."
        ),
        "group_theory": {
            "hom_Z3_squared_to_Z2_count": len(hom_z2),
            "hom_Z3_squared_to_Z3_count": len(hom_z3),
            "nontrivial_Z3_character_count": len(nontrivial_z3),
            "nontrivial_characters_invariant_under_causal_middle_swap": len(invariant_z3),
            "selected_character": "lambda(a,b)=b mod 3",
            "uniform_fiber_counts": fiber_counts,
            "causal_automorphism_residual": automorphism_residual,
            "direct_sum_spectator_transport_violations": direct_sum_transport_violations,
            "inherited_enumerated_homology_pushforward_residual": inherited_pushforward_residual,
            "consequence": (
                "binary lambda cannot be a conserved character of the odd-order "
                "ledger; ternary lambda can, and one nonzero character line is "
                "preserved by the certified causal middle swap"
            ),
        },
        "ternary_colored_law": {
            **colored_checks,
            "mu": 1.0 / 3.0,
            "retained_maximum_whole_geometry_TV": sharp_geometry_tv / 3.0,
            "retained_same_s_whole_geometry_TV": sharp_same_s_tv / 3.0,
            "signal_relative_to_binary_mu_one_half_schedule": 2.0 / 3.0,
        },
        "physical_availability": {
            "first_stage_with_nonzero_H1": first_cycle_stage,
            "homology_available_at_genesis": False,
            "using_cycle_character_at_genesis_would_require": (
                "preallocating an unsupported future-topology register or treating "
                "it as independent boundary data"
            ),
        },
        "cone_and_internal_qutrit": cone_checks,
        "three_way_tradeoff": {
            "preserve_free_quantum_phase_and_keep_uniform_schedule": (
                "requires an independent schedule coin/register; effects I/3 do not read the qutrit"
            ),
            "reuse_raw_qutrit_label_as_ternary_schedule": (
                "uniform for every sigma_v, but durable classical publication sends sigma_v to I3/3"
            ),
            "reuse_qnd_central_qutrit_read": (
                "preserves sigma_v, but is binary and has probabilities (s,1-s), uniform only at v=1/4"
            ),
            "minimal_absorption_branch": (
                "choose the already classified recorded-label lift s=1/3 and let "
                "the same durable raw-label record be the palette phase; this adds "
                "no second state coordinate but selects a record policy and gives "
                "up the free coherent qutrit phase"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "all homomorphisms Z3^2->Z2 and Z3 are exhausted"},
            {"check": "2. Observable well-defined", "status": "CLEAN WITH SCOPE", "note": "the surviving ternary character is invariant under the certified marked-support automorphism; no full GL(2,3)-invariance is claimed"},
            {"check": "3. Smuggled assumptions", "status": "CAUGHT", "note": "an H1 register that first appears at stage 4 is not counted as a genesis register"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "algebraic type, causal availability, and boundary-state selection are reported separately"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "ternary scheduling retains exactly 2/3 of the binary schedule signal; raw-label publication can disturb the qutrit by trace distance 2/3"},
            {"check": "6. Simplest alternative", "status": "CAUGHT", "note": "a state-preserving uniform instrument with effects I/3 is merely an independent coin written as a qutrit instrument"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "a pre-stage-4 conserved trit, a cone map selecting one internal state, or a uniform nondisturbing informative qutrit read would reverse the strict-reuse verdict"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "binary_schedule_is_existing_conserved_character": False,
            "ternary_schedule_has_exact_existing_Z3_character_dictionary": True,
            "ternary_schedule_effect_net_is_viable": True,
            "homology_character_is_physically_available_at_genesis": False,
            "cone_completion_selects_or_generates_schedule": False,
            "internal_qutrit_can_supply_uniform_raw_label": True,
            "internal_qutrit_supplies_classical_schedule_without_phase_cost": False,
            "strict_zero_cost_existing_register_identification": False,
            "conditional_no_second_state_coordinate_branch": "recorded-label lift s=1/3",
            "recommended_architecture": (
                "do not add a second free coupling; either retain lambda explicitly "
                "as one classical coordinate of the global boundary state, or adopt "
                "the recorded-label lift and acknowledge that this selects the "
                "internal record policy and removes the coherent phase freedom"
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    path_table = "\n".join(
        "| {records} | {minimum_effect_eigenvalue:.3e} | {normalization_residual:.3e} | {mu_one_third_marginal_residual:.3e} |".format(**row)
        for row in colored_checks["path_rows"]
    )
    raw_table = "\n".join(
        f"| {row['internal_visibility']:.2f} | {row['input_s']:.6f} | {row['post_publication_s']:.6f} | {row['state_trace_distance']:.6f} |"
        for row in cone_checks["raw_label_publication"]
    )

    markdown = f"""# Existing-sector identification for the global schedule

## Verdict

**ALGEBRAIC `Z3` MATCH / STRICT PHYSICAL REUSE FAIL.**

There is a clean algebraic unification, but not a cost-free physical one.
The binary schedule cannot be a nontrivial character of the existing
`Z3 x Z3` ledger: exhaustive enumeration gives

```text
|Hom(Z3^2,Z2)| = {len(hom_z2)}.
```

That sole map is trivial.  In contrast,

```text
|Hom(Z3^2,Z3)| = {len(hom_z3)},    nontrivial = {len(nontrivial_z3)}.
```

The read `lambda(a,b)=b` is uniform on a uniform ledger state, is unchanged by
the certified causal middle swap, and is transported unchanged when the
spectator homology summand is appended.  A three-color schedule therefore has
exactly the right character dictionary.

## The viable ternary law

Using a fixed three-color palette on the path gives a positive, normalized,
restriction-consistent all-depth construction with `mu=1/3`:

| records | minimum eigenvalue | normalization | marginal residual |
|---:|---:|---:|---:|
{path_table}

Resolving the color branch by `lambda(a,b)=b` and averaging the nine uniform
ledger values reproduces the ternary colored POVM with residual
`{colored_checks['character_resolution_residual']:.3e}`.  Simultaneously
rotating the palette and `lambda` has residual
`{colored_checks['palette_covariance_residual']:.3e}`.  The three-leg star also
passes positivity, normalization, and `mu=1/3` marginals.

The price relative to the path-optimized binary schedule is exact and modest:
the retained signal is `2/3` as large.  The maximum whole-geometry TV becomes
`{sharp_geometry_tv / 3.0:.6f}` rather than `{sharp_geometry_tv / 2.0:.6f}`.

## Why this is not yet physical identification

The actual homology register first exists at stage `{first_cycle_stage}`.
The schedule must already be shared when disconnected support components are
assigned their old marginals.  Using the future cycle character at genesis
would therefore preallocate unsupported topology—the same locality error the
cycle-compensator audit excluded.  Matching group types is not matching
registers.

The constructive cone does not repair this.  Its map is

```text
Q = <Omega_history| tensor I3,
```

and transports every internal qutrit state unchanged, with worst conditioned
residual `{cone_checks['cone_factorization_residual']:.3e}`.  It supplies no
schedule value and selects no qutrit state.

## Can the free boundary qutrit do both jobs?

Every previously classified `sigma_v` has uniform raw-label diagonal, so a
raw-label publication produces a perfect uniform three-color schedule.  But
making that label a durable classical record dephases the qutrit:

| `v` | input `s` | post-publication `s` | trace distance |
|---:|---:|---:|---:|
{raw_table}

At the coherent endpoint the state moves by trace distance
`{cone_checks['maximum_raw_label_phase_disturbance']:.6f}` and `s` falls from
`1` to `1/3`.  Conversely, the nondemolition central read
`{{P_+,P_perp}}` preserves `sigma_v`, but it is binary and has probabilities
`(s,1-s)`; it is uniform only at the specially tuned `v=1/4`.

A three-outcome instrument with effects `I3/3` is uniform and can preserve the
state, but it contains no qutrit information.  It is just the independent
schedule coin rewritten as an instrument, not an identification.

## The narrowed architecture

There are now two honest branches:

```text
preserve the free quantum phase:
    keep lambda as one explicit classical coordinate of the global boundary state

avoid a second state coordinate:
    select the recorded-label lift s=1/3 and use its same durable label as lambda
```

The second branch is economical, but it is not free: it chooses the internal
record policy and gives up the coherent qutrit phase.  The first retains the
quantum programme but leaves one additional global classical coordinate.
Neither is a new local coupling, and the ternary character match shows that
the extra coordinate has the same `Z3` language as the existing ledger rather
than being an arbitrary bit.

## Gates

| test | status |
|---|---|
{test_table}

## Decision

The requested strict identification fails under the frozen assumptions.  The
useful positive result is narrower: **the optimal candidate is ternary, not
binary, and its law is exactly character-compatible with the CST ledger.**
What remains is a placement/state question, not another search for a local
dynamical coupling.
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "hom_Z3_squared_to_Z2": len(hom_z2),
        "hom_Z3_squared_to_Z3": len(hom_z3),
        "first_cycle_stage": first_cycle_stage,
        "ternary_mu": 1.0 / 3.0,
        "ternary_geometry_TV": sharp_geometry_tv / 3.0,
        "maximum_qutrit_phase_disturbance": cone_checks["maximum_raw_label_phase_disturbance"],
        "strict_zero_cost_reuse": False,
    }, indent=2))


if __name__ == "__main__":
    main()
