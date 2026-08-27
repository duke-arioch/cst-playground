"""Categorical groupoid-convolution gate for Morita cap contraction.

For every adjacent two-birth cylinder, solve

    Q_direct = M_right W M_left,

where M are the one-birth q_N=1 Morita kernels and W is diagonal on the
intermediate unlabeled causets.  A categorical rescue requires one positive W
per intermediate size, independent of source, target, and CSG coupling law.

The script also tests natural-labelling/stabilizer candidates and increasingly
permissive controls to distinguish a genuine orbit measure from fitted
dynamics.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import unlabeled_morita_amplitude_cylinder_gate as cylinder  # noqa: E402


TOL = 1.0e-10
MAX_SIZE = cylinder.MAX_SIZE
JSON_PATH = HERE / "morita_groupoid_convolution_gate.json"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def direct_morita_kernel(levels, transitions, start, length):
    end = start + length
    fine_product = np.eye(len(levels[start]["relations"]))
    for stage in range(start, end):
        fine_product = transitions[stage]["fine"] @ fine_product

    direct = np.zeros((
        len(levels[end]["class_keys"]),
        len(levels[start]["class_keys"]),
    ))
    within_orbit_residual = 0.0
    initial_relabelling_residual = 0.0
    for parent_key, parent_members in levels[start]["classes"].items():
        member_maps = []
        for parent_member in parent_members:
            grouped = {}
            for final_index, amplitude in enumerate(
                fine_product[:, parent_member]
            ):
                if abs(amplitude) <= TOL:
                    continue
                final_key = levels[end]["keys"][final_index]
                grouped.setdefault(final_key, []).append(amplitude)
            representative = {}
            for final_key, amplitudes in grouped.items():
                within_orbit_residual = max(
                    within_orbit_residual,
                    max(abs(value - amplitudes[0]) for value in amplitudes),
                )
                representative[final_key] = amplitudes[0]
            member_maps.append(representative)
        reference = member_maps[0]
        for candidate in member_maps[1:]:
            if candidate.keys() != reference.keys():
                initial_relabelling_residual = math.inf
                continue
            initial_relabelling_residual = max(
                initial_relabelling_residual,
                max(abs(candidate[key] - reference[key]) for key in reference),
            )
        column = levels[start]["class_index"][parent_key]
        for final_key, amplitude in reference.items():
            row = levels[end]["class_index"][final_key]
            direct[row, column] = amplitude
    return direct, {
        "within_final_orbit_DGC_residual": within_orbit_residual,
        "initial_relabelling_residual": initial_relabelling_residual,
    }


def convolution_design(left, right):
    # left: final x intermediate; right: intermediate x initial.
    return np.column_stack([
        np.outer(left[:, middle], right[middle, :]).reshape(-1)
        for middle in range(left.shape[1])
    ])


def solve_system(design, target):
    target = np.asarray(target).reshape(-1)
    solution, _residuals, rank, singular = np.linalg.lstsq(
        design, target, rcond=1.0e-12
    )
    error = design @ solution - target
    scale = max(max_abs(target), TOL)
    return {
        "equation_count": design.shape[0],
        "variable_count": design.shape[1],
        "rank": int(rank),
        "nullity": int(design.shape[1] - rank),
        "maximum_absolute_residual": max_abs(error),
        "relative_maximum_residual": max_abs(error) / scale,
        "l2_residual": float(np.linalg.norm(error)),
        "minimum_weight": float(solution.min()),
        "maximum_weight": float(solution.max()),
        "negative_weight_count": int(np.sum(solution < -TOL)),
        "solution": solution,
        "singular_values": singular,
        "exact_to_tolerance": max_abs(error) < TOL,
        "positive_to_tolerance": float(solution.min()) > -TOL,
    }


def candidate_residual(design, target, candidate):
    target = np.asarray(target).reshape(-1)
    vector = design @ np.asarray(candidate, dtype=float)
    raw = max_abs(vector - target)
    denominator = float(np.vdot(vector, vector).real)
    optimal_scale = (
        float(np.vdot(vector, target).real) / denominator
        if denominator > TOL else 0.0
    )
    scaled = max_abs(optimal_scale * vector - target)
    return {
        "raw_maximum_residual": raw,
        "best_scalar": optimal_scale,
        "scaled_maximum_residual": scaled,
    }


def automorphism_order(relation, size):
    return len(cylinder.peer.seven.poset_automorphisms(
        relation, tuple(range(size))
    ))


def candidate_weights(level):
    rows = []
    candidates = {
        "identity": [],
        "inverse_natural_labelling_multiplicity": [],
        "natural_labelling_multiplicity": [],
        "inverse_sqrt_natural_labelling_multiplicity": [],
        "inverse_automorphism_order": [],
        "automorphism_order": [],
    }
    for key in level["class_keys"]:
        members = level["classes"][key]
        representative = level["relations"][members[0]]
        multiplicity = len(members)
        automorphisms = automorphism_order(representative, level["size"])
        rows.append({
            "canonical_key": key,
            "natural_labelling_multiplicity": multiplicity,
            "automorphism_order": automorphisms,
        })
        candidates["identity"].append(1.0)
        candidates["inverse_natural_labelling_multiplicity"].append(
            1.0 / multiplicity
        )
        candidates["natural_labelling_multiplicity"].append(float(multiplicity))
        candidates["inverse_sqrt_natural_labelling_multiplicity"].append(
            1.0 / math.sqrt(multiplicity)
        )
        candidates["inverse_automorphism_order"].append(1.0 / automorphisms)
        candidates["automorphism_order"].append(float(automorphisms))
    return rows, candidates


def source_dependent_design(left, right):
    final_count, middle_count = left.shape
    initial_count = right.shape[1]
    columns = []
    for initial in range(initial_count):
        for middle in range(middle_count):
            matrix = np.zeros((final_count, initial_count))
            matrix[:, initial] = left[:, middle] * right[middle, initial]
            columns.append(matrix.reshape(-1))
    return np.column_stack(columns)


def build_gate_data():
    levels = {
        size: cylinder.build_level(size) for size in range(MAX_SIZE + 1)
    }
    family_data = {}
    for family, couplings in cylinder.peer.coupling_families().items():
        transitions = {
            size: cylinder.transition_data(
                levels[size], levels[size + 1], couplings
            )
            for size in range(MAX_SIZE)
        }
        two_step = {}
        for start in range(MAX_SIZE - 1):
            direct, audit = direct_morita_kernel(
                levels, transitions, start, 2
            )
            left = transitions[start + 1]["candidate_matrices"][
                "Morita_representative"
            ]
            right = transitions[start]["candidate_matrices"][
                "Morita_representative"
            ]
            two_step[start] = {
                "direct": direct,
                "left": left,
                "right": right,
                "design": convolution_design(left, right),
                "source_design": source_dependent_design(left, right),
                "audit": audit,
            }
        family_data[family] = {
            "couplings": couplings,
            "transitions": transitions,
            "two_step": two_step,
        }
    return levels, family_data


def stage_solutions(levels, family_data):
    rows = {}
    universal_weights = {}
    maximum_audit_residual = 0.0
    for start in range(MAX_SIZE - 1):
        designs = []
        targets = []
        per_family = {}
        source_designs = []
        for family, data in family_data.items():
            item = data["two_step"][start]
            designs.append(item["design"])
            targets.append(item["direct"].reshape(-1))
            source_designs.append(item["source_design"])
            per_family[family] = solve_system(
                item["design"], item["direct"]
            )
            maximum_audit_residual = max(
                maximum_audit_residual,
                item["audit"]["within_final_orbit_DGC_residual"],
                item["audit"]["initial_relabelling_residual"],
            )
        universal_design = np.vstack(designs)
        universal_target = np.concatenate(targets)
        universal = solve_system(universal_design, universal_target)
        universal_weights[start + 1] = universal["solution"]
        source_universal = solve_system(
            np.vstack(source_designs), universal_target
        )
        orbit_rows, candidates = candidate_weights(levels[start + 1])
        candidate_rows = {
            name: candidate_residual(
                universal_design, universal_target, candidate
            )
            for name, candidate in candidates.items()
        }
        rows[start + 1] = {
            "intermediate_size": start + 1,
            "intermediate_orbit_count": len(levels[start + 1]["class_keys"]),
            "universal_coupling_independent": universal,
            "per_family": per_family,
            "source_dependent_coupling_independent_control": source_universal,
            "orbit_rows": orbit_rows,
            "cardinality_candidates": candidate_rows,
        }
    return rows, universal_weights, maximum_audit_residual


def minimal_analytic_obstruction(levels, family_data):
    """Extract the exact size-1 -> size-3 1+1=1 contradiction."""
    middle_antichain = ()
    middle_chain = ((0, 1),)
    final_antichain = ()
    final_one_link = ((0, 1),)
    final_chain = ((0, 1), (0, 2), (1, 2))
    middle_index = levels[2]["class_index"]
    final_index = levels[3]["class_index"]
    rows = []
    for family, data in family_data.items():
        item = data["two_step"][1]
        design = item["design"]
        target = item["direct"].reshape(-1)
        initial_count = len(levels[1]["class_keys"])
        assert initial_count == 1
        antichain_row = final_index[final_antichain]
        one_link_row = final_index[final_one_link]
        chain_row = final_index[final_chain]
        a_column = middle_index[middle_antichain]
        c_column = middle_index[middle_chain]
        forced_a = target[antichain_row] / design[antichain_row, a_column]
        forced_c = target[chain_row] / design[chain_row, c_column]
        mixed_direct = target[one_link_row]
        mixed_staged = (
            design[one_link_row, a_column] * forced_a
            + design[one_link_row, c_column] * forced_c
        )
        rows.append({
            "family": family,
            "forced_antichain_weight": forced_a,
            "forced_chain_weight": forced_c,
            "mixed_direct_amplitude": mixed_direct,
            "mixed_staged_amplitude": mixed_staged,
            "mixed_overcount_ratio": mixed_staged / mixed_direct,
            "contradiction_residual": abs(mixed_staged - mixed_direct),
        })
    return {
        "intermediate_objects": (
            "two-antichain A", "two-chain C"
        ),
        "pure_endpoint_equations": "w_A=1 and w_C=1",
        "mixed_endpoint_equation": "w_A+w_C=1",
        "contradiction": "1+1=1",
        "endpoint_dependent_control": (
            "pure endpoints require weight 1; the mixed endpoint requires "
            "the two channel weights to sum to 1 (for example 1/2 each)"
        ),
        "rows": rows,
        "maximum_forced_weight_residual": max(
            max(abs(row["forced_antichain_weight"] - 1.0),
                abs(row["forced_chain_weight"] - 1.0))
            for row in rows
        ),
        "maximum_overcount_ratio_residual_from_two": max(
            abs(row["mixed_overcount_ratio"] - 2.0) for row in rows
        ),
    }


def weighted_multistep_audit(levels, family_data, weights):
    rows = []
    for family, data in family_data.items():
        transitions = data["transitions"]
        for length in range(2, MAX_SIZE + 1):
            for start in range(MAX_SIZE - length + 1):
                end = start + length
                product = transitions[start]["candidate_matrices"][
                    "Morita_representative"
                ]
                for stage in range(start + 1, end):
                    product = (
                        transitions[stage]["candidate_matrices"][
                            "Morita_representative"
                        ]
                        @ np.diag(weights[stage]) @ product
                    )
                direct, audit = direct_morita_kernel(
                    levels, transitions, start, length
                )
                rows.append({
                    "family": family,
                    "start_size": start,
                    "length": length,
                    "residual": max_abs(product - direct),
                    **audit,
                })
    return rows


def compact_solution(solution):
    return {
        key: value for key, value in solution.items()
        if key not in ("solution", "singular_values")
    } | {
        "solution": solution["solution"],
        "singular_values": solution["singular_values"],
    }


def main():
    levels, family_data = build_gate_data()
    stages, weights, audit_residual = stage_solutions(levels, family_data)
    analytic_obstruction = minimal_analytic_obstruction(levels, family_data)
    multistep = weighted_multistep_audit(levels, family_data, weights)

    universal_exact = all(
        row["universal_coupling_independent"]["exact_to_tolerance"]
        for row in stages.values()
    )
    universal_positive = all(
        row["universal_coupling_independent"]["positive_to_tolerance"]
        for row in stages.values()
    )
    per_family_exact = all(
        solution["exact_to_tolerance"]
        for row in stages.values() for solution in row["per_family"].values()
    )
    source_exact = all(
        row["source_dependent_coupling_independent_control"][
            "exact_to_tolerance"
        ] for row in stages.values()
    )
    decision = {
        "direct_Morita_kernels_are_DGC_and_relabelling_invariant": (
            audit_residual < TOL
        ),
        "universal_coupling_independent_intermediate_weight_exists": (
            universal_exact
        ),
        "universal_weight_is_positive": universal_exact and universal_positive,
        "coupling_dependent_intermediate_only_weights_suffice": per_family_exact,
        "source_dependent_coupling_independent_weights_suffice": source_exact,
        "universal_weights_pass_all_multistep_cylinders": (
            universal_exact
            and max(row["residual"] for row in multistep) < TOL
        ),
        "categorical_Morita_rescue_passes": (
            universal_exact and universal_positive
            and max(row["residual"] for row in multistep) < TOL
        ),
    }
    if decision["categorical_Morita_rescue_passes"]:
        verdict = (
            "A positive coupling-independent intermediate orbit measure makes "
            "Morita contraction functorial; the local-measurement reading is "
            "categorically rescued."
        )
    elif source_exact or per_family_exact:
        verdict = (
            "No universal categorical orbit measure exists. More permissive "
            "source- or coupling-dependent repairs work, so any rescue is new "
            "dynamics rather than CST gauge structure."
        )
    else:
        verdict = (
            "No universal, coupling-dependent intermediate-only, or universal "
            "source-dependent orbit weights make Morita contraction functorial. "
            "The contraction is terminal in the tested architecture."
        )

    result = {
        "experiment": "categorical Morita groupoid-convolution gate",
        "premortem": {
            "analytical_first": "finite linear feasibility before fitting",
            "observable": "direct versus staged unlabeled Morita kernels",
            "smuggled_assumption": (
                "universal, coupling-dependent, and source-dependent weights "
                "are classified separately"
            ),
            "algorithm_artifact": (
                "all naturally labelled representatives through five events"
            ),
            "effect_size": "rank, nullity, signed lower-bound residual, positivity",
            "simplest_alternative": (
                "endpoint bookkeeping can mimic a categorical measure"
            ),
            "falsifier": (
                "one positive coupling-independent diagonal weight at every size"
            ),
        },
        "maximum_direct_kernel_audit_residual": audit_residual,
        "minimal_analytic_obstruction": analytic_obstruction,
        "stage_solutions": stages,
        "weighted_multistep_audit": multistep,
        "decision": decision,
        "verdict": verdict,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== categorical Morita convolution gate ===")
    print("direct-kernel audit residual:", audit_residual)
    print("minimal obstruction:",
          analytic_obstruction["pure_endpoint_equations"], ";",
          analytic_obstruction["mixed_endpoint_equation"], "=>",
          analytic_obstruction["contradiction"])
    print("mixed overcount ratios:", [
        row["mixed_overcount_ratio"]
        for row in analytic_obstruction["rows"]
    ])
    for size, row in stages.items():
        universal = row["universal_coupling_independent"]
        print(
            "intermediate size", size,
            "vars/rank", universal["variable_count"], universal["rank"],
            "residual", universal["maximum_absolute_residual"],
            "min weight", universal["minimum_weight"],
            "per-family exact", all(
                value["exact_to_tolerance"]
                for value in row["per_family"].values()
            ),
            "source-control", row[
                "source_dependent_coupling_independent_control"
            ]["maximum_absolute_residual"],
        )
    print("weighted multistep maximum residual:", max(
        row["residual"] for row in multistep
    ))
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
