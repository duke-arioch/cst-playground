"""Nonstationary S3/J-invariant D=1 and D=2 kernel test on Z3xZ3.

Unlike the rejected Fourier kernel, the local Gram matrix k(q,q') depends on
both absolute charges.  It ranges over the full real symmetric commutant of the
S3 character stabilizer together with charge inversion:

    k = exp(sum_a theta_a B_a),

so positivity is exact.  The D=2 extension is a commuting two-state auxiliary
memory which distinguishes the neutral feature from the eight charged features.
All vertex permutations and causet automorphisms are projected exactly.

Fit: stages 1->2->3 only.  Prediction: untouched stage 3->4 recursion.
"""

import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

import local_kernel_group_scan as base
import z3x3_bond2_kernel as stationary


GROUP = stationary.GROUP
ELEMENTS = stationary.ELEMENTS
INDEX = stationary.INDEX


def internal_actions():
    actions = set()
    for a in (1, 2):
        for b in range(3):
            permutation = tuple(
                INDEX[((a * x + b * y) % 3, y)] for x, y in ELEMENTS)
            actions.add(permutation)
            actions.add(tuple(GROUP.neg[i] for i in permutation))
    return tuple(sorted(actions))


ACTIONS = internal_actions()


def invariant_symmetric_basis():
    unseen = {(i, j) for i in range(9) for j in range(i, 9)}
    basis = []
    orbits = []
    while unseen:
        seed = next(iter(unseen))
        orbit = {tuple(sorted((action[seed[0]], action[seed[1]])))
                 for action in ACTIONS}
        unseen -= orbit
        matrix = np.zeros((9, 9))
        for i, j in orbit:
            matrix[i, j] = 1
            matrix[j, i] = 1
        matrix /= np.linalg.norm(matrix)
        basis.append(matrix)
        orbits.append(sorted(orbit))
    return tuple(basis), tuple(orbits)


BASIS, PAIR_ORBITS = invariant_symmetric_basis()
NEUTRAL_SCORE = np.array([1.0] + [-1 / 8] * 8)


def local_gram(theta):
    generator = sum(value * matrix for value, matrix in zip(theta, BASIS))
    gram = expm(generator)
    gram *= 9 / np.trace(gram)
    return 0.5 * (gram + gram.T)


def memory_components(gram, tau, strength):
    if tau == 0 or strength == 0:
        return ((1.0, gram),)
    values, vectors = np.linalg.eigh(gram)
    root = (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.T
    plus = root @ np.diag(np.exp(2 * strength * NEUTRAL_SCORE)) @ root.T
    minus = root @ np.diag(np.exp(-2 * strength * NEUTRAL_SCORE)) @ root.T
    # This is the squared feature norm of a two-state diagonal auxiliary bond:
    # cosh^2(strength*sum score) = (1 + cosh(2*...))/2.
    return ((1 - 0.5 * tau, gram), (0.25 * tau, plus), (0.25 * tau, minus))


def pair_product_kernel(left, right, components):
    left = np.asarray(left, dtype=int)
    right = np.asarray(right, dtype=int)
    n = left.shape[1]
    kernel = np.zeros((len(left), len(right)))
    for coefficient, local in components:
        factor = np.ones((len(left), len(right)))
        for i in range(n):
            factor *= local[left[:, None, i], right[None, :, i]]
        kernel += coefficient * factor
    return kernel


def mask_blocks(states):
    blocks = {}
    for i, (mask, _) in enumerate(states):
        blocks.setdefault(mask, []).append(i)
    return blocks


def block_kernel(states, indices, components):
    n = len(states[0][1])
    mask = states[indices[0]][0]
    _, _, automorphisms = base.canon_poset(mask, n)
    charges = np.asarray([states[i][1] for i in indices], dtype=int)
    kernel = np.zeros((len(indices), len(indices)))
    for automorphism in automorphisms:
        inverse = np.argsort(np.asarray(automorphism))
        kernel += pair_product_kernel(charges, charges[:, inverse], components)
    kernel /= len(automorphisms)
    return 0.5 * (kernel + kernel.T)


def geometry_block_kernel(states, components):
    kernel = np.zeros((len(states), len(states)))
    for indices in mask_blocks(states).values():
        kernel[np.ix_(indices, indices)] = block_kernel(states, indices, components)
    return kernel


def charge_only_kernel_from_charges(charges, components):
    charges = np.asarray(charges, dtype=int)
    n = charges.shape[1]
    kernel = np.zeros((len(charges), len(charges)))
    for permutation in itertools.permutations(range(n)):
        kernel += pair_product_kernel(charges, charges[:, permutation], components)
    kernel /= math.factorial(n)
    return 0.5 * (kernel + kernel.T)


def stage_kernel(states, components, geometry_mix):
    block = geometry_block_kernel(states, components)
    charge = charge_only_kernel_from_charges([state[1] for state in states],
                                              components)
    return (1 - geometry_mix) * block + geometry_mix * charge


def stage4_pullback(states4, transfer, components, geometry_mix,
                    diagnostics=False):
    block_result = np.zeros((transfer.shape[1], transfer.shape[1]), complex)
    minimum, maximum, rank = float("inf"), 0.0, 0
    dimensions = []
    for indices in mask_blocks(states4).values():
        kernel = block_kernel(states4, indices, components)
        part = transfer[indices, :]
        block_result += part.conj().T @ kernel @ part
        if diagnostics:
            values = np.linalg.eigvalsh(kernel)
            tolerance = max(1e-10 * values[-1], 1e-12)
            minimum = min(minimum, float(values[0]))
            maximum = max(maximum, float(values[-1]))
            rank += int(np.sum(values > tolerance))
            dimensions.append(len(indices))

    fibres = {}
    for i, (_, charges) in enumerate(states4):
        fibres.setdefault(tuple(sorted(charges)), []).append(i)
    representatives = list(fibres)
    aggregate = np.zeros((len(representatives), transfer.shape[1]), complex)
    counts = np.empty(len(representatives))
    for row, representative in enumerate(representatives):
        indices = fibres[representative]
        aggregate[row] = np.sum(transfer[indices, :], axis=0)
        counts[row] = len(indices)
    charge = charge_only_kernel_from_charges(representatives, components)
    charge_result = aggregate.conj().T @ charge @ aggregate
    result = (1 - geometry_mix) * block_result + geometry_mix * charge_result

    weighted = np.sqrt(counts)[:, None] * charge * np.sqrt(counts)[None, :]
    charge_maximum = float(np.linalg.eigvalsh(weighted)[-1])
    minimum_bound = (1 - geometry_mix) * minimum
    maximum_bound = ((1 - geometry_mix) * maximum +
                     geometry_mix * charge_maximum)
    condition = maximum_bound / minimum_bound if minimum_bound > 0 else float("inf")
    diagnostics_out = dict(
        min_eigenvalue_lower_bound=minimum_bound,
        max_eigenvalue_upper_bound=maximum_bound,
        block_min_eigenvalue=minimum, block_max_eigenvalue=maximum,
        rank=rank, condition_upper_bound=condition,
        charge_multiset_count=len(representatives),
        block_dimensions=sorted(dimensions, reverse=True))
    return result, diagnostics_out


def kernel_diagnostics(kernel):
    values = np.linalg.eigvalsh(kernel)
    tolerance = max(1e-10 * values[-1], 1e-12)
    positive = values[values > tolerance]
    return dict(min_eigenvalue=float(values[0]), rank=len(positive),
                condition=float(positive[-1] / positive[0]))


def unpack(parameters, memory):
    count = len(BASIS)
    theta = np.asarray(parameters[:count])
    geometry_mix = 0.98 / (1 + np.exp(-parameters[count]))
    if memory:
        tau = 0.98 / (1 + np.exp(-parameters[count + 1]))
        strength = 1.5 * np.tanh(parameters[count + 2])
    else:
        tau, strength = 0.0, 0.0
    gram = local_gram(theta)
    components = memory_components(gram, tau, strength)
    return theta, geometry_mix, tau, strength, gram, components


def fit(states, transfers, memory=False, starts=5, seed_from=None):
    count = len(BASIS)
    dimension = count + (3 if memory else 1)

    def evaluate(parameters, details=False):
        theta, geometry_mix, tau, strength, gram, components = unpack(parameters,
                                                                      memory)
        kernels = {n: stage_kernel(states[n], components, geometry_mix)
                   for n in (1, 2, 3)}
        recursions = [base.recursion_residual(kernels[n], kernels[n + 1],
                                              transfers[n])
                      for n in (1, 2)]
        diagnostics = [kernel_diagnostics(kernels[n]) for n in (1, 2, 3)]
        condition_penalty = sum(max(0.0, math.log10(d["condition"]) - 8) ** 2
                                for d in diagnostics) * 1e-4
        regularization = 1e-8 * float(theta @ theta)
        loss = sum(item[0] ** 2 for item in recursions)
        loss += condition_penalty + regularization
        if details:
            symmetry = max(np.max(abs(gram[np.ix_(action, action)] - gram))
                           for action in ACTIONS)
            return dict(loss=float(loss), theta=theta, geometry_mix=geometry_mix,
                        tau=tau, strength=strength, gram=gram,
                        components=components, kernels=kernels,
                        train_recursions=recursions,
                        train_diagnostics=diagnostics,
                        local_symmetry_residual=float(symmetry))
        return loss

    rng = np.random.default_rng(260700096 + (4000 if memory else 3000))
    runs = []
    for start in range(starts):
        if seed_from is not None:
            initial = np.zeros(dimension)
            initial[:count + 1] = seed_from[:count + 1]
            initial[:count + 1] += 0.05 * rng.normal(size=count + 1)
            initial[count + 1] = -0.5 + 0.4 * rng.normal()
            initial[count + 2] = 0.3 + 0.3 * rng.normal()
        else:
            initial = 0.25 * rng.normal(size=dimension)
            initial[count] = -1 + 0.5 * rng.normal()
        bounds = [(-3, 3)] * count + [(-6, 6)] * (dimension - count)
        result = minimize(evaluate, initial, method="L-BFGS-B", bounds=bounds,
                          options={"maxiter": 350, "ftol": 1e-13,
                                   "gtol": 1e-9, "maxls": 30})
        detail = evaluate(result.x, True)
        runs.append((detail, result.x, bool(result.success)))
    runs.sort(key=lambda item: item[0]["loss"])
    return runs


def j_permutation(states):
    index = {state: i for i, state in enumerate(states)}
    result = []
    for mask, charges in states:
        n = len(charges)
        _, _, automorphisms = base.canon_poset(mask, n)
        negative = tuple(int(GROUP.neg[q]) for q in charges)
        canonical = base.canonical_charge(negative, tuple(range(n)),
                                           automorphisms, GROUP.order)
        result.append(index[(mask, canonical)])
    return np.asarray(result)


def result_record(label, runs, states, transfers):
    detail, parameters, success = runs[0]
    pullback4, diagnostics4 = stage4_pullback(
        states[4], transfers[3], detail["components"], detail["geometry_mix"], True)
    stage4_residual, lambda4 = base.recursion_residual(
        detail["kernels"][3], pullback4, np.eye(len(detail["kernels"][3])))
    # base.recursion_residual expects T^H K T; with T=I this compares directly.
    permutation = j_permutation(states[3])
    j = np.eye(len(permutation))[permutation]
    j_residual = float(np.max(abs(detail["kernels"][3].conj() -
                                  j @ detail["kernels"][3] @ j.T)))
    full_rank = all(diagnostic["rank"] == len(states[n])
                    for n, diagnostic in zip((1, 2, 3),
                                             detail["train_diagnostics"]))
    full_rank = full_rank and diagnostics4["rank"] == len(states[4])
    return dict(
        model=label, parameter_count=len(parameters), parameters=parameters.tolist(),
        invariant_basis_dimension=len(BASIS),
        geometry_mix=detail["geometry_mix"], tau=detail["tau"],
        bond_strength=detail["strength"],
        local_gram=detail["gram"].tolist(),
        local_symmetry_residual=detail["local_symmetry_residual"],
        train_residuals=[item[0] for item in detail["train_recursions"]],
        train_lambdas=[item[1] for item in detail["train_recursions"]],
        train_diagnostics=detail["train_diagnostics"],
        stage4_residual=stage4_residual, stage4_lambda=lambda4,
        stage4_diagnostics=diagnostics4, full_rank=full_rank,
        j_residual_stage3=j_residual, optimizer_success=success,
        restart_losses=[run[0]["loss"] for run in runs])


def main():
    print("Invariant symmetric local-kernel dimension:", len(BASIS))
    assert len(ACTIONS) == 12
    states, transfers, events = base.build_growth(GROUP, 4)
    dimensions = [len(states[n]) for n in range(1, 5)]
    print("Exact growth sectors:", dimensions)

    print("Fitting nonstationary D=1 control on stages 1->2->3...")
    product_runs = fit(states, transfers, memory=False, starts=6)
    product = result_record("nonstationary_D1", product_runs, states, transfers)
    print("  train %s -> stage4 %.6f; geometry mix %.6f" %
          (product["train_residuals"], product["stage4_residual"],
           product["geometry_mix"]))

    print("Fitting nonstationary D=2 memory on stages 1->2->3...")
    memory_runs = fit(states, transfers, memory=True, starts=7,
                      seed_from=np.asarray(product["parameters"]))
    memory = result_record("nonstationary_D2", memory_runs, states, transfers)
    print("  train %s -> stage4 %.6f" %
          (memory["train_residuals"], memory["stage4_residual"]))
    print("  geometry mix %.6f, tau %.6f, strength %.6f" %
          (memory["geometry_mix"], memory["tau"], memory["bond_strength"]))
    print("  rank4 %d/%d, J %.2e, local symmetry %.2e" %
          (memory["stage4_diagnostics"]["rank"], dimensions[3],
           memory["j_residual_stage3"], memory["local_symmetry_residual"]))

    output = dict(
        group="Z3 x Z3", dimensions=dimensions,
        event_counts=[events[n] for n in range(1, 4)],
        invariant_group_order=len(ACTIONS),
        invariant_symmetric_basis_dimension=len(BASIS),
        fit_stages=[1, 2, 3], held_out_stage=4,
        acceptance=dict(max_stage4_residual=0.05, require_full_rank=True,
                        require_j_residual_below=1e-10,
                        require_improvement_over_D1=True),
        product_ablation=product, bond2=memory)
    output["product_pass"] = bool(product["stage4_residual"] < 0.05 and
                                    product["full_rank"] and
                                    product["j_residual_stage3"] < 1e-10)
    output["bond2_pass"] = bool(memory["stage4_residual"] < 0.05 and
                                  memory["full_rank"] and
                                  memory["j_residual_stage3"] < 1e-10 and
                                  memory["stage4_residual"] <
                                  product["stage4_residual"] - 1e-4)
    path = Path(__file__).with_name("z3x3_nonstationary_bond2.json")
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("D1", "PASS" if output["product_pass"] else "REJECT",
          "; D2", "PASS" if output["bond2_pass"] else "REJECT")
    print("saved", path)


if __name__ == "__main__":
    main()
