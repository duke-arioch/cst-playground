"""Add every stage-8-rooted diamond equality to the stage-9 L1 solve."""

from __future__ import annotations

from fractions import Fraction
import json
import pickle
from pathlib import Path

import completion_location_two_birth_sewing_gate as sewing
import local_kernel_group_scan as growth
import stage4_to5_cycle_support_orbit_census as causal_census

import stage8_h2_finite_state_transducer_gate as transducer
import stage8_nonlinear_kernel_response_gate as exact_solver
import stage9_frozen_interface_census as census_gate
import stage9_frozen_interface_first_order_gate as first_gate


HERE = Path(__file__).resolve().parent
OCCURRENCES = HERE / "stage9_frozen_interface_occurrences.pkl"
FIRST_SOLUTION = HERE / "stage9_frozen_interface_first_order_solution.pkl"
OUTPUT = HERE / "stage9_frozen_interface_l1_diamond_gate.json"
SOLUTION = HERE / "stage9_frozen_interface_l1_diamond_solution.pkl"

_FIXED_TABLE = None


def _init_worker(fixed_table):
    global _FIXED_TABLE
    _FIXED_TABLE = fixed_table


def _diamond_arm(task):
    parent_number, mask, vertex_count, memory, ideals, support_a = task
    base_histogram = census_gate.raw_minimal_histogram(
        mask, vertex_count, support_a
    )
    base_key = memory, base_histogram
    if base_key not in _FIXED_TABLE:
        raise AssertionError("stage-8 first birth is not in frozen table")
    child_memory = _FIXED_TABLE[base_key][2]
    child_mask = growth.child_mask(mask, vertex_count, support_a)
    child_hasse = causal_census.hasse_edges(child_mask, vertex_count + 1)
    after = {
        support_b: (
            child_memory,
            census_gate.raw_minimal_histogram(
                child_mask, vertex_count + 1, support_b, child_hasse
            ),
        )
        for support_b in ideals if support_b != support_a
    }
    return parent_number, support_a, after


def value(fixed_table, solution, key):
    fixed = first_gate.fixed_value(fixed_table, "l1", key)
    return fixed if fixed is not None else solution[("l1", key)]


def swap_vertices(mask, vertex_count, left, right):
    permutation = list(range(vertex_count))
    permutation[left], permutation[right] = right, left
    result = 0
    for source in range(vertex_count):
        for target in range(vertex_count):
            if (mask >> (source * vertex_count + target)) & 1:
                result |= 1 << (
                    permutation[source] * vertex_count + permutation[target]
                )
    return result


def main():
    with OCCURRENCES.open("rb") as handle:
        data = pickle.load(handle)
    with FIRST_SOLUTION.open("rb") as handle:
        first = pickle.load(handle)
    fixed_table = data["fixed_table"]
    first_solution = first["solution"]

    joint = transducer.load_joint_data()
    stage = 8
    parent_rows = []
    parent_metadata = []
    tasks = []
    for parent_number, state in enumerate(
        sorted(joint["graph"]["stage_states"][stage], key=repr)
    ):
        mask, vertex_count = joint["graph"]["joint_representatives"][state]
        memory = transducer.state_labels(
            joint["potentials"][state]
        )["log_pair"]
        ideals = tuple(
            support for support, _maxima
            in sewing.transition_ideals(mask, vertex_count)
        )
        parent_rows.append(ideals)
        parent_metadata.append((mask, vertex_count, memory))
        tasks.extend(
            (parent_number, mask, vertex_count, memory, ideals, support_a)
            for support_a in ideals
        )
    diamond_equations = {}
    comparison_count = 0
    current_violation_count = 0
    immediate_conflicts = []
    immediate_conflict_count = 0
    distinct_fixed_conflicts = set()
    samples = []
    pending = {}
    completed_parents = 0
    # The individual arms take milliseconds; on Windows, importing this
    # research stack in spawned workers costs far more than the computation.
    _init_worker(fixed_table)
    for arm_number, task in enumerate(tasks, 1):
            parent_number, support_a, after = _diamond_arm(task)
            arms = pending.setdefault(parent_number, {})
            arms[support_a] = after
            ideals = parent_rows[parent_number]
            if len(arms) != len(ideals):
                continue
            for left_index, support_a in enumerate(ideals):
                for support_b in ideals[left_index + 1:]:
                    left_key = arms[support_a][support_b]
                    right_key = arms[support_b][support_a]
                    comparison_count += 1
                    residual = (
                        value(fixed_table, first_solution, left_key)
                        - value(fixed_table, first_solution, right_key)
                    )
                    if residual:
                        current_violation_count += 1
                        if len(samples) < 10:
                            samples.append({
                                "left_key": repr(left_key)[:700],
                                "right_key": repr(right_key)[:700],
                                "residual": str(residual),
                            })
                    equation = first_gate.reduced_equation(
                        (
                            (Fraction(1), "l1", left_key),
                            (Fraction(-1), "l1", right_key),
                        ),
                        Fraction(0), fixed_table,
                    )
                    signature = first_gate.equation_signature(equation)
                    if not equation[0] and equation[1]:
                        immediate_conflict_count += 1
                        distinct_fixed_conflicts.add(signature)
                        if len(immediate_conflicts) < 10:
                            base_mask, base_count, _memory = parent_metadata[
                                parent_number
                            ]
                            child_a = growth.child_mask(
                                base_mask, base_count, support_a
                            )
                            child_b = growth.child_mask(
                                base_mask, base_count, support_b
                            )
                            final_left = growth.child_mask(
                                child_a, base_count + 1, support_b
                            )
                            final_right = growth.child_mask(
                                child_b, base_count + 1, support_a
                            )
                            immediate_conflicts.append({
                                "parent_number": parent_number,
                                "support_A": support_a,
                                "support_B": support_b,
                                "left_key": repr(left_key)[:700],
                                "right_key": repr(right_key)[:700],
                                "residual": str(equation[1]),
                                "same_final_causet_under_newborn_swap": (
                                    final_left == swap_vertices(
                                        final_right, base_count + 2,
                                        base_count, base_count + 1,
                                    )
                                ),
                            })
                    diamond_equations.setdefault(signature, equation)
            del pending[parent_number]
            completed_parents += 1
            if completed_parents % 250 == 0:
                print(
                    "diamond parents", completed_parents, "/", len(parent_rows),
                    "arms", arm_number, "/", len(tasks),
                    "comparisons", comparison_count,
                    "unique rows", len(diamond_equations), flush=True,
                )

    base_equations, new_keys, raw_counts, base_immediate = (
        first_gate.build_equations(data)
    )
    combined_map = {
        first_gate.equation_signature(equation): equation
        for equation in base_equations
    }
    combined_map.update(diamond_equations)
    combined = tuple(combined_map.values())
    variables = tuple(
        (kind, key) for key in new_keys for kind in ("f", "l1")
    )
    print(
        "combined", len(variables), "variables", len(combined),
        "equations", flush=True,
    )
    solution = None
    exact = None
    residual = None
    if not immediate_conflict_count and not base_immediate:
        solution, exact = exact_solver.sparse_particular_solve(
            combined, variables
        )
        print("exact", exact, flush=True)
        if solution is not None:
            residual = first_gate.residual_audit(combined, solution)
            with SOLUTION.open("wb") as handle:
                pickle.dump({
                    "solution": solution,
                    "new_keys": new_keys,
                    "fixed_table": fixed_table,
                    "exact_audit": exact,
                }, handle, protocol=pickle.HIGHEST_PROTOCOL)

    output = {
        "experiment": "stage-9 frozen-interface L1 diamond extension",
        "stage8_parent_count": len(parent_rows),
        "diamond_arm_count": len(tasks),
        "diamond_comparison_count": comparison_count,
        "unique_diamond_equation_count": len(diamond_equations),
        "free_zero_first_solution_violation_count": current_violation_count,
        "sample_free_zero_violations": samples,
        "immediate_fixed_row_diamond_conflict_count": immediate_conflict_count,
        "distinct_fixed_row_conflict_equation_count": len(
            distinct_fixed_conflicts
        ),
        "sample_fixed_row_conflicts": immediate_conflicts,
        "combined_equation_count": len(combined),
        "exact_solve": exact,
        "exact_residual_audit": residual,
        "decision": {
            "frozen_old_rows_have_no_direct_diamond_conflict": not immediate_conflict_count,
            "locality_l1_and_diamond_extension_exists": bool(
                solution is not None and residual["violation_count"] == 0
            ) if residual is not None else False,
            "extension_unique": bool(
                exact is not None and exact.get("free_dimension") == 0
            ),
            "second_order_extension_still_required": False,
            "second_order_not_attempted_because_first_order_failed": bool(
                immediate_conflict_count
            ),
        },
        "scope_note": (
            "Every two-birth diamond rooted at a canonical stage-8 parent is "
            "included. Equality is imposed on the absolute next-L1 output of "
            "the frozen interface, which is equivalent to first-log sewing "
            "once the stage-9 normalized update equations hold."
        ),
        "premortem": {
            "analytical_test_first": "exact final-memory equality",
            "observable_well_defined": "same raw final causet in both orders",
            "smuggled_assumption": "selected stage-8 table remains fixed",
            "algorithm_artifact": "both birth orders use raw invariant histograms",
            "effect_size": "exact violation and rank counts",
            "simplest_alternative": "free-zero failure is separated from existence",
            "falsifier": "fixed-row conflict or inconsistent rational system",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(json.dumps(output, indent=2), flush=True)


if __name__ == "__main__":
    main()
