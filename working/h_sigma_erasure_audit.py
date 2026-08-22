"""Audit whether the h_sigma recursion win is an erasing boundary limit.

No parameter is fitted here.  The final shape-only solution fixes the
grandparent coefficient and feature mix; the past-complexity coefficient is
evaluated on a predeclared monotone grid.  We report recursion and the raw
relative feature weight carried by stage-4 states.
"""

import json
from pathlib import Path

import numpy as np

import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth
import z3x3_nonstationary_bond2 as invariant


PAST_COEFFICIENTS = (-2.5, -5.0, -7.5, -10.0)


def main():
    root = Path(__file__).parent
    ledger = json.loads((root / "common_cp_ledger.json").read_text(encoding="utf-8"))
    fitted = json.loads((root / "joint_geometry_charge_cp.json").read_text(
        encoding="utf-8"))
    shape = fitted["variants"]["shape"]
    mix = float(shape["feature_mix"])
    _, fitted_ap, fitted_ag = shape["parameters"]
    seed = np.asarray(ledger["cst"]["product_ablation"]["parameters"])
    gram = invariant.local_gram(seed[:len(joint.BASIS)])
    values, vectors = np.linalg.eigh(gram)
    gram_root = (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.T

    states, transfers, _ = growth.build_growth(joint.GROUP, 4)
    plans = {n: joint.prepare_training_plan(states[n], gram_root) for n in (1, 2, 3)}
    rows = []
    for ap in PAST_COEFFICIENTS:
        matrices, channel = joint.normalized_channel(
            gram, "shape", np.asarray([ap, fitted_ag]))
        kernels = {n: ((1 - mix) * np.eye(plans[n]["state_count"]) +
                       mix * joint.planned_feature_kernel(plans[n], matrices))
                   for n in (1, 2, 3)}
        train = [growth.recursion_residual(kernels[n], kernels[n + 1], transfers[n])
                 for n in (1, 2)]
        pullback, health4 = joint.stage4_pullback(
            states[4], transfers[3], gram, matrices, mix)
        residual4, _ = growth.recursion_residual(
            kernels[3], pullback, np.eye(len(kernels[3])))

        scales = np.asarray(channel["shape_scales"])
        products = []
        for mask, charges in states[4]:
            products.append(float(np.prod(scales[list(
                joint.vertex_shapes(mask, len(charges)))])))
        products = np.asarray(products)
        quantiles = np.quantile(products, [0, 0.1, 0.5, 0.9, 1])
        row = dict(
            past_coefficient=ap, grandparent_coefficient=fitted_ag,
            is_fitted_boundary=abs(ap - fitted_ap) < 1e-12,
            local_shape_scales=scales.tolist(),
            local_min_to_max_ratio=float(scales.min() / scales.max()),
            stage4_state_weight_quantiles=quantiles.tolist(),
            fraction_stage4_weight_below_1e3=float(np.mean(products < 1e-3)),
            fraction_stage4_weight_below_1e6=float(np.mean(products < 1e-6)),
            train_residuals=[item[0] for item in train],
            stage4_residual=residual4,
            condition_bound=health4["condition_bound"])
        rows.append(row)
        print("ap %5.1f: train3 %.6f, stage4 %.6f, local ratio %.3e, "
              "median state weight %.3e" %
              (ap, train[1][0], residual4, row["local_min_to_max_ratio"],
               quantiles[2]))

    improving_to_erasure = all(rows[i + 1]["stage4_residual"] <
                                rows[i]["stage4_residual"]
                                for i in range(len(rows) - 1))
    best = min(rows, key=lambda row: row["stage4_residual"])
    best_median_retention = best["stage4_state_weight_quantiles"][2]
    erasure_dominated = best_median_retention < 0.01
    output = dict(
        experiment="h_sigma erasure audit", fitted_past_coefficient=fitted_ap,
        fixed_grandparent_coefficient=fitted_ag,
        past_coefficient_grid=PAST_COEFFICIENTS, rows=rows,
        heldout_improves_monotonically_toward_erasure=improving_to_erasure,
        finite_grid_minimum_observed=not improving_to_erasure,
        best_grid_past_coefficient=best["past_coefficient"],
        best_grid_stage4_residual=best["stage4_residual"],
        best_grid_median_state_weight=best_median_retention,
        erasure_dominated_at_one_percent_median_threshold=erasure_dominated,
        nonerasing_bridge_claim_pass=(not improving_to_erasure and
                                      not erasure_dominated))
    path = root / "h_sigma_erasure_audit.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("PASS" if output["nonerasing_bridge_claim_pass"] else "FLAG",
          "non-erasing bridge claim")
    print("saved", path)


if __name__ == "__main__":
    main()
