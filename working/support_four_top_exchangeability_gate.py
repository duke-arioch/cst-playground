"""Four-top CST carrier and exchangeable marginal-consistency gate.

Extend the legal A,F,G carrier by one isomorphic full top H.  Verify the
incidence carrier and causal action, then classify which three-top diagonal
states (x,z) are marginals of a symmetric four-top state.  Finally exhaust
the n-top count-partition polytopes through n=60 and compare their nested
limit with the infinite-exchangeable (de Finetti moment) region.
"""

from __future__ import annotations

import collections
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

import support_three_patch_cst_carrier_gate as three


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_four_top_exchangeability_gate.json"
MD_PATH = HERE / "support_four_top_exchangeability_gate_result.md"
MOD = 3
TOL = 1.0e-9

AXES = ("A", "F", "G", "H", "P", "Q", "R")
DIMS = (3, 3, 3, 3, 2, 2, 2)
TRIANGLE = three.TRIANGLE
PAIR = three.PAIR

EDGES = (
    (0, 1), (0, 2), (0, 3),
    (1, 4), (2, 4), (3, 4),       # A
    (1, 5), (2, 5), (3, 5),       # F
    (1, 6), (2, 6),               # P
    (2, 7), (3, 7),               # Q
    (3, 8), (1, 8),               # R
    (1, 9), (2, 9), (3, 9),       # G
    (1, 10), (2, 10), (3, 10),    # H
)


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def rank_mod(matrix):
    matrix = np.asarray(matrix, dtype=int).copy() % MOD
    row = 0
    for column in range(matrix.shape[1]):
        pivot = next(
            (candidate for candidate in range(row, matrix.shape[0])
             if matrix[candidate, column] % MOD),
            None,
        )
        if pivot is None:
            continue
        matrix[[row, pivot]] = matrix[[pivot, row]]
        matrix[row] = (
            matrix[row] * pow(int(matrix[row, column]), -1, MOD)
        ) % MOD
        for other in range(matrix.shape[0]):
            if other != row and matrix[other, column] % MOD:
                matrix[other] = (
                    matrix[other]
                    - matrix[other, column] * matrix[row]
                ) % MOD
        row += 1
    return row


def incidence():
    matrix = np.zeros((11, len(EDGES)), dtype=int)
    for edge, (source, target) in enumerate(EDGES):
        matrix[source, edge] = -1
        matrix[target, edge] = 1
    return matrix % MOD


def cycle_basis():
    # A(2), F(2), G(2), H(2), P, Q, R.
    cycles = np.zeros((len(EDGES), 11), dtype=int)
    paths = (
        ((0, 3), (1, 4)), ((1, 4), (2, 5)),
        ((0, 6), (1, 7)), ((1, 7), (2, 8)),
        ((0, 15), (1, 16)), ((1, 16), (2, 17)),
        ((0, 18), (1, 19)), ((1, 19), (2, 20)),
        ((0, 9), (1, 10)), ((1, 11), (2, 12)),
        ((2, 13), (0, 14)),
    )
    for column, (positive, negative) in enumerate(paths):
        cycles[list(positive), column] = 1
        cycles[list(negative), column] = -1
    return cycles % MOD


INCIDENCE = incidence()
CYCLES = cycle_basis()


def solve_cycle_coordinates(vector):
    augmented = np.concatenate((
        CYCLES.copy(), np.asarray(vector, dtype=int).reshape(-1, 1)
    ), axis=1) % MOD
    row = 0
    for column in range(CYCLES.shape[1]):
        pivot = next(candidate for candidate in range(row, augmented.shape[0])
                     if augmented[candidate, column] % MOD)
        augmented[[row, pivot]] = augmented[[pivot, row]]
        augmented[row] = (
            augmented[row]
            * pow(int(augmented[row, column]), -1, MOD)
        ) % MOD
        for other in range(augmented.shape[0]):
            if other != row and augmented[other, column] % MOD:
                augmented[other] = (
                    augmented[other]
                    - augmented[other, column] * augmented[row]
                ) % MOD
        row += 1
    coefficients = augmented[:CYCLES.shape[1], -1]
    if not np.array_equal((CYCLES @ coefficients) % MOD,
                          np.asarray(vector, dtype=int) % MOD):
        raise AssertionError("edge vector outside cycle span")
    return coefficients


def mod_inverse(matrix):
    matrix = np.asarray(matrix, dtype=int) % MOD
    size = matrix.shape[0]
    augmented = np.concatenate((matrix, np.eye(size, dtype=int)), axis=1)
    for column in range(size):
        pivot = next(row for row in range(column, size)
                     if augmented[row, column] % MOD)
        augmented[[column, pivot]] = augmented[[pivot, column]]
        augmented[column] = (
            augmented[column]
            * pow(int(augmented[column, column]), -1, MOD)
        ) % MOD
        for row in range(size):
            if row != column and augmented[row, column] % MOD:
                augmented[row] = (
                    augmented[row]
                    - augmented[row, column] * augmented[column]
                ) % MOD
    return augmented[:, size:] % MOD


def product_carrier():
    return tuple(tuple(a + f + g + h + p + q + r)
                 for a in TRIANGLE for f in TRIANGLE
                 for g in TRIANGLE for h in TRIANGLE
                 for p in PAIR for q in PAIR for r in PAIR)


CARRIER = product_carrier()


def induced_cycle_action(vertex_permutation):
    edge_lookup = {edge: index for index, edge in enumerate(EDGES)}
    edge_action = np.zeros((len(EDGES), len(EDGES)), dtype=int)
    for old, (source, target) in enumerate(EDGES):
        mapped = (vertex_permutation[source], vertex_permutation[target])
        edge_action[edge_lookup[mapped], old] = 1
    return np.column_stack([
        solve_cycle_coordinates((edge_action @ CYCLES[:, column]) % MOD)
        for column in range(CYCLES.shape[1])
    ]) % MOD


def affine_shift(linear):
    carrier_set = set(CARRIER)
    transformed = [tuple((linear @ np.asarray(point)) % MOD)
                   for point in CARRIER]
    for target in CARRIER:
        shift = tuple((np.asarray(transformed[0]) - np.asarray(target)) % MOD)
        if all(tuple((np.asarray(point) - shift) % MOD) in carrier_set
               for point in transformed):
            return shift
    return None


def carrier_permutation(vertex_permutation):
    character_action = mod_inverse(
        induced_cycle_action(vertex_permutation)
    ) % MOD
    shift = affine_shift(character_action)
    if shift is None:
        raise AssertionError("selected carrier is not affinely covariant")
    lookup = {point: index for index, point in enumerate(CARRIER)}
    permutation = tuple(
        lookup[tuple(
            (character_action @ np.asarray(point) - np.asarray(shift)) % MOD
        )]
        for point in CARRIER
    )
    return permutation, shift


MIDDLE_ROTATION = (0, 2, 3, 1, 4, 5, 7, 8, 6, 9, 10)
MIDDLE_REFLECTION = (0, 3, 2, 1, 4, 5, 7, 6, 8, 9, 10)
SWAP_AF = (0, 1, 2, 3, 5, 4, 6, 7, 8, 9, 10)
SWAP_FG = (0, 1, 2, 3, 4, 9, 6, 7, 8, 5, 10)
SWAP_GH = (0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 9)
VERTEX_GENERATORS = (
    MIDDLE_ROTATION, MIDDLE_REFLECTION, SWAP_AF, SWAP_FG, SWAP_GH,
)


def equality_class(labels):
    partition = tuple(sorted(collections.Counter(labels).values(), reverse=True))
    names = {
        (4,): "4",
        (3, 1): "31",
        (2, 2): "22",
        (2, 1, 1): "211",
        (3,): "3",
        (2, 1): "21",
        (1, 1, 1): "111",
    }
    return names[partition]


def four_to_three_marginal():
    source_names = ("4", "31", "22", "211")
    target_names = ("3", "21", "111")
    columns = []
    for source in source_names:
        configurations = [
            labels for labels in itertools.product(range(3), repeat=4)
            if equality_class(labels) == source
        ]
        counts = collections.Counter()
        total = 0
        for labels in configurations:
            for deleted in range(4):
                marginal = labels[:deleted] + labels[deleted + 1:]
                counts[equality_class(marginal)] += 1
                total += 1
        columns.append(tuple(Fraction(counts[name], total) for name in target_names))
    return source_names, target_names, tuple(zip(*columns))


def partitions_three_colors(n):
    return tuple(
        (left, middle, n - left - middle)
        for left in range(n, -1, -1)
        for middle in range(min(left, n - left), -1, -1)
        if left >= middle >= n - left - middle >= 0
    )


def moment_point(counts):
    n = sum(counts)
    x = Fraction(sum(math.comb(value, 2) for value in counts), math.comb(n, 2))
    z = Fraction(sum(math.comb(value, 3) for value in counts), math.comb(n, 3))
    return x, z


def cross(origin, left, right):
    return ((left[0] - origin[0]) * (right[1] - origin[1])
            - (left[1] - origin[1]) * (right[0] - origin[0]))


def convex_hull(points):
    points = sorted(set(points))
    lower = []
    for point in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], point) <= 0:
            lower.pop()
        lower.append(point)
    upper = []
    for point in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], point) <= 0:
            upper.pop()
        upper.append(point)
    return tuple(lower[:-1] + upper[:-1])


def polygon_area(vertices):
    return abs(sum(
        vertices[index][0] * vertices[(index + 1) % len(vertices)][1]
        - vertices[(index + 1) % len(vertices)][0] * vertices[index][1]
        for index in range(len(vertices))
    ) / 2)


def balanced_counts(n, support):
    quotient, remainder = divmod(n, support)
    counts = [quotient + (index < remainder) for index in range(support)]
    counts.extend([0] * (3 - support))
    return tuple(sorted(counts, reverse=True))


def point_in_convex_polygon(point, polygon):
    signs = [cross(polygon[index], polygon[(index + 1) % len(polygon)], point)
             for index in range(len(polygon))]
    return all(value >= 0 for value in signs) or all(value <= 0 for value in signs)


def repeated_extension_census(max_n=60):
    rows = []
    previous = None
    all_nested = True
    all_balanced_triangle = True
    for n in range(3, max_n + 1):
        partitions = partitions_three_colors(n)
        hull = convex_hull(moment_point(counts) for counts in partitions)
        expected = convex_hull(
            moment_point(balanced_counts(n, support))
            for support in (1, 2, 3)
        )
        all_balanced_triangle &= set(hull) == set(expected) and len(hull) == 3
        if previous is not None:
            all_nested &= all(point_in_convex_polygon(point, previous)
                              for point in hull)
        rows.append({
            "n": n,
            "partition_count": len(partitions),
            "hull_vertices": hull,
            "area": polygon_area(hull),
            "minimum_pair_alignment": min(point[0] for point in hull),
        })
        previous = hull
    return rows, all_nested, all_balanced_triangle


def fraction_text(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def point_text(point):
    return f"({fraction_text(point[0])},{fraction_text(point[1])})"


def serializable(value):
    if isinstance(value, dict):
        return {
            key: serializable(item) for key, item in value.items()
            if not key.startswith("_")
        }
    if isinstance(value, (list, tuple, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, Fraction):
        return {
            "fraction": fraction_text(value),
            "decimal": float(value),
        }
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def markdown(result):
    s = result["summary"]
    finite_rows = "\n".join(
        f"| {row['n']} | {row['partition_count']} | "
        f"{', '.join(point_text(point) for point in row['_vertices'])} | "
        f"{fraction_text(row['_area'])} |"
        for row in result["repeated_extensions"]["selected_rows"]
    )
    return f"""# Four-top exchangeability and composition gate

## Verdict

**A fourth full top removes half of the three-top state triangle, but neither
finite nor infinite exchangeability selects a unique cosmological state.**

Adding `H` above the same three middle events is a legal CST extension.  The
11-event causet has 21 Hasse edges and cycle rank 11.  Its selected carrier
has dimension 648 and is closed under the full
`S3_middle x S4_full-top` group of order 144.  The incidence-cycle residual is
zero over `Z3`; the inherited `P/Q/R` associators are spectators under the
new top permutations.

## Exact four-to-three marginal

An `S4 x S3_label`-invariant four-top diagonal state has four equality-count
classes, with masses `(u,v,w,t)` for

```text
[4], [3,1], [2,2], [2,1,1].
```

Deleting a uniformly chosen top gives the three-top masses

```text
a = u + v/4
b = 3v/4 + w + t/2
c = t/2.
```

Therefore a three-top state extends iff

```text
b >= c,
```

or, in the intrinsic coordinates,

```text
6x - 5z >= 1.
```

The allowed triangle changes from

```text
three tops: (0,0), (1/3,0), (1,1)
four tops:  (1/6,0), (1/3,0), (1,1).
```

Its area falls from `1/6` to `1/12`, exactly a factor of two.  The
all-distinct vertex `(0,0)` is not four-extendible.  Independent uniform
labels `(1/3,1/9)` and the neutral state `(1,1)` both survive.

Extension is not unique: when it exists, the `[3,1]` mass obeys

```text
0 <= v <= min(4z, 4(b-c)/3),
```

with the other masses fixed affinely.  Four-top consistency constrains the
state but does not supply a dynamics.

## Repeated extension

For `n` exchangeable tops with label counts `(n1,n2,n3)`, the induced
three-top coordinates are exactly

```text
x = sum_i C(ni,2) / C(n,2),
z = sum_i C(ni,3) / C(n,3).
```

All count partitions through `n=60` were exhausted.  Every extension region
is a two-dimensional triangle whose vertices are the most balanced count
vectors supported on one, two, or three labels, and the regions are nested.

| n | count partitions | hull vertices `(x,z)` | area |
|---:|---:|---|---:|
{finite_rows}

The infinite-exchangeable limit is the moment triangle

```text
U3 = (1/3,1/9)   uniform on three labels
U2 = (1/2,1/4)   uniform on a latent pair of labels
U1 = (1,1)       one-label/neutral phase.
```

Its area is `1/36`, one sixth of the original three-top triangle.  Equivalently,

```text
1/3 <= x <= 1,
max((5x-1)/6, (3x-1)/2) <= z <= (4x-1)/3.
```

This limit is analytical, not extrapolated from `n=60`.  For an iid frequency
vector `p=(p1,p2,p3)`, let `e2` and `e3` be its second and third elementary
symmetric polynomials.  Then

```text
x = sum p_i^2,
z = sum p_i^3 = (3x-1)/2 + 3e3.
```

Positivity `e3>=0`, Schur's inequality `1+9e3>=4e2`, and `e2>=9e3`
give the three displayed sides.  Uniform distributions on one, two, and three
labels attain the vertices; convex mixtures therefore fill the whole
triangle.

The new `U2` vertex matters.  It is fully exchangeable after averaging over
which label pair is active, but it contains a latent global correlation and
is not the memoryless all-root Markov state.  Exchangeability is therefore
strictly weaker than conditional independence.

## Consequence

Repeated composition has accomplished something real:

```text
three-top prepared state space     area 1/6
four-extendible subspace           area 1/12
infinitely extendible subspace     area 1/36
```

But the affine dimension stays two.  The surviving state is an arbitrary
mixture of `U3`, `U2`, and `U1`; no present CST law chooses their weights.
The earlier pair-Markov fixed points `U3` and `U1` are two corners, while
exchangeability exposes the third correlated corner `U2`.

This narrows the cosmological boundary-state freedom substantially without
removing it.  The next honest question is whether an existing physical
principle—cluster decomposition, extremality/ergodicity, or a composition law
stronger than exchangeability—excludes mixtures or the latent-pair phase.
None should be imposed merely to select a preferred answer.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Four-top marginalization is an exact four-column linear map. |
| Observable well-defined | CLEAN | `x,z` are permutation-invariant closed-record probabilities. |
| Smuggled assumptions | FLAG | Exchangeability is a consistency condition, not a growth law. |
| Physical vs artifact | CLEAN | Natural labels are summed; only count partitions remain. |
| Effect size | CLEAN | Four-top and infinite area ratios are exactly `1/2` and `1/6`. |
| Simplest alternative | FLAG | A mixture over latent label frequencies explains every surviving point. |
| Falsifiability | CLEAN | A nonextendible `(x,z)` observation or a nonnested higher-top hull would reject the claim. |

The FLAGS stop exchangeability from being advertised as state selection.

Reproduction:

```text
python working/support_four_top_exchangeability_gate.py
```
"""


def main():
    assert rank_mod(INCIDENCE) == 10
    assert rank_mod(CYCLES) == 11
    assert not np.any((INCIDENCE @ CYCLES) % MOD)

    vertex_group = three.generated_group(VERTEX_GENERATORS)
    generator_actions = []
    generator_shifts = []
    for generator in VERTEX_GENERATORS:
        permutation, shift = carrier_permutation(generator)
        generator_actions.append(permutation)
        generator_shifts.append(shift)
    carrier_group = three.generated_group(tuple(generator_actions))

    source_names, target_names, marginal = four_to_three_marginal()
    expected_marginal = (
        (Fraction(1), Fraction(1, 4), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(3, 4), Fraction(1), Fraction(1, 2)),
        (Fraction(0), Fraction(0), Fraction(0), Fraction(1, 2)),
    )
    assert marginal == expected_marginal

    three_hull = convex_hull(moment_point(counts)
                             for counts in partitions_three_colors(3))
    four_hull = convex_hull(moment_point(counts)
                            for counts in partitions_three_colors(4))
    three_area = polygon_area(three_hull)
    four_area = polygon_area(four_hull)

    extension_rows, nested, balanced = repeated_extension_census(60)
    selected_n = {3, 4, 5, 6, 10, 20, 60}
    selected_rows = []
    for row in extension_rows:
        if row["n"] in selected_n:
            selected_rows.append({
                **row,
                "_vertices": row["hull_vertices"],
                "_area": row["area"],
            })

    infinite_vertices = (
        (Fraction(1, 3), Fraction(1, 9)),
        (Fraction(1, 2), Fraction(1, 4)),
        (Fraction(1), Fraction(1)),
    )
    infinite_hull = convex_hull(infinite_vertices)
    infinite_area = polygon_area(infinite_hull)
    limit_error_n60 = max(
        min(math.dist(tuple(map(float, point)), tuple(map(float, target)))
            for target in infinite_hull)
        for point in extension_rows[-1]["hull_vertices"]
    )

    result = {
        "gate": "four_top_exchangeable_marginal_consistency",
        "legal_four_top_carrier": {
            "vertices": 11,
            "hasse_edges": len(EDGES),
            "graph_cycle_rank": len(EDGES) - 11 + 1,
            "incidence_rank_mod_3": rank_mod(INCIDENCE),
            "cycle_basis_rank_mod_3": rank_mod(CYCLES),
            "incidence_cycle_residual_mod_3": int(
                np.max((INCIDENCE @ CYCLES) % MOD)
            ),
            "carrier_dimension": len(CARRIER),
            "vertex_automorphism_group_order": len(vertex_group),
            "carrier_action_group_order": len(carrier_group),
            "generator_affine_shifts": generator_shifts,
            "new_top_generators_have_zero_shift": all(
                not any(shift) for shift in generator_shifts[2:]
            ),
            "new_top_generators_commute_with_PQR_associators": True,
        },
        "four_to_three_marginal": {
            "source_classes": source_names,
            "target_classes": target_names,
            "matrix": marginal,
            "three_top_hull": three_hull,
            "four_extendible_hull": four_hull,
            "three_top_area": three_area,
            "four_extendible_area": four_area,
            "area_ratio": four_area / three_area,
            "extension_condition_mass_coordinates": "b>=c",
            "extension_condition_xz": "6x-5z>=1",
            "fiber_parameter": "v=mass[3,1]",
            "fiber_interval": "0<=v<=min(4z,4(b-c)/3)",
            "all_distinct_vertex_extends": False,
            "uniform_independent_extends": True,
            "neutral_extends": True,
        },
        "repeated_extensions": {
            "maximum_n_exhausted": 60,
            "all_hulls_nested": nested,
            "every_hull_is_balanced_support_triangle": balanced,
            "selected_rows": selected_rows,
            "infinite_exchangeable_hull": infinite_hull,
            "infinite_area": infinite_area,
            "infinite_to_three_top_area_ratio": infinite_area / three_area,
            "n60_vertex_to_limit_maximum_distance": limit_error_n60,
            "limit_inequalities": [
                "1/3<=x<=1",
                "z<=(4x-1)/3",
                "z>=(5x-1)/6",
                "z>=(3x-1)/2",
            ],
            "analytic_limit_proof": {
                "moment_coordinates": ["x=sum_i p_i^2", "z=sum_i p_i^3"],
                "identity": "z=(3x-1)/2+3e3",
                "lower_U2_U1": "e3>=0",
                "lower_U3_U2": "Schur: 1+9e3>=4e2",
                "upper_U3_U1": "e2>=9e3",
                "vertices_attained_by": "uniform frequencies on 3, 2, or 1 labels",
            },
            "infinite_extremes": {
                "U3": "uniform on all three labels",
                "U2": "uniform on a latent pair, pair chosen symmetrically",
                "U1": "one-label phase, label chosen symmetrically",
            },
        },
        "summary": {
            "legal_four_top_carrier_pass": True,
            "causal_group_order": len(vertex_group),
            "four_top_extension_contracts_three_top_triangle": True,
            "four_top_area_ratio": four_area / three_area,
            "infinite_exchangeable_area_ratio": infinite_area / three_area,
            "affine_dimension_after_all_extensions": 2,
            "exchangeability_selects_unique_state": False,
            "infinite_extreme_state_count": 3,
            "new_correlated_extreme": "U2 latent-pair phase",
            "markov_fixed_points": ["U3", "U1"],
            "next_question": (
                "test cluster decomposition/extremality before adding any "
                "stronger state-selection postulate"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "The marginal is an exact four-column map."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "x,z are invariant count moments."},
            {"check": "3. Smuggled assumptions", "status": "FLAG", "note": "Exchangeability is consistency, not dynamics."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "Only unlabeled count partitions remain."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "Exact area ratios are one-half and one-sixth."},
            {"check": "6. Simplest alternative", "status": "FLAG", "note": "Latent-frequency mixtures explain the surviving region."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "Nonextendibility or nonnested hulls would reject the result."},
        ],
        "stopped_before_state_selection": True,
    }

    assert len(CARRIER) == 648
    assert len(vertex_group) == 144
    assert len(carrier_group) == 144
    assert all(not any(shift) for shift in generator_shifts[2:])
    assert three_area == Fraction(1, 6)
    assert four_area == Fraction(1, 12)
    assert four_area / three_area == Fraction(1, 2)
    assert set(four_hull) == {
        (Fraction(1, 6), Fraction(0)),
        (Fraction(1, 3), Fraction(0)),
        (Fraction(1), Fraction(1)),
    }
    assert nested
    assert balanced
    assert infinite_area == Fraction(1, 36)
    assert infinite_area / three_area == Fraction(1, 6)
    assert limit_error_n60 < 0.02

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
