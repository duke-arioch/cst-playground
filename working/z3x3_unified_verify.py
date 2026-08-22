"""Independent numerical verification of the best Z3 x Z3 unified carrier."""

import json
from pathlib import Path

import numpy as np

import z3x3_unified_carrier as base
import z3x3_unified_diagnostics as diag


def relative_residual(matrix):
    return np.linalg.norm(matrix) / max(np.linalg.norm(matrix * 0 + 1), 1e-30)


def main():
    path = Path(__file__).with_name("z3x3_unified_diagnostics.json")
    candidate = json.loads(path.read_text(encoding="utf-8"))["best_hit"]
    assert candidate is not None
    kinds = tuple(candidate["kinds"])
    weights = np.array(candidate["weights"])
    bface, ccost = candidate["bface"], candidate["ccost"]
    transfer = diag.build_weighted(kinds, bface, ccost, weights)

    face = np.array([(1 if g == 0 else bface) * base.PHASE[g]
                     for g in range(9)], complex)
    cost = np.array([1 if g == 0 else ccost for g in range(9)], complex)
    face_min, face_imag = base.fourier_min(face)
    cost_min, cost_imag = base.fourier_min(cost)
    j_residual = float(np.max(np.abs(transfer.conj() -
                                         base.J @ transfer @ base.J)))
    symmetry_residual = float(max(np.max(np.abs(transfer @ p - p @ transfer))
                                  for p in base.SOPS))

    eigenvalues, right = np.linalg.eig(transfer)
    mu0 = complex(*candidate["mu"])
    mu = eigenvalues[np.argmin(abs(eigenvalues - mu0))]
    scale = abs(mu)
    branch = np.flatnonzero(abs(eigenvalues - mu) < 2e-6 * scale)
    conjugate_branch = np.flatnonzero(abs(eigenvalues - mu.conjugate()) <
                                      2e-6 * scale)
    assert len(branch) == len(conjugate_branch) == 2
    selected = set(branch.tolist() + conjugate_branch.tolist())
    rest = [abs(z) for i, z in enumerate(eigenvalues) if i not in selected]
    margin = float((scale - max(rest)) / scale)

    # Character of each protected two-dimensional clock branch.
    characters = []
    for inds in (branch, conjugate_branch):
        vectors = right[:, inds]
        inverse = np.linalg.pinv(vectors)
        characters.append({
            str(order): float(np.mean([
                np.trace(inverse @ base.SOPS[i] @ vectors).real
                for i in indices]))
            for order, indices in base.CLASSES.items()
        })

    # Left eigenvectors generate observables/density matrices under
    # Phi(rho)=T^dagger rho T / |mu|^2.
    left_values, left = np.linalg.eig(transfer.conj().T)
    a = np.flatnonzero(abs(left_values - mu) < 2e-6 * scale)
    b = np.flatnonzero(abs(left_values - mu.conjugate()) < 2e-6 * scale)
    assert len(a) == len(b) == 2
    lam = scale ** 2

    same_residuals = []
    cross_residuals = []
    cross_phases = []
    for inds in (a, b):
        for i in inds:
            for j in inds:
                rho = np.outer(left[:, i], left[:, j].conj())
                error = transfer.conj().T @ rho @ transfer - lam * rho
                same_residuals.append(np.linalg.norm(error) / np.linalg.norm(rho) / lam)
    for i in a:
        for j in b:
            rho = np.outer(left[:, i], left[:, j].conj())
            image = transfer.conj().T @ rho @ transfer / lam
            phase = mu ** 2 / lam
            cross_phases.append(phase)
            cross_residuals.append(np.linalg.norm(image - phase * rho) /
                                   np.linalg.norm(rho))

    result = dict(
        group="Z3 x Z3", state_dimension=81,
        parameters=dict(kinds=list(kinds), bface=bface, ccost=ccost,
                        weights=weights.tolist()),
        fourier_positivity=dict(face_min=face_min, face_max_imag=face_imag,
                                cost_min=cost_min, cost_max_imag=cost_imag),
        closure=dict(j_residual=j_residual,
                     s3_commutator_residual=symmetry_residual),
        clock=dict(mu=[mu.real, mu.imag], modulus=scale,
                   angle=float(np.angle(mu)), spectral_margin=margin),
        protected_doublet=dict(multiplicities=[len(branch), len(conjugate_branch)],
                                s3_characters=characters),
        fixed_algebra=dict(same_clock_m2_max_residual=float(max(same_residuals)),
                           cross_clock_rotation=[cross_phases[0].real,
                                                 cross_phases[0].imag],
                           cross_clock_rotation_residual=float(max(cross_residuals))))
    out = Path(__file__).with_name("z3x3_unified_verify.json")
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("Fourier minima: face %.6g, cost %.6g" % (face_min, cost_min))
    print("closure residuals: J %.2e, S3 %.2e" %
          (j_residual, symmetry_residual))
    print("clock: mu=%s angle=%.6f margin=%.6f" %
          (mu, np.angle(mu), margin))
    print("S3 characters:", characters)
    print("same-clock M2 residual: %.2e" % max(same_residuals))
    print("cross-clock phase: %s; covariance residual %.2e" %
          (cross_phases[0], max(cross_residuals)))
    print("saved", out)


if __name__ == "__main__":
    main()
