"""Solve the frozen-interface stage-9 first-order and L1 update equations.

All 268 stage-8 transducer rows are constants.  Each genuinely new
(memory, histogram) key receives two possible unknowns, f and next L1.  Exact
unread-effect locality and the normalized L1 update are imposed on every
canonical joint stage-9 parent.  Duplicate sparse equations are removed before
rational elimination.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
import json
import pickle
from pathlib import Path

import completion_location_harmonic_generator_gate as harmonic
import joint_read_bell_family_no_go as bell
import stage8_nonlinear_kernel_response_gate as exact_solver
import stage9_frozen_interface_census as census_gate


HERE = Path(__file__).resolve().parent
INPUT = HERE / "stage9_frozen_interface_occurrences.pkl"
OUTPUT = HERE / "stage9_frozen_interface_first_order_gate.json"
SOLUTION = HERE / "stage9_frozen_interface_first_order_solution.pkl"


def as_fraction(key):
    return Fraction(key[0], key[1])


def fixed_value(fixed_table, kind, key):
    row = fixed_table.get(key)
    if row is None:
        return None
    if kind == "f":
        return as_fraction(row[0])
    if kind == "l1":
        return as_fraction(row[2][0])
    raise KeyError(kind)


def reduced_equation(terms, target, fixed_table):
    coefficients = defaultdict(Fraction)
    rhs = target
    for coefficient, kind, key in terms:
        value = fixed_value(fixed_table, kind, key)
        if value is None:
            coefficients[(kind, key)] += coefficient
        else:
            rhs -= coefficient * value
    return {
        variable: value for variable, value in coefficients.items() if value
    }, rhs


def equation_signature(equation):
    coefficients, rhs = equation
    return tuple(sorted(coefficients.items(), key=repr)), rhs


def build_equations(data):
    fixed_table = data["fixed_table"]
    uniform = next(
        baseline for baseline in harmonic.baseline_specs()
        if baseline["kind"] == "uniform"
    )
    equations = {}
    raw_counts = defaultdict(int)
    immediate_conflicts = []
    new_keys = set()
    for parent_number, (_state, mask, memory, outcomes) in enumerate(
        data["rows"], 1
    ):
        probabilities = harmonic.probabilities(
            mask, census_gate.PARENT_STAGE, uniform
        )
        mean = defaultdict(Fraction)
        unread = set()
        keys = set()
        for support, key, both_readable in outcomes:
            mean[key] += probabilities[support]
            keys.add(key)
            if not both_readable:
                unread.add(key)
            if key not in fixed_table:
                new_keys.add(key)

        mean_terms = tuple(
            (coefficient, "f", key) for key, coefficient in mean.items()
        )
        for key in unread:
            equation = reduced_equation(
                ((Fraction(1), "f", key),)
                + tuple((-coefficient, kind, other)
                        for coefficient, kind, other in mean_terms),
                Fraction(0), fixed_table,
            )
            raw_counts["unread_locality"] += 1
            signature = equation_signature(equation)
            if not equation[0] and equation[1]:
                if len(immediate_conflicts) < 10:
                    immediate_conflicts.append({
                        "kind": "unread_locality",
                        "parent_number": parent_number,
                        "residual": str(equation[1]),
                    })
            equations.setdefault(signature, equation)

        parent_l1 = as_fraction(memory[0])
        for key in keys:
            equation = reduced_equation(
                (
                    (Fraction(1), "l1", key),
                    (Fraction(-1), "f", key),
                ) + mean_terms,
                parent_l1, fixed_table,
            )
            raw_counts["l1_update"] += 1
            signature = equation_signature(equation)
            if not equation[0] and equation[1]:
                if len(immediate_conflicts) < 10:
                    immediate_conflicts.append({
                        "kind": "l1_update",
                        "parent_number": parent_number,
                        "residual": str(equation[1]),
                    })
            equations.setdefault(signature, equation)
        if parent_number % 2500 == 0:
            print(
                "equation parents", parent_number, "/", len(data["rows"]),
                "unique rows", len(equations), flush=True,
            )
    return (
        tuple(equations.values()), tuple(sorted(new_keys, key=repr)),
        dict(raw_counts), immediate_conflicts,
    )


def residual_audit(equations, solution):
    violations = []
    count = 0
    for number, (coefficients, rhs) in enumerate(equations):
        residual = sum(
            coefficient * solution[variable]
            for variable, coefficient in coefficients.items()
        ) - rhs
        if residual:
            count += 1
            if len(violations) < 10:
                violations.append({
                    "equation_number": number,
                    "residual": str(residual),
                })
    return {"violation_count": count, "sample_violations": violations}


def main():
    with INPUT.open("rb") as handle:
        data = pickle.load(handle)
    equations, new_keys, raw_counts, immediate = build_equations(data)
    variables = tuple(
        (kind, key) for key in new_keys for kind in ("f", "l1")
    )
    print(
        "first-order system", len(variables), "variables",
        len(equations), "unique equations", raw_counts, flush=True,
    )

    modular = []
    for prime in bell.PRIMES:
        coefficient_rank = bell.modular_rank(
            tuple(coefficients for coefficients, _rhs in equations),
            variables, prime,
        )
        constant = ("__rhs__", prime)
        augmented_rows = []
        for coefficients, rhs in equations:
            row = dict(coefficients)
            if rhs:
                row[constant] = -rhs
            augmented_rows.append(row)
        augmented_rank = bell.modular_rank(
            tuple(augmented_rows), variables + (constant,), prime
        )
        row = {
            "prime": prime,
            "coefficient_rank": coefficient_rank,
            "augmented_rank": augmented_rank,
            "consistent": coefficient_rank == augmented_rank,
            "free_dimension": len(variables) - coefficient_rank,
        }
        modular.append(row)
        print("modular", row, flush=True)

    solution = None
    exact = None
    residual = None
    if not immediate and all(row["consistent"] for row in modular):
        solution, exact = exact_solver.sparse_particular_solve(
            equations, variables
        )
        print("exact", exact, flush=True)
        if solution is not None:
            residual = residual_audit(equations, solution)
            with SOLUTION.open("wb") as handle:
                pickle.dump({
                    "solution": solution,
                    "new_keys": new_keys,
                    "fixed_table": data["fixed_table"],
                    "exact_audit": exact,
                }, handle, protocol=pickle.HIGHEST_PROTOCOL)

    output = {
        "experiment": "stage-9 frozen-interface first-order extension",
        "new_interface_key_count": len(new_keys),
        "variable_count": len(variables),
        "raw_equation_counts": raw_counts,
        "deduplicated_equation_count": len(equations),
        "immediate_fixed_row_conflict_count": len(immediate),
        "sample_immediate_conflicts": immediate,
        "modular_rank_audit": modular,
        "exact_solve": exact,
        "exact_residual_audit": residual,
        "decision": {
            "old_rows_pass_stage9_locality_and_l1_updates": not immediate,
            "first_order_extension_exists": bool(
                solution is not None and residual["violation_count"] == 0
            ) if residual is not None else False,
            "first_order_extension_unique": bool(
                exact is not None and exact.get("free_dimension") == 0
            ),
            "diamond_sewing_still_required": True,
            "second_order_extension_still_required": True,
        },
        "scope_note": (
            "This is a necessary exact gate. It imposes every stage-9 unread "
            "locality and normalized L1 update equation, with all stage-8 "
            "rows fixed, but does not yet impose final-state equality around "
            "stage-8-rooted diamonds or solve g/L2."
        ),
        "premortem": {
            "analytical_test_first": "sparse exact linear image membership",
            "observable_well_defined": "normalized log-potential increment",
            "smuggled_assumption": "new rows may be added but old rows are frozen",
            "algorithm_artifact": "duplicate equations removed exactly",
            "effect_size": "exact rank and rational residual",
            "simplest_alternative": "fixed-row contradiction checked first",
            "falsifier": "augmented rank increase or exact residual",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(json.dumps(output, indent=2), flush=True)


if __name__ == "__main__":
    main()
