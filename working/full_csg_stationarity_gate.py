"""Full positive CSG sequence stationarity gate through horizon five.

One new positive coupling t_k appears at each horizon.  The accepted target is
stationarity of both independent ratios in the first decorated cylinder law;
total linked/unlinked stationarity alone is retained only as a falsifying
control for parameter-per-horizon fitting.
"""

from __future__ import annotations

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
TOL = 1.0e-8
LOG_LOWER = math.log(1.0e-4)
LOG_UPPER = math.log(100.0)
NONTRIVIAL_WINDOW = (0.1, 0.9)


def lambda_general(couplings, varpi, maxima_count):
    return float(sum(
        math.comb(varpi - maxima_count, k - maxima_count) * couplings[k]
        for k in range(maxima_count, varpi + 1)
    ))


def combine_transition(basis, couplings):
    return sum(
        lambda_general(couplings, *signature) * matrix
        for signature, matrix in basis.items()
    )


def feature_strength(features, signatures, couplings):
    weights = np.asarray([
        lambda_general(couplings, *signature) for signature in signatures
    ])
    return features @ weights


def grouped_law(states, h2, couplings, horizon):
    state = states[1][0]
    child_index = {child: index for index, child in enumerate(states[2])}
    values = {
        "unlinked_empty_precursor": 0.0,
        "neutral_linked_mark": 0.0,
        "nonneutral_linked_marks": 0.0,
    }
    for ideal, maxima, decorations, weight in global_gate.events(state):
        geometry = lambda_general(
            couplings, int(ideal).bit_count(), len(maxima)
        )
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
        "log_unlinked_linked": float(math.log(
            probabilities["unlinked_empty_precursor"] / linked
        )),
        "log_neutral_nonneutral": float(math.log(
            probabilities["neutral_linked_mark"]
            / probabilities["nonneutral_linked_marks"]
        )),
    }


def summarize_values(values, horizon):
    total = sum(values.values())
    probabilities = {key: value / total for key, value in values.items()}
    linked = (probabilities["neutral_linked_mark"]
              + probabilities["nonneutral_linked_marks"])
    return {
        "horizon": horizon,
        **probabilities,
        "total_linked": linked,
        "log_unlinked_linked": float(math.log(
            probabilities["unlinked_empty_precursor"] / linked
        )),
        "log_neutral_nonneutral": float(math.log(
            probabilities["neutral_linked_mark"]
            / probabilities["nonneutral_linked_marks"]
        )),
    }


class StationarityModel:
    def __init__(self):
        self.states, _transfers, _events = growth.build_growth(GROUP, 4)
        self.basis23 = critical.transition_basis(self.states, 2)
        self.basis34 = critical.transition_basis(self.states, 3)
        self.strength = critical.CSGStrength()
        self.signatures4 = sorted({
            signature for state in self.states[4]
            for signature in self.strength.features(state)
        })
        self.features4 = critical.feature_matrix(
            self.states[4], self.strength, self.signatures4
        )

        # Contract the raw state sums once.  At horizon five every grouped
        # first-birth weight is a degree-four multilinear expression: one
        # first-birth lambda and one lambda from each later layer.  Keeping
        # those scalar coefficients is exact and avoids rebuilding dense
        # transfer products inside every optimizer evaluation.
        self.categories = (
            "unlinked_empty_precursor",
            "neutral_linked_mark",
            "nonneutral_linked_marks",
        )
        self.first_signatures = {
            "unlinked_empty_precursor": (0, 0),
            "neutral_linked_mark": (1, 1),
            "nonneutral_linked_marks": (1, 1),
        }
        category_index = {key: index for index, key in enumerate(self.categories)}
        child_index = {child: index for index, child in enumerate(self.states[2])}
        initial = np.zeros((len(self.categories), len(self.states[2])))
        state = self.states[1][0]
        for ideal, maxima, decorations, weight in global_gate.events(state):
            child = global_gate.child_state(state, ideal, maxima, decorations)
            if ideal == 0:
                key = "unlinked_empty_precursor"
            elif decorations == (0,):
                key = "neutral_linked_mark"
            else:
                key = "nonneutral_linked_marks"
            initial[category_index[key], child_index[child]] += abs(weight) ** 2

        self.coefficients = {2: [] , 3: [], 4: [], 5: []}
        self.coefficients[2].append(((), initial.sum(axis=1)))
        left23 = {
            signature: initial @ matrix
            for signature, matrix in self.basis23.items()
        }
        for signature23, left in left23.items():
            self.coefficients[3].append(((signature23,), left.sum(axis=1)))
        for signature23, left in left23.items():
            for signature34, matrix34 in self.basis34.items():
                left234 = left @ matrix34
                self.coefficients[4].append(
                    ((signature23, signature34), left234.sum(axis=1))
                )
                projected = left234 @ self.features4
                for column, signature4 in enumerate(self.signatures4):
                    self.coefficients[5].append(
                        ((signature23, signature34, signature4),
                         projected[:, column])
                    )

    def grouped_values(self, couplings, horizon):
        values = np.zeros(len(self.categories))
        for signatures, coefficients in self.coefficients[horizon]:
            factor = 1.0
            for signature in signatures:
                factor *= lambda_general(couplings, *signature)
            values += factor * coefficients
        for index, category in enumerate(self.categories):
            values[index] *= lambda_general(
                couplings, *self.first_signatures[category]
            )
        return {category: float(values[index])
                for index, category in enumerate(self.categories)}

    def laws(self, couplings, maximum_horizon):
        return {
            horizon: summarize_values(
                self.grouped_values(couplings, horizon), horizon
            )
            for horizon in range(2, maximum_horizon + 1)
        }

    def residual(self, log_parameters, maximum_horizon, full):
        couplings = np.concatenate(([1.0], np.exp(log_parameters)))
        laws = self.laws(couplings, maximum_horizon)
        baseline = laws[2]
        residuals = []
        for horizon in range(3, maximum_horizon + 1):
            residuals.append(
                laws[horizon]["log_unlinked_linked"]
                - baseline["log_unlinked_linked"]
            )
            if full:
                residuals.append(
                    laws[horizon]["log_neutral_nonneutral"]
                    - baseline["log_neutral_nonneutral"]
                )
        return np.asarray(residuals)


def optimize(model, maximum_horizon, full, seed):
    dimension = maximum_horizon - 1
    rng = np.random.default_rng(seed + maximum_horizon * 101 + int(full) * 17)
    initials = []
    for base in (0.25, 0.5, 0.8, 1.0, 1.5, 2.0):
        initials.append(np.log([base ** k for k in range(1, dimension + 1)]))
    initials.extend(rng.uniform(-2.0, 1.0, size=dimension) for _ in range(18))
    runs = []
    for initial in initials:
        result = least_squares(
            lambda values: model.residual(
                values, maximum_horizon, full
            ),
            initial,
            bounds=(np.full(dimension, LOG_LOWER),
                    np.full(dimension, LOG_UPPER)),
            xtol=1.0e-13,
            ftol=1.0e-13,
            gtol=1.0e-13,
            max_nfev=2500,
        )
        residual = model.residual(result.x, maximum_horizon, full)
        couplings = np.concatenate(([1.0], np.exp(result.x)))
        laws = model.laws(couplings, maximum_horizon)
        baseline_unlinked = laws[2]["unlinked_empty_precursor"]
        interior = bool(np.all(result.x > LOG_LOWER + 1.0e-5)
                        and np.all(result.x < LOG_UPPER - 1.0e-5))
        nontrivial = bool(
            NONTRIVIAL_WINDOW[0] < baseline_unlinked
            < NONTRIVIAL_WINDOW[1]
        )
        runs.append({
            "norm": float(np.linalg.norm(residual)),
            "result": result,
            "residual": residual,
            "couplings": couplings,
            "laws": laws,
            "baseline_unlinked": baseline_unlinked,
            "interior": interior,
            "nontrivial": nontrivial,
        })
    if full:
        runs.sort(key=lambda row: row["norm"])
    else:
        # The control is underdetermined. Prefer an exact, interior,
        # nontrivial representative instead of allowing an arbitrary exact
        # but nearly empty solution to determine the diagnostic flag.
        runs.sort(key=lambda row: (
            row["norm"] >= TOL,
            not row["interior"],
            not row["nontrivial"],
            row["norm"],
        ))
    selected = runs[0]
    norm = selected["norm"]
    result = selected["result"]
    residual = selected["residual"]
    couplings = selected["couplings"]
    laws = selected["laws"]
    baseline_unlinked = selected["baseline_unlinked"]
    interior = selected["interior"]
    return {
        "maximum_horizon": maximum_horizon,
        "target": "full_two_ratio" if full else "total_only_control",
        "unknown_positive_couplings": dimension,
        "stationarity_equations": len(residual),
        "couplings_t0_through_tmax": couplings.tolist(),
        "residual_vector": residual.tolist(),
        "l2_residual": norm,
        "maximum_absolute_residual": float(np.max(np.abs(residual))),
        "optimizer_success": bool(result.success),
        "optimizer_message": result.message,
        "parameters_interior": interior,
        "nontrivial_baseline": bool(
            NONTRIVIAL_WINDOW[0] < baseline_unlinked
            < NONTRIVIAL_WINDOW[1]
        ),
        "laws": {str(horizon): law for horizon, law in laws.items()},
        "restart_best_norms": sorted(row["norm"] for row in runs)[:8],
        "passes_exact_stationarity_gate": bool(
            np.max(np.abs(residual)) < TOL
            and interior
            and NONTRIVIAL_WINDOW[0] < baseline_unlinked
            < NONTRIVIAL_WINDOW[1]
        ),
    }


def sewing_residual(couplings):
    # Every incomparable marked V path receives the same positive t1 factor.
    factor = couplings[1]
    worst = 0.0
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
    return float(worst)


def main():
    model = StationarityModel()

    # Independent numerical check of the sufficient-statistic contraction
    # against the original dense transfer calculation on a transitive-
    # percolation sequence t_k=t^k.
    reference_t = 0.8
    reference_couplings = np.asarray(
        [reference_t ** k for k in range(5)], dtype=float
    )
    cached_reference = model.laws(reference_couplings, 5)
    reference_b23 = combine_transition(model.basis23, reference_couplings)
    reference_b34 = combine_transition(model.basis34, reference_couplings)
    reference_h2 = {
        2: np.ones(len(model.states[2])),
        3: reference_b23 @ np.ones(len(model.states[3])),
        4: reference_b23 @ (
            reference_b34 @ np.ones(len(model.states[4]))
        ),
        5: reference_b23 @ (
            reference_b34 @ feature_strength(
                model.features4, model.signatures4, reference_couplings
            )
        ),
    }
    direct_reference = {
        horizon: grouped_law(
            model.states, reference_h2[horizon], reference_couplings, horizon
        )
        for horizon in range(2, 6)
    }
    contraction_validation_residual = max(
        abs(cached_reference[horizon][key] - direct_reference[horizon][key])
        for horizon in range(2, 6)
        for key in (
            "unlinked_empty_precursor", "neutral_linked_mark",
            "nonneutral_linked_marks", "log_unlinked_linked",
            "log_neutral_nonneutral",
        )
    )

    # At horizon three, equality of the neutral/nonneutral ratio is linear in
    # the positive lambdas.  If every signed coefficient has the same sign,
    # no strictly positive CSG sequence can satisfy it; this is stronger than
    # the numerical boundary search.
    initial_coefficients = model.coefficients[2][0][1]
    neutral_index = model.categories.index("neutral_linked_mark")
    nonneutral_index = model.categories.index("nonneutral_linked_marks")
    horizon3_obstruction = []
    for signatures, coefficients in model.coefficients[3]:
        signature = signatures[0]
        signed_coefficient = (
            coefficients[neutral_index]
            * initial_coefficients[nonneutral_index]
            - coefficients[nonneutral_index]
            * initial_coefficients[neutral_index]
        )
        horizon3_obstruction.append({
            "lambda_signature": list(signature),
            "signed_cross_product_coefficient": float(signed_coefficient),
        })
    obstruction_values = np.asarray([
        row["signed_cross_product_coefficient"]
        for row in horizon3_obstruction
    ])
    same_sign_obstruction = bool(
        (np.all(obstruction_values <= TOL)
         and np.any(obstruction_values < -TOL))
        or (np.all(obstruction_values >= -TOL)
            and np.any(obstruction_values > TOL))
    )

    full_rows = [
        optimize(model, maximum_horizon, True, 20260821)
        for maximum_horizon in (3, 4, 5)
    ]
    control_rows = [
        optimize(model, maximum_horizon, False, 20260822)
        for maximum_horizon in (3, 4, 5)
    ]
    for row in full_rows + control_rows:
        row["fine_V_sewing_residual"] = sewing_residual(
            row["couplings_t0_through_tmax"]
        )

    full_by_horizon = {row["maximum_horizon"]: row for row in full_rows}
    control_by_horizon = {row["maximum_horizon"]: row for row in control_rows}
    first_failed_horizon = next((
        horizon for horizon in (3, 4, 5)
        if not full_by_horizon[horizon]["passes_exact_stationarity_gate"]
    ), None)
    decision = {
        "full_cylinder_stationarity_through_horizon3": bool(
            full_by_horizon[3]["passes_exact_stationarity_gate"]
        ),
        "full_cylinder_stationarity_through_horizon4": bool(
            full_by_horizon[4]["passes_exact_stationarity_gate"]
        ),
        "full_cylinder_stationarity_through_horizon5": bool(
            full_by_horizon[5]["passes_exact_stationarity_gate"]
        ),
        "total_only_equations_fit_each_horizon": bool(all(
            control_by_horizon[horizon]["maximum_absolute_residual"] < TOL
            and control_by_horizon[horizon]["parameters_interior"]
            for horizon in (3, 4, 5)
        )),
        "total_only_nontrivial_fit_each_horizon": bool(all(
            control_by_horizon[horizon]["passes_exact_stationarity_gate"]
            for horizon in (3, 4, 5)
        )),
        "horizon3_positive_decoration_stationarity_analytically_forbidden": (
            same_sign_obstruction
        ),
        "fine_decorated_sewing_preserved": bool(all(
            row["fine_V_sewing_residual"] < TOL for row in full_rows
        )),
        "first_failed_full_stationarity_horizon": first_failed_horizon,
        "closed_positive_predictive_CSG_sequence_found": False,
        "horizon6_holdout_licensed": bool(
            full_by_horizon[5]["passes_exact_stationarity_gate"]
        ),
    }
    output = {
        "experiment": "full positive CSG sequence stationarity",
        "group": GROUP.name,
        "geometry_weight": (
            "lambda(varpi,m)=sum_{k=m}^varpi "
            "C(varpi-m,k-m)t_k, t_k>0, t_0=1"
        ),
        "acceptance": {
            "maximum_absolute_log_ratio_residual": TOL,
            "nontrivial_unlinked_probability_window": list(NONTRIVIAL_WINDOW),
            "couplings_must_be_strictly_inside_bounds": True,
            "full_target_ratios": [
                "unlinked/linked", "neutral/nonneutral conditioned on linked"
            ],
        },
        "equation_count": {
            "at_horizon_N": "2(N-2) stationarity equations",
            "unknowns": "N-1 positive couplings t_1,...,t_(N-1)",
            "overdetermined_from_horizon": 4,
        },
        "contraction_validation": {
            "reference_sequence": "t_k=0.8^k",
            "maximum_cached_vs_dense_residual": float(
                contraction_validation_residual
            ),
            "passes": bool(contraction_validation_residual < TOL),
        },
        "horizon3_decoration_ratio_obstruction": {
            "condition": (
                "sum_signature lambda(signature)*signed_coefficient = 0"
            ),
            "strictly_positive_lambdas": True,
            "coefficients": horizon3_obstruction,
            "all_nonzero_terms_have_one_sign": same_sign_obstruction,
        },
        "full_stationarity": full_rows,
        "total_only_controls": control_rows,
        "decision": decision,
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "the equation count exposes overdetermination from horizon four",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "both independent ratios of the covariant first-birth cylinder are used",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "only the previously classified positive CSG couplings are varied",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "multiple deterministic restarts and an exact total-only control separate optimization from structural failure",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "log-ratio residuals and the full cylinder laws are reported",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "the total-only control diagnoses one-parameter-per-horizon fitting",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "failure before horizon five blocks any horizon-six pattern claim",
            },
        },
    }
    path = HERE / "full_csg_stationarity_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    for row in full_rows:
        print("FULL", row["maximum_horizon"], "unknowns/equations",
              row["unknown_positive_couplings"], row["stationarity_equations"],
              "max residual", row["maximum_absolute_residual"],
              "couplings", row["couplings_t0_through_tmax"],
              "pass", row["passes_exact_stationarity_gate"])
    for row in control_rows:
        print("CONTROL", row["maximum_horizon"], "max residual",
              row["maximum_absolute_residual"], "pass",
              row["passes_exact_stationarity_gate"])
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
