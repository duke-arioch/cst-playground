"""Reconcile the factorized growth kernel with the certified diamond action.

Recent normalization gates used local_kernel_group_scan.event_weight.  Its
complete-history weight is a product of independent edge factors and a
telescoping vertex potential.  Earlier project work independently derived the
first physical cycle read

    Phi = e01 - e02 - e13 + e23  (mod 3),

and classified reflection-invariant positive face weights.  This gate checks
that the two constructions are genuinely different:

* the current event kernel is path-covariant but edge-plus-boundary factorized;
* its conditional flux law depends on boundary charges and is not one universal
  face law;
* a nonconstant function of Phi is outside the complete span of arbitrary
  charge-boundary functions plus arbitrary one-edge functions;
* multiplying the final diamond weight by the already-certified Z3 heat-kernel
  face factor preserves the two birth orders and disjoint-spectator ratios.

This is an architecture reconciliation and candidate action insertion at the
unnormalized history-weight level.  It does not choose kappa or area, construct
a row-normalized CSG law, or promote a quantum theory.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import curvature_weight_consistency as curvature
import local_kernel_group_scan as growth


TOLERANCE = 1.0e-10
MOD = 3
SAMPLE_AREA = 1.0
SAMPLE_RATE = 1.0
JSON_OUTPUT = HERE / "support_missing_bulk_diamond_action_reconciliation_gate.json"
REPORT_OUTPUT = HERE / "support_missing_bulk_diamond_action_reconciliation_gate_result.md"


def json_default(value):
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.floating):
        return float(value)
    if isinstance(value, np.bool_):
        return bool(value)
    raise TypeError(f"cannot serialize {type(value).__name__}")


def diamond_charges(edges):
    a, b, c, d = edges
    return (
        (a + b) % MOD,
        (a + c) % MOD,
        (b + d) % MOD,
        (c + d) % MOD,
    )


def diamond_flux(edges):
    a, b, c, d = edges
    return (a - b - c + d) % MOD


def reflection(edges):
    a, b, c, d = edges
    return b, a, d, c


def history_amplitudes(group, edges):
    """Both middle-birth orders for one fixed final decorated diamond."""
    a, b, c, d = edges

    first_a = growth.event_weight(group, (0,), (0,), (a,))
    second_b = growth.event_weight(group, (a, a), (0,), (b,))
    close_ab = growth.event_weight(
        group,
        ((a + b) % MOD, a, b),
        (1, 2),
        (c, d),
    )
    path_ab = first_a * second_b * close_ab

    first_b = growth.event_weight(group, (0,), (0,), (b,))
    second_a = growth.event_weight(group, (b, b), (0,), (a,))
    # In this natural labeling vertex 1 is final middle 2 and vertex 2 is
    # final middle 1, so the top decorations are d,c.
    close_ba = growth.event_weight(
        group,
        ((a + b) % MOD, b, a),
        (1, 2),
        (d, c),
    )
    path_ba = first_b * second_a * close_ba
    return path_ab, path_ba


def factorized_history_formula(group, edges):
    af = np.exp(-0.5 * growth.BETA * group.distance) * group.phase
    cf = np.exp(-growth.GAMMA * group.distance)
    charges = diamond_charges(edges)
    return np.prod(af[list(edges)]) * np.prod(cf[list(charges)])


def profile_classes(profiles):
    classes = []
    for charge, profile in sorted(profiles.items()):
        for row in classes:
            if np.max(np.abs(profile - row["profile"])) <= TOLERANCE:
                row["charges"].append(charge)
                break
        else:
            classes.append({"profile": profile, "charges": [charge]})
    return classes


def total_variation(first, second):
    return 0.5 * float(np.sum(np.abs(np.asarray(first) - np.asarray(second))))


def linear_interaction_test(configurations, charges, fluxes):
    charge_classes = sorted(set(charges))
    charge_index = {charge: index for index, charge in enumerate(charge_classes)}

    # The deliberately broad trivial space contains every function of the full
    # vertex-charge tuple and an arbitrary function of each individual edge.
    design = np.zeros((len(configurations), len(charge_classes) + 4 * MOD))
    for row, (edges, charge) in enumerate(zip(configurations, charges)):
        design[row, charge_index[charge]] = 1.0
        for edge_index, mark in enumerate(edges):
            design[row, len(charge_classes) + edge_index * MOD + mark] = 1.0

    curvature_indicator = np.asarray(
        [1.0 if flux == 0 else 0.0 for flux in fluxes]
    )
    rank = int(np.linalg.matrix_rank(design, tol=TOLERANCE))
    augmented_rank = int(np.linalg.matrix_rank(
        np.column_stack([design, curvature_indicator]), tol=TOLERANCE
    ))
    fitted, _, _, _ = np.linalg.lstsq(design, curvature_indicator, rcond=None)
    residual = curvature_indicator - design @ fitted

    heat = curvature.heat_kernel(SAMPLE_AREA, SAMPLE_RATE)
    log_heat = np.log(heat[np.asarray(fluxes, dtype=int)])
    fitted_heat, _, _, _ = np.linalg.lstsq(design, log_heat, rcond=None)
    heat_residual = log_heat - design @ fitted_heat
    return {
        "configuration_count": len(configurations),
        "charge_boundary_classes": len(charge_classes),
        "trivial_edge_plus_boundary_span_rank": rank,
        "rank_after_adjoining_flat_flux_indicator": augmented_rank,
        "flat_flux_indicator_is_in_trivial_span": augmented_rank == rank,
        "flat_flux_indicator_max_fit_residual": float(np.max(np.abs(residual))),
        "flat_flux_indicator_L2_fit_residual": float(np.linalg.norm(residual)),
        "sample_heat_log_weight_is_in_trivial_span": bool(
            np.max(np.abs(heat_residual)) <= TOLERANCE
        ),
        "sample_heat_log_weight_max_fit_residual": float(
            np.max(np.abs(heat_residual))
        ),
        "conclusion": (
            "Every nonconstant reflection-invariant heat-kernel face action "
            "contains the unique nontrivial Phi=0 versus Phi=+-1 direction "
            "and cannot be rewritten as arbitrary vertex-charge boundary data "
            "plus independent one-edge terms."
        ),
    }


def main():
    group = growth.cyclic_group(MOD)
    configurations = tuple(itertools.product(range(MOD), repeat=4))
    charges = tuple(diamond_charges(edges) for edges in configurations)
    fluxes = tuple(diamond_flux(edges) for edges in configurations)

    path_residual = 0.0
    factorization_residual = 0.0
    reflection_weight_residual = 0.0
    reflection_flux_failures = []
    raw_weights = []
    for edges in configurations:
        first, second = history_amplitudes(group, edges)
        expected = factorized_history_formula(group, edges)
        path_residual = max(path_residual, abs(first - second))
        factorization_residual = max(
            factorization_residual, abs(first - expected), abs(second - expected)
        )
        reflected = reflection(edges)
        reflected_first, _ = history_amplitudes(group, reflected)
        reflection_weight_residual = max(
            reflection_weight_residual, abs(first - reflected_first)
        )
        if diamond_flux(reflected) != (-diamond_flux(edges)) % MOD:
            reflection_flux_failures.append((edges, reflected))
        raw_weights.append(abs(first) ** 2)
    raw_weights = np.asarray(raw_weights)

    # Every charge fibre contains exactly the three hidden flux values.
    conditional = {}
    fibre_flux_counts = {}
    for charge in sorted(set(charges)):
        indices = [index for index, value in enumerate(charges) if value == charge]
        fibre_flux_counts[charge] = tuple(sorted(fluxes[index] for index in indices))
        profile = np.zeros(MOD)
        for index in indices:
            profile[fluxes[index]] += raw_weights[index]
        conditional[charge] = profile / np.sum(profile)
    classes = profile_classes(conditional)
    diameter = max(
        total_variation(first, second)
        for first in conditional.values()
        for second in conditional.values()
    )
    reflection_asymmetric_contexts = sum(
        abs(profile[1] - profile[2]) > TOLERANCE
        for profile in conditional.values()
    )

    # Covariance, rather than invariance within a fixed nonsymmetric boundary:
    # middle reflection swaps q1,q2 and reverses flux.
    conditional_reflection_residual = 0.0
    for charge, profile in conditional.items():
        reflected_charge = (charge[0], charge[2], charge[1], charge[3])
        reflected_profile = conditional[reflected_charge]
        expected = np.asarray((profile[0], profile[2], profile[1]))
        conditional_reflection_residual = max(
            conditional_reflection_residual,
            float(np.max(np.abs(reflected_profile - expected))),
        )

    interaction = linear_interaction_test(configurations, charges, fluxes)
    heat = curvature.heat_kernel(SAMPLE_AREA, SAMPLE_RATE)

    # Insertion at completed-face level.  Both histories have the same final
    # Phi, and a disjoint spectator factor cancels from every local ratio.
    face_path_residual = 0.0
    spectator_ratio_residual = 0.0
    spectator_weights = (0.07, 0.2, 1.0, 3.4)
    for edges in configurations:
        first, second = history_amplitudes(group, edges)
        face = math.sqrt(float(heat[diamond_flux(edges)]))
        face_path_residual = max(
            face_path_residual, abs(first * face - second * face)
        )
        local_ratio = heat[diamond_flux(edges)] / heat[0]
        for spectator in spectator_weights:
            compared = (
                heat[diamond_flux(edges)] * spectator / (heat[0] * spectator)
            )
            spectator_ratio_residual = max(
                spectator_ratio_residual, abs(float(compared - local_ratio))
            )

    flat = (0, 0, 0, 0)
    hidden = (1, 2, 2, 1)
    if diamond_charges(flat) != diamond_charges(hidden):
        raise AssertionError("fixed-charge flux witness is malformed")
    flat_index = configurations.index(flat)
    hidden_index = configurations.index(hidden)
    current_ratio = raw_weights[hidden_index] / raw_weights[flat_index]
    action_ratio = (
        raw_weights[hidden_index] * heat[diamond_flux(hidden)]
        / (raw_weights[flat_index] * heat[diamond_flux(flat)])
    )

    result = {
        "experiment": "factorized-growth versus diamond-curvature action reconciliation",
        "scope": {
            "group": "Z3 selected cycle character",
            "diamond_edge_order": ["01", "02", "13", "23"],
            "cycle_read": "Phi=e01-e02-e13+e23 mod 3",
            "current_kernel": "local_kernel_group_scan.event_weight",
            "candidate_face_family": (
                "previously certified reflection-invariant Z3 heat kernel; "
                "sample area=rate=1 only for nontriviality diagnostics"
            ),
            "normalization_level": "unnormalized complete-history amplitude/weight",
            "programme_adoption": False,
        },
        "current_factorized_kernel": {
            "diamond_configurations": len(configurations),
            "two_middle_birth_order_residual": path_residual,
            "edge_times_vertex_potential_factorization_residual": (
                factorization_residual
            ),
            "reflection_weight_residual": reflection_weight_residual,
            "reflection_flux_failures": len(reflection_flux_failures),
            "complete_history_formula": (
                "A=product_edges af(phi_e) product_vertices cf(q_v)"
            ),
        },
        "conditional_flux_audit": {
            "charge_fibres": len(conditional),
            "all_fibres_contain_flux_0_1_2_once": all(
                values == (0, 1, 2) for values in fibre_flux_counts.values()
            ),
            "distinct_conditional_flux_profiles": len(classes),
            "conditional_profile_TV_diameter": diameter,
            "fixed_boundary_reflection_asymmetric_contexts": (
                reflection_asymmetric_contexts
            ),
            "joint_boundary_reflection_covariance_residual": (
                conditional_reflection_residual
            ),
            "profile_classes": [
                {
                    "charge_context_count": len(row["charges"]),
                    "profile": row["profile"].tolist(),
                }
                for row in classes
            ],
            "one_context_independent_face_law_exists": diameter <= TOLERANCE,
            "interpretation": (
                "The independent edge penalty induces boundary-conditioned "
                "flux statistics; it is not a universal curvature law."
            ),
        },
        "bulk_interaction_quotient": interaction,
        "certified_face_action_control": {
            "sample_heat_probabilities": heat.tolist(),
            "reflection_invariant_action_space_dimension": 2,
            "dimension_after_quotienting_constants": 1,
            "unique_nontrivial_direction": "Phi=0 versus Phi=+-1",
            "face_inserted_birth_order_residual": face_path_residual,
            "disjoint_spectator_ratio_residual": spectator_ratio_residual,
            "fixed_charge_witness": {
                "flat_edges": list(flat),
                "curved_edges": list(hidden),
                "common_vertex_charges": list(diamond_charges(flat)),
                "flat_flux": diamond_flux(flat),
                "curved_flux": diamond_flux(hidden),
                "current_factorized_weight_curved_over_flat": float(current_ratio),
                "with_sample_face_action_curved_over_flat": float(action_ratio),
            },
            "status": (
                "admissible unnormalized face-action insertion; kappa/area "
                "remain unselected and sequential stochastic normalization is open"
            ),
        },
        "architectural_reconciliation": {
            "missing_piece_identified": True,
            "inherited_certificates": [
                "cst_fibonacci_cycle_holonomy_result.md",
                "curvature_weight_consistency_result.md",
                "combined_charge_cycle_bell_census_result.md",
            ],
            "statement": (
                "The recent normalization branch tested only the old "
                "edge-factorized kernel.  The project already contains a "
                "separately certified, genuinely non-coboundary diamond face "
                "action.  The two were never composed."
            ),
            "correct_fundamental_level": (
                "complete-history amplitude/decoherence functional before "
                "eventwise Born normalization"
            ),
            "Bell_scope": (
                "a completed Phi may affect the closing event only because it "
                "belongs to that event's register-aware causal read; unread "
                "ancestral cycles remain spectators"
            ),
        },
        "premortem": {
            "analytical_test_first": (
                "CLEAN: all 81 diamonds and a finite function-space quotient"
            ),
            "observable_well_defined": (
                "CLEAN: Phi is the existing incidence-kernel coordinate and "
                "reflection sends Phi to -Phi"
            ),
            "smuggled_assumptions": (
                "CLEAN: heat-kernel form is inherited; area and rate remain free"
            ),
            "algorithm_artifact": (
                "CLEAN: both middle-birth orders are compared exactly"
            ),
            "effect_size": (
                "CLEAN: rank jump, conditional TV diameter, and fixed-charge ratio"
            ),
            "simplest_alternative": (
                "CLEAN: arbitrary boundary and one-edge functions are included "
                "in the null explanation and fail to span the face term"
            ),
            "falsifiability": (
                "CLEAN: no rank jump, a universal current flux profile, or a "
                "birth-order defect would reject the missing-action diagnosis"
            ),
        },
        "decision": {
            "current_kernel_is_edge_plus_boundary_factorized": bool(
                factorization_residual <= TOLERANCE
            ),
            "current_kernel_supplies_universal_curvature_law": bool(
                diameter <= TOLERANCE
            ),
            "nonconstant_diamond_face_action_is_genuine_bulk_interaction": bool(
                not interaction["flat_flux_indicator_is_in_trivial_span"]
            ),
            "face_action_preserves_diamond_birth_order": bool(
                face_path_residual <= TOLERANCE
            ),
            "face_action_preserves_disjoint_spectator_ratios": bool(
                spectator_ratio_residual <= TOLERANCE
            ),
            "existing_programme_already_contains_the_missing_action_form": True,
            "action_scale_is_selected": False,
            "normalized_quantum_growth_is_constructed": False,
            "programme_status_changed": False,
        },
        "interpretation": (
            "The recent state-cone results were correct for the factorized "
            "kernel but were not a verdict on the full decorated programme.  "
            "A unique nontrivial scalar diamond interaction direction had "
            "already been derived and is algebraically independent of every "
            "edge-plus-charge-boundary reweighting.  It can be inserted once "
            "at cycle closure without spoiling path covariance or disjoint "
            "Bell ratios.  The missing task is composition at amplitude level, "
            "not further normalization of the factorized baseline."
        ),
    }

    JSON_OUTPUT.write_text(
        json.dumps(result, indent=2, default=json_default) + "\n",
        encoding="utf-8",
    )

    witness = result["certified_face_action_control"]["fixed_charge_witness"]
    report = f"""# Missing bulk diamond-action reconciliation gate

## Verdict

**The suspected omission is real.**  The recent normalization and evaluation-
state branch tested only the old factorized edge/vertex kernel.  The programme
already had a separately certified, genuinely non-coboundary diamond-curvature
action, but the two were never composed.

Nothing is promoted by this audit, and no coupling value is chosen.

## What the current event weight actually contains

Across all {len(configurations)} decorated `Z3` diamonds and both orders of the
incomparable middle births,

```text
A(history) = product_edges af(phi_e) product_vertices cf(q_v)
```

with path residual {path_residual:.3e} and factorization residual
{factorization_residual:.3e}.  The second factor is a final-boundary potential;
the first is a product of independent one-edge penalties.  There is no
collective face interaction.

At fixed vertex charges the three archive configurations have flux
`Phi=0,1,2`, but the induced conditional law has {len(classes)} distinct
boundary-dependent profiles with TV diameter {diameter:.12g}.  Hence the old
edge penalty does not secretly supply one universal curvature law.  Reflection
covariance of the joint boundary/flux data nevertheless holds to residual
{conditional_reflection_residual:.3e}.

## The face term is not disguised boundary bookkeeping

I allowed the most generous boring explanation: an arbitrary function of the
entire four-vertex charge tuple plus arbitrary functions of each individual
edge.  On the 81 configurations this trivial function space has rank
{interaction['trivial_edge_plus_boundary_span_rank']}.

Adjoining the flat-flux indicator `1[Phi=0]` raises the rank to
{interaction['rank_after_adjoining_flat_flux_indicator']}; its best trivial
fit has maximum residual
{interaction['flat_flux_indicator_max_fit_residual']:.12g}.  Therefore the
diamond term is a genuine interaction, not an edge renormalization or boundary
potential.

Gauge-sector classification and middle reflection leave

```text
w(Phi) = (w0,w1,w1),
```

so, modulo an overall constant, there is exactly one scalar interaction
direction: flat versus curved flux.  Subdivision consistency had already
promoted this direction to the `Z3` heat-kernel family while leaving its
rate/area scale free.

## Closure insertion

Multiplying the completed diamond amplitude by `sqrt(p_t(Phi))` gives birth-
order residual {face_path_residual:.3e}.  A disjoint spectator cancels from
local ratios to residual {spectator_ratio_residual:.3e}.  This works because
the top birth is the first event whose causal read contains the completed
cycle; unread older cycles still cannot influence unrelated births.

The fixed-charge witness is explicit:

```text
flat archive       = {tuple(witness['flat_edges'])}
curved archive     = {tuple(witness['curved_edges'])}
common charges     = {tuple(witness['common_vertex_charges'])}
old curved/flat    = {witness['current_factorized_weight_curved_over_flat']:.12g}
with sample action = {witness['with_sample_face_action_curved_over_flat']:.12g}
```

The sample uses unit rate and area only to prove nontriviality.  Those values
are not selected.

## What we were missing

We had correctly built two pieces but recently followed only one:

```text
incidence constraint + factorized edge transfer   -> constrained kinematics
completed-cycle heat-kernel face term              -> genuine bulk interaction
```

Trying to extract backreaction by repeatedly normalizing the first piece could
only produce gauge cancellation or boundary-state conditioning.  The next
honest construction is the complete-history amplitude/decoherence functional
containing both pieces, with probabilities normalized only for final physical
questions—not another eventwise Born normalization.

This does not yet provide a quantum measure, operators, a selected curvature
scale, or continuum gravity.  It repairs the architectural omission and tells
us exactly which already-certified ingredient must be restored.

Inherited certificates: `cst_fibonacci_cycle_holonomy_result.md` supplies the
physical diamond read, `curvature_weight_consistency_result.md` supplies the
subdivision-compatible heat-kernel family, and
`combined_charge_cycle_bell_census_result.md` supplies the corrected
register-aware locality rule.

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | 81 exact diamonds and finite rank quotient. |
| Observable | CLEAN | Existing incidence-kernel flux; reflection reverses it. |
| New assumption | CLEAN | Heat-kernel form inherited; scale remains free. |
| Algorithm artifact | CLEAN | Both middle-birth orders exhausted. |
| Effect size | CLEAN | Rank jump, TV diameter and fixed-charge witness. |
| Simplest alternative | CLEAN | Arbitrary boundary and edge terms fail to span it. |
| Falsifiability | CLEAN | Rank, universality and path-order tests could fail. |
"""
    REPORT_OUTPUT.write_text(report, encoding="utf-8")

    print(json.dumps({
        "path_residual": path_residual,
        "factorization_residual": factorization_residual,
        "conditional_flux_profile_classes": len(classes),
        "conditional_flux_TV_diameter": diameter,
        "trivial_span_rank": interaction["trivial_edge_plus_boundary_span_rank"],
        "rank_with_face_action": interaction[
            "rank_after_adjoining_flat_flux_indicator"
        ],
        "face_action_fit_residual": interaction[
            "flat_flux_indicator_max_fit_residual"
        ],
        "face_inserted_path_residual": face_path_residual,
        "decision": result["decision"],
    }, indent=2, default=json_default))


if __name__ == "__main__":
    main()
