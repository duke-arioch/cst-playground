"""Find the minimal sufficient logical access-port vocabulary.

The preceding morphism-factorization gate found that the relative response

    F_e = p_e [I + epsilon u_{mu(e)} A]

factors through a 28-class logical access-port signature.  This script treats
the eight blocks in that signature as an explicit finite vocabulary, searches
all subsets in increasing cardinality, and accepts a subset only when the
resulting exact affine system is consistent for all six scalar baselines.
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
import itertools
import json
from pathlib import Path

import completion_location_access_morphism_factorization_gate as factor
import completion_location_harmonic_generator_gate as harmonic
import completion_location_two_birth_sewing_gate as sewing
import completion_location_unread_quotient_gate as quotient_gate
import stage4_to5_cycle_support_orbit_census as census


HERE = Path(__file__).resolve().parent
PARENT_MASK = factor.PARENT_MASK
SCREEN_PRIME = sewing.PRIMES[0]

# Top-level blocks are direct precursor reads.  Profile blocks are projections
# of every compatible access-core embedding profile.  The projection remains
# a sorted set of tuples, so correlations are retained if a future census has
# more than one compatible embedding profile.
BLOCKS = (
    ("completion_in_precursor", "top", "includes_completion"),
    ("other_completion_in_precursor", "top", "includes_other_completion"),
    ("core_size_increase", "profile", 2),
    ("retained_dependency_count", "profile", 3),
    ("source_core_precursor_intersection_size", "profile", 4),
    ("retained_dependencies_in_precursor_count", "profile", 5),
    ("source_core_precursor_archive_categories", "profile", 6),
    ("retained_dependency_archive_categories", "profile", 7),
)
BLOCK_NAMES = tuple(row[0] for row in BLOCKS)
BLOCK_BY_NAME = {row[0]: row for row in BLOCKS}


def load_problem():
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
    records = factor.classify_readable_transitions(
        graph, quotient, parent, old_edges, old_cycle
    )
    first_g = sewing.first_coefficients(
        source["stage4"]["cyclic_parent_rows"]
    )
    return source, graph, quotient, records, first_g


def signature_key(record, selected_blocks):
    top_blocks = [
        BLOCK_BY_NAME[name] for name in selected_blocks
        if BLOCK_BY_NAME[name][1] == "top"
    ]
    profile_blocks = [
        BLOCK_BY_NAME[name] for name in selected_blocks
        if BLOCK_BY_NAME[name][1] == "profile"
    ]
    top_values = tuple(record[field] for _name, _kind, field in top_blocks)
    profile_values = tuple(sorted({
        tuple(row[index] for _name, _kind, index in profile_blocks)
        for row in record["embedding_profile_set"]
    }))
    return top_values, profile_values


def partition(records, selected_blocks):
    keys = tuple(signature_key(record, selected_blocks) for record in records)
    # Number classes by first occurrence.  Unlike sorting the key values, this
    # makes the index tuple canonical under any bijective recoding of a feature
    # (for example delta_core_size = retained_count + 1 in this census).
    key_index = {}
    for key in keys:
        if key not in key_index:
            key_index[key] = len(key_index)
    unique = tuple(key_index)
    indices = tuple(key_index[key] for key in keys)
    return unique, indices


def fingerprint(indices):
    return sha256(repr(indices).encode("utf-8")).hexdigest()[:16]


def rows_for_partition(graph, quotient, records, indices, class_count,
                       baseline, first_g):
    return factor.factorization_rows(
        graph, quotient, records, indices, class_count, baseline, first_g,
        "relative_operator",
    )


def modular_screen(graph, quotient, records, indices, class_count, baseline,
                   first_g):
    rows, total_columns = rows_for_partition(
        graph, quotient, records, indices, class_count, baseline, first_g
    )
    rank = sewing.modular_rank(
        rows, total_columns, SCREEN_PRIME, augmented=False
    )
    augmented = sewing.modular_rank(
        rows, total_columns, SCREEN_PRIME, augmented=True
    )
    return {
        "coefficient_rank_mod_screen_prime": rank,
        "augmented_rank_mod_screen_prime": augmented,
        "consistent_mod_screen_prime": rank == augmented,
    }


def exact_audit(graph, quotient, records, indices, class_count, baseline,
                first_g):
    rows, total_columns = rows_for_partition(
        graph, quotient, records, indices, class_count, baseline, first_g
    )
    rank, augmented = sewing.exact_ranks(rows, total_columns)
    consistent = rank == augmented
    potential_rank = (
        factor.restricted_potential_rank(rows, class_count, total_columns)
        if consistent else None
    )
    dimension = (
        class_count - rank + potential_rank if consistent else None
    )
    return {
        **sewing.serializable_baseline(baseline),
        "equation_count": len(rows),
        "total_variable_count": total_columns,
        "coefficient_rank": rank,
        "augmented_rank": augmented,
        "factorization_consistent": consistent,
        "universal_morphism_coefficient_affine_dimension": dimension,
    }


def exact_all_baselines(graph, quotient, records, indices, class_count,
                        baselines, first_g):
    audits = tuple(
        exact_audit(
            graph, quotient, records, indices, class_count, baseline, first_g
        )
        for baseline in baselines
    )
    return {
        "consistent_for_every_baseline": all(
            row["factorization_consistent"] for row in audits
        ),
        "projected_u_dimensions": tuple(
            row["universal_morphism_coefficient_affine_dimension"]
            for row in audits
        ),
        "baseline_audits": audits,
    }


def candidate_summary(blocks, indices, exact):
    multiplicities = Counter(indices)
    return {
        "blocks": blocks,
        "partition_fingerprint": fingerprint(indices),
        "morphism_class_count": len(multiplicities),
        "class_multiplicity_histogram": {
            str(size): count for size, count in sorted(Counter(
                multiplicities.values()
            ).items())
        },
        **exact,
    }


def main():
    _source, graph, quotient, records, first_g = load_problem()
    baselines = harmonic.baseline_specs()
    generic = next(
        baseline for baseline in baselines
        if baseline["name"] == "generic_positive_1_2_3_5_7_11_13"
    )

    # Cache by the induced occurrence partition, not by the syntactic subset.
    # This prevents algebraically redundant feature sets from being re-ranked.
    screen_cache = {}
    exact_cache = {}
    search_levels = []
    minimal_candidates = []

    for block_count in range(len(BLOCK_NAMES) + 1):
        level_rows = []
        unique_partitions = set()
        generic_passes = 0
        universal_passes = 0
        for selected in itertools.combinations(BLOCK_NAMES, block_count):
            _unique, indices = partition(records, selected)
            unique_partitions.add(indices)
            class_count = len(set(indices))
            if indices not in screen_cache:
                screen_cache[indices] = modular_screen(
                    graph, quotient, records, indices, class_count, generic,
                    first_g,
                )
            screen = screen_cache[indices]
            row = {
                "blocks": selected,
                "partition_fingerprint": fingerprint(indices),
                "morphism_class_count": class_count,
                **screen,
            }
            if screen["consistent_mod_screen_prime"]:
                generic_passes += 1
                if indices not in exact_cache:
                    exact_cache[indices] = exact_all_baselines(
                        graph, quotient, records, indices, class_count,
                        baselines, first_g,
                    )
                exact = exact_cache[indices]
                row["exact_consistent_for_every_baseline"] = exact[
                    "consistent_for_every_baseline"
                ]
                row["projected_u_dimensions"] = exact[
                    "projected_u_dimensions"
                ]
                if exact["consistent_for_every_baseline"]:
                    universal_passes += 1
                    minimal_candidates.append(
                        candidate_summary(selected, indices, exact)
                    )
            level_rows.append(row)

        search_levels.append({
            "block_count": block_count,
            "syntactic_subsets_tested": len(level_rows),
            "distinct_induced_partitions": len(unique_partitions),
            "generic_modular_pass_count": generic_passes,
            "all_baseline_exact_pass_count": universal_passes,
            "subsets": level_rows,
        })
        print(
            "level", block_count,
            "subsets", len(level_rows),
            "partitions", len(unique_partitions),
            "generic passes", generic_passes,
            "universal passes", universal_passes,
            flush=True,
        )
        if universal_passes:
            break

    if not minimal_candidates:
        raise AssertionError("the declared full signature ceased to factorize")

    minimum_block_count = len(minimal_candidates[0]["blocks"])
    minimal_candidates = [
        row for row in minimal_candidates
        if len(row["blocks"]) == minimum_block_count
    ]
    preferred = min(
        minimal_candidates,
        key=lambda row: (
            row["morphism_class_count"],
            max(row["projected_u_dimensions"]),
            row["blocks"],
        ),
    )

    # Independent controls: reproduce the previous 28-class result and audit
    # every single-block deletion, even if the minimum was found much earlier.
    _full_unique, full_indices = partition(records, BLOCK_NAMES)
    full_exact = exact_all_baselines(
        graph, quotient, records, full_indices, len(set(full_indices)),
        baselines, first_g,
    )
    prior = json.loads((
        HERE / "completion_location_access_morphism_factorization_gate.json"
    ).read_text(encoding="utf-8"))
    prior_logical = next(
        row for row in prior["scheme_summary"]
        if row["convention"] == "relative_operator"
        and row["scheme"] == "logical_access_port"
    )
    full_control = {
        **candidate_summary(BLOCK_NAMES, full_indices, full_exact),
        "prior_morphism_class_count": prior_logical["morphism_class_count"],
        "prior_projected_u_dimensions": tuple(
            prior_logical["projected_u_dimensions"]
        ),
    }
    full_control["reproduces_prior_result"] = (
        full_control["morphism_class_count"]
        == full_control["prior_morphism_class_count"]
        and full_control["projected_u_dimensions"]
        == full_control["prior_projected_u_dimensions"]
        and full_control["consistent_for_every_baseline"]
    )
    if not full_control["reproduces_prior_result"]:
        raise AssertionError("full logical-port control did not reproduce")

    leave_one_out = []
    for omitted in BLOCK_NAMES:
        selected = tuple(name for name in BLOCK_NAMES if name != omitted)
        _unique, indices = partition(records, selected)
        class_count = len(set(indices))
        exact = exact_cache.get(indices)
        if exact is None:
            exact = exact_all_baselines(
                graph, quotient, records, indices, class_count, baselines,
                first_g,
            )
            exact_cache[indices] = exact
        leave_one_out.append({
            "omitted_block": omitted,
            **candidate_summary(selected, indices, exact),
        })

    candidate_block_sets = [set(row["blocks"]) for row in minimal_candidates]
    smallest_class_count = min(
        row["morphism_class_count"] for row in minimal_candidates
    )
    maximally_compressed = [
        row for row in minimal_candidates
        if row["morphism_class_count"] == smallest_class_count
    ]
    maximally_compressed_block_sets = [
        set(row["blocks"]) for row in maximally_compressed
    ]
    essential = tuple(
        name for name in BLOCK_NAMES
        if all(name in blocks for blocks in candidate_block_sets)
    )
    used_by_any = tuple(
        name for name in BLOCK_NAMES
        if any(name in blocks for blocks in candidate_block_sets)
    )
    decision = {
        "full_signature_control_passes": True,
        "minimal_within_declared_eight_block_vocabulary": True,
        "minimum_block_count": minimum_block_count,
        "minimal_universal_subset_count": len(minimal_candidates),
        "distinct_minimal_universal_partitions": len({
            row["partition_fingerprint"] for row in minimal_candidates
        }),
        "essential_blocks_across_all_minimal_subsets": essential,
        "blocks_used_by_at_least_one_minimal_subset": used_by_any,
        "maximally_compressed_minimal_subset_count": len(
            maximally_compressed
        ),
        "maximally_compressed_morphism_class_count": smallest_class_count,
        "essential_blocks_across_maximally_compressed_subsets": tuple(
            name for name in BLOCK_NAMES
            if all(
                name in blocks for blocks in maximally_compressed_block_sets
            )
        ),
        "preferred_minimal_interface": {
            "blocks": preferred["blocks"],
            "morphism_class_count": preferred["morphism_class_count"],
            "projected_u_dimensions": preferred["projected_u_dimensions"],
        },
        "unique_extension_selected": all(
            dimension == 0 for dimension in preferred[
                "projected_u_dimensions"
            ]
        ),
        "interpretive_limit": (
            "minimality is proved only for subsets of the declared logical-port blocks and through the finite stage-six marked-state census"
        ),
    }
    output = {
        "experiment": "exact ablation of the relative logical access-port signature",
        "declared_feature_blocks": tuple({
            "name": name,
            "kind": kind,
            "source": source,
        } for name, kind, source in BLOCKS),
        "readable_transition_occurrence_count": len(records),
        "scalar_baselines": tuple(
            sewing.serializable_baseline(baseline) for baseline in baselines
        ),
        "generic_screen_baseline": generic["name"],
        "generic_screen_prime": SCREEN_PRIME,
        "search_levels": search_levels,
        "minimal_universal_candidates": minimal_candidates,
        "preferred_minimal_candidate": preferred,
        "finite_census_feature_identities": {
            "completion_in_precursor_is_constant_true": all(
                record["includes_completion"] for record in records
            ),
            "one_embedding_profile_per_occurrence": all(
                len(record["embedding_profile_set"]) == 1
                for record in records
            ),
            "core_size_increase_equals_one_plus_retained_dependency_count": all(
                record["embedding_profile_set"][0][2]
                == 1 + record["embedding_profile_set"][0][3]
                for record in records
            ),
            "all_retained_dependencies_lie_in_precursor": all(
                record["embedding_profile_set"][0][3]
                == record["embedding_profile_set"][0][5]
                for record in records
            ),
        },
        "leave_one_block_out_audits": leave_one_out,
        "full_signature_control": full_control,
        "decision": decision,
        "scope": (
            "all subsets of eight canonical logical access-port feature blocks; exact two-prime rank verification for every generic-screen survivor on all six scalar baselines; readable marked transitions through stage six"
        ),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "exact coefficient and augmented ranks decide every accepted candidate",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "blocks are projections of canonical precursor reads and invariant compatible-embedding profile sets",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN_WITH_SCOPE",
                "note": "minimality is restricted to the declared eight-block vocabulary and finite census",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "natural labels are already quotiented and embeddings are unique in this census",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "class counts and affine dimensions are reported exactly",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "identical occurrence partitions are cached and the full signature is an independent positive control",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "failure on any baseline rejects a subset",
            },
        },
    }
    path = HERE / "completion_location_logical_port_ablation_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(json.dumps(decision, indent=2), flush=True)
    print("saved", path, flush=True)


if __name__ == "__main__":
    main()
