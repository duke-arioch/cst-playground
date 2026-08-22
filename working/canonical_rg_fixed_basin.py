"""Fixed-point and basin census for the canonical three-coupling RG map."""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares


HERE = Path(__file__).resolve().parent
TOL = 1e-10


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


closure = load_module("fixed_closure", "seven_plane_analytic_closure.py")
rg = closure.rg


def tetrahedral_map(points):
    """Canonical self-block map on (2x0,y0,4x1,2y1) simplex masses."""
    values = np.asarray(points, dtype=float)
    scalar = values.ndim == 1
    if scalar:
        values = values[None, :]
    p, q, r, s = values.T
    A = np.sqrt(np.maximum(p, 0.0) / 2.0)
    B = np.sqrt(np.maximum(q, 0.0))
    C = np.sqrt(np.maximum(r, 0.0)) / 2.0
    D = np.sqrt(np.maximum(s, 0.0) / 2.0)
    output = np.column_stack((
        2.0 * (3*A**4 + 6*A**2*B**2 + 10*C**4 - 2*C**3*D
               + 6*C**2*D**2 + 2*C*D**3 + 2*D**4) / 3.0,
        (6*A**4 + 3*B**4 + 4*C**4 + 4*C**3*D
         + 12*C**2*D**2 - 4*C*D**3 + 2*D**4) / 3.0,
        4.0 * (10*A**2*C**2 - A**2*C*D + 3*A**2*D**2
               - A*B*C**2 + A*B*D**2 + 3*B**2*C**2
               + B**2*C*D + 2*B**2*D**2 + 3*C**4
               + 6*C**2*D**2) / 3.0,
        2.0 * (4*A**2*C**2 + 2*A**2*C*D + 6*A**2*D**2
               + 2*A*B*C**2 - 2*A*B*D**2 + 6*B**2*C**2
               - 2*B**2*C*D + 2*B**2*D**2 + 6*C**4
               + 3*D**4) / 3.0,
    ))
    return output[0] if scalar else output


def matrix_map(point):
    """Independent reconstruction through the nine qutrit effects."""
    p, q, r, s = point
    x0, y0, x1, y1 = p / 2.0, q, r / 4.0, s / 2.0
    seeds = {
        0: x0 * np.eye(3) + (y0 - x0) * np.ones((3, 3)) / 3.0,
        1: x1 * np.eye(3) + (y1 - x1) * np.ones((3, 3)) / 3.0,
        2: x1 * np.eye(3) + (y1 - x1) * np.ones((3, 3)) / 3.0,
    }
    family = []
    for label in closure.LABELS:
        frame = closure.unitary(label)
        family.append(frame @ seeds[rg.dot(label)] @ frame.conj().T)
    coarse = closure.canonical_compose(tuple(family), tuple(family))
    extracted = []
    for flux in (0, 1):
        label = (flux, 0)
        frame = closure.unitary(label)
        seed = frame.conj().T @ coarse[closure.LABELS.index(label)] @ frame
        collective = np.ones(3, dtype=complex) / np.sqrt(3.0)
        y = float(np.real(collective.conj() @ seed @ collective))
        x = float((np.trace(seed).real - y) / 2.0)
        extracted.append((x, y))
    return np.asarray((2*extracted[0][0], extracted[0][1],
                       4*extracted[1][0], 2*extracted[1][1]))


def softmax_support(parameters, support):
    logits = np.concatenate((np.asarray(parameters), np.zeros(1)))
    logits -= np.max(logits)
    weights = np.exp(logits)
    weights /= np.sum(weights)
    point = np.zeros(4)
    point[list(support)] = weights
    return point


def deduplicate(points, tolerance=2e-7):
    unique = []
    for point in sorted(points, key=lambda item: tuple(item)):
        if not any(np.linalg.norm(point - known) < tolerance
                   for known in unique):
            unique.append(point)
    return unique


def fixed_point_search():
    rng = np.random.default_rng(20260818)
    candidates = []
    support_rows = []
    for size in range(1, 5):
        for support in itertools.combinations(range(4), size):
            accepted = []
            if size == 1:
                point = np.eye(4)[support[0]]
                if np.linalg.norm(tetrahedral_map(point) - point) < 1e-9:
                    accepted.append(point)
            else:
                starts = [np.zeros(size - 1)]
                starts.extend(rng.normal(scale=scale, size=size - 1)
                              for scale in (0.5, 2.5)
                              for _ in range(5))
                for start in starts:
                    fit = least_squares(
                        lambda parameters: (
                            tetrahedral_map(
                                softmax_support(parameters, support)
                            ) - softmax_support(parameters, support)
                        ),
                        start,
                        bounds=(-24.0, 24.0),
                        xtol=1e-13,
                        ftol=1e-13,
                        gtol=1e-13,
                        max_nfev=300,
                    )
                    point = softmax_support(fit.x, support)
                    if np.linalg.norm(tetrahedral_map(point) - point) < 1e-9:
                        accepted.append(point)
            accepted = deduplicate(accepted)
            candidates.extend(accepted)
            support_rows.append({
                "support": support,
                "roots": len(accepted),
            })
    return deduplicate(candidates), support_rows


def tangent_jacobian(point):
    """Central Jacobian when interior; NaN for boundary-singular directions."""
    point = np.asarray(point)
    if np.min(point) < 1e-7:
        return None
    epsilon = 1e-6
    jacobian = np.zeros((3, 3))
    for column in range(3):
        direction = np.zeros(4)
        direction[column] = 1.0
        direction[3] = -1.0
        plus = tetrahedral_map(point + epsilon * direction)
        minus = tetrahedral_map(point - epsilon * direction)
        jacobian[:, column] = (plus[:3] - minus[:3]) / (2 * epsilon)
    return jacobian


def inward_directional_scalings(point):
    rows = []
    epsilon = 1e-7
    for source in range(4):
        if point[source] <= 1e-8:
            targets = np.flatnonzero(point > 1e-8)
            for target in targets:
                perturbed = point.copy()
                perturbed[source] += epsilon
                perturbed[target] -= epsilon
                delta_in = perturbed - point
                delta_out = tetrahedral_map(perturbed) - point
                rows.append({
                    "turn_on_vertex": source,
                    "borrow_from_vertex": int(target),
                    "norm_ratio_at_1e-7": float(
                        np.linalg.norm(delta_out) / np.linalg.norm(delta_in)
                    ),
                })
    return rows


def simplex_grid(denominator):
    points = []
    for first in range(denominator + 1):
        for second in range(denominator - first + 1):
            for third in range(denominator - first - second + 1):
                fourth = denominator - first - second - third
                points.append((first, second, third, fourth))
    return np.asarray(points, dtype=float) / denominator


def iterate(points, steps=250):
    current = np.asarray(points, dtype=float).copy()
    for _step in range(steps):
        current = tetrahedral_map(current)
        current /= np.sum(current, axis=1, keepdims=True)
    return current


def classify(final, roots, tolerance=2e-7):
    distances = np.column_stack([
        np.linalg.norm(final - root, axis=1) for root in roots
    ])
    nearest = np.argmin(distances, axis=1)
    best = distances[np.arange(len(final)), nearest]
    labels = np.where(best < tolerance, nearest, -1)
    return labels, best


def main():
    rng = np.random.default_rng(314159)
    validation_points = rng.dirichlet(np.ones(4), size=12)
    map_sum_residual = float(np.max(np.abs(
        np.sum(tetrahedral_map(validation_points), axis=1) - 1.0
    )))
    matrix_formula_residual = max(
        float(np.max(np.abs(tetrahedral_map(point) - matrix_map(point))))
        for point in validation_points
    )

    roots, support_rows = fixed_point_search()
    special_points = {
        "flat_sharp": np.asarray((0.0, 1.0, 0.0, 0.0)),
        "uniform": np.asarray((2/9, 1/9, 4/9, 2/9)),
        "flat_scalar": np.asarray((2/3, 1/3, 0.0, 0.0)),
    }
    root_rows = []
    for index, point in enumerate(roots):
        jacobian = tangent_jacobian(point)
        eigenvalues = np.linalg.eigvals(jacobian) if jacobian is not None else []
        root_rows.append({
            "index": index,
            "name": min(special_points,
                        key=lambda name: np.linalg.norm(
                            point - special_points[name]
                        )),
            "point": point.tolist(),
            "support": np.flatnonzero(point > 1e-7).tolist(),
            "residual": float(np.linalg.norm(tetrahedral_map(point) - point)),
            "interior_jacobian_eigenvalues": [
                {"real": float(value.real), "imag": float(value.imag),
                 "modulus": float(abs(value))} for value in eigenvalues
            ],
            "boundary_inward_scalings": inward_directional_scalings(point),
        })

    grid = simplex_grid(48)
    grid_final = iterate(grid)
    grid_labels, grid_distance = classify(grid_final, roots)
    interior = rng.dirichlet(np.ones(4), size=50000)
    interior_final = iterate(interior)
    interior_labels, interior_distance = classify(interior_final, roots)

    boundary_rows = []
    for size in (2, 3):
        for support in itertools.combinations(range(4), size):
            weights = rng.dirichlet(np.ones(size), size=3000)
            boundary = np.zeros((len(weights), 4))
            boundary[:, list(support)] = weights
            boundary_final = iterate(boundary)
            labels, distances = classify(boundary_final, roots)
            boundary_rows.append({
                "support": support,
                "points": len(boundary),
                "counts": {str(index): int(np.sum(labels == index))
                           for index in range(len(roots))} | {
                               "unclassified": int(np.sum(labels < 0))
                           },
                "max_nearest_distance": float(np.max(distances)),
            })

    def counts(labels):
        return {str(index): int(np.sum(labels == index))
                for index in range(len(roots))} | {
                    "unclassified": int(np.sum(labels < 0))
                }

    unclassified = interior_final[interior_labels < 0]
    two_cycle_residual = 0.0 if not len(unclassified) else float(np.max(
        np.linalg.norm(tetrahedral_map(tetrahedral_map(unclassified))
                       - unclassified, axis=1)
    ))

    result = {
        "experiment": "canonical RG tetrahedron fixed points and basins",
        "coordinates": ["2*x0", "y0", "4*x1", "2*y1"],
        "formula_vs_matrix_residual": matrix_formula_residual,
        "simplex_preservation_residual": map_sum_residual,
        "support_search": support_rows,
        "fixed_points": root_rows,
        "basins": {
            "simplex_grid_denominator": 48,
            "simplex_grid_points": len(grid),
            "simplex_grid_counts": counts(grid_labels),
            "simplex_grid_max_nearest_distance": float(np.max(grid_distance)),
            "uniform_Dirichlet_interior_points": len(interior),
            "interior_counts": counts(interior_labels),
            "interior_max_nearest_distance": float(np.max(interior_distance)),
            "random_boundary_supports": boundary_rows,
            "unclassified_two_cycle_residual": two_cycle_residual,
        },
    }
    output = HERE / "canonical_rg_fixed_basin.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== canonical RG fixed-point and basin census ===")
    print("formula/matrix and simplex residuals : %.3e / %.3e" %
          (matrix_formula_residual, map_sum_residual))
    print("fixed points found                   :", len(roots))
    for row in root_rows:
        print(" ", row["index"], np.round(row["point"], 10),
              "support", row["support"], "res", "%.2e" % row["residual"])
    print("grid basin counts                    :", counts(grid_labels))
    print("interior basin counts                :", counts(interior_labels))
    print("max final nearest distances          : %.3e / %.3e" %
          (np.max(grid_distance), np.max(interior_distance)))
    print("saved", output)

    if max(matrix_formula_residual, map_sum_residual) > 2e-9:
        raise AssertionError("tetrahedral map validation failed")
    if not roots:
        raise AssertionError("fixed-point search found nothing")
    print("FIXED-POINT AND BASIN CENSUS COMPLETE")


if __name__ == "__main__":
    main()
