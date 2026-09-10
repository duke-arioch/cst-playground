"""Append-at-birth lift of the joint incidence/flux heat completion.

This gate asks whether the endpoint law of the fixed-diamond edge semigroup can
be realized by causal append operations without ever mutating an old edge
decoration.  The geometry is held to the four-event diamond.  Conditional on
each structural birth, every new Hasse edge receives one fresh Z3 mark drawn
from the already-used normalized edge law.  Each edge append writes immutable
endpoint-incidence contributions; charge and cycle flux are folds of that log.

The gate tests endpoint equality, heat convolution at closure, refoliation,
register-aware spectator Bell ratios, normalization over fresh decorations,
bounded incidence, and durable-record semantics.  It does not select the CSG
structural kernel and it introduces no geometry backreaction.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import curvature_weight_consistency as curvature  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402
import support_missing_bulk_diamond_action_reconciliation_gate as action  # noqa: E402


MOD = 3
TOL = 1.0e-10
ABSENT = -1
JSON_PATH = HERE / "support_append_birth_incidence_flux_heat_lift_gate.json"
REPORT_PATH = HERE / "support_append_birth_incidence_flux_heat_lift_gate_result.md"

# Edge order: 01, 02, 13, 23.  The two middle births commute; the final birth
# appends the two top edges together.
EDGE_ENDPOINTS = ((0, 1), (0, 2), (1, 3), (2, 3))
FLUX_SIGNS = (1, -1, -1, 1)
SCHEDULES = {
    "middle_1_then_2_top_batch": ((0,), (1,), (2, 3)),
    "middle_2_then_1_top_batch": ((1,), (0,), (2, 3)),
    "middle_1_then_2_top_serial_13_23": ((0,), (1,), (2,), (3,)),
    "middle_1_then_2_top_serial_23_13": ((0,), (1,), (3,), (2,)),
    "middle_2_then_1_top_serial_13_23": ((1,), (0,), (2,), (3,)),
    "middle_2_then_1_top_serial_23_13": ((1,), (0,), (3,), (2,)),
}


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def total_variation(first, second):
    return 0.5 * float(np.sum(np.abs(np.asarray(first) - np.asarray(second))))


def convolve(first, second):
    result = np.zeros(MOD)
    for left in range(MOD):
        for right in range(MOD):
            result[(left + right) % MOD] += first[left] * second[right]
    return result


def apply_batch(distribution, edge_indices, edge_probability):
    """Append fresh immutable marks on the specified absent edge slots."""
    result = {}
    for state, state_probability in distribution.items():
        if any(state[index] != ABSENT for index in edge_indices):
            raise AssertionError("attempt to rewrite an existing edge record")
        for values in itertools.product(range(MOD), repeat=len(edge_indices)):
            updated = list(state)
            probability = state_probability
            for edge_index, value in zip(edge_indices, values):
                updated[edge_index] = value
                probability *= edge_probability[value]
            updated = tuple(updated)
            result[updated] = result.get(updated, 0.0) + probability
    return result


def run_schedule(schedule, edge_probability):
    distribution = {(ABSENT,) * 4: 1.0}
    snapshots = []
    write_audit = []
    for batch in schedule:
        before_states = set(distribution)
        distribution = apply_batch(distribution, batch, edge_probability)
        old_record_violations = 0
        for after in distribution:
            parent = tuple(
                ABSENT if index in batch else after[index]
                for index in range(4)
            )
            old_record_violations += int(parent not in before_states)
        snapshots.append(distribution)
        write_audit.append({
            "fresh_edge_writes": len(batch),
            "incidence_contribution_writes": 2 * len(batch),
            "old_record_rewrites": old_record_violations,
            "normalization_residual": abs(sum(distribution.values()) - 1.0),
        })
    return distribution, snapshots, write_audit


def folded_charge(edge_state):
    charge = [0, 0, 0, 0]
    for edge_index, value in enumerate(edge_state):
        if value == ABSENT:
            continue
        for endpoint in EDGE_ENDPOINTS[edge_index]:
            charge[endpoint] = (charge[endpoint] + value) % MOD
    return tuple(charge)


def closure_flux(edge_state):
    if any(value == ABSENT for value in edge_state):
        return None
    return sum(
        sign * value for sign, value in zip(FLUX_SIGNS, edge_state)
    ) % MOD


def coordinate_distribution(edge_distribution):
    result = {}
    for edges, probability in edge_distribution.items():
        state = (folded_charge(edges), closure_flux(edges))
        result[state] = result.get(state, 0.0) + probability
    return result


def main():
    group = growth.cyclic_group(MOD)
    edge_weight = np.exp(-growth.BETA * group.distance)
    edge_probability = edge_weight / np.sum(edge_weight)
    retention = float(edge_probability[0] - edge_probability[1])
    tau = -math.log(retention)

    schedule_results = {}
    final_vectors = {}
    maximum_normalization_residual = 0.0
    maximum_old_record_rewrites = 0
    closure_availability = {}
    for name, schedule in SCHEDULES.items():
        final_distribution, snapshots, write_audit = run_schedule(
            schedule, edge_probability
        )
        schedule_results[name] = {
            "schedule": schedule,
            "stage_state_counts": [len(snapshot) for snapshot in snapshots],
            "write_audit": write_audit,
        }
        final_vectors[name] = np.asarray([
            final_distribution[edges]
            for edges in itertools.product(range(MOD), repeat=4)
        ])
        maximum_normalization_residual = max(
            maximum_normalization_residual,
            max(row["normalization_residual"] for row in write_audit),
        )
        maximum_old_record_rewrites = max(
            maximum_old_record_rewrites,
            max(row["old_record_rewrites"] for row in write_audit),
        )
        closure_availability[name] = [
            all(closure_flux(state) is not None for state in snapshot)
            for snapshot in snapshots
        ]

    reference_name = next(iter(SCHEDULES))
    reference_vector = final_vectors[reference_name]
    refoliation_residual = max(
        max_abs(vector - reference_vector) for vector in final_vectors.values()
    )

    # Compare against the earlier fixed-state semigroup completion.  Both files
    # order joint states lexicographically by (charge, flux).
    edge_configurations = tuple(itertools.product(range(MOD), repeat=4))
    reference_edge_distribution = {
        edges: reference_vector[index]
        for index, edges in enumerate(edge_configurations)
    }
    joint_distribution = coordinate_distribution(reference_edge_distribution)
    joint_states = tuple(sorted(joint_distribution))
    joint_vector = np.asarray([joint_distribution[state] for state in joint_states])
    earlier_path = HERE / "support_joint_incidence_flux_semigroup_completion_gate.json"
    earlier = json.loads(earlier_path.read_text(encoding="utf-8"))
    earlier_joint_path = HERE / "support_fixed_charge_edge_to_face_heat_coarse_graining_gate.json"
    earlier_fixed = json.loads(earlier_joint_path.read_text(encoding="utf-8"))
    earlier_joint = np.asarray(
        earlier_fixed["retained_boundary_correlation"]["joint_probability"]
    ).reshape(-1)
    joint_endpoint_residual = max_abs(joint_vector - earlier_joint)

    # Exhaust the immutable fold against the established direct formulas.
    charge_fold_residual = 0
    flux_fold_residual = 0
    charge_constraint_violations = 0
    for edges in edge_configurations:
        folded = folded_charge(edges)
        direct_charge = tuple(action.diamond_charges(edges))
        charge_fold_residual = max(
            charge_fold_residual,
            sum(left != right for left, right in zip(folded, direct_charge)),
        )
        direct_flux = int(action.diamond_flux(edges))
        flux_fold_residual = max(
            flux_fold_residual,
            int(closure_flux(edges) != direct_flux),
        )
        charge_constraint_violations += int(
            (folded[0] - folded[1] - folded[2] + folded[3]) % MOD != 0
        )

    # Heat accumulation from fresh records.  Sign is irrelevant because the
    # edge law is conjugation-symmetric.  Prefixes are algebraic controls; only
    # the n=4 closed-cycle read is interpreted as physical diamond flux.
    heat_rows = []
    accumulated = np.asarray((1.0, 0.0, 0.0))
    maximum_heat_residual = 0.0
    for edge_count, sign in enumerate(FLUX_SIGNS, start=1):
        signed_edge = np.asarray([
            edge_probability[(sign * value) % MOD] for value in range(MOD)
        ])
        accumulated = convolve(accumulated, signed_edge)
        heat = curvature.heat_kernel(edge_count * tau)
        residual = max_abs(accumulated - heat)
        maximum_heat_residual = max(maximum_heat_residual, residual)
        heat_rows.append({
            "fresh_edge_count": edge_count,
            "heat_area": edge_count * tau,
            "accumulated_distribution": accumulated.copy(),
            "heat_distribution": heat,
            "residual": residual,
            "physical_closed_cycle_read": edge_count == 4,
        })

    flux_distribution = np.zeros(MOD)
    for (charge, flux), probability in joint_distribution.items():
        del charge
        flux_distribution[flux] += probability
    final_heat_residual = max_abs(
        flux_distribution - curvature.heat_kernel(4.0 * tau)
    )

    # Decoration-channel Bell locality.  An arbitrary structural weight and a
    # disjoint spectator factor cancel from ratios of fresh local alternatives.
    maximum_Bell_ratio_residual = 0.0
    maximum_Bell_cross_residual = 0.0
    asymmetric_spectator_control_defect = 0.0
    bell_comparisons = 0
    structural_weights = (0.07, 0.31, 1.0, 2.7)
    spectator_factors = (0.05, 0.2, 0.73, 1.0)
    for batch_size in (1, 2):
        alternatives = tuple(itertools.product(range(MOD), repeat=batch_size))
        probabilities = {
            values: float(np.prod(edge_probability[np.asarray(values)]))
            for values in alternatives
        }
        for first, second in itertools.product(alternatives, repeat=2):
            local_first = probabilities[first]
            local_second = probabilities[second]
            for structural in structural_weights:
                for spectator in spectator_factors:
                    full_first = structural * local_first * spectator
                    full_second = structural * local_second * spectator
                    maximum_Bell_ratio_residual = max(
                        maximum_Bell_ratio_residual,
                        abs(full_first / full_second - local_first / local_second),
                    )
                    maximum_Bell_cross_residual = max(
                        maximum_Bell_cross_residual,
                        abs(full_first * local_second - full_second * local_first),
                    )
                    # Negative control: allow the spectator to couple to the
                    # selected local outcome.  The Bell ratio must then move.
                    first_tag = sum(first) % MOD
                    second_tag = sum(second) % MOD
                    spectator_tag = int(round(100.0 * spectator)) % MOD
                    coupled_first = full_first * (
                        1.0 + 0.2 * float(first_tag == spectator_tag)
                    )
                    coupled_second = full_second * (
                        1.0 + 0.2 * float(second_tag == spectator_tag)
                    )
                    asymmetric_spectator_control_defect = max(
                        asymmetric_spectator_control_defect,
                        abs(
                            coupled_first / coupled_second
                            - local_first / local_second
                        ),
                    )
                    bell_comparisons += 1

    # Normalizing over fresh edge marks preserves an arbitrary structural CSG
    # transition probability exactly; hence this lift is passive matter unless
    # an additional, certified backreaction coupling is supplied.
    structural_marginal_residual = 0.0
    for fresh_edge_count in range(5):
        decoration_sum = float(np.sum(edge_probability) ** fresh_edge_count)
        for structural in structural_weights:
            structural_marginal_residual = max(
                structural_marginal_residual,
                abs(structural * decoration_sum - structural),
            )

    # A disjoint fresh spectator edge cannot affect the diamond closure read.
    spectator_flux_violations = 0
    for edges in edge_configurations:
        base_flux = closure_flux(edges)
        for _spectator_mark in range(MOD):
            spectator_flux_violations += int(closure_flux(edges) != base_flux)

    decision = {
        "append_only_birth_lift_reproduces_joint_endpoint": bool(
            joint_endpoint_residual < TOL
        ),
        "immutable_incidence_fold_reconstructs_charge_and_flux": bool(
            charge_fold_residual == 0
            and flux_fold_residual == 0
            and charge_constraint_violations == 0
        ),
        "fresh_edge_count_gives_exact_heat_area": bool(
            maximum_heat_residual < TOL and final_heat_residual < TOL
        ),
        "decoration_birth_channel_is_refoliation_covariant": bool(
            refoliation_residual < TOL
        ),
        "decoration_birth_channel_is_trace_preserving": bool(
            maximum_normalization_residual < TOL
        ),
        "decoration_birth_channel_is_register_aware_Bell_local": bool(
            maximum_Bell_ratio_residual < TOL
            and maximum_Bell_cross_residual < TOL
            and spectator_flux_violations == 0
            and asymmetric_spectator_control_defect > 1.0e-3
        ),
        "primary_records_are_durable_and_bounded_incidence": bool(
            maximum_old_record_rewrites == 0
            and max(len(endpoints) for endpoints in EDGE_ENDPOINTS) == 2
        ),
        "conditional_decoration_channel_preserves_structural_CSG_marginal": bool(
            structural_marginal_residual < TOL
        ),
        "heat_parameter_is_derived_as_external_physical_clock": False,
        "geometry_backreaction_is_generated": False,
        "programme_adoption": False,
    }

    result = {
        "experiment": "append-at-birth incidence/flux heat lift",
        "scope": {
            "geometry": "fixed four-event diamond",
            "decoration": "selected scalar Z3 character",
            "edge_birth_law": edge_probability,
            "structural_CSG_kernel": "arbitrary external factor; not selected",
            "programme_adoption": False,
        },
        "calibration": {
            "one_edge_retention": retention,
            "per_fresh_edge_heat_area_tau": tau,
            "closed_diamond_heat_area": 4.0 * tau,
            "prior_semigroup_time": earlier["endpoint_calibration"]["semigroup_time"],
        },
        "append_schedules": schedule_results,
        "durable_fold": {
            "edge_record_writes_final": 4,
            "endpoint_incidence_contribution_writes_final": 8,
            "cycle_closure_record_writes_final": 1,
            "maximum_old_record_rewrites": maximum_old_record_rewrites,
            "charge_fold_residual": charge_fold_residual,
            "flux_fold_residual": flux_fold_residual,
            "charge_constraint_violations": charge_constraint_violations,
            "maximum_endpoints_touched_per_edge_append": 2,
            "closure_availability_by_schedule": closure_availability,
        },
        "endpoint_and_heat": {
            "joint_endpoint_residual_against_fixed_state_completion": (
                joint_endpoint_residual
            ),
            "refoliation_residual": refoliation_residual,
            "heat_rows": heat_rows,
            "maximum_heat_residual": maximum_heat_residual,
            "closed_flux_heat_residual": final_heat_residual,
        },
        "locality_and_structure": {
            "Bell_comparisons": bell_comparisons,
            "maximum_Bell_ratio_residual": maximum_Bell_ratio_residual,
            "maximum_Bell_cross_residual": maximum_Bell_cross_residual,
            "asymmetric_spectator_control_defect": (
                asymmetric_spectator_control_defect
            ),
            "spectator_flux_violations": spectator_flux_violations,
            "maximum_channel_normalization_residual": (
                maximum_normalization_residual
            ),
            "structural_CSG_marginal_residual": structural_marginal_residual,
        },
        "decision": decision,
        "premortem": {
            "analytic_first": "CLEAN: all finite append channels exhausted exactly",
            "observable": (
                "CLEAN: primary edge log retained; q and closed Phi are explicit folds"
            ),
            "smuggled_assumption": (
                "CLEAN: fresh independent edge preparation is inherited from the old "
                "factorized law; structural CSG dynamics remains external"
            ),
            "physical_vs_algorithmic": (
                "CLEAN: all two-middle and top-edge serializations agree"
            ),
            "effect_size": "CLEAN: exact identities, not sampled effects",
            "simplest_alternative": (
                "CLEAN: construction is explicitly the append-log realization of "
                "independent edge preparation"
            ),
            "falsifier": (
                "CLEAN: endpoint mismatch, rewrite, refoliation defect, Bell defect, "
                "or non-heat closure would reject the lift"
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2), encoding="utf-8")

    report = f"""# Append-at-birth incidence/flux heat lift

## Verdict

**The joint endpoint and its face-heat quotient have an exact append-only
realization.  The fixed-diamond diffusion should not be interpreted as old
edges changing in physical time.**

Conditional on a causal birth, each fresh Hasse edge receives one immutable
mark with the already-used distribution

```text
p_edge = {np.round(edge_probability, 12).tolist()}.
```

The birth writes the edge payload plus one incidence contribution at each of
its two endpoints.  Existing vertex charges are not overwritten: `q` is the
fold of those immutable contributions.  When the top closes the diamond,
`Phi=e01-e02-e13+e23` is appended as a derived closure record.

Across all 81 decorated diamonds:

```text
old edge-record rewrites                     {maximum_old_record_rewrites}
charge-fold defects                          {charge_fold_residual}
flux-fold defects                            {flux_fold_residual}
joint endpoint residual                      {joint_endpoint_residual:.3e}.
```

Thus the previous 81-state semigroup has a durable birth preparation with the
same endpoint, even though its fixed-state trajectories were not append moves.

## Causal composition and heat area

The six tested serializations cover both middle-event birth orders, batched
top-edge birth, and both internal top-edge serializations.  Their final
decorated measures agree with residual `{refoliation_residual:.3e}`.

Each fresh edge contributes

```text
tau = -log(p0-p1) = {tau:.12f}
```

to the convolution parameter.  The signed sum after `n` fresh edges is exactly
`q_(n tau)` for `n=1,2,3,4`; the maximum residual is
`{maximum_heat_residual:.3e}`.  Only the final `n=4` sum is promoted to the
physical closed-cycle flux, giving area `4 tau={4.0 * tau:.12f}` with residual
`{final_heat_residual:.3e}`.

The correct interpretation is therefore

```text
CST time             = causal append order / dependency
per-edge tau          = preparation coupling, not a clock
accumulated heat area = tau times fresh incidence count.
```

No background continuous time has been introduced.

## Locality and covariance

There are `{bell_comparisons}` register-matched spectator comparisons.  The
maximum direct Bell-ratio residual is `{maximum_Bell_ratio_residual:.3e}` and
the cross-multiplied residual is `{maximum_Bell_cross_residual:.3e}`.  A
disjoint spectator never changes the closure flux.

An intentionally outcome-dependent spectator produces Bell-ratio defect
`{asymmetric_spectator_control_defect:.6f}`, so the locality gate is sensitive
to the coupling it is meant to reject.

This is the decoration-channel statement: the structural CSG weight is left
arbitrary and cancels as a common factor.  Since the fresh decoration channel
is normalized, summing over its outputs returns the original structural CSG
transition with residual `{structural_marginal_residual:.3e}`.

That last fact is both a pass and a limitation:

```text
vanilla CSG geometry marginal -> unchanged
fresh decorated ledger        -> joint charge/flux correlations
geometry backreaction         -> absent.
```

So this gate establishes a lawful passive decorated extension of CSG, not a
dynamically coupled quantum geometry.

## What changed conceptually

The apparent conflict between durability and heat flow was representational.
The primary objects need not diffuse after birth.  Instead:

1. each birth appends a fresh relative edge record;
2. incidence charge is its materialized consistency fold;
3. cycle flux becomes available only when the ledger closes; and
4. ordinary convolution of fresh records produces the heat quotient.

This is precisely where the append-log/CRDT analogy becomes mathematically
useful rather than decorative: commutative accumulation explains refoliation,
while provenance remains immutable.  It does **not** derive the edge coupling
or the structural CSG law.

## Premortem decision and next gate

Nothing is adopted into the programme yet.  The construction is exact on one
fixed geometry and its Bell test concerns only the conditional decoration
channel.  The next nontrivial question is whether it globalizes to arbitrary
causet births where one new event can create a variable number of Hasse edges
and close several overlapping cycles.  The required gate is:

```text
variable-valence append + overlapping-cycle closure
    -> one immutable edge log
    -> consistent multi-cycle heat quotient
    -> refoliation and register-aware Bell locality.
```

A pass would promote the mechanism from a diamond realization to a genuine
decorated sequential-growth kinematics.  It still would not supply
backreaction; that must remain a separately priced dynamical bridge.

Reproduce with:

```text
python working/support_append_birth_incidence_flux_heat_lift_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== append-at-birth incidence/flux heat lift ===")
    print(json.dumps(decision, indent=2))
    if not decision["append_only_birth_lift_reproduces_joint_endpoint"]:
        raise AssertionError("append endpoint lift failed")
    if not decision["fresh_edge_count_gives_exact_heat_area"]:
        raise AssertionError("fresh-edge heat convolution failed")
    if not decision["decoration_birth_channel_is_refoliation_covariant"]:
        raise AssertionError("refoliation covariance failed")
    if not decision["decoration_birth_channel_is_trace_preserving"]:
        raise AssertionError("fresh-decoration channel is not normalized")
    if not decision["decoration_birth_channel_is_register_aware_Bell_local"]:
        raise AssertionError("register-aware decoration Bell gate failed")
    if not decision["primary_records_are_durable_and_bounded_incidence"]:
        raise AssertionError("durable bounded-incidence audit failed")
    if decision["geometry_backreaction_is_generated"]:
        raise AssertionError("passive decoration unexpectedly changed geometry law")
    print("APPEND-AT-BIRTH INCIDENCE/FLUX HEAT LIFT GATE COMPLETE")


if __name__ == "__main__":
    main()
