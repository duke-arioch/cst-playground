"""Predictive bond-dimension-2 boundary-kernel test for Z3 x Z3 growth.

The kernel is an explicit Gram kernel.  In Fourier space its ordered-charge
spectrum is

  prod_i w[k_i] * ((1-tau) + tau*|tr(M[k_1]...M[k_n])|^2/4),

where M[k] is a two-dimensional S3-equivariant auxiliary matrix.  The three
positive Fourier masses are tied on exact character-stabilizer orbits.  Causet
geometry has an exact-block feature plus a geometry-blind PSD channel, and all
vertex permutations and automorphisms are projected out.

Only stages 1->2->3 are fitted.  Stage 3->4 is evaluated once, without refit.
The tau=0 product ablation is fitted separately.
"""

import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

import local_kernel_group_scan as base


OMEGA = np.exp(2j * np.pi / 3)
ELEMENTS = tuple(itertools.product(range(3), repeat=2))
INDEX = {g: i for i, g in enumerate(ELEMENTS)}


def z3x3_group():
    order = 9
    add = np.empty((order, order), dtype=int)
    for i, (x, y) in enumerate(ELEMENTS):
        for j, (u, v) in enumerate(ELEMENTS):
            add[i, j] = INDEX[((x + u) % 3, (y + v) % 3)]
    neg = np.array([INDEX[((-x) % 3, (-y) % 3)] for x, y in ELEMENTS])
    char = np.empty((order, order), complex)
    for k, (kx, ky) in enumerate(ELEMENTS):
        for g, (x, y) in enumerate(ELEMENTS):
            char[k, g] = OMEGA ** ((kx * x + ky * y) % 3)
    distance = np.array([0] + [1] * 8)
    phase = np.array([OMEGA ** y for x, y in ELEMENTS])
    # Orbits under the exact stabilizer of chi(x,y)=omega^y, with inversion.
    orbits = ((0,), (1, 2), (3, 4, 5, 6, 7, 8))
    return base.FiniteAbelianGroup("Z3xZ3", order, add, neg, char, distance,
                                   orbits, phase)


GROUP = z3x3_group()


def reflection(j):
    angle = math.pi * j / 3
    u = np.array([math.cos(angle), math.sin(angle)])
    return 2 * np.outer(u, u) - np.eye(2)


REFLECTIONS = tuple(reflection(j) for j in range(3))


def auxiliary_matrices(a):
    """Equivariant matrices; nonzero kx is the six-point S3 orbit."""
    matrices = []
    for kx, ky in ELEMENTS:
        if kx == 0:
            matrices.append(np.eye(2))
        else:
            ratio = (ky * (1 if kx == 1 else 2)) % 3
            matrices.append(np.eye(2) + a * REFLECTIONS[ratio])
    return matrices


def softmax(values):
    values = np.asarray(values)
    exp = np.exp(values - values.max())
    return exp / exp.sum()


def unpack(parameters, product=False):
    masses = softmax(parameters[:3])
    weights = np.empty(9)
    for mass, orbit in zip(masses, GROUP.aut_orbits):
        weights[list(orbit)] = mass / len(orbit)
    geometry_mix = 0.98 / (1 + np.exp(-parameters[3]))
    if product:
        tau, a = 0.0, 0.0
    else:
        tau = 0.98 / (1 + np.exp(-parameters[4]))
        a = 0.95 * np.tanh(parameters[5])
    return masses, weights, float(geometry_mix), float(tau), float(a)


def correlated_spectrum(n, weights, tau, a):
    matrices = auxiliary_matrices(a)
    shape = (9,) * n
    spectrum = np.empty(shape, dtype=float)
    for ks in itertools.product(range(9), repeat=n):
        product = np.eye(2)
        weight = 1.0
        for k in ks:
            product = product @ matrices[k]
            weight *= weights[k]
        memory = abs(np.trace(product)) ** 2 / 4
        spectrum[ks] = weight * ((1 - tau) + tau * memory)
    symmetric = np.zeros_like(spectrum)
    for permutation in itertools.permutations(range(n)):
        symmetric += np.transpose(spectrum, axes=permutation)
    return symmetric / math.factorial(n)


def charge_table(n, weights, tau, a):
    """Inverse group Fourier transform, indexed by flattened charge differences."""
    spectrum = correlated_spectrum(n, weights, tau, a)
    # Reshape every group-frequency k=(kx,ky) into two Z3 axes, transform,
    # then restore one flattened group-element axis per vertex.
    split = spectrum.reshape((3, 3) * n)
    table = np.fft.ifftn(split) * split.size
    table = table.reshape((9,) * n)
    return np.real_if_close(table, tol=1000)


def mask_blocks(states):
    blocks = {}
    for i, (mask, _) in enumerate(states):
        blocks.setdefault(mask, []).append(i)
    return blocks


def block_kernel(states, indices, group, table):
    n = len(states[0][1])
    mask = states[indices[0]][0]
    _, _, automorphisms = base.canon_poset(mask, n)
    charges = np.asarray([states[i][1] for i in indices], dtype=int)
    kernel = np.zeros((len(indices), len(indices)), complex)
    for automorphism in automorphisms:
        inverse = np.argsort(np.asarray(automorphism))
        right = charges[:, inverse]
        difference = group.sub(charges[:, None, :], right[None, :, :])
        lookup = tuple(difference[:, :, i] for i in range(n))
        kernel += table[lookup]
    kernel /= len(automorphisms)
    return 0.5 * (kernel + kernel.conj().T)


def geometry_block_kernel(states, group, table):
    kernel = np.zeros((len(states), len(states)), complex)
    for indices in mask_blocks(states).values():
        ix = np.ix_(indices, indices)
        kernel[ix] = block_kernel(states, indices, group, table)
    return kernel


def charge_only_kernel_from_charges(charges, group, table):
    charges = np.asarray(charges, dtype=int)
    n = charges.shape[1]
    kernel = np.zeros((len(charges), len(charges)), complex)
    for permutation in itertools.permutations(range(n)):
        right = charges[:, permutation]
        difference = group.sub(charges[:, None, :], right[None, :, :])
        lookup = tuple(difference[:, :, i] for i in range(n))
        kernel += table[lookup]
    kernel /= math.factorial(n)
    return 0.5 * (kernel + kernel.conj().T)


def charge_only_kernel(states, group, table):
    return charge_only_kernel_from_charges([state[1] for state in states],
                                           group, table)


def stage_kernel(states, group, table, geometry_mix):
    block = geometry_block_kernel(states, group, table)
    charge = charge_only_kernel(states, group, table)
    return (1 - geometry_mix) * block + geometry_mix * charge


def stage4_pullback(states4, transfer, group, table, geometry_mix,
                    diagnostics=False):
    """Compute T^H K4 T blockwise without materializing the large K4."""
    block_result = np.zeros((transfer.shape[1], transfer.shape[1]), complex)
    minimum, maximum, rank = float("inf"), 0.0, 0
    dimensions = []
    for indices in mask_blocks(states4).values():
        kernel = block_kernel(states4, indices, group, table)
        part = transfer[indices, :]
        block_result += part.conj().T @ kernel @ part
        if diagnostics:
            values = np.linalg.eigvalsh(kernel)
            scale = max(values[-1], 1e-30)
            tol = max(1e-10 * scale, 1e-12)
            minimum = min(minimum, float(values[0]))
            maximum = max(maximum, float(values[-1]))
            rank += int(np.sum(values > tol))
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
    charge_kernel = charge_only_kernel_from_charges(representatives, group, table)
    charge_result = aggregate.conj().T @ charge_kernel @ aggregate
    result = (1 - geometry_mix) * block_result + geometry_mix * charge_result

    weighted_charge = (np.sqrt(counts)[:, None] * charge_kernel *
                       np.sqrt(counts)[None, :])
    charge_maximum = float(np.linalg.eigvalsh(weighted_charge)[-1])
    minimum_bound = (1 - geometry_mix) * minimum
    maximum_bound = ((1 - geometry_mix) * maximum +
                     geometry_mix * charge_maximum)
    condition = maximum_bound / minimum_bound if minimum_bound > 0 else float("inf")
    return result, dict(min_eigenvalue_lower_bound=minimum_bound,
                        max_eigenvalue_upper_bound=maximum_bound,
                        block_min_eigenvalue=minimum,
                        block_max_eigenvalue=maximum,
                        rank=rank, condition_upper_bound=condition,
                        charge_multiset_count=len(representatives),
                        block_dimensions=sorted(dimensions, reverse=True))


def normalized_residual(left, right):
    denominator = np.vdot(left, left).real
    scale = np.vdot(left, right).real / denominator
    residual = np.linalg.norm(right - scale * left) / max(np.linalg.norm(right), 1e-30)
    return float(residual), float(scale)


def kernel_diagnostics(kernel):
    values = np.linalg.eigvalsh(kernel)
    tol = max(1e-10 * values[-1], 1e-12)
    positive = values[values > tol]
    return dict(min_eigenvalue=float(values[0]), rank=len(positive),
                condition=float(positive[-1] / positive[0]))


def j_permutation(states, group):
    index = {state: i for i, state in enumerate(states)}
    result = []
    for mask, charges in states:
        n = len(charges)
        _, _, automorphisms = base.canon_poset(mask, n)
        negative = tuple(int(group.neg[q]) for q in charges)
        canonical = base.canonical_charge(negative, tuple(range(n)),
                                           automorphisms, group.order)
        result.append(index[(mask, canonical)])
    return np.asarray(result)


def fit(states, transfers, product=False, starts=10):
    dimension = 4 if product else 6

    def evaluate(x, details=False):
        masses, weights, geometry_mix, tau, a = unpack(x, product)
        kernels = {}
        for n in (1, 2, 3):
            table = charge_table(n, weights, tau, a)
            kernels[n] = stage_kernel(states[n], GROUP, table, geometry_mix)
        recursions = [base.recursion_residual(kernels[n], kernels[n + 1],
                                              transfers[n])
                      for n in (1, 2)]
        diagnostics = [kernel_diagnostics(kernels[n]) for n in (1, 2, 3)]
        condition_penalty = sum(max(0.0, math.log10(d["condition"]) - 8) ** 2
                                for d in diagnostics) * 1e-4
        loss = sum(residual ** 2 for residual, _ in recursions) + condition_penalty
        if details:
            return dict(loss=float(loss), masses=masses, weights=weights,
                        geometry_mix=geometry_mix, tau=tau, a=a, kernels=kernels,
                        train_recursions=recursions,
                        train_diagnostics=diagnostics)
        return loss

    rng = np.random.default_rng(260700096 + (0 if product else 2000))
    runs = []
    for _ in range(starts):
        initial = 0.3 * rng.normal(size=dimension)
        if not product:
            initial[4] = -0.5 + 0.5 * rng.normal()
            initial[5] = 0.5 * rng.normal()
        result = minimize(evaluate, initial, method="L-BFGS-B",
                          bounds=[(-6, 6)] * dimension,
                          options={"maxiter": 500, "ftol": 1e-14,
                                   "gtol": 1e-10})
        detail = evaluate(result.x, True)
        runs.append((detail, result.x, bool(result.success)))
    runs.sort(key=lambda item: item[0]["loss"])
    return runs


def sewing_residual(group):
    return base.sewing_residual(group)


def serializable_result(label, runs, states, transfers):
    detail, parameters, success = runs[0]
    weights = detail["weights"]
    geometry_mix = detail["geometry_mix"]
    tau, a = detail["tau"], detail["a"]
    table4 = charge_table(4, weights, tau, a)
    pullback4, diag4 = stage4_pullback(states[4], transfers[3], GROUP, table4,
                                       geometry_mix,
                                       diagnostics=True)
    stage4_residual, lambda4 = normalized_residual(detail["kernels"][3], pullback4)
    p3 = j_permutation(states[3], GROUP)
    j3 = np.eye(len(p3))[p3]
    j_residual = float(np.max(np.abs(detail["kernels"][3].conj() -
                                         j3 @ detail["kernels"][3] @ j3.T)))
    full_rank = all(d["rank"] == len(states[n])
                    for n, d in zip((1, 2, 3), detail["train_diagnostics"]))
    full_rank = full_rank and diag4["rank"] == len(states[4])
    restart_losses = [run[0]["loss"] for run in runs]
    return dict(
        model=label, parameter_count=(4 if label == "product_D1" else 6),
        parameters=parameters.tolist(), orbit_masses=detail["masses"].tolist(),
        geometry_mix=geometry_mix, tau=tau, bond_strength=a,
        train_residuals=[x[0] for x in detail["train_recursions"]],
        train_lambdas=[x[1] for x in detail["train_recursions"]],
        stage4_residual=stage4_residual, stage4_lambda=lambda4,
        train_diagnostics=detail["train_diagnostics"],
        stage4_diagnostics=diag4, full_rank=full_rank,
        j_residual_stage3=j_residual,
        optimizer_success=success, restart_losses=restart_losses)


def main():
    print("Building exact Z3 x Z3 decorated growth through stage 4...")
    states, transfers, events = base.build_growth(GROUP, 4)
    dimensions = [len(states[n]) for n in range(1, 5)]
    ranks = [int(np.linalg.matrix_rank(transfers[n])) for n in range(1, 4)]
    sewing, sewn_beta = sewing_residual(GROUP)
    print("  sectors:", dimensions)
    print("  transfer ranks:", ranks, "events:", [events[n] for n in range(1, 4)])
    print("  sewing residual %.3e" % sewing)

    print("Fitting D=1 product ablation on stages 1->2->3...")
    product_runs = fit(states, transfers, product=True, starts=8)
    product = serializable_result("product_D1", product_runs, states, transfers)
    print("  train %s -> stage4 %.6f, rank4 %d/%d" %
          (product["train_residuals"], product["stage4_residual"],
           product["stage4_diagnostics"]["rank"], dimensions[3]))

    print("Fitting D=2 correlated kernel on stages 1->2->3...")
    bond_runs = fit(states, transfers, product=False, starts=12)
    bond = serializable_result("correlated_D2", bond_runs, states, transfers)
    print("  train %s -> stage4 %.6f, rank4 %d/%d" %
          (bond["train_residuals"], bond["stage4_residual"],
           bond["stage4_diagnostics"]["rank"], dimensions[3]))
    print("  geometry mix %.6f, tau %.6f, bond strength %.6f, J residual %.2e" %
          (bond["geometry_mix"], bond["tau"], bond["bond_strength"],
           bond["j_residual_stage3"]))

    output = dict(
        group="Z3 x Z3", dimensions=dimensions, transfer_ranks=ranks,
        event_counts=[events[n] for n in range(1, 4)],
        sewing_residual=sewing, sewn_beta=sewn_beta,
        fit_stages=[1, 2, 3], held_out_stage=4,
        acceptance=dict(max_stage4_residual=0.05, require_full_rank=True,
                        require_j_residual_below=1e-10),
        product_ablation=product, bond2=bond)
    output["bond2_pass"] = bool(bond["stage4_residual"] < 0.05 and
                                  bond["full_rank"] and
                                  bond["j_residual_stage3"] < 1e-10)
    path = Path(__file__).with_name("z3x3_bond2_kernel.json")
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("PASS" if output["bond2_pass"] else "REJECT", "bond-D2 kernel")
    print("saved", path)


if __name__ == "__main__":
    main()
