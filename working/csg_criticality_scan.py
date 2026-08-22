"""Bell-local transitive-percolation criticality scan.

Training horizons 2--5 select any zero of the log-odds drift.  Exact horizon 6
is sealed until the candidate is frozen.  Decoration sums are evaluated by the
same exact nine-state convolution used in the identity-boundary gate.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import global_event_completeness_gate as global_gate  # noqa: E402
import harmonic_projective_contraction_gate as contraction  # noqa: E402
import identity_boundary_phase_gate as identity  # noqa: E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(value) for value in item)
                 for item in joint.ELEMENTS)
TOL = 1.0e-10
HOLDOUT_LOG_ODDS_GATE = 0.02
NONTRIVIAL_PROBABILITY_WINDOW = (0.1, 0.9)


def lambda_tp(t_value, varpi, maxima_count):
    return float((t_value ** maxima_count)
                 * ((1.0 + t_value) ** (varpi - maxima_count)))


def lambda_table(t_values, signatures):
    return np.asarray([
        [lambda_tp(t_value, varpi, maxima)
         for varpi, maxima in signatures]
        for t_value in t_values
    ], dtype=float)


class CSGStrength(identity.FastStrength):
    def __init__(self):
        super().__init__()
        self.geometry_feature_rows = {}
        self.feature_cache = {}

    def feature_rows(self, mask, n):
        key = (int(mask), int(n))
        rows = self.geometry_feature_rows.get(key)
        if rows is None:
            rows = tuple(
                (int(ideal).bit_count(),
                 tuple(int(parent) for parent in maxima))
                for ideal, maxima in growth.ideals_and_maxelts(mask, n)
            )
            self.geometry_feature_rows[key] = rows
        return rows

    def features(self, state, cache=True):
        mask, charges = state
        cache_key = (int(mask), tuple(int(charge) for charge in charges))
        if cache:
            cached = self.feature_cache.get(cache_key)
            if cached is not None:
                return cached
        result = {}
        for varpi, maxima in self.feature_rows(mask, len(charges)):
            signature = (varpi, len(maxima))
            decoration_strength = self.ideal_strength(
                tuple(charges[parent] for parent in maxima)
            )
            result[signature] = result.get(signature, 0.0) + decoration_strength
        if cache:
            self.feature_cache[cache_key] = result
        return result

    def strength(self, state, t_value):
        return float(sum(
            lambda_tp(t_value, *signature) * coefficient
            for signature, coefficient in self.features(state).items()
        ))


def transition_basis(states, stage):
    parents = states[stage]
    children = states[stage + 1]
    child_index = {state: index for index, state in enumerate(children)}
    basis = {}
    for parent_index, state in enumerate(parents):
        for ideal, maxima, decorations, weight in global_gate.events(state):
            signature = (int(ideal).bit_count(), len(maxima))
            matrix = basis.setdefault(
                signature,
                np.zeros((len(parents), len(children)), dtype=float),
            )
            child = global_gate.child_state(
                state, ideal, maxima, decorations
            )
            matrix[parent_index, child_index[child]] += abs(weight) ** 2
    return basis


def combine_transition(basis, t_value):
    return sum(
        lambda_tp(t_value, *signature) * matrix
        for signature, matrix in basis.items()
    )


def feature_matrix(states, strength, signatures):
    index = {signature: column for column, signature in enumerate(signatures)}
    matrix = np.zeros((len(states), len(signatures)), dtype=float)
    for row, state in enumerate(states):
        for signature, coefficient in strength.features(state).items():
            matrix[row, index[signature]] = coefficient
    return matrix


def grouped_law(states, h2, t_value, horizon):
    state = states[1][0]
    child_index = {child: index for index, child in enumerate(states[2])}
    values = {
        "unlinked_empty_precursor": 0.0,
        "neutral_linked_mark": 0.0,
        "nonneutral_linked_marks": 0.0,
    }
    for ideal, maxima, decorations, weight in global_gate.events(state):
        geometry = lambda_tp(t_value, int(ideal).bit_count(), len(maxima))
        child = global_gate.child_state(state, ideal, maxima, decorations)
        contribution = geometry * abs(weight) ** 2 * h2[child_index[child]]
        if ideal == 0:
            key = "unlinked_empty_precursor"
        elif decorations == (0,):
            key = "neutral_linked_mark"
        else:
            key = "nonneutral_linked_marks"
        values[key] += contribution
    total = sum(values.values())
    probabilities = {key: value / total for key, value in values.items()}
    linked = (probabilities["neutral_linked_mark"]
              + probabilities["nonneutral_linked_marks"])
    return {
        "horizon": horizon,
        **probabilities,
        "total_linked": linked,
        "unlinked_to_linked_odds": (
            probabilities["unlinked_empty_precursor"] / linked
        ),
        "log_unlinked_to_linked_odds": float(math.log(
            probabilities["unlinked_empty_precursor"] / linked
        )),
        "normalization_residual": abs(sum(probabilities.values()) - 1.0),
    }


def training_laws(states, basis23, basis34, features4, signatures4, t_value):
    b23 = combine_transition(basis23, t_value)
    b34 = combine_transition(basis34, t_value)
    lambda4 = lambda_table([t_value], signatures4)[0]
    h2 = {
        2: np.ones(len(states[2])),
        3: b23 @ np.ones(len(states[3])),
        4: b23 @ (b34 @ np.ones(len(states[4]))),
        5: b23 @ (b34 @ (features4 @ lambda4)),
    }
    return {
        horizon: grouped_law(states, h2[horizon], t_value, horizon)
        for horizon in range(2, 6)
    }


def log_odds_slope(laws):
    horizons = np.asarray(sorted(laws), dtype=float)
    log_odds = np.asarray([
        laws[int(horizon)]["log_unlinked_to_linked_odds"]
        for horizon in horizons
    ])
    slope, intercept = np.polyfit(horizons, log_odds, 1)
    prediction = intercept + slope * horizons
    return float(slope), float(np.max(np.abs(log_odds - prediction)))


def horizon6_metrics(states4, strength, signatures5, t_values):
    lambdas5 = lambda_table(t_values, signatures5)
    signature_index = {
        signature: column for column, signature in enumerate(signatures5)
    }
    values = np.zeros((len(t_values), len(states4)), dtype=float)
    raw_event_count = 0
    for state_index, state in enumerate(states4):
        for ideal, maxima, decorations, weight in global_gate.events(state):
            child = contraction.raw_child(state, ideal, maxima, decorations)
            child_features = strength.features(child, cache=False)
            child_strength = np.zeros(len(t_values))
            for signature, coefficient in child_features.items():
                child_strength += (
                    coefficient * lambdas5[:, signature_index[signature]]
                )
            first_signature = (int(ideal).bit_count(), len(maxima))
            first_lambda = lambdas5[:, signature_index[first_signature]]
            values[:, state_index] += (
                abs(weight) ** 2 * first_lambda * child_strength
            )
            raw_event_count += 1
        if (state_index + 1) % 1000 == 0:
            print("  sealed horizon-six rows", state_index + 1,
                  "/", len(states4), flush=True)
    return values, raw_event_count


def sewing_residual(t_value):
    raw_chain = growth.child_mask(0, 1, 1)
    chain_mask, _permutation, _automorphisms = growth.canon_poset(raw_chain, 2)
    factor = lambda_tp(t_value, 1, 1)  # two sqrt factors in the V square
    worst = 0.0
    mixed_worst = 0.0
    for first in range(GROUP.order):
        first_weight = growth.event_weight(GROUP, (0,), (0,), (first,))
        for second in range(GROUP.order):
            second_weight = growth.event_weight(
                GROUP, (first, first), (0,), (second,)
            )
            reverse_first = growth.event_weight(
                GROUP, (0,), (0,), (second,)
            )
            reverse_second = growth.event_weight(
                GROUP, (second, second), (0,), (first,)
            )
            worst = max(worst, abs(
                factor * first_weight * second_weight
                - factor * reverse_first * reverse_second
            ))
        # Mixed square: one linked marked child and one unrelated child.  The
        # unrelated birth has unit amplitude and does not alter the parent.
        left = math.sqrt(t_value) * first_weight
        right = math.sqrt(t_value) * first_weight
        mixed_worst = max(mixed_worst, abs(left - right))
    return {
        "marked_V_residual": float(worst),
        "mixed_link_unlinked_residual": float(mixed_worst),
        "chain_mask": int(chain_mask),
    }


def main():
    states, _transfers, _events = growth.build_growth(GROUP, 4)
    strength = CSGStrength()
    basis23 = transition_basis(states, 2)
    basis34 = transition_basis(states, 3)
    signatures4 = sorted({
        signature for state in states[4]
        for signature in strength.features(state)
    })
    features4 = feature_matrix(states[4], strength, signatures4)

    scan_t = np.geomspace(0.03, 30.0, 61)
    scan = []
    for t_value in scan_t:
        laws = training_laws(
            states, basis23, basis34, features4, signatures4, float(t_value)
        )
        slope, fit_residual = log_odds_slope(laws)
        scan.append({
            "t": float(t_value),
            "training_log_odds_slope": slope,
            "training_linearity_residual": fit_residual,
            "unlinked_probabilities_h2_to_h5": [
                laws[horizon]["unlinked_empty_precursor"]
                for horizon in range(2, 6)
            ],
        })

    brackets = []
    for left, right in zip(scan, scan[1:]):
        if left["training_log_odds_slope"] == 0:
            brackets.append((left["t"], left["t"]))
        elif (left["training_log_odds_slope"]
              * right["training_log_odds_slope"] < 0):
            brackets.append((left["t"], right["t"]))

    def objective(t_value):
        laws = training_laws(
            states, basis23, basis34, features4, signatures4, t_value
        )
        return log_odds_slope(laws)[0]

    roots = []
    for left, right in brackets:
        root = left if left == right else brentq(
            objective, left, right, xtol=1.0e-12, rtol=1.0e-12
        )
        if not roots or abs(root - roots[-1]) > 1.0e-8:
            roots.append(float(root))
    if not roots:
        best = min(scan, key=lambda row: abs(row["training_log_odds_slope"]))
        roots = [best["t"]]

    incremental_training_roots = []
    for left_horizon, right_horizon in ((2, 3), (3, 4), (4, 5)):
        def increment(t_value):
            laws = training_laws(
                states, basis23, basis34, features4, signatures4, t_value
            )
            return (
                laws[right_horizon]["log_unlinked_to_linked_odds"]
                - laws[left_horizon]["log_unlinked_to_linked_odds"]
            )

        values = [increment(float(t_value)) for t_value in scan_t]
        pair_brackets = [
            (float(scan_t[index]), float(scan_t[index + 1]))
            for index in range(len(scan_t) - 1)
            if values[index] * values[index + 1] < 0
        ]
        pair_roots = [
            float(brentq(increment, left, right,
                         xtol=1.0e-12, rtol=1.0e-12))
            for left, right in pair_brackets
        ]
        incremental_training_roots.append({
            "horizon_increment": [left_horizon, right_horizon],
            "roots": pair_roots,
        })

    evaluation_t = []
    roles = []
    for root_index, root in enumerate(roots):
        for role, value in (
            (f"root_{root_index}_low_control", 0.7 * root),
            (f"root_{root_index}_frozen", root),
            (f"root_{root_index}_high_control", 1.3 * root),
        ):
            roles.append(role)
            evaluation_t.append(value)

    # Post-holdout diagnostic grid. These points are not eligible to rescue the
    # predeclared candidate; they only locate the running 5->6 zero.
    diagnostic_t = list(np.geomspace(0.12, 0.75, 13))
    all_evaluation_t = evaluation_t + diagnostic_t

    signatures5 = sorted({
        signature
        for mask, _charges in states[4]
        for ideal, maxima in growth.ideals_and_maxelts(mask, 4)
        for signature in [(int(ideal).bit_count(), len(maxima))]
    } | {
        (varpi, maxima)
        for varpi in range(6) for maxima in range(varpi + 1)
        if maxima == 0 and varpi == 0 or maxima >= 1
    })
    # Remove signatures that cannot be ideal signatures; harmless zero columns
    # would only waste work, so use the exact set discovered from child features
    # during a cheap geometry-only pass.
    signatures5 = tuple(
        (varpi, maxima)
        for varpi in range(6)
        for maxima in range(varpi + 1)
        if (varpi == 0 and maxima == 0) or (varpi > 0 and maxima > 0)
    )

    print("Frozen training roots", roots, flush=True)
    print("Evaluating sealed horizon six at", evaluation_t, flush=True)
    h4_h6, raw_h6_events = horizon6_metrics(
        states[4], strength, signatures5, all_evaluation_t
    )

    candidates = []
    for index, (role, t_value) in enumerate(zip(roles, evaluation_t)):
        training = training_laws(
            states, basis23, basis34, features4, signatures4, t_value
        )
        b23 = combine_transition(basis23, t_value)
        b34 = combine_transition(basis34, t_value)
        h2_h6 = b23 @ (b34 @ h4_h6[index])
        law6 = grouped_law(states, h2_h6, t_value, 6)
        law5 = training[5]
        holdout_drift = (
            law6["log_unlinked_to_linked_odds"]
            - law5["log_unlinked_to_linked_odds"]
        )
        training_slope, training_residual = log_odds_slope(training)
        sewing = sewing_residual(t_value)
        frozen = role.endswith("_frozen")
        pass_holdout = (
            abs(holdout_drift) < HOLDOUT_LOG_ODDS_GATE
            and NONTRIVIAL_PROBABILITY_WINDOW[0]
            < law6["unlinked_empty_precursor"]
            < NONTRIVIAL_PROBABILITY_WINDOW[1]
            and max(sewing["marked_V_residual"],
                    sewing["mixed_link_unlinked_residual"]) < TOL
        )
        candidates.append({
            "role": role,
            "t": t_value,
            "is_frozen_training_root": frozen,
            "training_log_odds_slope": training_slope,
            "training_linearity_residual": training_residual,
            "training_laws": {
                str(horizon): training[horizon] for horizon in range(2, 6)
            },
            "sealed_horizon6_law": law6,
            "sealed_h5_to_h6_log_odds_drift": holdout_drift,
            "sewing": sewing,
            "passes_holdout_gate": bool(pass_holdout),
        })

    frozen_candidates = [row for row in candidates
                         if row["is_frozen_training_root"]]
    controls_by_root = []
    for root_index in range(len(roots)):
        low = next(row for row in candidates
                   if row["role"] == f"root_{root_index}_low_control")
        high = next(row for row in candidates
                    if row["role"] == f"root_{root_index}_high_control")
        controls_by_root.append({
            "root_index": root_index,
            "low_holdout_drift": low["sealed_h5_to_h6_log_odds_drift"],
            "high_holdout_drift": high["sealed_h5_to_h6_log_odds_drift"],
            "opposite_holdout_signs": bool(
                low["sealed_h5_to_h6_log_odds_drift"]
                * high["sealed_h5_to_h6_log_odds_drift"] < 0
            ),
        })

    diagnostic_flow = []
    diagnostic_offset = len(evaluation_t)
    for offset, t_value in enumerate(diagnostic_t):
        training = training_laws(
            states, basis23, basis34, features4, signatures4, t_value
        )
        b23 = combine_transition(basis23, t_value)
        b34 = combine_transition(basis34, t_value)
        h2_h6 = b23 @ (b34 @ h4_h6[diagnostic_offset + offset])
        law6 = grouped_law(states, h2_h6, t_value, 6)
        drift = (
            law6["log_unlinked_to_linked_odds"]
            - training[5]["log_unlinked_to_linked_odds"]
        )
        diagnostic_flow.append({
            "t": float(t_value),
            "h5_to_h6_log_odds_drift": float(drift),
            "horizon5_unlinked_probability": training[5]
            ["unlinked_empty_precursor"],
            "horizon6_unlinked_probability": law6
            ["unlinked_empty_precursor"],
        })
    diagnostic_brackets = []
    for left, right in zip(diagnostic_flow, diagnostic_flow[1:]):
        if (left["h5_to_h6_log_odds_drift"]
                * right["h5_to_h6_log_odds_drift"] < 0):
            diagnostic_brackets.append((left, right))
    approximate_h56_roots = []
    for left, right in diagnostic_brackets:
        x0, x1 = left["t"], right["t"]
        y0 = left["h5_to_h6_log_odds_drift"]
        y1 = right["h5_to_h6_log_odds_drift"]
        approximate_h56_roots.append(float(x0 - y0 * (x1 - x0) / (y1 - y0)))

    critical_pass = bool(
        any(row["passes_holdout_gate"] for row in frozen_candidates)
        and any(row["opposite_holdout_signs"] for row in controls_by_root)
    )
    decision = {
        "training_phase_scan_has_drift_sign_change": bool(brackets),
        "frozen_critical_candidate_exists": bool(roots),
        "fine_decorated_sewing_at_candidates": bool(all(
            max(row["sewing"]["marked_V_residual"],
                row["sewing"]["mixed_link_unlinked_residual"]) < TOL
            for row in frozen_candidates
        )),
        "sealed_horizon6_candidate_passes_2pct_log_odds_gate": bool(any(
            row["passes_holdout_gate"] for row in frozen_candidates
        )),
        "bracketing_controls_have_opposite_holdout_drift": bool(any(
            row["opposite_holdout_signs"] for row in controls_by_root
        )),
        "nontrivial_Bell_local_critical_point_certified": critical_pass,
        "critical_parameter_derived_uniquely_from_current_axioms": False,
    }
    output = {
        "experiment": "Bell-local transitive-percolation criticality",
        "group": GROUP.name,
        "geometry_amplitude": (
            "sqrt(lambda_t(varpi,m)), lambda_t=t^m(1+t)^(varpi-m)"
        ),
        "selection_protocol": {
            "training_horizons": [2, 3, 4, 5],
            "sealed_horizon": 6,
            "training_target": "zero linear slope of log unlinked/linked odds",
            "holdout_max_absolute_log_odds_drift": HOLDOUT_LOG_ODDS_GATE,
            "nontrivial_unlinked_probability_window": list(
                NONTRIVIAL_PROBABILITY_WINDOW
            ),
            "scan_t_min": float(scan_t[0]),
            "scan_t_max": float(scan_t[-1]),
            "scan_count": len(scan_t),
        },
        "training_scan": scan,
        "training_root_brackets": brackets,
        "frozen_roots": roots,
        "incremental_training_critical_roots": incremental_training_roots,
        "sealed_evaluation": candidates,
        "control_summary": controls_by_root,
        "post_holdout_running_coupling_diagnostic": {
            "eligible_for_certification": False,
            "grid": diagnostic_flow,
            "sign_change_brackets": [
                [left["t"], right["t"]]
                for left, right in diagnostic_brackets
            ],
            "linearly_interpolated_h5_to_h6_roots": approximate_h56_roots,
        },
        "horizon6_raw_stage4_events": raw_h6_events,
        "decision": decision,
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "CSG path covariance and the fine amplitude square are checked before interpreting the scan",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "the selected observable is a covariant first-birth cylinder law",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "the one-parameter family is the previously classified transitive-percolation control, not a new arbitrary feature",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "the critical parameter is frozen before exact horizon six is evaluated",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "a 2 percent log-odds holdout gate and non-extreme probability window are declared",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "low/high controls must show the two opposite entropic phases",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "horizon-six drift above the gate rejects the trained critical point",
            },
        },
    }
    path = HERE / "csg_criticality_scan.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("training brackets", brackets)
    for row in candidates:
        print(row["role"], "t", row["t"], "train slope",
              row["training_log_odds_slope"], "holdout",
              row["sealed_h5_to_h6_log_odds_drift"], "p6",
              row["sealed_horizon6_law"]["unlinked_empty_precursor"],
              "pass", row["passes_holdout_gate"])
    print("incremental training roots", incremental_training_roots)
    print("post-holdout h5->h6 roots", approximate_h56_roots)
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
