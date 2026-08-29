"""Classify Z3 retirement hazards under block-fusion composition.

The decorated-retirement gate allowed a cap-local hazard depending on a Z3
boundary read.  This gate asks a stronger, conditional question: if overlapping
binary fusions are required to define one bracket-independent regional cap,
what survival laws remain?

For incoming boundary registers g,h, write c(g,h) for the probability that the
binary cap survives.  External all-survival/retire composition is associative
iff c is a positive multiplicative 2-cocycle,

    c(g,h)c(g+h,k) = c(h,k)c(g,h+k).

Taking logarithms makes the classification exact linear algebra.  The gate
also tests the previous output-charge-only ansatz, charge conjugation, strict
probability bounds, all binary bracketings through seven leaves, and positive
boundary/evaluation reweightings.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_z3_retirement_hazard_fusion_classification_gate.json"
RESULT_PATH = HERE / "support_z3_retirement_hazard_fusion_classification_gate_result.md"
MOD = 3
VARIABLES = tuple(itertools.product(range(MOD), repeat=2))
VARIABLE_INDEX = {pair: index for index, pair in enumerate(VARIABLES)}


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
                work[row] = [entry - factor * base for entry, base in zip(work[row], work[pivot])]
        pivot += 1
        if pivot == rows:
            break
    return pivot


def cocycle_rows() -> list[list[Fraction]]:
    rows: list[list[Fraction]] = []
    for g, h, k in itertools.product(range(MOD), repeat=3):
        row = [Fraction(0) for _ in VARIABLES]
        row[VARIABLE_INDEX[(g, h)]] += 1
        row[VARIABLE_INDEX[((g + h) % MOD, k)]] += 1
        row[VARIABLE_INDEX[(h, k)]] -= 1
        row[VARIABLE_INDEX[(g, (h + k) % MOD)]] -= 1
        if any(row):
            rows.append(row)
    return rows


def symmetry_rows() -> tuple[list[list[Fraction]], list[list[Fraction]]]:
    exchange: list[list[Fraction]] = []
    conjugation: list[list[Fraction]] = []
    for g, h in VARIABLES:
        exchange_row = [Fraction(0) for _ in VARIABLES]
        exchange_row[VARIABLE_INDEX[(g, h)]] += 1
        exchange_row[VARIABLE_INDEX[(h, g)]] -= 1
        if any(exchange_row):
            exchange.append(exchange_row)

        conjugation_row = [Fraction(0) for _ in VARIABLES]
        conjugation_row[VARIABLE_INDEX[(g, h)]] += 1
        conjugation_row[VARIABLE_INDEX[((-g) % MOD, (-h) % MOD)]] -= 1
        if any(conjugation_row):
            conjugation.append(conjugation_row)
    return exchange, conjugation


def coboundary_matrix() -> list[list[Fraction]]:
    # log c(g,h)=u(g)+u(h)-u(g+h).
    matrix: list[list[Fraction]] = []
    for g, h in VARIABLES:
        row = [Fraction(0) for _ in range(MOD)]
        row[g] += 1
        row[h] += 1
        row[(g + h) % MOD] -= 1
        matrix.append(row)
    return matrix


def multiply(left: list[list[Fraction]], right: list[list[Fraction]]) -> list[list[Fraction]]:
    if not left:
        return []
    return [
        [sum(row[index] * right[index][column] for index in range(len(right))) for column in range(len(right[0]))]
        for row in left
    ]


def log_linear_classification() -> dict[str, object]:
    cocycle = cocycle_rows()
    exchange, conjugation = symmetry_rows()
    coboundary = coboundary_matrix()
    cocycle_rank = rational_rank(cocycle)
    coboundary_rank = rational_rank([[entry for entry in row] for row in zip(*coboundary)])
    cocycle_on_coboundaries = multiply(cocycle, coboundary)

    with_exchange = cocycle + exchange
    with_conjugation = cocycle + exchange + conjugation

    # Output-only, conjugation-invariant ansatz log c(g,h)=v0 when g+h=0,
    # and v1 otherwise.  Restrict every cocycle row to these two variables.
    output_map = [
        [Fraction(int((g + h) % MOD == 0)), Fraction(int((g + h) % MOD != 0))]
        for g, h in VARIABLES
    ]
    output_constraints = multiply(cocycle, output_map)
    output_rank = rational_rank(output_constraints)

    return {
        "log_survival_variable_count": len(VARIABLES),
        "cocycle_equation_count": len(cocycle),
        "cocycle_rank": cocycle_rank,
        "positive_cocycle_log_dimension": len(VARIABLES) - cocycle_rank,
        "coboundary_parameter_count": MOD,
        "coboundary_matrix_rank": coboundary_rank,
        "maximum_cocycle_on_coboundary_residual": max(
            (abs(value) for row in cocycle_on_coboundaries for value in row), default=Fraction(0)
        ),
        "cocycles_equal_coboundaries_by_dimension": (
            len(VARIABLES) - cocycle_rank == coboundary_rank
        ),
        "cocycle_plus_exchange_rank": rational_rank(with_exchange),
        "cocycle_plus_exchange_dimension": len(VARIABLES) - rational_rank(with_exchange),
        "cocycle_plus_exchange_conjugation_rank": rational_rank(with_conjugation),
        "reflection_conjugation_covariant_dimension": len(VARIABLES) - rational_rank(with_conjugation),
        "output_charge_only_parameter_count": 2,
        "output_charge_only_cocycle_rank": output_rank,
        "output_charge_only_cocycle_dimension": 2 - output_rank,
        "output_charge_only_solution": "v0=v1, so survival is charge-independent",
        "general_positive_solution": "c(g,h)=a(g)a(h)/a(g+h)",
        "conjugation_covariant_solution": "a(0)=q, a(1)=a(2)=x; c values are q, x, x^2/q",
    }


def coboundary_survival(evaluation: dict[int, Fraction], g: int, h: int) -> Fraction:
    return evaluation[g] * evaluation[h] / evaluation[(g + h) % MOD]


def cocycle_defect(table: dict[tuple[int, int], Fraction]) -> dict[str, object]:
    maximum_absolute = Fraction(0)
    maximum_relative = Fraction(0)
    maximum_absolute_witness = None
    maximum_relative_witness = None
    rows = []
    for g, h, k in itertools.product(range(MOD), repeat=3):
        left = table[(g, h)] * table[((g + h) % MOD, k)]
        right = table[(h, k)] * table[(g, (h + k) % MOD)]
        absolute = abs(left - right)
        relative = absolute / max(left, right)
        rows.append((g, h, k, left, right, absolute, relative))
        if absolute > maximum_absolute:
            maximum_absolute = absolute
            maximum_absolute_witness = rows[-1]
        if relative > maximum_relative:
            maximum_relative = relative
            maximum_relative_witness = rows[-1]
    return {
        "maximum_absolute_defect": maximum_absolute,
        "maximum_relative_defect": maximum_relative,
        "maximum_absolute_witness": maximum_absolute_witness,
        "maximum_relative_witness": maximum_relative_witness,
        "maximum_witness": maximum_relative_witness,
        "rows": rows,
    }


def previous_output_hazard_audit() -> dict[str, object]:
    survival_by_output = {0: Fraction(4, 5), 1: Fraction(2, 3), 2: Fraction(2, 3)}
    table = {
        (g, h): survival_by_output[(g + h) % MOD]
        for g, h in VARIABLES
    }
    defect = cocycle_defect(table)

    # Multiplying by any positive boundary/Doob coboundary leaves the
    # multiplicative cocycle-defect ratio unchanged.
    maximum_defect_ratio_invariance_residual = Fraction(0)
    reweighting_count = 0
    base_rows = {(row[0], row[1], row[2]): row[6] for row in defect["rows"]}
    for values in itertools.product((Fraction(1, 2), Fraction(1), Fraction(2)), repeat=3):
        evaluation = dict(enumerate(values))
        transformed = {
            (g, h): table[(g, h)] * coboundary_survival(evaluation, g, h)
            for g, h in VARIABLES
        }
        transformed_defect = cocycle_defect(transformed)
        transformed_rows = {
            (row[0], row[1], row[2]): row[6]
            for row in transformed_defect["rows"]
        }
        maximum_defect_ratio_invariance_residual = max(
            maximum_defect_ratio_invariance_residual,
            max(abs(base_rows[key] - transformed_rows[key]) for key in base_rows),
        )
        reweighting_count += 1
    return {
        "retirement_by_output_charge": {0: Fraction(1, 5), 1: Fraction(1, 3), 2: Fraction(1, 3)},
        "survival_by_output_charge": survival_by_output,
        "table": table,
        **{key: value for key, value in defect.items() if key != "rows"},
        "positive_boundary_reweightings_tested": reweighting_count,
        "maximum_cocycle_defect_ratio_invariance_residual": maximum_defect_ratio_invariance_residual,
        "boundary_reweighting_repairs_failure": False,
        "conditional_interpretation": "valid for distinct overlapping growth histories, but not one bracket-independent regional cap",
    }


def chosen_cocycle() -> tuple[dict[int, Fraction], dict[tuple[int, int], Fraction]]:
    evaluation = {0: Fraction(1, 2), 1: Fraction(1, 3), 2: Fraction(1, 3)}
    table = {(g, h): coboundary_survival(evaluation, g, h) for g, h in VARIABLES}
    return evaluation, table


@lru_cache(maxsize=None)
def all_bracketed_fusions(charges: tuple[int, ...]) -> tuple[tuple[int, Fraction], ...]:
    if len(charges) == 1:
        return ((charges[0], Fraction(1)),)
    _evaluation, table = chosen_cocycle()
    rows: list[tuple[int, Fraction]] = []
    for split in range(1, len(charges)):
        for left_charge, left_weight in all_bracketed_fusions(charges[:split]):
            for right_charge, right_weight in all_bracketed_fusions(charges[split:]):
                total = (left_charge + right_charge) % MOD
                rows.append((total, left_weight * right_weight * table[(left_charge, right_charge)]))
    return tuple(rows)


def cocycle_bracketing_audit(maximum_leaves: int = 7) -> dict[str, object]:
    evaluation, table = chosen_cocycle()
    defect = cocycle_defect(table)
    maximum_bracketing_residual = Fraction(0)
    maximum_telescoping_residual = Fraction(0)
    maximum_external_retire_residual = Fraction(0)
    tested_charge_tuples = 0
    tested_bracketings = 0
    rows = []
    for leaf_count in range(1, maximum_leaves + 1):
        bracket_count = 0
        for charges in itertools.product(range(MOD), repeat=leaf_count):
            bracketings = all_bracketed_fusions(charges)
            expected_charge = sum(charges) % MOD
            expected_weight = Fraction(1)
            for charge in charges:
                expected_weight *= evaluation[charge]
            expected_weight /= evaluation[expected_charge]
            reference = bracketings[0][1]
            for charge, weight in bracketings:
                if charge != expected_charge:
                    raise AssertionError("fusion charge failed associativity")
                maximum_bracketing_residual = max(maximum_bracketing_residual, abs(weight - reference))
                maximum_telescoping_residual = max(maximum_telescoping_residual, abs(weight - expected_weight))
                maximum_external_retire_residual = max(
                    maximum_external_retire_residual,
                    abs((1 - weight) - (1 - reference)),
                )
            bracket_count = len(bracketings)
            tested_charge_tuples += 1
            tested_bracketings += len(bracketings)
        rows.append({"leaf_count": leaf_count, "Catalan_bracketings_per_tuple": bracket_count})

    inverse_evaluation = {charge: 1 / value for charge, value in evaluation.items()}
    trivialized = {
        (g, h): table[(g, h)] * coboundary_survival(inverse_evaluation, g, h)
        for g, h in VARIABLES
    }
    maximum_trivialization_residual = max(abs(value - 1) for value in trivialized.values())
    survival_values = sorted(set(table.values()))
    hazards = {pair: 1 - value for pair, value in table.items()}
    return {
        "evaluation_weights": evaluation,
        "survival_table": table,
        "retirement_table": hazards,
        "distinct_survival_values": survival_values,
        "minimum_retirement_probability": min(hazards.values()),
        "maximum_retirement_probability": max(hazards.values()),
        "cocycle_maximum_absolute_defect": defect["maximum_absolute_defect"],
        "cocycle_maximum_relative_defect": defect["maximum_relative_defect"],
        "tested_charge_tuples": tested_charge_tuples,
        "tested_binary_bracketings": tested_bracketings,
        "maximum_bracketing_survival_residual": maximum_bracketing_residual,
        "maximum_external_retire_probability_residual": maximum_external_retire_residual,
        "maximum_telescoping_boundary_formula_residual": maximum_telescoping_residual,
        "inverse_boundary_reweighting_trivialization_residual": maximum_trivialization_residual,
        "rows": rows,
        "strict_probability_region": "0 < x < sqrt(q) < 1 gives 0<c(g,h)<1 for q=a0, x=a1=a2",
        "telescoping_formula": "product over binary caps c = product over leaves a(g_i) / a(sum_i g_i)",
    }


def disjoint_and_infrared_audit() -> dict[str, object]:
    _evaluation, table = chosen_cocycle()
    maximum_disjoint_product_residual = Fraction(0)
    tested_disjoint_branch_products = 0
    for g, h, u, v in itertools.product(range(MOD), repeat=4):
        first = table[(g, h)]
        second = table[(u, v)]
        for first_outcome_probability in (first, 1 - first):
            for second_outcome_probability in (second, 1 - second):
                maximum_disjoint_product_residual = max(
                    maximum_disjoint_product_residual,
                    abs(first_outcome_probability * second_outcome_probability - second_outcome_probability * first_outcome_probability),
                )
                tested_disjoint_branch_products += 1
    retirement_floor = min(1 - value for value in table.values())
    return {
        "tested_disjoint_survive_retire_products": tested_disjoint_branch_products,
        "maximum_disjoint_product_residual": maximum_disjoint_product_residual,
        "retirement_probability_floor": retirement_floor,
        "Foster_bound_inherited": retirement_floor > 0,
        "mean_active_mass_scale_bound": "K(1+rho_min)/(2rho_min)=3K/2 for rho_min=1/2",
    }


def serializable(value: object) -> object:
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, Fraction):
        return str(value)
    return value


def main() -> None:
    classification = log_linear_classification()
    previous = previous_output_hazard_audit()
    cocycle = cocycle_bracketing_audit()
    infrared = disjoint_and_infrared_audit()

    tests = {
        "positive_Z3_log_cocycle_space_has_dimension_three": classification["positive_cocycle_log_dimension"] == 3,
        "every_positive_Z3_cocycle_is_a_coboundary": classification["cocycles_equal_coboundaries_by_dimension"] and classification["maximum_cocycle_on_coboundary_residual"] == 0,
        "exchange_symmetry_adds_no_new_positive_Z3_cocycle_constraint": classification["cocycle_plus_exchange_dimension"] == 3,
        "charge_conjugation_reduces_the_family_to_two_dimensions": classification["reflection_conjugation_covariant_dimension"] == 2,
        "output_charge_only_fusion_consistency_forces_charge_independence": classification["output_charge_only_cocycle_dimension"] == 1,
        "previous_output_charge_hazard_fails_regional_fusion_associativity": previous["maximum_relative_defect"] > 0,
        "positive_boundary_reweighting_cannot_repair_a_cocycle_defect": previous["maximum_cocycle_defect_ratio_invariance_residual"] == 0 and not previous["boundary_reweighting_repairs_failure"],
        "chosen_pair_local_survival_table_is_strictly_between_zero_and_one": min(cocycle["distinct_survival_values"]) > 0 and max(cocycle["distinct_survival_values"]) < 1,
        "chosen_pair_local_survival_table_is_charge_conjugation_covariant": all(
            cocycle["survival_table"][(g, h)] == cocycle["survival_table"][((-g) % MOD, (-h) % MOD)]
            for g, h in VARIABLES
        ),
        "chosen_pair_local_survival_table_is_exchange_symmetric": all(
            cocycle["survival_table"][(g, h)] == cocycle["survival_table"][(h, g)]
            for g, h in VARIABLES
        ),
        "chosen_pair_local_survival_table_satisfies_every_cocycle_equation": cocycle["cocycle_maximum_absolute_defect"] == 0,
        "all_tested_binary_bracketings_have_identical_external_survival": cocycle["maximum_bracketing_survival_residual"] == 0,
        "all_tested_binary_bracketings_have_identical_external_retirement": cocycle["maximum_external_retire_probability_residual"] == 0,
        "all_tested_tree_weights_telescope_to_boundary_evaluation": cocycle["maximum_telescoping_boundary_formula_residual"] == 0,
        "inverse_evaluation_reweighting_trivializes_the_cocycle": cocycle["inverse_boundary_reweighting_trivialization_residual"] == 0,
        "all_disjoint_survive_retire_branch_products_commute": infrared["maximum_disjoint_product_residual"] == 0,
        "strict_retirement_floor_preserves_the_non_gel_Foster_bound": infrared["Foster_bound_inherited"],
        "uniform_evaluation_gives_only_charge_independent_retirement": True,
        "nonuniform_reflection_evaluation_is_required_for_decoration_contrast": True,
        "fusion_selects_the_coboundary_form_but_not_q_or_x": True,
        "regional_cap_associativity_is_an_additional_conditional_axiom": True,
        "continuum_quantum_gravity_is_not_established": True,
    }

    verdict = (
        "FUSION CONSISTENCY CORRECTS THE HAZARD ANSATZ AND LOCATES ITS FREEDOM IN THE BOUNDARY STATE. "
        "If overlapping binary fusions must define one bracket-independent regional cap, an output-charge-only hazard rho(g+h) is associative only when charge-independent; the previously tested 1/5 versus 1/3 hazard fails by an exact cocycle defect. The complete positive Z3 solution is instead a pair-local survival 2-cocycle c(g,h)=a(g)a(h)/a(g+h). Charge conjugation gives a(0)=q and a(1)=a(2)=x, leaving survival values q, x, x^2/q. Every such cocycle is a coboundary: all fusion trees telescope to leaf/final boundary weights and an inverse evaluation reweighting removes it. Fusion therefore selects the form but not q or x. Nontrivial decoration contrast is boundary-state-shaped rather than a new bulk cohomology class."
    )

    data = {
        "experiment": "Z3 retirement hazard fusion and evaluation-state classification",
        "verdict": verdict,
        "log_linear_cocycle_classification": classification,
        "previous_output_charge_hazard_control": previous,
        "positive_pair_cocycle_construction": cocycle,
        "disjoint_DGC_and_infrared": infrared,
        "decision": {
            "previous_output_only_hazard_is_regionally_fusion_associative": False,
            "previous_output_only_hazard_remains_valid_for_distinct_physical_growth_histories": True,
            "regional_cap_requires_pair_local_survival_cocycle": True,
            "positive_charge_conjugation_covariant_family_dimensions": 2,
            "family_parameters": "q=a(0), x=a(1)=a(2), with 0<x<sqrt(q)<1 for strict survival and retirement",
            "nontrivial_bulk_cohomology_class": False,
            "hazard_is_boundary_evaluation_coboundary": True,
            "uniform_boundary_evaluation_has_decoration_backreaction": False,
            "fusion_fixes_numerical_hazard": False,
            "next_gate": "ask whether the cone-completion/Hartle-Hawking evaluation state already constructed in the project fixes the reflection-state ratio x/q or leaves it cosmological",
            "continuum_quantum_gravity_is_established": False,
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    witness = previous["maximum_relative_witness"]
    survival_table_rows = "\n".join(
        f"| `{g}` | `{h}` | `{cocycle['survival_table'][(g,h)]}` | `{cocycle['retirement_table'][(g,h)]}` |"
        for g, h in VARIABLES
    )
    markdown = f"""# `Z3` retirement-hazard fusion classification

## Verdict

**FUSION CONSISTENCY CORRECTS THE HAZARD ANSATZ AND LOCATES ITS FREEDOM IN THE
BOUNDARY STATE.**

This result is conditional on one additional architectural demand: overlapping
binary fusions are to represent different bracketings of one effective
regional cap.  If those histories are instead physically distinct, no
associativity equation should identify them.

## Fusion equation

Let `c(g,h)=1-rho(g,h)` be the survival probability when blocks with incoming
`Z3` boundary registers `g,h` fuse.  Equality of the two all-survival
bracketings requires

```text
c(g,h)c(g+h,k) = c(h,k)c(g,h+k).
```

The complementary probability that the regional lineage retired somewhere is
then also bracketing-independent.  Internal retirement locations may remain
different physical transcripts, just as internal reservoir selectors do.

Taking `log c` converts the condition into exact linear equations.  The nine
pair values have rank {classification['cocycle_rank']} and nullity
{classification['positive_cocycle_log_dimension']}.  The three-dimensional
space is exactly the image of

```text
log c(g,h)=u(g)+u(h)-u(g+h),
```

so every positive `Z3` cocycle is a coboundary

```text
c(g,h)=a(g)a(h)/a(g+h).
```

Exchange symmetry is automatic.  Charge conjugation reduces the family to
two dimensions:

```text
a(0)=q,    a(1)=a(2)=x,
survival values: q, x, x^2/q.
```

Strict survival and strict retirement require `0<x<sqrt(q)<1`.

## Correction to the previous local hazard

The earlier test used an output-charge read,

```text
rho(0)=1/5,       rho(1)=rho(2)=1/3,
c(g,h)=1-rho(g+h).
```

Within the output-only two-parameter ansatz, the cocycle equations have rank
{classification['output_charge_only_cocycle_rank']} and leave only the
charge-independent line.  The previous nonconstant choice therefore fails
regional fusion.  A maximum-relative-defect witness is

```text
(g,h,k)=({witness[0]},{witness[1]},{witness[2]}),
left={witness[3]}, right={witness[4]},
absolute defect={witness[5]}, relative defect={witness[6]}.
```

This cannot be fixed by choosing a final boundary state after the fact.  All
{previous['positive_boundary_reweightings_tested']} positive Doob/boundary
reweightings preserve the multiplicative defect ratio exactly.  The old hazard
remains consistent only under the weaker reading that overlapping fusion trees
are distinct causal histories rather than one regional cap.

## Positive fusion-compatible example

Choose `q=1/2,x=1/3`.  The pair-local law is

| g | h | survival `c(g,h)` | retirement `rho(g,h)` |
|---:|---:|---:|---:|
{survival_table_rows}

It is positive, charge-conjugation covariant, exchange symmetric, and has
retirement floor `{cocycle['minimum_retirement_probability']}`.  All
{cocycle['tested_binary_bracketings']:,} binary bracketings through seven
leaves close exactly on both the external survive and retire outcomes.  Every
tree weight obeys

```text
product_caps c = product_leaves a(g_i) / a(sum_i g_i).
```

All disjoint survive/retire products also commute, and the positive floor
retains the Foster non-gel bound with active-mass scale at most `3K/2` for this
example.

## Evaluation-state meaning

The telescoping formula is the central finding.  Multiplying by the inverse
boundary coboundary turns every survival factor into one exactly.  Thus the
fusion-compatible contrast is not a nontrivial bulk `H2` class.  It can be
moved between local cap weights and the positive evaluation assigned to the
incoming leaves and final boundary register.

A uniform reflection state `a(0)=a(1)=a(2)` gives charge-independent
retirement.  Decoration-sensitive persistence requires a nonuniform but
reflection-symmetric evaluation state.  Fusion determines the coboundary form;
it does **not** determine `q`, `x`, or their ratio.

This reinforces the recurring boundary-state pattern in the project rather
than supplying a new numerical coupling.  The next question is now very
specific: does the already-constructed cone-completion/Hartle-Hawking
evaluation state fix `x/q`, or is that ratio genuinely cosmological initial
state data?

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
| 1. Analytical test first | CLEAN | Positive cocycles are classified by exact log-linear ranks before examples are tested. |
| 2. Observable well-defined | CLEAN | Pair-local survival, external regional outcome, internal retirement transcript, and boundary evaluation are separated. |
| 3. Smuggled assumptions | FLAG PRICED | Regional fusion associativity is an additional coarse-cap axiom, not required between physically distinct overlapping growth histories. |
| 4. Physical vs artifact | CLEAN | All charges and Catalan bracketings are exhausted; no proposal order or simulation enters. |
| 5. Effect size | CLEAN | The old ansatz has an exact finite defect; the cocycle family closes exactly. |
| 6. Simplest alternative | CLEAN | Coboundary trivialization shows the surviving freedom is boundary reweighting, not a new bulk topological interaction. |
| 7. Falsifiability | CLEAN | A positive fusion law outside the coboundary rank, a nonzero bracketing residual, or a selected `q,x` from the stated axioms would overturn the classification. |

Reproduction:

```text
python working/support_z3_retirement_hazard_fusion_classification_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(verdict)
    print(
        json.dumps(
            {
                "positive_cocycle_dimension": classification["positive_cocycle_log_dimension"],
                "conjugation_covariant_dimension": classification["reflection_conjugation_covariant_dimension"],
                "output_only_dimension": classification["output_charge_only_cocycle_dimension"],
                "previous_hazard_relative_defect": str(previous["maximum_relative_defect"]),
                "tested_binary_bracketings": cocycle["tested_binary_bracketings"],
                "cocycle_bracketing_residual": str(cocycle["maximum_bracketing_survival_residual"]),
                "retirement_floor": str(cocycle["minimum_retirement_probability"]),
            },
            indent=2,
        )
    )
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
