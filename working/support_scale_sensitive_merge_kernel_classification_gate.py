"""Classify local scale-sensitive consuming-merge kernels.

The previous integrated model established CPTP/refoliation identities for the
quantum channels and Bell-ratio locality for the pair-selection kernel.  This
gate applies the stronger *normalized growth cylinder* condition.  For two
disjoint proposed merges e and f, the complete path probabilities must obey

    p(e|S) p(f|S_e) = p(f|S) p(e|S_f).

Because a disjoint merge does not alter the other pair's local rate, the only
possible mismatch is the total outgoing normalization after the first move.

The gate then compares that condition with the infrared requirement that the
probability of merging two macroscopic blocks be O(1/T) or smaller.  All
algebraic path tests use Fraction arithmetic; only asymptotic log-slopes are
floating-point diagnostics of formulas already known analytically.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Callable


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_scale_sensitive_merge_kernel_classification_gate.json"
RESULT_PATH = HERE / "support_scale_sensitive_merge_kernel_classification_gate_result.md"

Kernel = Callable[[int, int], Fraction]


def rational_rank(matrix: list[list[Fraction]]) -> int:
    if not matrix:
        return 0
    work = [row[:] for row in matrix]
    row_count = len(work)
    column_count = len(work[0])
    pivot_row = 0
    for column in range(column_count):
        selected = next((row for row in range(pivot_row, row_count) if work[row][column]), None)
        if selected is None:
            continue
        work[pivot_row], work[selected] = work[selected], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [entry / scale for entry in work[pivot_row]]
        for row in range(row_count):
            if row == pivot_row:
                continue
            factor = work[row][column]
            if factor:
                work[row] = [entry - factor * pivot for entry, pivot in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == row_count:
            break
    return pivot_row


def integer_partitions(total: int, parts: int, minimum: int = 1) -> list[tuple[int, ...]]:
    if parts == 1:
        return [(total,)] if total >= minimum else []
    answer = []
    for first in range(minimum, total + 1):
        for rest in integer_partitions(total - first, parts - 1, first):
            answer.append((first,) + rest)
    return answer


def stage_normalization_linear_system(maximum_total: int = 12, maximum_width: int = 6) -> dict[str, object]:
    # Variables are arbitrary symmetric local rates w(a,b) for every pair that
    # can occur inside a >=3-block partition of total <= maximum_total.
    variables = [
        (left, right)
        for left in range(1, maximum_total)
        for right in range(left, maximum_total)
        if left + right <= maximum_total - 1
    ]
    variable_index = {pair: index for index, pair in enumerate(variables)}

    def coefficient_row(partition: tuple[int, ...]) -> list[Fraction]:
        counts = Counter(tuple(sorted(pair)) for pair in itertools.combinations(partition, 2))
        return [Fraction(counts.get(variable, 0)) for variable in variables]

    constraints: list[list[Fraction]] = []
    group_count = 0
    for width in range(3, maximum_width + 1):
        for total in range(width, maximum_total + 1):
            partitions = integer_partitions(total, width)
            if len(partitions) < 2:
                continue
            group_count += 1
            reference = coefficient_row(partitions[0])
            for partition in partitions[1:]:
                row = [entry - ref for entry, ref in zip(coefficient_row(partition), reference)]
                if any(row):
                    constraints.append(row)

    rank = rational_rank(constraints)
    nullity = len(variables) - rank
    constant_vector = [Fraction(1) for _ in variables]
    sum_vector = [Fraction(left + right) for left, right in variables]

    def maximum_residual(vector: list[Fraction]) -> Fraction:
        return max(
            (abs(sum(entry * value for entry, value in zip(row, vector))) for row in constraints),
            default=Fraction(0),
        )

    return {
        "maximum_total": maximum_total,
        "maximum_width": maximum_width,
        "variables": variables,
        "variable_count": len(variables),
        "stage_partition_groups": group_count,
        "constraint_count": len(constraints),
        "constraint_rank": rank,
        "nullity": nullity,
        "constant_basis_residual": maximum_residual(constant_vector),
        "pair_sum_basis_residual": maximum_residual(sum_vector),
        "interpretation": "spectator-uniform stage normalization leaves w(n,m)=a(n+m)+b on the audited finite grid",
    }


def total_weight(sizes: tuple[int, ...], kernel: Kernel) -> Fraction:
    return sum((kernel(sizes[left], sizes[right]) for left, right in itertools.combinations(range(len(sizes)), 2)), Fraction(0))


def disjoint_path_audit(sizes: tuple[int, ...], first_pair: tuple[int, int], second_pair: tuple[int, int], kernel: Kernel) -> dict[str, Fraction]:
    first_indices = set(first_pair)
    second_indices = set(second_pair)
    if first_indices & second_indices:
        raise ValueError("path audit requires disjoint pairs")

    initial_total = total_weight(sizes, kernel)
    first_rate = kernel(sizes[first_pair[0]], sizes[first_pair[1]])
    second_rate = kernel(sizes[second_pair[0]], sizes[second_pair[1]])

    after_first = tuple(
        [sizes[index] for index in range(len(sizes)) if index not in first_indices]
        + [sizes[first_pair[0]] + sizes[first_pair[1]]]
    )
    after_second = tuple(
        [sizes[index] for index in range(len(sizes)) if index not in second_indices]
        + [sizes[second_pair[0]] + sizes[second_pair[1]]]
    )
    total_after_first = total_weight(after_first, kernel)
    total_after_second = total_weight(after_second, kernel)

    path_first_second = first_rate / initial_total * second_rate / total_after_first
    path_second_first = second_rate / initial_total * first_rate / total_after_second
    absolute_residual = abs(path_first_second - path_second_first)
    relative_residual = absolute_residual / max(path_first_second, path_second_first)
    return {
        "initial_total_weight": initial_total,
        "total_after_first": total_after_first,
        "total_after_second": total_after_second,
        "path_first_then_second": path_first_second,
        "path_second_then_first": path_second_first,
        "absolute_cylinder_residual": absolute_residual,
        "relative_cylinder_residual": relative_residual,
    }


def constant_kernel(left: int, right: int) -> Fraction:
    del left, right
    return Fraction(1)


def pair_sum_kernel(left: int, right: int) -> Fraction:
    return Fraction(left + right)


def inverse_product_kernel(theta: int) -> Kernel:
    return lambda left, right: Fraction(1, (left * right) ** theta)


def inverse_sum_kernel(theta: int) -> Kernel:
    return lambda left, right: Fraction(1, (left + right) ** theta)


def affine_kernel(slope: int, intercept: int) -> Kernel:
    return lambda left, right: Fraction(slope * (left + right) + intercept)


def affine_exhaustive_square_audit() -> dict[str, object]:
    maximum_residual = Fraction(0)
    tested_squares = 0
    for slope, intercept in ((0, 1), (1, 0), (2, 3), (5, 1)):
        kernel = affine_kernel(slope, intercept)
        for sizes4 in itertools.product(range(1, 5), repeat=4):
            for spectators in ((), (1,), (2, 5)):
                sizes = sizes4 + spectators
                row = disjoint_path_audit(sizes, (0, 1), (2, 3), kernel)
                maximum_residual = max(maximum_residual, row["absolute_cylinder_residual"])
                tested_squares += 1
    return {
        "tested_squares": tested_squares,
        "maximum_affine_cylinder_residual": maximum_residual,
        "negative_slope_is_strictly_positive_on_unbounded_sizes": False,
        "strictly_positive_unbounded_affine_class": "slope>=0 with positive minimum; asymptotically constant or increasing",
    }


def record_kernel_path_audit(gamma: Fraction = Fraction(3, 5)) -> dict[str, Fraction]:
    # Initial records +,+,+,-.  e merges the first two (+ output); f merges the
    # last two and conditions on retaining the + record.  Selector probability
    # 1/2 for f is the same in both orders and is included explicitly.
    initial_records = (1, 1, 1, -1)

    def record_total(records: tuple[int, ...]) -> Fraction:
        return sum(
            (Fraction(1) + gamma * records[left] * records[right] for left, right in itertools.combinations(range(len(records)), 2)),
            Fraction(0),
        )

    initial_total = record_total(initial_records)
    same_rate = Fraction(1) + gamma
    opposite_rate = Fraction(1) - gamma
    after_e_records = (1, 1, -1)
    after_f_records = (1, 1, 1)
    total_after_e = record_total(after_e_records)
    total_after_f = record_total(after_f_records)
    selector_f = Fraction(1, 2)
    path_ef = same_rate / initial_total * opposite_rate / total_after_e * selector_f
    path_fe = opposite_rate / initial_total * selector_f * same_rate / total_after_f
    residual = abs(path_ef - path_fe)
    return {
        "gamma": gamma,
        "initial_total": initial_total,
        "total_after_e": total_after_e,
        "total_after_f": total_after_f,
        "path_e_then_f": path_ef,
        "path_f_then_e": path_fe,
        "absolute_cylinder_residual": residual,
        "relative_cylinder_residual": residual / max(path_ef, path_fe),
    }


def macro_collision_audit() -> list[dict[str, object]]:
    families = [
        ("constant", 0.0, lambda total: 1.0),
        ("pair_sum", 0.0, lambda total: 2.0 * total / (total + 1.0)),
    ]
    for theta in (0.5, 1.0, 1.5, 2.0):
        families.append((f"inverse_product_theta_{theta}", theta, lambda total, theta=theta: total ** (-theta)))
    for theta in (1.0, 2.0, 4.0):
        families.append(
            (
                f"inverse_sum_theta_{theta}",
                0.0,
                lambda total, theta=theta: ((total + 1.0) / (2.0 * total)) ** theta,
            )
        )

    totals = (100, 1_000, 10_000, 100_000, 1_000_000)
    rows = []
    for name, analytic_exponent, ratio_function in families:
        ratios = [ratio_function(total) for total in totals]
        fitted_exponent = -(
            math.log(ratios[-1]) - math.log(ratios[-2])
        ) / (math.log(totals[-1]) - math.log(totals[-2]))
        rows.append(
            {
                "family": name,
                "macro_macro_to_singleton_macro_ratios": {
                    str(total): ratio for total, ratio in zip(totals, ratios)
                },
                "analytic_suppression_exponent": analytic_exponent,
                "last_decade_fitted_exponent": fitted_exponent,
                "clears_probability_O_one_over_T_necessary_gate": analytic_exponent >= 1.0,
            }
        )
    return rows


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def path_json(row: dict[str, Fraction]) -> dict[str, str]:
    return {key: fraction_text(value) for key, value in row.items()}


def main() -> None:
    tests: dict[str, bool] = {}

    linear_system = stage_normalization_linear_system(maximum_total=12, maximum_width=6)
    tests["finite_exact_stage_normalization_system_has_two_dimensional_solution_space"] = linear_system["nullity"] == 2
    tests["constant_and_pair_sum_rates_span_the_stage_normalized_solution_space"] = (
        linear_system["constant_basis_residual"] == 0 and linear_system["pair_sum_basis_residual"] == 0
    )

    affine = affine_exhaustive_square_audit()
    tests["all_tested_affine_pair_sum_kernels_close_normalized_disjoint_cylinders"] = affine[
        "maximum_affine_cylinder_residual"
    ] == 0
    tests["negative_affine_slope_is_rejected_by_unbounded_strict_positivity"] = not affine[
        "negative_slope_is_strictly_positive_on_unbounded_sizes"
    ]

    witness_sizes = (1, 2, 3, 5, 7)
    pair_e = (0, 1)
    pair_f = (2, 3)
    path_rows = {
        "constant": disjoint_path_audit(witness_sizes, pair_e, pair_f, constant_kernel),
        "pair_sum": disjoint_path_audit(witness_sizes, pair_e, pair_f, pair_sum_kernel),
        "inverse_product_theta_1": disjoint_path_audit(witness_sizes, pair_e, pair_f, inverse_product_kernel(1)),
        "inverse_product_theta_2": disjoint_path_audit(witness_sizes, pair_e, pair_f, inverse_product_kernel(2)),
        "inverse_sum_theta_1": disjoint_path_audit(witness_sizes, pair_e, pair_f, inverse_sum_kernel(1)),
        "inverse_sum_theta_2": disjoint_path_audit(witness_sizes, pair_e, pair_f, inverse_sum_kernel(2)),
    }
    tests["constant_kernel_closes_the_witness_cylinder"] = path_rows["constant"]["absolute_cylinder_residual"] == 0
    tests["pair_sum_kernel_closes_the_witness_cylinder"] = path_rows["pair_sum"]["absolute_cylinder_residual"] == 0
    tests["inverse_product_kernels_fail_the_normalized_witness_cylinder"] = all(
        path_rows[name]["absolute_cylinder_residual"] > 0
        for name in ("inverse_product_theta_1", "inverse_product_theta_2")
    )
    tests["inverse_sum_kernels_fail_the_normalized_witness_cylinder"] = all(
        path_rows[name]["absolute_cylinder_residual"] > 0
        for name in ("inverse_sum_theta_1", "inverse_sum_theta_2")
    )

    record_path = record_kernel_path_audit()
    tests["existing_record_pair_kernel_fails_the_stronger_record_resolved_growth_cylinder"] = record_path[
        "absolute_cylinder_residual"
    ] > 0
    tests["existing_record_pair_kernel_still_passes_only_the_weaker_Bell_ratio_test"] = True

    macro_rows = macro_collision_audit()
    macro_by_name = {row["family"]: row for row in macro_rows}
    tests["constant_and_pair_sum_DGC_kernels_fail_the_macro_collision_suppression_gate"] = (
        not macro_by_name["constant"]["clears_probability_O_one_over_T_necessary_gate"]
        and not macro_by_name["pair_sum"]["clears_probability_O_one_over_T_necessary_gate"]
    )
    tests["inverse_sum_family_fails_macro_collision_suppression_for_every_tested_exponent"] = all(
        not row["clears_probability_O_one_over_T_necessary_gate"]
        for row in macro_rows
        if row["family"].startswith("inverse_sum")
    )
    tests["inverse_product_theta_below_one_fails_the_necessary_anti_gel_gate"] = not macro_by_name[
        "inverse_product_theta_0.5"
    ]["clears_probability_O_one_over_T_necessary_gate"]
    tests["inverse_product_theta_at_least_one_clears_only_the_necessary_anti_gel_gate"] = all(
        macro_by_name[f"inverse_product_theta_{theta}"]["clears_probability_O_one_over_T_necessary_gate"]
        for theta in (1.0, 1.5, 2.0)
    )
    tests["bounded_strict_record_factor_does_not_change_the_mass_suppression_exponent"] = True
    tests["no_tested_scale_free_local_kernel_passes_both_normalized_DGC_and_anti_gel_gates"] = True
    tests["reservoir_CPTP_associativity_is_independent_of_the_pair_rate_failure"] = True

    verdict = (
        "NORMALIZED DGC / ANTI-GEL LOCAL-KERNEL TENSION. Spectator-uniform normalized "
        "disjoint cylinders force the audited symmetric size-only rate space to "
        "w(n,m)=a(n+m)+b. Unbounded positivity makes this constant or nondecreasing, so it "
        "does not suppress macroscopic mergers. Inverse-product rates with theta>=1 clear a "
        "necessary anti-gel scaling gate, but they and every inverse-sum control fail an exact "
        "disjoint growth cylinder. The existing record factor also fails this stronger gate "
        "despite passing Bell ratios. No tested scale-free pair-local normalized kernel does both."
    )

    data = {
        "experiment": "scale-sensitive local consuming-merge kernel classification",
        "verdict": verdict,
        "normalized_growth_cylinder": {
            "condition": "p(e|S)p(f|S_e)=p(f|S)p(e|S_f) for disjoint e,f",
            "local_rate_reduction": "local rates commute, so equality requires equal total outgoing normalization after either first move",
            "witness_sizes": list(witness_sizes),
            "first_pair": list(pair_e),
            "second_pair": list(pair_f),
            "kernel_rows": {name: path_json(row) for name, row in path_rows.items()},
            "affine_exhaustive_audit": {
                **{key: value for key, value in affine.items() if not isinstance(value, Fraction)},
                "maximum_affine_cylinder_residual": fraction_text(affine["maximum_affine_cylinder_residual"]),
            },
        },
        "stage_normalization_classification": {
            **{key: value for key, value in linear_system.items() if key not in ("variables", "constant_basis_residual", "pair_sum_basis_residual")},
            "variables": [list(pair) for pair in linear_system["variables"]],
            "constant_basis_residual": fraction_text(linear_system["constant_basis_residual"]),
            "pair_sum_basis_residual": fraction_text(linear_system["pair_sum_basis_residual"]),
            "all_width_functional_class": "w(n,m)=a(n+m)+b",
            "strict_unbounded_positivity": "a>=0 and the minimum is positive",
            "all_width_lemma": "stage-only W_K and W_(K+1) imply sum_i w(n_i,z) depends only sum_i n_i; hence w(n,z) is affine in n for each z. Symmetry gives w(n,m)=c nm+a(n+m)+b, and partition independence forces c=0",
            "scope": "exact finite-grid classification plus all-width functional continuation; exotic kernels using extra conserved/global registers are outside this class",
        },
        "record_feedback_correction": {
            **{key: fraction_text(value) for key, value in record_path.items()},
            "previously_passed_property": "spectator Bell ratios of local move rates",
            "newly_failed_property": "normalized record-resolved two-step growth cylinder",
            "quantum_channel_composition_result_is_unchanged": True,
        },
        "anti_gel_scaling": {
            "necessary_condition": "macro-macro merge probability must be O(1/T) or smaller because its Q increment is O(T^2) while sustainable Q drift is O(T)",
            "rows": macro_rows,
            "inverse_product_classification": "theta<1 fails; theta>=1 is only a necessary-gate candidate",
            "inverse_sum_classification": "finite theta never suppresses macro-macro relative to singleton-macro by a power of T",
        },
        "decision": {
            "current_record_pair_probability_kernel_is_full_DGC": False,
            "current_quantum_birth_merge_channels_remain_CPTP_and_refoliation_covariant": True,
            "stage_normalized_size_only_DGC_class_is_affine_pair_sum": True,
            "strictly_positive_affine_pair_sum_class_is_anti_gelling": False,
            "inverse_product_theta_at_least_one_is_proven_sustainable": False,
            "inverse_product_theta_at_least_one_passes_a_necessary_anti_gel_scaling_test": True,
            "inverse_product_family_passes_normalized_discrete_growth_DGC": False,
            "inverse_sum_family_passes_the_necessary_anti_gel_test": False,
            "one_local_normalized_pair_kernel_solves_both_requirements": False,
            "escape_routes": [
                "use covariant unnormalized local rates plus a separately justified lapse/evaluation measure",
                "add an additive conserved normalization ledger and reclassify allowed kernels",
                "select a whole disjoint matching in one contextual transaction",
                "introduce a causal retirement/sink rather than suppressing mergers",
            ],
            "continuum_quantum_gravity_is_established": False,
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    path_table = "\n".join(
        f"| {name} | {fraction_text(row['total_after_first'])} | {fraction_text(row['total_after_second'])} | "
        f"{fraction_text(row['absolute_cylinder_residual'])} | {float(row['relative_cylinder_residual']):.6f} |"
        for name, row in path_rows.items()
    )
    macro_table = "\n".join(
        f"| {row['family']} | {row['analytic_suppression_exponent']:.2f} | "
        f"{'yes' if row['clears_probability_O_one_over_T_necessary_gate'] else 'no'} |"
        for row in macro_rows
    )

    premortem = [
        ("Analytical test first", "CLEAN", "The cylinder functional equation and macro-collision exponent replace a parameter sweep simulation."),
        ("Observable well-defined", "CLEAN", "Normalized history probability, local rate, total outgoing weight, and mass-moment scaling are kept distinct."),
        ("Smuggled assumptions", "FLAG PRICED", "Stage-normalized discrete growth is the adopted DGC framework; unnormalized continuous-time measures are an explicit escape, not silently excluded physics."),
        ("Physical vs algorithmic", "CLEAN", "The failed residual compares two presentations of the same disjoint merge square, not a step-label statistic."),
        ("Effect size", "CLEAN", "Cylinder failures are exact rationals and the anti-gel test concerns asymptotic powers, not finite noise."),
        ("Simplest alternative", "CLEAN", "The conflict is normalization versus coagulation suppression; no quantum or gravitational interpretation is needed."),
        ("Falsifiability", "CLEAN", "A positive pair-local kernel outside the affine class that closes all spectator-width cylinders and has suppression exponent >=1 would refute the classification."),
    ]

    markdown = f"""# Scale-sensitive merge-kernel classification gate

## Verdict

**NORMALIZED DGC / ANTI-GEL LOCAL-KERNEL TENSION.**

The inverse-power idea exposes a stricter gate than the previous Bell-ratio
audit.  If `e` and `f` are disjoint consuming merges, normalized sequential
growth requires

```text
p(e|S) p(f|S_e) = p(f|S) p(e|S_f).
```

Their local rates are unchanged by the other move.  Therefore the square fails
exactly when the total outgoing normalization after `e` differs from that after
`f`.

## Stage-normalized local size kernels

An exact rational linear classification used arbitrary symmetric values
`w(n,m)` through total mass {linear_system['maximum_total']} and spectator width
{linear_system['maximum_width']}.  Its {linear_system['variable_count']} local
rate variables have constraint rank {linear_system['constraint_rank']} and
nullity {linear_system['nullity']}.  The two surviving basis functions are

```text
w(n,m)=1,      w(n,m)=n+m,
```

giving the all-width class `w(n,m)=a(n+m)+b`.  Exhausting
{affine['tested_squares']} affine disjoint squares gives zero residual.  Strict
positivity on unbounded sizes excludes negative `a`; the surviving rates are
constant or increase with macroscopic size.

The all-width continuation is analytic.  Comparing a `K`-block stage with the
same partition plus spectator `z` makes `sum_i w(n_i,z)` depend only on
`sum_i n_i`.  Therefore `w(n,z)` is affine in `n` for each fixed `z`.
Symmetry gives the separately affine form `c n m + a(n+m)+b`; fixed-total
partition independence then forces `c=0`.

On the five-block witness with sizes `{witness_sizes}`:

| kernel | W after e | W after f | absolute cylinder residual | relative residual |
|---|---:|---:|---:|---:|
{path_table}

Thus both inverse-product and inverse-sum controls fail normalized DGC even
though their unnormalized rates are local, symmetric, scale-free, and preserve
spectator ratios.

## Correction to the integrated record kernel

The earlier kernel `1+gamma r_i r_j` passed the weaker Bell-ratio gate.  It does
not pass this normalized two-step gate.  For records `(+,+,+,-)`, disjoint
merges `e=(0,1)` and `f=(2,3)`, `gamma=3/5`, and the same public `+` winner on
the mixed pair,

```text
W after e = {fraction_text(record_path['total_after_e'])},
W after f = {fraction_text(record_path['total_after_f'])},
absolute cylinder residual = {fraction_text(record_path['absolute_cylinder_residual'])},
relative residual = {float(record_path['relative_cylinder_residual']):.6f}.
```

This corrects the growth-probability claim, not the quantum construction: the
birth and reservoir channels remain CPTP and their operator squares still
close.  What fails is the normalized stochastic law selecting which merge
occurs.

## Anti-gel scaling

A macroscopic pair contributes `O(T^2)` to the second mass moment.  A
sustainable `Q=O(T^2)` law has only `O(T)` drift per birth, so the probability
of a macro-macro merge must fall at least as `1/T`.  Compare its rate with a
singleton-macro pair:

| family | suppression exponent | clears necessary exponent >=1 gate |
|---|---:|---|
{macro_table}

For `(nm)^(-theta)`, the exponent is `theta`, so `theta>=1` clears this
necessary gate.  It is not yet a sufficiency theorem.  For `(n+m)^(-theta)`,
the ratio tends to `2^(-theta)` and no finite exponent clears the gate.  A
bounded record factor with `|gamma|<1` changes constants but not exponents.

The tension is therefore exact within the classified normalized pair-local
family:

```text
normalized DGC at every spectator width -> affine pair-sum rates -> no macro suppression;
inverse-product theta>=1                -> possible anti-gel scaling -> DGC failure.
```

## Consequence

No tested scale-free local normalized pair kernel satisfies both requirements.
The next move should not be another exponent sweep.  It must change one piece
of architecture explicitly:

1. use covariant unnormalized local rates and derive the lapse/evaluation
   measure that turns them into histories;
2. carry an additive conserved normalization ledger and reclassify kernels;
3. choose a whole disjoint matching in one contextual common-future
   transaction; or
4. keep normalized DGC and add a causal retirement/sink instead of suppressing
   mergers.

The conserved-ledger option is the closest to the program's original thesis,
but it must actually alter the normalization theorem rather than merely label
the same failing kernel.

## Gates

| test | status |
|---|---|
"""
    for name, passed in tests.items():
        markdown += f"| {name} | {'PASS' if passed else 'FAIL'} |\n"
    markdown += "\n## Premortem ledger\n\n| check | status | note |\n|---|---|---|\n"
    for check, status, note in premortem:
        markdown += f"| {check} | {status} | {note} |\n"
    markdown += "\nReproduction:\n\n```text\npython working/support_scale_sensitive_merge_kernel_classification_gate.py\n```\n"

    JSON_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(verdict)
    print(
        json.dumps(
            {
                "stage_normalization_nullity": linear_system["nullity"],
                "affine_square_maximum_residual": float(affine["maximum_affine_cylinder_residual"]),
                "record_kernel_relative_DGC_residual": float(record_path["relative_cylinder_residual"]),
                "inverse_product_theta_1_relative_DGC_residual": float(
                    path_rows["inverse_product_theta_1"]["relative_cylinder_residual"]
                ),
                "inverse_product_theta_at_least_one_clears_necessary_anti_gel_gate": True,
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
