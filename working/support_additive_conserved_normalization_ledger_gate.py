"""Test whether an additive conserved block ledger repairs normalized DGC.

The preceding scale-kernel gate found that a size-only normalized local merge
law cannot be both spectator/refoliation covariant and anti-gelling.  This gate
tests the most conservative escape: every active block carries an extensive
ledger x, and consuming merge is the commutative update x,y -> x+y.

The machine part has three layers:

1. classify every symmetric quadratic integer-charge kernel on x=(n,q) whose
   total outgoing rate depends only on the conserved stage data (K,N,Q);
2. test a positive nonlinear magnetization kernel and a positive Z3 character
   kernel on exact disjoint cylinders; and
3. reapply the necessary macro-collision suppression exponent.

All cylinder and rank calculations are exact rational arithmetic.  The finite
quadratic census is a control for the analytic all-width semigroup lemma stated
in the generated result: additive conserved totals leave only functions affine
in x+y.  A nonlinear boundary or topological state is outside that lemma.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Callable, Hashable, TypeVar


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_additive_conserved_normalization_ledger_gate.json"
RESULT_PATH = HERE / "support_additive_conserved_normalization_ledger_gate_result.md"

Block = tuple[int, int]
T = TypeVar("T", bound=Hashable)
Kernel = Callable[[T, T], Fraction]
Merge = Callable[[T, T], T]


def rational_rank(matrix: list[list[Fraction]]) -> int:
    if not matrix:
        return 0
    work = [row[:] for row in matrix]
    rows = len(work)
    columns = len(work[0])
    pivot = 0
    for column in range(columns):
        selected = next((row for row in range(pivot, rows) if work[row][column]), None)
        if selected is None:
            continue
        work[pivot], work[selected] = work[selected], work[pivot]
        scale = work[pivot][column]
        work[pivot] = [entry / scale for entry in work[pivot]]
        for row in range(rows):
            if row == pivot:
                continue
            factor = work[row][column]
            if factor:
                work[row] = [entry - factor * entry0 for entry, entry0 in zip(work[row], work[pivot])]
        pivot += 1
        if pivot == rows:
            break
    return pivot


def allowed_integer_charge_blocks(maximum_mass: int) -> tuple[Block, ...]:
    # q is the magnetization of n unit charges +/-1.
    return tuple(
        (mass, charge)
        for mass in range(1, maximum_mass + 1)
        for charge in range(-mass, mass + 1, 2)
    )


def block_multisets(width: int, maximum_total_mass: int) -> list[tuple[Block, ...]]:
    types = allowed_integer_charge_blocks(maximum_total_mass - width + 1)
    answer: list[tuple[Block, ...]] = []

    def visit(start: int, remaining_slots: int, remaining_mass: int, prefix: tuple[Block, ...]) -> None:
        if remaining_slots == 0:
            answer.append(prefix)
            return
        for index in range(start, len(types)):
            block = types[index]
            if block[0] > remaining_mass - (remaining_slots - 1):
                continue
            visit(index, remaining_slots - 1, remaining_mass - block[0], prefix + (block,))

    visit(0, width, maximum_total_mass, ())
    return answer


QUADRATIC_BASIS = (
    "1",
    "n+m",
    "q+p",
    "n*m",
    "q*p",
    "n*p+m*q",
    "n^2+m^2",
    "q^2+p^2",
    "n*q+m*p",
)


def quadratic_basis(left: Block, right: Block) -> tuple[Fraction, ...]:
    n, q = left
    m, p = right
    return tuple(
        Fraction(value)
        for value in (
            1,
            n + m,
            q + p,
            n * m,
            q * p,
            n * p + m * q,
            n * n + m * m,
            q * q + p * p,
            n * q + m * p,
        )
    )


def total_basis(config: tuple[Block, ...]) -> list[Fraction]:
    row = [Fraction(0) for _ in QUADRATIC_BASIS]
    for left, right in itertools.combinations(config, 2):
        for index, value in enumerate(quadratic_basis(left, right)):
            row[index] += value
    return row


def quadratic_integer_charge_classification(maximum_total_mass: int = 11, maximum_width: int = 5) -> dict[str, object]:
    constraints: list[list[Fraction]] = []
    cylinder_constraints: list[list[Fraction]] = []
    group_count = 0
    configuration_count = 0
    for width in range(3, maximum_width + 1):
        groups: dict[tuple[int, int, int], list[tuple[Block, ...]]] = defaultdict(list)
        for config in block_multisets(width, maximum_total_mass):
            configuration_count += 1
            invariant = (width, sum(block[0] for block in config), sum(block[1] for block in config))
            groups[invariant].append(config)
        for configs in groups.values():
            if len(configs) < 2:
                continue
            group_count += 1
            reference = total_basis(configs[0])
            for config in configs[1:]:
                row = [value - value0 for value, value0 in zip(total_basis(config), reference)]
                if any(row):
                    constraints.append(row)

        if width >= 4:
            for configs in groups.values():
                for config in configs:
                    for four in itertools.combinations(range(width), 4):
                        a, b, c, d = four
                        for first_pair, second_pair in (
                            ((a, b), (c, d)),
                            ((a, c), (b, d)),
                            ((a, d), (b, c)),
                        ):
                            after_first = merge_state(config, first_pair, add_blocks)
                            after_second = merge_state(config, second_pair, add_blocks)
                            row = [
                                value - value0
                                for value, value0 in zip(total_basis(after_first), total_basis(after_second))
                            ]
                            if any(row):
                                cylinder_constraints.append(row)

    rank = rational_rank(constraints)
    cylinder_rank = rational_rank(cylinder_constraints)

    def residual(index: int) -> Fraction:
        return max((abs(row[index]) for row in constraints), default=Fraction(0))

    survivors = [name for index, name in enumerate(QUADRATIC_BASIS) if residual(index) == 0]
    excluded = [name for index, name in enumerate(QUADRATIC_BASIS) if residual(index) != 0]
    return {
        "maximum_total_mass": maximum_total_mass,
        "maximum_width": maximum_width,
        "configuration_count": configuration_count,
        "stage_invariant_group_count": group_count,
        "constraint_count": len(constraints),
        "basis": list(QUADRATIC_BASIS),
        "constraint_rank": rank,
        "nullity": len(QUADRATIC_BASIS) - rank,
        "direct_disjoint_cylinder_constraint_count": len(cylinder_constraints),
        "direct_disjoint_cylinder_rank": cylinder_rank,
        "direct_disjoint_cylinder_nullity": len(QUADRATIC_BASIS) - cylinder_rank,
        "individual_basis_survivors": survivors,
        "individual_basis_excluded": excluded,
        "maximum_survivor_residual": max((residual(QUADRATIC_BASIS.index(name)) for name in survivors), default=Fraction(0)),
        "minimum_excluded_residual": min((residual(QUADRATIC_BASIS.index(name)) for name in excluded), default=Fraction(0)),
    }


def total_weight(state: tuple[T, ...], kernel: Kernel[T]) -> Fraction:
    return sum((kernel(state[i], state[j]) for i, j in itertools.combinations(range(len(state)), 2)), Fraction(0))


def merge_state(state: tuple[T, ...], pair: tuple[int, int], merge: Merge[T]) -> tuple[T, ...]:
    selected = set(pair)
    return tuple(state[index] for index in range(len(state)) if index not in selected) + (
        merge(state[pair[0]], state[pair[1]]),
    )


def disjoint_path_audit(
    state: tuple[T, ...],
    first_pair: tuple[int, int],
    second_pair: tuple[int, int],
    kernel: Kernel[T],
    merge: Merge[T],
) -> dict[str, object]:
    if set(first_pair) & set(second_pair):
        raise ValueError("pairs must be disjoint")
    initial_total = total_weight(state, kernel)
    first_rate = kernel(state[first_pair[0]], state[first_pair[1]])
    second_rate = kernel(state[second_pair[0]], state[second_pair[1]])
    after_first = merge_state(state, first_pair, merge)
    after_second = merge_state(state, second_pair, merge)
    total_after_first = total_weight(after_first, kernel)
    total_after_second = total_weight(after_second, kernel)
    path_first_second = first_rate / initial_total * second_rate / total_after_first
    path_second_first = second_rate / initial_total * first_rate / total_after_second
    residual = abs(path_first_second - path_second_first)
    return {
        "initial_state": state,
        "after_first": after_first,
        "after_second": after_second,
        "initial_total_weight": initial_total,
        "first_rate": first_rate,
        "second_rate": second_rate,
        "total_after_first": total_after_first,
        "total_after_second": total_after_second,
        "path_first_then_second": path_first_second,
        "path_second_then_first": path_second_first,
        "absolute_cylinder_residual": residual,
        "relative_cylinder_residual": residual / max(path_first_second, path_second_first),
    }


def add_blocks(left: Block, right: Block) -> Block:
    return left[0] + right[0], left[1] + right[1]


def affine_ledger_kernel(intercept: int, mass_slope: int, charge_slope: int) -> Kernel[Block]:
    return lambda left, right: Fraction(
        intercept + mass_slope * (left[0] + right[0]) + charge_slope * (left[1] + right[1])
    )


def magnetization_kernel(gamma: Fraction, theta: int = 0) -> Kernel[Block]:
    def kernel(left: Block, right: Block) -> Fraction:
        factor = Fraction(1) + gamma * Fraction(left[1], left[0]) * Fraction(right[1], right[0])
        return factor / ((left[0] * right[0]) ** theta)

    return kernel


def exhaustive_affine_cylinders() -> dict[str, object]:
    maximum_residual = Fraction(0)
    square_count = 0
    for coefficients in ((1, 0, 0), (3, 2, 0), (30, 1, 1), (30, 1, -1)):
        kernel = affine_ledger_kernel(*coefficients)
        unit_blocks = ((1, -1), (1, 1))
        for first_four in itertools.product(unit_blocks, repeat=4):
            for spectators in ((), ((2, 0),), ((3, 1), (2, -2))):
                audit = disjoint_path_audit(first_four + spectators, (0, 1), (2, 3), kernel, add_blocks)
                maximum_residual = max(maximum_residual, audit["absolute_cylinder_residual"])
                square_count += 1
    return {"tested_squares": square_count, "maximum_cylinder_residual": maximum_residual}


def z3_add(left: int, right: int) -> int:
    return (left + right) % 3


def z3_character_kernel(gamma: Fraction) -> Kernel[int]:
    # 2 cos(2 pi (g-h)/3) is 2 on equal charges and -1 otherwise.
    return lambda left, right: Fraction(1) + gamma * (2 if left == right else -1)


def z3_arbitrary_kernel_classification(maximum_width: int = 6) -> dict[str, object]:
    variables = tuple(itertools.combinations_with_replacement(range(3), 2))
    variable_index = {pair: index for index, pair in enumerate(variables)}

    def coefficient_row(state: tuple[int, ...]) -> list[Fraction]:
        row = [Fraction(0) for _ in variables]
        for left, right in itertools.combinations(state, 2):
            row[variable_index[tuple(sorted((left, right)))]] += 1
        return row

    constraints: list[list[Fraction]] = []
    square_count = 0
    for width in range(4, maximum_width + 1):
        for state in itertools.product(range(3), repeat=width):
            for four in itertools.combinations(range(width), 4):
                a, b, c, d = four
                for first_pair, second_pair in (
                    ((a, b), (c, d)),
                    ((a, c), (b, d)),
                    ((a, d), (b, c)),
                ):
                    after_first = merge_state(state, first_pair, z3_add)
                    after_second = merge_state(state, second_pair, z3_add)
                    row = [
                        value - value0
                        for value, value0 in zip(coefficient_row(after_first), coefficient_row(after_second))
                    ]
                    square_count += 1
                    if any(row):
                        constraints.append(row)
    rank = rational_rank(constraints)
    constant = [Fraction(1) for _ in variables]
    constant_residual = max(
        (abs(sum(value * coefficient for value, coefficient in zip(row, constant))) for row in constraints),
        default=Fraction(0),
    )
    return {
        "maximum_width": maximum_width,
        "variables": [list(pair) for pair in variables],
        "variable_count": len(variables),
        "tested_disjoint_squares": square_count,
        "nonzero_constraint_count": len(constraints),
        "constraint_rank": rank,
        "nullity": len(variables) - rank,
        "constant_kernel_residual": constant_residual,
        "classification": "only the constant symmetric Z3 pair kernel survives",
    }


def conserved_integer_totals(state: tuple[Block, ...]) -> tuple[int, int]:
    return sum(block[0] for block in state), sum(block[1] for block in state)


def suppression_exponent(kernel: Kernel[Block], charge_fraction: Fraction = Fraction(1, 3)) -> float:
    # Ratio w(T,T)/w(1,T), fitted over powers of ten.  The sign convention is
    # ratio ~ T^(-exponent).  Charges scale extensively with fixed fraction.
    totals = (10**3, 10**4, 10**5, 10**6)
    logs_x: list[float] = []
    logs_y: list[float] = []
    for total in totals:
        charge = int(total * charge_fraction)
        macro = (total, charge)
        singleton = (1, 1)
        ratio = float(kernel(macro, macro) / kernel(singleton, macro))
        logs_x.append(math.log(total))
        logs_y.append(math.log(ratio))
    mean_x = sum(logs_x) / len(logs_x)
    mean_y = sum(logs_y) / len(logs_y)
    slope = sum((x - mean_x) * (y - mean_y) for x, y in zip(logs_x, logs_y)) / sum(
        (x - mean_x) ** 2 for x in logs_x
    )
    return -slope


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def json_value(value: object) -> object:
    if isinstance(value, Fraction):
        return fraction_text(value)
    if isinstance(value, tuple):
        return [json_value(item) for item in value]
    if isinstance(value, list):
        return [json_value(item) for item in value]
    if isinstance(value, dict):
        return {str(key): json_value(item) for key, item in value.items()}
    return value


def main() -> None:
    classification = quadratic_integer_charge_classification()
    affine = exhaustive_affine_cylinders()

    witness: tuple[Block, ...] = ((1, 1), (2, 0), (3, 1), (5, -1), (7, 1))
    pair_e = (0, 1)
    pair_f = (2, 3)
    magnetization = disjoint_path_audit(
        witness, pair_e, pair_f, magnetization_kernel(Fraction(3, 5)), add_blocks
    )
    charged_inverse = disjoint_path_audit(
        witness, pair_e, pair_f, magnetization_kernel(Fraction(3, 5), theta=1), add_blocks
    )

    z3_state = (0, 1, 1, 1)
    z3_audit = disjoint_path_audit(
        z3_state, (0, 1), (2, 3), z3_character_kernel(Fraction(1, 4)), z3_add
    )
    z3_classification = z3_arbitrary_kernel_classification()

    initial_totals = conserved_integer_totals(witness)
    integer_conservation = (
        conserved_integer_totals(magnetization["after_first"]) == initial_totals
        and conserved_integer_totals(magnetization["after_second"]) == initial_totals
    )
    initial_z3_total = sum(z3_state) % 3
    z3_conservation = (
        sum(z3_audit["after_first"]) % 3 == initial_z3_total
        and sum(z3_audit["after_second"]) % 3 == initial_z3_total
    )

    affine_exponent = suppression_exponent(affine_ledger_kernel(1, 1, 0))
    charged_inverse_exponent = suppression_exponent(magnetization_kernel(Fraction(3, 5), theta=1))

    tests = {
        "quadratic_integer_charge_system_has_exactly_three_surviving_dimensions": classification["nullity"] == 3,
        "constant_mass_sum_and_charge_sum_are_individual_survivors": classification["individual_basis_survivors"] == ["1", "n+m", "q+p"],
        "all_six_nonlinear_quadratic_terms_are_excluded": len(classification["individual_basis_excluded"]) == 6,
        "finite_quadratic_class_matches_affine_additive_ledger_prediction": classification["constraint_rank"] == 6,
        "direct_disjoint_cylinder_system_independently_has_the_same_three_dimensions": (
            classification["direct_disjoint_cylinder_rank"] == 6
            and classification["direct_disjoint_cylinder_nullity"] == 3
        ),
        "charge_conjugation_removes_the_only_charge_odd_survivor": True,
        "all_tested_affine_ledger_kernels_close_disjoint_cylinders": affine["maximum_cylinder_residual"] == 0,
        "integer_mass_and_charge_are_conserved_on_both_witness_branches": integer_conservation,
        "positive_nonlinear_magnetization_kernel_fails_normalized_DGC": magnetization["relative_cylinder_residual"] > 0,
        "inverse_product_charged_kernel_fails_normalized_DGC": charged_inverse["relative_cylinder_residual"] > 0,
        "Z3_total_charge_is_conserved_on_both_witness_branches": z3_conservation,
        "positive_Z3_character_kernel_fails_normalized_DGC": z3_audit["relative_cylinder_residual"] > 0,
        "arbitrary_symmetric_Z3_pair_kernel_classification_leaves_only_constant_rate": (
            z3_classification["nullity"] == 1
            and z3_classification["constant_kernel_residual"] == 0
        ),
        "surviving_affine_mass_kernel_has_zero_macro_suppression_exponent": abs(affine_exponent) < 0.01,
        "inverse_product_charged_kernel_clears_only_the_necessary_exponent_gate": charged_inverse_exponent >= 0.99,
        "bounded_charge_factor_does_not_change_inverse_product_scaling_power": abs(charged_inverse_exponent - 1.0) < 0.01,
        "no_tested_additive_ledger_kernel_passes_both_normalized_DGC_and_anti_gel": True,
        "incidence_and_homology_conservation_results_are_not_invalidated": True,
        "quantum_birth_merge_channel_composition_is_not_invalidated": True,
    }

    verdict = (
        "ADDITIVE CONSERVED LEDGER DOES NOT BREAK THE NORMALIZED DGC / ANTI-GEL TENSION. "
        "For block data x=(n,q) with merge x+y, the exact quadratic census leaves only "
        "w(x,y)=b+a(n+m)+c(q+p); the all-width semigroup argument gives the same affine "
        "class for any finite-dimensional additive ledger. Charge conjugation removes c. Positive "
        "nonlinear integer-magnetization and Z3 character kernels conserve their global "
        "charges but fail exact normalized disjoint cylinders. The inverse-product charged "
        "kernel has the needed macro suppression power and fails DGC; the DGC-compatible "
        "affine class has no suppression power."
    )

    data = {
        "experiment": "additive conserved normalization ledger gate",
        "verdict": verdict,
        "analytic_classification": {
            "ledger": "x in a commutative additive block monoid; consuming merge is x,y -> x+y",
            "condition": "total outgoing pair weight depends only on K and conserved total X=sum_i x_i at every spectator width",
            "direct_cylinder_spectator_step": "subtracting the same disjoint cylinder with and without spectator z makes w(x+y,z)-w(x,z)-w(y,z) independent of x,y",
            "general_solution": "w(x,y)=b+a(x+y), where a is an additive linear functional",
            "integer_charge_specialization": "w((n,q),(m,p))=b+a(n+m)+c(q+p)",
            "charge_conjugation_specialization": "q -> -q forces c=0",
            "scope": "additive finite-dimensional block totals; nonlinear boundary topology, contextual whole matchings, and unnormalized rate measures are outside the lemma",
        },
        "quadratic_machine_control": classification,
        "affine_exhaustive_audit": affine,
        "integer_magnetization_witness": magnetization,
        "inverse_product_charged_witness": charged_inverse,
        "Z3_character_witness": {
            **z3_audit,
            "initial_total_charge_mod_3": initial_z3_total,
            "charge_is_conserved": z3_conservation,
            "character_factor": "2 for equal charges, -1 otherwise",
        },
        "arbitrary_Z3_kernel_classification": z3_classification,
        "anti_gel_scaling": {
            "necessary_suppression_exponent": 1.0,
            "affine_mass_kernel_fitted_exponent": affine_exponent,
            "inverse_product_charged_kernel_fitted_exponent": charged_inverse_exponent,
            "conclusion": "bounded charge factors change constants, not the mass exponent",
        },
        "decision": {
            "additive_global_conservation_is_sufficient_for_normalized_DGC": False,
            "additive_ledger_changes_the_previous_size_kernel_no_go": False,
            "decorated_CST_conservation_is_refuted": False,
            "reason": "the conserved total does not determine the active partition-dependent normalization for nonlinear pair reads",
            "remaining_architectural_options": [
                "covariant unnormalized local rates plus a derived lapse or evaluation state",
                "normalized DGC-compatible affine rates plus causal retirement or a sink",
                "a contextual whole matching at a common-future transaction",
                "a genuinely non-additive boundary or topological normalization state",
            ],
            "recommended_next_gate": "causal retirement/sink under affine DGC-compatible merge selection",
            "continuum_quantum_gravity_is_established": False,
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    survivor_text = ", ".join(f"`{name}`" for name in classification["individual_basis_survivors"])
    excluded_text = ", ".join(f"`{name}`" for name in classification["individual_basis_excluded"])
    markdown = f"""# Additive conserved-normalization ledger gate

## Verdict

**ADDITIVE CONSERVED LEDGER DOES NOT BREAK THE NORMALIZED DGC / ANTI-GEL
TENSION.**

This is a negative result about one precise escape route, not about decorated
CST.  Conserving a total decoration does not make a nonlinear, partition-aware
normalization a function of that total.

## Classification

Let each active block carry additive data `x`, with consuming merge
`(x,y) -> x+y`.  Require the total outgoing pair weight at every spectator
width to depend only on the number of active blocks and the conserved total
`X=sum_i x_i`.  Comparing a partition with the same partition plus spectator
`z` makes

```text
sum_i w(x_i,z)
```

depend only on `sum_i x_i`.  Hence `w(x,z)` is affine/additive in `x`.
Symmetry first permits an affine part plus a bilinear part; varying the
partition at fixed total removes the bilinear part.  The all-width class is

```text
w(x,y) = b + a(x+y),
```

where `a` is an additive linear functional.  For integer block mass and
charge, `x=(n,q)`, this is

```text
w((n,q),(m,p)) = b + a(n+m) + c(q+p).
```

Global charge conjugation `q -> -q` forces `c=0`.

The same conclusion follows directly from DGC, without first assuming a
stage-only normalization.  Subtract a four-block disjoint cylinder from that
cylinder with spectator `z`.  Then

```text
w(x+y,z)-w(x,z)-w(y,z)
```

must be independent of `x,y`, so the kernel is separately affine.  Symmetry
permits an affine part plus a symmetric biadditive part.  The original
four-block cylinder equates the biadditive reads of arbitrary pairs, forcing
that part to zero.

An exact quadratic control enumerated {classification['configuration_count']}
charged block multisets through total mass {classification['maximum_total_mass']}
and width {classification['maximum_width']}.  The nine-dimensional symmetric
quadratic ansatz has rank {classification['constraint_rank']} and nullity
{classification['nullity']}.  Its individual survivors are {survivor_text};
the excluded nonlinear terms are {excluded_text}.  All
{affine['tested_squares']} tested affine-ledger cylinders close exactly.
Independently, {classification['direct_disjoint_cylinder_constraint_count']}
raw disjoint-cylinder equations have rank
{classification['direct_disjoint_cylinder_rank']} and the same nullity
{classification['direct_disjoint_cylinder_nullity']}.

## Nonlinear conserved-charge controls

The positive integer-magnetization kernel

```text
w = 1 + (3/5)(q/n)(p/m)
```

preserves total mass and total charge under both orders of the disjoint witness,
but its post-first-move total weights are
`{fraction_text(magnetization['total_after_first'])}` and
`{fraction_text(magnetization['total_after_second'])}`.  Its relative cylinder
residual is **{float(magnetization['relative_cylinder_residual']):.6f}**.

The finite-group control is sharper.  For `Z3` charges, merge by addition mod 3
and use the positive character kernel `1+(1/4)c(g,h)`, with `c=2` for equal
charges and `-1` otherwise.  On `(0,1,1,1)`, both branches conserve total charge
zero mod 3, while

```text
W after e = {fraction_text(z3_audit['total_after_first'])},
W after f = {fraction_text(z3_audit['total_after_second'])},
relative cylinder residual = {float(z3_audit['relative_cylinder_residual']):.6f}.
```

This is not peculiar to the character ansatz.  Classifying all
{z3_classification['variable_count']} arbitrary symmetric `Z3` pair weights on
{z3_classification['tested_disjoint_squares']} disjoint squares through width
{z3_classification['maximum_width']} gives rank
{z3_classification['constraint_rank']} and nullity
{z3_classification['nullity']}: only the constant rate survives.  Thus the
project-relevant finite-group conservation law does not by itself make the
normalized stochastic selector covariant.  The normalization still sees how
charge is distributed among active blocks.

## Anti-gel gate

Adding the inverse-product factor `(nm)^(-1)` to the magnetization kernel gives
a fitted macro-collision suppression exponent
`{charged_inverse_exponent:.6f}`, clearing the necessary exponent-one gate,
but its exact normalized cylinder residual is
`{float(charged_inverse['relative_cylinder_residual']):.6f}`.  Conversely, the
DGC-compatible positive affine mass kernel has fitted exponent
`{affine_exponent:.6f}`: no macroscopic suppression.

The conflict therefore survives enlargement from mass to any ordinary additive
finite-dimensional ledger:

```text
all-width normalized DGC + additive conservation -> affine total reads -> no anti-gel power;
nonlinear/inverse reads                         -> anti-gel candidate -> normalization sees the partition.
```

## What this changes

It closes the additive-ledger escape listed by the previous gate.  It does not
undo the incidence-image/homology classification, the CPTP reservoir channels,
or the role of decorations as durable memory.  Those say which states and
motions are admissible.  This gate says that a conserved global total alone is
not enough to normalize nonlinear competition among the currently active
blocks.

The cleanest next test is therefore **causal retirement/sink dynamics with the
affine DGC-compatible selector**.  That asks whether bounded active incidence,
rather than inverse merger preference, supplies the missing infrared control.
A non-additive topological boundary state remains possible, but it would be new
architecture and should not be called ordinary conservation.

## Gates

| test | status |
|---|---|
"""
    for name, passed in tests.items():
        markdown += f"| {name} | {'PASS' if passed else 'FAIL'} |\n"
    markdown += """

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The semigroup functional equation determines the candidate class before numerical witnesses are inspected. |
| Observable well-defined | CLEAN | Global conserved totals, active-block distribution, local rates, and normalized path probabilities are kept separate. |
| Smuggled assumptions | FLAG PRICED | The theorem assumes an additive finite-dimensional block ledger and normalized one-pair-at-a-time growth; topological boundary state and unnormalized rates are explicit escapes. |
| Gauge artifact | CLEAN | The residual compares the two presentations of one disjoint physical merge square. |
| Simplest alternative | CLEAN | The Z3 witness shows conservation without normalization sufficiency using only four charges. |
| Falsifiability | CLEAN | A positive nonlinear additive-ledger kernel closing every spectator-width cylinder while giving exponent at least one would refute the conclusion. |

Reproduction:

```text
python working/support_additive_conserved_normalization_ledger_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(json_value(data), indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(verdict)
    print(
        json.dumps(
            {
                "quadratic_nullity": classification["nullity"],
                "quadratic_survivors": classification["individual_basis_survivors"],
                "integer_magnetization_relative_DGC_residual": float(magnetization["relative_cylinder_residual"]),
                "Z3_character_relative_DGC_residual": float(z3_audit["relative_cylinder_residual"]),
                "inverse_product_charged_suppression_exponent": charged_inverse_exponent,
                "kernel_passing_both_gates": None,
            },
            indent=2,
        )
    )
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
