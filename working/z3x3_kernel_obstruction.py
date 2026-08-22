"""Locate the obstruction to the rejected Z3xZ3 bond-D2 kernel.

We project the exact horizon-4 kernel on stage 3 onto an extremely generous
linear space: arbitrary (not necessarily PSD) charge-difference tables, with an
independent exact-geometry channel and a geometry-blind channel.  A large
projection residual proves that translation-invariant charge kernels are the
wrong class, independently of bond dimension or nonlinear optimization.
"""

import itertools
import json
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsmr

import local_kernel_group_scan as base
import z3x3_bond2_kernel as bond


def normalize(matrix):
    return matrix / np.linalg.norm(matrix)


def fractions(matrix, states):
    total = np.linalg.norm(matrix) ** 2
    diagonal = np.diag(np.diag(matrix))
    off_diagonal = np.linalg.norm(matrix - diagonal) ** 2 / total
    masks = np.array([state[0] for state in states])
    cross = masks[:, None] != masks[None, :]
    cross_geometry = np.sum(abs(matrix[cross]) ** 2) / total
    return dict(off_diagonal=float(off_diagonal),
                cross_geometry=float(cross_geometry),
                same_geometry_off_diagonal=float(off_diagonal - cross_geometry))


def diff_index(values):
    result = 0
    for value in values:
        result = 9 * result + int(value)
    return result


def stationary_design(states, group):
    """Sparse design for arbitrary block and geometry-blind difference tables."""
    n = len(states[0][1])
    dimension = 9 ** n
    permutations = list(itertools.permutations(range(n)))
    rows, columns, data = [], [], []
    size = len(states)
    for i, (mask_i, charges_i) in enumerate(states):
        left = np.asarray(charges_i)
        for j, (mask_j, charges_j) in enumerate(states):
            row = i * size + j
            right = np.asarray(charges_j)

            # Geometry-blind symmetrized channel.
            counts = {}
            for permutation in permutations:
                difference = group.sub(left, right[list(permutation)])
                key = diff_index(difference)
                counts[key] = counts.get(key, 0) + 1 / len(permutations)
            for key, value in counts.items():
                rows.append(row); columns.append(dimension + key); data.append(value)

            # Independent exact-geometry channel.
            if mask_i == mask_j:
                _, _, automorphisms = base.canon_poset(mask_i, n)
                counts = {}
                for automorphism in automorphisms:
                    inverse = np.argsort(np.asarray(automorphism))
                    difference = group.sub(left, right[inverse])
                    key = diff_index(difference)
                    counts[key] = counts.get(key, 0) + 1 / len(automorphisms)
                for key, value in counts.items():
                    rows.append(row); columns.append(key); data.append(value)
    return coo_matrix((data, (rows, columns)),
                      shape=(size * size, 2 * dimension)).tocsr()


def projection_residual(design, target):
    vector = target.reshape(-1)
    fit_real = lsmr(design, vector.real, atol=1e-12, btol=1e-12,
                    maxiter=5000)[0]
    fit_imag = lsmr(design, vector.imag, atol=1e-12, btol=1e-12,
                    maxiter=5000)[0]
    fitted = design @ fit_real + 1j * (design @ fit_imag)
    return float(np.linalg.norm(vector - fitted) / np.linalg.norm(vector))


def main():
    states, transfers, _ = base.build_growth(bond.GROUP, 4)
    rho3 = transfers[3].conj().T @ transfers[3]
    rho2 = transfers[2].conj().T @ rho3 @ transfers[2]
    design3 = stationary_design(states[3], bond.GROUP)
    design2 = stationary_design(states[2], bond.GROUP)
    residual3 = projection_residual(design3, rho3)
    residual2 = projection_residual(design2, rho2)

    fitted = json.loads(Path(__file__).with_name(
        "z3x3_bond2_kernel.json").read_text(encoding="utf-8"))["bond2"]
    _, weights, geometry_mix, tau, strength = bond.unpack(
        np.asarray(fitted["parameters"]), product=False)
    kernels = {}
    for n in (2, 3):
        table = bond.charge_table(n, weights, tau, strength)
        kernels[n] = bond.stage_kernel(states[n], bond.GROUP, table, geometry_mix)
    table4 = bond.charge_table(4, weights, tau, strength)
    pullback4, _ = bond.stage4_pullback(states[4], transfers[3], bond.GROUP,
                                        table4, geometry_mix, diagnostics=False)
    scale = np.vdot(kernels[3], pullback4).real / np.vdot(kernels[3], kernels[3]).real
    defect4 = pullback4 - scale * kernels[3]

    report = dict(
        exact_horizon4_stage3_fractions=fractions(rho3, states[3]),
        exact_horizon4_stage2_fractions=fractions(rho2, states[2]),
        arbitrary_stationary_projection_residual_stage3=residual3,
        arbitrary_stationary_projection_residual_stage2=residual2,
        fitted_stage4_defect_fractions=fractions(defect4, states[3]),
        interpretation=(
            "Residual is a lower bound for all kernels built from arbitrary "
            "charge-difference tables in the two tested geometry channels; "
            "PSD and finite-bond constraints can only increase it for this "
            "canonical identity-terminal horizon-4 target.  It does not exclude "
            "a different stationary all-stage fixed point."))
    output = Path(__file__).with_name("z3x3_kernel_obstruction.json")
    output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("Exact rho3 fractions:", report["exact_horizon4_stage3_fractions"])
    print("Best arbitrary stationary projection residual: stage3 %.6f, stage2 %.6f" %
          (residual3, residual2))
    print("Fitted stage4 defect fractions:",
          report["fitted_stage4_defect_fractions"])
    print("saved", output)


if __name__ == "__main__":
    main()
