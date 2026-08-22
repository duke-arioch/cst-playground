"""Third legal top: exact affine-cocycle and functorial-memory test.

The new Hasse graph is K_(4,3), with three maximal tops above the same three
middle events.  Its Z3 cycle space has dimension six.  We test whether causal
covariance plus exact inheritance of the two-top M9 phase frame forces the
three-qutrit M27 character carrier.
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
TRIANGLE = base["TRIANGLE"]
TOL = 1e-10
PRODUCT9 = tuple(tuple(first + second)
                 for first in TRIANGLE for second in TRIANGLE)
PRODUCT9_TRANSLATES = tuple(
    frozenset(
        tuple((np.asarray(point, dtype=int) + np.asarray(shift, dtype=int)) % MOD)
        for point in PRODUCT9
    )
    for shift in itertools.product(range(MOD), repeat=4)
)


def block_diagonal(*blocks):
    size = sum(block.shape[0] for block in blocks)
    result = np.zeros((size, size), dtype=int)
    cursor = 0
    for block in blocks:
        width = block.shape[0]
        result[cursor:cursor + width, cursor:cursor + width] = block
        cursor += width
    return result % MOD


def block_permutation(permutation, block_size=2):
    count = len(permutation)
    result = np.zeros((count * block_size, count * block_size), dtype=int)
    identity = np.eye(block_size, dtype=int)
    for old, new in enumerate(permutation):
        result[new * block_size:(new + 1) * block_size,
               old * block_size:(old + 1) * block_size] = identity
    return result


def generator_linears(top_count):
    middle_r4 = base["mod_inverse"](
        base["induced_h1"]((1, 2, 0), False)
    )
    middle_s4 = base["mod_inverse"](
        base["induced_h1"]((1, 0, 2), False)
    )
    r2 = middle_r4[:2, :2]
    s2 = middle_s4[:2, :2]
    middle_r = block_diagonal(*(r2 for _ in range(top_count)))
    middle_s = block_diagonal(*(s2 for _ in range(top_count)))
    if top_count == 2:
        return (middle_r, middle_s,
                block_permutation((1, 0)))
    if top_count == 3:
        return (middle_r, middle_s,
                block_permutation((1, 2, 0)),
                block_permutation((1, 0, 2)))
    raise ValueError("control supports two or three tops")


def inverse_affine(linear, translation):
    inverse = base["mod_inverse"](linear)
    return inverse, (-inverse @ translation) % MOD


def compose_affine(left, right):
    left_linear, left_translation = left
    right_linear, right_translation = right
    return (left_linear @ right_linear % MOD,
            (left_linear @ right_translation + left_translation) % MOD)


def relation_translation(linears, translations, word):
    dimension = linears[0].shape[0]
    result = (np.eye(dimension, dtype=int), np.zeros(dimension, dtype=int))
    for generator, exponent in word:
        item = (linears[generator], translations[generator])
        if exponent == -1:
            item = inverse_affine(*item)
        result = compose_affine(result, item)
    if not np.array_equal(result[0] % MOD, np.eye(dimension, dtype=int)):
        raise AssertionError("declared relator has nontrivial linear part")
    return result[1] % MOD


def group_relators(top_count):
    # r^3=s^2=srsr=e for each S3 factor; distinct factors commute.
    middle = (
        ((0, 1), (0, 1), (0, 1)),
        ((1, 1), (1, 1)),
        ((1, 1), (0, 1), (1, 1), (0, 1)),
    )
    if top_count == 2:
        top = (((2, 1), (2, 1)),)
        commutators = tuple(
            ((first, 1), (2, 1), (first, -1), (2, -1))
            for first in (0, 1)
        )
        return middle + top + commutators
    top = (
        ((2, 1), (2, 1), (2, 1)),
        ((3, 1), (3, 1)),
        ((3, 1), (2, 1), (3, 1), (2, 1)),
    )
    commutators = tuple(
        ((first, 1), (second, 1), (first, -1), (second, -1))
        for first in (0, 1) for second in (2, 3)
    )
    return middle + top + commutators


def cocycle_constraint_matrix(linears, relators):
    dimension = linears[0].shape[0]
    variable_count = len(linears) * dimension
    columns = []
    for variable in range(variable_count):
        translations = [np.zeros(dimension, dtype=int) for _ in linears]
        translations[variable // dimension][variable % dimension] = 1
        columns.append(np.concatenate([
            relation_translation(linears, translations, word)
            for word in relators
        ]))
    return np.column_stack(columns) % MOD


def nullspace_mod(matrix):
    reduced = np.asarray(matrix, dtype=int).copy() % MOD
    rows, cols = reduced.shape
    pivot_columns = []
    pivot_row = 0
    for col in range(cols):
        pivot = next((row for row in range(pivot_row, rows)
                      if reduced[row, col]), None)
        if pivot is None:
            continue
        reduced[[pivot_row, pivot]] = reduced[[pivot, pivot_row]]
        reduced[pivot_row] = (reduced[pivot_row]
                              * pow(int(reduced[pivot_row, col]), -1, MOD)) % MOD
        for row in range(rows):
            if row != pivot_row and reduced[row, col]:
                reduced[row] = (reduced[row]
                                - reduced[row, col] * reduced[pivot_row]) % MOD
        pivot_columns.append(col)
        pivot_row += 1
        if pivot_row == rows:
            break
    free_columns = [col for col in range(cols) if col not in pivot_columns]
    basis_vectors = []
    for free in free_columns:
        vector = np.zeros(cols, dtype=int)
        vector[free] = 1
        for row, pivot in enumerate(pivot_columns):
            vector[pivot] = (-reduced[row, free]) % MOD
        basis_vectors.append(vector)
    return np.column_stack(basis_vectors) if basis_vectors else np.zeros((cols, 0), int)


def affine_generators(linears, cocycle_vector):
    dimension = linears[0].shape[0]
    result = []
    for index, linear in enumerate(linears):
        affine = np.eye(dimension + 1, dtype=int)
        affine[:dimension, :dimension] = linear
        affine[:dimension, dimension] = \
            cocycle_vector[index * dimension:(index + 1) * dimension]
        result.append(affine % MOD)
    return tuple(result)


def point_orbits(dimension, affine_generators_):
    points = tuple(itertools.product(range(MOD), repeat=dimension))
    unseen = set(points)
    orbits = []
    while unseen:
        seed = next(iter(unseen))
        orbit = {seed}
        frontier = [seed]
        while frontier:
            point = frontier.pop()
            homogeneous = np.asarray(point + (1,), dtype=int)
            for generator in affine_generators_:
                image = tuple(int(value) for value in
                              ((generator @ homogeneous % MOD)[:-1]))
                if image not in orbit:
                    orbit.add(image)
                    frontier.append(image)
        unseen -= orbit
        orbits.append(tuple(sorted(orbit)))
    return tuple(sorted(orbits))


def enumerate_cocycles(top_count):
    linears = generator_linears(top_count)
    constraints = cocycle_constraint_matrix(linears, group_relators(top_count))
    null_basis = nullspace_mod(constraints)
    solutions = []
    for coefficients in itertools.product(range(MOD), repeat=null_basis.shape[1]):
        vector = (null_basis @ np.asarray(coefficients, dtype=int)) % MOD
        solutions.append(vector)
    return linears, constraints, null_basis, tuple(solutions)


def fiber_maxima(points, top_count=3):
    return tuple(
        max(Counter(tuple(point[2 * block:2 * block + 2])
                    for point in points).values())
        for block in range(top_count)
    )


def subset_unions(orbits, maximum_size):
    eligible = tuple(orbit for orbit in orbits if len(orbit) <= maximum_size)

    def recurse(index, total, chosen):
        if chosen:
            yield chosen
        for next_index in range(index, len(eligible)):
            orbit = eligible[next_index]
            if total + len(orbit) <= maximum_size:
                yield from recurse(next_index + 1, total + len(orbit),
                                   chosen + (orbit,))

    yield from recurse(0, 0, ())


INPUT_M9_MULTIPLICITIES = {
    "trivial_even": (2, 1),
    "trivial_odd": (0, 1),
    "sign_even": (0, 1),
    "sign_odd": (1, 1),
    "standard_even": (2, 2),
    "standard_odd": (1, 2),
}


def affine_power(matrix, power):
    result = np.eye(matrix.shape[0], dtype=int)
    for _ in range(power):
        result = result @ matrix % MOD
    return result


def stem_irrep_multiplicities(points, generators):
    r, s, top_swap = generators[0], generators[1], generators[3]
    identity = np.eye(r.shape[0], dtype=int)
    s3_elements = (
        (identity, "identity"),
        (r, "cycle"),
        (r @ r % MOD, "cycle"),
        (s, "transposition"),
        (s @ r % MOD, "transposition"),
        (s @ r @ r % MOD, "transposition"),
    )
    characters = {
        "trivial": {"identity": 1, "cycle": 1, "transposition": 1},
        "sign": {"identity": 1, "cycle": 1, "transposition": -1},
        "standard": {"identity": 2, "cycle": -1, "transposition": 0},
    }
    dimensions = {"trivial": 1, "sign": 1, "standard": 2}
    point_arrays = tuple(np.asarray(point + (1,), dtype=int) for point in points)
    fixed_counts = {}
    for index, (matrix, _class_name) in enumerate(s3_elements):
        for swap_power in (0, 1):
            action = matrix @ (top_swap if swap_power else identity) % MOD
            fixed_counts[(index, swap_power)] = sum(
                np.array_equal((action @ point % MOD)[:-1], point[:-1])
                for point in point_arrays
            )
    multiplicities = {}
    for s3_name, character in characters.items():
        for parity_name, parity in (("even", 1), ("odd", -1)):
            total = 0
            for index, (matrix, class_name) in enumerate(s3_elements):
                for swap_power in (0, 1):
                    total += (fixed_counts[(index, swap_power)]
                              * character[class_name] * (parity ** swap_power))
            key = "%s_%s" % (s3_name, parity_name)
            multiplicities[key] = (int(round(total / 12.0)), dimensions[s3_name])
    return multiplicities


def stem_actions(generators):
    r, s, top_swap = generators[0], generators[1], generators[3]
    identity = np.eye(r.shape[0], dtype=int)
    s3_elements = (
        (identity, "identity"),
        (r, "cycle"),
        (r @ r % MOD, "cycle"),
        (s, "transposition"),
        (s @ r % MOD, "transposition"),
        (s @ r @ r % MOD, "transposition"),
    )
    return tuple(
        (matrix @ (top_swap if swap_power else identity) % MOD,
         class_name, swap_power)
        for matrix, class_name in s3_elements
        for swap_power in (0, 1)
    )


def fixed_signature(points, actions):
    point_arrays = tuple(np.asarray(point + (1,), dtype=int) for point in points)
    return tuple(
        sum(np.array_equal((action @ point % MOD)[:-1], point[:-1])
            for point in point_arrays)
        for action, _class_name, _swap_power in actions
    )


def multiplicities_from_signature(signature, actions):
    characters = {
        "trivial": {"identity": 1, "cycle": 1, "transposition": 1},
        "sign": {"identity": 1, "cycle": 1, "transposition": -1},
        "standard": {"identity": 2, "cycle": -1, "transposition": 0},
    }
    dimensions = {"trivial": 1, "sign": 1, "standard": 2}
    result = {}
    for s3_name, character in characters.items():
        for parity_name, parity in (("even", 1), ("odd", -1)):
            total = sum(
                fixed * character[class_name] * (parity ** swap_power)
                for fixed, (_action, class_name, swap_power)
                in zip(signature, actions)
            )
            result["%s_%s" % (s3_name, parity_name)] = (
                int(round(total / 12.0)), dimensions[s3_name]
            )
    return result


def maximum_stem_intertwiner_rank(points, generators):
    output = stem_irrep_multiplicities(points, generators)
    maximum = sum(
        dimension * min(input_multiplicity, output[key][0])
        for key, (input_multiplicity, dimension) in INPUT_M9_MULTIPLICITIES.items()
    )
    return maximum, output


def ancestral_translate_copies(points, newborn_block=2):
    fibers = {}
    start = 2 * newborn_block
    for point in points:
        newborn = tuple(point[start:start + 2])
        old = tuple(point[:start] + point[start + 2:])
        fibers.setdefault(newborn, set()).add(old)
    copies = []
    for newborn, old_characters in fibers.items():
        if len(old_characters) < 9:
            continue
        for index, translate in enumerate(PRODUCT9_TRANSLATES):
            if translate <= old_characters:
                copies.append((newborn, index))
    return tuple(copies)


def functorial_union_census(partitions, maximum_size=27):
    rows = {
        dimension: {
            "invariant_unions": 0,
            "fiber_eligible": 0,
            "full_rank_and_fiber_eligible": 0,
            "stem_isometry_eligible": 0,
            "ancestral_translate_eligible": 0,
        }
        for dimension in range(1, maximum_size + 1)
    }
    first_candidate = None
    first_isometry_candidate = None
    first_translate_candidate = None
    irrep_signature_counts = Counter()
    for generators, orbits in partitions:
        actions = stem_actions(generators)
        orbit_signatures = {
            orbit: fixed_signature(orbit, actions) for orbit in orbits
        }
        for chosen_orbits in subset_unions(orbits, maximum_size):
            points = tuple(point for orbit in chosen_orbits for point in orbit)
            dimension = len(points)
            rows[dimension]["invariant_unions"] += 1
            if dimension < 9:
                continue
            maxima = fiber_maxima(points)
            if min(maxima) < 9:
                continue
            rows[dimension]["fiber_eligible"] += 1
            rank = base["affine_span_rank"](points)
            if rank != 6:
                continue
            rows[dimension]["full_rank_and_fiber_eligible"] += 1
            if (first_candidate is None
                    or dimension < first_candidate["dimension"]):
                first_candidate = {
                    "dimension": dimension,
                    "fiber_maxima": maxima,
                    "points": points,
                }
            translate_copies = ancestral_translate_copies(points)
            if not translate_copies:
                continue
            rows[dimension]["ancestral_translate_eligible"] += 1
            if (first_translate_candidate is None
                    or dimension < first_translate_candidate["dimension"]):
                first_translate_candidate = {
                    "dimension": dimension,
                    "fiber_maxima": maxima,
                    "ancestral_translate_copies": translate_copies,
                    "points": points,
                }
            signature_sum = tuple(
                sum(orbit_signatures[orbit][index] for orbit in chosen_orbits)
                for index in range(12)
            )
            multiplicities = multiplicities_from_signature(signature_sum, actions)
            maximum_rank = sum(
                irrep_dimension * min(input_multiplicity,
                                      multiplicities[key][0])
                for key, (input_multiplicity, irrep_dimension)
                in INPUT_M9_MULTIPLICITIES.items()
            )
            signature = tuple(sorted(
                (key, value[0]) for key, value in multiplicities.items()
            ))
            irrep_signature_counts[(dimension, maximum_rank, signature)] += 1
            if maximum_rank < 9:
                continue
            rows[dimension]["stem_isometry_eligible"] += 1
            if (first_isometry_candidate is None
                    or dimension < first_isometry_candidate["dimension"]):
                first_isometry_candidate = {
                    "dimension": dimension,
                    "fiber_maxima": maxima,
                    "maximum_stem_intertwiner_rank": maximum_rank,
                    "stem_irrep_multiplicities": multiplicities,
                    "points": points,
                }
    return (rows, first_candidate, first_translate_candidate,
            first_isometry_candidate,
            irrep_signature_counts)


def carrier_invariant(points, generators):
    point_set = set(points)
    for generator in generators:
        for point in points:
            homogeneous = np.asarray(point + (1,), dtype=int)
            image = tuple(int(value) for value in
                          ((generator @ homogeneous % MOD)[:-1]))
            if image not in point_set:
                return False
    return True


def phase_frame(characters, coordinate_count):
    dimension = len(characters)
    labels = tuple(itertools.product(range(MOD), repeat=coordinate_count))
    fiducial = np.ones(dimension, dtype=complex) / np.sqrt(dimension)
    endpoints = []
    for holonomy in labels:
        phases = np.asarray([
            base["OMEGA"] ** (int(np.asarray(character) @ holonomy) % MOD)
            for character in characters
        ])
        state = phases * fiducial
        endpoints.append(dimension / len(labels) * np.outer(state, state.conj()))
    return labels, tuple(endpoints)


def product_m27_control(partitions):
    product27 = tuple(tuple(first + second + third)
                      for first in TRIANGLE
                      for second in TRIANGLE
                      for third in TRIANGLE)
    product9 = tuple(tuple(first + second)
                     for first in TRIANGLE for second in TRIANGLE)
    invariant_lifts = sum(
        carrier_invariant(product27, generators)
        for generators, _orbits in partitions
    )
    labels27, endpoints27 = phase_frame(product27, 6)
    labels9, endpoints9 = phase_frame(product9, 4)
    newborn = np.ones(3, dtype=complex) / np.sqrt(3.0)
    embedding = np.kron(np.eye(9), newborn.reshape(3, 1))
    isometry = base["max_abs"](embedding.conj().T @ embedding - np.eye(9))
    marginal_residual = 0.0
    for old_label, old_effect in zip(labels9, endpoints9):
        marginal = sum(
            embedding.conj().T @ effect @ embedding
            for label, effect in zip(labels27, endpoints27)
            if label[:4] == old_label
        )
        marginal_residual = max(
            marginal_residual, base["max_abs"](marginal - old_effect)
        )
    swap_residual = 0.0
    for first, second in ((0, 1), (1, 2), (0, 2)):
        swap = np.zeros((27, 27), dtype=complex)
        for indices in itertools.product(range(3), repeat=3):
            target = list(indices)
            target[first], target[second] = target[second], target[first]
            old = 9 * indices[0] + 3 * indices[1] + indices[2]
            new = 9 * target[0] + 3 * target[1] + target[2]
            swap[new, old] = 1.0
        swap_residual = max(
            swap_residual,
            base["max_abs"]((swap @ embedding).conj().T @
                            (swap @ embedding) - np.eye(9)),
        )
    return {
        "dimension": 27,
        "affine_rank": base["affine_span_rank"](product27),
        "fiber_maxima": fiber_maxima(product27),
        "invariant_affine_lifts": invariant_lifts,
        "embedding_isometry_residual": isometry,
        "old_m9_marginal_residual": marginal_residual,
        "top_swap_history_isometry_residual": swap_residual,
    }


def main():
    print("=== affine-cocycle controls ===")
    controls = {}
    for top_count in (2, 3):
        linears, constraints, null_basis, cocycles = enumerate_cocycles(top_count)
        print("tops=%d variables/rank/nullity/cocycles: %d / %d / %d / %d" %
              (top_count, constraints.shape[1], base["mod_rank"](constraints),
               null_basis.shape[1], len(cocycles)))
        controls[top_count] = (linears, null_basis, cocycles)
    if len(controls[2][2]) != 81:
        raise AssertionError("two-top cocycle control does not reproduce 81 lifts")

    print("\n=== three-top orbit census ===")
    linears3, _basis3, cocycles3 = controls[3]
    spectra = Counter()
    partitions = {}
    for cocycle in cocycles3:
        generators = affine_generators(linears3, cocycle)
        orbits = point_orbits(6, generators)
        spectrum = tuple(sorted(len(orbit) for orbit in orbits))
        spectra[spectrum] += 1
        partitions.setdefault(orbits, (generators, orbits))
    print("cocycles / distinct orbit partitions / spectra: %d / %d / %d" %
          (len(cocycles3), len(partitions), len(spectra)))
    for spectrum, count in sorted(spectra.items()):
        print("  %d lifts: %s" % (count, tuple(sorted(Counter(spectrum).items()))))

    partition_values = tuple(partitions.values())
    print("\n=== exact invariant-union and fiber census through M27 ===")
    (union_rows, first_candidate, first_translate_candidate,
     first_isometry_candidate,
     irrep_signature_counts) = functorial_union_census(partition_values, 27)
    for dimension in range(9, 28):
        row = union_rows[dimension]
        print("M%02d unions/fiber/fullrank/translate/stem: %d / %d / %d / %d / %d" %
              (dimension, row["invariant_unions"], row["fiber_eligible"],
               row["full_rank_and_fiber_eligible"],
               row["ancestral_translate_eligible"],
               row["stem_isometry_eligible"]))
    if first_candidate is None:
        print("first full-rank fiber-eligible carrier: none through M27")
    else:
        print("first full-rank fiber-eligible carrier: M%d fibers=%s" %
              (first_candidate["dimension"], first_candidate["fiber_maxima"]))
    if first_translate_candidate is None:
        print("first ancestral-translate carrier: none through M27")
    else:
        print("first ancestral-translate carrier: M%d copies=%s" %
              (first_translate_candidate["dimension"],
               first_translate_candidate["ancestral_translate_copies"]))
    if first_isometry_candidate is None:
        print("first stem-isometry-eligible carrier: none through M27")
    else:
        print("first stem-isometry-eligible carrier: M%d fibers=%s rank=%d" %
              (first_isometry_candidate["dimension"],
               first_isometry_candidate["fiber_maxima"],
               first_isometry_candidate["maximum_stem_intertwiner_rank"]))

    print("\n=== product M27 growth control ===")
    product_control = product_m27_control(partition_values)
    for key, value in product_control.items():
        print("%-38s: %s" % (key, value))
    if (product_control["affine_rank"] != 6
            or min(product_control["fiber_maxima"]) != 9
            or product_control["invariant_affine_lifts"] == 0
            or max(product_control["embedding_isometry_residual"],
                   product_control["old_m9_marginal_residual"],
                   product_control["top_swap_history_isometry_residual"]) > TOL):
        raise AssertionError("product M27 positive control failed")

    result = {
        "experiment": "third legal top functorial character memory",
        "geometry": {
            "hasse_graph": "K_(4,3)",
            "legal_maximal_event": True,
            "h1_before": 4,
            "h1_after": 6,
            "causal_automorphism_group": "S3(middles) x S3(tops)",
        },
        "cocycle_control": {
            "two_top_cocycles": len(controls[2][2]),
            "three_top_nullity": controls[3][1].shape[1],
            "three_top_cocycles": len(cocycles3),
            "three_top_orbit_partitions": len(partitions),
            "orbit_size_spectra": [
                {"multiplicity": count, "sizes": spectrum}
                for spectrum, count in sorted(spectra.items())
            ],
        },
        "invariant_union_census": {
            str(dimension): row for dimension, row in union_rows.items()
        },
        "first_full_rank_fiber_eligible_carrier": first_candidate,
        "first_ancestral_translate_carrier": first_translate_candidate,
        "first_stem_isometry_eligible_carrier": first_isometry_candidate,
        "stem_irrep_signature_counts": [
            {
                "dimension": key[0],
                "maximum_rank": key[1],
                "multiplicities": dict(key[2]),
                "count": count,
            }
            for key, count in sorted(irrep_signature_counts.items())
        ],
        "product_m27_control": product_control,
    }
    output = HERE / "third_top_functorial_memory.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
