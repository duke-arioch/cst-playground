"""Minimal causal-S3 orbit deformation and resolved-cylinder gate.

The exact causal S3 x J classification leaves two positive edge moduli after
normalizing the neutral edge: r_L on the invariant two-point line and r_T on
the six transverse labels.  Since those are distinct symmetry orbits, the
first-birth observable must resolve four outcomes (unlinked, neutral, line,
transverse).  We first inspect the exact horizon-three cross-product signs,
then—and only if no ratio is analytically one-sided—fit the three transitive
CSG/orbit parameters on H2 -> H3 and freeze them for the H4 prediction.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import csg_criticality_scan as critical  # noqa: E402
import global_event_completeness_gate as global_gate  # noqa: E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


GROUP = joint.GROUP
TOL = 1.0e-10
TRAIN_TOL = 1.0e-9
HOLDOUT_GATE = 0.02
NONTRIVIAL_WINDOW = (0.1, 0.9)
LOG_BOUNDS = (math.log(2.5e-3), math.log(40.0))
CATEGORIES = (
    "unlinked_empty_precursor",
    "neutral_linked_mark",
    "line_linked_marks",
    "transverse_linked_marks",
)
RATIO_PAIRS = (
    ("unlinked_empty_precursor", "all_linked"),
    ("neutral_linked_mark", "line_linked_marks"),
    ("neutral_linked_mark", "transverse_linked_marks"),
)
CONVENTIONS = {
    "explicit_action": frozenset((3, 6)),
    "swapped_coordinate": frozenset((1, 2)),
}


def orbit_name(label, line):
    if label == 0:
        return "neutral"
    return "line" if label in line else "transverse"


def category(ideal, decorations, line):
    if ideal == 0:
        return CATEGORIES[0]
    if decorations == (0,):
        return CATEGORIES[1]
    if decorations[0] in line:
        return CATEGORIES[2]
    return CATEGORIES[3]


def modified_basis(states, stage, line):
    parents = states[stage]
    children = states[stage + 1]
    child_index = {state: index for index, state in enumerate(children)}
    basis = {}
    for parent_index, state in enumerate(parents):
        for ideal, maxima, decorations, weight in global_gate.events(state):
            line_count = sum(decoration in line for decoration in decorations)
            transverse_count = sum(
                decoration != 0 and decoration not in line
                for decoration in decorations
            )
            key = (
                int(ideal).bit_count(), len(maxima),
                line_count, transverse_count,
            )
            matrix = basis.setdefault(
                key, np.zeros((len(parents), len(children)), dtype=float)
            )
            child = global_gate.child_state(state, ideal, maxima, decorations)
            matrix[parent_index, child_index[child]] += abs(weight) ** 2
    return basis


def combine_basis(basis, t_value, r_line, r_transverse):
    line_probability = r_line * r_line
    transverse_probability = r_transverse * r_transverse
    return sum(
        critical.lambda_tp(t_value, varpi, maxima)
        * line_probability ** line_count
        * transverse_probability ** transverse_count
        * matrix
        for (varpi, maxima, line_count, transverse_count), matrix
        in basis.items()
    )


def summarize(values, horizon):
    total = sum(values.values())
    probabilities = {key: value / total for key, value in values.items()}
    linked = sum(probabilities[key] for key in CATEGORIES[1:])
    ratios = np.asarray([
        math.log(probabilities[CATEGORIES[0]] / linked),
        math.log(probabilities[CATEGORIES[1]] / probabilities[CATEGORIES[2]]),
        math.log(probabilities[CATEGORIES[1]] / probabilities[CATEGORIES[3]]),
    ])
    return {
        "horizon": horizon,
        **probabilities,
        "total_linked": linked,
        "log_ratio_vector": ratios.tolist(),
    }


class Model:
    def __init__(self, states, line):
        self.states = states
        self.line = line
        self.basis23 = modified_basis(states, 2, line)
        self.basis34 = modified_basis(states, 3, line)

    def initial_matrix(self):
        state = self.states[1][0]
        child_index = {child: index for index, child in enumerate(self.states[2])}
        category_index = {key: index for index, key in enumerate(CATEGORIES)}
        initial = np.zeros((len(CATEGORIES), len(self.states[2])))
        for ideal, maxima, decorations, weight in global_gate.events(state):
            key = category(ideal, decorations, self.line)
            child = global_gate.child_state(state, ideal, maxima, decorations)
            initial[category_index[key], child_index[child]] += abs(weight) ** 2
        return initial

    def grouped_law(self, future, t_value, r_line, r_transverse, horizon):
        state = self.states[1][0]
        child_index = {child: index for index, child in enumerate(self.states[2])}
        values = {key: 0.0 for key in CATEGORIES}
        for ideal, maxima, decorations, weight in global_gate.events(state):
            line_count = sum(decoration in self.line for decoration in decorations)
            transverse_count = sum(
                decoration != 0 and decoration not in self.line
                for decoration in decorations
            )
            modifier = (
                r_line ** (2 * line_count)
                * r_transverse ** (2 * transverse_count)
            )
            geometry = critical.lambda_tp(
                t_value, int(ideal).bit_count(), len(maxima)
            )
            child = global_gate.child_state(state, ideal, maxima, decorations)
            values[category(ideal, decorations, self.line)] += (
                geometry * modifier * abs(weight) ** 2
                * future[child_index[child]]
            )
        return summarize(values, horizon)

    def laws(self, t_value, r_line, r_transverse, maximum_horizon=4):
        transition23 = combine_basis(
            self.basis23, t_value, r_line, r_transverse
        )
        futures = {
            2: np.ones(len(self.states[2])),
            3: transition23 @ np.ones(len(self.states[3])),
        }
        if maximum_horizon >= 4:
            transition34 = combine_basis(
                self.basis34, t_value, r_line, r_transverse
            )
            futures[4] = transition23 @ (
                transition34 @ np.ones(len(self.states[4]))
            )
        return {
            horizon: self.grouped_law(
                futures[horizon], t_value, r_line, r_transverse, horizon
            )
            for horizon in range(2, maximum_horizon + 1)
        }

    def training_residual(self, log_parameters):
        t_value, r_line, r_transverse = np.exp(log_parameters)
        laws = self.laws(t_value, r_line, r_transverse, 3)
        return (
            np.asarray(laws[3]["log_ratio_vector"])
            - np.asarray(laws[2]["log_ratio_vector"])
        )


def horizon3_sign_gate(model):
    initial = model.initial_matrix()
    initial_totals = initial.sum(axis=1)
    category_index = {key: index for index, key in enumerate(CATEGORIES)}
    comparisons = (
        (CATEGORIES[1], CATEGORIES[2]),
        (CATEGORIES[1], CATEGORIES[3]),
    )
    rows = {f"{left}_over_{right}": [] for left, right in comparisons}
    for signature, matrix in sorted(model.basis23.items()):
        coefficients = initial @ (matrix @ np.ones(matrix.shape[1]))
        for left, right in comparisons:
            left_index = category_index[left]
            right_index = category_index[right]
            signed = (
                coefficients[left_index] * initial_totals[right_index]
                - coefficients[right_index] * initial_totals[left_index]
            )
            rows[f"{left}_over_{right}"].append({
                "geometry_signature": list(signature[:2]),
                "later_line_edge_count": signature[2],
                "later_transverse_edge_count": signature[3],
                "signed_cross_product_coefficient": float(signed),
            })

    results = {}
    for name, terms in rows.items():
        values = np.asarray([
            term["signed_cross_product_coefficient"] for term in terms
        ])
        one_sided = bool(
            (np.all(values <= TOL) and np.any(values < -TOL))
            or (np.all(values >= -TOL) and np.any(values > TOL))
        )
        results[name] = {
            "terms": terms,
            "all_nonzero_terms_have_one_sign": one_sided,
        }
    return {
        "comparisons": results,
        "any_ratio_analytically_forbidden": any(
            row["all_nonzero_terms_have_one_sign"]
            for row in results.values()
        ),
        "scope": (
            "one-sided coefficients prove impossibility; mixed signs only license the numerical root search"
        ),
    }


def candidate_row(model, result):
    t_value, r_line, r_transverse = np.exp(result.x)
    laws = model.laws(t_value, r_line, r_transverse, 4)
    training = (
        np.asarray(laws[3]["log_ratio_vector"])
        - np.asarray(laws[2]["log_ratio_vector"])
    )
    holdout = (
        np.asarray(laws[4]["log_ratio_vector"])
        - np.asarray(laws[2]["log_ratio_vector"])
    )
    interior = bool(np.all(result.x > LOG_BOUNDS[0] + 1.0e-5)
                    and np.all(result.x < LOG_BOUNDS[1] - 1.0e-5))
    nontrivial = bool(all(
        NONTRIVIAL_WINDOW[0] < laws[horizon][CATEGORIES[0]]
        < NONTRIVIAL_WINDOW[1]
        for horizon in (2, 3, 4)
    ))
    return {
        "t": float(t_value),
        "r_line_amplitude": float(r_line),
        "r_transverse_amplitude": float(r_transverse),
        "training_residual": training.tolist(),
        "training_max_absolute_residual": float(np.max(np.abs(training))),
        "horizon4_holdout_residual": holdout.tolist(),
        "horizon4_max_absolute_residual": float(np.max(np.abs(holdout))),
        "parameters_interior": interior,
        "nontrivial_all_horizons": nontrivial,
        "laws": {str(horizon): law for horizon, law in laws.items()},
        "passes_training": bool(
            np.max(np.abs(training)) < TRAIN_TOL and interior
        ),
        "passes_horizon4_holdout": bool(
            np.max(np.abs(training)) < TRAIN_TOL
            and np.max(np.abs(holdout)) < HOLDOUT_GATE
            and interior and nontrivial
        ),
    }


def find_candidates(model):
    initials = [
        np.log([t_value, r_line, r_transverse])
        for t_value in (0.1, 0.4, 1.0, 2.5)
        for r_line in (0.2, 0.7, 1.5)
        for r_transverse in (0.2, 0.7, 1.5)
    ]
    rng = np.random.default_rng(20260821)
    initials.extend(rng.uniform(
        LOG_BOUNDS[0] + 0.2, LOG_BOUNDS[1] - 0.2, size=3
    ) for _ in range(48))
    rows = []
    for initial in initials:
        result = least_squares(
            model.training_residual,
            initial,
            bounds=(np.full(3, LOG_BOUNDS[0]),
                    np.full(3, LOG_BOUNDS[1])),
            xtol=1.0e-13, ftol=1.0e-13, gtol=1.0e-13,
            max_nfev=2000,
        )
        row = candidate_row(model, result)
        if not any(max(
            abs(math.log(row[key] / old[key]))
            for key in ("t", "r_line_amplitude", "r_transverse_amplitude")
        ) < 1.0e-6 for old in rows):
            rows.append(row)
    rows.sort(key=lambda row: (
        not row["passes_training"], row["training_max_absolute_residual"]
    ))
    return rows


def gl_control(model):
    def residual(parameters):
        log_t, log_r = parameters
        return model.training_residual([log_t, log_r, log_r])

    initials = [np.log([t_value, r_value])
                for t_value in (0.1, 0.5, 1.0, 3.0)
                for r_value in (0.2, 0.7, 1.5)]
    best = None
    for initial in initials:
        result = least_squares(
            residual, initial,
            bounds=(np.full(2, LOG_BOUNDS[0]),
                    np.full(2, LOG_BOUNDS[1])),
            xtol=1.0e-13, ftol=1.0e-13, gtol=1.0e-13,
            max_nfev=1200,
        )
        value = residual(result.x)
        if best is None or np.linalg.norm(value) < best[0]:
            best = (float(np.linalg.norm(value)), result.x, value)
    return {
        "t": float(math.exp(best[1][0])),
        "r_shared": float(math.exp(best[1][1])),
        "training_residual": best[2].tolist(),
        "training_max_absolute_residual": float(np.max(np.abs(best[2]))),
        "passes": bool(np.max(np.abs(best[2])) < TRAIN_TOL),
    }


def sewing_residual(t_value, r_line, r_transverse, line):
    geometry = critical.lambda_tp(t_value, 1, 1)
    worst = 0.0
    for first, second in itertools.product(range(GROUP.order), repeat=2):
        first_weight = growth.event_weight(GROUP, (0,), (0,), (first,))
        second_weight = growth.event_weight(
            GROUP, (first, first), (0,), (second,)
        )
        reverse_first = growth.event_weight(GROUP, (0,), (0,), (second,))
        reverse_second = growth.event_weight(
            GROUP, (second, second), (0,), (first,)
        )
        modifier = 1.0
        for label in (first, second):
            if label in line:
                modifier *= r_line
            elif label != 0:
                modifier *= r_transverse
        worst = max(worst, abs(
            geometry * modifier * first_weight * second_weight
            - geometry * modifier * reverse_first * reverse_second
        ))
    return float(worst)


def convention_residual(models, parameters):
    laws = [model.laws(*parameters, 4) for model in models.values()]
    return float(max(
        abs(laws[0][horizon][key] - laws[1][horizon][key])
        for horizon in (2, 3, 4)
        for key in CATEGORIES + ("total_linked",)
    ))


def main():
    states, _transfers, _events = growth.build_growth(GROUP, 4)
    models = {
        name: Model(states, line) for name, line in CONVENTIONS.items()
    }
    model = models["swapped_coordinate"]
    sign_gates = {
        name: horizon3_sign_gate(item) for name, item in models.items()
    }
    sign_gate = sign_gates["swapped_coordinate"]
    reference_parameters = (0.8, 0.7, 1.2)
    coordinate_residual = convention_residual(models, reference_parameters)
    reference_sewing_residuals = {
        name: sewing_residual(*reference_parameters, line)
        for name, line in CONVENTIONS.items()
    }
    candidates = [] if sign_gate["any_ratio_analytically_forbidden"] else (
        find_candidates(model)
    )
    trained = [row for row in candidates if row["passes_training"]]
    passing = [row for row in trained if row["passes_horizon4_holdout"]]
    best = trained[0] if trained else (candidates[0] if candidates else None)
    if best is not None:
        parameters = (
            best["t"], best["r_line_amplitude"],
            best["r_transverse_amplitude"],
        )
        best["fine_V_sewing_residual"] = sewing_residual(
            *parameters, CONVENTIONS["swapped_coordinate"]
        )
    control = gl_control(model)

    decision = {
        "resolved_horizon3_sign_gate_licenses_fit": not sign_gate[
            "any_ratio_analytically_forbidden"
        ],
        "interior_resolved_horizon3_root_found": bool(trained),
        "two_orbit_modifier_preserves_fine_sewing": bool(max(
            reference_sewing_residuals.values()
        ) < TOL),
        "coordinate_conventions_give_same_probabilities": bool(
            coordinate_residual < TOL
        ),
        "full_GL_shared_nonzero_modulus_control_fails": not control["passes"],
        "frozen_candidate_passes_resolved_horizon4": bool(passing),
        "minimal_two_orbit_scalar_dynamics_certified": bool(passing),
        "horizon5_licensed": bool(passing),
        "multi_leg_tensor_gate_needed_next": not bool(passing),
    }
    output = {
        "experiment": "causal S3 x J two-orbit scalar stationarity",
        "amplitude": (
            "sqrt(lambda_t(varpi,m))*r_L^(number of line marks)*"
            "r_T^(number of transverse marks)*A_raw"
        ),
        "resolved_first_birth_categories": list(CATEGORIES),
        "stationarity_log_ratios": [list(pair) for pair in RATIO_PAIRS],
        "symmetry_conventions": {
            name: sorted(line) for name, line in CONVENTIONS.items()
        },
        "protocol": {
            "analytical_gate": "horizon-three signed cross products",
            "training": "all three independent H2-to-H3 resolved-cylinder ratios",
            "holdout": "all three H4 ratios with t,r_L,r_T frozen",
            "training_tolerance": TRAIN_TOL,
            "holdout_max_log_ratio_residual": HOLDOUT_GATE,
            "nontrivial_unlinked_window": list(NONTRIVIAL_WINDOW),
        },
        "horizon3_sign_gates": sign_gates,
        "candidates": candidates,
        "best_candidate": best,
        "full_GL_shared_modulus_control": control,
        "reference_parameters_t_rL_rT": list(reference_parameters),
        "reference_fine_sewing_residuals": reference_sewing_residuals,
        "coordinate_convention_probability_residual": coordinate_residual,
        "decision": decision,
        "scope": {
            "derived": (
                "two edge moduli are the complete non-boundary positive scalar freedom under causal S3 x J and fine sewing"
            ),
            "modelling_assumption": (
                "transitive-percolation geometry t_k=t^k; causal symmetry itself does not choose numerical r_L,r_T"
            ),
            "observable_warning": (
                "line and transverse outcomes cannot be recombined after weakening GL(2,3), because they are distinct physical symmetry orbits"
            ),
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "signed H3 cross products are inspected before the root search",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "the cylinder resolves all four causal-orbit outcomes and uses three independent ratios",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "the S3 x J weakening and transitive-CSG ray are explicitly separated as symmetry input and modelling choice",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "the conjugate coordinate conventions must produce identical laws",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "dimensionless log-ratio holdout residuals and complete probabilities are reported",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "the full-GL shared-modulus restriction is rerun as the boring control",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "no interior H3 root or any H4 residual above 0.02 rejects this minimal scalar model",
            },
        },
    }
    path = HERE / "causal_s3_orbit_stationarity_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("sign gate", sign_gate["any_ratio_analytically_forbidden"])
    for name, comparison in sign_gate["comparisons"].items():
        values = [term["signed_cross_product_coefficient"]
                  for term in comparison["terms"]]
        print(name, "one-sided", comparison["all_nonzero_terms_have_one_sign"],
              "range", min(values), max(values))
    print("distinct candidates", len(candidates), "trained", len(trained))
    if best is not None:
        print("best", best["t"], best["r_line_amplitude"],
              best["r_transverse_amplitude"])
        print("train", best["training_residual"])
        print("H4", best["horizon4_holdout_residual"])
        print("sewing", best["fine_V_sewing_residual"],
              "coordinate", coordinate_residual)
    print("GL control", control)
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
