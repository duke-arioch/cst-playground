"""Geometry-block-controlled D=4 carrier with sealed coherence holdout.

Within each unlabeled causet geometry, joint charge/shape features are averaged
only over that causet's automorphism group.  A separately weighted global
feature supplies weak cross-geometry coherence.  The physical D=4 factor is
id_M2 on the verified clock doublet tensor a primitive M2 metric channel.

Fit data: recursion through stage 3 and coherence anatomy at stage 2.
Holdouts: stage-4 recursion and stage-3 coherence anatomy.
"""

import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

import factorized_d4_carrier as d4
import joint_cp_primitive_completion as completion
import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth
import z3x3_nonstationary_bond2 as invariant


TARGET_GAP = 0.005


def mask_blocks(states):
    blocks = {}
    for index, (mask, _) in enumerate(states):
        blocks.setdefault(mask, []).append(index)
    return blocks


def prepare_block_plans(states, root):
    n = len(states[0][1])
    alpha = joint.common.ALPHAS[n]
    plans = []
    for mask, indices_list in mask_blocks(states).items():
        indices = np.asarray(indices_list, dtype=int)
        charges = np.asarray([states[index][1] for index in indices], dtype=np.int8)
        shapes = np.asarray(joint.vertex_shapes(mask, n), dtype=np.int8)
        _, _, automorphisms = growth.canon_poset(mask, n)
        permutation_data = []
        for automorphism in automorphisms:
            permutation = np.asarray(automorphism)
            coefficients = np.ones((len(indices), len(alpha)))
            for position in range(n):
                coefficients *= root[charges[:, permutation[position]][:, None],
                                     alpha[:, position][None, :]]
            permutation_data.append(
                (coefficients, tuple(int(shapes[permutation[position]])
                                     for position in range(n))))
        plans.append(dict(indices=indices, alpha=alpha,
                          permutation_data=permutation_data,
                          normalization=len(automorphisms)))
    return plans


def block_features(plan, matrices):
    features = np.zeros((len(plan["indices"]), len(plan["alpha"]), 4))
    product_cache = {}
    for coefficients, sigma_sequence in plan["permutation_data"]:
        products = product_cache.get(sigma_sequence)
        if products is None:
            products = joint.batch_products(plan["alpha"], sigma_sequence, matrices)
            product_cache[sigma_sequence] = products
        features += coefficients[:, :, None] * products[None, :, :]
    features /= plan["normalization"]
    return features.reshape(len(plan["indices"]), 4 * len(plan["alpha"]))


def planned_block_kernel(plans, matrices, state_count):
    kernel = np.zeros((state_count, state_count))
    for plan in plans:
        features = block_features(plan, matrices)
        block = 0.5 * (features @ features.T)
        kernel[np.ix_(plan["indices"], plan["indices"])] = block
    return kernel


def planned_global_kernel(plan, matrices):
    return joint.planned_feature_kernel(plan, matrices)


def model_kernel(block, global_feature, mix, cross):
    feature = (1 - cross) * block + cross * global_feature
    return (1 - mix) * np.eye(len(block)) + mix * feature


def unpack(parameters, allow_cross, gram):
    mix = 0.98 / (1 + np.exp(-parameters[0]))
    if allow_cross:
        cross = 0.2 / (1 + np.exp(-parameters[1]))
        ap, ag = parameters[2:4]
    else:
        cross = 0.0
        ap, ag = parameters[1:3]
    b0, matrices, channel = completion.strength_for_gap(
        gram, (ap, ag), TARGET_GAP)
    return float(mix), float(cross), float(ap), float(ag), b0, matrices, channel


def prepare_training(states, root):
    return {
        n: dict(block=prepare_block_plans(states[n], root),
                global_plan=joint.prepare_training_plan(states[n], root),
                count=len(states[n]))
        for n in (1, 2, 3)
    }


def fit(states, transfers, training, gram, allow_cross, starts, seed=None):
    exact_anatomy2 = d4.coherence_profile(
        transfers[2].conj().T @ transfers[2], states[2])
    dimension = 4 if allow_cross else 3

    def evaluate(parameters, details=False):
        mix, cross, ap, ag, b0, matrices, channel = unpack(
            parameters, allow_cross, gram)
        kernels = {}
        components = {}
        for n in (1, 2, 3):
            data = training[n]
            block = planned_block_kernel(data["block"], matrices, data["count"])
            global_feature = planned_global_kernel(data["global_plan"], matrices)
            kernels[n] = model_kernel(block, global_feature, mix, cross)
            components[n] = (block, global_feature)
        recursions = [growth.recursion_residual(kernels[n], kernels[n + 1],
                                                transfers[n])
                      for n in (1, 2)]
        health = [joint.diagnostics(kernels[n]) for n in (1, 2, 3)]
        anatomy2 = d4.coherence_profile(kernels[2], states[2])
        anatomy_penalty = 0.2 * (
            (anatomy2["same_geometry_offdiagonal_fraction"] -
             exact_anatomy2["same_geometry_offdiagonal_fraction"]) ** 2 +
            (anatomy2["cross_geometry_fraction"] -
             exact_anatomy2["cross_geometry_fraction"]) ** 2)
        condition_penalty = sum(
            max(0.0, math.log10(item["condition"]) - 7) ** 2
            for item in health) * 1e-4
        loss = sum(item[0] ** 2 for item in recursions)
        loss += anatomy_penalty + condition_penalty
        loss += 1e-8 * (ap ** 2 + ag ** 2) + 1e-8 * cross ** 2
        if details:
            return dict(
                loss=float(loss), mix=mix, cross=cross, ap=ap, ag=ag, b0=b0,
                matrices=matrices, channel=channel, kernels=kernels,
                components=components, recursions=recursions, health=health,
                training_anatomy=anatomy2, exact_training_anatomy=exact_anatomy2)
        return loss

    rng = np.random.default_rng(260700096 + (8200 if allow_cross else 8100))
    runs = []
    for _ in range(starts):
        if seed is None:
            initial = np.asarray([5.0, -4.8, 0.5])
            initial += np.asarray([0.2, 0.3, 0.2]) * rng.normal(size=3)
        else:
            initial = np.asarray([seed[0], -3.5, seed[1], seed[2]])
            initial += np.asarray([0.1, 0.5, 0.15, 0.15]) * rng.normal(size=4)
        bounds = ([(-6, 6), (-7.5, 0), (-3, 3)] if not allow_cross else
                  [(-6, 6), (-8, 2), (-7.5, 0), (-3, 3)])
        result = minimize(evaluate, initial, method="L-BFGS-B", bounds=bounds,
                          options={"maxiter": 180, "ftol": 1e-12,
                                   "gtol": 2e-8, "maxls": 25})
        runs.append((evaluate(result.x, True), result.x, bool(result.success)))
    runs.sort(key=lambda run: run[0]["loss"])
    return runs


def global_stage4_feature(states4, transfer, root, matrices):
    representatives, _, fibres = joint.joint_multiset_data(states4)
    features = joint.symmetrized_features(representatives, root, matrices)
    representative = 0.5 * (features @ features.T)
    aggregate = np.zeros((len(fibres), transfer.shape[1]), complex)
    counts = np.empty(len(fibres))
    for row, indices in enumerate(fibres):
        aggregate[row] = np.sum(transfer[indices, :], axis=0)
        counts[row] = len(indices)
    pullback = aggregate.conj().T @ representative @ aggregate
    weighted = np.sqrt(counts)[:, None] * representative * np.sqrt(counts)[None, :]
    maximum = max(float(np.linalg.eigvalsh(weighted)[-1]), 0.0)
    return pullback, maximum, len(fibres)


def block_stage4_feature(states4, transfer, root, matrices):
    plans = prepare_block_plans(states4, root)
    pullback = np.zeros((transfer.shape[1], transfer.shape[1]), complex)
    maximum = 0.0
    dimensions = []
    for plan in plans:
        features = block_features(plan, matrices)
        block = 0.5 * (features @ features.T)
        part = transfer[plan["indices"], :]
        pullback += part.conj().T @ block @ part
        maximum = max(maximum, float(np.linalg.eigvalsh(block)[-1]))
        dimensions.append(len(plan["indices"]))
    return pullback, maximum, sorted(dimensions, reverse=True)


def record(label, runs, states, transfers, root, gram):
    detail, parameters, success = runs[0]
    block_pull, block_max, block_dimensions = block_stage4_feature(
        states[4], transfers[3], root, detail["matrices"])
    global_pull, global_max, global_count = global_stage4_feature(
        states[4], transfers[3], root, detail["matrices"])
    pullback = ((1 - detail["mix"]) * (transfers[3].conj().T @ transfers[3]) +
                detail["mix"] * ((1 - detail["cross"]) * block_pull +
                                 detail["cross"] * global_pull))
    residual4, lambda4 = growth.recursion_residual(
        detail["kernels"][3], pullback, np.eye(len(detail["kernels"][3])))
    minimum = 1 - detail["mix"]
    maximum = minimum + detail["mix"] * (
        (1 - detail["cross"]) * block_max + detail["cross"] * global_max)
    health4 = dict(
        rank=len(states[4]), min_eigenvalue_lower_bound=minimum,
        max_eigenvalue_bound=maximum, condition_bound=maximum / minimum,
        block_dimensions=block_dimensions, global_multiset_count=global_count)

    exact_holdout = d4.coherence_profile(
        transfers[3].conj().T @ transfers[3], states[3])
    candidate_holdout = d4.coherence_profile(detail["kernels"][3], states[3])
    same_key = "same_geometry_offdiagonal_fraction"
    nontrivial_key = "nontrivial_same_geometry_offdiagonal_fraction"
    same_retention = candidate_holdout[same_key] / max(exact_holdout[same_key], 1e-30)
    nontrivial_retention = (candidate_holdout[nontrivial_key] /
                            max(exact_holdout[nontrivial_key], 1e-30))

    permutation = joint.common.j_permutation(states[3])
    j = np.eye(len(permutation))[permutation]
    j_residual = float(np.max(abs(detail["kernels"][3].conj() -
                                  j @ detail["kernels"][3] @ j.T)))
    return dict(
        model=label, parameters=parameters.tolist(), optimizer_success=success,
        restart_losses=[run[0]["loss"] for run in runs],
        feature_mix=detail["mix"], cross_geometry_mix=detail["cross"],
        past_coefficient=detail["ap"], grandparent_coefficient=detail["ag"],
        metric_strength=detail["b0"], metric_channel=detail["channel"],
        train_residuals=[item[0] for item in detail["recursions"]],
        train_lambdas=[item[1] for item in detail["recursions"]],
        training_anatomy=detail["training_anatomy"],
        exact_training_anatomy=detail["exact_training_anatomy"],
        stage4_residual=residual4, stage4_lambda=lambda4,
        stage4_diagnostics=health4, j_residual_stage3=j_residual,
        heldout_candidate_anatomy=candidate_holdout,
        heldout_exact_anatomy=exact_holdout,
        same_geometry_retention_ratio=float(same_retention),
        nontrivial_same_geometry_retention_ratio=float(nontrivial_retention))


def main():
    root_path = Path(__file__).parent
    ledger = json.loads((root_path / "common_cp_ledger.json").read_text(
        encoding="utf-8"))
    seed = np.asarray(ledger["cst"]["product_ablation"]["parameters"])
    gram = invariant.local_gram(seed[:len(joint.BASIS)])
    values, vectors = np.linalg.eigh(gram)
    root = (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.T
    states, transfers, events = growth.build_growth(joint.GROUP, 4)
    training = prepare_training(states, root)
    print("sectors:", [len(states[n]) for n in range(1, 5)])
    print("geometry blocks:", [len(mask_blocks(states[n])) for n in range(1, 5)])

    print("Fitting geometry-block-only ablation...")
    block_runs = fit(states, transfers, training, gram, False, starts=3)
    block = record("geometry_block_only", block_runs, states, transfers, root, gram)
    print("  train %s -> stage4 %.6f; same retention %.3f; cross %.4f" %
          (block["train_residuals"], block["stage4_residual"],
           block["same_geometry_retention_ratio"],
           block["heldout_candidate_anatomy"]["cross_geometry_fraction"]))

    print("Fitting weak cross-geometry completion...")
    seed_cross = [block["parameters"][0], block["parameters"][1],
                  block["parameters"][2]]
    cross_runs = fit(states, transfers, training, gram, True, starts=4,
                     seed=seed_cross)
    cross = record("geometry_block_with_weak_cross", cross_runs, states,
                   transfers, root, gram)
    print("  train %s -> stage4 %.6f; same retention %.3f; cross %.4f" %
          (cross["train_residuals"], cross["stage4_residual"],
           cross["same_geometry_retention_ratio"],
           cross["heldout_candidate_anatomy"]["cross_geometry_fraction"]))

    clock = d4.clock_doublet_test(root_path)
    exact_cross = cross["heldout_exact_anatomy"]["cross_geometry_fraction"]
    candidate_cross = cross["heldout_candidate_anatomy"]["cross_geometry_fraction"]
    acceptance = dict(
        max_stage4_residual=0.05, min_metric_gap=1e-3,
        max_physical_m2_residual=1e-10, min_same_geometry_retention=0.1,
        min_nontrivial_same_geometry_retention=0.1,
        cross_geometry_ratio_range=[0.1, 10.0], max_condition=1e8,
        max_j_residual=1e-10)
    cross_ratio = candidate_cross / max(exact_cross, 1e-30)
    passed = bool(
        cross["stage4_residual"] < acceptance["max_stage4_residual"] and
        cross["metric_channel"]["spectral_gap"] >= acceptance["min_metric_gap"] and
        clock["same_clock_m2_residual"] < acceptance["max_physical_m2_residual"] and
        cross["same_geometry_retention_ratio"] >=
        acceptance["min_same_geometry_retention"] and
        cross["nontrivial_same_geometry_retention_ratio"] >=
        acceptance["min_nontrivial_same_geometry_retention"] and
        acceptance["cross_geometry_ratio_range"][0] <= cross_ratio <=
        acceptance["cross_geometry_ratio_range"][1] and
        cross["stage4_diagnostics"]["condition_bound"] < acceptance["max_condition"] and
        cross["j_residual_stage3"] < acceptance["max_j_residual"])

    output = dict(
        experiment="geometry-block-controlled factorized D4",
        group="Z3 x Z3", dimensions=[len(states[n]) for n in range(1, 5)],
        event_counts=[events[n] for n in range(1, 4)],
        fit_information=["recursion stages 1-3", "stage-2 coherence anatomy"],
        sealed_holdouts=["stage-4 recursion", "stage-3 coherence anatomy"],
        block_only_ablation=block, weak_cross_model=cross,
        physical_clock=clock, physical_m2_residual=clock["same_clock_m2_residual"],
        heldout_cross_geometry_ratio=float(cross_ratio),
        acceptance=acceptance, geometry_block_d4_pass=passed,
        bateman_turok_test_ready=passed)
    path = root_path / "geometry_block_d4.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("PASS" if passed else "REJECT", "geometry-block D4 carrier")
    print("saved", path)


if __name__ == "__main__":
    main()
