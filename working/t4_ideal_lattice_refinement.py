"""Search for a minimal multiplicity-sensitive state inside absorbing T4.

The equal-precursor diagnostic makes the order-ideal lattice J(P) operational:
each ideal is one possible birth precursor.  This script tests compressed
statistics of that lattice for strong lumpability and constructs the minimal
finite-horizon refinement needed to predict future ideal counts.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import json
from pathlib import Path

import causal_state_refinement as csr
import qualitative_support_automaton as qsa


HERE = Path(__file__).resolve().parent
STAGES = tuple(range(4, 9))
PARENT_STAGES = tuple(range(4, 8))


def canonical_counter(counter):
    return tuple(sorted(counter.items()))


def ideal_profile(mask, n):
    ideals = list(csr.growth.ideals_and_maxelts(mask, n))
    indicator = [0]*(1 << n)
    for ideal, _maxima in ideals:
        indicator[ideal] = 1
    upper = indicator[:]
    for bit in range(n):
        step = 1 << bit
        for subset in range(1 << n):
            if not subset & step:
                upper[subset] += upper[subset | step]

    shape_counts = Counter()
    rank_polynomial = Counter()
    upper_spectrum = Counter()
    shape_upper = Counter()
    size_shape_upper = Counter()
    records = []
    for ideal, maxima in ideals:
        shape = csr.SHAPE_INDEX[csr.newborn_shape(mask, n, maxima)]
        size = ideal.bit_count()
        volume = upper[ideal]
        shape_counts[shape] += 1
        rank_polynomial[size] += 1
        upper_spectrum[volume] += 1
        shape_upper[(shape, volume)] += 1
        size_shape_upper[(size, shape, volume)] += 1
        records.append((ideal, maxima, shape, size, volume))
    return {
        "ideal_count": len(ideals),
        "shape_counts": tuple(shape_counts[index] for index in range(5)),
        "rank_polynomial": tuple(rank_polynomial[index] for index in range(n+1)),
        "upper_spectrum": canonical_counter(upper_spectrum),
        "shape_upper_spectrum": canonical_counter(shape_upper),
        "size_shape_upper_profile": canonical_counter(size_shape_upper),
        "records": records,
    }


def normalized_row(counter):
    total = sum(counter.values())
    return tuple(sorted(
        ((child, Fraction(count, total)) for child, count in counter.items()),
        key=lambda item: repr(item[0]),
    ))


def transition_row(parent, stage, transitions, child_values, include_shape=False):
    counts = Counter()
    for (shape, child), multiplicity in transitions[stage][parent].items():
        key = ((shape, child_values[child]) if include_shape
               else child_values[child])
        counts[key] += multiplicity
    return normalized_row(counts)


def closure_statistics(name, values, t4_masks, transitions, include_shape=False):
    within = defaultdict(lambda: defaultdict(set))
    global_rows = defaultdict(set)
    witness = None
    for stage in PARENT_STAGES:
        child_values = values[stage+1]
        for parent in t4_masks[stage]:
            value = values[stage][parent]
            row = transition_row(parent, stage, transitions, child_values,
                                 include_shape=include_shape)
            within[stage][value].add(row)
            global_rows[value].add(row)
            if witness is None and len(within[stage][value]) > 1:
                members = [
                    other for other in t4_masks[stage]
                    if values[stage][other] == value
                ]
                row_groups = defaultdict(list)
                for other in members:
                    other_row = transition_row(
                        other, stage, transitions, child_values,
                        include_shape=include_shape,
                    )
                    row_groups[other_row].append(other)
                if len(row_groups) > 1:
                    representatives = [items[0] for items in row_groups.values()]
                    first_row, second_row = tuple(row_groups)[:2]
                    first_probabilities = dict(first_row)
                    second_probabilities = dict(second_row)
                    outcomes = set(first_probabilities) | set(second_probabilities)
                    total_variation = sum(
                        abs(first_probabilities.get(outcome, Fraction(0, 1)) -
                            second_probabilities.get(outcome, Fraction(0, 1)))
                        for outcome in outcomes
                    )/2
                    witness = {
                        "stage": stage,
                        "candidate_value": repr(value),
                        "canonical_mask_representatives": representatives[:2],
                        "distinct_successor_rows": len(row_groups),
                        "successor_support_sizes": [len(first_row), len(second_row)],
                        "total_variation_between_first_two_rows": str(total_variation),
                        "total_variation_float": float(total_variation),
                    }

    stage_rows = []
    for stage in PARENT_STAGES:
        groups = within[stage]
        violating = {value: rows for value, rows in groups.items() if len(rows) > 1}
        state_count = len(t4_masks[stage])
        stage_rows.append({
            "stage": stage,
            "states": state_count,
            "macro_values": len(groups),
            "compression_ratio": len(groups)/state_count,
            "collision_groups": sum(
                sum(values[stage][state] == value for state in t4_masks[stage]) > 1
                for value in groups
            ),
            "violating_groups": len(violating),
            "maximum_distinct_rows_in_group": max(
                (len(rows) for rows in groups.values()), default=0
            ),
            "within_stage_strongly_lumpable": not violating,
        })
    return {
        "candidate": name,
        "include_birth_shape_in_successor_observable": include_shape,
        "within_stage_strongly_lumpable_all": all(
            row["within_stage_strongly_lumpable"] for row in stage_rows
        ),
        "global_stage_independent_rows": all(len(rows) == 1 for rows in global_rows.values()),
        "stages": stage_rows,
        "first_nonclosure_witness": witness,
    }


def target_ideal_count_statistics(name, values, profiles, t4_masks, transitions,
                                  include_birth_shape=False):
    """Does the candidate determine the next ideal-count distribution?"""
    stage_rows = []
    witness = None
    for stage in PARENT_STAGES:
        groups = defaultdict(set)
        group_members = defaultdict(list)
        child_j = {mask: profile["ideal_count"]
                   for mask, profile in profiles[stage+1].items()}
        for parent in t4_masks[stage]:
            value = values[stage][parent]
            row = transition_row(parent, stage, transitions, child_j,
                                 include_shape=include_birth_shape)
            groups[value].add(row)
            group_members[value].append((parent, row))
        violating = {value: rows for value, rows in groups.items() if len(rows) > 1}
        if witness is None and violating:
            value = next(iter(violating))
            by_row = defaultdict(list)
            for parent, row in group_members[value]:
                by_row[row].append(parent)
            witness = {
                "stage": stage,
                "candidate_value": repr(value),
                "canonical_mask_representatives": [items[0] for items in by_row.values()][:2],
                "distinct_next_J_rows": len(by_row),
            }
        stage_rows.append({
            "stage": stage,
            "macro_values": len(groups),
            "violating_groups": len(violating),
            "predicts_next_ideal_count_exactly": not violating,
        })
    return {
        "candidate": name,
        "include_birth_shape": include_birth_shape,
        "all_stages_exact": all(row["predicts_next_ideal_count_exactly"] for row in stage_rows),
        "stages": stage_rows,
        "first_failure_witness": witness,
    }


def finite_horizon_j_refinement(horizon, profiles, t4_masks, transitions):
    signatures = {
        horizon: {
            mask: ("J", profiles[horizon][mask]["ideal_count"])
            for mask in t4_masks[horizon]
        }
    }
    for stage in range(horizon-1, 3, -1):
        child_values = signatures[stage+1]
        rows = {}
        for parent in t4_masks[stage]:
            row = transition_row(parent, stage, transitions, child_values)
            rows[parent] = (
                "J-future",
                profiles[stage][parent]["ideal_count"],
                row,
            )
        signatures[stage] = rows
    census = []
    for stage in range(4, horizon+1):
        values = signatures[stage]
        classes = Counter(values.values())
        census.append({
            "stage": stage,
            "states": len(values),
            "classes": len(classes),
            "compression_ratio": len(classes)/len(values),
            "singleton_classes": sum(size == 1 for size in classes.values()),
            "states_in_singleton_classes": sum(
                size for size in classes.values() if size == 1
            ),
            "fully_separates": len(classes) == len(values),
        })
    return census, signatures


def same_partition(left, right):
    states = tuple(left)
    return all(
        (left[a] == left[b]) == (right[a] == right[b])
        for offset, a in enumerate(states) for b in states[offset+1:]
    )


def main():
    masks, transitions = csr.build_sparse_growth(8)
    t4_masks = {
        stage: tuple(mask for mask in masks[stage]
                     if qsa.structural_type(mask, stage) == "T4")
        for stage in STAGES
    }
    profiles = {
        stage: {mask: ideal_profile(mask, stage) for mask in t4_masks[stage]}
        for stage in STAGES
    }

    candidate_names = (
        "ideal_count",
        "shape_counts",
        "rank_polynomial",
        "upper_spectrum",
        "shape_upper_spectrum",
        "size_shape_upper_profile",
    )
    values = {
        name: {
            stage: {mask: profiles[stage][mask][name] for mask in t4_masks[stage]}
            for stage in STAGES
        }
        for name in candidate_names
    }
    candidate_census = {
        name: [
            {
                "stage": stage,
                "states": len(t4_masks[stage]),
                "macro_values": len(set(values[name][stage].values())),
                "compression_ratio": (
                    len(set(values[name][stage].values()))/len(t4_masks[stage])
                ),
            }
            for stage in STAGES
        ]
        for name in candidate_names
    }

    # Verify J(child)=J(parent)+upper_volume(I) for every individual T4 birth.
    identity_checks = 0
    identity_mismatches = []
    for stage in PARENT_STAGES:
        for parent in t4_masks[stage]:
            parent_j = profiles[stage][parent]["ideal_count"]
            for ideal, _maxima, shape, _size, upper_volume in profiles[stage][parent]["records"]:
                raw = csr.growth.child_mask(parent, stage, ideal)
                child, _permutation, _automorphisms = csr.growth.canon_poset(raw, stage+1)
                child_j = profiles[stage+1][child]["ideal_count"]
                identity_checks += 1
                if child_j != parent_j + upper_volume and len(identity_mismatches) < 8:
                    identity_mismatches.append({
                        "stage": stage,
                        "parent_mask": parent,
                        "child_mask": child,
                        "shape": list(csr.SHAPES[shape]),
                        "parent_J": parent_j,
                        "upper_volume": upper_volume,
                        "child_J": child_j,
                    })

    next_j_tests = [
        target_ideal_count_statistics(
            name, values[name], profiles, t4_masks, transitions,
            include_birth_shape=False,
        )
        for name in candidate_names
    ]
    joint_shape_next_j_tests = [
        target_ideal_count_statistics(
            name, values[name], profiles, t4_masks, transitions,
            include_birth_shape=True,
        )
        for name in candidate_names
    ]
    self_closure_tests = [
        closure_statistics(name, values[name], t4_masks, transitions)
        for name in candidate_names
    ]

    minimal_target_partitions = []
    for stage in PARENT_STAGES:
        child_j = {mask: profile["ideal_count"]
                   for mask, profile in profiles[stage+1].items()}
        next_j_rows = {
            parent: transition_row(parent, stage, transitions, child_j)
            for parent in t4_masks[stage]
        }
        joint_rows = {
            parent: transition_row(
                parent, stage, transitions, child_j, include_shape=True
            )
            for parent in t4_masks[stage]
        }
        minimal_target_partitions.append({
            "stage": stage,
            "next_J_minimal_classes": len(set(next_j_rows.values())),
            "joint_shape_next_J_minimal_classes": len(set(joint_rows.values())),
            "upper_spectrum_classes": len(set(values["upper_spectrum"][stage].values())),
            "upper_partition_equals_next_J_partition": same_partition(
                values["upper_spectrum"][stage], next_j_rows
            ),
            "upper_partition_equals_joint_shape_next_J_partition": same_partition(
                values["upper_spectrum"][stage], joint_rows
            ),
        })

    horizon_results = []
    horizon_signatures = {}
    for horizon in range(5, 9):
        census, signatures = finite_horizon_j_refinement(
            horizon, profiles, t4_masks, transitions
        )
        horizon_results.append({"horizon": horizon, "census": census})
        horizon_signatures[horizon] = signatures

    one_step_partition_matches_upper = {}
    for stage in PARENT_STAGES:
        one_step_signatures = horizon_signatures[stage+1][stage]
        one_step_partition_matches_upper[str(stage)] = same_partition(
            one_step_signatures, values["upper_spectrum"][stage]
        )

    result = {
        "experiment": "multiplicity-sensitive refinement inside T4",
        "scope": {
            "T4_states_per_stage": {
                str(stage): len(t4_masks[stage]) for stage in STAGES
            },
            "parent_stages": list(PARENT_STAGES),
            "equal_precursor_diagnostic": True,
        },
        "ideal_lattice_identity": {
            "statement": "J(P+_I x) = J(P) + |{K in J(P): I subseteq K}|",
            "individual_births_checked": identity_checks,
            "mismatches": len(identity_mismatches),
            "witnesses": identity_mismatches,
        },
        "predict_next_ideal_count": next_j_tests,
        "predict_joint_birth_shape_and_next_ideal_count": joint_shape_next_j_tests,
        "candidate_census": candidate_census,
        "candidate_self_closure": self_closure_tests,
        "minimal_one_step_statistic": {
            "next_J": "upper_spectrum",
            "joint_birth_shape_and_next_J_general_sufficient_statistic": "shape_upper_spectrum",
            "joint_birth_shape_and_next_J_empirical_minimum_stages_4_to_7": "upper_spectrum",
            "target_partition_census": minimal_target_partitions,
            "one_step_J_refinement_partition_equals_upper_spectrum": one_step_partition_matches_upper,
            "minimality_reason": (
                "Given J(P), the next-J distribution recovers the counts at "
                "upper volume u=J(child)-J(P); therefore upper_spectrum is "
                "minimal up to a relabelling of its bins."
            ),
        },
        "finite_horizon_minimal_J_future_refinement": horizon_results,
        "interpretation": {
            "smallest_exact_one_step_variable_found": "upper_spectrum",
            "smallest_shape_resolved_one_step_variable_found_in_window": "upper_spectrum",
            "general_analytic_shape_resolved_sufficient_variable": "shape_upper_spectrum",
            "fixed_small_self_markov_variable_found": any(
                test["within_stage_strongly_lumpable_all"]
                and max(row["compression_ratio"] for row in test["stages"]) < 1.0
                for test in self_closure_tests
            ),
            "warning": (
                "One-step sufficiency is not self-closure. Deeper J-future "
                "refinement measures how rapidly the state expands toward the "
                "full causet over the finite window."
            ),
        },
    }

    json_path = HERE / "t4_ideal_lattice_refinement.json"
    json_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    test_by_name = {item["candidate"]: item for item in next_j_tests}
    self_by_name = {item["candidate"]: item for item in self_closure_tests}
    strongest_witness = self_by_name["size_shape_upper_profile"]["first_nonclosure_witness"]
    lines = [
        "# Multiplicity-sensitive refinement inside T4", "",
        "## Verdict", "",
        f"The exact identity `J(P+_I x)=J(P)+u_P(I)` passed **{identity_checks}** individual T4 births with **{len(identity_mismatches)}** mismatches. Here `J(P)` is the number of order ideals and `u_P(I)` is the number of ideals containing precursor `I`.", "",
        "Consequently, the smallest exact one-step statistic for the next ideal-count distribution is the **upper-volume spectrum** `H_P(u)=#{I:u_P(I)=u}`. The general analytic refinement sufficient for the joint newborn-shape/next-count law is `H_P(shape,u)`; over stages 4--7 the unrefined `H_P(u)` already induces exactly the same minimal joint partition.", "",
        "## Candidate gates", "",
        "| candidate | predicts next J | self-closes | stage-7 classes / states |", "|---|---:|---:|---:|",
    ]
    for name in candidate_names:
        stage7 = next(row for row in self_by_name[name]["stages"] if row["stage"] == 7)
        lines.append(
            f"| `{name}` | {test_by_name[name]['all_stages_exact']} | "
            f"{self_by_name[name]['within_stage_strongly_lumpable_all']} | "
            f"{stage7['macro_values']} / {stage7['states']} |"
        )
    lines.extend([
        "", "Predicting one observable is weaker than being a Markov state: `self-closes` asks whether equal candidate values induce exactly equal distributions of the candidate at the next stage.", "",
        f"The strongest collision occurs at stage {strongest_witness['stage']}: canonical masks `{strongest_witness['canonical_mask_representatives'][0]}` and `{strongest_witness['canonical_mask_representatives'][1]}` have the same joint size/shape/upper-volume profile but successor laws separated by exact total variation `{strongest_witness['total_variation_between_first_two_rows']}` (`{strongest_witness['total_variation_float']:.8f}`). Thus the missing data are correlations among ideals, not another one-ideal statistic.", "",
        "## Finite-horizon minimal refinement of J", "",
        "Starting only from `J`, backward probabilistic refinement gives the smallest state that predicts all future `J` values through a chosen horizon.", "",
        "| horizon | stage | classes | T4 states | compression | fully separated |", "|---:|---:|---:|---:|---:|---:|",
    ])
    for horizon in horizon_results:
        for row in horizon["census"]:
            lines.append(
                f"| {horizon['horizon']} | {row['stage']} | {row['classes']} | "
                f"{row['states']} | {row['compression_ratio']:.6f} | {row['fully_separates']} |"
            )
    lines.extend([
        "", "## Interpretation", "",
        "The upper-volume spectrum is a genuine new intermediate object: it is intrinsic, multiplicity-sensitive, and exactly sufficient for one-step evolution of the ideal count. It is not assumed or fitted; it follows from the ideal-lattice identity.", "",
        "Whether it is a compact autonomous state is a separate gate. Failure of self-closure means that its successor law depends on higher correlations in the ideal lattice. Repeated refinement then quantifies how much of the original causet those correlations reconstruct.", "",
        "Because a finite poset is recoverable from its full distributive ideal lattice (Birkhoff representation), expansion all the way to the complete lattice would be no compression at all. The useful question is therefore whether the refinement stabilizes well before that point.",
    ])
    report_path = HERE / "t4_ideal_lattice_refinement_result.md"
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({
        "T4_counts": {stage: len(t4_masks[stage]) for stage in STAGES},
        "identity_births_checked": identity_checks,
        "identity_mismatches": len(identity_mismatches),
        "next_J_exact_candidates": [
            item["candidate"] for item in next_j_tests if item["all_stages_exact"]
        ],
        "self_closing_candidates": [
            item["candidate"] for item in self_closure_tests
            if item["within_stage_strongly_lumpable_all"]
        ],
        "horizon8_census": horizon_results[-1]["census"],
        "json": str(json_path),
        "report": str(report_path),
    }, indent=2))


if __name__ == "__main__":
    main()
