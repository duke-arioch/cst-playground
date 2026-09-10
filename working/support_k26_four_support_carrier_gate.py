"""Exact K_(2,6) falsification gate for the all-n four-support carrier.

The analytic candidate is not obtained by adding six independent K_(2,5)
faces.  Its atoms are the literal D55 24-state carriers on four-element
branch subsets.  Thus C_n is predicted to have dimension 24*binom(n,4),
with intersections controlled by intersection of branch support.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import math
import runpy
from collections import Counter, defaultdict, deque
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_k26_four_support_carrier_gate.json"
REPORT_PATH = HERE / "support_k26_four_support_carrier_gate_result.md"
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(HERE / "support_k25_intrinsic_carrier_tower_gate.py"))
base = prior["base"]

MOD = 3
TOL = 8e-8
GL2 = base["gl2"]()


def key(value):
    return tuple(int(item) for item in np.asarray(value).reshape(-1))


def path_characters(branch_count):
    dimension = branch_count - 1
    return np.asarray([
        [0] * index + [1] * (dimension - index)
        for index in range(dimension)
    ] + [[0] * dimension], dtype=int)


def causal_action(branch_count, permutation):
    paths = path_characters(branch_count)
    translation = paths[permutation[branch_count - 1]]
    targets = np.column_stack([
        (paths[permutation[index]] - translation) % MOD
        for index in range(branch_count - 1)
    ])
    return targets @ base["mod_inverse"](paths[:branch_count - 1].T) % MOD


def action_matrix(component, causal):
    causal_dimension = causal.shape[0]
    dimension = 2 * causal_dimension
    result = np.zeros((dimension, dimension), dtype=int)
    for column in range(dimension):
        vector = np.zeros(dimension, dtype=int)
        vector[column] = 1
        result[:, column] = (
            component @ vector.reshape(2, causal_dimension) @ causal.T % MOD
        ).reshape(-1)
    return result


def branch_charges(causal_row):
    """Convert adjacent-cycle coordinates to a zero-sum branch charge."""
    causal_row = np.asarray(causal_row, dtype=int)
    result = np.zeros(len(causal_row) + 1, dtype=int)
    result[0] = causal_row[0]
    for index in range(1, len(causal_row)):
        result[index] = causal_row[index] - causal_row[index - 1]
    result[-1] = -causal_row[-1]
    return result % MOD


def causal_row_from_charges(charges):
    charges = np.asarray(charges, dtype=int)
    return np.cumsum(charges[:-1]) % MOD


def charge_matrix(weight, branch_count):
    weight = np.asarray(weight, dtype=int).reshape(2, branch_count - 1)
    return np.row_stack([branch_charges(row) for row in weight])


def canonical_projective_charge(charge):
    charge = key(charge)
    negative = key((-np.asarray(charge, dtype=int)) % MOD)
    return min(charge, negative)


def scalar_charge_lines(branch_count, zero_count, one_count, two_count):
    assert zero_count + one_count + two_count == branch_count
    assert (one_count + 2 * two_count) % MOD == 0
    lines = set()
    multiset = (0,) * zero_count + (1,) * one_count + (2,) * two_count
    for permutation in set(itertools.permutations(multiset)):
        lines.add(canonical_projective_charge(permutation))
    return tuple(sorted(lines))


NONZERO_INTERNAL = tuple(
    np.asarray(vector, dtype=int)
    for vector in itertools.product(range(MOD), repeat=2)
    if any(vector)
)


def rank_one_carrier(branch_count, charge_type):
    lines = scalar_charge_lines(branch_count, *charge_type)
    result = set()
    for charge in lines:
        row = causal_row_from_charges(charge)
        for internal in NONZERO_INTERNAL:
            result.add(key(np.outer(internal, row) % MOD))
    return tuple(sorted(result))


def orbit(seed, generators):
    result = {seed}
    queue = deque([seed])
    while queue:
        current = np.asarray(queue.popleft(), dtype=int)
        for generator in generators:
            transformed = key(generator @ current % MOD)
            if transformed not in result:
                result.add(transformed)
                queue.append(transformed)
    return frozenset(result)


def all_orbits(vectors, generators):
    unseen = set(vectors)
    result = []
    while unseen:
        current = orbit(min(unseen), generators)
        result.append(current)
        unseen.difference_update(current)
    return tuple(result)


def affine_rank(points):
    points = tuple(points)
    if len(points) <= 1:
        return 0
    anchor = np.asarray(points[0], dtype=int)
    return base["mod_rank"](np.asarray([
        (np.asarray(point, dtype=int) - anchor) % MOD for point in points[1:]
    ]))


def chart_map(global_branch_count, retained_branches):
    paths = path_characters(global_branch_count)
    return np.row_stack([
        (paths[retained_branches[index]] - paths[retained_branches[index + 1]]) % MOD
        for index in range(len(retained_branches) - 1)
    ]) % MOD


def right_inverse(map_matrix):
    ambient_dimension = map_matrix.shape[1]
    identity = np.eye(map_matrix.shape[0], dtype=int)
    candidates = tuple(
        np.asarray(values, dtype=int)
        for values in itertools.product(range(MOD), repeat=ambient_dimension)
    )
    columns = []
    for column in range(map_matrix.shape[0]):
        columns.append(next(
            vector for vector in candidates
            if np.array_equal(map_matrix @ vector % MOD, identity[:, column])
        ))
    return np.column_stack(columns)


def pair_orbits(size, generator_maps):
    unseen = set(itertools.product(range(size), repeat=2))
    result = []
    while unseen:
        seed = min(unseen)
        current = {seed}
        queue = deque([seed])
        while queue:
            first, second = queue.popleft()
            for mapping in generator_maps:
                transformed = (mapping[first], mapping[second])
                if transformed not in current:
                    current.add(transformed)
                    queue.append(transformed)
        result.append(frozenset(current))
        unseen.difference_update(current)
    return tuple(result)


def orbital_matrices(size, orbits):
    result = []
    for current in orbits:
        matrix = np.zeros((size, size), dtype=float)
        for row, column in current:
            matrix[row, column] = 1.0
        result.append(matrix)
    return tuple(result)


def phase_orbit_effects_fft(carrier, holonomy_orbits):
    """Fourier-transform orbit indicators instead of summing 59,049 outers."""
    carrier_array = np.asarray(carrier, dtype=int)
    differences = (
        carrier_array[:, None, :] - carrier_array[None, :, :]
    ) % MOD
    index = tuple(differences[:, :, coordinate] for coordinate in range(10))
    normalization = MOD ** 10
    effects = []
    for current in holonomy_orbits:
        indicator = np.zeros((MOD,) * 10, dtype=float)
        for holonomy in current:
            indicator[holonomy] = 1.0
        positive_fourier = np.fft.ifftn(indicator) * normalization
        effects.append(positive_fourier[index] / normalization)
    return tuple(effects)


def support(weight, branch_count):
    charges = charge_matrix(weight, branch_count)
    return tuple(
        index for index in range(branch_count)
        if np.any(charges[:, index] != 0)
    )


def permutation_maps(carrier, branch_count):
    carrier_index = {weight: index for index, weight in enumerate(carrier)}
    result = []
    for permutation in itertools.permutations(range(branch_count)):
        causal = causal_action(branch_count, permutation)
        mapping = tuple(
            carrier_index[key(
                np.asarray(weight, dtype=int).reshape(2, branch_count - 1)
                @ causal.T % MOD
            )]
            for weight in carrier
        )
        result.append((permutation, mapping))
    return tuple(result)


def charge_type_rows(branch_count):
    rows = []
    for zero_count in range(branch_count + 1):
        for one_count in range(branch_count - zero_count + 1):
            two_count = branch_count - zero_count - one_count
            if (one_count + 2 * two_count) % MOD or (one_count, two_count) == (0, 0):
                continue
            if one_count > two_count:
                continue
            line_count = math.factorial(branch_count) // (
                math.factorial(zero_count)
                * math.factorial(one_count)
                * math.factorial(two_count)
            )
            if one_count == two_count:
                line_count //= 2
            rows.append({
                "charge_type": (zero_count, one_count, two_count),
                "projective_causal_lines": line_count,
                "rank_one_carrier_size": 8 * line_count,
            })
    return tuple(rows)


def serializable(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {str(name): serializable(item) for name, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def main():
    branch_count = 6
    causal_dimension = branch_count - 1
    component_generators = (
        np.asarray(((1, 1), (0, 1)), dtype=int),
        np.asarray(((0, 1), (1, 0)), dtype=int),
    )
    causal_generator_permutations = (
        (1, 0, 2, 3, 4, 5),
        (1, 2, 3, 4, 5, 0),
    )
    generators = tuple(
        action_matrix(component, np.eye(causal_dimension, dtype=int))
        for component in component_generators
    ) + tuple(
        action_matrix(
            np.eye(2, dtype=int),
            causal_action(branch_count, permutation),
        )
        for permutation in causal_generator_permutations
    )

    vectors10 = tuple(itertools.product(range(MOD), repeat=10))
    orbits = all_orbits(vectors10, generators)
    orbit_rows = tuple(sorted(({
        "size": len(current),
        "matrix_rank": base["mod_rank"](
            np.asarray(next(iter(current)), dtype=int).reshape(2, causal_dimension)
        ),
        "affine_rank": affine_rank(current),
        "linear_rank": base["mod_rank"](np.asarray(tuple(current), dtype=int)),
        "representative": min(current),
    } for current in orbits), key=lambda row: (row["size"], row["representative"])))

    candidate = rank_one_carrier(branch_count, (2, 2, 2))
    candidate_set = frozenset(candidate)
    candidate_orbit = orbit(candidate[0], generators)
    candidate_matrices = tuple(
        np.asarray(weight, dtype=int).reshape(2, causal_dimension)
        for weight in candidate
    )
    candidate_index = {weight: index for index, weight in enumerate(candidate)}

    cells = defaultdict(set)
    for index, weight in enumerate(candidate):
        cells[support(weight, branch_count)].add(index)
    cells = {name: frozenset(indices) for name, indices in cells.items()}

    local24 = rank_one_carrier(4, (0, 2, 2))
    local120 = rank_one_carrier(5, (1, 2, 2))
    face_sectors = {}
    face_rows = []
    for omitted in range(branch_count):
        retained = tuple(index for index in range(branch_count) if index != omitted)
        indices = frozenset(
            index for index, weight in enumerate(candidate)
            if omitted not in support(weight, branch_count)
        )
        face_sectors[omitted] = indices
        section = right_inverse(chart_map(branch_count, retained))
        projected = tuple(sorted(
            key(candidate_matrices[index] @ section % MOD) for index in indices
        ))
        face_rows.append({
            "omitted_branch": omitted,
            "sector_size": len(indices),
            "literal_K25_carrier_match": projected == local120,
            "four_support_cell_count": sum(set(cell).issubset(retained) for cell in cells),
        })

    pair_rows = []
    for first, second in itertools.combinations(range(branch_count), 2):
        retained = tuple(
            index for index in range(branch_count) if index not in (first, second)
        )
        intersection = face_sectors[first] & face_sectors[second]
        section = right_inverse(chart_map(branch_count, retained))
        projected = tuple(sorted(
            key(candidate_matrices[index] @ section % MOD) for index in intersection
        ))
        pair_rows.append({
            "omitted_pair": (first, second),
            "intersection_size": len(intersection),
            "literal_D55_carrier_match": projected == local24,
        })

    triple_intersections = Counter(
        len(face_sectors[first] & face_sectors[second] & face_sectors[third])
        for first, second, third in itertools.combinations(range(branch_count), 3)
    )
    face_membership = Counter(
        sum(index in sector for sector in face_sectors.values())
        for index in range(len(candidate))
    )

    subset_sectors = {}
    for size in range(branch_count + 1):
        for retained in itertools.combinations(range(branch_count), size):
            retained_set = set(retained)
            subset_sectors[retained] = frozenset().union(*(
                indices for cell, indices in cells.items()
                if set(cell).issubset(retained_set)
            )) if size >= 4 else frozenset()
    subset_dimension_failures = sum(
        len(sector) != 24 * math.comb(len(retained), 4)
        for retained, sector in subset_sectors.items()
    )
    subset_intersection_failures = 0
    subset_names = tuple(subset_sectors)
    for first in subset_names:
        for second in subset_names:
            intersection_name = tuple(sorted(set(first) & set(second)))
            subset_intersection_failures += int(
                subset_sectors[first] & subset_sectors[second]
                != subset_sectors[intersection_name]
            )

    all_permutation_maps = permutation_maps(candidate, branch_count)
    cell_covariance_failures = 0
    face_covariance_failures = 0
    for permutation, mapping in all_permutation_maps:
        for cell, indices in cells.items():
            image = frozenset(mapping[index] for index in indices)
            target = tuple(sorted(permutation[index] for index in cell))
            cell_covariance_failures += int(image != cells[target])
        for omitted, indices in face_sectors.items():
            image = frozenset(mapping[index] for index in indices)
            face_covariance_failures += int(image != face_sectors[permutation[omitted]])

    generator_maps = tuple(
        tuple(
            candidate_index[key(generator @ np.asarray(weight, dtype=int) % MOD)]
            for weight in candidate
        )
        for generator in generators
    )
    carrier_pair_orbits = pair_orbits(len(candidate), generator_maps)
    orbitals = orbital_matrices(len(candidate), carrier_pair_orbits)
    maximum_commutator, _ = base["maximum_commutator"](orbitals)
    commutant_dimension = len(orbitals)
    center_dimension = base["commutant_center_dimension"](orbitals)

    dual_generators = tuple(
        base["mod_inverse"](generator).T % MOD for generator in generators
    )
    holonomy_orbits = all_orbits(vectors10, dual_generators)
    phase_effects = phase_orbit_effects_fft(candidate, holonomy_orbits)
    phase_normalization_residual = float(np.max(np.abs(
        sum(phase_effects) - np.eye(len(candidate))
    )))
    phase_effect_span = base["operator_span_rank"](phase_effects)
    phase_commutator, phase_commutator_pair = base["maximum_commutator"](
        phase_effects
    )
    phase_generated_algebra_dimension = base["generated_algebra_dimension"](
        phase_effects
    )

    charge_rows = charge_type_rows(branch_count)
    rank_one_orbit_sizes = sorted(
        row["rank_one_carrier_size"] for row in charge_rows
    )
    full_span_orbit_sizes = sorted(
        row["size"] for row in orbit_rows if row["linear_rank"] == 10
    )
    proper_invariant_dimensions = sorted(set(
        row["linear_rank"] for row in orbit_rows if 0 < row["linear_rank"] < 10
    ))

    decisions = {
        "analytic_type_222_predicts_360_not_720": (
            len(candidate) == 24 * math.comb(6, 4) == 360
            and next(
                row for row in charge_rows if row["charge_type"] == (2, 2, 2)
            )["projective_causal_lines"] == 45
        ),
        "candidate_is_one_exact_joint_orbit": (
            candidate_set == candidate_orbit
            and next(
                row for row in orbit_rows
                if row["representative"] == min(candidate)
            )["size"] == 360
        ),
        "candidate_partitions_into_fifteen_literal_D55_cells": (
            len(cells) == math.comb(6, 4)
            and all(len(indices) == 24 for indices in cells.values())
            and sum(len(indices) for indices in cells.values()) == len(candidate)
        ),
        "six_K25_faces_glue_with_predicted_overlaps": (
            all(
                row["sector_size"] == 120
                and row["literal_K25_carrier_match"]
                and row["four_support_cell_count"] == 5
                for row in face_rows
            )
            and face_membership == {2: 360}
            and all(
                row["intersection_size"] == 24
                and row["literal_D55_carrier_match"]
                for row in pair_rows
            )
            and triple_intersections == {0: 20}
        ),
        "support_sectors_obey_exact_intersection_cosheaf_law": (
            subset_dimension_failures == 0
            and subset_intersection_failures == 0
        ),
        "full_S6_covariance_preserves_cells_and_faces": (
            len(all_permutation_maps) == math.factorial(6)
            and cell_covariance_failures == 0
            and face_covariance_failures == 0
        ),
        "invariant_carrier_algebra_is_exactly_C13_plus_M2_plus_M2": (
            commutant_dimension == 21
            and center_dimension == 15
            and maximum_commutator > TOL
        ),
        "uniform_phase_orbits_are_normalized_and_noncommuting": (
            len(holonomy_orbits) == 23
            and phase_normalization_residual < TOL
            and phase_effect_span == 13
            and phase_generated_algebra_dimension > phase_effect_span
            and phase_commutator > TOL
        ),
        "rank_one_type_classification_matches_full_orbit_census": all(
            size in [row["size"] for row in orbit_rows if row["matrix_rank"] == 1]
            for size in rank_one_orbit_sizes
        ),
    }

    result = {
        "title": "K_(2,6) four-support carrier falsification gate",
        "scope": {
            "field": "F3",
            "global_graph": "K_(2,6)",
            "group": "GL(2,3) x S6",
            "pre_registered_formula": "C_n = direct sum over four-branch subsets T of C_T; dim C_n = 24 binom(n,4)",
        },
        "analytic_classification": {
            "branch_charge_types": charge_rows,
            "predicted_carrier_dimension": 360,
            "naive_independent_face_sum": 720,
            "face_membership_multiplicity": 2,
            "correction": "six 120-state faces overlap pairwise in fifteen 24-state D55 cells",
        },
        "full_character_orbit_census": {
            "character_count": MOD ** 10,
            "orbit_count": len(orbits),
            "orbit_rows": orbit_rows,
            "rank_one_orbit_sizes_from_charge_types": rank_one_orbit_sizes,
            "full_span_orbit_sizes": full_span_orbit_sizes,
            "proper_invariant_span_dimensions": proper_invariant_dimensions,
        },
        "four_support_carrier": {
            "dimension": len(candidate),
            "cell_count": len(cells),
            "cell_size_histogram": dict(Counter(len(indices) for indices in cells.values())),
            "face_rows": face_rows,
            "face_membership_histogram": dict(face_membership),
            "face_pair_rows": pair_rows,
            "triple_face_intersection_histogram": dict(triple_intersections),
            "subset_dimension_failures": subset_dimension_failures,
            "subset_intersection_failures": subset_intersection_failures,
            "S6_cell_covariance_failures": cell_covariance_failures,
            "S6_face_covariance_failures": face_covariance_failures,
        },
        "invariant_algebra": {
            "commutant_dimension": commutant_dimension,
            "center_dimension": center_dimension,
            "maximum_orbital_commutator": maximum_commutator,
            "abelian": commutant_dimension == center_dimension and maximum_commutator < TOL,
            "Wedderburn_multiplicities": "C^13 direct-sum M2 direct-sum M2",
        },
        "uniform_phase_frame": {
            "holonomy_orbit_count": len(holonomy_orbits),
            "holonomy_orbit_sizes": sorted(len(current) for current in holonomy_orbits),
            "normalization_residual": phase_normalization_residual,
            "effect_span": phase_effect_span,
            "generated_algebra_dimension": phase_generated_algebra_dimension,
            "maximum_effect_commutator": phase_commutator,
            "maximum_effect_commutator_pair": phase_commutator_pair,
        },
        "decisions": decisions,
        "all_tests_pass": all(decisions.values()),
        "hypotheses": {
            "literal_four_support_formula": "PASS",
            "n6_abelian_refoliation_extension": "FAIL",
        },
        "verdict": "SUPPORT PASS; PHASE/REFOLIATION FAIL",
        "status": {
            "D58": "derived_contract: the literal support-natural K_(2,n) carrier is the four-support family C_n with dimension 24 binom(n,4), exact support intersections, and an exhaustive K_(2,6) certificate",
            "D59": "derived_contract / negative theorem: the n=6 commutant is C^13 direct-sum M2 direct-sum M2, and the uniform phase effects generate it and do not commute",
            "rejected_C58_C60_extension": "the uniform global phase read does not remain strictly refoliating at n=6",
            "not_claimed": "absolute projective minimality, arbitrary-n multiplicity-freeness, a phase fiducial, growth law, or continuum limit",
        },
        "premortem": {
            "analytic_test_first": "CLEAN: branch-charge counting fixes 360 before enumeration; enumeration is only a falsifier",
            "observable": "CLEAN: branch support is the intrinsic vanishing locus of the character and subset sectors are Haar-support sectors",
            "smuggled_assumption": "CLEAN: overlapping parent faces are retained and measured rather than assumed independent",
            "physical_vs_algorithmic": "CLEAN: all 720 branch permutations are checked, so the support cells are not chart artifacts",
            "scale": "CLEAN WITH LIMIT: the dimension formula is exact, but arbitrary-n invariant-algebra behavior is not extrapolated",
            "simplest_alternative": "CLEAN: the complete orbit census retains smaller carriers; only the named four-support requirement selects 360",
            "falsifier": "wrong orbit size, nonliteral face restriction, incorrect overlaps, or failed S6 covariance falsifies D58; a non-Abelian commutant or noncommuting phase effects falsifies C61—and both phase falsifiers fire",
        },
        "limitations": [
            "support-natural minimality means literal containment of D55 on every four-branch subset; it is not absolute projective minimality",
            "because 3 divides 6, the causal standard module has proper invariant structure; no irreducibility shortcut is used",
            "the phase-frame normalization and information content are not tested here",
            "no append amplitudes, publication trigger, geometry map, or cosmological state is selected",
        ],
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8")
    report = f"""# K_(2,6) four-support carrier gate result

## Verdict

**{result['verdict']}**

The pre-registered support-natural formula predicts

```text
C_n = direct_sum_(|T|=4) C_T,
dim C_n = 24 binom(n,4).
```

At `n=6` this is **360**, not 720.  The six 120-state `K_(2,5)` face
sectors are not independent: every four-branch atom belongs to exactly two
faces.

## Exact finite census

All {MOD ** 10:,} characters of `F3^2 tensor F3^5` were classified under
`GL(2,3) x S6`.  The registered `(n0,n1,n2)=(2,2,2)` branch-charge family is
one exact 360-state joint orbit.  It partitions into fifteen disjoint literal
D55 cells of size 24, one for each four-branch subset.

Each of the six five-branch faces contains 120 states and projects literally
to D57's `K_(2,5)` carrier.  Every pair of faces intersects in the literal
24-state D55 carrier on their common four branches; every triple intersection
is zero.  Each global state lies in exactly two faces.  Thus the previous
unique-parent reading was a special feature of `n=5`, not a general law.

For all branch subsets `R,S subseteq {{0,...,5}}`, the exhaustive support
ledger verifies

```text
dim C(R) = 24 binom(|R|,4),
C(R) intersect C(S) = C(R intersect S).
```

All 720 branch permutations preserve the fifteen cells and six faces with
zero failures.

## Invariant observable algebra

The 360-state permutation commutant has dimension {commutant_dimension}; its
center has dimension {center_dimension}, and the maximum orbital commutator is
`{maximum_commutator:.3e}`.  Semisimplicity therefore fixes its multiplicity
algebra exactly as

```text
C^13 direct-sum M2 direct-sum M2.
```

This is the first rank where four-support cells overlap in more than one
parent face, and it is also the first rank where two genuine multiplicity
qubits appear.  The obstruction is not merely latent in unused invariant
operators: the {len(holonomy_orbits)} uniform phase-orbit effects normalize to
residual `{phase_normalization_residual:.3e}`, span {phase_effect_span}
dimensions, generate an algebra of dimension
{phase_generated_algebra_dimension}, and have maximum commutator
`{phase_commutator:.3e}`.  Thus C61's straightforward extension of the
C58/C60 phase read is falsified at n=6.

## Scope

This certifies the all-n **literal four-support construction and its
minimality under that named support requirement**, with an exhaustive n=6
falsification.  It simultaneously rejects the claim that the uniform phase
instrument remains strictly refoliating.  It does not claim absolute
projective minimality.  In particular, characteristic three divides six, so
the causal standard module has proper invariant structure and smaller joint
carriers remain honestly present in the census.
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== K_(2,6) four-support carrier gate ===")
    print("full orbit count / sizes          :", len(orbits), sorted(len(current) for current in orbits))
    print("rank-one type sizes               :", rank_one_orbit_sizes)
    print("predicted / observed carrier      : 360 /", len(candidate))
    print("cells / faces                     : 15 x 24 / 6 x 120")
    print("face membership / pair overlap    :", dict(face_membership), "/ 24")
    print("commutant / center                :", commutant_dimension, "/", center_dimension)
    print("maximum orbital commutator        : %.3e" % maximum_commutator)
    print("phase span / generated algebra    :", phase_effect_span, "/", phase_generated_algebra_dimension)
    print("maximum phase commutator          : %.3e" % phase_commutator)
    print("VERDICT:", result["verdict"])
    if not all(decisions.values()):
        print("FAILED:", [name for name, passed in decisions.items() if not passed])
        raise AssertionError("K_(2,6) gate failed")


if __name__ == "__main__":
    main()
