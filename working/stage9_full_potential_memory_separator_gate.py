"""Test whether higher coherent potential memory separates stage-9 aliases.

The local control is the exact intrinsic read class.  The existing transducer
kept only (L1,L2), although exact coboundary integration also produced the full
state polynomial.  This gate asks whether L3/L4 or the full polynomial prevents
the remaining immutable stage-9 conflicts from reusing stage-8 rows.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
import json
import pickle
from pathlib import Path

import higher_order_joint_read_pair_census as pair_census

import stage8_f_crdt_frontier_gate as frontier
import stage8_f_frontier_field_ablation as ablation
import stage8_h2_finite_state_transducer_gate as transducer
import stage8_h2_state_potential_gate as potential_gate
import stage9_conflict_separator_census as separator
import stage9_frozen_interface_census as frozen_census


HERE = Path(__file__).resolve().parent
SEPARATOR_CACHE = HERE / "stage9_conflict_separator_cache.pkl"
OUTPUT = HERE / "stage9_full_potential_memory_separator_gate.json"


def fraction_key(value):
    value = Fraction(value)
    return value.numerator, value.denominator


def normalized_polynomial(potential):
    denominator = potential["den"]
    if len(denominator) != 1 or not denominator[0]:
        raise AssertionError("expected the audited polynomial potential gauge")
    coefficients = [value / denominator[0] for value in potential["num"]]
    if not coefficients or not coefficients[0]:
        raise AssertionError("potential has zero constant term")
    constant = coefficients[0]
    coefficients = [value / constant for value in coefficients]
    while len(coefficients) > 1 and not coefficients[-1]:
        coefficients.pop()
    return tuple(coefficients)


def coherent_labels(potential):
    polynomial = normalized_polynomial(potential)
    padded = polynomial + (Fraction(0),) * max(0, 5 - len(polynomial))
    a1, a2, a3, a4 = padded[1:5]
    log3 = a3 - a1 * a2 + a1 ** 3 / 3
    log4 = (
        a4 - a1 * a3 - a2 ** 2 / 2
        + a1 ** 2 * a2 - a1 ** 4 / 4
    )
    higher_coefficients = tuple(fraction_key(value) for value in padded[3:])
    return {
        "degree_control": len(polynomial) - 1,
        "log3": fraction_key(log3),
        "log4": fraction_key(log4),
        "log3_log4": (fraction_key(log3), fraction_key(log4)),
        "higher_polynomial_coefficients": higher_coefficients,
        "full_polynomial": tuple(fraction_key(value) for value in polynomial),
    }


def minimal_key(data, frontiers, edge):
    memory = transducer.state_labels(
        data["potentials"][edge["parent"]]
    )["log_pair"]
    histogram = ablation.project_histogram(
        frontiers[edge["read_class"]]["local_type_histogram"],
        frozen_census.MINIMAL_INDICES, frozen_census.MODULUS,
    )
    return memory, histogram


def main():
    with SEPARATOR_CACHE.open("rb") as handle:
        cached_conflicts = pickle.load(handle)
    conflicts = cached_conflicts["conflicts"]
    arm_atoms = cached_conflicts["arm_atoms"]
    joint = transducer.load_joint_data()
    marked = potential_gate.build_or_load_graph()
    with frontier.FRONTIER_CACHE.open("rb") as handle:
        stage8_frontiers = pickle.load(handle)

    relevant_keys = {
        arm[3]
        for conflict in conflicts
        for arm in (conflict["left"], conflict["right"])
    }
    modes = tuple(coherent_labels(next(iter(joint["potentials"].values()))))
    training = {mode: defaultdict(set) for mode in modes}
    seen = set()
    for edge in joint["graph"]["edges"]:
        identity = (
            edge["parent"], edge["child"], edge["read_class"],
            edge["q"], edge["z"],
        )
        if identity in seen:
            continue
        seen.add(identity)
        key = minimal_key(joint, stage8_frontiers, edge)
        if key not in relevant_keys:
            continue
        labels = coherent_labels(joint["potentials"][edge["parent"]])
        read_class = edge["read_class"]
        for mode in modes:
            training[mode][key].add((labels[mode], read_class))

    state_cache = {}
    arm_labels = {}
    for conflict_number, conflict in enumerate(conflicts, 1):
        for side in ("left", "right"):
            mask, vertex_count, support, key = conflict[side]
            identity = mask, vertex_count, support, key
            if identity in arm_labels:
                continue
            state_identity = mask, vertex_count
            if state_identity not in state_cache:
                state = pair_census.joint_signature(
                    mask, vertex_count, marked["old_edges"],
                    marked["old_cycle"], marked["old_automorphisms"],
                )
                state_cache[state_identity] = coherent_labels(
                    joint["potentials"][state]
                )
            read_class = arm_atoms[identity]["__exact_read_class_control"]
            arm_labels[identity] = state_cache[state_identity], read_class
        if conflict_number % 50 == 0:
            print(
                "memory controls", conflict_number, "/", len(conflicts),
                "states", len(state_cache), flush=True,
            )

    audits = []
    for mode in modes:
        unresolved = 0
        fixed_arms = 0
        for conflict in conflicts:
            fixed_sides = []
            for side in ("left", "right"):
                arm = conflict[side]
                identity = arm[0], arm[1], arm[2], arm[3]
                labels, read_class = arm_labels[identity]
                signature = labels[mode], read_class
                fixed_sides.append(
                    signature in training[mode].get(arm[3], set())
                )
            fixed_arms += sum(map(int, fixed_sides))
            unresolved += int(all(fixed_sides))
        audits.append({
            "memory_refinement": mode,
            "unresolved_fixed_conflict_count": unresolved,
            "arm_occurrences_still_fixed_count": fixed_arms,
            "separates_all_immutable_conflicts": unresolved == 0,
        })

    passes = [row for row in audits if row["separates_all_immutable_conflicts"]]
    output = {
        "experiment": "higher coherent potential memory separator",
        "fixed_conflict_occurrence_count": len(conflicts),
        "unique_stage9_intermediate_state_count": len(state_cache),
        "memory_refinement_audits": audits,
        "decision": {
            "higher_coherent_memory_separates_conflicts": bool(passes),
            "log3_alone_suffices": any(
                row["memory_refinement"] == "log3" for row in passes
            ),
            "log3_log4_suffices": any(
                row["memory_refinement"] == "log3_log4" for row in passes
            ),
            "full_polynomial_suffices": any(
                row["memory_refinement"] == "full_polynomial"
                for row in passes
            ),
            "full_frozen_sewing_retest_required": bool(passes),
        },
        "scope_note": (
            "The exact read class is included as a diagnostic control. A pass "
            "shows that truncating durable algebraic memory caused the fixed "
            "alias, but does not prove a bounded all-depth memory alphabet."
        ),
        "premortem": {
            "analytical_test_first": "exact separator membership",
            "observable_well_defined": "root-normalized coboundary polynomial",
            "smuggled_assumption": "no new causal field; existing potential only",
            "algorithm_artifact": "joint state canonicalization is reused",
            "effect_size": "exact unresolved-conflict counts",
            "simplest_alternative": "L1/L2 truncation",
            "falsifier": "one conflict remains fixed with full potential memory",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(json.dumps(output, indent=2), flush=True)


if __name__ == "__main__":
    main()
