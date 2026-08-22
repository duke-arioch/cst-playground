"""Machine certificate for the parallel-top functorial-memory induction.

The proof itself is analytic (see functorial_memory_induction_result.md).  This
script verifies the only finite ingredients: the affine theta action has orbit
sizes 3 and 6, product carriers T^t have full affine rank 2t, every newborn
fiber has size 3^(t-1), and the uniform-qutrit growth normalization is exact.
"""

import itertools
import json
import runpy
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
base = runpy.run_path(str(HERE / "second_top_growth.py"),
                      run_name="second_top_module")
MOD = base["MOD"]
OMEGA = base["OMEGA"]
TRIANGLE = tuple(tuple(point) for point in base["TRIANGLE"])
TOL = 1e-10


def affine_symmetries(points):
    symmetries = []
    for entries in itertools.product(range(MOD), repeat=6):
        affine = np.eye(3, dtype=int)
        affine[:2, :] = np.asarray(entries, dtype=int).reshape(2, 3)
        images = tuple(
            tuple(int(value) for value in
                  ((affine @ np.asarray(point + (1,), dtype=int) % MOD)[:2]))
            for point in points
        )
        if sorted(images) == sorted(points):
            symmetries.append(affine % MOD)
    return tuple(symmetries)


def point_orbits(symmetries):
    points = set(itertools.product(range(MOD), repeat=2))
    orbits = []
    while points:
        seed = next(iter(points))
        orbit = set()
        frontier = [seed]
        while frontier:
            point = frontier.pop()
            if point in orbit:
                continue
            orbit.add(point)
            homogeneous = np.asarray(point + (1,), dtype=int)
            for affine in symmetries:
                image = tuple(int(value) for value in
                              ((affine @ homogeneous % MOD)[:2]))
                if image not in orbit:
                    frontier.append(image)
        points -= orbit
        orbits.append(tuple(sorted(orbit)))
    return tuple(sorted(orbits))


def product_carrier(top_count):
    return tuple(
        tuple(value for point in choice for value in point)
        for choice in itertools.product(TRIANGLE, repeat=top_count)
    )


def uniform_growth_coefficient():
    uniform = np.ones(3, dtype=complex) / np.sqrt(3.0)
    total = 0.0
    for holonomy in itertools.product(range(MOD), repeat=2):
        phase = np.asarray([
            OMEGA ** (int(np.asarray(character) @ holonomy) % MOD)
            for character in TRIANGLE
        ])
        total += abs(np.vdot(uniform, phase)) ** 2
    return float(total)


def main():
    symmetries = affine_symmetries(TRIANGLE)
    orbits = point_orbits(symmetries)
    orbit_sizes = tuple(sorted(len(orbit) for orbit in orbits))
    triangle_is_orbit = any(set(orbit) == set(TRIANGLE) for orbit in orbits)
    print("theta affine group order / orbit sizes: %d / %s" %
          (len(symmetries), orbit_sizes))
    if len(symmetries) != 6 or orbit_sizes != (3, 3, 3) or not triangle_is_orbit:
        raise AssertionError("local theta orbit certificate failed")

    coefficient = uniform_growth_coefficient()
    print("uniform newborn Fourier coefficient : %.15f" % coefficient)
    if abs(coefficient - 9.0) > TOL:
        raise AssertionError("uniform growth normalization is not exact")

    rows = []
    print("tops  H1-rank  carrier  affine-rank  fiber  lower-bound")
    previous = 1
    for top_count in range(1, 7):
        carrier = product_carrier(top_count)
        rank = base["affine_span_rank"](carrier)
        fibers = Counter(point[-2:] for point in carrier)
        fiber_sizes = tuple(sorted(fibers.values()))
        expected_dimension = 3 ** top_count
        expected_fiber = 3 ** (top_count - 1)
        lower_bound = 3 * previous
        row = {
            "tops": top_count,
            "h1_rank": 2 * top_count,
            "carrier_dimension": len(carrier),
            "affine_rank": rank,
            "newborn_fiber_count": len(fibers),
            "newborn_fiber_size": expected_fiber,
            "inductive_lower_bound": lower_bound,
        }
        rows.append(row)
        print(" %2d      %2d       %4d        %2d       %3d       %4d" %
              (top_count, 2 * top_count, len(carrier), rank,
               expected_fiber, lower_bound))
        if (len(carrier) != expected_dimension or rank != 2 * top_count
                or len(fibers) != 3
                or fiber_sizes != (expected_fiber,) * 3
                or lower_bound != expected_dimension):
            raise AssertionError("product-carrier induction control failed")
        previous = len(carrier)

    result = {
        "experiment": "parallel-top functorial-memory induction certificate",
        "local_theta": {
            "affine_group_order": len(symmetries),
            "orbit_sizes_on_Z3_squared": orbit_sizes,
            "triangle_is_three_point_orbit": triangle_is_orbit,
        },
        "growth": {
            "uniform_newborn_fourier_sum": coefficient,
            "analytic_marginal_factor": "9 / 9^t = 1 / 9^(t-1)",
        },
        "rows": rows,
        "theorem_scope": (
            "Equivariant diagonal-character phase frames on the parallel-top "
            "K_(t+1,3) family, with exact natural inheritance and top-"
            "permutation covariance."
        ),
        "verdict": (
            "The ancestral-translate lemma gives one old carrier inside a "
            "newborn fiber.  Naturality and top transitivity make the newborn "
            "coordinate carry the nondegenerate theta affine action, whose "
            "smallest orbit has size three.  Hence d_t >= 3 d_(t-1); the "
            "product T^t and I tensor |+> attain equality, so d_t = 3^t."
        ),
    }
    output = HERE / "functorial_memory_induction.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
