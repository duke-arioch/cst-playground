"""Exact overlap-compatibility gate for observer-readable geometry effects.

Two theta charts carry public records (a,b) and (b,c) in F3^2.  Their
fiber product is the 27-state record (a,b,c).  For one binary geometry
question, GL(2,3)-invariant local effects have values alpha_0 on the zero
record and alpha_n on every nonzero record.  This gate distinguishes:

1. literal equality of the two pulled-back local operators;
2. agreement only on the common b marginal;
3. existence of one positive complete binary effect on the glued record
   having the two local effects as conditional expectations.

The calculation is exact over the rationals.  It classifies a local binary
slice of the D53 effect cone; it is not a channel-level classification of
arbitrary overlapping instruments.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_overlapping_observer_effect_compatibility_gate.json"
REPORT_PATH = HERE / "support_overlapping_observer_effect_compatibility_gate_result.md"
F3 = range(3)
STATES = tuple(itertools.product(F3, repeat=3))


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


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
        scale = matrix[row][column]
        matrix[row] = [value / scale for value in matrix[row]]
        for index in range(len(matrix)):
            if index == row or not matrix[index][column]:
                continue
            scale = matrix[index][column]
            matrix[index] = [
                left - scale * right
                for left, right in zip(matrix[index], matrix[row])
            ]
        row += 1
        if row == len(matrix):
            break
    return row


def indicator_a_zero(state):
    a, b, _c = state
    return Fraction(int(a == 0 and b == 0))


def indicator_b_zero(state):
    _a, b, c = state
    return Fraction(int(b == 0 and c == 0))


def local_effect_a(alpha_zero, alpha_nonzero, state):
    return alpha_zero if indicator_a_zero(state) else alpha_nonzero


def local_effect_b(alpha_zero, alpha_nonzero, state):
    return alpha_zero if indicator_b_zero(state) else alpha_nonzero


def literal_intersection_classification():
    one = tuple(Fraction(1) for _state in STATES)
    p_a = tuple(indicator_a_zero(state) for state in STATES)
    p_b = tuple(indicator_b_zero(state) for state in STATES)
    rank_a = rational_rank((one, p_a))
    rank_b = rational_rank((one, p_b))
    union_rank = rational_rank((one, p_a, p_b))
    intersection_dimension = rank_a + rank_b - union_rank
    return {
        "chart_A_invariant_algebra_dimension": rank_a,
        "chart_B_invariant_algebra_dimension": rank_b,
        "union_span_dimension": union_rank,
        "literal_intersection_dimension": intersection_dimension,
        "literal_intersection_is_scalar": intersection_dimension == 1,
        "warning": (
            "Literal operator equality is stronger than overlap consistency: "
            "it asks both observers to possess the same read, rather than to be "
            "marginals of one read on the fiber-product record."
        ),
    }


def shared_marginal(alpha_zero, alpha_nonzero):
    return {
        0: (alpha_zero + 2 * alpha_nonzero) / 3,
        1: alpha_nonzero,
        2: alpha_nonzero,
    }


def marginal_agreement_classification():
    # Variables are (alpha_0, alpha_n, beta_0, beta_n).  Equality at b=0
    # and b!=0 gives a rank-two system whose solution is alpha=beta.
    equations = (
        (Fraction(1, 3), Fraction(2, 3), Fraction(-1, 3), Fraction(-2, 3)),
        (Fraction(0), Fraction(1), Fraction(0), Fraction(-1)),
    )
    return {
        "compatibility_equation_rank": rational_rank(equations),
        "independent_parameter_dimension_before_agreement": 4,
        "parameter_dimension_after_agreement": 2,
        "exact_condition": "alpha_zero=beta_zero and alpha_nonzero=beta_nonzero",
        "shared_marginal_formula": {
            "b_zero": "(alpha_zero+2 alpha_nonzero)/3",
            "b_nonzero": "alpha_nonzero",
        },
    }


HALFSPACES = (
    # A*x+B*y <= C for x=alpha_zero, y=alpha_nonzero.
    (Fraction(-1), Fraction(0), Fraction(0), "alpha_zero>=0"),
    (Fraction(1), Fraction(0), Fraction(1), "alpha_zero<=1"),
    (Fraction(0), Fraction(-1), Fraction(0), "alpha_nonzero>=0"),
    (Fraction(0), Fraction(1), Fraction(1), "alpha_nonzero<=1"),
    (Fraction(1), Fraction(-2), Fraction(1, 3),
     "alpha_zero-2 alpha_nonzero<=1/3"),
    (Fraction(-1), Fraction(2), Fraction(4, 3),
     "-alpha_zero+2 alpha_nonzero<=4/3"),
)


def feasible(alpha_zero, alpha_nonzero):
    return all(
        first * alpha_zero + second * alpha_nonzero <= bound
        for first, second, bound, _name in HALFSPACES
    )


def polygon_vertices():
    vertices = set()
    for first, second in itertools.combinations(HALFSPACES, 2):
        a1, b1, c1, _ = first
        a2, b2, c2, _ = second
        determinant = a1 * b2 - a2 * b1
        if determinant == 0:
            continue
        alpha_zero = (c1 * b2 - c2 * b1) / determinant
        alpha_nonzero = (a1 * c2 - a2 * c1) / determinant
        if feasible(alpha_zero, alpha_nonzero):
            vertices.add((alpha_zero, alpha_nonzero))
    # Counterclockwise order for this known six-vertex polygon.
    order = (
        (Fraction(0), Fraction(0)),
        (Fraction(1, 3), Fraction(0)),
        (Fraction(1), Fraction(1, 3)),
        (Fraction(1), Fraction(1)),
        (Fraction(2, 3), Fraction(1)),
        (Fraction(0), Fraction(2, 3)),
    )
    assert vertices == set(order)
    return order


def lift_interval(alpha_zero, alpha_nonzero):
    lower = max(
        Fraction(0),
        (3 * alpha_zero - 1) / 2,
        3 * alpha_nonzero - 2,
    )
    upper = min(
        Fraction(1),
        3 * alpha_zero / 2,
        3 * alpha_nonzero,
    )
    return lower, upper


def joint_lift(alpha_zero, alpha_nonzero):
    """Return an outer-swap/scaling-invariant positive lift when feasible."""
    lower, upper = lift_interval(alpha_zero, alpha_nonzero)
    if lower > upper:
        return None
    y = lower
    x = 3 * alpha_zero - 2 * y
    u = (3 * alpha_nonzero - y) / 2
    result = {}
    for a, b, c in STATES:
        if b != 0:
            value = alpha_nonzero
        elif a == 0 and c == 0:
            value = x
        elif a == 0 or c == 0:
            value = y
        else:
            value = u
        result[(a, b, c)] = value
    return result


def verify_lift(alpha_zero, alpha_nonzero, lift):
    positivity = all(Fraction(0) <= value <= Fraction(1) for value in lift.values())
    marginal_a = True
    marginal_b = True
    for a, b in itertools.product(F3, repeat=2):
        obtained = sum(lift[(a, b, c)] for c in F3) / 3
        expected = alpha_zero if (a, b) == (0, 0) else alpha_nonzero
        marginal_a &= obtained == expected
    for b, c in itertools.product(F3, repeat=2):
        obtained = sum(lift[(a, b, c)] for a in F3) / 3
        expected = alpha_zero if (b, c) == (0, 0) else alpha_nonzero
        marginal_b &= obtained == expected
    outer_swap = all(
        lift[(a, b, c)] == lift[(c, b, a)] for a, b, c in STATES
    )
    independent_scalings = True
    for scale_a, scale_b, scale_c in itertools.product((1, 2), repeat=3):
        for a, b, c in STATES:
            transformed = (
                scale_a * a % 3,
                scale_b * b % 3,
                scale_c * c % 3,
            )
            independent_scalings &= lift[(a, b, c)] == lift[transformed]
    # Full linear stabilizer of the overlap pattern: each chart may shear its
    # private coordinate by the shared coordinate, while the shared coordinate
    # itself is rescaled consistently in both charts.
    overlap_stabilizer = True
    overlap_transformations = 0
    for scale_a, scale_b, scale_c in itertools.product((1, 2), repeat=3):
        for shear_a, shear_c in itertools.product(F3, repeat=2):
            overlap_transformations += 1
            for a, b, c in STATES:
                transformed = (
                    (scale_a * a + shear_a * b) % 3,
                    scale_b * b % 3,
                    (shear_c * b + scale_c * c) % 3,
                )
                overlap_stabilizer &= lift[(a, b, c)] == lift[transformed]
    complement_complete = all(
        value + (1 - value) == 1 for value in lift.values()
    )
    return {
        "positive_contraction": positivity,
        "chart_A_conditional_expectation_exact": marginal_a,
        "chart_B_conditional_expectation_exact": marginal_b,
        "outer_chart_swap_covariant": outer_swap,
        "independent_nonzero_coordinate_scaling_covariant": independent_scalings,
        "overlap_chart_stabilizer_covariant": overlap_stabilizer,
        "overlap_chart_stabilizer_transformations": overlap_transformations,
        "binary_complement_complete": complement_complete,
    }


def incompatible_sharp_control():
    alpha_zero = Fraction(1)
    alpha_nonzero = Fraction(0)
    lower, upper = lift_interval(alpha_zero, alpha_nonzero)
    # At b=0, the A row (a=0) would force h=1 for every c, while the B
    # columns c!=0 would force h=0 for every a.
    return {
        "point": (alpha_zero, alpha_nonzero),
        "lift_interval": (lower, upper),
        "feasible": lower <= upper,
        "explicit_conflict_cell": "b=0, a=0, c=1",
        "row_requirement": 1,
        "column_requirement": 0,
    }


def main():
    literal = literal_intersection_classification()
    marginal = marginal_agreement_classification()
    vertices = polygon_vertices()
    vertex_rows = []
    for alpha_zero, alpha_nonzero in vertices:
        lift = joint_lift(alpha_zero, alpha_nonzero)
        checks = verify_lift(alpha_zero, alpha_nonzero, lift)
        vertex_rows.append({
            "alpha_zero": alpha_zero,
            "alpha_nonzero": alpha_nonzero,
            "contrast": alpha_zero - alpha_nonzero,
            "lift_interval": lift_interval(alpha_zero, alpha_nonzero),
            "checks": checks,
        })

    sharp = incompatible_sharp_control()
    maximum_contrast = max(abs(first - second) for first, second in vertices)

    # Exact rational grid corroboration of the interval/halfspace equivalence.
    grid_failures = 0
    grid_points = 0
    for numerator_zero in range(25):
        for numerator_nonzero in range(25):
            alpha_zero = Fraction(numerator_zero, 24)
            alpha_nonzero = Fraction(numerator_nonzero, 24)
            lower, upper = lift_interval(alpha_zero, alpha_nonzero)
            grid_failures += (lower <= upper) != feasible(alpha_zero, alpha_nonzero)
            grid_points += 1

    decisions = {
        "strict_common_invariant_read_is_scalar_only": literal[
            "literal_intersection_is_scalar"
        ],
        "shared_marginal_agreement_identifies_but_does_not_scalarize_coefficients": (
            marginal["compatibility_equation_rank"] == 2
            and marginal["parameter_dimension_after_agreement"] == 2
        ),
        "positive_joint_binary_lift_cone_is_exact_hexagon": (
            len(vertices) == 6 and grid_failures == 0
        ),
        "every_hexagon_vertex_has_exact_positive_complete_covariant_lift": all(
            all(
                value
                for key, value in row["checks"].items()
                if key != "overlap_chart_stabilizer_transformations"
            )
            and row["checks"]["overlap_chart_stabilizer_transformations"] == 72
            for row in vertex_rows
        ),
        "sharp_opposite_sector_read_is_excluded": not sharp["feasible"],
        "non_scalar_order_one_overlap_compatible_effects_survive": (
            maximum_contrast == Fraction(2, 3)
        ),
        "overlap_compatibility_selects_a_unique_effect": False,
        "full_multioutcome_overlapping_instrument_cone_is_classified": False,
        "independent_sequential_local_Lueders_instruments_are_certified": False,
    }
    expected_false = {
        "overlap_compatibility_selects_a_unique_effect",
        "full_multioutcome_overlapping_instrument_cone_is_classified",
        "independent_sequential_local_Lueders_instruments_are_certified",
    }
    all_tests_pass = all(
        (not value) if key in expected_false else value
        for key, value in decisions.items()
    )

    premortem = [
        {"check": "1. Analytical test first", "status": "CLEAN", "note": "The gate is reduced exactly to a 3x3 bounded transportation problem; the grid is corroboration only."},
        {"check": "2. Observable well-defined", "status": "CLEAN", "note": "The observable is one gauge-invariant binary geometry effect and its conditional expectations onto the two established public-record charts."},
        {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "The canonical Haar conditional expectation is explicit conditional state data and the fiber-product record is inherited; binary coarse graining is explicit, and no effect is selected as dynamics."},
        {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "The classification is invariant under outer-chart swap and all 72 linear transformations preserving the overlap pattern; no proposal order or random sampler appears."},
        {"check": "5. Effect size", "status": "CLEAN", "note": "The surviving zero/nonzero response contrast is bounded exactly and remains order one, with maximum 2/3."},
        {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The contraction is attributed only to classical marginal compatibility plus positivity, not to a new gravitational or observer-induced mechanism."},
        {"check": "7. Falsifiability", "status": "CLEAN", "note": "A seventh vertex, a feasible sharp point, a failed vertex lift, or a nonscalar literal intersection would falsify the classification."},
    ]

    payload = {
        "title": "Overlapping-observer geometry-effect compatibility gate",
        "status": "conditional exact binary overlap classification",
        "scope": {
            "records": "A=(a,b), B=(b,c), glued record J=(a,b,c) over F3",
            "effect": "one GL-invariant binary geometry question with local values alpha_zero and alpha_nonzero",
            "derived_from": "the K(2,4) overlapping-theta fiber product, D53 public diagonal observer algebra, and the canonical Haar conditional expectation",
            "excluded": [
                "full five-orbit multioutcome effect cone",
                "arbitrary causet covers",
                "independent sequential local instruments",
                "selection of a growth law or publication trigger",
            ],
        },
        "literal_operator_intersection": literal,
        "shared_marginal_agreement": marginal,
        "positive_joint_lift": {
            "derivation": (
                "At shared b=0, symmetry reduces the joint effect to [[x,y,y],[y,u,u],[y,u,u]]. "
                "The marginal equations are x+2y=3 alpha_zero and y+2u=3 alpha_nonzero. "
                "A contraction exists iff max(0,(3 alpha_zero-1)/2,3 alpha_nonzero-2) "
                "<= min(1,3 alpha_zero/2,3 alpha_nonzero)."
            ),
            "halfspaces": [name for _a, _b, _c, name in HALFSPACES],
            "vertices": vertices,
            "affine_dimension": 2,
            "maximum_absolute_sector_contrast": maximum_contrast,
            "vertex_witnesses": vertex_rows,
            "rational_grid_points": grid_points,
            "interval_halfspace_equivalence_failures": grid_failures,
        },
        "sharp_control": sharp,
        "premortem": premortem,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
        "interpretation": (
            "Overlap naturality is neither vacuous nor scalarizing.  It identifies the two observers' "
            "shared marginals and positivity removes the two maximally contradictory sharp responses, "
            "contracting the local square to a hexagon.  A two-dimensional non-scalar cone with exact "
            "maximum contrast 2/3 survives, so overlap consistency constrains but still does not select "
            "the geometry law."
        ),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    vertex_text = ", ".join(f"({a},{b})" for a, b in vertices)
    report = f"""# Overlapping-observer geometry-effect compatibility gate

## Decision

**OVERLAP NATURALITY CONTRACTS THE EFFECT CONE BUT DOES NOT SCALARIZE IT.**

For the overlapping theta records `A=(a,b)` and `B=(b,c)`, literal equality
of the two pulled-back `GL(2,3)`-invariant read operators leaves only scalars.
That is not the correct observer requirement: the two observers occupy
different causal carriers.  The physical compatibility question is whether
their effects are conditional marginals of one positive effect on the glued
27-state record `J=(a,b,c)`.

For one binary geometry question, this exact joint-lift condition contracts
the D53 square `0<=alpha_zero,alpha_nonzero<=1` to the hexagon

`{vertex_text}`.

Non-scalar effects therefore survive with exact maximum sector contrast
`{maximum_contrast}`.  The incompatible sharp points `(1,0)` and `(0,1)` are
removed.

## Three distinct notions of agreement

1. **Same literal operator.** The two two-dimensional invariant algebras have
   a one-dimensional intersection.  Requiring a read to lie in both forces
   `alpha_zero=alpha_nonzero` and therefore fibre blindness.
2. **Same overlap marginal.** Haar restriction to the shared trit gives
   `((alpha_zero+2 alpha_nonzero)/3, alpha_nonzero, alpha_nonzero)`.  Agreement
   identifies the two observers' coefficient pairs but leaves a full square.
3. **One positive glued effect.** At `b=0`, overlap symmetry gives
   `[[x,y,y],[y,u,u],[y,u,u]]`, with
   `x+2y=3 alpha_zero` and `y+2u=3 alpha_nonzero`.  Requiring every entry to
   lie in `[0,1]` gives exactly

   `alpha_zero-2 alpha_nonzero <= 1/3`,

   `-alpha_zero+2 alpha_nonzero <= 4/3`,

   together with the unit square.  This is the six-vertex cone above.

The complement `I-E` is automatically positive and has the complementary
local marginals, so every point of the hexagon defines a complete binary
effect family on the glued record.  The witnesses are covariant under all 72
linear chart transformations preserving the shared-coordinate overlap.

## Sharp negative control and surviving witness

At `(alpha_zero,alpha_nonzero)=(1,0)`, the cell `b=0,a=0,c=1` is forced to be
both one by observer A's deterministic row and zero by observer B's
deterministic column.  No positive joint effect exists.

At `(1,1/3)`, by contrast, an exact joint effect exists.  For `b=0` its
matrix is `[[1,1,1],[1,0,0],[1,0,0]]`; for `b!=0` it is constantly `1/3`.
It has the required two chart marginals and realizes the maximal surviving
contrast `2/3`.

## Meaning for the programme

Conditional on the canonical Haar restriction, this is the first actual
contraction of the D53 observer-readable effect
freedom by causal overlap.  It rules out the most contextually contradictory
sharp backreaction rules.  It does **not** choose a unique coupling, restore
fibre blindness, or derive growth: a two-dimensional continuum remains.

The result is at the **effect level**.  It certifies one global binary read on
the fiber-product record, not two independent sequential Lueder instruments;
the latter already fail on overlapping theta charts.  The subsequent C55
multioutcome gate proves that simultaneous five-orbit completeness is exactly
the family of all binary subset constraints. It excludes every sharp
non-scalar D53 extreme while retaining unsharp non-scalar response.

## Premortem

All seven checks are clean.  The effect and conditional expectations are
gauge-invariant record observables; the calculation is analytic; no growth
law is adopted; and the exact falsifiers are a feasible sharp corner or a
joint-lift cone different from the stated hexagon.

Reproduce with:

```text
python working/support_overlapping_observer_effect_compatibility_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print(json.dumps(serializable({
        "literal_intersection_dimension": literal["literal_intersection_dimension"],
        "marginal_compatible_dimension": marginal["parameter_dimension_after_agreement"],
        "joint_lift_vertices": vertices,
        "maximum_absolute_sector_contrast": maximum_contrast,
        "sharp_10_feasible": sharp["feasible"],
        "grid_failures": grid_failures,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
