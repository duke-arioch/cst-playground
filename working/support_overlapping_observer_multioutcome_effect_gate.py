"""Exact five-outcome overlap gate for observer-readable geometry effects.

The completed diamond has five parent-automorphism orbits of children.  After
absorbing orbit sizes, a D53 effect family is a pair A,B in Delta_5: the
geometry-orbit distributions conditional on zero and nonzero public holonomy.

For overlapping theta records (a,b) and (b,c), this gate classifies when the
two copies of that five-outcome family are conditional marginals of one
positive complete instrument on the glued record (a,b,c).  The normalized
Haar conditional expectation is explicit conditional input.

Everything is exact over Fraction.  No optimization solver is used.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_overlapping_observer_multioutcome_effect_gate.json"
REPORT_PATH = HERE / "support_overlapping_observer_multioutcome_effect_gate_result.md"
M = 5
F3 = range(3)
OUTCOMES = range(M)
ORBIT_SIZES = (1, 1, 1, 1, 2)
STATES = tuple(itertools.product(F3, repeat=3))


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def basis(index):
    return tuple(Fraction(int(item == index)) for item in OUTCOMES)


def add(*vectors):
    return tuple(sum(values) for values in zip(*vectors))


def scale(factor, vector):
    return tuple(factor * value for value in vector)


def sub(first, second):
    return tuple(left - right for left, right in zip(first, second))


def rational_rank(rows):
    matrix = [list(map(Fraction, row)) for row in rows]
    if not matrix:
        return 0
    row = 0
    for column in range(len(matrix[0])):
        pivot = next(
            (index for index in range(row, len(matrix)) if matrix[index][column]),
            None,
        )
        if pivot is None:
            continue
        matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
        pivot_value = matrix[row][column]
        matrix[row] = [value / pivot_value for value in matrix[row]]
        for index in range(len(matrix)):
            if index == row or matrix[index][column] == 0:
                continue
            factor = matrix[index][column]
            matrix[index] = [
                left - factor * right
                for left, right in zip(matrix[index], matrix[row])
            ]
        row += 1
        if row == len(matrix):
            break
    return row


def candidate(i, j, k):
    """Image of vertices X=e_i, Y=e_j, U=e_k of Delta_5^3."""
    x, y, u = basis(i), basis(j), basis(k)
    a_distribution = scale(Fraction(1, 3), add(x, scale(2, y)))
    b_distribution = scale(Fraction(1, 3), add(y, scale(2, u)))
    return a_distribution, b_distribution


def compatibility_excess(a_distribution, b_distribution):
    return sum(
        max(Fraction(0), a_value - 2 * b_value)
        for a_value, b_value in zip(a_distribution, b_distribution)
    )


def overlap_capacity(a_distribution, b_distribution):
    return sum(
        min(Fraction(3, 2) * a_value, 3 * b_value)
        for a_value, b_value in zip(a_distribution, b_distribution)
    )


def compatible(a_distribution, b_distribution):
    return compatibility_excess(a_distribution, b_distribution) <= Fraction(1, 3)


def binary_subset_compatible(a_distribution, b_distribution):
    for mask in range(1 << M):
        a_value = sum(a_distribution[i] for i in OUTCOMES if mask & (1 << i))
        b_value = sum(b_distribution[i] for i in OUTCOMES if mask & (1 << i))
        if a_value - 2 * b_value > Fraction(1, 3):
            return False
        if -a_value + 2 * b_value > Fraction(4, 3):
            return False
    return True


def choose_middle_distribution(a_distribution, b_distribution):
    caps = tuple(
        min(Fraction(3, 2) * a_value, 3 * b_value)
        for a_value, b_value in zip(a_distribution, b_distribution)
    )
    if sum(caps) < 1:
        return None
    remaining = Fraction(1)
    middle = []
    for cap in caps:
        value = min(cap, remaining)
        middle.append(value)
        remaining -= value
    assert remaining == 0
    return tuple(middle)


def reconstruct_xyz(a_distribution, b_distribution):
    middle = choose_middle_distribution(a_distribution, b_distribution)
    if middle is None:
        return None
    zero_zero = sub(scale(3, a_distribution), scale(2, middle))
    nonzero_nonzero = scale(
        Fraction(1, 2), sub(scale(3, b_distribution), middle)
    )
    return zero_zero, middle, nonzero_nonzero


def joint_instrument(x_distribution, y_distribution, u_distribution):
    b_distribution = scale(
        Fraction(1, 3), add(y_distribution, scale(2, u_distribution))
    )
    joint = {}
    for a, b, c in STATES:
        if b != 0:
            values = b_distribution
        elif a == 0 and c == 0:
            values = x_distribution
        elif a == 0 or c == 0:
            values = y_distribution
        else:
            values = u_distribution
        joint[(a, b, c)] = values
    return joint


def verify_joint(a_distribution, b_distribution, joint):
    positive = all(
        all(value >= 0 for value in distribution)
        for distribution in joint.values()
    )
    complete = all(sum(distribution) == 1 for distribution in joint.values())
    marginal_a = True
    marginal_b = True
    for a, b in itertools.product(F3, repeat=2):
        obtained = tuple(
            sum(joint[(a, b, c)][outcome] for c in F3) / 3
            for outcome in OUTCOMES
        )
        expected = a_distribution if (a, b) == (0, 0) else b_distribution
        marginal_a &= obtained == expected
    for b, c in itertools.product(F3, repeat=2):
        obtained = tuple(
            sum(joint[(a, b, c)][outcome] for a in F3) / 3
            for outcome in OUTCOMES
        )
        expected = a_distribution if (b, c) == (0, 0) else b_distribution
        marginal_b &= obtained == expected

    outer_swap = all(
        joint[(a, b, c)] == joint[(c, b, a)] for a, b, c in STATES
    )
    stabilizer = True
    transformations = 0
    for scale_a, scale_b, scale_c in itertools.product((1, 2), repeat=3):
        for shear_a, shear_c in itertools.product(F3, repeat=2):
            transformations += 1
            for a, b, c in STATES:
                transformed = (
                    (scale_a * a + shear_a * b) % 3,
                    scale_b * b % 3,
                    (shear_c * b + scale_c * c) % 3,
                )
                stabilizer &= joint[(a, b, c)] == joint[transformed]
    return {
        "positive": positive,
        "pointwise_complete": complete,
        "chart_A_marginal_exact": marginal_a,
        "chart_B_marginal_exact": marginal_b,
        "outer_chart_swap_covariant": outer_swap,
        "overlap_stabilizer_covariant": stabilizer,
        "overlap_stabilizer_transformations": transformations,
    }


def score(functional, point):
    p, q = functional
    a_distribution, b_distribution = point
    return sum(left * right for left, right in zip(p, a_distribution)) + sum(
        left * right for left, right in zip(q, b_distribution)
    )


def exposing_functional(i, j, k):
    """Expose every candidate except the obstruction pattern i=k!=j."""
    if i == k and j != i:
        return None
    p = [Fraction(0) for _ in OUTCOMES]
    q = [Fraction(0) for _ in OUTCOMES]
    if i == j == k:
        p[i] = 1
        q[i] = 1
    elif i == j:
        p[i] = 1
        q[k] = 1
    elif j == k:
        p[i] = 1
        q[k] = 3
    else:
        # Here i,j,k are pairwise distinct because i=k!=j was removed.
        p[i] = 1
        p[j] = Fraction(3, 4)
        q[k] = 1
        q[j] = Fraction(3, 4)
    return tuple(p), tuple(q)


def nonvertex_decomposition(i, j):
    """Exact decomposition of P(i,j,i), i!=j, into three other candidates."""
    return (
        (Fraction(2, 7), (i, i, i)),
        (Fraction(1, 7), (i, j, j)),
        (Fraction(4, 7), (j, j, i)),
    )


def total_variation(first, second):
    return sum(abs(left - right) for left, right in zip(first, second)) / 2


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


def main():
    labels = tuple(itertools.product(OUTCOMES, repeat=3))
    points = {label: candidate(*label) for label in labels}
    unique_points = len(set(points.values()))

    # The image of Delta_5^3 is the convex hull of these 125 candidates.
    # Classify them exactly: 20 have an explicit convex decomposition, and
    # each of the other 105 has an explicit uniquely maximizing functional.
    nonvertices = []
    decomposition_failures = 0
    exposed_vertices = []
    exposure_failures = 0
    for label, point in points.items():
        i, j, k = label
        if i == k and j != i:
            nonvertices.append(label)
            decomposition = nonvertex_decomposition(i, j)
            reconstructed_a = tuple(
                sum(weight * points[target][0][outcome]
                    for weight, target in decomposition)
                for outcome in OUTCOMES
            )
            reconstructed_b = tuple(
                sum(weight * points[target][1][outcome]
                    for weight, target in decomposition)
                for outcome in OUTCOMES
            )
            decomposition_failures += (
                reconstructed_a != point[0]
                or reconstructed_b != point[1]
                or sum(weight for weight, _target in decomposition) != 1
            )
        else:
            exposed_vertices.append(label)
            functional = exposing_functional(i, j, k)
            target_score = score(functional, point)
            maximizers = tuple(
                other for other, other_point in points.items()
                if score(functional, other_point) == target_score
            )
            exposure_failures += maximizers != (label,)

    base = points[exposed_vertices[0]]
    difference_rows = []
    for label in exposed_vertices[1:]:
        point = points[label]
        difference_rows.append(
            sub(point[0], base[0]) + sub(point[1], base[1])
        )
    affine_dimension = rational_rank(difference_rows)

    # Every product-simplex vertex gives an explicit positive complete joint
    # instrument.  Nonvertices are still valid points; they are merely not
    # extreme after projection to (A,B).
    joint_failures = 0
    worst_transform_count = 0
    for i, j, k in labels:
        a_distribution, b_distribution = points[(i, j, k)]
        joint = joint_instrument(basis(i), basis(j), basis(k))
        checks = verify_joint(a_distribution, b_distribution, joint)
        worst_transform_count = max(
            worst_transform_count, checks["overlap_stabilizer_transformations"]
        )
        joint_failures += not all(
            value for key, value in checks.items()
            if key != "overlap_stabilizer_transformations"
        )

    # Exact finite corroboration of the analytic equivalences and constructive
    # sufficiency on a nontrivial rational simplex grid.
    grid = tuple(
        tuple(Fraction(value, 4) for value in composition)
        for composition in compositions(4, M)
    )
    criterion_failures = 0
    construction_failures = 0
    feasible_grid_pairs = 0
    for a_distribution in grid:
        for b_distribution in grid:
            criterion = compatible(a_distribution, b_distribution)
            criterion_failures += criterion != binary_subset_compatible(
                a_distribution, b_distribution
            )
            criterion_failures += criterion != (
                overlap_capacity(a_distribution, b_distribution) >= 1
            )
            xyz = reconstruct_xyz(a_distribution, b_distribution)
            criterion_failures += criterion != (xyz is not None)
            if xyz is not None:
                feasible_grid_pairs += 1
                x_distribution, y_distribution, u_distribution = xyz
                construction_failures += not (
                    all(value >= 0 for value in x_distribution)
                    and all(value >= 0 for value in y_distribution)
                    and all(value >= 0 for value in u_distribution)
                    and sum(x_distribution) == 1
                    and sum(y_distribution) == 1
                    and sum(u_distribution) == 1
                    and scale(Fraction(1, 3), add(
                        x_distribution, scale(2, y_distribution)
                    )) == a_distribution
                    and scale(Fraction(1, 3), add(
                        y_distribution, scale(2, u_distribution)
                    )) == b_distribution
                )

    # Compare the 25 sharp D53 extrema A=e_i, B=e_k.
    old_extreme_rows = []
    for zero_outcome, nonzero_outcome in itertools.product(OUTCOMES, repeat=2):
        a_distribution = basis(zero_outcome)
        b_distribution = basis(nonzero_outcome)
        old_extreme_rows.append({
            "zero_sector_orbit": zero_outcome,
            "nonzero_sector_orbit": nonzero_outcome,
            "fiber_blind": zero_outcome == nonzero_outcome,
            "overlap_compatible": compatible(a_distribution, b_distribution),
        })

    vertex_tvs = tuple(
        total_variation(*points[label]) for label in exposed_vertices
    )
    tv_histogram = {
        str(value): vertex_tvs.count(value) for value in sorted(set(vertex_tvs))
    }
    maximum_tv = max(vertex_tvs)
    scalar_vertices = sum(points[label][0] == points[label][1]
                          for label in exposed_vertices)

    decisions = {
        "multioutcome_compatibility_is_exactly_excess_at_most_one_third": (
            criterion_failures == 0
        ),
        "compatibility_equals_all_binary_C54_coarse_grainings": (
            criterion_failures == 0
        ),
        "compatible_body_has_full_affine_dimension_eight": affine_dimension == 8,
        "compatible_body_has_105_exact_vertices": (
            unique_points == 125
            and len(nonvertices) == 20
            and len(exposed_vertices) == 105
            and decomposition_failures == 0
            and exposure_failures == 0
        ),
        "all_125_product_vertex_images_have_covariant_joint_instruments": (
            joint_failures == 0 and worst_transform_count == 72
        ),
        "every_non_scalar_sharp_D53_extreme_is_excluded": (
            sum(row["overlap_compatible"] for row in old_extreme_rows) == 5
            and all(
                row["overlap_compatible"] == row["fiber_blind"]
                for row in old_extreme_rows
            )
        ),
        "non_scalar_unsharp_extremes_survive": (
            scalar_vertices == 5 and len(exposed_vertices) - scalar_vertices == 100
        ),
        "maximum_zero_nonzero_geometry_TV_is_two_thirds": (
            maximum_tv == Fraction(2, 3)
        ),
        "overlap_selects_a_unique_geometry_effect_family": False,
        "sequential_local_channel_composition_is_certified": False,
        "a_global_all_causet_growth_law_is_derived": False,
    }
    expected_false = {
        "overlap_selects_a_unique_geometry_effect_family",
        "sequential_local_channel_composition_is_certified",
        "a_global_all_causet_growth_law_is_derived",
    }
    all_tests_pass = all(
        (not value) if key in expected_false else value
        for key, value in decisions.items()
    )

    premortem = [
        {"check": "1. Analytical test first", "status": "CLEAN", "note": "The problem reduces exactly to the image of three five-simplices; enumeration only audits the closed-form theorem."},
        {"check": "2. Observable well-defined", "status": "CLEAN", "note": "A and B are probability distributions on the five intrinsic parent-automorphism orbits, conditioned on gauge-invariant public record sectors."},
        {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "Canonical Haar restriction, use of the same geometry question in both charts, and binary-to-multioutcome completeness are explicit; no point is adopted as law."},
        {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "The theorem is an exact transportation/image statement, and joint witnesses are invariant under all 72 overlap-stabilizer transformations and outer-chart exchange."},
        {"check": "5. Effect size", "status": "CLEAN", "note": "The geometry response is measured by exact total variation and remains bounded above and attained at 2/3."},
        {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The loss of sharp effects is identified as ordinary marginal positivity, not interpreted as a new quantum-gravity force or observer-caused collapse."},
        {"check": "7. Falsifiability", "status": "CLEAN", "note": "A compatible pair with excess above 1/3, a failed constructive lift, a different exact vertex count, or a surviving non-scalar D53 sharp extreme would falsify the result."},
    ]

    payload = {
        "title": "Overlapping-observer five-outcome effect gate",
        "status": "conditional exact multioutcome effect classification",
        "scope": {
            "geometry_outcomes": "five completed-diamond child orbits with sizes (1,1,1,1,2)",
            "coordinates": "A_i=|O_i|a_i and B_i=|O_i|b_i are zero/nonzero-sector orbit-total distributions in Delta_5",
            "observer_records": "overlapping theta charts (a,b) and (b,c) inside public H1=F3^3",
            "conditional_input": "canonical normalized-Haar expectation over each private trit",
            "excluded": [
                "selection of one effect family",
                "sequential local Lueder compatibility",
                "arbitrary-cover or all-causet channel composition",
                "growth-drive and publication-trigger derivation",
            ],
        },
        "theorem": {
            "simplex_image": "A=(X+2Y)/3, B=(Y+2U)/3 for X,Y,U in Delta_5",
            "compatibility_criterion": "sum_i max(A_i-2B_i,0)<=1/3",
            "capacity_criterion": "sum_i min(3A_i/2,3B_i)>=1",
            "binary_coarse_graining_criterion": "for every outcome subset S, (A(S),B(S)) lies in the C54 hexagon",
            "affine_dimension": affine_dimension,
            "candidate_product_vertices": len(labels),
            "exact_vertices": len(exposed_vertices),
            "nonvertex_pattern": "i=k!=j",
            "nonvertices": nonvertices,
            "scalar_vertices": scalar_vertices,
            "non_scalar_vertices": len(exposed_vertices) - scalar_vertices,
            "maximum_geometry_total_variation": maximum_tv,
            "vertex_TV_histogram": tv_histogram,
        },
        "exact_certificates": {
            "unique_candidate_images": unique_points,
            "nonvertex_decomposition_failures": decomposition_failures,
            "exposing_functional_failures": exposure_failures,
            "joint_instrument_failures": joint_failures,
            "overlap_stabilizer_transformations": worst_transform_count,
            "rational_simplex_grid_distributions": len(grid),
            "rational_simplex_grid_pairs": len(grid) ** 2,
            "feasible_grid_pairs": feasible_grid_pairs,
            "criterion_equivalence_failures": criterion_failures,
            "constructive_recovery_failures": construction_failures,
        },
        "D53_sharp_extreme_control": {
            "total_extremes": len(old_extreme_rows),
            "compatible_extremes": sum(row["overlap_compatible"] for row in old_extreme_rows),
            "compatible_non_scalar_extremes": sum(
                row["overlap_compatible"] and not row["fiber_blind"]
                for row in old_extreme_rows
            ),
            "rows": old_extreme_rows,
        },
        "premortem": premortem,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
        "interpretation": (
            "Full five-outcome completeness preserves the binary C54 obstruction exactly. "
            "It excludes every deterministic non-scalar extreme of the original D53 product of simplices, "
            "so overlap-compatible geometry response must be unsharp in at least one record sector. "
            "Nevertheless the compatible body remains eight-dimensional and has 100 non-scalar extreme points; "
            "overlap enforces softness but still does not select a law."
        ),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    report = f"""# Overlapping-observer five-outcome effect gate

## Decision

**FULL OUTCOME COMPLETENESS EXCLUDES EVERY NON-SCALAR SHARP D53 EXTREME, BUT
DOES NOT SELECT A LAW.**

Let `A,B in Delta_5` be the completed-diamond geometry-orbit distributions
conditional on zero and nonzero public holonomy. Conditional on the canonical
Haar restriction for the overlapping theta charts `(a,b)` and `(b,c)`, one
positive complete joint effect family on `(a,b,c)` exists exactly when

```text
sum_i max(A_i-2B_i,0) <= 1/3.
```

Equivalently, every binary coarse-graining of the five geometry outcomes must
lie in the C54 hexagon.

## Constructive normal form

Compatibility is equivalent to the existence of three probability
distributions `X,Y,U in Delta_5` such that

```text
A = (X+2Y)/3,
B = (Y+2U)/3.
```

Here `X` is the outcome distribution when both private theta coordinates are
zero, `Y` when exactly one is zero, and `U` when neither is zero. For shared
`b!=0`, the joint distribution is constantly `B`. This construction is
positive, pointwise complete, has both required chart marginals, and is
covariant under all {worst_transform_count} linear transformations preserving
the overlap pattern.

## Exact compatible polytope

The original D53 normalized body is `Delta_5 x Delta_5`, of affine dimension
eight with 25 sharp vertices. The overlap-compatible body:

- still has affine dimension `{affine_dimension}`;
- has `{len(exposed_vertices)}` exact vertices;
- has `{scalar_vertices}` fibre-blind vertices and
  `{len(exposed_vertices)-scalar_vertices}` non-scalar vertices;
- has maximum exact zero/nonzero geometry TV `{maximum_tv}`.

Its vertex candidates are

```text
A=(e_i+2e_j)/3,   B=(e_j+2e_k)/3.
```

Of the 125 triples `(i,j,k)`, exactly 20 with `i=k!=j` are nonextreme. Each has
the exact decomposition

```text
P(i,j,i) = (2/7)P(i,i,i) + (1/7)P(i,j,j) + (4/7)P(j,j,i).
```

Every other candidate is exposed by an explicit rational linear functional,
giving 105 vertices without numerical hull inference.

## The important contraction

At a sharp D53 vertex, the zero sector chooses one geometry orbit with
certainty and the nonzero sector chooses another. Only the five fibre-blind
choices in which those orbits agree survive overlap. **All 20 non-scalar sharp
vertices fail.**

Non-scalar response is not eliminated. It becomes irreducibly unsharp: among
the new compatible vertices, 100 are non-scalar, but at least one of `A` and
`B` is a nontrivial mixture. Eighty vertices attain TV `2/3`, twenty have TV
`1/3`, and the five scalar vertices have TV zero.

## Meaning

This is a stronger conclusion than the binary gate, but not a selector.
Causal overlap forbids deterministic public-holonomy sectors from commanding
different definite geometries. Any observer-compatible state-to-geometry
response must contain a minimum amount of softness/noise. Yet the admissible
body retains full affine dimension and a large continuum of choices.

The origin of the constraint is ordinary positivity and common-marginal
consistency. It is not evidence by itself for a quantum-gravity force, a Born
rule, or observer-caused collapse. Because the joint effects are diagonal,
their square roots do provide a one-shot global nondemolition CP instrument;
this does not certify repeated sequential-local composition or an all-causet
growth functor.

## Exact audit

- 125 product-simplex vertex instruments checked;
- 105 unique exposed vertices and 20 exact decompositions;
- {len(grid)**2} rational simplex pairs checked;
- criterion-equivalence failures: `{criterion_failures}`;
- constructive-recovery failures: `{construction_failures}`;
- joint positivity/completeness/marginal/covariance failures: `{joint_failures}`.

All seven premortem checks are clean. The Haar restriction and the effect-level
scope remain explicit conditional inputs.

Reproduce with:

```text
python working/support_overlapping_observer_multioutcome_effect_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print(json.dumps(serializable({
        "affine_dimension": affine_dimension,
        "candidate_images": unique_points,
        "exact_vertices": len(exposed_vertices),
        "non_scalar_vertices": len(exposed_vertices) - scalar_vertices,
        "compatible_D53_sharp_extremes": sum(
            row["overlap_compatible"] for row in old_extreme_rows
        ),
        "compatible_D53_non_scalar_sharp_extremes": sum(
            row["overlap_compatible"] and not row["fiber_blind"]
            for row in old_extreme_rows
        ),
        "maximum_geometry_TV": maximum_tv,
        "grid_pairs": len(grid) ** 2,
        "criterion_failures": criterion_failures,
        "construction_failures": construction_failures,
        "joint_failures": joint_failures,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
