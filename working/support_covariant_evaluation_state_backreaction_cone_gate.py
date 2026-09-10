"""Smallest covariant evaluation-state cone for decorated CST backreaction.

An arbitrary terminal cap would make state-selected backreaction tautological.
This gate instead uses two predeclared, full-support, GL(2,3)-invariant caps:

* the constant cap Omega=1 in the canonical decorated-state basis;
* the inverse-potential cap Omega=1/V, the factorized Doob control.

For a terminal cap at horizon N, backward cone completion is

    h_n(s) = sum_t Q_n(t|s) h_{n+1}(t),

and the normalized event law is

    P_n(t|s) = Q_n(t|s) h_{n+1}(t) / h_n(s).

The h factors telescope, so a covariant cap preserves DGC whenever the raw
history weight is covariant.  The question is whether the smallest exact
archive cone contains a nonfactorizing h that changes the geometry marginal,
and whether that response is law-like or explicitly cap/horizon dependent.

Stage 3 is primary: every three-event Hasse graph is a forest, so over the
odd-order group the vertex charges determine all Hasse-edge marks.  Stage 4 is
reported only as a charge-coarse horizon check because cycle fibers first
appear there.

Nothing in this gate is promoted to the programme.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth


TOLERANCE = 1.0e-10
TP_P = 0.25
JSON_OUTPUT = HERE / "support_covariant_evaluation_state_backreaction_cone_gate.json"
REPORT_OUTPUT = HERE / "support_covariant_evaluation_state_backreaction_cone_gate_result.md"


def geometry_weight(n, ideal, maxima):
    return (TP_P ** len(maxima)) * ((1.0 - TP_P) ** (n - ideal.bit_count()))


def build_positive_transfers(group):
    states, _, source_event_counts = growth.build_growth(group, 4)
    transfers = {}
    counted_events = {}
    for n in (1, 2, 3):
        parents = states[n]
        children = states[n + 1]
        child_index = {state: index for index, state in enumerate(children)}
        transfer = np.zeros((len(children), len(parents)), dtype=float)
        event_count = 0
        for parent_index, (parent_mask, charges) in enumerate(parents):
            for ideal, maxima in growth.ideals_and_maxelts(parent_mask, n):
                child_mask_raw = growth.child_mask(parent_mask, n, ideal)
                child_mask, permutation, automorphisms = growth.canon_poset(
                    child_mask_raw, n + 1
                )
                geom = geometry_weight(n, ideal, maxima)
                for decorations in itertools.product(
                    range(group.order), repeat=len(maxima)
                ):
                    event_count += 1
                    raw_charges = list(charges) + [0]
                    newborn = 0
                    for maximum, decoration in zip(maxima, decorations):
                        raw_charges[maximum] = int(
                            group.add[raw_charges[maximum], decoration]
                        )
                        newborn = int(group.add[newborn, decoration])
                    raw_charges[n] = newborn
                    child_charges = growth.canonical_charge(
                        raw_charges, permutation, automorphisms, group.order
                    )
                    child = (child_mask, child_charges)
                    weight = geom * abs(
                        growth.event_weight(
                            group, charges, maxima, decorations
                        )
                    ) ** 2
                    transfer[child_index[child], parent_index] += weight
        transfers[n] = transfer
        counted_events[n] = event_count
        if event_count != source_event_counts[n]:
            raise AssertionError("event census drifted from source growth graph")
    return states, transfers, counted_events


def gl_2_3_actions():
    matrices = []
    for a, b, c, d in itertools.product(range(3), repeat=4):
        if (a * d - b * c) % 3:
            matrices.append((a, b, c, d))
    if len(matrices) != 48:
        raise AssertionError("GL(2,3) census failed")
    return matrices


def invariant_orbits(n, states, matrices):
    elements = joint.ELEMENTS
    element_index = {element: index for index, element in enumerate(elements)}
    state_index = {state: index for index, state in enumerate(states)}
    seen = set()
    orbits = []
    for index, (mask, charges) in enumerate(states):
        if index in seen:
            continue
        canonical_mask, permutation, automorphisms = growth.canon_poset(mask, n)
        orbit = set()
        for a, b, c, d in matrices:
            transformed = []
            for charge in charges:
                x, y = elements[charge]
                transformed.append(element_index[
                    ((a * x + b * y) % 3, (c * x + d * y) % 3)
                ])
            canonical_charges = growth.canonical_charge(
                transformed, permutation, automorphisms, joint.GROUP.order
            )
            orbit.add(state_index[(canonical_mask, canonical_charges)])
        seen.update(orbit)
        orbits.append(tuple(sorted(orbit)))
    if len(seen) != len(states):
        raise AssertionError("internal-symmetry orbits do not cover the state set")
    return tuple(orbits)


def orbit_basis(size, orbits):
    basis = np.zeros((size, len(orbits)), dtype=float)
    for column, orbit in enumerate(orbits):
        basis[list(orbit), column] = 1.0
    return basis


def orbit_invariance_residual(values, orbits):
    return max(
        max(abs(float(values[index] - values[orbit[0]])) for index in orbit)
        for orbit in orbits
    )


def state_potential(charges, charge_potential):
    return float(np.prod(charge_potential[np.asarray(charges, dtype=int)]))


def backward_completion(terminal, horizon, transfers):
    h = {horizon: np.asarray(terminal, dtype=float)}
    for n in range(horizon - 1, 0, -1):
        h[n] = transfers[n].T @ h[n + 1]
    return h


def normalized_transfer(raw_transfer, parent_h, child_h):
    normalized = raw_transfer * child_h[:, None] / parent_h[None, :]
    return normalized


def total_variation(first, second):
    return 0.5 * float(np.sum(np.abs(np.asarray(first) - np.asarray(second))))


def geometry_profile(probabilities, child_states, geometry_masks):
    return np.asarray([
        sum(
            probability
            for probability, (mask, _) in zip(probabilities, child_states)
            if mask == geometry_mask
        )
        for geometry_mask in geometry_masks
    ])


def completed_cap_diagnostics(
    name,
    horizon,
    terminal,
    states,
    transfers,
    orbits,
    charge_potential,
):
    h = backward_completion(terminal, horizon, transfers)
    normalized = {}
    row_residual = 0.0
    invariant_residual = 0.0
    for n in range(1, horizon):
        normalized[n] = normalized_transfer(
            transfers[n], h[n], h[n + 1]
        )
        row_residual = max(
            row_residual,
            float(np.max(np.abs(np.sum(normalized[n], axis=0) - 1.0))),
        )
        invariant_residual = max(
            invariant_residual,
            orbit_invariance_residual(h[n], orbits[n]),
        )
    invariant_residual = max(
        invariant_residual,
        orbit_invariance_residual(h[horizon], orbits[horizon]),
    )

    stage_two = states[2]
    chain_indices = [
        index for index, (mask, _) in enumerate(stage_two) if mask != 0
    ]
    neutral_chain_index = next(
        index
        for index in chain_indices
        if all(charge == 0 for charge in stage_two[index][1])
    )
    nonneutral_chain_indices = [
        index for index in chain_indices if index != neutral_chain_index
    ]

    root_relation_probability = None
    if horizon >= 2:
        first_probabilities = normalized[1][:, 0]
        root_relation_probability = float(sum(
            probability
            for probability, (mask, _) in zip(first_probabilities, stage_two)
            if mask != 0
        ))

    response = None
    if horizon >= 3:
        child_geometry_masks = tuple(sorted({
            mask for mask, _ in states[3]
        }))
        profiles = {
            index: geometry_profile(
                normalized[2][:, index], states[3], child_geometry_masks
            )
            for index in chain_indices
        }
        neutral_profile = profiles[neutral_chain_index]
        nonneutral_profiles = [
            profiles[index] for index in nonneutral_chain_indices
        ]
        nonneutral_mean = np.mean(nonneutral_profiles, axis=0)
        nonneutral_diameter = max(
            total_variation(first, second)
            for first in nonneutral_profiles
            for second in nonneutral_profiles
        )

        factored_values = np.asarray([
            h[2][index]
            * state_potential(stage_two[index][1], charge_potential)
            for index in chain_indices
        ])
        response = {
            "child_geometry_masks": list(child_geometry_masks),
            "neutral_chain_profile": neutral_profile.tolist(),
            "nonneutral_chain_mean_profile": nonneutral_mean.tolist(),
            "neutral_vs_nonneutral_geometry_TV": total_variation(
                neutral_profile, nonneutral_mean
            ),
            "nonneutral_internal_TV_diameter": nonneutral_diameter,
            "h_times_V_chain_values": factored_values.tolist(),
            "h_times_V_max_over_min": float(
                np.max(factored_values) / np.min(factored_values)
            ),
            "factorizes_as_geometry_over_V_on_chain": bool(
                np.max(factored_values) - np.min(factored_values)
                <= TOLERANCE
            ),
        }

    return {
        "name": name,
        "horizon": horizon,
        "terminal_minimum": float(np.min(terminal)),
        "terminal_maximum": float(np.max(terminal)),
        "full_support": bool(np.min(terminal) > 0),
        "row_normalization_residual": row_residual,
        "GL23_invariance_residual": invariant_residual,
        "root_first_birth_relation_probability": root_relation_probability,
        "stage_two_chain_geometry_response": response,
    }


def cone_rank_at_stage_two(horizon, states, transfers, orbits):
    mapped = orbit_basis(len(states[horizon]), orbits[horizon])
    for n in range(horizon - 1, 1, -1):
        mapped = transfers[n].T @ mapped
    representative_rows = [orbit[0] for orbit in orbits[2]]
    reduced = mapped[representative_rows, :]
    return {
        "terminal_invariant_cone_dimension": len(orbits[horizon]),
        "stage_two_invariant_sector_dimension": len(orbits[2]),
        "backward_linear_span_rank_at_stage_two": int(
            np.linalg.matrix_rank(reduced, tol=TOLERANCE)
        ),
        "full_invariant_stage_two_span_reached": bool(
            np.linalg.matrix_rank(reduced, tol=TOLERANCE) == len(orbits[2])
        ),
    }


def main():
    group = joint.GROUP
    states, transfers, event_counts = build_positive_transfers(group)
    matrices = gl_2_3_actions()
    orbits = {
        n: invariant_orbits(n, states[n], matrices) for n in (1, 2, 3, 4)
    }
    charge_potential = np.exp(
        -2.0 * growth.GAMMA * group.distance.astype(float)
    )

    max_stage_three_hasse_edges = max(
        growth.hasse_mask(mask, 3).bit_count()
        for mask, _ in states[3]
    )
    stage_three_archive_exact = max_stage_three_hasse_edges <= 2

    diagnostics = {}
    for horizon in (2, 3, 4):
        uniform = np.ones(len(states[horizon]), dtype=float)
        inverse_potential = np.asarray([
            1.0 / state_potential(charges, charge_potential)
            for _, charges in states[horizon]
        ])
        diagnostics[f"constant_cap_N{horizon}"] = completed_cap_diagnostics(
            "constant canonical-state cap",
            horizon,
            uniform,
            states,
            transfers,
            orbits,
            charge_potential,
        )
        diagnostics[f"inverse_potential_cap_N{horizon}"] = (
            completed_cap_diagnostics(
                "inverse-potential factorized cap",
                horizon,
                inverse_potential,
                states,
                transfers,
                orbits,
                charge_potential,
            )
        )

    cone_ranks = {
        "exact_archive_horizon_N3": cone_rank_at_stage_two(
            3, states, transfers, orbits
        ),
        "charge_coarse_horizon_N4": cone_rank_at_stage_two(
            4, states, transfers, orbits
        ),
    }

    constant_n3 = diagnostics["constant_cap_N3"]
    constant_n4 = diagnostics["constant_cap_N4"]
    inverse_n3 = diagnostics["inverse_potential_cap_N3"]
    inverse_n4 = diagnostics["inverse_potential_cap_N4"]
    constant_response_n3 = constant_n3[
        "stage_two_chain_geometry_response"
    ]["neutral_vs_nonneutral_geometry_TV"]
    constant_response_n4 = constant_n4[
        "stage_two_chain_geometry_response"
    ]["neutral_vs_nonneutral_geometry_TV"]
    inverse_response_n3 = inverse_n3[
        "stage_two_chain_geometry_response"
    ]["neutral_vs_nonneutral_geometry_TV"]
    inverse_response_n4 = inverse_n4[
        "stage_two_chain_geometry_response"
    ]["neutral_vs_nonneutral_geometry_TV"]

    maximum_row_residual = max(
        row["row_normalization_residual"] for row in diagnostics.values()
    )
    maximum_invariance_residual = max(
        row["GL23_invariance_residual"] for row in diagnostics.values()
    )

    result = {
        "experiment": "smallest covariant evaluation-state backreaction cone gate",
        "scope": {
            "raw_joint_kernel": (
                "symmetric single-type TP geometry times existing positive "
                "decorated event weight"
            ),
            "probability_scope": (
                "positive/Born-weight sequential process; not a quantum "
                "decoherence-functional or operator construction"
            ),
            "TP_probability": TP_P,
            "primary_horizon": 3,
            "primary_archive_is_exact": stage_three_archive_exact,
            "primary_reason": (
                "all three-event Hasse graphs are forests, so odd-group "
                "vertex incidence charges determine their edge marks"
            ),
            "horizon_4_status": (
                "charge-coarse crosscheck only; cycle-memory fibers are not retained"
            ),
            "programme_adoption": False,
            "numerical_tolerance": TOLERANCE,
        },
        "state_spaces": {
            "canonical_states_by_stage": {
                str(n): len(states[n]) for n in states
            },
            "GL23_invariant_orbits_by_stage": {
                str(n): len(orbits[n]) for n in orbits
            },
            "positive_events_by_parent_stage": {
                str(n): event_counts[n] for n in event_counts
            },
            "maximum_stage_three_Hasse_edges": max_stage_three_hasse_edges,
        },
        "covariant_cone_ranks": cone_ranks,
        "completed_cap_diagnostics": diagnostics,
        "comparison": {
            "constant_cap_exact_N3_geometry_response_TV": constant_response_n3,
            "inverse_potential_exact_N3_geometry_response_TV": inverse_response_n3,
            "constant_cap_charge_coarse_N4_geometry_response_TV": constant_response_n4,
            "inverse_potential_charge_coarse_N4_geometry_response_TV": inverse_response_n4,
            "constant_cap_response_horizon_N3_to_N4_change": abs(
                constant_response_n4 - constant_response_n3
            ),
            "constant_cap_root_relation_probabilities_N2_N3_N4": [
                diagnostics[f"constant_cap_N{n}"][
                    "root_first_birth_relation_probability"
                ]
                for n in (2, 3, 4)
            ],
            "inverse_potential_root_relation_probabilities_N2_N3_N4": [
                diagnostics[f"inverse_potential_cap_N{n}"][
                    "root_first_birth_relation_probability"
                ]
                for n in (2, 3, 4)
            ],
        },
        "DGC_and_normalization": {
            "maximum_completed_row_sum_residual": maximum_row_residual,
            "maximum_cap_and_h_invariance_residual": maximum_invariance_residual,
            "history_identity": (
                "product_path P = product_path Q times Omega(final)/h_1(root)"
            ),
            "DGC_reason": (
                "h telescopes, raw TP-plus-decoration history weights depend "
                "only on the final decorated causet, and both tested caps are covariant"
            ),
        },
        "premortem": {
            "analytical_test_first": (
                "CLEAN_AFTER_REDESIGN: arbitrary-cap existence was rejected as "
                "tautological; two predeclared invariant full-support caps are tested"
            ),
            "observable_well_defined": (
                "CLEAN: charge-conditioned next-geometry marginals on canonical "
                "states are compared"
            ),
            "smuggled_assumptions": (
                "CLEAN: the constant and inverse-potential caps are named state "
                "choices, not consequences of CST"
            ),
            "algorithm_artifact": (
                "CLEAN: deterministic exact-state sums; horizon dependence is "
                "reported rather than interpreted as dynamics"
            ),
            "effect_size": (
                "CLEAN: TV response, zero-response control, and horizon drift are explicit"
            ),
            "simplest_alternative": (
                "CLEAN: entropic terminal-state reweighting is the accepted "
                "explanation for the constant-cap response"
            ),
            "falsifiability": (
                "CLEAN: rank-one cone image or zero response for every invariant "
                "cap would close state-selected backreaction"
            ),
        },
        "decision": {
            "exact_covariant_positive_cone_contains_nonfactorizing_state": bool(
                not constant_n3["stage_two_chain_geometry_response"][
                    "factorizes_as_geometry_over_V_on_chain"
                ]
            ),
            "nonfactorizing_state_produces_geometry_response": bool(
                constant_response_n3 > TOLERANCE
            ),
            "factorized_control_produces_geometry_response": bool(
                inverse_response_n3 > TOLERANCE
            ),
            "response_is_independent_of_cap_choice": bool(
                abs(constant_response_n3 - inverse_response_n3) <= TOLERANCE
            ),
            "charge_coarse_N4_response_matches_exact_N3_response": bool(
                abs(constant_response_n4 - constant_response_n3) <= TOLERANCE
            ),
            "full_archive_projective_horizon_consistency_certified": False,
            "existing_law_selects_one_evaluation_state": False,
            "backreaction_classification": "state-available_but_not_law-derived",
            "programme_status_changed": False,
        },
        "interpretation": (
            "The smallest exact covariant archive cone already contains a "
            "full-support nonfactorizing evaluation state whose Doob-completed "
            "law is normalized, DGC, and charge-sensitive in its next-geometry "
            "marginal.  The inverse-potential cap gives zero charge response.  "
            "Therefore contextual covariant backreaction is mathematically "
            "available, but its presence and magnitude are selected by the "
            "evaluation/boundary state, not by the existing growth law.  The "
            "constant-cap response changes in the charge-coarse next-horizon "
            "check.  Because stage 4 omits cycle-memory fibers, this does not "
            "prove full-archive horizon dependence; it means projective "
            "horizon consistency is not certified."
        ),
    }

    JSON_OUTPUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    n3_response = constant_n3["stage_two_chain_geometry_response"]
    n4_response = constant_n4["stage_two_chain_geometry_response"]
    report = f"""# Covariant evaluation-state backreaction cone gate

## Verdict

**PASS for existence; FAIL for derivation.**  The smallest exact covariant
archive cone contains a positive nonfactorizing evaluation state that produces
a real charge-conditioned geometry response while preserving normalization and
DGC.  But a second equally covariant full-support cap produces zero response.
The existing law therefore permits backreaction without selecting it.

Nothing is promoted into the programme by this gate.

This is a theorem about the positive/Born-weight sequential process.  It does
not construct a quantum decoherence functional, Hilbert-space operator, or
quantum geometry state.

## Why this is the smallest honest cone

At stage 3 all Hasse graphs are forests (at most
{max_stage_three_hasse_edges} Hasse edges), so the `Z3 x Z3` vertex charges still
determine the complete Hasse-edge archive.  After quotienting vertex relabeling
and the 48-element `GL(2,3)` internal symmetry, the terminal positive cone has
{cone_ranks['exact_archive_horizon_N3']['terminal_invariant_cone_dimension']}
covariant rays.  Its backward image has rank
{cone_ranks['exact_archive_horizon_N3']['backward_linear_span_rank_at_stage_two']}
on the {cone_ranks['exact_archive_horizon_N3']['stage_two_invariant_sector_dimension']}
stage-2 invariant sectors: the full covariant stage-2 span is reached.

The stage-4 calculation is only a charge-coarse horizon check because cycle
fibers first appear there; it is not counted as a full-archive theorem.

## Two preregistered caps

For each cap `Omega`, backward completion defines

```text
h_n(s) = sum_t Q_n(t|s) h_(n+1)(t),
P_n(t|s) = Q_n(t|s) h_(n+1)(t)/h_n(s).
```

### Constant canonical-state cap

The full-support invariant choice `Omega=1` produces, at exact horizon 3,

```text
TV[next geometry | neutral chain,
   next geometry | nonneutral chain] = {constant_response_n3:.12g}.
```

All eight nonzero charges agree internally to TV
{n3_response['nonneutral_internal_TV_diameter']:.3e}.  The completed evaluation
state is strongly nonfactorizing: on the chain sectors, `h_2 V` spans a
max/min ratio {n3_response['h_times_V_max_over_min']:.12g}.

At the charge-coarse horizon-4 check the response is
{constant_response_n4:.12g}, a change of
{abs(constant_response_n4 - constant_response_n3):.12g}.  The root probability
of producing a relation also changes across horizons 2, 3 and 4:

```text
{diagnostics['constant_cap_N2']['root_first_birth_relation_probability']:.12g},
{diagnostics['constant_cap_N3']['root_first_birth_relation_probability']:.12g},
{diagnostics['constant_cap_N4']['root_first_birth_relation_probability']:.12g}.
```

Because stage 4 omits cycle-memory fibers, these changes do not prove genuine
full-archive horizon dependence.  They show that projective consistency has
not been certified by the available coarse extension.

### Inverse-potential control

The equally invariant full-support choice `Omega=1/V` gives exact-horizon-3
geometry-response TV {inverse_response_n3:.3e} and charge-coarse horizon-4 TV
{inverse_response_n4:.3e}.  It cancels charge context, as predicted by the
factorized Doob theorem.

## Normalization and DGC

All completed transition rows normalize to maximum residual
{maximum_row_residual:.3e}; cap and backward-state `GL(2,3)` covariance holds to
{maximum_invariance_residual:.3e}.  Along any event history,

```text
product P = product Q * Omega(final)/h_1(root).
```

The `h` factors telescope.  Since the raw TP-plus-decoration history weight
and both caps depend only on the final decorated causet, DGC follows
analytically at the primary exact-archive horizon.

## Meaning

The remaining branch is nonempty: a state can make conserved incidence context
backreact on geometry without sacrificing DGC.  But the result is not a new
law.  The response changes from {inverse_response_n3:.3e} to
{constant_response_n3:.6f} solely by changing the terminal evaluation state,
and the charge-coarse stage-4 extension does not reproduce the stage-3
magnitude.  Since that extension omits cycle memory, full-archive projective
horizon consistency remains open.

Thus the honest classification is:

```text
contextual covariant backreaction: state-available, not law-derived.
```

The next scientific question is no longer existence.  It is whether an
independent state principle selects a projectively consistent nonfactorizing
ray.  Without such a principle, choosing the responsive cap would be a boundary
condition, not an explanation.

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN AFTER REDESIGN | Arbitrary-cap existence rejected as tautological. |
| Observable | CLEAN | Charge-conditioned next-geometry marginal. |
| New assumption | CLEAN | Both caps remain explicit state choices. |
| Algorithm artifact | CLEAN | Deterministic state sums; horizon drift reported. |
| Effect size | CLEAN | Nonzero TV, zero control and drift all quantified. |
| Simplest alternative | CLEAN | Terminal-state reweighting is the interpretation. |
| Falsifiability | CLEAN | A rank-one image or universal zero response would have closed the branch. |
"""
    REPORT_OUTPUT.write_text(report, encoding="utf-8")

    print(json.dumps({
        "exact_invariant_terminal_cone_dimension": cone_ranks[
            "exact_archive_horizon_N3"
        ]["terminal_invariant_cone_dimension"],
        "exact_backward_span_rank": cone_ranks[
            "exact_archive_horizon_N3"
        ]["backward_linear_span_rank_at_stage_two"],
        "constant_cap_N3_geometry_response_TV": constant_response_n3,
        "inverse_potential_N3_geometry_response_TV": inverse_response_n3,
        "constant_cap_N4_coarse_response_TV": constant_response_n4,
        "maximum_row_normalization_residual": maximum_row_residual,
        "decision": result["decision"],
    }, indent=2))


if __name__ == "__main__":
    main()
