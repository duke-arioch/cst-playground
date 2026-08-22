"""Exact-marginal search for the unique M18 third-top carrier class.

The marginal rank argument forces the M9 image into the 12-dimensional fiber
whose newborn character is zero.  We solve only inside that forced fiber and
impose covariance under the old two-top stabilizer S3(middles) x S2(tops).
"""

import itertools
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
model = runpy.run_path(str(HERE / "third_top_functorial_memory.py"),
                       run_name="third_top_module")
base = model["base"]
MOD = model["MOD"]
OMEGA = base["OMEGA"]
TRIANGLE = model["TRIANGLE"]

LOCAL6 = ((0, 1), (0, 2), (1, 0), (1, 1), (2, 0), (2, 2))


def axis_carrier(top_count):
    points = []
    for block in range(top_count):
        for local in LOCAL6:
            point = [0] * (2 * top_count)
            point[2 * block:2 * block + 2] = local
            points.append(tuple(point))
    return tuple(points)


def permutation_operator(permutation):
    result = np.zeros((len(permutation), len(permutation)), dtype=complex)
    for old, new in enumerate(permutation):
        result[new, old] = 1.0
    return result


def linear_permutation(points, linear):
    lookup = {point: index for index, point in enumerate(points)}
    return tuple(
        lookup[tuple(int(value) for value in
                     (linear @ np.asarray(point, dtype=int) % MOD))]
        for point in points
    )


def input_m9_generators():
    pairs = tuple(itertools.product(range(3), repeat=2))
    result = []
    for permutation in ((1, 2, 0), (1, 0, 2)):
        induced = tuple(pairs.index((permutation[first], permutation[second]))
                        for first, second in pairs)
        result.append(permutation_operator(induced))
    swap = tuple(pairs.index((second, first)) for first, second in pairs)
    result.append(permutation_operator(swap))
    return tuple(result)


def intertwiner_basis(output_generators, input_generators):
    output_dimension = output_generators[0].shape[0]
    columns = []
    units = []
    for row in range(output_dimension):
        for col in range(9):
            unit = np.zeros((output_dimension, 9), dtype=complex)
            unit[row, col] = 1.0
            units.append(unit)
            columns.append(np.concatenate([
                (out @ unit - unit @ inp).reshape(-1)
                for out, inp in zip(output_generators, input_generators)
            ]))
    operator = np.column_stack(columns)
    _u, singular, vh = np.linalg.svd(operator)
    null_vectors = vh.conj().T[:, np.sum(singular > 1e-10):]
    return tuple(
        sum((coefficient * unit for coefficient, unit in zip(vector, units)),
            np.zeros((output_dimension, 9), dtype=complex))
        for vector in null_vectors.T
    )


def phase_vectors(characters, coordinate_count):
    labels = tuple(itertools.product(range(MOD), repeat=coordinate_count))
    vectors = tuple(np.asarray([
        OMEGA ** (int(np.asarray(character) @ label) % MOD)
        for character in characters
    ], dtype=complex) for label in labels)
    return labels, vectors


def irrep_multiplicities(generators):
    r, s, top_swap = generators
    identity = np.eye(r.shape[0], dtype=complex)
    s3_elements = (
        (identity, "identity"),
        (r, "cycle"),
        (r @ r, "cycle"),
        (s, "transposition"),
        (s @ r, "transposition"),
        (s @ r @ r, "transposition"),
    )
    s3_characters = {
        "trivial": {"identity": 1, "cycle": 1, "transposition": 1},
        "sign": {"identity": 1, "cycle": 1, "transposition": -1},
        "standard": {"identity": 2, "cycle": -1, "transposition": 0},
    }
    dimensions = {"trivial": 1, "sign": 1, "standard": 2}
    multiplicities = {}
    for s3_name, character in s3_characters.items():
        for parity_name, parity in (("even", 1), ("odd", -1)):
            total = 0.0
            for s3_matrix, class_name in s3_elements:
                for swap_power in (0, 1):
                    representation = s3_matrix @ (top_swap if swap_power else identity)
                    irrep_character = character[class_name] * (parity ** swap_power)
                    total += np.trace(representation).real * irrep_character
            multiplicity = int(round(total / 12.0))
            key = "%s_%s" % (s3_name, parity_name)
            multiplicities[key] = {
                "multiplicity": multiplicity,
                "irrep_dimension": dimensions[s3_name],
            }
    return multiplicities


def main():
    carrier18 = axis_carrier(3)
    fiber12 = tuple(point[:4] for point in carrier18 if point[4:] == (0, 0))
    product9 = tuple(tuple(first + second)
                     for first in TRIANGLE for second in TRIANGLE)
    linears = model["generator_linears"](3)
    output_generators = tuple(
        permutation_operator(linear_permutation(carrier18, linears[index]))
        for index in (0, 1, 3)
    )
    # Restrict the output permutations to the forced 12-state zero-newborn
    # fiber (the first twelve coordinates of the axis carrier ordering).
    output_generators = tuple(operator[:12, :12]
                              for operator in output_generators)
    input_generators = input_m9_generators()
    basis = intertwiner_basis(output_generators, input_generators)
    print("forced fiber / intertwiner complex dimension: 12 / %d" % len(basis))

    input_multiplicities = irrep_multiplicities(input_generators)
    output_multiplicities = irrep_multiplicities(output_generators)
    maximum_rank = sum(
        item["irrep_dimension"] * min(
            item["multiplicity"], output_multiplicities[key]["multiplicity"]
        )
        for key, item in input_multiplicities.items()
    )
    print("input irrep multiplicities ", input_multiplicities)
    print("output irrep multiplicities", output_multiplicities)
    print("maximum equivariant rank     ", maximum_rank)

    labels, vectors12 = phase_vectors(fiber12, 4)
    old_labels, vectors9 = phase_vectors(product9, 4)
    if labels != old_labels:
        raise AssertionError("phase labels disagree")

    # Numerical rank control over generic intertwiners.
    rng = np.random.default_rng(1729)
    sampled_ranks = []
    for _sample in range(100):
        coefficients = (rng.normal(size=len(basis))
                        + 1j * rng.normal(size=len(basis)))
        item = sum((coefficient * matrix
                    for coefficient, matrix in zip(coefficients, basis)),
                   np.zeros((12, 9), dtype=complex))
        sampled_ranks.append(int(np.linalg.matrix_rank(item, tol=1e-10)))
    print("sampled intertwiner rank histogram", dict(sorted(
        (rank, sampled_ranks.count(rank)) for rank in set(sampled_ranks)
    )))
    if max(sampled_ranks) != maximum_rank:
        raise AssertionError("generic-rank control disagrees with irrep bound")
    if maximum_rank >= 9:
        raise AssertionError("M18 unexpectedly admits an equivariant isometry")

    result = {
        "experiment": "unique M18 third-top inheritance obstruction",
        "forced_zero_newborn_fiber_dimension": 12,
        "intertwiner_complex_dimension": len(basis),
        "input_irrep_multiplicities": input_multiplicities,
        "output_irrep_multiplicities": output_multiplicities,
        "maximum_equivariant_rank": maximum_rank,
        "sampled_rank_histogram": {
            str(rank): sampled_ranks.count(rank) for rank in set(sampled_ranks)
        },
        "verdict": (
            "Exact rank-one POVM inheritance forces the M9 image into the "
            "12-state zero-newborn fiber.  The old-stem stabilizer "
            "S3 x S2 representation on that fiber lacks one ancestral irrep, "
            "so every equivariant intertwiner has rank below nine and no "
            "isometric growth map exists."
        ),
    }
    output = HERE / "third_top_m18_inheritance.json"
    output.write_text(__import__("json").dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
