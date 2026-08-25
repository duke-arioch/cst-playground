"""Test the compact H^2 formula family augmented only by pure cubes."""

from __future__ import annotations

from fractions import Fraction
import json
import pickle
from pathlib import Path

import joint_read_bell_family_no_go as bell
import stage7_intrinsic_formula_search as search
import stage8_h2_higher_order_gate as higher
import stage8_h2_intrinsic_formula_gate as formula
import stage8_quadratic_projective_gate as stage8


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
LIFT_CACHE = HERE / "stage8_exact_affine_line_lift_cache.pkl"
EQUATION_CACHE = HERE / "stage8_h2_affine_equations_cache.pkl"
OUTPUT = HERE / "stage8_h2_pure_cubic_formula_gate.json"
HORIZON = 8


def main():
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    with LIFT_CACHE.open("rb") as handle:
        lifted = pickle.load(handle)
    f_lookup = lifted["full_base"]
    source, _target, _new = stage8.variable_sets(problem["ledger"])
    descriptors = {
        key: search.descriptor(key, problem["ledger"]) for key in source
    }
    vectors = formula.nested_vectors(
        source, descriptors, f_lookup
    )["quadratic_plus_generated"]
    for key in source:
        if not formula.gate_active(descriptors[key]):
            continue
        base = search.base_feature_values(descriptors[key])
        for name in search.BASE_FEATURES:
            value = Fraction(base[name]) ** 3
            if value:
                vectors[key][f"pure_cube:{name}"] = value
    names = formula.parameter_names(vectors)

    if EQUATION_CACHE.exists():
        print("loading affine equation cache", flush=True)
        with EQUATION_CACHE.open("rb") as handle:
            equations = pickle.load(handle)
    else:
        locality_rows, _variables, _counts = bell.locality_rows(
            problem["ledger"]["parents"], problem["uniform"]
        )
        locality = tuple(
            (coefficients, Fraction(0))
            for stage, coefficients in locality_rows if stage <= HORIZON
        )
        order_two, order_three, _source_audit = higher.sewing_equations(
            problem, f_lookup
        )
        equations = locality + order_two + order_three
        with EQUATION_CACHE.open("wb") as handle:
            pickle.dump(equations, handle, protocol=pickle.HIGHEST_PROTOCOL)
    print(
        "pure-cubic model", len(names), "parameters", len(equations),
        "equations", flush=True,
    )

    parameters, solve_audit = formula.exact_stream_solve(
        equations, vectors, names, "pure_cubic"
    )
    equation_check = None
    full_audit = None
    nonzero_parameters = None
    value_census = None
    if parameters is not None:
        g_lookup = formula.evaluate_formula(source, vectors, parameters)
        equation_check = formula.equation_audit(equations, g_lookup)
        full_audit = higher.full_audit(problem, f_lookup, g_lookup)
        nonzero_parameters = {
            name: str(value) for name, value in parameters.items() if value
        }
        value_census = {
            "nonzero_class_count": sum(bool(value) for value in g_lookup.values()),
            "distinct_value_count": len(set(g_lookup.values())),
            "maximum_absolute_value": str(max(
                (abs(value) for value in g_lookup.values()), default=0
            )),
        }
    output = {
        "experiment": "quadratic/generated intrinsic H^2 law plus pure cubes",
        "parameter_count": len(names),
        "added_pure_cube_count": len(search.BASE_FEATURES),
        "solve_audit": solve_audit,
        "exact_equation_audit": equation_check,
        "full_order_one_through_six_audit": full_audit,
        "nonzero_parameters": nonzero_parameters,
        "value_census": value_census,
        "decision": {
            "pure_cube_refinement_is_exactly_consistent": parameters is not None,
            "full_sewing_verified": bool(
                full_audit is not None and full_audit["all_orders_pass"]
            ),
            "compact_formula_established": bool(
                equation_check is not None
                and equation_check["violation_count"] == 0
                and full_audit is not None and full_audit["all_orders_pass"]
            ),
        },
        "scope_note": (
            "Pure cubes were selected as the smallest permutation-invariant "
            "cubic refinement identified by the exact cokernel screen."
        ),
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("result", output, flush=True)


if __name__ == "__main__":
    main()
