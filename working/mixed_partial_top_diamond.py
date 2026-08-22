"""Mixed legal-growth diamond: one full and one partial future top.

The full top is above all three middle events; the partial top is above only
the first two.  They are incomparable and may be born in either order.  This
script derives the cycle coordinates, classifies small covariant character
carriers, and tests whether exact ancestral marginals and the growth square can
be satisfied simultaneously.
"""

import itertools
import json
import runpy
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares


HERE = Path(__file__).resolve().parent
base = runpy.run_path(str(HERE / "second_top_growth.py"),
                      run_name="second_top_module")
MOD = base["MOD"]
TRIANGLE = tuple(tuple(point) for point in base["TRIANGLE"])
PAIR = ((0,), (1,))
TOL = 1e-10


def oriented_incidence():
    # vertices: bottom, m0, m1, m2, full, partial
    # edges: bottom->mi (0:3), mi->full (3:6), m0/m1->partial (6:8)
    incidence = np.zeros((6, 8), dtype=int)
    edges = ((0, 1), (0, 2), (0, 3),
             (1, 4), (2, 4), (3, 4),
             (1, 5), (2, 5))
    for column, (source, target) in enumerate(edges):
        incidence[source, column] = -1
        incidence[target, column] = 1
    return incidence % MOD


def cycle_basis():
    cycles = np.zeros((8, 3), dtype=int)
    cycles[[0, 3], 0] = 1
    cycles[[1, 4], 0] = -1
    # Match the established theta basis: branch 0-1, then branch 1-2.
    cycles[[1, 4], 1] = 1
    cycles[[2, 5], 1] = -1
    cycles[[0, 6], 2] = 1
    cycles[[1, 7], 2] = -1
    return cycles % MOD


def edge_swap_operator():
    # Swap m0 and m1; all other events are fixed.
    permutation = (1, 0, 2, 4, 3, 5, 7, 6)
    operator = np.zeros((8, 8), dtype=int)
    for old, new in enumerate(permutation):
        operator[new, old] = 1
    return operator


def cycle_coordinates(vector, cycles):
    for coordinates in itertools.product(range(MOD), repeat=3):
        if np.array_equal(cycles @ np.asarray(coordinates) % MOD,
                          np.asarray(vector) % MOD):
            return np.asarray(coordinates, dtype=int)
    raise AssertionError("edge vector is outside the displayed cycle space")


def induced_cycle_action(cycles):
    edge_action = edge_swap_operator()
    return np.column_stack([
        cycle_coordinates(edge_action @ cycles[:, column], cycles)
        for column in range(3)
    ]) % MOD


def affine_matrix(linear, translation):
    result = np.eye(4, dtype=int)
    result[:3, :3] = linear
    result[:3, 3] = translation
    return result % MOD


def point_orbits(affine):
    unseen = set(itertools.product(range(MOD), repeat=3))
    orbits = []
    while unseen:
        seed = next(iter(unseen))
        image = seed
        orbit = set()
        while image not in orbit:
            orbit.add(image)
            homogeneous = np.asarray(image + (1,), dtype=int)
            image = tuple(int(value) for value in
                          ((affine @ homogeneous % MOD)[:3]))
        unseen -= orbit
        orbits.append(tuple(sorted(orbit)))
    return tuple(sorted(orbits))


def canonical(points, linear):
    candidates = []
    for transform in (np.eye(3, dtype=int), linear):
        transformed = tuple(
            tuple(int(value) for value in
                  (transform @ np.asarray(point, dtype=int) % MOD))
            for point in points
        )
        for origin in transformed:
            candidates.append(tuple(sorted(
                tuple(int(value) for value in
                      ((np.asarray(point) - np.asarray(origin)) % MOD))
                for point in transformed
            )))
    return min(candidates)


def translated_copies(points):
    horizontal = []
    vertical = []
    for newborn in range(MOD):
        fiber = {point[:2] for point in points if point[2] == newborn}
        for shift in itertools.product(range(MOD), repeat=2):
            translate = {
                tuple((np.asarray(point) + np.asarray(shift)) % MOD)
                for point in TRIANGLE
            }
            if translate <= fiber:
                horizontal.append((newborn, shift))
    for newborn in itertools.product(range(MOD), repeat=2):
        fiber = {point[2] for point in points if point[:2] == newborn}
        for shift in range(MOD):
            translate = {(point[0] + shift) % MOD for point in PAIR}
            if translate <= fiber:
                vertical.append((newborn, shift))
    return tuple(horizontal), tuple(vertical)


def carrier_census(character_linear):
    identity = np.eye(4, dtype=int)
    lifts = []
    partitions = {}
    for translation in itertools.product(range(MOD), repeat=3):
        affine = affine_matrix(character_linear, translation)
        if not np.array_equal(affine @ affine % MOD, identity):
            continue
        lifts.append(affine)
        orbits = point_orbits(affine)
        partitions.setdefault(orbits, affine)

    rows = {dimension: {"invariant_unions": 0, "full_rank": 0,
                        "both_ancestries": 0, "inequivalent": {}}
            for dimension in range(3, 7)}
    for orbits, affine in partitions.items():
        for count in range(1, len(orbits) + 1):
            for choice in itertools.combinations(orbits, count):
                dimension = sum(len(orbit) for orbit in choice)
                if dimension not in rows:
                    continue
                points = tuple(point for orbit in choice for point in orbit)
                rows[dimension]["invariant_unions"] += 1
                if base["affine_span_rank"](points) != 3:
                    continue
                rows[dimension]["full_rank"] += 1
                horizontal, vertical = translated_copies(points)
                if not horizontal or not vertical:
                    continue
                rows[dimension]["both_ancestries"] += 1
                key = canonical(points, character_linear)
                rows[dimension]["inequivalent"].setdefault(key, {
                    "points": points,
                    "affine": affine,
                    "horizontal_copies": horizontal,
                    "vertical_copies": vertical,
                })
    return tuple(lifts), tuple(partitions.items()), rows


def phase_frame(characters, coordinate_count):
    dimension = len(characters)
    labels = tuple(itertools.product(range(MOD), repeat=coordinate_count))
    endpoints = []
    fiducial = np.ones(dimension, dtype=complex) / np.sqrt(dimension)
    for label in labels:
        phases = np.asarray([
            base["OMEGA"] ** (int(np.asarray(character) @ label) % MOD)
            for character in characters
        ])
        state = phases * fiducial
        endpoints.append(dimension / len(labels) * np.outer(state, state.conj()))
    return labels, tuple(endpoints)


def unsharp_family(lam, endpoints):
    dimension = endpoints[0].shape[0]
    outcome_count = len(endpoints)
    return tuple((1.0 - lam) * np.eye(dimension) / outcome_count
                 + lam * endpoint for endpoint in endpoints)


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    return ((vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T)


def growth_channel(effects, embedding, state):
    embedded = embedding @ state @ embedding.conj().T
    return sum(positive_sqrt(effect) @ embedded @ positive_sqrt(effect)
               for effect in effects)


def product_m6_test(character_linear):
    product6 = tuple(tuple(theta + pair)
                     for theta in TRIANGLE for pair in PAIR)
    labels6, endpoint6 = phase_frame(product6, 3)
    labels3, endpoint3 = phase_frame(TRIANGLE, 2)
    labels2, endpoint2 = phase_frame(PAIR, 1)

    uniform3 = np.ones(3, dtype=complex) / np.sqrt(3.0)
    uniform2 = np.ones(2, dtype=complex) / np.sqrt(2.0)
    embed_full = np.kron(np.eye(3), uniform2.reshape(2, 1))
    embed_partial = np.kron(uniform3.reshape(3, 1), np.eye(2))
    from_vacuum_full = uniform3.reshape(3, 1)
    from_vacuum_partial = uniform2.reshape(2, 1)
    composite_full = embed_full @ from_vacuum_full
    composite_partial = embed_partial @ from_vacuum_partial
    square_residual = base["max_abs"](
        np.outer(composite_full[:, 0], composite_full[:, 0].conj())
        - np.outer(composite_partial[:, 0], composite_partial[:, 0].conj())
    )

    rows = []
    for lam in np.linspace(0.0, 1.0, 101):
        effects6 = unsharp_family(float(lam), endpoint6)
        effects3 = unsharp_family(float(lam), endpoint3)
        effects2 = unsharp_family(float(lam), endpoint2)
        marginal3 = 0.0
        for label3, target in zip(labels3, effects3):
            marginal = sum(
                embed_full.conj().T @ effect @ embed_full
                for label6, effect in zip(labels6, effects6)
                if label6[:2] == label3
            )
            marginal3 = max(marginal3, base["max_abs"](marginal - target))
        marginal2 = 0.0
        for label2, target in zip(labels2, effects2):
            marginal = sum(
                embed_partial.conj().T @ effect @ embed_partial
                for label6, effect in zip(labels6, effects6)
                if label6[2:] == label2
            )
            marginal2 = max(marginal2, base["max_abs"](marginal - target))

        vacuum = np.ones((1, 1), dtype=complex)
        state3 = growth_channel(effects3, from_vacuum_full, vacuum)
        state2 = growth_channel(effects2, from_vacuum_partial, vacuum)
        final_via_full = growth_channel(effects6, embed_full, state3)
        final_via_partial = growth_channel(effects6, embed_partial, state2)
        channel_residual = base["max_abs"](final_via_full - final_via_partial)
        full_spectrum = np.sort(np.linalg.eigvalsh(final_via_full))
        partial_spectrum = np.sort(np.linalg.eigvalsh(final_via_partial))
        spectral_residual = base["max_abs"](full_spectrum - partial_spectrum)
        rows.append({
            "lambda": float(lam),
            "full_marginal_residual": marginal3,
            "partial_marginal_residual": marginal2,
            "composed_channel_residual": channel_residual,
            "unitary_equivalence_spectral_residual": spectral_residual,
            "full_purity": float(np.trace(final_via_full @ final_via_full).real),
            "partial_purity": float(
                np.trace(final_via_partial @ final_via_partial).real
            ),
            "full_trace": float(np.trace(final_via_full).real),
            "partial_trace": float(np.trace(final_via_partial).real),
        })

    best = min(rows, key=lambda row: row["composed_channel_residual"])
    endpoint_rows = [rows[0], rows[25], rows[50], rows[75], rows[100]]
    return {
        "carrier": product6,
        "canonical_carrier": canonical(product6, character_linear),
        "affine_rank": base["affine_span_rank"](product6),
        "memory_square_residual": square_residual,
        "scan": rows,
        "display_rows": endpoint_rows,
        "best_lambda": best["lambda"],
        "best_composed_channel_residual": best["composed_channel_residual"],
    }


def copy_embedding_feasibility(record, seed):
    points = record["points"]
    lookup = {point: index for index, point in enumerate(points)}
    horizontal_matrices = []
    for newborn, shift in record["horizontal_copies"]:
        matrix = np.zeros((len(points), 3), dtype=complex)
        for column, character in enumerate(TRIANGLE):
            shifted = tuple(int(value) for value in
                            ((np.asarray(character) + np.asarray(shift)) % MOD))
            matrix[lookup[shifted + (newborn,)], column] = 1.0
        horizontal_matrices.append(matrix)
    vertical_matrices = []
    for newborn, shift in record["vertical_copies"]:
        matrix = np.zeros((len(points), 2), dtype=complex)
        for column, character in enumerate(PAIR):
            shifted = (int((character[0] + shift) % MOD),)
            matrix[lookup[tuple(newborn) + shifted], column] = 1.0
        vertical_matrices.append(matrix)

    labels, endpoint = phase_frame(points, 3)
    labels3, endpoint3 = phase_frame(TRIANGLE, 2)
    labels2, endpoint2 = phase_frame(PAIR, 1)
    uniform3 = np.ones(3, dtype=complex) / np.sqrt(3.0)
    uniform2 = np.ones(2, dtype=complex) / np.sqrt(2.0)
    horizontal_count = len(horizontal_matrices)
    vertical_count = len(vertical_matrices)

    def embeddings(parameters):
        real = parameters[:horizontal_count + vertical_count]
        imag = parameters[horizontal_count + vertical_count:]
        coefficients = real + 1j * imag
        horizontal = coefficients[:horizontal_count]
        vertical = coefficients[horizontal_count:]
        embed3 = sum((coefficient * matrix
                      for coefficient, matrix in zip(horizontal,
                                                     horizontal_matrices)),
                     np.zeros((len(points), 3), dtype=complex))
        embed2 = sum((coefficient * matrix
                      for coefficient, matrix in zip(vertical,
                                                     vertical_matrices)),
                     np.zeros((len(points), 2), dtype=complex))
        return embed3, embed2

    def residual(parameters):
        embed3, embed2 = embeddings(parameters)
        matrices = [embed3.conj().T @ embed3 - np.eye(3),
                    embed2.conj().T @ embed2 - np.eye(2)]
        for label3, target in zip(labels3, endpoint3):
            marginal = sum(
                embed3.conj().T @ effect @ embed3
                for label, effect in zip(labels, endpoint)
                if label[:2] == label3
            )
            matrices.append(9.0 * (marginal - target))
        for label2, target in zip(labels2, endpoint2):
            marginal = sum(
                embed2.conj().T @ effect @ embed2
                for label, effect in zip(labels, endpoint)
                if label[2:] == label2
            )
            matrices.append(3.0 * (marginal - target))
        state3 = embed3 @ uniform3
        state2 = embed2 @ uniform2
        matrices.append(np.outer(state3, state3.conj())
                        - np.outer(state2, state2.conj()))
        flat = np.concatenate([matrix.reshape(-1) for matrix in matrices])
        return np.concatenate((flat.real, flat.imag))

    rng = np.random.default_rng(seed)
    parameter_count = 2 * (horizontal_count + vertical_count)
    fits = []
    for _start in range(12):
        initial = rng.normal(size=parameter_count)
        fit = least_squares(residual, initial, xtol=1e-13, ftol=1e-13,
                            gtol=1e-13, max_nfev=10000)
        vector = residual(fit.x)
        fits.append((np.linalg.norm(vector), np.max(np.abs(vector)), fit.x))
    best = min(fits, key=lambda item: item[0])
    embed3, embed2 = embeddings(best[2])
    return {
        "dimension": len(points),
        "horizontal_copy_count": horizontal_count,
        "vertical_copy_count": vertical_count,
        "best_residual_norm": float(best[0]),
        "best_residual_max": float(best[1]),
        "full_embedding_isometry": base["max_abs"](
            embed3.conj().T @ embed3 - np.eye(3)
        ),
        "partial_embedding_isometry": base["max_abs"](
            embed2.conj().T @ embed2 - np.eye(2)
        ),
        "passes": bool(best[1] < 1e-8),
    }


def main():
    print("=== mixed partial-top geometry ===")
    incidence = oriented_incidence()
    cycles = cycle_basis()
    cycle_residual = base["max_abs"](incidence @ cycles % MOD)
    final_rank = incidence.shape[1] - base["mod_rank"](incidence)
    full_first_rank = 6 - base["mod_rank"](incidence[:5, :6])
    partial_edges = incidence[np.ix_((0, 1, 2, 3, 5), (0, 1, 2, 6, 7))]
    partial_first_rank = partial_edges.shape[1] - base["mod_rank"](partial_edges)
    print("cycle ranks full-first / partial-first / final: %d / %d / %d" %
          (full_first_rank, partial_first_rank, final_rank))
    print("cycle-basis residual                         : %.3e" % cycle_residual)
    if ((full_first_rank, partial_first_rank, final_rank) != (2, 1, 3)
            or cycle_residual > TOL):
        raise AssertionError("mixed growth ranks are incorrect")

    cycle_action = induced_cycle_action(cycles)
    character_linear = base["mod_inverse"](cycle_action)
    print("cycle action under m0<->m1:\n", cycle_action)
    print("character linear action:\n", character_linear)

    print("\n=== one-cycle intermediate ===")
    pair_rank = base["affine_span_rank"](PAIR)
    pair_covariant = sorted(((-np.asarray(point)) % MOD)[0] for point in PAIR) == [0, 2]
    # {-PAIR} = PAIR + 2, so its two characters form a covariant affine carrier.
    print("M2 affine rank / inversion covariance: %d / %s" %
          (pair_rank, pair_covariant))
    if pair_rank != 1 or not pair_covariant:
        raise AssertionError("one-cycle M2 control failed")

    print("\n=== final-carrier census M3 through M6 ===")
    lifts, partitions, rows = carrier_census(character_linear)
    print("valid affine lifts / orbit partitions: %d / %d" %
          (len(lifts), len(partitions)))
    for dimension, row in rows.items():
        print("M%d unions/fullrank/both-ancestries/inequivalent: %d / %d / %d / %d" %
              (dimension, row["invariant_unions"], row["full_rank"],
               row["both_ancestries"], len(row["inequivalent"])))

    print("\n=== factorized M6 commuting-square control ===")
    product_test = product_m6_test(character_linear)
    product_found = product_test["canonical_carrier"] in rows[6]["inequivalent"]
    print("product carrier found / affine rank / memory square: %s / %d / %.3e" %
          (product_found, product_test["affine_rank"],
           product_test["memory_square_residual"]))
    print(" lambda   full marginal  partial marginal  composed channel  unitary spectrum")
    for row in product_test["display_rows"]:
        print(" %.2f      %.3e       %.3e        %.6e       %.6e" %
              (row["lambda"], row["full_marginal_residual"],
               row["partial_marginal_residual"],
               row["composed_channel_residual"],
               row["unitary_equivalence_spectral_residual"]))
    print("best scan lambda / channel residual: %.2f / %.3e" %
          (product_test["best_lambda"],
           product_test["best_composed_channel_residual"]))
    if (not product_found or product_test["affine_rank"] != 3
            or product_test["memory_square_residual"] > TOL
            or max(max(row["full_marginal_residual"],
                       row["partial_marginal_residual"])
                   for row in product_test["scan"]) > TOL):
        raise AssertionError("factorized M6 kinematic control failed")

    print("\n=== exact marginal + memory-square feasibility ===")
    square_rows = []
    for dimension in (5, 6):
        for index, (key, record) in enumerate(rows[dimension]["inequivalent"].items()):
            row = copy_embedding_feasibility(
                record, seed=1729 + 100 * dimension + index
            )
            row["carrier_index"] = index
            row["product_class"] = key == product_test["canonical_carrier"]
            square_rows.append(row)
            print("M%d[%02d] product=%s copies=%d/%d norm=%.6e max=%.6e pass=%s" %
                  (dimension, index, row["product_class"],
                   row["horizontal_copy_count"], row["vertical_copy_count"],
                   row["best_residual_norm"], row["best_residual_max"],
                   row["passes"]))
    passing_by_dimension = {
        dimension: sum(row["passes"] and row["dimension"] == dimension
                       for row in square_rows)
        for dimension in (5, 6)
    }
    print("passing M5 / M6 classes: %d / %d" %
          (passing_by_dimension[5], passing_by_dimension[6]))
    if not any(row["passes"] and row["product_class"] for row in square_rows):
        raise AssertionError("copy-embedding solver missed the product M6 control")

    result = {
        "experiment": "mixed full-top / partial-top legal growth diamond",
        "geometry": {
            "legal_birth_orders": ["full_then_partial", "partial_then_full"],
            "cycle_ranks": {
                "full_first_intermediate": full_first_rank,
                "partial_first_intermediate": partial_first_rank,
                "final": final_rank,
            },
            "cycle_action": cycle_action.tolist(),
            "character_linear_action": character_linear.tolist(),
        },
        "one_cycle_intermediate": {
            "minimal_character_dimension": 2,
            "carrier": PAIR,
            "affine_rank": pair_rank,
        },
        "carrier_census": {
            str(dimension): {
                "invariant_unions": row["invariant_unions"],
                "full_rank": row["full_rank"],
                "both_ancestries": row["both_ancestries"],
                "inequivalent": len(row["inequivalent"]),
                "carriers": [record["points"]
                             for record in row["inequivalent"].values()],
            }
            for dimension, row in rows.items()
        },
        "product_m6": product_test,
        "memory_square_feasibility": {
            "rows": square_rows,
            "passing_by_dimension": passing_by_dimension,
        },
    }
    output = HERE / "mixed_partial_top_diamond.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
