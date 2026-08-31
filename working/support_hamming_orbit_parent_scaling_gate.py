"""Hamming-orbit construction for S_n-covariant canonical-pair parents.

For n equiangular cap rays with overlap -1/(n+2), an S_n-covariant parent is
specified by one positive seed for each Hamming weight.  Interior seeds have a
2x2 trivial block and two standard scalars; the endpoint degeneracies reduce
the parameter count.  Completeness and the canonical single/pair moments are
linear equations in these seed coefficients.

This gate solves that complete symmetry-reduced moment problem by eliminating
the equalities exactly and maximizing a common scaled eigenvalue margin with
a log-determinant barrier.  It is the numerical discovery stage for an
all-n construction, not by itself an all-n theorem.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from support_two_cycle_shared_pair_descent_gate import (
    equiangular_rays,
    max_abs,
    min_eigenvalue,
    span_projector,
)


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_hamming_orbit_parent_scaling_gate.json"
ETA_PLATEAU = 0.8672
ETA_UNIFORM = 0.8196
TOL = 1.0e-9


def standard_projector(rays, indices):
    indices = tuple(indices)
    dimension = rays[0].shape[0]
    if len(indices) < 2:
        return np.zeros((dimension, dimension))
    reference = rays[indices[-1]]
    columns = np.column_stack([
        rays[index] - reference for index in indices[:-1]
    ])
    q, _ = np.linalg.qr(columns)
    q = q[:, :len(indices) - 1]
    return q @ q.T


def seed_basis(rays, subset):
    """Complete real symmetric commutant for the subset stabilizer."""
    n = len(rays)
    subset = tuple(subset)
    complement = tuple(index for index in range(n) if index not in subset)
    identity = np.eye(n)
    if not subset or not complement:
        trivial = sum(rays)
        trivial = trivial / np.linalg.norm(trivial)
        p0 = np.outer(trivial, trivial)
        return (p0, identity - p0)

    first = sum((rays[index] for index in subset), np.zeros(n))
    first = first / np.linalg.norm(first)
    second = sum((rays[index] for index in complement), np.zeros(n))
    second -= first * np.dot(first, second)
    second = second / np.linalg.norm(second)
    rows = [
        np.outer(first, first),
        np.outer(second, second),
        (np.outer(first, second) + np.outer(second, first)) / math.sqrt(2.0),
    ]
    if len(subset) >= 2:
        rows.append(standard_projector(rays, subset))
    if len(complement) >= 2:
        rows.append(standard_projector(rays, complement))
    return tuple(rows)


def canonical_pair_correlation(rays, i, j, eta, c):
    identity = np.eye(len(rays))
    sine = math.sqrt(1.0 - c * c)
    span = span_projector((rays[i], rays[j]))
    gamma = eta * (c - sine)
    return gamma * span + eta * eta * (identity - span)


def orbit_moment_system(n):
    c = 1.0 / (n + 2.0)
    ray_matrix, gram = equiangular_rays(n, -c)
    rays = tuple(ray_matrix[index] for index in range(n))
    representative_bases = {
        weight: seed_basis(rays, tuple(range(weight)))
        for weight in range(n + 1)
    }
    variable_slices = {}
    offset = 0
    for weight, basis in representative_bases.items():
        variable_slices[weight] = slice(offset, offset + len(basis))
        offset += len(basis)
    variable_count = offset

    maps = np.zeros((3, variable_count, n, n))
    for weight in range(n + 1):
        variable_slice = variable_slices[weight]
        for subset in itertools.combinations(range(n), weight):
            bases = seed_basis(rays, subset)
            sign0 = 1.0 if 0 in subset else -1.0
            sign1 = 1.0 if 1 in subset else -1.0
            factors = (1.0, sign0, sign0 * sign1)
            for local, matrix in enumerate(bases):
                variable = variable_slice.start + local
                for moment, factor in enumerate(factors):
                    maps[moment, variable] += factor * matrix

    linear_map = np.vstack([
        maps[moment].reshape(variable_count, n * n).T
        for moment in range(3)
    ])
    column_orbit_sizes = np.zeros(variable_count)
    for weight, variable_slice in variable_slices.items():
        column_orbit_sizes[variable_slice] = math.comb(n, weight)
    normalized_linear_map = linear_map / column_orbit_sizes[None, :]
    return {
        "n": n,
        "c": c,
        "rays": rays,
        "projectors": tuple(np.outer(ray, ray) for ray in rays),
        "gram": gram,
        "representative_bases": representative_bases,
        "variable_slices": variable_slices,
        "variable_count": variable_count,
        "linear_map": linear_map,
        "normalized_linear_map": normalized_linear_map,
        "column_orbit_sizes": column_orbit_sizes,
    }


def moment_rhs(system, eta):
    n = system["n"]
    identity = np.eye(n)
    projectors = system["projectors"]
    single = eta * (2.0 * projectors[0] - identity)
    pair = canonical_pair_correlation(
        system["rays"], 0, 1, eta, system["c"]
    )
    return np.concatenate((identity.ravel(), single.ravel(), pair.ravel()))


def equality_reduction(system, eta):
    # Variables are orbit-total coefficients y_(m,a)=C(n,m) h_(m,a).
    # This removes the exponentially varying Hamming-orbit column norms.
    linear_map = system["normalized_linear_map"]
    scale = 2.0**system["n"]
    rhs = scale * moment_rhs(system, eta)
    u, singular, vh = np.linalg.svd(linear_map, full_matrices=True)
    rank = int(np.sum(singular > singular[0] * 1.0e-10))
    particular = np.linalg.lstsq(linear_map, rhs, rcond=1.0e-10)[0]
    nullspace = vh[rank:].T
    residual = max_abs(linear_map @ particular - rhs)
    return particular, nullspace, rank, residual


def seed_affine_data(system, particular, nullspace):
    fixed = {}
    directions = {}
    for weight, basis in system["representative_bases"].items():
        variable_slice = system["variable_slices"][weight]
        orbit_size = math.comb(system["n"], weight)
        fixed[weight] = sum(
            (particular[variable_slice.start + local] / orbit_size) * matrix
            for local, matrix in enumerate(basis)
        )
        rows = []
        for column in range(nullspace.shape[1]):
            rows.append(sum(
                (nullspace[variable_slice.start + local, column] / orbit_size)
                * matrix
                for local, matrix in enumerate(basis)
            ))
        directions[weight] = rows
    return fixed, directions


def maximize_scaled_margin(system, eta, build_dual=True):
    particular, nullspace, rank, equality_residual = equality_reduction(
        system, eta
    )
    fixed, seed_directions = seed_affine_data(system, particular, nullspace)
    nullity = nullspace.shape[1]
    identity = np.eye(system["n"])
    weights = tuple(range(system["n"] + 1))
    directions = {
        weight: seed_directions[weight] + [-identity] for weight in weights
    }

    values = np.zeros(nullity + 1)
    values[-1] = min(min_eigenvalue(matrix) for matrix in fixed.values()) - 0.1
    eigenray_sources = []

    def matrices(candidate):
        return {
            weight: (
                fixed[weight]
                + sum(
                    candidate[index] * direction
                    for index, direction in enumerate(seed_directions[weight])
                )
                - candidate[-1] * identity
            )
            for weight in weights
        }

    def objective(candidate, mu):
        total = -candidate[-1]
        for matrix in matrices(candidate).values():
            try:
                cholesky = np.linalg.cholesky(matrix)
            except np.linalg.LinAlgError:
                return math.inf
            logdet = 2.0 * float(np.sum(np.log(np.diag(cholesky))))
            total -= mu * logdet
        return total

    iterations = 0
    for mu in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3, 3e-4, 1e-4,
               3e-5, 1e-5, 3e-6, 1e-6, 3e-7, 1e-7, 3e-8,
               1e-8, 3e-9, 1e-9):
        for _ in range(80):
            iterations += 1
            current = matrices(values)
            inverses = {
                weight: np.linalg.inv(matrix) for weight, matrix in current.items()
            }
            gradient = np.zeros(nullity + 1)
            gradient[-1] = -1.0
            hessian = np.zeros((nullity + 1, nullity + 1))
            for weight in weights:
                inverse = inverses[weight]
                products = [inverse @ direction for direction in directions[weight]]
                for j, product_j in enumerate(products):
                    gradient[j] -= mu * float(np.trace(product_j))
                    for k, product_k in enumerate(products[j:], start=j):
                        entry = mu * float(np.trace(product_j @ product_k))
                        hessian[j, k] += entry
                        if k != j:
                            hessian[k, j] += entry
            if np.linalg.norm(gradient, ord=np.inf) < 1.0e-9:
                break
            try:
                step = np.linalg.solve(hessian, -gradient)
            except np.linalg.LinAlgError:
                step = np.linalg.lstsq(hessian, -gradient, rcond=None)[0]
            baseline = objective(values, mu)
            directional = float(gradient @ step)
            scale = 1.0
            accepted = False
            for _ in range(70):
                candidate = values + scale * step
                candidate_objective = objective(candidate, mu)
                if (
                    math.isfinite(candidate_objective)
                    and candidate_objective
                    <= baseline + 1.0e-4 * scale * directional
                ):
                    values = candidate
                    accepted = True
                    break
                scale *= 0.5
            if not accepted:
                break
        if build_dual and mu <= 1.0e-5:
            for weight, matrix in matrices(values).items():
                _, eigenvectors = np.linalg.eigh(matrix)
                for vector in eigenvectors.T:
                    eigenray_sources.append((weight, np.outer(vector, vector)))

    orbit_total_coefficients = particular + nullspace @ values[:nullity]
    scaled_seeds = {}
    scaled_coefficients = {}
    for weight, basis in system["representative_bases"].items():
        variable_slice = system["variable_slices"][weight]
        orbit_size = math.comb(system["n"], weight)
        local_coefficients = (
            orbit_total_coefficients[variable_slice] / orbit_size
        )
        scaled_coefficients[weight] = local_coefficients
        scaled_seeds[weight] = sum(
            local_coefficients[local] * matrix
            for local, matrix in enumerate(basis)
        )
    scaled_minimum = min(
        min_eigenvalue(matrix) for matrix in scaled_seeds.values()
    )
    moment_residual = max_abs(
        system["normalized_linear_map"] @ orbit_total_coefficients
        - (2.0**system["n"]) * moment_rhs(system, eta)
    ) / (2.0**system["n"])

    atoms = []
    balance_columns = []
    objectives = []
    for weight, ray in eigenray_sources:
        atoms.append((weight, ray))
        balance_columns.append(np.asarray([
            float(np.trace(ray @ seed_directions[weight][column]))
            for column in range(nullity)
        ]))
        objectives.append(float(np.trace(ray @ fixed[weight])))
    dual = {"success": False, "atom_count": len(atoms)}
    if build_dual:
        equality = np.vstack((
            np.column_stack(balance_columns),
            np.ones((1, len(atoms))),
        ))
        target = np.zeros(nullity + 1)
        target[-1] = 1.0
        row_scales = np.linalg.norm(equality, axis=1)
        scaled_equality = equality / row_scales[:, None]
        scaled_target = target / row_scales
        lp = linprog(
            np.asarray(objectives),
            A_eq=scaled_equality,
            b_eq=scaled_target,
            bounds=(1.0e-8, None),
            method="highs",
        )
    else:
        lp = None
    if lp is not None and lp.success:
        dual_weights = lp.x.copy()
        active = np.flatnonzero(dual_weights > 1.0e-10)
        refined, *_ = np.linalg.lstsq(
            scaled_equality[:, active], scaled_target, rcond=None
        )
        if (
            np.min(refined) >= 0.0
            and max_abs(
                scaled_equality[:, active] @ refined - scaled_target
            ) < 1.0e-10
            and float(np.asarray(objectives)[active] @ refined)
            <= float(lp.fun) + 1.0e-8
        ):
            dual_weights[:] = 0.0
            dual_weights[active] = refined
        witnesses = {weight: np.zeros((system["n"], system["n"])) for weight in weights}
        for coefficient, (weight, ray) in zip(dual_weights, atoms):
            witnesses[weight] += coefficient * ray
        balance = [
            sum(
                float(np.trace(witnesses[weight] @ seed_directions[weight][column]))
                for weight in weights
            )
            for column in range(nullity)
        ]
        dual = {
            "success": True,
            "atom_count": len(atoms),
            "active_atom_count": int(np.count_nonzero(dual_weights > 1.0e-10)),
            "minimum_atom_weight": float(np.min(dual_weights)),
            "maximum_atom_weight": float(np.max(dual_weights)),
            "parameter_balance_residual": max_abs(balance),
            "trace_normalization_residual": abs(
                sum(float(np.trace(matrix)) for matrix in witnesses.values()) - 1.0
            ),
            "minimum_eigenvalue": min(
                min_eigenvalue(matrix) for matrix in witnesses.values()
            ),
            "objective": sum(
                float(np.trace(witnesses[weight] @ fixed[weight]))
                for weight in weights
            ),
        }
    return {
        "eta": eta,
        "variable_count": system["variable_count"],
        "equality_rank": rank,
        "equality_nullity": nullity,
        "equality_particular_residual_scaled": equality_residual / (2.0**system["n"]),
        "moment_residual": moment_residual,
        "scaled_common_margin": float(values[-1]),
        "scaled_minimum_seed_eigenvalue": scaled_minimum,
        "actual_minimum_effect_eigenvalue": scaled_minimum / (2.0**system["n"]),
        "central_path_iterations": iterations,
        "upper_dual": dual,
        "scaled_coefficients_by_weight": {
            str(weight): scaled_coefficients[weight].tolist()
            for weight in range(system["n"] + 1)
        },
    }


def main():
    rows = []
    gates = {}
    for n in range(3, 11):
        system = orbit_moment_system(n)
        expected_dimensions = [
            2 if weight in (0, n)
            else 4 if weight in (1, n - 1)
            else 5
            for weight in range(n + 1)
        ]
        actual_dimensions = [
            len(system["representative_bases"][weight])
            for weight in range(n + 1)
        ]
        gates[f"n{n}_complete_seed_dimensions"] = (
            actual_dimensions == expected_dimensions
        )

        eta = ETA_PLATEAU if n >= 5 else ETA_UNIFORM
        result = maximize_scaled_margin(system, eta)
        result["n"] = n
        result["ray_overlap"] = -system["c"]
        result["seed_dimensions"] = actual_dimensions
        rows.append(result)
        gates[f"n{n}_moment_equalities_exact"] = result["moment_residual"] < TOL
        gates[f"n{n}_strict_positive_orbit_parent"] = (
            result["scaled_minimum_seed_eigenvalue"] > 1.0e-7
        )
        print(
            f"n={n}, eta={eta:.4f}, nullity={result['equality_nullity']}, "
            f"scaled floor={result['scaled_minimum_seed_eigenvalue']:.6e}, "
            f"mom={result['moment_residual']:.2e}",
            flush=True,
        )

    gates["five_cap_orbit_parent_reproduces_certified_feasibility"] = (
        next(row for row in rows if row["n"] == 5)[
            "scaled_minimum_seed_eigenvalue"
        ] > 1.0e-7
    )
    gates = {key: bool(value) for key, value in gates.items()}
    payload = {
        "gate": "complete Hamming-orbit parent scaling construction",
        "interpretation": (
            "finite n=3..10 construction test for the complete covariant "
            "moment problem; not yet an analytic all-n positivity proof"
        ),
        "eta_policy": {
            "n3_n4_conservative": ETA_UNIFORM,
            "n5_through_n10_plateau_probe": ETA_PLATEAU,
        },
        "rows": rows,
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
