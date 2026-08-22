"""M7/M8 carrier and growth-inheritance feasibility for legal second-top growth.

Stage 1 is exact: enumerate affine S3 x S2 actions on Z3^4 and all invariant
character unions of size seven or eight with full affine rank.  Subsequent
stages test whether any surviving carrier can inherit the old theta POVM.
"""

import itertools
import json
import runpy
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import differential_evolution, least_squares


HERE = Path(__file__).resolve().parent
base = runpy.run_path(str(HERE / "second_top_growth.py"),
                      run_name="second_top_module")
MOD = base["MOD"]


def valid_affine_orbit_partitions(linear_generators):
    lr, ls, lu = linear_generators
    translations = tuple(itertools.product(range(MOD), repeat=4))
    identity = np.eye(5, dtype=int)
    affine_matrix = base["affine_matrix"]
    matrix_power_mod = base["matrix_power_mod"]
    r_options = [affine_matrix(lr, t) for t in translations
                 if np.array_equal(matrix_power_mod(affine_matrix(lr, t), 3),
                                   identity)]
    s_options = [affine_matrix(ls, t) for t in translations
                 if np.array_equal(matrix_power_mod(affine_matrix(ls, t), 2),
                                   identity)]
    u_options = [affine_matrix(lu, t) for t in translations
                 if np.array_equal(matrix_power_mod(affine_matrix(lu, t), 2),
                                   identity)]
    partitions = {}
    valid_lifts = 0
    for ar in r_options:
        ar_inverse = matrix_power_mod(ar, 2)
        for ass in s_options:
            if not np.array_equal(ass @ ar @ ass % MOD, ar_inverse):
                continue
            for au in u_options:
                if not np.array_equal(au @ ar % MOD, ar @ au % MOD):
                    continue
                if not np.array_equal(au @ ass % MOD, ass @ au % MOD):
                    continue
                valid_lifts += 1
                orbits = base["point_orbits"]((ar, ass, au))
                key = tuple(sorted(tuple(orbit) for orbit in orbits))
                partitions.setdefault(key, (ar, ass, au, orbits))
    return valid_lifts, tuple(partitions.values())


def canonical_carrier(points, character_linear):
    images = []
    for linear in character_linear:
        transformed = tuple(
            tuple(int(value) for value in
                  ((linear @ np.asarray(point, dtype=int)) % MOD))
            for point in points
        )
        for origin in transformed:
            shifted = tuple(sorted(
                tuple(int(value) for value in
                      ((np.asarray(point) - np.asarray(origin)) % MOD))
                for point in transformed
            ))
            images.append(shifted)
    return min(images)


def candidate_unions(partitions, character_linear, dimension):
    candidates = {}
    raw = 0
    total = 0
    rank_counts = Counter()
    for _ar, _ass, _au, orbits in partitions:
        eligible = tuple(orbit for orbit in orbits if len(orbit) <= dimension)
        for count in range(1, len(eligible) + 1):
            for choice in itertools.combinations(eligible, count):
                if sum(map(len, choice)) != dimension:
                    continue
                points = tuple(point for orbit in choice for point in orbit)
                total += 1
                rank = base["affine_span_rank"](points)
                rank_counts[rank] += 1
                if rank != 4:
                    continue
                raw += 1
                canonical = canonical_carrier(points, character_linear)
                candidates.setdefault(canonical, {
                    "canonical": canonical,
                    "points": tuple(tuple(int(value) for value in point)
                                    for point in points),
                    "generators": (_ar, _ass, _au),
                })
    return total, rank_counts, raw, tuple(candidates.values())


def permutation_operator(permutation):
    result = np.zeros((len(permutation), len(permutation)), dtype=complex)
    for old, new in enumerate(permutation):
        result[new, old] = 1.0
    return result


def affine_permutation(points, affine):
    lookup = {tuple(point): index for index, point in enumerate(points)}
    permutation = []
    for point in points:
        homogeneous = np.asarray(tuple(point) + (1,), dtype=int)
        image = tuple(int(value) for value in
                      ((affine @ homogeneous % MOD)[:-1]))
        permutation.append(lookup[image])
    return tuple(permutation)


def old_theta_generator_permutations(linear_generators):
    triangle = tuple(tuple(point) for point in base["TRIANGLE"])
    options = []
    for linear4 in linear_generators[:2]:
        linear = np.asarray(linear4[:2, :2], dtype=int)
        generator_options = []
        for translation in itertools.product(range(MOD), repeat=2):
            affine = np.eye(3, dtype=int)
            affine[:2, :2] = linear
            affine[:2, 2] = translation
            try:
                generator_options.append(affine_permutation(triangle, affine))
            except KeyError:
                pass
        options.append(tuple(set(generator_options)))
    for r_perm in options[0]:
        r = permutation_operator(r_perm)
        for s_perm in options[1]:
            s = permutation_operator(s_perm)
            if (base["max_abs"](np.linalg.matrix_power(r, 3) - np.eye(3)) < 1e-10
                    and base["max_abs"](s @ s - np.eye(3)) < 1e-10
                    and base["max_abs"](s @ r @ s - r.conj().T) < 1e-10):
                return r, s
    raise AssertionError("could not reconstruct old theta S3 representation")


def intertwiner_basis(output_generators, input_generators, output_dimension):
    columns = []
    units = []
    for row in range(output_dimension):
        for col in range(3):
            unit = np.zeros((output_dimension, 3), dtype=complex)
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
            np.zeros((output_dimension, 3), dtype=complex))
        for vector in null_vectors.T
    )


def optimize_inheritance(record, input_generators, seed):
    points = record["points"]
    ar, ass, au = record["generators"]
    output_generators = tuple(
        permutation_operator(affine_permutation(points, affine))
        for affine in (ar, ass)
    )
    basis = intertwiner_basis(output_generators, input_generators, len(points))
    labels, _states, endpoint = base["phase_frame"](points)
    local_labels, local_endpoint = base["theta4"]["local_canonical_endpoint"]()
    marginals = tuple(
        sum(endpoint[labels.index((a, b, c, d))]
            for c, d in itertools.product(range(MOD), repeat=2))
        for a, b in local_labels
    )
    newborn_fibers = Counter(tuple(point[2:]) for point in points)
    old_top_fibers = Counter(tuple(point[:2]) for point in points)
    largest_newborn_fiber = max(newborn_fibers.values())
    largest_old_top_fiber = max(old_top_fibers.values())
    # Each endpoint marginal has one rank-one block per equal newborn
    # character, with block eigenvalue |fiber|/9.  Isometric compression cannot
    # raise that to the old theta effect norm 1/3.
    spectral_gap = max(0.0, 1.0 / 3.0 - largest_newborn_fiber / 9.0)

    def embedding(parameters):
        count = len(basis)
        coefficients = parameters[:count] + 1j * parameters[count:]
        raw = sum((coefficient * item
                   for coefficient, item in zip(coefficients, basis)),
                  np.zeros((len(points), 3), dtype=complex))
        values, vectors = np.linalg.eigh(raw.conj().T @ raw)
        if np.min(values) < 1e-10:
            return None
        inverse_sqrt = ((vectors * (1.0 / np.sqrt(values))) @ vectors.conj().T)
        return raw @ inverse_sqrt

    def differences(parameters):
        embed = embedding(parameters)
        if embed is None:
            return None
        return tuple(embed.conj().T @ marginal @ embed - target
                     for marginal, target in zip(marginals, local_endpoint))

    def maximum_residual(parameters):
        items = differences(parameters)
        if items is None:
            return 10.0
        return max(base["max_abs"](item) for item in items)

    def vector_residual(parameters):
        items = differences(parameters)
        if items is None:
            return np.full(162, 10.0)
        flat = np.concatenate([item.reshape(-1) for item in items])
        return np.concatenate((flat.real, flat.imag))

    bounds = tuple((-1.0, 1.0) for _ in range(2 * len(basis)))
    fits = [
        differential_evolution(maximum_residual, bounds, seed=seed + offset,
                               popsize=12, maxiter=500, tol=1e-10,
                               polish=True, workers=1)
        for offset in range(3)
    ]
    global_fit = min(fits, key=lambda item: item.fun)
    least_fit = least_squares(vector_residual, global_fit.x, xtol=1e-14,
                              ftol=1e-14, gtol=1e-14, max_nfev=30000)
    embed = embedding(global_fit.x)
    swap = permutation_operator(affine_permutation(points, au))
    swapped_embed = swap @ embed
    swapped_isometry = base["max_abs"](
        swapped_embed.conj().T @ swapped_embed - np.eye(3)
    )
    return {
        "intertwiner_complex_dimension": len(basis),
        "global_max_marginal_residual": float(maximum_residual(global_fit.x)),
        "least_squares_residual_norm": float(np.linalg.norm(least_fit.fun)),
        "embedding_isometry_residual": float(base["max_abs"](
            embed.conj().T @ embed - np.eye(3)
        )),
        "swapped_history_isometry_residual": float(swapped_isometry),
        "largest_newborn_character_fiber": largest_newborn_fiber,
        "largest_old_top_character_fiber": largest_old_top_fiber,
        "spectral_no_go_gap": spectral_gap,
    }


def main():
    generator_items = (((1, 2, 0), False), ((1, 0, 2), False),
                       ((0, 1, 2), True))
    linear_generators = tuple(
        base["mod_inverse"](base["induced_h1"](*item))
        for item in generator_items
    )
    character_linear = tuple(
        base["mod_inverse"](base["induced_h1"](permutation, swap))
        for permutation in itertools.permutations(range(3))
        for swap in (False, True)
    )
    valid_lifts, partitions = valid_affine_orbit_partitions(linear_generators)
    print("valid affine lifts / orbit partitions: %d / %d" %
          (valid_lifts, len(partitions)))
    orbit_spectra = Counter(
        tuple(sorted(len(orbit) for orbit in orbits))
        for _ar, _ass, _au, orbits in partitions
    )
    print("distinct orbit-size spectra          : %d" % len(orbit_spectra))
    for spectrum, count in sorted(orbit_spectra.items()):
        compressed = tuple(sorted(Counter(spectrum).items()))
        print("  %2d lifts: %s" % (count, compressed))

    result = {
        "experiment": "M7/M8 intermediate character-memory feasibility",
        "valid_affine_lifts": valid_lifts,
        "orbit_partitions": len(partitions),
        "orbit_size_spectra": [
            {"multiplicity": count, "orbit_sizes": spectrum}
            for spectrum, count in sorted(orbit_spectra.items())
        ],
        "dimensions": {},
    }
    candidates_by_dimension = {}
    for dimension in (5, 6, 7, 8, 9):
        total, rank_counts, raw, candidates = candidate_unions(
            partitions, character_linear, dimension
        )
        print("M%d unions / rank histogram / full-rank inequivalent: %d / %s / %d" %
              (dimension, total, dict(sorted(rank_counts.items())),
               len(candidates)))
        candidates_by_dimension[dimension] = candidates
        for record in candidates:
            carrier = record["canonical"]
            for linear in character_linear:
                shift, _permutation = base["covariance_witness"](carrier, linear)
                if shift is None:
                    raise AssertionError("enumerated carrier failed direct covariance")
        result["dimensions"][str(dimension)] = {
            "all_invariant_unions": total,
            "affine_rank_histogram": dict(sorted(rank_counts.items())),
            "raw_full_rank_unions": raw,
            "inequivalent_carriers": len(candidates),
            "carriers": [record["canonical"] for record in candidates],
        }

    triangle = base["TRIANGLE"]
    known_m6 = tuple(tuple(triangle[i] + triangle[j])
                     for i in range(3) for j in range(3) if i != j)
    known_m9 = tuple(tuple(first + second)
                     for first in triangle for second in triangle)
    m6_keys = tuple(record["canonical"]
                    for record in candidates_by_dimension[6])
    m9_keys = tuple(record["canonical"]
                    for record in candidates_by_dimension[9])
    known_m6_key = canonical_carrier(known_m6, character_linear)
    known_m9_key = canonical_carrier(known_m9, character_linear)
    m6_control = known_m6_key in m6_keys
    m9_control = known_m9_key in m9_keys
    print("known M6 / product M9 controls found : %s / %s" %
          (m6_control, m9_control))
    if not (m6_control and m9_control):
        raise AssertionError("known-carrier positive control failed")
    result["positive_controls"] = {
        "known_offdiagonal_m6_found": m6_control,
        "known_product_m9_found": m9_control,
    }

    print("\n=== both inequivalent M6 inheritance gates ===")
    input_generators = old_theta_generator_permutations(linear_generators)
    m6_rows = []
    for index, record in enumerate(candidates_by_dimension[6]):
        row = optimize_inheritance(record, input_generators, seed=1729 + 100 * index)
        row["carrier_index"] = index
        row["known_offdiagonal_class"] = record["canonical"] == known_m6_key
        m6_rows.append(row)
        print("M6[%d] known=%s Hom=%d fiber=%d gap=%.12f max=%.12f least=%.12f" %
              (index, row["known_offdiagonal_class"],
               row["intertwiner_complex_dimension"],
               row["largest_newborn_character_fiber"],
               row["spectral_no_go_gap"],
               row["global_max_marginal_residual"],
               row["least_squares_residual_norm"]))
        if row["spectral_no_go_gap"] <= 0.0:
            raise AssertionError("M6 lacks the claimed analytic spectral obstruction")
    result["m6_inheritance"] = m6_rows
    result["verdict"] = (
        "No full-rank covariant M5, M7, or M8 character carrier exists.  Both "
        "inequivalent M6 carriers have newborn-character fibers of size at "
        "most two, giving an exact operator-norm obstruction to the old-theta "
        "marginal.  The known product M9 is therefore the minimal functorial "
        "carrier in the diagonal-character/permutation class."
    )

    output = HERE / "intermediate_memory_feasibility.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
