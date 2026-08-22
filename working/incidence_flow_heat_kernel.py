"""Incidence-flow heat-kernel test on reachable decorated CST sectors.

The within-geometry state graph contains exactly the legal same-sign Hasse-edge
translations.  Its normalized graph heat kernel is positive definite and is
read as Phi(I) for a single-Kraus CP map.  h_sigma controls positive edge
rates.  A bounded rank-one term is the explicit cross-geometry completion.

Fit: recursion through stage 3 plus stage-2 coherence anatomy.
Holdout: stage-4 recursion plus stage-3 coherence anatomy.
"""

import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.sparse.csgraph import connected_components

import conserved_flow_closure as closure
import factorized_d4_carrier as d4
import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth


GROUP = joint.GROUP
MAX_MIX = 0.98
MAX_CROSS = 0.2
MAX_TAU = 8.0


def mask_blocks(states):
    blocks = {}
    for index, (mask, _) in enumerate(states):
        blocks.setdefault(mask, []).append(index)
    return blocks


def prepare_block(states, mask, indices_list):
    """Cache one adjacency basis per local future-endpoint shape."""
    indices = np.asarray(indices_list, dtype=int)
    local_states = [states[index] for index in indices]
    lookup = {charges: row for row, (_, charges) in enumerate(local_states)}
    n = len(local_states[0][1])
    shapes = joint.vertex_shapes(mask, n)
    basis = np.zeros((len(joint.SHAPES), len(indices), len(indices)))
    for row, (_, charges) in enumerate(local_states):
        for edge in closure.hasse_edges(mask, n):
            sigma = shapes[edge[1]]
            for element in range(1, GROUP.order):
                target = closure.flow_target(mask, charges, edge, element,
                                             "incidence")
                basis[sigma, row, lookup[target]] += 1.0
    basis = 0.5 * (basis + basis.transpose(0, 2, 1))
    adjacency = np.sum(basis, axis=0)
    components = connected_components(adjacency, directed=False,
                                      return_labels=False)
    return dict(mask=mask, indices=indices, basis=basis,
                dimension=len(indices), components=int(components),
                hasse_edges=len(closure.hasse_edges(mask, n)))


def prepare_stage(states):
    return [prepare_block(states, mask, indices)
            for mask, indices in mask_blocks(states).items()]


def heat_block(prepared, tau, ap, ag):
    if tau < 1e-12:
        return np.eye(prepared["dimension"]), 1.0
    rates = []
    for parent_count, grandparent in joint.SHAPES:
        rates.append(math.exp(ap * parent_count / 2 + ag * grandparent))
    adjacency = np.tensordot(np.asarray(rates), prepared["basis"], axes=1)
    degree = np.sum(adjacency, axis=1)
    inverse_root = np.zeros_like(degree)
    inverse_root[degree > 1e-14] = 1 / np.sqrt(degree[degree > 1e-14])
    normalized = inverse_root[:, None] * adjacency * inverse_root[None, :]
    laplacian = np.eye(len(degree)) - normalized
    # Isolated vertices should be stationary, rather than decay by exp(-tau).
    isolated = degree <= 1e-14
    laplacian[isolated, isolated] = 0.0
    values, vectors = np.linalg.eigh(0.5 * (laplacian + laplacian.T))
    exponentials = np.exp(-tau * np.maximum(values, 0.0))
    heat = (vectors * exponentials) @ vectors.T
    scale = float(np.trace(heat) / len(heat))
    heat /= max(scale, 1e-30)
    return 0.5 * (heat + heat.T), float(np.max(exponentials) / scale)


def stage_kernel(states, plan, mix, cross, tau, ap, ag):
    block_kernel = np.zeros((len(states), len(states)))
    block_maximum = 0.0
    for prepared in plan:
        block, maximum = heat_block(prepared, tau, ap, ag)
        indices = prepared["indices"]
        block_kernel[np.ix_(indices, indices)] = block
        block_maximum = max(block_maximum, maximum)
    cross_kernel = np.ones((len(states), len(states)))
    feature = (1 - cross) * block_kernel + cross * cross_kernel
    kernel = (1 - mix) * np.eye(len(states)) + mix * feature
    return kernel, block_maximum


def unpack(parameters, flowing):
    mix = MAX_MIX / (1 + np.exp(-parameters[0]))
    cross = MAX_CROSS / (1 + np.exp(-parameters[1]))
    if flowing:
        tau = MAX_TAU / (1 + np.exp(-parameters[2]))
        ap, ag = parameters[3:5]
    else:
        tau = ap = ag = 0.0
    return float(mix), float(cross), float(tau), float(ap), float(ag)


def diagnostics(kernel):
    values = np.linalg.eigvalsh(kernel)
    tolerance = max(1e-10 * values[-1], 1e-12)
    positive = values[values > tolerance]
    return dict(min_eigenvalue=float(values[0]), rank=len(positive),
                condition=float(positive[-1] / positive[0]))


def fit(states, transfers, plans, flowing, starts, accumulated=False):
    exact_anatomy2 = d4.coherence_profile(
        transfers[2].conj().T @ transfers[2], states[2])

    def evaluate(parameters, details=False):
        mix, cross, tau, ap, ag = unpack(parameters, flowing)
        kernels = {}
        health = []
        for n in (1, 2, 3):
            effective_tau = tau * (n - 1 if accumulated else 1)
            kernels[n], _ = stage_kernel(states[n], plans[n], mix, cross,
                                         effective_tau, ap, ag)
            health.append(diagnostics(kernels[n]))
        recursions = [growth.recursion_residual(kernels[n], kernels[n + 1],
                                                transfers[n])
                      for n in (1, 2)]
        anatomy2 = d4.coherence_profile(kernels[2], states[2])
        same_key = "same_geometry_offdiagonal_fraction"
        cross_key = "cross_geometry_fraction"
        anatomy_penalty = 0.01 * (
            ((anatomy2[same_key] - exact_anatomy2[same_key]) /
             max(exact_anatomy2[same_key], 1e-3)) ** 2 +
            ((anatomy2[cross_key] - exact_anatomy2[cross_key]) /
             max(exact_anatomy2[cross_key], 1e-3)) ** 2)
        condition_penalty = 1e-4 * sum(
            max(0.0, math.log10(row["condition"]) - 7) ** 2
            for row in health)
        loss = sum(row[0] ** 2 for row in recursions)
        loss += anatomy_penalty + condition_penalty
        if flowing:
            loss += 1e-8 * (ap ** 2 + ag ** 2)
        if details:
            return dict(loss=float(loss), mix=mix, cross=cross, tau=tau,
                        ap=ap, ag=ag, kernels=kernels, health=health,
                        recursions=recursions, anatomy2=anatomy2,
                        exact_anatomy2=exact_anatomy2)
        return loss

    rng = np.random.default_rng(260700096 + (10300 if flowing else 10200))
    runs = []
    dimension = 5 if flowing else 2
    for start in range(starts):
        initial = np.zeros(dimension)
        initial[0] = 1.5 + 0.3 * rng.normal()
        initial[1] = -3.0 + 0.3 * rng.normal()
        if flowing:
            initial[2] = (-2.0 + 1.5 * start / max(starts - 1, 1) +
                          0.2 * rng.normal())
            initial[3:] = 0.2 * rng.normal(size=2)
            bounds = [(-6, 6), (-10, 0), (-8, 4), (-4, 4), (-4, 4)]
        else:
            bounds = [(-6, 6), (-10, 0)]
        result = minimize(evaluate, initial, method="L-BFGS-B", bounds=bounds,
                          options={"maxiter": 180, "ftol": 1e-12,
                                   "gtol": 2e-8, "maxls": 25})
        runs.append((evaluate(result.x, True), result.x, bool(result.success)))
    runs.sort(key=lambda row: row[0]["loss"])
    return runs


def stage4_pullback(states4, transfer, plan, mix, cross, tau, ap, ag):
    block_pullback = np.zeros((transfer.shape[1], transfer.shape[1]), complex)
    block_maximum = 0.0
    dimensions = []
    for prepared in plan:
        heat, maximum = heat_block(prepared, tau, ap, ag)
        part = transfer[prepared["indices"], :]
        block_pullback += part.conj().T @ heat @ part
        block_maximum = max(block_maximum, maximum)
        dimensions.append(prepared["dimension"])
    projected_one = np.sum(transfer, axis=0)
    cross_pullback = np.outer(projected_one.conj(), projected_one)
    pullback = ((1 - mix) * (transfer.conj().T @ transfer) +
                mix * ((1 - cross) * block_pullback +
                       cross * cross_pullback))
    lower = 1 - mix
    maximum = lower + mix * ((1 - cross) * block_maximum +
                             cross * len(states4))
    return pullback, dict(
        rank=len(states4), min_eigenvalue_lower_bound=lower,
        max_eigenvalue_bound=maximum, condition_bound=maximum / lower,
        block_dimensions=sorted(dimensions, reverse=True))


def record(label, runs, states, transfers, plans, accumulated=False):
    detail, parameters, success = runs[0]
    pullback, health4 = stage4_pullback(
        states[4], transfers[3], plans[4], detail["mix"], detail["cross"],
        detail["tau"] * (3 if accumulated else 1),
        detail["ap"], detail["ag"])
    residual4, lambda4 = growth.recursion_residual(
        detail["kernels"][3], pullback, np.eye(len(states[3])))
    exact_holdout = d4.coherence_profile(
        transfers[3].conj().T @ transfers[3], states[3])
    candidate = d4.coherence_profile(detail["kernels"][3], states[3])
    same_key = "same_geometry_offdiagonal_fraction"
    nontrivial_key = "nontrivial_same_geometry_offdiagonal_fraction"
    cross_key = "cross_geometry_fraction"
    permutation = joint.common.j_permutation(states[3])
    j = np.eye(len(permutation))[permutation]
    j_residual = float(np.max(abs(detail["kernels"][3].conj() -
                                  j @ detail["kernels"][3] @ j.T)))
    return dict(
        model=label, parameters=parameters.tolist(), optimizer_success=success,
        restart_losses=[row[0]["loss"] for row in runs],
        feature_mix=detail["mix"], cross_geometry_mix=detail["cross"],
        heat_time=detail["tau"], past_rate=detail["ap"],
        grandparent_rate=detail["ag"],
        heat_time_rule=("t_n=(n-1) tau" if accumulated else "t_n=tau"),
        train_residuals=[row[0] for row in detail["recursions"]],
        train_lambdas=[row[1] for row in detail["recursions"]],
        train_diagnostics=detail["health"],
        training_anatomy=detail["anatomy2"],
        exact_training_anatomy=detail["exact_anatomy2"],
        stage4_residual=residual4, stage4_lambda=lambda4,
        stage4_diagnostics=health4, heldout_candidate_anatomy=candidate,
        heldout_exact_anatomy=exact_holdout,
        same_geometry_retention_ratio=(candidate[same_key] /
                                       max(exact_holdout[same_key], 1e-30)),
        nontrivial_same_geometry_retention_ratio=(
            candidate[nontrivial_key] /
            max(exact_holdout[nontrivial_key], 1e-30)),
        cross_geometry_ratio=(candidate[cross_key] /
                              max(exact_holdout[cross_key], 1e-30)),
        j_residual_stage3=j_residual)


def graph_diagnostics(plans):
    return {str(n): [dict(mask=row["mask"], dimension=row["dimension"],
                              components=row["components"],
                              hasse_edges=row["hasse_edges"])
                     for row in plans[n]]
            for n in (1, 2, 3, 4)}


def main():
    root = Path(__file__).parent
    kinematics = json.loads(
        (root / "incidence_flow_kinematics.json").read_text(encoding="utf-8"))
    if not kinematics["all_gates_pass"]:
        raise RuntimeError("incidence-flow kinematic gates did not pass")
    states, transfers, events = growth.build_growth(GROUP, 4)
    print("sectors:", [len(states[n]) for n in range(1, 5)])
    plans = {}
    for n in (1, 2, 3, 4):
        plans[n] = prepare_stage(states[n])
        print("stage %d graph: %d geometry blocks, max block %d" %
              (n, len(plans[n]), max(row["dimension"] for row in plans[n])))

    print("Fitting tau=0 control...")
    zero_runs = fit(states, transfers, plans, False, starts=3)
    zero = record("zero_flow_ablation", zero_runs, states, transfers, plans)
    print("  train %s -> stage4 %.6f; same retention %.3f" %
          (zero["train_residuals"], zero["stage4_residual"],
           zero["same_geometry_retention_ratio"]))

    print("Fitting incidence-flow heat kernel...")
    flow_runs = fit(states, transfers, plans, True, starts=5)
    flow = record("incidence_flow_heat", flow_runs, states, transfers, plans)
    print("  tau %.4f, train %s -> stage4 %.6f; same retention %.3f" %
          (flow["heat_time"], flow["train_residuals"], flow["stage4_residual"],
           flow["same_geometry_retention_ratio"]))

    print("Fitting accumulated-time incidence heat kernel...")
    accumulated_runs = fit(states, transfers, plans, True, starts=5,
                           accumulated=True)
    accumulated = record("accumulated_incidence_flow_heat", accumulated_runs,
                         states, transfers, plans, accumulated=True)
    print("  tau %.4f, train %s -> stage4 %.6f; same retention %.3f" %
          (accumulated["heat_time"], accumulated["train_residuals"],
           accumulated["stage4_residual"],
           accumulated["same_geometry_retention_ratio"]))

    clock = d4.clock_doublet_test(root)
    acceptance = dict(
        max_stage4_residual=0.05, min_same_geometry_retention=0.1,
        min_nontrivial_same_geometry_retention=0.1,
        cross_geometry_ratio_range=[0.1, 10.0], max_condition=1e8,
        max_j_residual=1e-10, max_physical_m2_residual=1e-10,
        min_stage4_improvement_over_zero_flow=0.01)
    passed = bool(
        flow["stage4_residual"] < acceptance["max_stage4_residual"] and
        flow["same_geometry_retention_ratio"] >=
        acceptance["min_same_geometry_retention"] and
        flow["nontrivial_same_geometry_retention_ratio"] >=
        acceptance["min_nontrivial_same_geometry_retention"] and
        acceptance["cross_geometry_ratio_range"][0] <=
        flow["cross_geometry_ratio"] <=
        acceptance["cross_geometry_ratio_range"][1] and
        flow["stage4_diagnostics"]["condition_bound"] <
        acceptance["max_condition"] and
        flow["j_residual_stage3"] < acceptance["max_j_residual"] and
        clock["same_clock_m2_residual"] <
        acceptance["max_physical_m2_residual"] and
        flow["stage4_residual"] < zero["stage4_residual"] -
        acceptance["min_stage4_improvement_over_zero_flow"])

    output = dict(
        experiment="incidence-flow graph heat kernel",
        interpretation=(
            "Within each exact causet geometry, legal edge-decoration changes "
            "generate a normalized graph Laplacian. exp(-tau L) is positive "
            "definite and equals Phi(I) for the single-Kraus CP map with "
            "Kraus operator sqrt(exp(-tau L))."),
        scope=(
            "This is the free incidence-propagation baseline. The verified "
            "overlap dependence of growth weights is not yet fed back as a "
            "charge-conditioned interaction."),
        dimensions=[len(states[n]) for n in range(1, 5)],
        event_counts=[events[n] for n in range(1, 4)],
        fit_information=["recursion stages 1-3", "stage-2 coherence anatomy"],
        sealed_holdouts=["stage-4 recursion", "stage-3 coherence anatomy"],
        kinematic_gate_source="incidence_flow_kinematics.json",
        graph_diagnostics=graph_diagnostics(plans),
        zero_flow=zero, incidence_flow=flow,
        accumulated_incidence_flow=accumulated, physical_clock=clock,
        acceptance=acceptance, incidence_heat_kernel_pass=passed,
        next_model=("none: accepted minimal carrier" if passed else
                    "charge-conditioned overlap-defect generator"))
    path = root / "incidence_flow_heat_kernel.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("PASS" if passed else "REJECT", "incidence-flow heat kernel")
    print("saved", path)


if __name__ == "__main__":
    main()
