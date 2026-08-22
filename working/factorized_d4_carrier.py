"""Test the minimal factorized D=4 physical x metric boundary carrier.

The physical factor is the actual S3-standard doublet in one Z3xZ3 clock
branch.  The metric factor is the radius-two h_sigma primitive completion at
CP gap 0.005.  The channel is

    R4 = id_physical tensor R_metric.

This script verifies the M2 noiseless algebra, contraction of the independent
metric ancilla, embedding in the clock transfer, inherited held-out CST metric
recursion, and invariant same-geometry coherence retention.
"""

import json
from pathlib import Path

import numpy as np

import joint_cp_primitive_completion as completion
import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth
import z3x3_nonstationary_bond2 as invariant
import z3x3_unified_carrier as clock_base
import z3x3_unified_diagnostics as clock_diag


TARGET_GAP = 0.005
I2 = np.eye(2)
PAULI = (
    np.array([[0, 1], [1, 0]], complex),
    np.array([[0, -1j], [1j, 0]], complex),
    np.array([[1, 0], [0, -1]], complex),
)


def channel_kraus(gram, matrices):
    charge_weights = np.diag(gram)
    shape_weights = np.ones(len(joint.SHAPES)) / len(joint.SHAPES)
    kraus = []
    for alpha in range(9):
        for sigma in range(len(joint.SHAPES)):
            weight = charge_weights[alpha] * shape_weights[sigma]
            kraus.append(np.sqrt(weight) * matrices[alpha, sigma])
    return kraus


def apply_channel(operator, kraus):
    return sum(matrix.conj().T @ operator @ matrix for matrix in kraus)


def superoperator(dimension, action):
    result = np.zeros((dimension ** 2, dimension ** 2), complex)
    for i in range(dimension):
        for j in range(dimension):
            unit = np.zeros((dimension, dimension), complex)
            unit[i, j] = 1
            result[:, i * dimension + j] = action(unit).reshape(-1)
    return result


def matrix_units(dimension):
    result = []
    for i in range(dimension):
        for j in range(dimension):
            unit = np.zeros((dimension, dimension), complex)
            unit[i, j] = 1
            result.append(unit)
    return result


def coherence_profile(kernel, states):
    normalized = kernel / max(np.linalg.norm(kernel), 1e-30)
    masks = np.asarray([state[0] for state in states])
    diagonal = np.eye(len(states), dtype=bool)
    same = masks[:, None] == masks[None, :]
    nontrivial = (masks[:, None] != 0) & (masks[None, :] != 0)
    cross = ~same
    squared = abs(normalized) ** 2
    return dict(
        diagonal_fraction=float(np.sum(squared[diagonal])),
        same_geometry_offdiagonal_fraction=float(np.sum(squared[same & ~diagonal])),
        nontrivial_same_geometry_offdiagonal_fraction=float(
            np.sum(squared[same & nontrivial & ~diagonal])),
        cross_geometry_fraction=float(np.sum(squared[cross])))


def clock_doublet_test(root):
    candidate = json.loads((root / "z3x3_unified_diagnostics.json").read_text(
        encoding="utf-8"))["best_hit"]
    transfer = clock_diag.build_weighted(
        tuple(candidate["kinds"]), candidate["bface"], candidate["ccost"],
        np.asarray(candidate["weights"]))
    mu0 = complex(*candidate["mu"])
    eigenvalues, right = np.linalg.eig(transfer)
    mu = eigenvalues[np.argmin(abs(eigenvalues - mu0))]
    scale = abs(mu)
    branch = np.flatnonzero(abs(eigenvalues - mu) < 2e-6 * scale)
    conjugate = np.flatnonzero(abs(eigenvalues - mu.conjugate()) < 2e-6 * scale)
    if len(branch) != 2 or len(conjugate) != 2:
        raise AssertionError("clock doublet multiplicity changed")

    vectors = right[:, branch]
    inverse = np.linalg.pinv(vectors)
    characters = {
        str(order): float(np.mean([
            np.trace(inverse @ clock_base.SOPS[index] @ vectors).real
            for index in indices]))
        for order, indices in clock_base.CLASSES.items()
    }

    left_values, left = np.linalg.eig(transfer.conj().T)
    left_branch = np.flatnonzero(abs(left_values - mu) < 2e-6 * scale)
    left_conjugate = np.flatnonzero(abs(left_values - mu.conjugate()) < 2e-6 * scale)
    if len(left_branch) != 2 or len(left_conjugate) != 2:
        raise AssertionError("left clock doublet multiplicity changed")
    lam = scale ** 2
    dyads = [np.outer(left[:, i], left[:, j].conj())
             for i in left_branch for j in left_branch]
    residuals = [np.linalg.norm(transfer.conj().T @ rho @ transfer / lam - rho) /
                 np.linalg.norm(rho) for rho in dyads]
    cross = np.outer(left[:, left_branch[0]],
                     left[:, left_conjugate[0]].conj())
    cross_image = transfer.conj().T @ cross @ transfer / lam
    cross_phase = np.vdot(cross, cross_image) / np.vdot(cross, cross)
    cross_residual = np.linalg.norm(cross_image - cross_phase * cross) / np.linalg.norm(cross)
    return dict(
        mu=[float(mu.real), float(mu.imag)], modulus=float(scale),
        branch_multiplicity=len(branch), conjugate_multiplicity=len(conjugate),
        s3_characters=characters, same_clock_m2_residual=float(max(residuals)),
        cross_clock_phase=[float(cross_phase.real), float(cross_phase.imag)],
        cross_clock_residual=float(cross_residual), j_residual=float(np.max(abs(
            transfer.conj() - clock_base.J @ transfer @ clock_base.J))))


def main():
    root = Path(__file__).parent
    ledger = json.loads((root / "common_cp_ledger.json").read_text(encoding="utf-8"))
    fitted = json.loads((root / "joint_geometry_charge_cp.json").read_text(
        encoding="utf-8"))
    shape = fitted["variants"]["shape"]
    mix = float(shape["feature_mix"])
    ap, ag = shape["extra_parameters"]
    seed = np.asarray(ledger["cst"]["product_ablation"]["parameters"])
    gram = invariant.local_gram(seed[:len(joint.BASIS)])
    b0, matrices, metric_channel = completion.strength_for_gap(
        gram, (ap, ag), TARGET_GAP)
    metric_kraus = channel_kraus(gram, matrices)

    metric_tp_residual = float(np.max(abs(
        sum(k.conj().T @ k for k in metric_kraus) - I2)))
    metric_super = superoperator(2, lambda x: apply_channel(x, metric_kraus))
    metric_eigenvalues = np.linalg.eigvals(metric_super)
    metric_fixed = int(np.sum(abs(metric_eigenvalues - 1) < 1e-8))

    d4_kraus = [np.kron(I2, k) for k in metric_kraus]
    d4_action = lambda x: apply_channel(x, d4_kraus)
    d4_super = superoperator(4, d4_action)
    d4_eigenvalues = np.linalg.eigvals(d4_super)
    d4_fixed = int(np.sum(abs(d4_eigenvalues - 1) < 1e-8))
    physical_basis = [np.kron(unit, I2) for unit in matrix_units(2)]
    m2_residual = max(np.linalg.norm(d4_action(unit) - unit) /
                      np.linalg.norm(unit) for unit in physical_basis)
    multiplication_residual = 0.0
    units = matrix_units(2)
    for i, left in enumerate(units):
        for j, right in enumerate(units):
            embedded_product = np.kron(left @ right, I2)
            multiplication_residual = max(
                multiplication_residual,
                float(np.max(abs(np.kron(left, I2) @ np.kron(right, I2) -
                                     embedded_product))))
    metric_pauli_contractions = [float(np.linalg.norm(apply_channel(p, metric_kraus)) /
                                       np.linalg.norm(p)) for p in PAULI]

    clock = clock_doublet_test(root)
    combined_clock_m2_residual = max(clock["same_clock_m2_residual"], m2_residual)

    states, transfers, _ = growth.build_growth(joint.GROUP, 4)
    values, vectors = np.linalg.eigh(gram)
    gram_root = (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.T
    plans = {n: joint.prepare_training_plan(states[n], gram_root) for n in (1, 2, 3)}
    kernels = {n: ((1 - mix) * np.eye(plans[n]["state_count"]) +
                   mix * joint.planned_feature_kernel(plans[n], matrices))
               for n in (1, 2, 3)}
    train = [growth.recursion_residual(kernels[n], kernels[n + 1], transfers[n])
             for n in (1, 2)]
    pullback4, health4 = joint.stage4_pullback(
        states[4], transfers[3], gram, matrices, mix)
    stage4_residual, stage4_lambda = growth.recursion_residual(
        kernels[3], pullback4, np.eye(len(kernels[3])))

    # Explicit finite-stage check that tensoring the physical identity leaves
    # recursion residuals unchanged, rather than merely asserting it.
    extended_train = []
    for n in (1, 2):
        extended_train.append(growth.recursion_residual(
            np.kron(kernels[n], I2), np.kron(kernels[n + 1], I2),
            np.kron(transfers[n], I2)))
    extended_stage4 = growth.recursion_residual(
        np.kron(kernels[3], I2), np.kron(pullback4, I2),
        np.eye(2 * len(kernels[3])))

    exact_future3 = transfers[3].conj().T @ transfers[3]
    candidate_coherence = coherence_profile(kernels[3], states[3])
    exact_coherence = coherence_profile(exact_future3, states[3])
    same_key = "same_geometry_offdiagonal_fraction"
    nontrivial_key = "nontrivial_same_geometry_offdiagonal_fraction"
    same_retention = (candidate_coherence[same_key] /
                      max(exact_coherence[same_key], 1e-30))
    nontrivial_retention = (candidate_coherence[nontrivial_key] /
                            max(exact_coherence[nontrivial_key], 1e-30))

    acceptance = dict(
        max_stage4_residual=0.05, min_metric_gap=1e-3,
        max_m2_residual=1e-10, require_d4_fixed_dimension=4,
        require_metric_fixed_dimension=1, min_same_geometry_coherence_ratio=0.1,
        min_nontrivial_same_geometry_coherence_ratio=0.1,
        max_condition=1e8, max_j_residual=1e-10)
    passed = bool(
        stage4_residual < acceptance["max_stage4_residual"] and
        metric_channel["spectral_gap"] >= acceptance["min_metric_gap"] and
        metric_fixed == 1 and d4_fixed == 4 and
        combined_clock_m2_residual < acceptance["max_m2_residual"] and
        same_retention >= acceptance["min_same_geometry_coherence_ratio"] and
        nontrivial_retention >=
        acceptance["min_nontrivial_same_geometry_coherence_ratio"] and
        health4["condition_bound"] < acceptance["max_condition"] and
        clock["j_residual"] < acceptance["max_j_residual"])

    output = dict(
        experiment="factorized D4 physical x metric carrier",
        ansatz="id_M2_physical tensor R_M2_metric",
        target_metric_gap=TARGET_GAP, metric_strength_parameter=b0,
        metric_channel=dict(
            fixed_dimension=metric_fixed,
            spectral_gap=metric_channel["spectral_gap"],
            fixed_residual=metric_channel["fixed_residual"],
            trace_preservation_residual=metric_tp_residual,
            pauli_contractions=metric_pauli_contractions,
            spectrum=[[float(z.real), float(z.imag)] for z in metric_eigenvalues]),
        d4_channel=dict(
            fixed_dimension=d4_fixed, expected_fixed_algebra="M2_physical tensor I_metric",
            m2_fixed_residual=float(m2_residual),
            multiplication_residual=multiplication_residual,
            spectrum=[[float(z.real), float(z.imag)] for z in d4_eigenvalues]),
        actual_clock_embedding=clock,
        combined_clock_m2_residual=float(combined_clock_m2_residual),
        cst_metric=dict(
            train_residuals=[item[0] for item in train],
            extended_d4_train_residuals=[item[0] for item in extended_train],
            stage4_residual=stage4_residual, stage4_lambda=stage4_lambda,
            extended_d4_stage4_residual=extended_stage4[0],
            stage4_diagnostics=health4),
        coherence=dict(
            observable="normalized Hilbert-Schmidt fractions in canonical state basis",
            exact_future_stage3=exact_coherence,
            candidate_stage3=candidate_coherence,
            same_geometry_retention_ratio=float(same_retention),
            nontrivial_same_geometry_retention_ratio=float(nontrivial_retention)),
        acceptance=acceptance, d4_pass=passed,
        bateman_turok_test_ready=passed)
    path = root / "factorized_d4_carrier.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("metric fixed %d gap %.6f; D4 fixed %d; M2 residual %.2e" %
          (metric_fixed, metric_channel["spectral_gap"], d4_fixed, m2_residual))
    print("clock M2 residual %.2e; S3 chars %s" %
          (clock["same_clock_m2_residual"], clock["s3_characters"]))
    print("CST train %s -> stage4 %.6f; extended %.6f" %
          ([item[0] for item in train], stage4_residual, extended_stage4[0]))
    print("coherence retention: same geometry %.3f, nontrivial %.3f" %
          (same_retention, nontrivial_retention))
    print("PASS" if passed else "REJECT", "factorized D4 carrier")
    print("saved", path)


if __name__ == "__main__":
    main()
