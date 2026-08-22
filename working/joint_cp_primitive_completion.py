"""Primitive-completion sweep for the successful h_sigma metric.

The shape-only optimum and local charge Gram are frozen.  A uniform
noncommuting S3 reflection strength is then chosen by bisection to hit each
predeclared CP spectral gap.  No recursion residual enters that choice.  The
untouched question is whether the primitive completion preserves the already
predictive stage-4 metric.
"""

import json
from pathlib import Path

import numpy as np

import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth
import z3x3_nonstationary_bond2 as invariant


TARGET_GAPS = (0.001, 0.005, 0.01)


def strength_for_gap(gram, shape_parameters, target):
    ap, ag = shape_parameters

    def channel_at(b0):
        return joint.normalized_channel(
            gram, "joint", np.asarray([ap, ag, b0, 0.0, 0.0]))

    low, high = 0.0, 1.5
    if channel_at(high)[1]["spectral_gap"] < target:
        raise AssertionError("target CP gap is outside the sweep bracket")
    for _ in range(60):
        middle = 0.5 * (low + high)
        if channel_at(middle)[1]["spectral_gap"] < target:
            low = middle
        else:
            high = middle
    matrices, channel = channel_at(high)
    return high, matrices, channel


def main():
    root = Path(__file__).parent
    ledger = json.loads((root / "common_cp_ledger.json").read_text(encoding="utf-8"))
    result = json.loads((root / "joint_geometry_charge_cp.json").read_text(
        encoding="utf-8"))
    shape = result["variants"]["shape"]
    mix = float(shape["feature_mix"])
    ap, ag = shape["extra_parameters"]
    seed = np.asarray(ledger["cst"]["product_ablation"]["parameters"])
    gram = invariant.local_gram(seed[:len(joint.BASIS)])

    states, transfers, _ = growth.build_growth(joint.GROUP, 4)
    values, vectors = np.linalg.eigh(gram)
    gram_root = (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.T
    plans = {n: joint.prepare_training_plan(states[n], gram_root) for n in (1, 2, 3)}

    rows = []
    for target in TARGET_GAPS:
        b0, matrices, channel = strength_for_gap(gram, (ap, ag), target)
        kernels = {n: ((1 - mix) * np.eye(plans[n]["state_count"]) +
                       mix * joint.planned_feature_kernel(plans[n], matrices))
                   for n in (1, 2, 3)}
        training = [growth.recursion_residual(kernels[n], kernels[n + 1],
                                               transfers[n])
                    for n in (1, 2)]
        pullback, health4 = joint.stage4_pullback(
            states[4], transfers[3], gram, matrices, mix)
        residual4, lambda4 = growth.recursion_residual(
            kernels[3], pullback, np.eye(len(kernels[3])))
        permutation = joint.common.j_permutation(states[3])
        j = np.eye(len(permutation))[permutation]
        j_residual = float(np.max(abs(kernels[3].conj() -
                                      j @ kernels[3] @ j.T)))
        row = dict(
            target_gap=target, b0=b0, actual_gap=channel["spectral_gap"],
            fixed_multiplicity=channel["fixed_multiplicity"],
            fixed_residual=channel["fixed_residual"],
            shape_scales=channel["shape_scales"],
            shape_strengths=channel["shape_strengths"],
            train_residuals=[item[0] for item in training],
            train_lambdas=[item[1] for item in training],
            stage4_residual=residual4, stage4_lambda=lambda4,
            stage4_diagnostics=health4, j_residual_stage3=j_residual,
            passes=bool(residual4 < 0.05 and
                        channel["fixed_multiplicity"] == 1 and
                        channel["spectral_gap"] >= target * (1 - 1e-10) and
                        health4["condition_bound"] < 1e8 and
                        j_residual < 1e-10))
        rows.append(row)
        print("gap %.3g: b0 %.6f, train3 %.6f, stage4 %.6f, condition %.3e" %
              (target, b0, training[1][0], residual4,
               health4["condition_bound"]))

    output = dict(
        experiment="primitive completion of h_sigma metric",
        frozen_shape_source="joint_geometry_charge_cp shape-only optimum",
        strength_selection="bisection on CP gap only; no recursion residual used",
        target_gaps=TARGET_GAPS, rows=rows,
        primitive_completion_pass=all(row["passes"] for row in rows),
        physical_m2_test_ready=any(row["passes"] for row in rows))
    path = root / "joint_cp_primitive_completion.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("PASS" if output["primitive_completion_pass"] else "REJECT",
          "primitive completion sweep")
    print("saved", path)


if __name__ == "__main__":
    main()
