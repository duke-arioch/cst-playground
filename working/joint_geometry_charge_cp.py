"""Held-out test of a joint geometry-charge CP boundary channel.

The bounded causal shape h_sigma of a vertex is its radius-two past signature:
the Hasse-parent count capped at two, and whether any Hasse grandparent exists.
It is covariant, past-only, finite, and independent of stage number.

The local positive charge Gram cone is the complete real S3 x J commutant.
Its D=2 auxiliary matrices are

    M(alpha, sigma) = exp(a.h_sigma/2)
                      [I + s(alpha, sigma) Q_alpha],

where Q_alpha is an S3 reflection for nonneutral alpha and zero otherwise.
This makes the Kraus action genuinely joint: geometry controls the action of a
charge label on the auxiliary doublet.  Feature-level permutation projection
makes every finite-stage kernel PSD and covariant.

Three variants are fit only on stages 1->2->3 and predict untouched stage 4:
shape-only auxiliary weights, charge-only noncommuting memory, and the joint
geometry-conditioned noncommuting channel.  The local charge Gram cone is
shared by all three and is not counted as an auxiliary effect.
"""

import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

import common_cp_ledger as common
import local_kernel_group_scan as growth
import z3x3_nonstationary_bond2 as invariant


GROUP = common.GROUP
ELEMENTS = common.ELEMENTS
BASIS = common.BASIS
REFLECTIONS = common.REFLECTIONS
SHAPES = ((0, 0), (1, 0), (2, 0), (1, 1), (2, 1))
SHAPE_INDEX = {shape: index for index, shape in enumerate(SHAPES)}
IDENTITY = np.eye(2)


def vertex_shapes(mask, n):
    """Radius-two, past-only local signatures in the canonical labeling."""
    hasse = growth.hasse_mask(mask, n)
    parents = [tuple(i for i in range(n)
                     if (hasse >> (i * n + vertex)) & 1)
               for vertex in range(n)]
    signatures = []
    for vertex in range(n):
        parent_count = min(len(parents[vertex]), 2)
        has_grandparent = int(any(parents[parent] for parent in parents[vertex]))
        signature = (parent_count, has_grandparent)
        if signature not in SHAPE_INDEX:
            raise AssertionError("unregistered causal shape %r" % (signature,))
        signatures.append(SHAPE_INDEX[signature])
    return tuple(signatures)


def joint_multiset_data(states):
    representatives = []
    keys = []
    for mask, charges in states:
        shapes = vertex_shapes(mask, len(charges))
        key = tuple(sorted(zip(shapes, charges)))
        keys.append(key)
        representatives.append(key)
    unique = sorted(set(representatives))
    index = {representative: i for i, representative in enumerate(unique)}
    mapping = np.asarray([index[key] for key in keys], dtype=int)
    fibres = [[] for _ in unique]
    for state_index, representative_index in enumerate(mapping):
        fibres[representative_index].append(state_index)
    return unique, mapping, fibres


def shape_covariance_check(states):
    for mask, charges in states:
        n = len(charges)
        signatures = vertex_shapes(mask, n)
        _, _, automorphisms = growth.canon_poset(mask, n)
        for action in automorphisms:
            if sorted(signatures) != sorted(signatures[action[i]] for i in range(n)):
                return False
    return True


def raw_matrices(mode, extra):
    if mode == "shape":
        ap, ag = extra
        b0 = bp = bg = 0.0
    elif mode == "charge":
        ap = ag = bp = bg = 0.0
        b0, = extra
    elif mode == "joint":
        ap, ag, b0, bp, bg = extra
    else:
        raise ValueError(mode)

    matrices = np.empty((9, len(SHAPES), 2, 2))
    strengths = []
    scales = []
    for sigma, (parent_count, grandparent) in enumerate(SHAPES):
        hp = parent_count / 2
        hg = grandparent
        scale = math.exp(0.5 * (ap * hp + ag * hg))
        strength = 0.8 * math.tanh(b0 + bp * hp + bg * hg)
        scales.append(scale)
        strengths.append(strength)
        for alpha, (x, y) in enumerate(ELEMENTS):
            if y == 0:
                matrices[alpha, sigma] = scale * IDENTITY
            else:
                inverse_y = 1 if y == 1 else 2
                reflection = REFLECTIONS[(x * inverse_y) % 3]
                matrices[alpha, sigma] = scale * (IDENTITY + strength * reflection)
    return matrices, np.asarray(scales), np.asarray(strengths)


def normalized_channel(gram, mode, extra):
    """Normalize the covariant Kraus family and diagnose its Perron metric."""
    matrices, scales, strengths = raw_matrices(mode, extra)
    charge_weights = np.diag(gram)
    shape_weights = np.ones(len(SHAPES)) / len(SHAPES)
    image_identity = np.zeros((2, 2))
    for alpha in range(9):
        for sigma in range(len(SHAPES)):
            weight = charge_weights[alpha] * shape_weights[sigma]
            matrix = matrices[alpha, sigma]
            image_identity += weight * matrix.T @ matrix
    normalization = float(np.trace(image_identity) / 2)
    matrices /= math.sqrt(normalization)

    superoperator = np.zeros((4, 4))
    fixed = np.zeros((2, 2))
    metric = IDENTITY / 2
    for alpha in range(9):
        for sigma in range(len(SHAPES)):
            weight = charge_weights[alpha] * shape_weights[sigma]
            matrix = matrices[alpha, sigma]
            superoperator += weight * np.kron(matrix, matrix)
            fixed += weight * matrix.T @ metric @ matrix
    eigenvalues = np.linalg.eigvals(superoperator)
    multiplicity = int(np.sum(abs(eigenvalues - 1) < 1e-8))
    subleading = max((abs(value) for value in eigenvalues
                      if abs(value - 1) >= 1e-8), default=0.0)
    gap = 0.0 if multiplicity != 1 else max(0.0, float(1 - subleading))
    return matrices, dict(
        metric=metric.tolist(), fixed_residual=float(np.max(abs(fixed - metric))),
        unital_scalar_residual=float(np.max(abs(
            image_identity - np.trace(image_identity) * IDENTITY / 2))),
        perron_eigenvalue=float(max(abs(eigenvalues))),
        fixed_multiplicity=multiplicity, spectral_gap=gap,
        spectrum=[[float(value.real), float(value.imag)] for value in eigenvalues],
        shape_scales=scales.tolist(), shape_strengths=strengths.tolist())


def batch_products(alpha, sigma_sequence, matrices):
    products = np.broadcast_to(IDENTITY, (len(alpha), 2, 2)).copy()
    for position, sigma in enumerate(sigma_sequence):
        products = products @ matrices[alpha[:, position], sigma]
    return products.reshape(len(alpha), 4)


def symmetrized_features(representatives, root, matrices):
    """Permutation-average joint charge/shape MPS features before Gram."""
    n = len(representatives[0])
    alpha = common.ALPHAS[n]
    count = len(alpha)
    charges = np.asarray([[pair[1] for pair in representative]
                          for representative in representatives], dtype=np.int8)
    shapes = np.asarray([[pair[0] for pair in representative]
                         for representative in representatives], dtype=np.int8)
    features = np.zeros((len(representatives), count, 4))
    product_cache = {}
    for permutation in common.PERMUTATIONS[n]:
        perm = np.asarray(permutation)
        ordered_shapes = shapes[:, perm]
        coefficients = np.ones((len(representatives), count))
        for position in range(n):
            coefficients *= root[charges[:, perm[position]][:, None],
                                 alpha[:, position][None, :]]
        for sigma_sequence in sorted(set(map(tuple, ordered_shapes))):
            rows = np.all(ordered_shapes == np.asarray(sigma_sequence), axis=1)
            products = product_cache.get(sigma_sequence)
            if products is None:
                products = batch_products(alpha, sigma_sequence, matrices)
                product_cache[sigma_sequence] = products
            features[rows] += coefficients[rows, :, None] * products[None, :, :]
    features /= math.factorial(n)
    return features.reshape(len(representatives), 4 * count)


def prepare_training_plan(states, root):
    """Cache all invariant combinatorics and charge coefficients for a stage."""
    representatives, mapping, fibres = joint_multiset_data(states)
    n = len(representatives[0])
    alpha = common.ALPHAS[n]
    charges = np.asarray([[pair[1] for pair in representative]
                          for representative in representatives], dtype=np.int8)
    shapes = np.asarray([[pair[0] for pair in representative]
                         for representative in representatives], dtype=np.int8)
    permutation_data = []
    for permutation in common.PERMUTATIONS[n]:
        perm = np.asarray(permutation)
        ordered_shapes = shapes[:, perm]
        coefficients = np.ones((len(representatives), len(alpha)))
        for position in range(n):
            coefficients *= root[charges[:, perm[position]][:, None],
                                 alpha[:, position][None, :]]
        groups = []
        for sigma_sequence in sorted(set(map(tuple, ordered_shapes))):
            rows = np.flatnonzero(np.all(
                ordered_shapes == np.asarray(sigma_sequence), axis=1))
            groups.append((sigma_sequence, rows))
        permutation_data.append((coefficients, groups))
    return dict(alpha=alpha, mapping=mapping, fibres=fibres,
                representative_count=len(representatives),
                permutation_data=permutation_data,
                factorial=math.factorial(n), state_count=len(states))


def planned_feature_kernel(plan, matrices):
    count = len(plan["alpha"])
    features = np.zeros((plan["representative_count"], count, 4))
    product_cache = {}
    for coefficients, groups in plan["permutation_data"]:
        for sigma_sequence, rows in groups:
            products = product_cache.get(sigma_sequence)
            if products is None:
                products = batch_products(plan["alpha"], sigma_sequence, matrices)
                product_cache[sigma_sequence] = products
            features[rows] += coefficients[rows, :, None] * products[None, :, :]
    features = features.reshape(plan["representative_count"], 4 * count)
    features /= plan["factorial"]
    representative = 0.5 * (features @ features.T)
    mapping = plan["mapping"]
    return representative[np.ix_(mapping, mapping)]


def feature_kernel(states, gram, matrices):
    representatives, mapping, fibres = joint_multiset_data(states)
    values, vectors = np.linalg.eigh(gram)
    root = (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.T
    features = symmetrized_features(representatives, root, matrices)
    representative_kernel = 0.5 * (features @ features.T)
    return representative_kernel[np.ix_(mapping, mapping)], representative_kernel, fibres


def stage_kernel(states, gram, matrices, mix):
    feature, _, _ = feature_kernel(states, gram, matrices)
    return (1 - mix) * np.eye(len(states)) + mix * feature


def stage4_pullback(states, transfer, gram, matrices, mix):
    _, representative, fibres = feature_kernel(states, gram, matrices)
    aggregate = np.zeros((len(fibres), transfer.shape[1]), complex)
    counts = np.empty(len(fibres))
    for row, indices in enumerate(fibres):
        aggregate[row] = np.sum(transfer[indices, :], axis=0)
        counts[row] = len(indices)
    result = ((1 - mix) * (transfer.conj().T @ transfer) +
              mix * (aggregate.conj().T @ representative @ aggregate))
    weighted = np.sqrt(counts)[:, None] * representative * np.sqrt(counts)[None, :]
    maximum_feature = max(float(np.linalg.eigvalsh(weighted)[-1]), 0.0)
    minimum = 1 - mix
    maximum = minimum + mix * maximum_feature
    return result, dict(
        rank=len(states), min_eigenvalue_lower_bound=minimum,
        max_eigenvalue=maximum, condition_bound=maximum / minimum,
        joint_multiset_count=len(fibres))


def diagnostics(kernel):
    eigenvalues = np.linalg.eigvalsh(kernel)
    tolerance = max(1e-10 * eigenvalues[-1], 1e-12)
    positive = eigenvalues[eigenvalues > tolerance]
    return dict(min_eigenvalue=float(eigenvalues[0]), rank=len(positive),
                condition=float(positive[-1] / positive[0]))


def extra_count(mode):
    return {"shape": 2, "charge": 1, "joint": 5}[mode]


def unpack(parameters, mode, gram):
    mix = 0.98 / (1 + np.exp(-parameters[0]))
    extra = np.asarray(parameters[1:])
    matrices, channel = normalized_channel(gram, mode, extra)
    return mix, extra, matrices, channel


def fit(states, transfers, plans, gram, mode, starts, mix_seed):
    dimension = 1 + extra_count(mode)

    def evaluate(parameters, details=False):
        mix, extra, matrices, channel = unpack(parameters, mode, gram)
        kernels = {n: ((1 - mix) * np.eye(plans[n]["state_count"]) +
                       mix * planned_feature_kernel(plans[n], matrices))
                   for n in (1, 2, 3)}
        recursions = [growth.recursion_residual(kernels[n], kernels[n + 1],
                                                transfers[n])
                      for n in (1, 2)]
        health = [diagnostics(kernels[n]) for n in (1, 2, 3)]
        condition_penalty = sum(max(0.0, math.log10(item["condition"]) - 7) ** 2
                                for item in health) * 1e-4
        loss = sum(item[0] ** 2 for item in recursions) + condition_penalty
        loss += 1e-7 * float(extra @ extra)
        # The noncommuting variants are intended to select a Perron metric.
        if mode in ("charge", "joint"):
            gap_shortfall = max(0.0, 1e-3 - channel["spectral_gap"])
            loss += 10.0 * gap_shortfall ** 2
        if details:
            local_symmetry = max(np.max(abs(gram[np.ix_(action, action)] - gram))
                                 for action in invariant.ACTIONS)
            return dict(loss=float(loss), mix=mix, extra=extra,
                        gram=gram, matrices=matrices, channel=channel,
                        kernels=kernels, train_recursions=recursions,
                        train_diagnostics=health,
                        local_symmetry_residual=float(local_symmetry))
        return loss

    rng = np.random.default_rng(260700096 + {"shape": 7100,
                                             "charge": 7200,
                                             "joint": 7300}[mode])
    runs = []
    for start in range(starts):
        initial = np.zeros(dimension)
        initial[0] = mix_seed + 0.05 * rng.normal()
        initial[1:] = 0.25 * rng.normal(size=extra_count(mode))
        if mode in ("charge", "joint"):
            initial[1 + (0 if mode == "charge" else 2)] += 0.35
        if mode == "shape":
            auxiliary_bounds = [(-5, 5), (-5, 5)]
        elif mode == "charge":
            auxiliary_bounds = [(-2.5, 2.5)]
        else:
            auxiliary_bounds = [(-5, 5), (-5, 5)] + [(-2.5, 2.5)] * 3
        result = minimize(evaluate, initial, method="L-BFGS-B",
                          bounds=[(-6, 6)] + auxiliary_bounds,
                          options={"maxiter": 140, "ftol": 1e-12,
                                   "gtol": 2e-8, "maxls": 25})
        runs.append((evaluate(result.x, True), result.x, bool(result.success)))
    runs.sort(key=lambda run: run[0]["loss"])
    return runs


def record(label, runs, states, transfers):
    detail, parameters, success = runs[0]
    pullback, stage4_diagnostics = stage4_pullback(
        states[4], transfers[3], detail["gram"], detail["matrices"], detail["mix"])
    residual4, lambda4 = growth.recursion_residual(
        detail["kernels"][3], pullback, np.eye(len(detail["kernels"][3])))
    permutation = common.j_permutation(states[3])
    j = np.eye(len(permutation))[permutation]
    j_residual = float(np.max(abs(detail["kernels"][3].conj() -
                                  j @ detail["kernels"][3] @ j.T)))
    full_rank = all(item["rank"] == len(states[n])
                    for n, item in zip((1, 2, 3), detail["train_diagnostics"]))
    full_rank = full_rank and stage4_diagnostics["rank"] == len(states[4])
    return dict(
        model=label, parameter_count=len(parameters), parameters=parameters.tolist(),
        feature_mix=detail["mix"], extra_parameters=detail["extra"].tolist(),
        train_residuals=[item[0] for item in detail["train_recursions"]],
        train_lambdas=[item[1] for item in detail["train_recursions"]],
        train_diagnostics=detail["train_diagnostics"],
        stage4_residual=residual4, stage4_lambda=lambda4,
        stage4_diagnostics=stage4_diagnostics, full_rank=full_rank,
        j_residual_stage3=j_residual,
        local_symmetry_residual=detail["local_symmetry_residual"],
        auxiliary_channel=detail["channel"], optimizer_success=success,
        restart_losses=[run[0]["loss"] for run in runs])


def main():
    states, transfers, events = growth.build_growth(GROUP, 4)
    dimensions = [len(states[n]) for n in range(1, 5)]
    covariance = all(shape_covariance_check(states[n]) for n in range(1, 5))
    observed_shapes = sorted({SHAPES[sigma]
                              for n in range(1, 5)
                              for mask, charges in states[n]
                              for sigma in vertex_shapes(mask, len(charges))})
    print("Exact sectors:", dimensions)
    print("h_sigma shapes:", observed_shapes, "covariant:", covariance)

    seed_path = Path(__file__).with_name("common_cp_ledger.json")
    seed = np.asarray(json.loads(seed_path.read_text(encoding="utf-8"))
                      ["cst"]["product_ablation"]["parameters"])
    gram = invariant.local_gram(seed[:len(BASIS)])
    values, vectors = np.linalg.eigh(gram)
    root = (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.T
    plans = {n: prepare_training_plan(states[n], root) for n in (1, 2, 3)}
    print("Cached training representatives:",
          [plans[n]["representative_count"] for n in (1, 2, 3)])
    results = {}
    specifications = (("shape", 2), ("charge", 1), ("joint", 3))
    for mode, starts in specifications:
        print("Fitting %s auxiliary model on stages 1->2->3..." % mode)
        runs = fit(states, transfers, plans, gram, mode, starts,
                   float(seed[len(BASIS)]))
        results[mode] = record(mode + "_auxiliary", runs, states, transfers)
        result = results[mode]
        print("  train %s -> stage4 %.6f; gap %.3e; fixed %d" %
              (result["train_residuals"], result["stage4_residual"],
               result["auxiliary_channel"]["spectral_gap"],
               result["auxiliary_channel"]["fixed_multiplicity"]))

    acceptance = dict(
        max_stage4_residual=0.05, max_condition=1e8, min_cp_gap=1e-3,
        require_unique_auxiliary_fixed_point=True, require_full_rank=True,
        require_j_residual_below=1e-10,
        require_local_symmetry_residual_below=1e-10,
        min_improvement_over_each_ablation=0.01)
    joint = results["joint"]
    ablation_best = min(results["shape"]["stage4_residual"],
                        results["charge"]["stage4_residual"])
    passed = bool(
        covariance and joint["stage4_residual"] < acceptance["max_stage4_residual"] and
        joint["stage4_diagnostics"]["condition_bound"] < acceptance["max_condition"] and
        joint["auxiliary_channel"]["spectral_gap"] >= acceptance["min_cp_gap"] and
        joint["auxiliary_channel"]["fixed_multiplicity"] == 1 and
        joint["full_rank"] and joint["j_residual_stage3"] < 1e-10 and
        joint["local_symmetry_residual"] < 1e-10 and
        joint["stage4_residual"] <
        ablation_best - acceptance["min_improvement_over_each_ablation"])

    output = dict(
        experiment="joint geometry-charge CP boundary channel",
        group="Z3 x Z3", dimensions=dimensions,
        event_counts=[events[n] for n in range(1, 4)],
        h_sigma=dict(definition="(Hasse-parent count capped at 2, grandparent flag)",
                     radius=2, past_only=True, stage_independent=True,
                     registered_shapes=SHAPES, observed_shapes=observed_shapes,
                     covariance_exact=covariance),
        fit_stages=[1, 2, 3], held_out_stage=4,
        fixed_local_gram_source="common_cp_ledger D1 optimum",
        variants=results, acceptance=acceptance, joint_pass=passed,
        physical_m2_test_run=passed,
        physical_m2_reason=("joint recursive metric survived"
                            if passed else "run only after joint recursive metric survives"))
    path = Path(__file__).with_name("joint_geometry_charge_cp.json")
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("PASS" if passed else "REJECT", "joint geometry-charge CP model")
    print("saved", path)


if __name__ == "__main__":
    main()
