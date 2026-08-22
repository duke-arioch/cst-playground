"""Minimal charge-sensitive deformation of decorated CST growth.

The optional iid-edge ansatz and full GL(2,3) covariance leave one amplitude
modulus: multiply every nonzero newborn edge mark by r>0.  On the simplest
Bell-local transitive-CSG ray, train (t,r) only on stationarity of both
independent horizon-2 -> horizon-3 first-birth ratios, freeze them, and predict
horizon four without refitting.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares, minimize_scalar


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import csg_criticality_scan as critical  # noqa: E402
import global_event_completeness_gate as global_gate  # noqa: E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


GROUP = joint.GROUP
TOL = 1.0e-10
TRAIN_TOL = 1.0e-9
HOLDOUT_LOG_RATIO_GATE = 0.02
NONTRIVIAL_WINDOW = (0.1, 0.9)
LOG_BOUNDS = (math.log(2.5e-3), math.log(40.0))
CATEGORIES = (
    "unlinked_empty_precursor",
    "neutral_linked_mark",
    "nonneutral_linked_marks",
)


def modified_basis(states, stage):
    parents = states[stage]
    children = states[stage + 1]
    child_index = {state: index for index, state in enumerate(children)}
    basis = {}
    for parent_index, state in enumerate(parents):
        for ideal, maxima, decorations, weight in global_gate.events(state):
            key = (
                int(ideal).bit_count(),
                len(maxima),
                sum(decoration != 0 for decoration in decorations),
            )
            matrix = basis.setdefault(
                key, np.zeros((len(parents), len(children)), dtype=float)
            )
            child = global_gate.child_state(
                state, ideal, maxima, decorations
            )
            matrix[parent_index, child_index[child]] += abs(weight) ** 2
    return basis


def combine_basis(basis, t_value, r_value):
    r2 = r_value * r_value
    return sum(
        critical.lambda_tp(t_value, varpi, maxima) * (r2 ** nonzero)
        * matrix
        for (varpi, maxima, nonzero), matrix in basis.items()
    )


def grouped_law(states, future, t_value, r_value, horizon):
    state = states[1][0]
    child_index = {child: index for index, child in enumerate(states[2])}
    values = {key: 0.0 for key in CATEGORIES}
    for ideal, maxima, decorations, weight in global_gate.events(state):
        geometry = critical.lambda_tp(
            t_value, int(ideal).bit_count(), len(maxima)
        )
        modifier = r_value ** (2 * sum(
            decoration != 0 for decoration in decorations
        ))
        child = global_gate.child_state(state, ideal, maxima, decorations)
        contribution = (
            geometry * modifier * abs(weight) ** 2
            * future[child_index[child]]
        )
        if ideal == 0:
            key = CATEGORIES[0]
        elif decorations == (0,):
            key = CATEGORIES[1]
        else:
            key = CATEGORIES[2]
        values[key] += contribution
    total = sum(values.values())
    probabilities = {key: value / total for key, value in values.items()}
    linked = probabilities[CATEGORIES[1]] + probabilities[CATEGORIES[2]]
    return {
        "horizon": horizon,
        **probabilities,
        "total_linked": linked,
        "log_unlinked_linked": float(math.log(
            probabilities[CATEGORIES[0]] / linked
        )),
        "log_neutral_nonneutral": float(math.log(
            probabilities[CATEGORIES[1]] / probabilities[CATEGORIES[2]]
        )),
    }


class Model:
    def __init__(self):
        self.states, _transfers, _events = growth.build_growth(GROUP, 4)
        self.basis23 = modified_basis(self.states, 2)
        self.basis34 = modified_basis(self.states, 3)

    def laws(self, t_value, r_value, maximum_horizon=4):
        b23 = combine_basis(self.basis23, t_value, r_value)
        future = {
            2: np.ones(len(self.states[2])),
            3: b23 @ np.ones(len(self.states[3])),
        }
        if maximum_horizon >= 4:
            b34 = combine_basis(self.basis34, t_value, r_value)
            future[4] = b23 @ (b34 @ np.ones(len(self.states[4])))
        return {
            horizon: grouped_law(
                self.states, future[horizon], t_value, r_value, horizon
            )
            for horizon in range(2, maximum_horizon + 1)
        }

    def training_residual(self, log_parameters):
        t_value, r_value = np.exp(log_parameters)
        laws = self.laws(t_value, r_value, 3)
        return np.asarray([
            laws[3]["log_unlinked_linked"]
            - laws[2]["log_unlinked_linked"],
            laws[3]["log_neutral_nonneutral"]
            - laws[2]["log_neutral_nonneutral"],
        ])


def candidate_row(model, result):
    t_value, r_value = np.exp(result.x)
    training_residual = model.training_residual(result.x)
    laws = model.laws(t_value, r_value, 4)
    holdout = np.asarray([
        laws[4]["log_unlinked_linked"]
        - laws[2]["log_unlinked_linked"],
        laws[4]["log_neutral_nonneutral"]
        - laws[2]["log_neutral_nonneutral"],
    ])
    interior = bool(np.all(result.x > LOG_BOUNDS[0] + 1.0e-5)
                    and np.all(result.x < LOG_BOUNDS[1] - 1.0e-5))
    nontrivial = bool(all(
        NONTRIVIAL_WINDOW[0] < laws[horizon][CATEGORIES[0]]
        < NONTRIVIAL_WINDOW[1]
        for horizon in (2, 3, 4)
    ))
    return {
        "t": float(t_value),
        "r_nonzero_edge_amplitude": float(r_value),
        "effective_beta": float(growth.BETA - 2.0 * math.log(r_value)),
        "training_residual": training_residual.tolist(),
        "training_max_absolute_residual": float(
            np.max(np.abs(training_residual))
        ),
        "horizon4_holdout_residual": holdout.tolist(),
        "horizon4_max_absolute_residual": float(np.max(np.abs(holdout))),
        "parameters_interior": interior,
        "nontrivial_all_horizons": nontrivial,
        "laws": {str(horizon): law for horizon, law in laws.items()},
        "passes_training": bool(
            np.max(np.abs(training_residual)) < TRAIN_TOL and interior
        ),
        "passes_horizon4_holdout": bool(
            np.max(np.abs(training_residual)) < TRAIN_TOL
            and np.max(np.abs(holdout)) < HOLDOUT_LOG_RATIO_GATE
            and interior and nontrivial
        ),
    }


def find_candidates(model):
    initials = [
        np.log([t_value, r_value])
        for t_value in (0.1, 0.3, 0.7, 1.0, 2.0, 5.0)
        for r_value in (0.15, 0.35, 0.7, 1.0, 1.5, 3.0)
    ]
    rng = np.random.default_rng(20260821)
    initials.extend(rng.uniform(
        LOG_BOUNDS[0] + 0.2, LOG_BOUNDS[1] - 0.2, size=2
    ) for _ in range(24))
    rows = []
    for initial in initials:
        result = least_squares(
            model.training_residual,
            initial,
            bounds=(np.full(2, LOG_BOUNDS[0]),
                    np.full(2, LOG_BOUNDS[1])),
            xtol=1.0e-13,
            ftol=1.0e-13,
            gtol=1.0e-13,
            max_nfev=1200,
        )
        row = candidate_row(model, result)
        if not any(
            abs(math.log(row["t"] / old["t"])) < 1.0e-6
            and abs(math.log(
                row["r_nonzero_edge_amplitude"]
                / old["r_nonzero_edge_amplitude"]
            )) < 1.0e-6
            for old in rows
        ):
            rows.append(row)
    rows.sort(key=lambda row: (
        not row["passes_training"],
        row["training_max_absolute_residual"],
    ))
    return rows


def r_one_control(model):
    def objective(log_t):
        return float(np.linalg.norm(
            model.training_residual([float(log_t), 0.0])
        ))

    result = minimize_scalar(
        objective, bounds=LOG_BOUNDS, method="bounded",
        options={"xatol": 1.0e-13, "maxiter": 1000},
    )
    log_t = float(result.x)
    residual = model.training_residual([log_t, 0.0])
    return {
        "t": float(math.exp(log_t)),
        "r": 1.0,
        "training_residual": residual.tolist(),
        "training_max_absolute_residual": float(np.max(np.abs(residual))),
        "passes": bool(np.max(np.abs(residual)) < TRAIN_TOL),
    }


def sewing_residual(t_value, r_value):
    geometry = critical.lambda_tp(t_value, 1, 1)
    worst = 0.0
    for first, second in itertools.product(range(GROUP.order), repeat=2):
        first_weight = growth.event_weight(GROUP, (0,), (0,), (first,))
        second_weight = growth.event_weight(
            GROUP, (first, first), (0,), (second,)
        )
        reverse_first = growth.event_weight(
            GROUP, (0,), (0,), (second,)
        )
        reverse_second = growth.event_weight(
            GROUP, (second, second), (0,), (first,)
        )
        modifier = r_value ** (
            int(first != 0) + int(second != 0)
        )
        worst = max(worst, abs(
            geometry * modifier * first_weight * second_weight
            - geometry * modifier * reverse_first * reverse_second
        ))
    return float(worst)


def horizon3_sign_obstruction(model):
    """Resolve neutral/nonneutral stationarity by geometry and edge orbit."""
    child_index = {
        child: index for index, child in enumerate(model.states[2])
    }
    category_index = {key: index for index, key in enumerate(CATEGORIES)}
    initial = np.zeros((len(CATEGORIES), len(model.states[2])))
    state = model.states[1][0]
    for ideal, maxima, decorations, weight in global_gate.events(state):
        child = global_gate.child_state(state, ideal, maxima, decorations)
        if ideal == 0:
            key = CATEGORIES[0]
        elif decorations == (0,):
            key = CATEGORIES[1]
        else:
            key = CATEGORIES[2]
        initial[category_index[key], child_index[child]] += abs(weight) ** 2

    neutral = category_index[CATEGORIES[1]]
    nonneutral = category_index[CATEGORIES[2]]
    initial_totals = initial.sum(axis=1)
    rows = []
    for (varpi, maxima, nonzero), matrix in sorted(model.basis23.items()):
        coefficients = initial @ (matrix @ np.ones(matrix.shape[1]))
        signed = (
            coefficients[neutral] * initial_totals[nonneutral]
            - coefficients[nonneutral] * initial_totals[neutral]
        )
        rows.append({
            "geometry_signature": [varpi, maxima],
            "later_nonzero_edge_count": nonzero,
            "multiplier": (
                f"lambda({varpi},{maxima})*(r^2)^{nonzero}"
            ),
            "signed_cross_product_coefficient": float(signed),
        })
    values = np.asarray([
        row["signed_cross_product_coefficient"] for row in rows
    ])
    one_sided = bool(
        (np.all(values <= TOL) and np.any(values < -TOL))
        or (np.all(values >= -TOL) and np.any(values > TOL))
    )
    return {
        "stationarity_condition": (
            "sum lambda(varpi,m)*(r^2)^j*signed_coefficient = 0"
        ),
        "terms": rows,
        "all_nonzero_terms_have_one_sign": one_sided,
        "forbids_every_positive_CSG_and_positive_r": one_sided,
    }


def main():
    model = Model()
    sign_obstruction = horizon3_sign_obstruction(model)
    candidates = find_candidates(model)
    for row in candidates:
        row["fine_V_sewing_residual"] = sewing_residual(
            row["t"], row["r_nonzero_edge_amplitude"]
        )
    trained = [row for row in candidates if row["passes_training"]]
    passing = [row for row in trained if row["passes_horizon4_holdout"]]
    best = trained[0] if trained else candidates[0]
    control = r_one_control(model)

    decision = {
        "interior_horizon3_root_found": bool(trained),
        "unique_root_found_across_restarts": len(trained) == 1,
        "fine_sewing_preserved_at_roots": bool(trained) and all(
            row["fine_V_sewing_residual"] < TOL for row in trained
        ),
        "frozen_candidate_passes_horizon4": bool(passing),
        "r_equals_one_control_fails_training": not control["passes"],
        "positive_iid_edge_deformation_analytically_forbidden_at_horizon3": (
            sign_obstruction["forbids_every_positive_CSG_and_positive_r"]
        ),
        "minimal_iid_charge_deformation_certified": bool(passing),
        "horizon5_licensed": bool(passing),
    }
    output = {
        "experiment": "minimal iid charge-sensitive amplitude deformation",
        "group": GROUP.name,
        "amplitude": (
            "A_(t,r)=sqrt(lambda_t(varpi,m))*"
            "r^(number of nonzero newborn edge marks)*A_raw"
        ),
        "scope": {
            "derived": [
                "zero/nonzero is the unique GL(2,3) edge orbit split",
                "the modifier is event-local, incidence-preserving, and path-commuting",
            ],
            "modelling_assumption": (
                "one shared iid edge factor; Bell causality alone permits the larger star-kernel simplex"
            ),
        },
        "protocol": {
            "training": "both independent horizon-2 to horizon-3 log ratios",
            "holdout": "both horizon-4 log ratios with t and r frozen",
            "training_tolerance": TRAIN_TOL,
            "holdout_max_log_ratio_residual": HOLDOUT_LOG_RATIO_GATE,
            "nontrivial_unlinked_window": list(NONTRIVIAL_WINDOW),
            "deterministic_starts": 36,
            "random_starts": 24,
        },
        "candidates": candidates,
        "best_candidate": best,
        "r_equals_one_control": control,
        "horizon3_sign_obstruction": sign_obstruction,
        "decision": decision,
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "the two smallest cylinder ratios are solved before any larger-horizon calculation",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "the full covariant first-birth law is used; no charge outcomes are marginalized",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "the iid-edge reduction is explicitly labelled a modelling assumption, not a consequence of Bell locality",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "t and r are frozen before the untouched horizon-four prediction",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "both dimensionless log-ratio residuals and complete laws are reported",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "the undeformed r=1 model is rerun as a control",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "a horizon-four residual above 0.02 rejects the minimal model and blocks horizon five",
            },
        },
    }
    path = HERE / "minimal_charge_deformation_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("distinct candidates", len(candidates))
    for row in candidates[:8]:
        print("t", row["t"], "r", row["r_nonzero_edge_amplitude"],
              "train", row["training_max_absolute_residual"],
              "h4", row["horizon4_max_absolute_residual"],
              "pass", row["passes_horizon4_holdout"])
    print("r=1 control", control)
    print("horizon3 obstruction")
    for row in sign_obstruction["terms"]:
        print(row)
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
