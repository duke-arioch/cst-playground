"""Last static-kernel test: full invariant Gram inside geometry-block D=4.

The complete ten-dimensional positive S3 x J invariant local charge Gram is
retuned inside exact causet-geometry blocks.  h_sigma supplies a scalar
past-shape potential.  A bounded global charge feature provides weak
cross-geometry coherence.  The primitive metric ancilla and physical clock M2
remain factorized and are tested independently.

Fit: recursion through stage 3 plus stage-2 coherence anatomy.
Holdout: stage-4 recursion plus stage-3 coherence anatomy.
"""

import itertools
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


def pair_product_kernel(left, right, gram):
    left = np.asarray(left, dtype=int)
    right = np.asarray(right, dtype=int)
    result = np.ones((len(left), len(right)))
    for position in range(left.shape[1]):
        result *= gram[left[:, None, position], right[None, :, position]]
    return result


def geometry_weights(states, ap, ag):
    weights = []
    for mask, charges in states:
        signatures = joint.vertex_shapes(mask, len(charges))
        value = 1.0
        for sigma in signatures:
            parent_count, grandparent = joint.SHAPES[sigma]
            value *= math.exp(0.5 * (ap * parent_count / 2 + ag * grandparent))
        weights.append(value)
    weights = np.asarray(weights)
    return weights / max(float(weights.max()), 1e-30)


def block_kernel(states, gram, weights):
    kernel = np.zeros((len(states), len(states)))
    n = len(states[0][1])
    for mask, indices_list in mask_blocks(states).items():
        indices = np.asarray(indices_list, dtype=int)
        charges = np.asarray([states[index][1] for index in indices], dtype=int)
        _, _, automorphisms = growth.canon_poset(mask, n)
        block = np.zeros((len(indices), len(indices)))
        for automorphism in automorphisms:
            inverse = np.argsort(np.asarray(automorphism))
            block += pair_product_kernel(charges, charges[:, inverse], gram)
        block /= len(automorphisms)
        block *= weights[indices, None] * weights[indices][None, :]
        kernel[np.ix_(indices, indices)] = 0.5 * (block + block.T)
    return kernel


def global_kernel(states, gram, weights):
    charges = np.asarray([state[1] for state in states], dtype=int)
    n = charges.shape[1]
    kernel = np.zeros((len(states), len(states)))
    for permutation in itertools.permutations(range(n)):
        kernel += pair_product_kernel(charges, charges[:, permutation], gram)
    kernel /= math.factorial(n)
    kernel *= weights[:, None] * weights[None, :]
    return 0.5 * (kernel + kernel.T)


def model_kernel(states, gram, mix, cross, ap, ag):
    weights = geometry_weights(states, ap, ag)
    block = block_kernel(states, gram, weights)
    global_feature = global_kernel(states, gram, weights)
    feature = (1 - cross) * block + cross * global_feature
    return ((1 - mix) * np.eye(len(states)) + mix * feature,
            weights, block, global_feature)


def unpack(parameters, allow_cross):
    count = len(invariant.BASIS)
    theta = np.asarray(parameters[:count])
    mix = 0.98 / (1 + np.exp(-parameters[count]))
    if allow_cross:
        cross = 0.2 / (1 + np.exp(-parameters[count + 1]))
        ap, ag = parameters[count + 2:count + 4]
    else:
        cross = 0.0
        ap, ag = parameters[count + 1:count + 3]
    gram = invariant.local_gram(theta)
    return theta, float(mix), float(cross), float(ap), float(ag), gram


def fit(states, transfers, allow_cross, starts, seed):
    exact_anatomy2 = d4.coherence_profile(
        transfers[2].conj().T @ transfers[2], states[2])
    count = len(invariant.BASIS)
    dimension = count + (4 if allow_cross else 3)

    def evaluate(parameters, details=False):
        theta, mix, cross, ap, ag, gram = unpack(parameters, allow_cross)
        kernels = {}
        health = []
        for n in (1, 2, 3):
            kernels[n], _, _, _ = model_kernel(
                states[n], gram, mix, cross, ap, ag)
            health.append(joint.diagnostics(kernels[n]))
        recursions = [growth.recursion_residual(kernels[n], kernels[n + 1],
                                                transfers[n])
                      for n in (1, 2)]
        anatomy2 = d4.coherence_profile(kernels[2], states[2])
        same_exact = exact_anatomy2["same_geometry_offdiagonal_fraction"]
        cross_exact = exact_anatomy2["cross_geometry_fraction"]
        anatomy_penalty = 0.01 * (
            ((anatomy2["same_geometry_offdiagonal_fraction"] - same_exact) /
             max(same_exact, 1e-3)) ** 2 +
            ((anatomy2["cross_geometry_fraction"] - cross_exact) /
             max(cross_exact, 1e-3)) ** 2)
        condition_penalty = sum(
            max(0.0, math.log10(item["condition"]) - 7) ** 2
            for item in health) * 1e-4
        loss = sum(item[0] ** 2 for item in recursions)
        loss += anatomy_penalty + condition_penalty
        loss += 1e-8 * float(theta @ theta) + 1e-8 * (ap ** 2 + ag ** 2)
        if details:
            symmetry = max(np.max(abs(gram[np.ix_(action, action)] - gram))
                           for action in invariant.ACTIONS)
            return dict(
                loss=float(loss), theta=theta, mix=mix, cross=cross,
                ap=ap, ag=ag, gram=gram, kernels=kernels, health=health,
                recursions=recursions, training_anatomy=anatomy2,
                exact_training_anatomy=exact_anatomy2,
                local_symmetry_residual=float(symmetry))
        return loss

    rng = np.random.default_rng(260700096 + (9200 if allow_cross else 9100))
    runs = []
    for _ in range(starts):
        initial = np.zeros(dimension)
        if allow_cross:
            initial[:count] = seed[:count]
            initial[count] = seed[count]
            initial[count + 1] = -3.0 + 0.4 * rng.normal()
            initial[count + 2:] = seed[count + 1:count + 3]
            initial += 0.04 * rng.normal(size=dimension)
        else:
            initial[:count + 1] = seed[:count + 1]
            initial[count + 1:] = np.asarray([-5.0, 0.5])
            initial[:count] += 0.08 * rng.normal(size=count)
            initial[count:] += 0.1 * rng.normal(size=3)
        bounds = ([(-3, 3)] * count + [(-6, 6), (-7.5, 2), (-3, 3)]
                  if not allow_cross else
                  [(-3, 3)] * count + [(-6, 6), (-8, 2),
                                        (-7.5, 2), (-3, 3)])
        result = minimize(evaluate, initial, method="L-BFGS-B", bounds=bounds,
                          options={"maxiter": 240, "ftol": 1e-12,
                                   "gtol": 2e-8, "maxls": 25})
        runs.append((evaluate(result.x, True), result.x, bool(result.success)))
    runs.sort(key=lambda run: run[0]["loss"])
    return runs


def stage4_pullback(states4, transfer, gram, mix, cross, ap, ag):
    weights = geometry_weights(states4, ap, ag)
    block_pull = np.zeros((transfer.shape[1], transfer.shape[1]), complex)
    block_maximum = 0.0
    dimensions = []
    n = len(states4[0][1])
    for mask, indices_list in mask_blocks(states4).items():
        indices = np.asarray(indices_list, dtype=int)
        charges = np.asarray([states4[index][1] for index in indices], dtype=int)
        _, _, automorphisms = growth.canon_poset(mask, n)
        block = np.zeros((len(indices), len(indices)))
        for automorphism in automorphisms:
            inverse = np.argsort(np.asarray(automorphism))
            block += pair_product_kernel(charges, charges[:, inverse], gram)
        block /= len(automorphisms)
        block *= weights[indices, None] * weights[indices][None, :]
        block = 0.5 * (block + block.T)
        part = transfer[indices, :]
        block_pull += part.conj().T @ block @ part
        block_maximum = max(block_maximum, float(np.linalg.eigvalsh(block)[-1]))
        dimensions.append(len(indices))

    fibres = {}
    for index, (_, charges) in enumerate(states4):
        fibres.setdefault(tuple(sorted(charges)), []).append(index)
    representatives = list(fibres)
    representative_kernel = global_kernel(
        [(0, representative) for representative in representatives],
        gram, np.ones(len(representatives)))
    aggregate = np.zeros((len(representatives), transfer.shape[1]), complex)
    squared_weights = np.empty(len(representatives))
    for row, representative in enumerate(representatives):
        indices = np.asarray(fibres[representative], dtype=int)
        aggregate[row] = np.sum(weights[indices, None] * transfer[indices, :], axis=0)
        squared_weights[row] = np.sum(weights[indices] ** 2)
    global_pull = aggregate.conj().T @ representative_kernel @ aggregate
    weighted = (np.sqrt(squared_weights)[:, None] * representative_kernel *
                np.sqrt(squared_weights)[None, :])
    global_maximum = max(float(np.linalg.eigvalsh(weighted)[-1]), 0.0)

    pullback = ((1 - mix) * (transfer.conj().T @ transfer) +
                mix * ((1 - cross) * block_pull + cross * global_pull))
    minimum = 1 - mix
    maximum = minimum + mix * (
        (1 - cross) * block_maximum + cross * global_maximum)
    return pullback, dict(
        rank=len(states4), min_eigenvalue_lower_bound=minimum,
        max_eigenvalue_bound=maximum, condition_bound=maximum / minimum,
        block_dimensions=sorted(dimensions, reverse=True),
        charge_multiset_count=len(representatives))


def record(label, runs, states, transfers):
    detail, parameters, success = runs[0]
    pullback, health4 = stage4_pullback(
        states[4], transfers[3], detail["gram"], detail["mix"], detail["cross"],
        detail["ap"], detail["ag"])
    residual4, lambda4 = growth.recursion_residual(
        detail["kernels"][3], pullback, np.eye(len(detail["kernels"][3])))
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
    b0, _, channel = completion.strength_for_gap(
        detail["gram"], (detail["ap"], detail["ag"]), TARGET_GAP)
    return dict(
        model=label, parameters=parameters.tolist(), optimizer_success=success,
        restart_losses=[run[0]["loss"] for run in runs],
        local_gram=detail["gram"].tolist(),
        local_symmetry_residual=detail["local_symmetry_residual"],
        feature_mix=detail["mix"], cross_geometry_mix=detail["cross"],
        past_coefficient=detail["ap"], grandparent_coefficient=detail["ag"],
        metric_strength=b0, metric_channel=channel,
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
    root = Path(__file__).parent
    ledger = json.loads((root / "common_cp_ledger.json").read_text(encoding="utf-8"))
    seed = np.asarray(ledger["cst"]["product_ablation"]["parameters"])
    states, transfers, events = growth.build_growth(joint.GROUP, 4)
    print("sectors:", [len(states[n]) for n in range(1, 5)])
    print("Fitting full invariant Gram in geometry blocks...")
    block_runs = fit(states, transfers, False, starts=3, seed=seed)
    block = record("full_gram_geometry_blocks", block_runs, states, transfers)
    print("  train %s -> stage4 %.6f; same retention %.3f; cross %.4f" %
          (block["train_residuals"], block["stage4_residual"],
           block["same_geometry_retention_ratio"],
           block["heldout_candidate_anatomy"]["cross_geometry_fraction"]))

    print("Fitting full Gram with weak cross-geometry completion...")
    cross_runs = fit(states, transfers, True, starts=4,
                     seed=np.asarray(block["parameters"]))
    cross = record("full_gram_weak_cross", cross_runs, states, transfers)
    print("  train %s -> stage4 %.6f; same retention %.3f; cross %.4f" %
          (cross["train_residuals"], cross["stage4_residual"],
           cross["same_geometry_retention_ratio"],
           cross["heldout_candidate_anatomy"]["cross_geometry_fraction"]))

    clock = d4.clock_doublet_test(root)
    exact_cross = cross["heldout_exact_anatomy"]["cross_geometry_fraction"]
    candidate_cross = cross["heldout_candidate_anatomy"]["cross_geometry_fraction"]
    cross_ratio = candidate_cross / max(exact_cross, 1e-30)
    acceptance = dict(
        max_stage4_residual=0.05, min_metric_gap=1e-3,
        max_physical_m2_residual=1e-10, min_same_geometry_retention=0.1,
        min_nontrivial_same_geometry_retention=0.1,
        cross_geometry_ratio_range=[0.1, 10.0], max_condition=1e8,
        max_j_residual=1e-10, max_local_symmetry_residual=1e-10)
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
        cross["j_residual_stage3"] < acceptance["max_j_residual"] and
        cross["local_symmetry_residual"] < acceptance["max_local_symmetry_residual"])

    output = dict(
        experiment="full invariant Gram geometry-block D4",
        relation_to_fusion_lightcone=(
            "last static control before local conserved-flow dynamics; "
            "stage-held screening motivates correlation anatomy gate"),
        dimensions=[len(states[n]) for n in range(1, 5)],
        event_counts=[events[n] for n in range(1, 4)],
        fit_information=["recursion stages 1-3", "stage-2 coherence anatomy"],
        sealed_holdouts=["stage-4 recursion", "stage-3 coherence anatomy"],
        block_only=block, weak_cross=cross, physical_clock=clock,
        heldout_cross_geometry_ratio=float(cross_ratio), acceptance=acceptance,
        static_invariant_gram_pass=passed,
        conserved_flow_channel_required=not passed,
        bateman_turok_test_ready=passed)
    path = root / "geometry_block_full_gram_d4.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("PASS" if passed else "REJECT", "full invariant static Gram")
    print("saved", path)


if __name__ == "__main__":
    main()
