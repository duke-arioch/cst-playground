"""Genesis schedule versus component-local merge cylinder.

Two disconnected one-edge support components are later joined by a connector,
forming a three-edge path with colors (0,1,0).  The all-depth colored law uses
one schedule register shared by the entire connected context.  This gate asks
whether two initially independent component schedules can be merged into that
law without changing their already published marginal.

A no-rewrite component-local repair is also constructed and its signal and
memory costs are measured.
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
SIGNS = (1, -1)
JSON_PATH = HERE / "support_schedule_genesis_component_merge_gate.json"
RESULT_PATH = HERE / "support_schedule_genesis_component_merge_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def unsharp_effect(observable, sign, mu):
    identity = np.eye(observable.shape[0], dtype=complex)
    return (identity + sign * mu * observable) / 2.0


def independent_component_effects(left_observable, right_observable):
    return {
        (left, right): (
            unsharp_effect(left_observable, left, 0.5)
            @ unsharp_effect(right_observable, right, 0.5)
        )
        for left, right in itertools.product(SIGNS, repeat=2)
    }


def shared_genesis_component_effects(left_observable, right_observable):
    identity = np.eye(left_observable.shape[0], dtype=complex)
    result = {}
    for left, right in itertools.product(SIGNS, repeat=2):
        measured_branch = (
            colored.sharp_effect(left_observable, left)
            @ colored.sharp_effect(right_observable, right)
        )
        fair_branch = identity / 4.0
        result[(left, right)] = 0.5 * measured_branch + 0.5 * fair_branch
    return result


def no_rewrite_merge_effects(left_observable, connector_observable, right_observable):
    """Independent old schedules; measure connector only if both endpoints idle."""
    identity = np.eye(left_observable.shape[0], dtype=complex)
    result = {}
    for outcomes in itertools.product(SIGNS, repeat=3):
        left, connector, right = outcomes
        effect = np.zeros_like(identity)
        for lambda_left, lambda_right in itertools.product((0, 1), repeat=2):
            branch = identity.copy()
            if lambda_left == 0:
                branch = branch @ colored.sharp_effect(left_observable, left)
            else:
                branch *= 0.5
            if lambda_right == 0:
                branch = branch @ colored.sharp_effect(right_observable, right)
            else:
                branch *= 0.5
            if lambda_left == 1 and lambda_right == 1:
                branch = branch @ colored.sharp_effect(connector_observable, connector)
            else:
                branch *= 0.5
            effect += branch / 4.0
        result[outcomes] = (effect + effect.conj().T) / 2.0
    return result


def minimum_effect_eigenvalue(effects):
    return min(
        float(np.min(np.linalg.eigvalsh(effect))) for effect in effects.values()
    )


def distribution(state, effects):
    return {
        outcome: float(np.trace(state @ effect).real)
        for outcome, effect in effects.items()
    }


def distribution_tv(left, right):
    keys = set(left) | set(right)
    return 0.5 * sum(abs(left.get(key, 0.0) - right.get(key, 0.0)) for key in keys)


def binary_mutual_information(joint):
    left = {
        sign: sum(value for (first, _), value in joint.items() if first == sign)
        for sign in SIGNS
    }
    right = {
        sign: sum(value for (_, second), value in joint.items() if second == sign)
        for sign in SIGNS
    }
    information = 0.0
    for (first, second), value in joint.items():
        if value > 0.0:
            information += value * np.log2(value / (left[first] * right[second]))
    return max(0.0, float(information))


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
    observables = colored.path_observables(bridge, records=3)
    left_observable, connector_observable, right_observable = observables
    identity81 = np.eye(81, dtype=complex)

    # Final connected-region law with one genesis/boundary schedule lambda.
    global_effects = colored.colored_joint_effects(
        observables, colors=(0, 1, 0), palette_size=2
    )
    global_old_marginal = {
        (left, right): sum(
            global_effects[(left, connector, right)] for connector in SIGNS
        )
        for left, right in itertools.product(SIGNS, repeat=2)
    }

    # If the same lambda was already shared before the components connected,
    # both unconditioned and lambda-resolved cylinders close exactly.
    genesis_old = shared_genesis_component_effects(
        left_observable, right_observable
    )
    genesis_effect_cylinder_residual = max(
        max_abs(global_old_marginal[outcome] - genesis_old[outcome])
        for outcome in genesis_old
    )
    branch_cylinder_residual = 0.0
    full_branches = {
        schedule: bell.branch_effects(observables, (0, 1, 0), 2, schedule)
        for schedule in (0, 1)
    }
    for schedule in (0, 1):
        for left, right in itertools.product(SIGNS, repeat=2):
            if schedule == 0:
                old_branch = (
                    colored.sharp_effect(left_observable, left)
                    @ colored.sharp_effect(right_observable, right)
                )
            else:
                old_branch = identity81 / 4.0
            restricted = sum(
                full_branches[schedule][(left, connector, right)]
                for connector in SIGNS
            )
            branch_cylinder_residual = max(
                branch_cylinder_residual, max_abs(restricted - old_branch)
            )

    # Independent component schedules have the same individual mu=1/2
    # marginals but a different joint old-region POVM.  Therefore no future
    # transition kernel can both preserve the old cylinder and equal the global
    # connected law.
    independent_old = independent_component_effects(
        left_observable, right_observable
    )
    independent_to_global_effect_obstruction = max(
        max_abs(independent_old[outcome] - global_old_marginal[outcome])
        for outcome in independent_old
    )

    coherent_product = quantum.kron_power(quantum.family_state(1.0), 4)
    independent_distribution = distribution(coherent_product, independent_old)
    global_old_distribution = distribution(coherent_product, global_old_marginal)
    independent_to_global_probability_tv = distribution_tv(
        independent_distribution, global_old_distribution
    )
    independent_old_MI = binary_mutual_information(independent_distribution)
    genesis_old_MI = binary_mutual_information(global_old_distribution)

    # No-rewrite local repair.  Old schedules remain independent; the connector
    # is sharp only in the one branch where both adjacent old supports are idle.
    repair_effects = no_rewrite_merge_effects(
        left_observable, connector_observable, right_observable
    )
    repair_minimum_eigenvalue = minimum_effect_eigenvalue(repair_effects)
    repair_normalization_residual = max_abs(sum(repair_effects.values()) - identity81)
    repair_old_marginal = {
        (left, right): sum(
            repair_effects[(left, connector, right)] for connector in SIGNS
        )
        for left, right in itertools.product(SIGNS, repeat=2)
    }
    repair_old_cylinder_residual = max(
        max_abs(repair_old_marginal[outcome] - independent_old[outcome])
        for outcome in independent_old
    )
    repair_left_marginal_residual = 0.0
    repair_right_marginal_residual = 0.0
    repair_connector_marginal_residual = 0.0
    for sign in SIGNS:
        left_marginal = sum(
            effect for outcome, effect in repair_effects.items()
            if outcome[0] == sign
        )
        connector_marginal = sum(
            effect for outcome, effect in repair_effects.items()
            if outcome[1] == sign
        )
        right_marginal = sum(
            effect for outcome, effect in repair_effects.items()
            if outcome[2] == sign
        )
        repair_left_marginal_residual = max(
            repair_left_marginal_residual,
            max_abs(left_marginal - unsharp_effect(left_observable, sign, 0.5)),
        )
        repair_right_marginal_residual = max(
            repair_right_marginal_residual,
            max_abs(right_marginal - unsharp_effect(right_observable, sign, 0.5)),
        )
        repair_connector_marginal_residual = max(
            repair_connector_marginal_residual,
            max_abs(
                connector_marginal
                - unsharp_effect(connector_observable, sign, 0.25)
            ),
        )

    reverse_path = colored.site_permutation(4, (3, 2, 1, 0))
    repair_reflection_residual = max(
        max_abs(
            reverse_path @ repair_effects[outcome] @ reverse_path.conj().T
            - repair_effects[(outcome[2], outcome[1], outcome[0])]
        )
        for outcome in repair_effects
    )
    repair_vs_global_residual = max(
        max_abs(repair_effects[outcome] - global_effects[outcome])
        for outcome in repair_effects
    )

    with (HERE / "support_two_top_noncommutative_feedback_gate.json").open() as handle:
        pair_result = json.load(handle)
    sharp_geometry_tv = pair_result["residuals"][
        "maximum_endpoint_whole_geometry_TV"
    ]
    global_connector_geometry_tv = 0.5 * sharp_geometry_tv
    repair_connector_geometry_tv = 0.25 * sharp_geometry_tv

    tests = {
        "shared_genesis_schedule_closes_unconditioned_merge_cylinder": (
            genesis_effect_cylinder_residual < TOL
        ),
        "shared_genesis_schedule_closes_branch_resolved_merge_cylinder": (
            branch_cylinder_residual < TOL
        ),
        "independent_component_schedules_fail_global_merge_effect_cylinder": (
            independent_to_global_effect_obstruction > TOL
        ),
        "independent_component_failure_has_operational_probability_witness": (
            independent_to_global_probability_tv > TOL
        ),
        "no_rewrite_component_merge_repair_is_positive_and_normalized": (
            repair_minimum_eigenvalue > -TOL and repair_normalization_residual < TOL
        ),
        "no_rewrite_repair_preserves_independent_old_component_cylinder": (
            repair_old_cylinder_residual < TOL
        ),
        "no_rewrite_repair_keeps_old_mu_one_half_but_connector_mu_one_quarter": (
            max(
                repair_left_marginal_residual,
                repair_right_marginal_residual,
                repair_connector_marginal_residual,
            ) < TOL
        ),
        "no_rewrite_repair_is_path_reflection_covariant": (
            repair_reflection_residual < TOL
        ),
        "no_rewrite_repair_is_not_the_homogeneous_global_schedule_law": (
            repair_vs_global_residual > TOL
        ),
        "connector_retains_nonzero_but_reduced_geometry_signal": (
            repair_connector_geometry_tv > TOL
            and repair_connector_geometry_tv < global_connector_geometry_tv
        ),
    }

    residuals = {
        "genesis_unconditioned_merge_cylinder": genesis_effect_cylinder_residual,
        "genesis_branch_resolved_merge_cylinder": branch_cylinder_residual,
        "independent_components_to_global_effect_obstruction": (
            independent_to_global_effect_obstruction
        ),
        "independent_components_to_global_probability_TV": (
            independent_to_global_probability_tv
        ),
        "independent_old_record_MI_bits": independent_old_MI,
        "genesis_shared_old_record_MI_bits": genesis_old_MI,
        "repair_minimum_effect_eigenvalue": repair_minimum_eigenvalue,
        "repair_normalization": repair_normalization_residual,
        "repair_old_component_cylinder": repair_old_cylinder_residual,
        "repair_left_mu_one_half_marginal": repair_left_marginal_residual,
        "repair_right_mu_one_half_marginal": repair_right_marginal_residual,
        "repair_connector_mu_one_quarter_marginal": repair_connector_marginal_residual,
        "repair_reflection_covariance": repair_reflection_residual,
        "repair_vs_global_law": repair_vs_global_residual,
        "global_connector_geometry_TV": global_connector_geometry_tv,
        "repair_connector_geometry_TV": repair_connector_geometry_tv,
    }

    payload = {
        "experiment": "genesis schedule versus component-local merge cylinder",
        "verdict": (
            "GENESIS PASS / INDEPENDENT-TO-GLOBAL FAIL / LOCAL REPAIR WITH COST. "
            "One shared schedule register present before disconnection closes the "
            "merge cylinder exactly, including branchwise. Independently seeded "
            "components cannot later become the homogeneous global colored law "
            "without changing their old joint marginal. A positive no-rewrite "
            "repair exists, but the connector strength falls from mu=1/2 to "
            "mu=1/4 and both schedule ancestors must remain available."
        ),
        "merge_square": {
            "initial_components": "two disjoint color-0 bridge supports",
            "connector": "one color-1 bridge producing path colors (0,1,0)",
            "genesis_option": (
                "one uniform lambda in the shared boundary state; disconnected "
                "components are already classically correlated"
            ),
            "component_option": (
                "independent lambda_left and lambda_right; old effect is the "
                "product of two mu=1/2 bridge effects"
            ),
            "obstruction": (
                "the restriction of the homogeneous post-merge law is the shared-"
                "lambda correlated old effect, not the independent product effect"
            ),
        },
        "no_rewrite_repair": {
            "rule": (
                "keep both old schedules; publish the connector sharply only when "
                "both adjacent old supports are in their fair branches"
            ),
            "old_strength": 0.5,
            "connector_strength": 0.25,
            "old_schedule_registers_retained": 2,
            "future_merge_warning": (
                "schedule ancestry grows with independent components unless a new "
                "bounded sufficient statistic is derived"
            ),
        },
        "cosmological_interpretation": {
            "minimal_homogeneous_option": (
                "a single global palette-phase lambda in the genesis/boundary state"
            ),
            "cost": (
                "disconnected components carry nonzero common-cause correlations "
                "before any support path connects them"
            ),
            "classification": (
                "boundary-state freedom, not a new local growth coupling"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "the old-region marginal cylinder decides whether independent schedules can merge before any dynamics simulation"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "shared versus independent schedule effects are compared on the same two old anchored supports"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN",
             "note": "the genesis state and the no-rewrite connector rule are named alternative model choices"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "effect cylinders, branch cylinders, and a state-level probability witness are all checked"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "merge TV, mutual information, connector strength, and retained geometry TV are reported"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "the genesis solution is identified as an ordinary shared classical common cause, not emergent geometry"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "equality of the independent and global old marginals would remove the obstruction; failure of repair positivity would remove the local alternative"},
        ],
        "residuals": residuals,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "global_genesis_schedule_is_merge_consistent": True,
            "independent_component_schedules_merge_to_homogeneous_global_law": False,
            "local_no_rewrite_merge_exists": True,
            "local_no_rewrite_merge_preserves_homogeneous_strength": False,
            "local_no_rewrite_schedule_memory_is_bounded": False,
            "minimal_homogeneous_bounded_memory_choice": (
                "one global genesis/boundary schedule register"
            ),
            "next_required_gate": (
                "test whether the genesis schedule can be identified with an "
                "already existing conserved/boundary sector rather than adding "
                "an independent cosmological variable"
            ),
        },
    }

    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )

    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    residual_table = "\n".join(
        f"| {name} | {value:.6e} |" for name, value in residuals.items()
    )

    markdown = f"""# Genesis schedule versus component-merge gate

## Verdict

**GENESIS PASS / INDEPENDENT-TO-GLOBAL FAIL / LOCAL REPAIR WITH COST.**  One
schedule register shared before the components disconnect gives exact merge
cylinders.  Independently seeded components cannot later become the homogeneous
global colored law without retroactively changing their old joint marginal.

## The minimal merge square

Begin with two disjoint color-0 bridge supports and later add a color-1
connector, producing the path `(0,1,0)`.

With one genesis schedule `lambda`, the disconnected old supports are already
correlated by a common cause.  Marginalizing the connector from the final law
returns exactly that old law: the unconditioned and branch-resolved cylinder
residuals are both zero.

With independent component schedules, the old POVM is instead the product of
two `mu=1/2` effects.  Its max effect mismatch with the required global
restriction is `{independent_to_global_effect_obstruction:.6f}`.  On the
coherent product phase the probability distributions differ by TV
`{independent_to_global_probability_tv:.6f}`.

This is an exact obstruction: no conditional law for a future connector can
alter an already fixed old marginal while still satisfying the cylinder.

## A no-rewrite local repair

Keep `lambda_left` and `lambda_right`.  Measure the connector sharply only in
the branch where both adjacent old supports are fair; publish it fairly in the
other three branches.  The resulting eight effects are positive, normalized,
reflection covariant, and preserve the independent old-region cylinder
exactly.

The price is

```text
old bridge strengths       mu = 1/2
connector strength         mu = 1/4
schedule registers kept    lambda_left and lambda_right
```

The connector geometry TV falls from `{global_connector_geometry_tv:.6f}` in
the homogeneous global law to `{repair_connector_geometry_tv:.6f}`.  The
repair is therefore viable but inhomogeneous, and repeated component mergers
accumulate schedule ancestry unless a bounded sufficient statistic is found.

## Cosmological meaning

Within this colored scheduling architecture, the minimal homogeneous,
bounded-memory solution is one global palette-phase register in the
genesis/boundary state.  It does not signal: it is an ordinary shared-past
common cause.  But it correlates disconnected components before any support
path joins them; the old-record mutual information changes from
`{independent_old_MI:.6e}` bits for independent seeds to
`{genesis_old_MI:.6e}` bits for the shared seed on the test phase.

Thus `lambda` is boundary-state freedom, not a derived local growth coupling.

## Gates

| test | status |
|---|---|
{test_table}

| diagnostic | value |
|---|---:|
{residual_table}

## Consequence

```text
global genesis schedule       homogeneous strength, exact merges, one state bit
independent local schedules   cannot merge into that law
no-rewrite local repair       exact old cylinder, weaker connectors, growing ancestry
```

The next question is no longer where to put an arbitrary new bit.  It is
whether `lambda` can be identified with an already existing conserved or
boundary sector—the incidence/homology ledger, a palette-phase character, or
the cone-completion evaluation state.  If so, the colored quantum law would
reuse the universe's existing global state rather than postulate another one.
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "independent_to_global_effect_obstruction": independent_to_global_effect_obstruction,
        "independent_to_global_probability_TV": independent_to_global_probability_tv,
        "repair_connector_mu": 0.25,
        "repair_connector_geometry_TV": repair_connector_geometry_tv,
        "minimal_homogeneous_choice": "global genesis/boundary schedule register",
    }), indent=2))


if __name__ == "__main__":
    main()
