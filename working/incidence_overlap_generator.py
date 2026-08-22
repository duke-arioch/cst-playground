"""Event-conditioned incidence-flow generator for decorated CST.

For a reachable decorated causet C and a legal incidence translation q -> q',
the generator sums only next-growth events whose maximal support overlaps the
shifted Hasse edge.  Four positive, relabeling-covariant prescriptions are kept
separate because amplitudes do not uniquely select classical hazards:

  count          raw number of overlapping events;
  affinity       sum |w(q,E)| |w(q',E)|;
  defect         sum |w(q,E)-w(q',E)|^2;
  mean_affinity  affinity divided by the event count for each local move.

The adjacency is symmetrized, so its combinatorial Laplacian is positive.  No
stage label enters the rule.  Stage-dependent acceleration can arise only from
the actual number and weights of overlapping future events.
"""

import functools
import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.sparse.csgraph import connected_components

import conserved_flow_closure as closure
import factorized_d4_carrier as d4
import incidence_flow_heat_kernel as previous
import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth


GROUP = joint.GROUP
MAX_MIX = 0.98
MAX_CROSS = 0.2
MODES = ("base", "count", "affinity", "defect", "mean_affinity")


@functools.lru_cache(maxsize=None)
def event_pair_sums(old_tuple, shifted_tuple):
    """Sum symmetric positive comparisons over all matched decorations."""
    maxima = tuple(range(len(old_tuple)))
    count = GROUP.order ** len(maxima)
    affinity = 0.0
    defect = 0.0
    for decorations in itertools.product(range(GROUP.order), repeat=len(maxima)):
        left = growth.event_weight(GROUP, old_tuple, maxima, decorations)
        right = growth.event_weight(GROUP, shifted_tuple, maxima, decorations)
        affinity += abs(left) * abs(right)
        defect += abs(left - right) ** 2
    return float(count), float(affinity), float(defect)


def mask_blocks(states):
    blocks = {}
    for index, (mask, _) in enumerate(states):
        blocks.setdefault(mask, []).append(index)
    return blocks


def prepare_block(states, mask, indices_list):
    indices = np.asarray(indices_list, dtype=int)
    local = [states[index] for index in indices]
    lookup = {charges: row for row, (_, charges) in enumerate(local)}
    n = len(local[0][1])
    edges = closure.hasse_edges(mask, n)
    ideals = growth.ideals_and_maxelts(mask, n)
    matrices = {name: np.zeros((len(indices), len(indices)))
                for name in MODES}
    overlap_event_total = 0
    for row, (_, charges) in enumerate(local):
        for edge in edges:
            for element in range(1, GROUP.order):
                shifted = list(charges)
                for vertex in edge:
                    shifted[vertex] = int(GROUP.add[shifted[vertex], element])
                target = closure.flow_target(mask, charges, edge, element,
                                             "incidence")
                column = lookup[target]
                matrices["base"][row, column] += 1.0
                count = affinity = defect = 0.0
                for _, maxima in ideals:
                    if set(edge).isdisjoint(maxima):
                        continue
                    old_tuple = tuple(charges[vertex] for vertex in maxima)
                    new_tuple = tuple(shifted[vertex] for vertex in maxima)
                    local_count, local_affinity, local_defect = event_pair_sums(
                        old_tuple, new_tuple)
                    count += local_count
                    affinity += local_affinity
                    defect += local_defect
                overlap_event_total += int(count)
                matrices["count"][row, column] += count
                matrices["affinity"][row, column] += affinity
                matrices["defect"][row, column] += defect
                matrices["mean_affinity"][row, column] += (
                    affinity / count if count else 0.0)
    for name in MODES:
        matrices[name] = 0.5 * (matrices[name] + matrices[name].T)
    components = connected_components(matrices["base"], directed=False,
                                      return_labels=False)
    symmetry_residual = max(float(np.max(abs(matrix - matrix.T)))
                            for matrix in matrices.values())
    return dict(mask=mask, indices=indices, matrices=matrices,
                dimension=len(indices), components=int(components),
                hasse_edges=len(edges), overlap_event_total=overlap_event_total,
                symmetry_residual=symmetry_residual)


def prepare_stage(states):
    return [prepare_block(states, mask, indices)
            for mask, indices in mask_blocks(states).items()]


def heat_block(prepared, mode, tau, coupling):
    adjacency = prepared["matrices"]["base"].copy()
    if mode != "base":
        adjacency += coupling * prepared["matrices"][mode]
    degree = np.sum(adjacency, axis=1)
    laplacian = np.diag(degree) - adjacency
    values, vectors = np.linalg.eigh(0.5 * (laplacian + laplacian.T))
    minimum = float(values[0])
    if minimum < -1e-8:
        raise AssertionError("combinatorial Laplacian is not positive")
    exponentials = np.exp(-tau * np.maximum(values, 0.0))
    heat = (vectors * exponentials) @ vectors.T
    return 0.5 * (heat + heat.T)


def stage_kernel(states, plan, mode, mix, cross, tau, coupling):
    block = np.zeros((len(states), len(states)))
    for prepared in plan:
        indices = prepared["indices"]
        block[np.ix_(indices, indices)] = heat_block(
            prepared, mode, tau, coupling)
    feature = (1 - cross) * block + cross * np.ones_like(block)
    return (1 - mix) * np.eye(len(states)) + mix * feature


def unpack(parameters, mode):
    mix = MAX_MIX / (1 + np.exp(-parameters[0]))
    cross = MAX_CROSS / (1 + np.exp(-parameters[1]))
    tau = math.exp(parameters[2])
    coupling = 0.0 if mode == "base" else math.exp(parameters[3])
    return float(mix), float(cross), float(tau), float(coupling)


def diagnostics(kernel):
    values = np.linalg.eigvalsh(kernel)
    tolerance = max(1e-10 * values[-1], 1e-12)
    positive = values[values > tolerance]
    return dict(min_eigenvalue=float(values[0]), rank=len(positive),
                condition=float(positive[-1] / positive[0]))


def fit(states, transfers, plans, mode, starts=4):
    exact_anatomy2 = d4.coherence_profile(
        transfers[2].conj().T @ transfers[2], states[2])

    def evaluate(parameters, details=False):
        mix, cross, tau, coupling = unpack(parameters, mode)
        kernels = {n: stage_kernel(states[n], plans[n], mode, mix, cross,
                                   tau, coupling)
                   for n in (1, 2, 3)}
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
        health = [diagnostics(kernels[n]) for n in (1, 2, 3)]
        condition_penalty = 1e-4 * sum(
            max(0.0, math.log10(row["condition"]) - 7) ** 2
            for row in health)
        loss = sum(row[0] ** 2 for row in recursions)
        loss += anatomy_penalty + condition_penalty
        if details:
            return dict(loss=float(loss), mix=mix, cross=cross, tau=tau,
                        coupling=coupling, kernels=kernels,
                        recursions=recursions, anatomy2=anatomy2,
                        exact_anatomy2=exact_anatomy2, health=health)
        return loss

    rng = np.random.default_rng(260700096 + 11000 + MODES.index(mode) * 100)
    runs = []
    dimension = 3 if mode == "base" else 4
    for start in range(starts):
        initial = np.zeros(dimension)
        initial[0] = 1.5 + 0.25 * rng.normal()
        initial[1] = -3.0 + 0.25 * rng.normal()
        initial[2] = -3.0 + 0.8 * start / max(starts - 1, 1)
        if mode != "base":
            initial[3] = -4.0 + 1.5 * start / max(starts - 1, 1)
            bounds = [(-6, 6), (-10, 0), (-12, 2), (-12, 6)]
        else:
            bounds = [(-6, 6), (-10, 0), (-12, 2)]
        result = minimize(evaluate, initial, method="L-BFGS-B", bounds=bounds,
                          options={"maxiter": 220, "ftol": 1e-12,
                                   "gtol": 2e-8, "maxls": 30})
        runs.append((evaluate(result.x, True), result.x, bool(result.success)))
    runs.sort(key=lambda row: row[0]["loss"])
    return runs


def stage4_pullback(states4, transfer, plan, mode, mix, cross, tau, coupling):
    block_pullback = np.zeros((transfer.shape[1], transfer.shape[1]), complex)
    dimensions = []
    for prepared in plan:
        heat = heat_block(prepared, mode, tau, coupling)
        part = transfer[prepared["indices"], :]
        block_pullback += part.conj().T @ heat @ part
        dimensions.append(prepared["dimension"])
    projected_one = np.sum(transfer, axis=0)
    cross_pullback = np.outer(projected_one.conj(), projected_one)
    pullback = ((1 - mix) * (transfer.conj().T @ transfer) +
                mix * ((1 - cross) * block_pullback +
                       cross * cross_pullback))
    lower = 1 - mix
    maximum = lower + mix * ((1 - cross) + cross * len(states4))
    return pullback, dict(
        rank=len(states4), min_eigenvalue_lower_bound=lower,
        max_eigenvalue_bound=maximum, condition_bound=maximum / lower,
        block_dimensions=sorted(dimensions, reverse=True))


def record(mode, runs, states, transfers, plans):
    detail, parameters, success = runs[0]
    pullback, health4 = stage4_pullback(
        states[4], transfers[3], plans[4], mode, detail["mix"],
        detail["cross"], detail["tau"], detail["coupling"])
    residual4, lambda4 = growth.recursion_residual(
        detail["kernels"][3], pullback, np.eye(len(states[3])))
    exact = d4.coherence_profile(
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
        model=mode, parameters=parameters.tolist(), optimizer_success=success,
        restart_losses=[row[0]["loss"] for row in runs],
        feature_mix=detail["mix"], cross_geometry_mix=detail["cross"],
        heat_time=detail["tau"], overlap_coupling=detail["coupling"],
        train_residuals=[row[0] for row in detail["recursions"]],
        train_lambdas=[row[1] for row in detail["recursions"]],
        train_diagnostics=detail["health"],
        training_anatomy=detail["anatomy2"],
        exact_training_anatomy=detail["exact_anatomy2"],
        stage4_residual=residual4, stage4_lambda=lambda4,
        stage4_diagnostics=health4,
        heldout_candidate_anatomy=candidate, heldout_exact_anatomy=exact,
        same_geometry_retention_ratio=(candidate[same_key] /
                                       max(exact[same_key], 1e-30)),
        nontrivial_same_geometry_retention_ratio=(
            candidate[nontrivial_key] / max(exact[nontrivial_key], 1e-30)),
        cross_geometry_ratio=(candidate[cross_key] /
                              max(exact[cross_key], 1e-30)),
        j_residual_stage3=j_residual)


def graph_diagnostics(plans):
    return {str(n): [dict(mask=row["mask"], dimension=row["dimension"],
                              components=row["components"],
                              hasse_edges=row["hasse_edges"],
                              overlap_event_total=row["overlap_event_total"],
                              symmetry_residual=row["symmetry_residual"])
                     for row in plans[n]]
            for n in (1, 2, 3, 4)}


def passes(result, clock, acceptance, base):
    return bool(
        result["stage4_residual"] < acceptance["max_stage4_residual"] and
        result["same_geometry_retention_ratio"] >=
        acceptance["min_same_geometry_retention"] and
        result["nontrivial_same_geometry_retention_ratio"] >=
        acceptance["min_nontrivial_same_geometry_retention"] and
        acceptance["cross_geometry_ratio_range"][0] <=
        result["cross_geometry_ratio"] <=
        acceptance["cross_geometry_ratio_range"][1] and
        result["stage4_diagnostics"]["condition_bound"] <
        acceptance["max_condition"] and
        result["j_residual_stage3"] < acceptance["max_j_residual"] and
        clock["same_clock_m2_residual"] <
        acceptance["max_physical_m2_residual"] and
        result["stage4_residual"] < base["stage4_residual"] -
        acceptance["min_improvement_over_base"])


def main():
    root = Path(__file__).parent
    gates = json.loads((root / "incidence_flow_kinematics.json").read_text(
        encoding="utf-8"))
    if not gates["all_gates_pass"]:
        raise RuntimeError("kinematic gates failed")
    states, transfers, events = growth.build_growth(GROUP, 4)
    plans = {}
    for n in (1, 2, 3):
        plans[n] = prepare_stage(states[n])
        print("prepared stage %d: %d blocks, %d overlap events" %
              (n, len(plans[n]),
               sum(row["overlap_event_total"] for row in plans[n])))

    runs = {}
    for mode in MODES:
        print("fitting", mode)
        runs[mode] = fit(states, transfers, plans, mode, starts=4)
        detail = runs[mode][0][0]
        print("  train", [row[0] for row in detail["recursions"]],
              "tau %.3g coupling %.3g" %
              (detail["tau"], detail["coupling"]))

    print("preparing sealed stage 4 event generator...")
    plans[4] = prepare_stage(states[4])
    print("prepared stage 4: %d blocks, %d overlap events" %
          (len(plans[4]),
           sum(row["overlap_event_total"] for row in plans[4])))
    results = {}
    for mode in MODES:
        results[mode] = record(mode, runs[mode], states, transfers, plans)
        row = results[mode]
        print("%-13s stage4 %.6f same %.3f cross-ratio %.3g" %
              (mode, row["stage4_residual"],
               row["same_geometry_retention_ratio"],
               row["cross_geometry_ratio"]))

    clock = d4.clock_doublet_test(root)
    acceptance = dict(
        max_stage4_residual=0.05, min_same_geometry_retention=0.1,
        min_nontrivial_same_geometry_retention=0.1,
        cross_geometry_ratio_range=[0.1, 10.0], max_condition=1e8,
        max_j_residual=1e-10, max_physical_m2_residual=1e-10,
        min_improvement_over_base=0.01)
    verdicts = {mode: passes(results[mode], clock, acceptance,
                             results["base"])
                for mode in MODES if mode != "base"}
    best_mode = min((mode for mode in MODES if mode != "base"),
                    key=lambda mode: results[mode]["stage4_residual"])
    output = dict(
        experiment="event-conditioned incidence overlap generator",
        interpretation=(
            "A symmetric combinatorial-Laplacian rate is constructed only "
            "from growth events whose maximal support overlaps the shifted "
            "Hasse edge. No stage label or fitted stage scaling enters."),
        instrument_caveat=(
            "Count, Born-affinity, amplitude-defect, and mean-affinity are "
            "inequivalent positive hazard prescriptions. A successful one "
            "would identify an additional instrument principle, not prove "
            "that amplitudes uniquely select classical rates."),
        dimensions=[len(states[n]) for n in range(1, 5)],
        event_counts=[events[n] for n in range(1, 4)],
        fit_information=["recursion stages 1-3", "stage-2 coherence anatomy"],
        sealed_holdouts=["stage-4 recursion", "stage-3 coherence anatomy"],
        graph_diagnostics=graph_diagnostics(plans), variants=results,
        physical_clock=clock, acceptance=acceptance, verdicts=verdicts,
        best_overlap_mode=best_mode,
        any_overlap_model_pass=any(verdicts.values()),
        next_model=("selected overlap instrument" if any(verdicts.values()) else
                    "coherent event-controlled incidence channel"))
    path = root / "incidence_overlap_generator.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("PASS" if any(verdicts.values()) else "REJECT",
          "event-conditioned incidence family; best", best_mode)
    print("saved", path)


if __name__ == "__main__":
    main()
