"""Common CP-ledger bridge: decorated CST, Fibonacci, and clocked Z4.

For Z3xZ3 CST, a single stage-shared noncommuting D=2 Kraus tensor generates a
permutation-symmetrized Gram feature on charge multisets.  The auxiliary metric
is the Perron fixed point of the induced CP channel, not a fitted boundary
matrix.  An identity geometry feature keeps the total kernel full rank.

The invariant local Gram cone is fitted on stages 1->2->3; stage 4 is untouched.
The D=1 limit is fit separately.  Exact Fibonacci-isometry and clocked-pointed
Z4 controls establish what the common CP language should reproduce.
"""

import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

import local_kernel_group_scan as growth
import z3x3_bond2_kernel as stationary
import z3x3_nonstationary_bond2 as nonstationary


GROUP = stationary.GROUP
ELEMENTS = stationary.ELEMENTS
BASIS = nonstationary.BASIS
REFLECTIONS = stationary.REFLECTIONS
VEC_IDENTITY = np.eye(2).reshape(-1)
PHI = (1 + np.sqrt(5.0)) / 2


def local_gram(theta):
    return nonstationary.local_gram(theta)


def raw_auxiliary_matrices(strength):
    matrices = []
    for x, y in ELEMENTS:
        if y == 0:
            matrices.append(np.eye(2))
        else:
            inverse_y = 1 if y == 1 else 2
            j = (x * inverse_y) % 3
            matrices.append(np.eye(2) + strength * REFLECTIONS[j])
    return matrices


def auxiliary_channel(gram, strength):
    """Normalize the S3/J-covariant CP channel so I/2 is its fixed metric."""
    weights = np.diag(gram)
    matrices = raw_auxiliary_matrices(strength)
    image_identity = sum(weight * matrix.T @ matrix
                         for weight, matrix in zip(weights, matrices))
    scale = float(np.trace(image_identity) / 2)
    matrices = [matrix / np.sqrt(scale) for matrix in matrices]
    superoperator = sum(weight * np.kron(matrix, matrix)
                        for weight, matrix in zip(weights, matrices))
    eigenvalues = np.linalg.eigvals(superoperator)
    fixed_multiplicity = int(np.sum(abs(eigenvalues - 1) < 1e-8))
    subleading = max((abs(value) for value in eigenvalues
                      if abs(value - 1) >= 1e-8), default=0.0)
    gap = 0.0 if fixed_multiplicity != 1 else float(1 - subleading)
    metric = np.eye(2) / 2
    fixed_residual = np.max(abs(sum(
        weight * matrix.T @ metric @ matrix
        for weight, matrix in zip(weights, matrices)) - metric))
    return matrices, dict(
        perron_eigenvalue=float(max(abs(eigenvalues))),
        fixed_multiplicity=fixed_multiplicity,
        spectral_gap=gap,
        metric=metric.tolist(),
        fixed_residual=float(fixed_residual),
        spectrum=[[float(value.real), float(value.imag)] for value in eigenvalues])


def multiset_data(states):
    representatives = sorted({tuple(sorted(charges)) for _, charges in states})
    index = {representative: i for i, representative in enumerate(representatives)}
    mapping = np.array([index[tuple(sorted(charges))] for _, charges in states])
    fibres = [[] for _ in representatives]
    for state_index, representative_index in enumerate(mapping):
        fibres[representative_index].append(state_index)
    return representatives, mapping, fibres


def alpha_sequences(n):
    return np.asarray(list(itertools.product(range(9), repeat=n)), dtype=np.int8)


ALPHAS = {n: alpha_sequences(n) for n in (1, 2, 3, 4)}
PERMUTATIONS = {n: tuple(itertools.permutations(range(n))) for n in (1, 2, 3, 4)}


def symmetrized_features(representatives, root, matrices):
    """Average the MPS feature itself over vertex orderings, preserving PSD."""
    charges = np.asarray(representatives, dtype=np.int8)
    n = charges.shape[1]
    alpha = ALPHAS[n]
    count = len(alpha)

    products = np.empty((count, 4))
    for row, sequence in enumerate(alpha):
        product = np.eye(2)
        for physical in sequence:
            product = product @ matrices[int(physical)]
        products[row] = product.reshape(-1)

    coefficients = np.zeros((len(charges), count))
    for permutation in PERMUTATIONS[n]:
        part = np.ones((len(charges), count))
        for position in range(n):
            part *= root[charges[:, permutation[position]][:, None],
                         alpha[:, position][None, :]]
        coefficients += part
    coefficients /= math.factorial(n)
    return (coefficients[:, :, None] * products[None, :, :]).reshape(
        len(charges), 4 * count)


def charge_kernel(states, gram, matrices):
    representatives, mapping, fibres = multiset_data(states)
    values, vectors = np.linalg.eigh(gram)
    root = (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.T
    features = symmetrized_features(representatives, root, matrices)
    kernel_representatives = 0.5 * (features @ features.T)
    kernel = kernel_representatives[np.ix_(mapping, mapping)]
    return kernel, kernel_representatives, fibres


def stage_kernel(states, gram, matrices, charge_mix):
    charge, representative, fibres = charge_kernel(states, gram, matrices)
    kernel = (1 - charge_mix) * np.eye(len(states)) + charge_mix * charge
    return kernel, representative, fibres


def stage4_pullback(states, transfer, gram, matrices, charge_mix):
    _, representative, fibres = charge_kernel(states, gram, matrices)
    aggregate = np.zeros((len(fibres), transfer.shape[1]), complex)
    counts = np.empty(len(fibres))
    for row, indices in enumerate(fibres):
        aggregate[row] = np.sum(transfer[indices, :], axis=0)
        counts[row] = len(indices)
    result = ((1 - charge_mix) * (transfer.conj().T @ transfer) +
              charge_mix * (aggregate.conj().T @ representative @ aggregate))
    weighted = np.sqrt(counts)[:, None] * representative * np.sqrt(counts)[None, :]
    eigenvalues = np.linalg.eigvalsh(weighted)
    minimum = 1 - charge_mix
    maximum = (1 - charge_mix) + charge_mix * max(float(eigenvalues[-1]), 0)
    return result, dict(
        rank=len(states), min_eigenvalue_lower_bound=minimum,
        max_eigenvalue=maximum, condition_bound=maximum / minimum,
        charge_multiset_count=len(fibres))


def kernel_diagnostics(kernel):
    eigenvalues = np.linalg.eigvalsh(kernel)
    tolerance = max(1e-10 * eigenvalues[-1], 1e-12)
    positive = eigenvalues[eigenvalues > tolerance]
    return dict(min_eigenvalue=float(eigenvalues[0]), rank=len(positive),
                condition=float(positive[-1] / positive[0]))


def unpack(parameters, memory):
    count = len(BASIS)
    theta = np.asarray(parameters[:count])
    charge_mix = 0.98 / (1 + np.exp(-parameters[count]))
    strength = 1.5 * np.tanh(parameters[count + 1]) if memory else 0.0
    gram = local_gram(theta)
    matrices, channel = auxiliary_channel(gram, strength)
    return theta, charge_mix, strength, gram, matrices, channel


def fit(states, transfers, memory, starts, seed=None):
    count = len(BASIS)
    dimension = count + (2 if memory else 1)

    def evaluate(parameters, details=False):
        theta, mix, strength, gram, matrices, channel = unpack(parameters, memory)
        kernels = {}
        representatives = {}
        for n in (1, 2, 3):
            kernels[n], representatives[n], _ = stage_kernel(
                states[n], gram, matrices, mix)
        recursions = [growth.recursion_residual(kernels[n], kernels[n + 1],
                                                transfers[n])
                      for n in (1, 2)]
        diagnostics = [kernel_diagnostics(kernels[n]) for n in (1, 2, 3)]
        penalty = sum(max(0.0, math.log10(item["condition"]) - 7) ** 2
                      for item in diagnostics) * 1e-4
        loss = sum(item[0] ** 2 for item in recursions) + penalty
        loss += 1e-8 * float(theta @ theta)
        if details:
            return dict(loss=float(loss), theta=theta, charge_mix=mix,
                        strength=strength, gram=gram, matrices=matrices,
                        channel=channel, kernels=kernels,
                        train_recursions=recursions,
                        train_diagnostics=diagnostics)
        return loss

    rng = np.random.default_rng(260700096 + (6000 if memory else 5000))
    runs = []
    for _ in range(starts):
        initial = np.zeros(dimension)
        if seed is None:
            initial[:count] = 0.2 * rng.normal(size=count)
            initial[count] = -1 + 0.5 * rng.normal()
        else:
            initial[:count + 1] = seed[:count + 1]
            initial[:count + 1] += 0.04 * rng.normal(size=count + 1)
            initial[count + 1] = 0.3 + 0.25 * rng.normal()
        bounds = [(-3, 3)] * count + [(-6, 6)] * (dimension - count)
        result = minimize(evaluate, initial, method="L-BFGS-B", bounds=bounds,
                          options={"maxiter": 300, "ftol": 1e-13,
                                   "gtol": 1e-9, "maxls": 30})
        runs.append((evaluate(result.x, True), result.x, bool(result.success)))
    runs.sort(key=lambda run: run[0]["loss"])
    return runs


def j_permutation(states):
    index = {state: i for i, state in enumerate(states)}
    result = []
    for mask, charges in states:
        n = len(charges)
        _, _, automorphisms = growth.canon_poset(mask, n)
        negative = tuple(int(GROUP.neg[charge]) for charge in charges)
        canonical = growth.canonical_charge(negative, tuple(range(n)),
                                             automorphisms, GROUP.order)
        result.append(index[(mask, canonical)])
    return np.asarray(result)


def record(label, runs, states, transfers):
    detail, parameters, success = runs[0]
    pullback, diagnostics4 = stage4_pullback(
        states[4], transfers[3], detail["gram"], detail["matrices"],
        detail["charge_mix"])
    residual4, lambda4 = growth.recursion_residual(
        detail["kernels"][3], pullback, np.eye(len(detail["kernels"][3])))
    permutation = j_permutation(states[3])
    j = np.eye(len(permutation))[permutation]
    j_residual = float(np.max(abs(detail["kernels"][3].conj() -
                                  j @ detail["kernels"][3] @ j.T)))
    full_rank = all(item["rank"] == len(states[n])
                    for n, item in zip((1, 2, 3), detail["train_diagnostics"]))
    full_rank = full_rank and diagnostics4["rank"] == len(states[4])
    return dict(
        model=label, parameter_count=len(parameters), parameters=parameters.tolist(),
        charge_mix=detail["charge_mix"], bond_strength=detail["strength"],
        train_residuals=[item[0] for item in detail["train_recursions"]],
        train_lambdas=[item[1] for item in detail["train_recursions"]],
        train_diagnostics=detail["train_diagnostics"],
        stage4_residual=residual4, stage4_lambda=lambda4,
        stage4_diagnostics=diagnostics4, full_rank=full_rank,
        j_residual_stage3=j_residual, auxiliary_channel=detail["channel"],
        optimizer_success=success,
        restart_losses=[run[0]["loss"] for run in runs])


def fibonacci_control():
    def paths(n):
        result = [(0,)]
        for _ in range(n):
            result = [path + (next_charge,)
                      for path in result
                      for next_charge in ((1,) if path[-1] == 0 else (0, 1))]
        return sorted(result)

    def pair_creation(n):
        source, target = paths(n), paths(n + 2)
        target_index = {path: i for i, path in enumerate(target)}
        transfer = np.zeros((len(target), len(source)))
        dimensions = (1.0, PHI)
        for column, path in enumerate(source):
            charge = path[-1]
            for middle in ((1,) if charge == 0 else (0, 1)):
                transfer[target_index[path + (middle, charge)], column] = np.sqrt(
                    dimensions[middle] / (dimensions[1] * dimensions[charge]))
        return transfer

    residuals, ranks = [], []
    for n in range(0, 11, 2):
        transfer = pair_creation(n)
        residuals.append(float(np.max(abs(transfer.T @ transfer -
                                          np.eye(transfer.shape[1])))))
        ranks.append(transfer.shape[0])
    return dict(model="Fibonacci pair-creation", metric="identity",
                isometry_residual=max(residuals), ranks=ranks,
                rank_growth=all(a < b for a, b in zip(ranks, ranks[1:])),
                entropy_rate=float(np.log(PHI)),
                clock_phase=[float(np.cos(2 * np.pi / 5)),
                             float(np.sin(2 * np.pi / 5))])


def pointed_z4_control():
    phase = 1j
    transfer = np.array([[phase]])
    metric = np.ones((1, 1))
    residual = float(np.max(abs(transfer.conj().T @ metric @ transfer - metric)))
    return dict(model="clocked pointed Z4", metric="identity",
                consistency_residual=residual, ranks=[1] * 8,
                rank_growth=False, clock_phase=[phase.real, phase.imag],
                clock_period=4)


def main():
    fibonacci = fibonacci_control()
    pointed = pointed_z4_control()
    print("Controls: Fibonacci isometry %.1e; Z4 consistency %.1e" %
          (fibonacci["isometry_residual"], pointed["consistency_residual"]))

    states, transfers, events = growth.build_growth(GROUP, 4)
    dimensions = [len(states[n]) for n in range(1, 5)]
    print("Z3xZ3 exact sectors:", dimensions)
    print("Fitting common-ledger D=1 control...")
    d1_runs = fit(states, transfers, memory=False, starts=5)
    d1 = record("common_CP_D1", d1_runs, states, transfers)
    print("  train %s -> stage4 %.6f" %
          (d1["train_residuals"], d1["stage4_residual"]))

    print("Fitting stage-shared noncommuting D=2 CP channel...")
    d2_runs = fit(states, transfers, memory=True, starts=6,
                  seed=np.asarray(d1["parameters"]))
    d2 = record("common_CP_D2", d2_runs, states, transfers)
    print("  train %s -> stage4 %.6f" %
          (d2["train_residuals"], d2["stage4_residual"]))
    print("  bond %.6f, CP gap %.6f, fixed multiplicity %d" %
          (d2["bond_strength"], d2["auxiliary_channel"]["spectral_gap"],
           d2["auxiliary_channel"]["fixed_multiplicity"]))
    print("  rank4 %d/%d condition <= %.3e J %.2e" %
          (d2["stage4_diagnostics"]["rank"], dimensions[3],
           d2["stage4_diagnostics"]["condition_bound"],
           d2["j_residual_stage3"]))

    acceptance = dict(max_stage4_residual=0.05,
                      max_condition=1e8, min_cp_gap=1e-3,
                      require_unique_auxiliary_fixed_point=True,
                      require_full_rank=True, require_j_residual_below=1e-10,
                      require_improvement_over_D1=True)
    passed = bool(
        d2["stage4_residual"] < acceptance["max_stage4_residual"] and
        d2["stage4_diagnostics"]["condition_bound"] < acceptance["max_condition"] and
        d2["auxiliary_channel"]["spectral_gap"] > acceptance["min_cp_gap"] and
        d2["auxiliary_channel"]["fixed_multiplicity"] == 1 and
        d2["full_rank"] and d2["j_residual_stage3"] < 1e-10 and
        d2["stage4_residual"] < d1["stage4_residual"] - 1e-4)
    output = dict(
        experiment="common CP ledger", controls=dict(fibonacci=fibonacci,
                                                       clocked_pointed_z4=pointed),
        cst=dict(group="Z3 x Z3", dimensions=dimensions,
                 event_counts=[events[n] for n in range(1, 4)],
                 fit_stages=[1, 2, 3], held_out_stage=4,
                 product_ablation=d1, cp_bond2=d2),
        acceptance=acceptance, common_cp_pass=passed,
        bateman_turok_test_run=False,
        bateman_turok_reason=("run only after recursive CST metric survives"
                              if not passed else "pending surviving metric"))
    path = Path(__file__).with_name("common_cp_ledger.json")
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("PASS" if passed else "REJECT", "common CP bridge")
    print("saved", path)


if __name__ == "__main__":
    main()
