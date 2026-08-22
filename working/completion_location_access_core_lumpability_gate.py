"""Markov-sufficiency gate for the dependency-closed access core.

The unread-edge quotient gives 117 canonical access cores through stage seven.
This script asks whether the baseline CST transition law projects to those
cores.  For every full marked causet P it aggregates transition probabilities
by the target access-core component.

Two notions are tested exactly:

* strong lumpability includes the probability of remaining in the same core
  through an unread/no-op birth;
* jump-chain lumpability conditions on leaving the core through a readable
  update and ignores the spectator-controlled waiting time.

The tests are repeated for the core alone, core plus raw stage, and two small
unread-shell summaries.  A probabilistic partition-refinement control reports
the minimal finite-horizon refinement required by the exact transition law.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
import itertools
import json
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import completion_location_harmonic_generator_gate as harmonic  # noqa: E402
import completion_location_two_birth_sewing_gate as sewing  # noqa: E402
import completion_location_unread_quotient_gate as quotient_gate  # noqa: E402
import stage4_to5_cycle_support_orbit_census as census  # noqa: E402


PARENT_MASK = harmonic.PARENT_MASK
TERMINAL_STAGE = harmonic.MAX_PARENT_STAGE + 1


def transition_measures(graph, quotient, baseline):
    component_of = quotient["component_of"]
    result = {}
    for stage in range(4, harmonic.MAX_PARENT_STAGE + 1):
        for signature in graph["states_by_stage"][stage]:
            mask, vertex_count, _completion = graph["representatives"][signature]
            probabilities = harmonic.probabilities(mask, vertex_count, baseline)
            full = defaultdict(Fraction)
            for transition in graph["transitions"][signature]:
                full[component_of[transition["child"]]] += probabilities[
                    transition["support"]
                ]
            current = component_of[signature]
            exit_mass = sum(
                value for component, value in full.items()
                if component != current
            )
            if exit_mass <= 0:
                raise AssertionError("positive baseline lost every readable exit")
            jump = {
                component: value / exit_mass
                for component, value in full.items()
                if component != current and value
            }
            result[signature] = {
                "full": dict(full),
                "jump": jump,
                "exit_mass": exit_mass,
                "self_mass": full.get(current, Fraction(0)),
            }
    return result


def total_variation(left, right):
    keys = set(left) | set(right)
    return sum(
        abs(left.get(key, Fraction(0)) - right.get(key, Fraction(0)))
        for key in keys
    ) / 2


def differing_targets(left, right, limit=8):
    rows = []
    for target in sorted(set(left) | set(right)):
        left_value = left.get(target, Fraction(0))
        right_value = right.get(target, Fraction(0))
        if left_value == right_value:
            continue
        rows.append({
            "target_component": target,
            "left_probability": str(left_value),
            "right_probability": str(right_value),
        })
        if len(rows) == limit:
            break
    return rows


def state_descriptor(graph, quotient, signature, measures):
    mask, stage, completion = graph["representatives"][signature]
    return {
        "mask": mask,
        "stage": stage,
        "completion": completion,
        "component": quotient["component_of"][signature],
        "exit_mass": str(measures[signature]["exit_mass"]),
        "self_mass": str(measures[signature]["self_mass"]),
    }


def partition_profiles(graph, quotient):
    component_of = quotient["component_of"]

    def core(signature):
        return (component_of[signature],)

    def core_stage(signature):
        return (
            component_of[signature],
            graph["representatives"][signature][1],
        )

    def population_shell(signature):
        features = graph["features"][signature]
        return (
            component_of[signature],
            features["d_only"],
            features["neither"],
        )

    def causal_shell(signature):
        features = graph["features"][signature]
        return (
            component_of[signature],
            features["d_only"],
            features["neither"],
            features["new_relations"],
            features["new_links"],
            features["mixed_links"],
            features["new_maxima"],
            features["interval_1"],
            features["interval_2"],
        )

    return {
        "access_core_only": core,
        "access_core_plus_raw_stage": core_stage,
        "access_core_plus_unread_population": population_shell,
        "access_core_plus_local_causal_shell": causal_shell,
    }


def lumpability_audit(graph, quotient, measures, profile_name, profile):
    blocks = defaultdict(list)
    for signature in measures:
        blocks[profile(signature)].append(signature)
    nontrivial = {
        key: tuple(values) for key, values in blocks.items()
        if len(values) >= 2
    }
    pair_count = sum(
        len(values) * (len(values) - 1) // 2
        for values in nontrivial.values()
    )
    states_covered = len({
        signature for values in nontrivial.values() for signature in values
    })

    full_pass_blocks = 0
    jump_pass_blocks = 0
    waiting_only_blocks = 0
    maximum_full_tv = Fraction(0)
    maximum_jump_tv = Fraction(0)
    first_full_witness = None
    first_jump_witness = None
    for block_key, signatures in sorted(nontrivial.items(), key=lambda item: repr(item[0])):
        full_pass = True
        jump_pass = True
        for left_signature, right_signature in itertools.combinations(signatures, 2):
            left = measures[left_signature]
            right = measures[right_signature]
            full_tv = total_variation(left["full"], right["full"])
            jump_tv = total_variation(left["jump"], right["jump"])
            maximum_full_tv = max(maximum_full_tv, full_tv)
            maximum_jump_tv = max(maximum_jump_tv, jump_tv)
            if full_tv:
                full_pass = False
                if first_full_witness is None:
                    first_full_witness = {
                        "block_key": tuple(str(value) for value in block_key),
                        "left": state_descriptor(
                            graph, quotient, left_signature, measures
                        ),
                        "right": state_descriptor(
                            graph, quotient, right_signature, measures
                        ),
                        "total_variation": str(full_tv),
                        "differing_targets": differing_targets(
                            left["full"], right["full"]
                        ),
                    }
            if jump_tv:
                jump_pass = False
                if first_jump_witness is None:
                    first_jump_witness = {
                        "block_key": tuple(str(value) for value in block_key),
                        "left": state_descriptor(
                            graph, quotient, left_signature, measures
                        ),
                        "right": state_descriptor(
                            graph, quotient, right_signature, measures
                        ),
                        "total_variation": str(jump_tv),
                        "differing_targets": differing_targets(
                            left["jump"], right["jump"]
                        ),
                    }
        full_pass_blocks += int(full_pass)
        jump_pass_blocks += int(jump_pass)
        waiting_only_blocks += int(jump_pass and not full_pass)

    nontrivial_count = len(nontrivial)
    return {
        "partition": profile_name,
        "total_block_count_on_nonterminal_states": len(blocks),
        "nontrivial_block_count": nontrivial_count,
        "nonterminal_states_in_nontrivial_blocks": states_covered,
        "state_pair_comparisons": pair_count,
        "strong_lumpable_nontrivial_blocks": full_pass_blocks,
        "jump_lumpable_nontrivial_blocks": jump_pass_blocks,
        "waiting_time_only_failure_blocks": waiting_only_blocks,
        "all_nontrivial_blocks_strongly_lumpable": (
            nontrivial_count > 0 and full_pass_blocks == nontrivial_count
        ),
        "all_nontrivial_blocks_jump_lumpable": (
            nontrivial_count > 0 and jump_pass_blocks == nontrivial_count
        ),
        "maximum_strong_total_variation": str(maximum_full_tv),
        "maximum_jump_total_variation": str(maximum_jump_tv),
        "first_strong_witness": first_full_witness,
        "first_jump_witness": first_jump_witness,
        "vacuous_pass_guard": (
            "a global pass requires at least one block with two states"
        ),
    }


def probabilistic_refinement(graph, quotient, baseline, mode):
    """Coarsest refinement of access cores stable under the finite transition law."""
    component_of = quotient["component_of"]
    labels = {signature: component_of[signature] for signature in quotient["state_keys"]}
    transition_cache = {}
    for stage in range(4, harmonic.MAX_PARENT_STAGE + 1):
        for signature in graph["states_by_stage"][stage]:
            mask, vertex_count, _completion = graph["representatives"][signature]
            p = harmonic.probabilities(mask, vertex_count, baseline)
            transition_cache[signature] = tuple(
                (transition["child"], p[transition["support"]],
                 transition["readable"])
                for transition in graph["transitions"][signature]
            )

    iterations = 0
    while True:
        signatures = {}
        for signature in quotient["state_keys"]:
            stage = graph["representatives"][signature][1]
            component = component_of[signature]
            if stage == TERMINAL_STAGE:
                value = (component, "terminal")
            else:
                distribution = defaultdict(Fraction)
                if mode == "strong":
                    rows = transition_cache[signature]
                    normalization = Fraction(1)
                elif mode == "jump":
                    rows = tuple(
                        row for row in transition_cache[signature] if row[2]
                    )
                    normalization = sum(row[1] for row in rows)
                else:
                    raise ValueError(mode)
                for child, probability, _readable in rows:
                    distribution[labels[child]] += probability / normalization
                value = (
                    component,
                    tuple(sorted(distribution.items())),
                )
            signatures[signature] = value
        unique = {
            value: index for index, value in enumerate(
                sorted(set(signatures.values()), key=repr)
            )
        }
        new_labels = {
            signature: unique[value] for signature, value in signatures.items()
        }
        iterations += 1
        same_partition = all(
            (labels[left] == labels[right])
            == (new_labels[left] == new_labels[right])
            for left, right in itertools.combinations(quotient["state_keys"], 2)
        )
        labels = new_labels
        if same_partition:
            break
        if iterations > 10:
            raise AssertionError("finite acyclic refinement did not stabilize")

    component_subblocks = defaultdict(set)
    for signature, label in labels.items():
        component_subblocks[component_of[signature]].add(label)
    nonterminal_labels = {
        labels[signature]
        for stage in range(4, harmonic.MAX_PARENT_STAGE + 1)
        for signature in graph["states_by_stage"][stage]
    }
    split_components = {
        component: subblocks for component, subblocks in component_subblocks.items()
        if len(subblocks) > 1
    }
    return {
        "mode": mode,
        "iterations_to_stability": iterations,
        "initial_access_core_blocks": len(quotient["components"]),
        "refined_blocks_all_states": len(set(labels.values())),
        "refined_blocks_on_49_nonterminal_states": len(nonterminal_labels),
        "access_components_split": len(split_components),
        "maximum_refined_subblocks_within_one_access_component": max(
            len(values) for values in component_subblocks.values()
        ),
        "nonterminal_state_count": sum(
            len(graph["states_by_stage"][stage])
            for stage in range(4, harmonic.MAX_PARENT_STAGE + 1)
        ),
    }


def main():
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    parent = next(
        row for row in source["stage4"]["cyclic_parent_rows"]
        if row["parent_mask"] == PARENT_MASK
    )
    old_edges = census.hasse_edges(PARENT_MASK, harmonic.OLD_COUNT)
    old_cycle = census.cycle_basis(old_edges, harmonic.OLD_COUNT)[0]
    graph = harmonic.build_marked_state_graph(parent, old_edges, old_cycle)
    quotient = quotient_gate.build_quotient(graph)
    profiles = partition_profiles(graph, quotient)

    baseline_rows = []
    for baseline in harmonic.baseline_specs():
        measures = transition_measures(graph, quotient, baseline)
        audits = [
            lumpability_audit(
                graph, quotient, measures, profile_name, profile
            )
            for profile_name, profile in profiles.items()
        ]
        refinements = [
            probabilistic_refinement(graph, quotient, baseline, mode)
            for mode in ("strong", "jump")
        ]
        baseline_rows.append({
            **sewing.serializable_baseline(baseline),
            "partition_audits": audits,
            "probabilistic_refinements": refinements,
        })

    def audit_for(row, partition):
        return next(
            item for item in row["partition_audits"]
            if item["partition"] == partition
        )

    core_strong = all(
        audit_for(row, "access_core_only")[
            "all_nontrivial_blocks_strongly_lumpable"
        ]
        for row in baseline_rows
    )
    core_jump = all(
        audit_for(row, "access_core_only")[
            "all_nontrivial_blocks_jump_lumpable"
        ]
        for row in baseline_rows
    )
    stage_jump = all(
        audit_for(row, "access_core_plus_raw_stage")[
            "all_nontrivial_blocks_jump_lumpable"
        ]
        for row in baseline_rows
    )
    shell_jump = all(
        audit_for(row, "access_core_plus_local_causal_shell")[
            "all_nontrivial_blocks_jump_lumpable"
        ]
        for row in baseline_rows
    )
    decision = {
        "access_core_is_strongly_lumpable_for_every_baseline": core_strong,
        "access_core_jump_chain_is_lumpable_for_every_baseline": core_jump,
        "raw_stage_repairs_jump_lumpability_for_every_baseline": stage_jump,
        "tested_local_causal_shell_repairs_jump_lumpability_for_every_baseline": shell_jump,
        "access_core_has_autonomous_markov_dynamics": core_strong,
        "access_core_has_autonomous_update_chain_with_environmental_clock": (
            core_jump and not core_strong
        ),
        "if_all_fail": (
            "the dependency-closed access core is a valid locality state but not a sufficient dynamical state; surrounding causal geometry remains an environment"
        ),
    }
    output = {
        "experiment": "strong and jump-chain lumpability of the unread access core",
        "nonterminal_marked_state_count": sum(
            len(graph["states_by_stage"][stage])
            for stage in range(4, harmonic.MAX_PARENT_STAGE + 1)
        ),
        "access_core_component_count_through_horizon": len(
            quotient["components"]
        ),
        "partition_definitions": {
            "access_core_only": "locality-derived dependency-closed core",
            "access_core_plus_raw_stage": "core plus total causet cardinality",
            "access_core_plus_unread_population": "core plus d-only and neither archive-future populations",
            "access_core_plus_local_causal_shell": "core plus small intrinsic order/link/interval shell tuple",
        },
        "baseline_rows": baseline_rows,
        "decision": decision,
        "scope": (
            "exact one-step scalar CSG laws on the 49 nonterminal canonical marked states through stage six; terminal states are targets only; refinement is finite-horizon and may over-resolve boundary distinctions"
        ),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "all aggregated transition measures and comparisons are exact rational values",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "probabilities are aggregated by the locality-derived access-core components",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "Markov autonomy is tested rather than imposed",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "stage-aware and stage-free partitions are reported separately on canonical marked causets",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "exact equality and total-variation witnesses replace fitted tolerances",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "nontrivial block and state-pair coverage prevents singleton partitions from counting as evidence",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "one unequal target-core measure rejects the corresponding lumpability claim",
            },
        },
    }
    path = HERE / "completion_location_access_core_lumpability_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    for row in baseline_rows:
        print(row["name"])
        for audit in row["partition_audits"]:
            print(" ", audit["partition"], "blocks/nontrivial/pairs",
                  audit["total_block_count_on_nonterminal_states"],
                  audit["nontrivial_block_count"],
                  audit["state_pair_comparisons"], "strong/jump",
                  audit["all_nontrivial_blocks_strongly_lumpable"],
                  audit["all_nontrivial_blocks_jump_lumpable"],
                  "pass blocks",
                  audit["strong_lumpable_nontrivial_blocks"],
                  audit["jump_lumpable_nontrivial_blocks"])
        print(" refinements", row["probabilistic_refinements"])
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
