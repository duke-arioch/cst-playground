"""Marked-causet harmonic-generator gate for persistent K2,2 feedback.

The previous three-birth census showed that kinematic sewing preserves the
completion-location response but proliferates independent causally ordered
context couplings.  This gate tests the first genuinely dynamical compression:
one automorphism-invariant scalar potential ``s`` on marked causets, with

    r(P -> Q) = s(Q) - s(P).

Conditional completeness is then exactly the harmonic (Doob) condition

    s(P) = sum_Q p(Q|P) s(Q),

and spacelike sewing telescopes automatically.  Read locality is imposed
separately by requiring zero potential difference on every transition whose
precursor cannot read the old H1 archive.

Two tests are kept distinct:

* an unrestricted finite-horizon potential, which asks whether the harmonic
  construction itself is compatible with the seed response and locality;
* three small, predeclared intrinsic feature bases, trained through five-event
  parents and tested without refitting on six-event parents.

All feasibility decisions use exact rational rows and ranks over two large
prime fields.  Natural labels are removed by a canonical marked signature
that transports the old H1 line and completion event.
"""

from __future__ import annotations

from fractions import Fraction
import itertools
import json
import math
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import completion_location_three_birth_functorial_gate as three_birth  # noqa: E402
import completion_location_two_birth_sewing_gate as sewing  # noqa: E402
import completion_location_sequential_proliferation_gate as sequential  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402
import stage4_to5_cycle_support_orbit_census as census  # noqa: E402


PARENT_MASK = 204
OLD_COUNT = 4
MAX_PARENT_STAGE = 6
MOD = 3


def relation(mask, vertex_count, source, target):
    return sequential.relation(mask, vertex_count, source, target)


def transformed_cycle_line(old_edges, old_cycle, permutation, n):
    matrix = [0] * (n * n)
    for (source, target), coefficient in zip(old_edges, old_cycle):
        position = permutation[source] * n + permutation[target]
        matrix[position] = int(coefficient) % MOD
    negative = tuple((-value) % MOD for value in matrix)
    return min(tuple(matrix), negative)


def archive_automorphisms(parent_mask, old_edges, old_cycle):
    """Old-event permutations preserving the causal order and H1 line."""
    result = []
    reference = [0] * 16
    for (source, target), coefficient in zip(old_edges, old_cycle):
        reference[source * 4 + target] = int(coefficient) % MOD
    reference_line = min(tuple(reference), tuple((-v) % MOD for v in reference))
    for permutation in itertools.permutations(range(4)):
        if any(
            relation(parent_mask, 4, source, target)
            != relation(
                parent_mask, 4, permutation[source], permutation[target]
            )
            for source in range(4) for target in range(4)
        ):
            continue
        if transformed_cycle_line(
            old_edges, old_cycle, permutation, 4
        ) != reference_line:
            continue
        result.append(tuple(permutation))
    return tuple(result)


def marked_signature(mask, vertex_count, completion, old_edges, old_cycle,
                     old_automorphisms):
    """Canonical state under old-archive automorphisms and newborn relabeling."""
    new_vertices = tuple(range(OLD_COUNT, vertex_count))
    best = None
    for old_permutation in old_automorphisms:
        for new_order in itertools.permutations(new_vertices):
            permutation = old_permutation + new_order
            transformed_relation = [0] * (vertex_count * vertex_count)
            for source in range(vertex_count):
                for target in range(vertex_count):
                    if relation(mask, vertex_count, source, target):
                        position = (
                            permutation[source] * vertex_count
                            + permutation[target]
                        )
                        transformed_relation[position] = 1
            value = (
                tuple(transformed_relation),
                transformed_cycle_line(
                    old_edges, old_cycle, permutation, vertex_count
                ),
                permutation[completion],
            )
            if best is None or value < best:
                best = value
    return best


def baseline_specs():
    return three_birth.extended_baselines()


def probabilities(mask, vertex_count, baseline):
    if baseline["kind"] == "uniform":
        return sewing.uniform_probabilities(mask, vertex_count)
    return sewing.csg_probabilities(
        mask, vertex_count, baseline["couplings"]
    )


def interval_abundance(mask, vertex_count, interior_size):
    count = 0
    for source in range(vertex_count):
        for target in range(vertex_count):
            if not relation(mask, vertex_count, source, target):
                continue
            interior = sum(
                relation(mask, vertex_count, source, middle)
                and relation(mask, vertex_count, middle, target)
                for middle in range(vertex_count)
            )
            count += int(interior == interior_size)
    return count


def state_features(mask, vertex_count, completion, other_completion):
    new_vertices = tuple(range(OLD_COUNT, vertex_count))
    categories = {"c_only": 0, "d_only": 0, "both": 0, "neither": 0}
    for vertex in new_vertices:
        above_c = relation(mask, vertex_count, completion, vertex)
        above_d = relation(mask, vertex_count, other_completion, vertex)
        if above_c and above_d:
            categories["both"] += 1
        elif above_c:
            categories["c_only"] += 1
        elif above_d:
            categories["d_only"] += 1
        else:
            categories["neither"] += 1

    hasse = census.hasse_edges(mask, vertex_count)
    maxima = census.maximal_vertices(mask, vertex_count)
    minima = tuple(
        vertex for vertex in range(vertex_count)
        if not any(
            relation(mask, vertex_count, source, vertex)
            for source in range(vertex_count)
        )
    )
    new_relations = sum(
        relation(mask, vertex_count, source, target)
        for source in new_vertices for target in new_vertices
    )
    new_links = sum(
        source >= OLD_COUNT and target >= OLD_COUNT
        for source, target in hasse
    )
    mixed_links = sum(
        source < OLD_COUNT and target >= OLD_COUNT
        for source, target in hasse
    )
    total_relations = sum(
        relation(mask, vertex_count, source, target)
        for source in range(vertex_count) for target in range(vertex_count)
    )
    values = {
        "constant": 1,
        "stage": vertex_count - OLD_COUNT,
        **categories,
        "new_relations": new_relations,
        "new_links": new_links,
        "mixed_links": mixed_links,
        "new_maxima": sum(vertex >= OLD_COUNT for vertex in maxima),
        "total_relations": total_relations,
        "total_links": len(hasse),
        "total_maxima": len(maxima),
        "total_minima": len(minima),
        "interval_1": interval_abundance(mask, vertex_count, 1),
        "interval_2": interval_abundance(mask, vertex_count, 2),
    }
    # A deliberately limited compensator family.  These are polynomial in
    # intrinsic archive-sector populations, not one parameter per causet.
    population_names = ("stage", "c_only", "d_only", "both", "neither")
    for left_index, left in enumerate(population_names):
        for right in population_names[left_index:]:
            values[f"{left}_x_{right}"] = values[left] * values[right]
    return {name: Fraction(value) for name, value in values.items()}


FEATURE_BASES = {
    "archive_linear": (
        "constant", "stage", "c_only", "d_only", "both", "neither",
    ),
    "causal_local_linear": (
        "constant", "stage", "c_only", "d_only", "both", "neither",
        "new_relations", "new_links", "mixed_links", "new_maxima",
        "total_relations", "total_links", "total_maxima", "total_minima",
        "interval_1", "interval_2",
    ),
    "archive_quadratic_compensators": (
        "constant", "stage", "c_only", "d_only", "both", "neither",
        "new_relations", "new_links", "mixed_links", "new_maxima",
        "total_relations", "total_links", "total_maxima", "total_minima",
        "interval_1", "interval_2",
        *tuple(
            f"{left}_x_{right}"
            for left_index, left in enumerate(
                ("stage", "c_only", "d_only", "both", "neither")
            )
            for right in (
                "stage", "c_only", "d_only", "both", "neither"
            )[left_index:]
        ),
    ),
}


def build_marked_state_graph(parent, old_edges, old_cycle):
    old_automorphisms = archive_automorphisms(
        PARENT_MASK, old_edges, old_cycle
    )
    completions = tuple(parent["cycle_completers"])
    representatives = {}
    feature_by_signature = {}
    states_by_stage = {stage: set() for stage in range(4, MAX_PARENT_STAGE + 2)}
    root_signatures = set()

    def register(signature, mask, vertex_count, completion):
        other = next(item for item in completions if item != completion)
        value = state_features(mask, vertex_count, completion, other)
        if (signature in feature_by_signature
                and feature_by_signature[signature] != value):
            raise AssertionError(
                "canonical marked quotient merged feature-distinct states"
            )
        feature_by_signature.setdefault(signature, value)
        representatives.setdefault(
            signature, (mask, vertex_count, completion)
        )

    for completion in completions:
        signature = marked_signature(
            PARENT_MASK, 4, completion, old_edges, old_cycle,
            old_automorphisms,
        )
        register(signature, PARENT_MASK, 4, completion)
        states_by_stage[4].add(signature)
        root_signatures.add(signature)

    transitions = {}
    for stage in range(4, MAX_PARENT_STAGE + 1):
        for signature in tuple(states_by_stage[stage]):
            mask, vertex_count, completion = representatives[signature]
            rows = []
            for support, _maxima in sewing.transition_ideals(mask, vertex_count):
                child_mask = growth.child_mask(mask, vertex_count, support)
                child_signature = marked_signature(
                    child_mask, vertex_count + 1, completion,
                    old_edges, old_cycle, old_automorphisms,
                )
                register(
                    child_signature, child_mask, vertex_count + 1,
                    completion,
                )
                states_by_stage[vertex_count + 1].add(child_signature)
                final_edges, embedded_cycle = three_birth.embedded_old_cycle(
                    PARENT_MASK, mask, vertex_count
                )
                readable = three_birth.old_cycle_readable(
                    mask, vertex_count, support, final_edges,
                    embedded_cycle, completion,
                )
                rows.append({
                    "support": support,
                    "child": child_signature,
                    "readable": bool(readable),
                })
            transitions[signature] = tuple(rows)

    return {
        "old_automorphism_count": len(old_automorphisms),
        "representatives": representatives,
        "states_by_stage": states_by_stage,
        "transitions": transitions,
        "features": feature_by_signature,
        # One representative per canonical marked root.  Iterating both raw
        # completion labels here would pair the c=3 seed coefficients with
        # the c=2 representative transitions after quotienting.
        "root_raw": tuple(
            (representatives[signature][2], signature)
            for signature in sorted(root_signatures, key=repr)
        ),
    }


def potential_rows(graph, baseline, first_g):
    state_keys = tuple(sorted(
        graph["representatives"], key=lambda value: repr(value)
    ))
    state_index = {key: index for index, key in enumerate(state_keys)}
    rows = []

    # The fixed nonzero seed direction, written as a relative response g/p.
    for completion, root in graph["root_raw"]:
        mask, vertex_count, _ = graph["representatives"][root]
        p = probabilities(mask, vertex_count, baseline)
        for transition in graph["transitions"][root]:
            support = transition["support"]
            coefficients = {
                state_index[transition["child"]]: Fraction(1),
                state_index[root]: Fraction(-1),
            }
            rhs = first_g[(PARENT_MASK, completion, support)] / p[support]
            rows.append((coefficients, rhs, "seed_stage_4"))

    for stage in range(4, MAX_PARENT_STAGE + 1):
        for parent_signature in graph["states_by_stage"][stage]:
            mask, vertex_count, _completion = graph["representatives"][
                parent_signature
            ]
            p = probabilities(mask, vertex_count, baseline)
            harmonic = {state_index[parent_signature]: Fraction(1)}
            for transition in graph["transitions"][parent_signature]:
                child_column = state_index[transition["child"]]
                harmonic[child_column] = harmonic.get(
                    child_column, Fraction(0)
                ) - p[transition["support"]]
                if not transition["readable"]:
                    rows.append(({
                        child_column: Fraction(1),
                        state_index[parent_signature]: Fraction(-1),
                    }, Fraction(0), f"unread_locality_stage_{stage}"))
            rows.append((
                harmonic, Fraction(0), f"harmonicity_stage_{stage}"
            ))
    return state_keys, state_index, rows


def substitute_features(rows, state_keys, features, feature_names):
    result = []
    for coefficients, rhs, kind in rows:
        feature_coefficients = {}
        for feature_column, name in enumerate(feature_names):
            value = sum(
                coefficient * features[state_keys[state_column]][name]
                for state_column, coefficient in coefficients.items()
            )
            if value:
                feature_coefficients[feature_column] = value
        result.append((feature_coefficients, rhs, kind))
    return result


def stage_limited(rows, maximum_parent_stage):
    result = []
    for row in rows:
        kind = row[2]
        if kind == "seed_stage_4":
            result.append(row)
            continue
        stage = int(kind.rsplit("_", 1)[1])
        if stage <= maximum_parent_stage:
            result.append(row)
    return result


def constraint_ablation(rows, maximum_parent_stage, include_harmonicity,
                        include_locality):
    limited = stage_limited(rows, maximum_parent_stage)
    return [
        row for row in limited
        if row[2].startswith("seed_")
        or (include_harmonicity and row[2].startswith("harmonicity_"))
        or (include_locality and row[2].startswith("unread_locality_"))
    ]


def feasibility(rows, variable_count):
    rank, augmented = sewing.exact_ranks(rows, variable_count)
    return {
        "equation_count": len(rows),
        "coefficient_rank": rank,
        "augmented_rank": augmented,
        "consistent": rank == augmented,
        "affine_dimension": variable_count - rank if rank == augmented else None,
    }


def row_kind_counts(rows):
    return {
        kind: sum(row_kind == kind for _coefficients, _rhs, row_kind in rows)
        for kind in sorted({row[2] for row in rows})
    }


def main():
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    parent = next(
        row for row in source["stage4"]["cyclic_parent_rows"]
        if row["parent_mask"] == PARENT_MASK
    )
    old_edges = census.hasse_edges(PARENT_MASK, OLD_COUNT)
    old_cycle = census.cycle_basis(old_edges, OLD_COUNT)[0]
    graph = build_marked_state_graph(parent, old_edges, old_cycle)
    first_g = sewing.first_coefficients(
        source["stage4"]["cyclic_parent_rows"]
    )

    baseline_rows = []
    for baseline in baseline_specs():
        state_keys, _state_index, raw_rows = potential_rows(
            graph, baseline, first_g
        )
        unrestricted = feasibility(raw_rows, len(state_keys))
        unrestricted_training_ablations = {
            "seed_plus_harmonicity": feasibility(
                constraint_ablation(raw_rows, 5, True, False),
                len(state_keys),
            ),
            "seed_plus_read_locality": feasibility(
                constraint_ablation(raw_rows, 5, False, True),
                len(state_keys),
            ),
            "seed_plus_both": feasibility(
                constraint_ablation(raw_rows, 5, True, True),
                len(state_keys),
            ),
        }
        feature_results = []
        for basis_name, feature_names in FEATURE_BASES.items():
            feature_rows = substitute_features(
                raw_rows, state_keys, graph["features"], feature_names
            )
            seed = feasibility(
                stage_limited(feature_rows, 4), len(feature_names)
            )
            training = feasibility(
                stage_limited(feature_rows, 5), len(feature_names)
            )
            held_out = feasibility(feature_rows, len(feature_names))
            ablations = {
                "seed_plus_harmonicity": feasibility(
                    constraint_ablation(feature_rows, 5, True, False),
                    len(feature_names),
                ),
                "seed_plus_read_locality": feasibility(
                    constraint_ablation(feature_rows, 5, False, True),
                    len(feature_names),
                ),
                "seed_plus_both": training,
            }
            feature_results.append({
                "basis": basis_name,
                "feature_count": len(feature_names),
                "features": feature_names,
                "seed_and_root_consistency": seed,
                "training_through_five_event_parents": training,
                "training_ablation": ablations,
                "held_out_six_event_parent_test": held_out,
                "passes_training": training["consistent"],
                "passes_held_out_without_refitting": held_out["consistent"],
            })
        baseline_rows.append({
            **sewing.serializable_baseline(baseline),
            "unrestricted_finite_horizon_potential": unrestricted,
            "unrestricted_training_ablation": unrestricted_training_ablations,
            "feature_basis_results": feature_results,
        })

    every_unrestricted = all(
        row["unrestricted_finite_horizon_potential"]["consistent"]
        for row in baseline_rows
    )
    passing_bases = tuple(
        basis_name for basis_name in FEATURE_BASES
        if all(
            next(
                result for result in row["feature_basis_results"]
                if result["basis"] == basis_name
            )["passes_held_out_without_refitting"]
            for row in baseline_rows
        )
    )
    decision = {
        "harmonic_read_local_generator_exists_unrestricted_to_tested_horizon_for_every_baseline": every_unrestricted,
        "predeclared_local_feature_bases_passing_every_held_out_test": passing_bases,
        "small_local_valuation_selects_the_feedback": bool(passing_bases),
        "finite_horizon_boundary_potential_remains_possible": every_unrestricted,
        "if_unrestricted_passes_but_local_bases_fail": (
            "the response can be a Doob/boundary-state transform but is not generated by the tested small intrinsic local valuations"
        ),
        "feedback_magnitude_selected": False,
        "feedback_sign_selected": False,
    }
    output = {
        "experiment": "marked K2,2 harmonic-generator and local-valuation gate",
        "generator": "r(P->Q)=s(Q)-s(P)",
        "normalization_condition": "s(P)=sum_Q p(Q|P)s(Q)",
        "state_counts": {
            str(stage): len(graph["states_by_stage"][stage])
            for stage in sorted(graph["states_by_stage"])
        },
        "old_archive_automorphism_count": graph["old_automorphism_count"],
        "maximum_parent_stage_tested": MAX_PARENT_STAGE,
        "row_kind_counts_for_last_baseline": row_kind_counts(raw_rows),
        "baseline_rows": baseline_rows,
        "decision": decision,
        "scope": (
            "exact linear response about six positive scalar baselines; old H1 line and completion event retained; local bases fixed before looking at results; stage-six parent equations are held out from the stage-five fit"
        ),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "harmonicity, locality, and the seed response are exact finite linear identities",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "the potential is evaluated on canonically marked causets carrying the old H1 line and completion event",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN_WITH_EXPLICIT_DYNAMICAL_HYPOTHESIS",
                "note": "existence of one stage-independent potential is tested as a new law, not claimed as a consequence of CST",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "old-archive automorphisms and all newborn natural-label permutations are quotiented",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "only exact existence is tested; the overall response scale remains free",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "unrestricted boundary potentials are separated from genuinely local low-dimensional valuations",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "a coefficient/augmented rank gap rejects a basis; held-out stage-six equations are not used for fitting",
            },
        },
    }
    path = HERE / "completion_location_harmonic_generator_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("marked state counts", output["state_counts"])
    print("row kinds", output["row_kind_counts_for_last_baseline"])
    for row in baseline_rows:
        print(row["name"], "unrestricted", row[
            "unrestricted_finite_horizon_potential"
        ])
        print(" unrestricted training ablation", {
            key: value["consistent"]
            for key, value in row["unrestricted_training_ablation"].items()
        })
        for result in row["feature_basis_results"]:
            print(" ", result["basis"], "seed/train/held",
                  result["seed_and_root_consistency"]["consistent"],
                  result["passes_training"],
                  result["passes_held_out_without_refitting"],
                  "ranks",
                  result["training_through_five_event_parents"][
                      "coefficient_rank"
                  ],
                  result["training_through_five_event_parents"][
                      "augmented_rank"
                  ],
                  result["held_out_six_event_parent_test"][
                      "coefficient_rank"
                  ],
                  result["held_out_six_event_parent_test"][
                      "augmented_rank"
                  ], "ablation", {
                      key: value["consistent"]
                      for key, value in result["training_ablation"].items()
                  })
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
