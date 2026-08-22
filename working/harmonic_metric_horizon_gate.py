"""Finite-horizon harmonic/Doob metric gate for decorated CST growth.

The fully resolved event record makes the future metric diagonal.  This first
minimal gate asks whether its induced transition laws are complete, sew, and
are independent of the arbitrary terminal horizon/boundary condition.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import global_event_completeness_gate as global_gate  # noqa: E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(value) for value in item)
                 for item in joint.ELEMENTS)
TOL = 1.0e-10
MAX_STAGE = 4
MAX_HORIZON = 5


def metric_key(state):
    mask, charges = state
    return int(mask), tuple(int(charge) for charge in charges)


def backward_metric(states, horizon, terminal_weight):
    """Return h_n(s)=sum_e |w_e|^2 h_(n+1)(child_e)."""
    metric = {
        horizon: {
            state: float(terminal_weight(state)) for state in states[horizon]
        }
    }
    for stage in range(horizon - 1, 0, -1):
        rows = {}
        for state in states[stage]:
            total = 0.0
            for ideal, maxima, decorations, weight in global_gate.events(state):
                child = global_gate.child_state(
                    state, ideal, maxima, decorations
                )
                total += abs(weight) ** 2 * metric[stage + 1][child]
            rows[state] = float(total)
        metric[stage] = rows
    return metric


def backward_identity_one_beyond(states):
    """Identity-terminal metric at stage 5 without enumerating stage 5.

    Since h_5=1, h_4 is just the total outgoing event strength.  All earlier
    stages then use the ordinary backward recursion on enumerated children.
    """
    metric = {
        MAX_STAGE: {
            state: global_gate.event_strength(state)
            for state in states[MAX_STAGE]
        }
    }
    for stage in range(MAX_STAGE - 1, 0, -1):
        rows = {}
        for state in states[stage]:
            total = 0.0
            for ideal, maxima, decorations, weight in global_gate.events(state):
                child = global_gate.child_state(
                    state, ideal, maxima, decorations
                )
                total += abs(weight) ** 2 * metric[stage + 1][child]
            rows[state] = float(total)
        metric[stage] = rows
    return metric


def event_distribution(state, child_metric, parent_value):
    rows = []
    for ideal, maxima, decorations, weight in global_gate.events(state):
        child = global_gate.child_state(state, ideal, maxima, decorations)
        probability = abs(weight) ** 2 * child_metric[child] / parent_value
        rows.append({
            "label": (int(ideal), tuple(int(x) for x in decorations)),
            "child": child,
            "weight": weight,
            "probability": float(probability),
        })
    return rows


def completeness_residual(states, metric, horizon):
    worst = 0.0
    witness = None
    last_enumerated = max(states)
    for stage in range(1, min(horizon, last_enumerated + 1)):
        for state in states[stage]:
            if stage + 1 in metric:
                distribution = event_distribution(
                    state, metric[stage + 1], metric[stage][state]
                )
                total = sum(row["probability"] for row in distribution)
            else:
                # Elided identity terminal layer at horizon five.
                total = sum(abs(weight) ** 2
                            for _ideal, _maxima, _decorations, weight
                            in global_gate.events(state)) / metric[stage][state]
            residual = abs(total - 1.0)
            if residual > worst:
                worst = residual
                witness = {"stage": stage, "state": metric_key(state)}
    return float(worst), witness


def compare_transition_laws(states, metric_a, metric_b, stage):
    tvs = []
    witness = None
    for state in states[stage]:
        left = event_distribution(
            state, metric_a[stage + 1], metric_a[stage][state]
        )
        right = event_distribution(
            state, metric_b[stage + 1], metric_b[stage][state]
        )
        assert [row["label"] for row in left] == [row["label"] for row in right]
        tv = 0.5 * sum(abs(a["probability"] - b["probability"])
                       for a, b in zip(left, right))
        tvs.append(float(tv))
        if witness is None or tv > witness["total_variation"]:
            differences = sorted(
                ((abs(a["probability"] - b["probability"]), a, b)
                 for a, b in zip(left, right)),
                key=lambda row: row[0], reverse=True
            )
            delta, arow, brow = differences[0]
            witness = {
                "state": metric_key(state),
                "total_variation": float(tv),
                "largest_event_delta": float(delta),
                "event": {
                    "ideal": int(arow["label"][0]),
                    "decorations": [list(ELEMENTS[index])
                                    for index in arow["label"][1]],
                    "probability_a": arow["probability"],
                    "probability_b": brow["probability"],
                },
            }
    return {
        "stage": stage,
        "state_count": len(tvs),
        "maximum_total_variation": max(tvs),
        "mean_total_variation": float(np.mean(tvs)),
        "minimum_total_variation": min(tvs),
        "worst_witness": witness,
    }


def projective_metric_distance(metric_a, metric_b, stage):
    states = sorted(metric_a[stage], key=metric_key)
    a = np.asarray([metric_a[stage][state] for state in states], dtype=float)
    b = np.asarray([metric_b[stage][state] for state in states], dtype=float)
    a /= a.sum()
    b /= b.sum()
    return {
        "stage": stage,
        "total_variation": float(0.5 * np.sum(np.abs(a - b))),
        "maximum_coordinate_difference": float(np.max(np.abs(a - b))),
        "log_ratio_range": float(np.ptp(np.log(b / a))),
    }


def transformed_v_square(states, metric, horizon):
    """Check that endpoint metric factors preserve the raw V square."""
    raw_chain = growth.child_mask(0, 1, 1)
    chain_mask, _permutation, _automorphisms = growth.canon_poset(raw_chain, 2)
    initial = states[1][0]
    worst = 0.0
    raw_worst = 0.0
    endpoint_mismatch = 0
    witness = None
    for first in range(GROUP.order):
        first_weight = growth.event_weight(GROUP, (0,), (0,), (first,))
        first_chain = (chain_mask, (first, first))
        for second in range(GROUP.order):
            second_weight = growth.event_weight(
                GROUP, (first, first), (0,), (second,)
            )
            left_final = global_gate.child_state(
                first_chain, 1, (0,), (second,)
            )

            reverse_first_weight = growth.event_weight(
                GROUP, (0,), (0,), (second,)
            )
            reverse_chain = (chain_mask, (second, second))
            reverse_second_weight = growth.event_weight(
                GROUP, (second, second), (0,), (first,)
            )
            right_final = global_gate.child_state(
                reverse_chain, 1, (0,), (first,)
            )
            endpoint_mismatch += int(left_final != right_final)
            raw_left = first_weight * second_weight
            raw_right = reverse_first_weight * reverse_second_weight
            raw_worst = max(raw_worst, abs(raw_left - raw_right))
            if left_final != right_final:
                continue
            endpoint_factor = math.sqrt(
                metric[3][left_final] / metric[1][initial]
            )
            left = raw_left * endpoint_factor
            right = raw_right * endpoint_factor
            residual = abs(left - right)
            if residual > worst:
                worst = residual
                witness = {
                    "first_mark": list(ELEMENTS[first]),
                    "second_mark": list(ELEMENTS[second]),
                    "residual": float(residual),
                }
    return {
        "horizon": horizon,
        "raw_residual": float(raw_worst),
        "transformed_residual": float(worst),
        "endpoint_mismatch_count": endpoint_mismatch,
        "worst_witness": witness,
    }


def stage1_grouped_law(states, metric, horizon):
    state = states[1][0]
    rows = event_distribution(state, metric[2], metric[1][state])
    grouped = {
        "unlinked_empty_precursor": 0.0,
        "neutral_linked_mark": 0.0,
        "nonneutral_linked_marks": 0.0,
    }
    individual = []
    for row in rows:
        ideal, decorations = row["label"]
        probability = row["probability"]
        if ideal == 0:
            key = "unlinked_empty_precursor"
        elif decorations == (0,):
            key = "neutral_linked_mark"
        else:
            key = "nonneutral_linked_marks"
        grouped[key] += probability
        individual.append({
            "ideal": int(ideal),
            "decorations": [list(ELEMENTS[index]) for index in decorations],
            "probability": probability,
        })
    linked = grouped["neutral_linked_mark"] + grouped["nonneutral_linked_marks"]
    return {
        "horizon": horizon,
        **grouped,
        "total_linked": linked,
        "unlinked_to_linked_odds": (
            grouped["unlinked_empty_precursor"] / linked
        ),
        "unlinked_to_neutral_link_odds": (
            grouped["unlinked_empty_precursor"]
            / grouped["neutral_linked_mark"]
        ),
        "normalization_residual": abs(sum(grouped.values()) - 1.0),
        "individual_events": individual,
    }


def terminal_identity(_state):
    return 1.0


def terminal_charge_stress(state):
    """Positive factor-two stress test, not a proposed physical boundary."""
    _mask, charges = state
    return 2.0 if all(charge == 0 for charge in charges) else 1.0


def terminal_geometry_stress(state):
    """Positive factor-two stress test, not a proposed physical boundary."""
    mask, _charges = state
    return 2.0 if mask == 0 else 1.0


def main():
    states, _transfers, event_counts = growth.build_growth(GROUP, MAX_STAGE)
    identity = {
        horizon: backward_metric(states, horizon, terminal_identity)
        for horizon in range(2, MAX_STAGE + 1)
    }
    identity[MAX_HORIZON] = backward_identity_one_beyond(states)

    completeness = {}
    for horizon, metric in identity.items():
        residual, witness = completeness_residual(states, metric, horizon)
        completeness[str(horizon)] = {
            "residual": residual,
            "witness": witness,
            "minimum_metric": min(1.0, min(
                value for stage in metric.values() for value in stage.values()
            )),
            "maximum_metric": max(1.0, max(
                value for stage in metric.values() for value in stage.values()
            )),
        }

    horizon_comparisons = {
        "stage1_h2_vs_h3": compare_transition_laws(
            states, identity[2], identity[3], 1
        ),
        "stage1_h3_vs_h4": compare_transition_laws(
            states, identity[3], identity[4], 1
        ),
        "stage1_h2_vs_h4": compare_transition_laws(
            states, identity[2], identity[4], 1
        ),
        "stage2_h3_vs_h4": compare_transition_laws(
            states, identity[3], identity[4], 2
        ),
        "stage1_h4_vs_h5": compare_transition_laws(
            states, identity[4], identity[5], 1
        ),
        "stage2_h4_vs_h5": compare_transition_laws(
            states, identity[4], identity[5], 2
        ),
        "stage3_h4_vs_h5": compare_transition_laws(
            states, identity[4], identity[5], 3
        ),
    }
    projective_comparisons = {
        "stage1_h2_vs_h3": projective_metric_distance(
            identity[2], identity[3], 1
        ),
        "stage1_h3_vs_h4": projective_metric_distance(
            identity[3], identity[4], 1
        ),
        "stage2_h3_vs_h4": projective_metric_distance(
            identity[3], identity[4], 2
        ),
        "stage2_h4_vs_h5": projective_metric_distance(
            identity[4], identity[5], 2
        ),
        "stage3_h4_vs_h5": projective_metric_distance(
            identity[4], identity[5], 3
        ),
    }

    stress_metrics = {
        "charge_factor_two": backward_metric(
            states, MAX_STAGE, terminal_charge_stress
        ),
        "geometry_factor_two": backward_metric(
            states, MAX_STAGE, terminal_geometry_stress
        ),
    }
    boundary_sensitivity = {}
    for name, metric in stress_metrics.items():
        boundary_sensitivity[name] = {
            "stage1_transition": compare_transition_laws(
                states, identity[4], metric, 1
            ),
            "stage2_transition": compare_transition_laws(
                states, identity[4], metric, 2
            ),
            "stage1_projective_metric": projective_metric_distance(
                identity[4], metric, 1
            ),
            "stage2_projective_metric": projective_metric_distance(
                identity[4], metric, 2
            ),
        }

    v_squares = {
        str(horizon): transformed_v_square(states, identity[horizon], horizon)
        for horizon in (3, 4, 5)
    }
    stage1_laws = {
        str(horizon): stage1_grouped_law(states, identity[horizon], horizon)
        for horizon in range(2, MAX_HORIZON + 1)
    }

    worst_completeness = max(row["residual"] for row in completeness.values())
    worst_sewing = max(row["transformed_residual"]
                       for row in v_squares.values())
    exact_horizon_tv = max(
        row["maximum_total_variation"]
        for key, row in horizon_comparisons.items()
        if "vs_h" in key and key not in ("stage1_h2_vs_h4",)
    )
    boundary_tv = max(
        row[stage]["maximum_total_variation"]
        for row in boundary_sensitivity.values()
        for stage in ("stage1_transition", "stage2_transition")
    )
    stage1_drift = [
        horizon_comparisons[key]["maximum_total_variation"]
        for key in ("stage1_h2_vs_h3", "stage1_h3_vs_h4", "stage1_h4_vs_h5")
    ]
    stage2_drift = [
        horizon_comparisons[key]["maximum_total_variation"]
        for key in ("stage2_h3_vs_h4", "stage2_h4_vs_h5")
    ]
    drift_decreases = (
        all(right < left for left, right in zip(stage1_drift, stage1_drift[1:]))
        and all(right < left for left, right in zip(stage2_drift, stage2_drift[1:]))
    )

    decision = {
        "finite_horizon_metric_positive": bool(all(
            row["minimum_metric"] > 0 for row in completeness.values()
        )),
        "finite_horizon_completeness": bool(worst_completeness < TOL),
        "harmonic_transform_preserves_fine_V_sewing": bool(worst_sewing < TOL),
        "exact_horizon_independence_through_stage5": bool(exact_horizon_tv < TOL),
        "terminal_boundary_independence_through_stage4": bool(boundary_tv < TOL),
        "fixed_early_stage_drift_decreases_each_increment": bool(drift_decreases),
        "finite_size_evidence_for_boundary_forgetting": bool(drift_decreases),
        "asymptotic_stabilization_established": False,
        "fundamental_harmonic_metric_selected": False,
    }
    result = {
        "experiment": "finite-horizon harmonic metric and boundary stability",
        "group": GROUP.name,
        "reachable_state_counts": {
            str(stage): len(states[stage]) for stage in range(1, MAX_STAGE + 1)
        },
        "raw_event_counts": {
            str(stage): event_counts[stage]
            for stage in range(1, MAX_STAGE)
        },
        "identity_terminal_horizons": [2, 3, 4, 5],
        "stage5_state_space_enumerated": False,
        "finite_horizon_completeness": completeness,
        "horizon_transition_comparisons": horizon_comparisons,
        "projective_metric_comparisons": projective_comparisons,
        "terminal_boundary_sensitivity": boundary_sensitivity,
        "harmonic_V_squares": v_squares,
        "stage1_identity_boundary_laws": stage1_laws,
        "effect_summary": {
            "worst_completeness_residual": worst_completeness,
            "worst_transformed_V_residual": worst_sewing,
            "adjacent_horizon_max_TV": exact_horizon_tv,
            "terminal_stress_max_TV": boundary_tv,
            "stage1_adjacent_horizon_TV": stage1_drift,
            "stage1_drift_ratios": [
                stage1_drift[index + 1] / stage1_drift[index]
                for index in range(len(stage1_drift) - 1)
            ],
            "stage2_adjacent_horizon_TV": stage2_drift,
            "stage2_latest_drift_ratio": stage2_drift[1] / stage2_drift[0],
            "charge_terminal_stress_backward_ratio_stage1_over_stage2": (
                boundary_sensitivity["charge_factor_two"]
                ["stage1_transition"]["maximum_total_variation"]
                / boundary_sensitivity["charge_factor_two"]
                ["stage2_transition"]["maximum_total_variation"]
            ),
            "geometry_terminal_stress_backward_ratio_stage1_over_stage2": (
                boundary_sensitivity["geometry_factor_two"]
                ["stage1_transition"]["maximum_total_variation"]
                / boundary_sensitivity["geometry_factor_two"]
                ["stage2_transition"]["maximum_total_variation"]
            ),
        },
        "decision": decision,
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "finite-horizon positivity/completeness is an identity; only stability is treated as a test",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "total variation compares the same fully resolved legal event records from the same canonical state",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "identity terminal data is labeled a choice and is stress-tested against two positive alternatives",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "horizon and terminal-boundary dependence are measured explicitly",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "transition-law total variation and projective metric distances are reported",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "terminal-boundary inheritance is the null explanation and receives its own control",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "nonzero adjacent-horizon or terminal-stress TV rejects exact finite-stage selection",
            },
        },
        "interpretation": (
            "Backward future metrics always yield a positive complete finite-horizon "
            "Doob transform and preserve raw path sewing by telescoping. The "
            "nontrivial issue is whether its transition law forgets the arbitrary "
            "future horizon and terminal metric."
        ),
    }
    output = HERE / "harmonic_metric_horizon_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("states", result["reachable_state_counts"])
    print("events", result["raw_event_counts"])
    print("completeness/sewing", worst_completeness, worst_sewing)
    print("horizon TV", {
        key: row["maximum_total_variation"]
        for key, row in horizon_comparisons.items()
    })
    print("boundary TV", {
        key: {
            stage: row[stage]["maximum_total_variation"]
            for stage in ("stage1_transition", "stage2_transition")
        }
        for key, row in boundary_sensitivity.items()
    })
    print("stage1 grouped laws", {
        horizon: {
            key: row[key] for key in (
                "unlinked_empty_precursor",
                "neutral_linked_mark",
                "nonneutral_linked_marks",
                "unlinked_to_linked_odds",
            )
        }
        for horizon, row in stage1_laws.items()
    })
    print(json.dumps(decision, indent=2))
    print("saved", output)


if __name__ == "__main__":
    main()
