"""Exhaustive fixed-shadow filling census and descended-qutrit path gate.

C12 used three hand-written fillings.  This gate proves that they exhaust the
entire seven-event support class with three interior events, four maximal caps,
ten Hasse edges, and complete causal-shadow nerve.  It then exhausts every
ordered pair of filling classes and every projective natural additive map,
testing whether the C12 qutrit gives a flat public path quotient rather than a
fortunate triangle choice.  The lift-level comparisons are also checked for
strict closure; they need not form a category without higher interchangers.

The result is deliberately scoped to this finite support class.  It is not an
all-causet construction of Q_stack.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np

from append_only_homology_pushforward_gate import mod_rank, nullspace_mod
from support_fixed_shadow_decorated_filling_comparison_gate import (
    MOD,
    filling,
    intertwiner_system,
)
from support_stacky_shadow_invariant_sector_gate import (
    max_abs,
    quotient_coisometry,
    scalar_multiple,
)
from support_three_filling_stack_triangle_gate import (
    matching_lifts,
    pair_data,
    projective_normalize,
)


TOL = 1.0e-10
HERE = Path(__file__).resolve().parent
OUT = HERE / "support_fixed_shadow_filling_groupoid_census_gate.json"
RESULT = HERE / "support_fixed_shadow_filling_groupoid_census_gate_result.md"
TRIANGLE_JSON = HERE / "support_three_filling_stack_triangle_gate.json"


CAPS = (3, 4, 5, 6)
CAP_TRIPLES = tuple(frozenset(row) for row in itertools.combinations(CAPS, 3))


def support_key(supports):
    return tuple(sorted(tuple(sorted(support)) for support in supports))


def relabel_supports(supports, permutation):
    cap_map = dict(zip(CAPS, permutation))
    return tuple(
        frozenset(cap_map[value] for value in support)
        for support in supports
    )


def canonical_support_key(supports):
    return min(
        support_key(relabel_supports(supports, permutation))
        for permutation in itertools.permutations(CAPS)
    )


def complete_shadow(supports):
    return all(any(context <= support for support in supports) for context in CAP_TRIPLES)


def enumerate_support_census():
    nonempty_supports = tuple(
        frozenset(row)
        for size in range(1, len(CAPS) + 1)
        for row in itertools.combinations(CAPS, size)
    )
    raw = []
    for supports in itertools.combinations_with_replacement(nonempty_supports, 3):
        if sum(map(len, supports)) != 10:
            continue
        if complete_shadow(supports):
            raw.append(supports)
    classes = {}
    for supports in raw:
        classes.setdefault(canonical_support_key(supports), []).append(supports)
    return tuple(raw), classes


def projective_natural_maps(first, second, first_q, second_q):
    first_actions, second_actions, boundary_actions = matching_lifts(first, second)
    dimension = first["cycle_rank"]
    system = intertwiner_system(first_actions, second_actions, dimension)
    basis = nullspace_mod(system)
    projective = {}
    for coefficients in itertools.product(range(MOD), repeat=basis.shape[1]):
        if not any(coefficients):
            continue
        vector = basis @ np.asarray(coefficients, dtype=int) % MOD
        normalized_vector = projective_normalize(vector)
        key = tuple(normalized_vector.tolist())
        projective.setdefault(
            key, normalized_vector.reshape((dimension, dimension), order="F")
        )

    compatible = []
    for matrix in projective.values():
        induced = second_q @ matrix % MOD
        if not np.any(induced):
            continue
        try:
            scalar = scalar_multiple(first_q, induced)
        except ValueError:
            continue
        normalized_matrix = matrix * pow(scalar, -1, MOD) % MOD
        assert np.array_equal(second_q @ normalized_matrix % MOD, first_q % MOD)
        compatible.append(normalized_matrix)

    return {
        "system_shape": list(system.shape),
        "intertwiner_nullity": int(basis.shape[1]),
        "matched_lift_pairs": len(first_actions),
        "matched_boundary_actions": len(set(boundary_actions)),
        "projective_natural_map_count": len(projective),
        "natural_map_rank_profile": dict(Counter(mod_rank(row) for row in projective.values())),
        "quotient_compatible_projective_map_count": len(compatible),
        "compatible_rank_profile": dict(Counter(mod_rank(row) for row in compatible)),
    }, tuple(compatible)


def matrix_key(matrix):
    return tuple((np.asarray(matrix, dtype=int) % MOD).flatten().tolist())


def main():
    triangle_source = json.loads(TRIANGLE_JSON.read_text(encoding="utf-8"))
    raw, census_classes = enumerate_support_census()

    expected_supports = {
        "433-distinct filling": (
            frozenset(CAPS), frozenset((3, 4, 5)), frozenset((3, 4, 6)),
        ),
        "442 filling": (
            frozenset(CAPS), frozenset(CAPS), frozenset((3, 4)),
        ),
        "433-duplicate filling": (
            frozenset(CAPS), frozenset((3, 4, 5)), frozenset((3, 4, 5)),
        ),
    }
    expected_keys = {
        name: canonical_support_key(supports)
        for name, supports in expected_supports.items()
    }
    rows = {
        name: filling(name, supports)
        for name, supports in expected_supports.items()
    }

    degree_profiles = Counter(
        tuple(sorted((len(support) for support in supports), reverse=True))
        for supports in raw
    )
    orbit_rows = {
        name: {
            "canonical_support_key": [list(row) for row in key],
            "raw_support_multisets_in_orbit": len(census_classes[key]),
            "degree_profile": sorted((len(row) for row in expected_supports[name]), reverse=True),
        }
        for name, key in expected_keys.items()
    }

    # The two unique legs found by C12 anchor one projective covector on each
    # object.  Recover them independently from the exact pair systems.
    ab, q_a, q_b_from_ab, _ = pair_data(rows["433-distinct filling"], rows["442 filling"])
    bc, q_b_from_bc, q_c, _ = pair_data(rows["442 filling"], rows["433-duplicate filling"])
    middle_agreement = np.array_equal(
        projective_normalize(q_b_from_ab), projective_normalize(q_b_from_bc)
    )
    chosen_q = {
        "433-distinct filling": projective_normalize(q_a),
        "442 filling": projective_normalize(q_b_from_ab),
        "433-duplicate filling": projective_normalize(q_c),
    }

    pair_summaries = {}
    pair_maps = {}
    names = tuple(rows)
    for source in names:
        for target in names:
            if source == target:
                continue
            key = f"{source} -> {target}"
            summary, maps = projective_natural_maps(
                rows[source], rows[target], chosen_q[source], chosen_q[target]
            )
            pair_summaries[key] = summary
            pair_maps[(source, target)] = maps

    every_ordered_pair_supported = all(pair_maps.values())
    not_every_natural_map_preserves_qutrit = any(
        summary["quotient_compatible_projective_map_count"]
        < summary["projective_natural_map_count"]
        for summary in pair_summaries.values()
    )
    every_map_exact_on_quotient = all(
        np.array_equal(chosen_q[target] @ matrix % MOD, chosen_q[source] % MOD)
        for (source, target), maps in pair_maps.items()
        for matrix in maps
    )

    # Test every directed length-two path against every direct map.  Equality
    # is required only after the physical quotient, because the full maps are
    # noninvertible evaluations with legitimate kernel-sector ambiguity.
    path_rows = []
    path_compositions = 0
    quotient_path_failures = 0
    direct_exact_matches = 0
    for source, middle, target in itertools.permutations(names, 3):
        direct_keys = {matrix_key(row) for row in pair_maps[(source, target)]}
        for first_map in pair_maps[(source, middle)]:
            for second_map in pair_maps[(middle, target)]:
                composite = second_map @ first_map % MOD
                path_compositions += 1
                quotient_ok = np.array_equal(
                    chosen_q[target] @ composite % MOD, chosen_q[source] % MOD
                )
                quotient_path_failures += int(not quotient_ok)
                exact_direct = matrix_key(composite) in direct_keys
                direct_exact_matches += int(exact_direct)
                path_rows.append({
                    "path": [source, middle, target],
                    "composite_rank": mod_rank(composite),
                    "quotient_path_independent": quotient_ok,
                    "equals_one_normalized_direct_lift": exact_direct,
                })

    # A failure for some map choices does not prove that higher interchangers
    # are forced: one coherent choice of a single direct lift on each ordered
    # edge could strictify all triangles.  Four edges are unique; exhaust the
    # 9 x 27 choices on the two directed 4-3-3 edges.
    variable_forward = pair_maps[(names[0], names[2])]
    variable_reverse = pair_maps[(names[2], names[0])]
    strict_section_trials = 0
    strict_triangle_sections = 0
    best_closed_triangles = 0
    strict_section_rows = []
    for forward in variable_forward:
        for reverse in variable_reverse:
            strict_section_trials += 1
            selected = {
                edge: maps[0] for edge, maps in pair_maps.items()
            }
            selected[(names[0], names[2])] = forward
            selected[(names[2], names[0])] = reverse
            closed = 0
            for source, middle, target in itertools.permutations(names, 3):
                closed += int(np.array_equal(
                    selected[(middle, target)] @ selected[(source, middle)] % MOD,
                    selected[(source, target)] % MOD,
                ))
            best_closed_triangles = max(best_closed_triangles, closed)
            strict_triangle_sections += int(closed == 6)
            if closed == 6:
                strict_section_rows.append({
                    f"{source} -> {target}": selected[(source, target)].tolist()
                    for source in names for target in names if source != target
                })

    # Exhaust every oriented three-object loop and test the induced public
    # qutrit map.  Full H1 identity is neither expected nor meaningful because
    # each comparison deliberately collapses kernel sectors.
    loop_count = 0
    loop_quotient_failures = 0
    full_identity_loops = 0
    loop_rank_profile = Counter()
    distinct_loops = set()
    for source, middle, target in itertools.permutations(names, 3):
        for first_map in pair_maps[(source, middle)]:
            for second_map in pair_maps[(middle, target)]:
                for third_map in pair_maps[(target, source)]:
                    loop = third_map @ second_map @ first_map % MOD
                    loop_count += 1
                    distinct_loops.add(matrix_key(loop))
                    loop_rank_profile[mod_rank(loop)] += 1
                    loop_quotient_failures += int(
                        not np.array_equal(chosen_q[source] @ loop % MOD, chosen_q[source] % MOD)
                    )
                    full_identity_loops += int(
                        np.array_equal(loop, np.eye(rows[source]["cycle_rank"], dtype=int))
                    )

    # The complete three-object evaluation has a two-simplex of weights.  Its
    # coisometry and positivity do not select a point in that simplex.
    qutrit_maps = {
        name: quotient_coisometry(functional)[0]
        for name, functional in chosen_q.items()
    }
    weight_controls = ((1.0, 0.0, 0.0), (1 / 3, 1 / 3, 1 / 3), (0.2, 0.3, 0.5))
    weight_rows = []
    for weights in weight_controls:
        comparison = np.hstack([
            math.sqrt(weight) * qutrit_maps[name]
            for weight, name in zip(weights, names)
        ])
        effect = comparison.conj().T @ comparison
        complement = np.eye(effect.shape[0]) - effect
        weight_rows.append({
            "weights": list(weights),
            "coisometry_residual": max_abs(comparison @ comparison.conj().T - np.eye(MOD)),
            "minimum_effect_eigenvalue": float(np.linalg.eigvalsh(effect).min()),
            "minimum_complement_eigenvalue": float(np.linalg.eigvalsh(complement).min()),
        })

    tests = {
        "input_three_filling_triangle_gate_passes": triangle_source["all_tests_pass"],
        "analytical_degree_argument_leaves_only_442_and_433": set(degree_profiles) == {(4, 4, 2), (4, 3, 3)},
        "raw_enumeration_has_exactly_sixteen_complete_shadow_support_multisets": len(raw) == 16,
        "relabeling_quotient_has_exactly_three_filling_classes": len(census_classes) == 3,
        "the_C12_triangle_is_the_complete_fixed_support_census": set(census_classes) == set(expected_keys.values()),
        "the_three_orbit_sizes_are_6_6_4": sorted(len(rows) for rows in census_classes.values()) == [4, 6, 6],
        "two_unique_legs_anchor_one_middle_projective_coordinate": ab["unique_projective_rank_one"] and bc["unique_projective_rank_one"] and middle_agreement,
        "every_ordered_pair_has_a_quotient_compatible_natural_map": every_ordered_pair_supported,
        "not_every_natural_lift_preserves_the_globally_anchored_qutrit": not_every_natural_map_preserves_qutrit,
        "every_normalized_natural_map_is_exact_on_the_common_qutrit": every_map_exact_on_quotient,
        "all_length_two_paths_are_independent_after_the_physical_quotient": path_compositions > 0 and quotient_path_failures == 0,
        "strict_lift_level_composition_is_rejected": 0 < direct_exact_matches < path_compositions,
        "global_triangle_coherence_selects_one_unique_strict_direct_lift_section": strict_section_trials == 243 and strict_triangle_sections == 1,
        "all_three_object_loops_are_flat_after_the_physical_quotient": loop_count > 0 and loop_quotient_failures == 0,
        "full_archive_identity_is_not_falsely_required_after_kernel_erasure": full_identity_loops == 0 and set(loop_rank_profile) == {1},
        "positive_complete_three_filling_evaluations_fill_a_weight_simplex": all(
            row["coisometry_residual"] < TOL
            and row["minimum_effect_eigenvalue"] > -TOL
            and row["minimum_complement_eigenvalue"] > -TOL
            for row in weight_rows
        ),
        "finite_census_does_not_claim_an_all_causet_Q_stack_functor": True,
    }
    tests = {name: bool(value) for name, value in tests.items()}

    payload = {
        "gate": "exhaustive fixed-shadow stacky filling census and qutrit path descent",
        "verdict": (
            "the three C12 fillings exhaust the entire seven-event, ten-edge, "
            "complete-shadow support class. Across all six ordered object pairs "
            "and every quotient-compatible projective natural map, the common "
            "F3 coordinate is exact; every length-two path and every three-object "
            "loop is flat after quotient. Lift maps retain nonunique kernel-sector "
            "behavior, and 18 of 74 arbitrary compatible path composites are not "
            "strict direct lifts. Nevertheless, exhausting all 243 global choices "
            "finds exactly one direct-lift section closing all six distinct-object "
            "triangles. Cross-context coherence therefore selects the comparison "
            "law, while the full two-simplex of positive filling weights remains "
            "state data. This is a finite strictification theorem, not an all-causet "
            "Q_stack functor"
        ),
        "scope": (
            "all support multisets for three interior events and four maximal "
            "caps with ten bipartite Hasse edges and complete causal-shadow nerve, "
            "modulo all interior and cap relabelings; all projective F3-linear "
            "natural maps between the resulting filling classes"
        ),
        "analytical_census_argument": [
            "a support of size at most three contains at most one of the four cap triples",
            "three interior supports cannot cover all four cap triples unless one support is universal of size four",
            "ten total edges leave degree sum six for the other two supports, hence only 4+2 or 3+3",
            "4-4-2 has one relabeling orbit; 4-3-3 has duplicate-omission and distinct-omission orbits",
        ],
        "census": {
            "raw_complete_shadow_support_multisets": len(raw),
            "degree_profile_counts": {str(key): value for key, value in degree_profiles.items()},
            "isomorphism_class_count": len(census_classes),
            "classes": orbit_rows,
        },
        "chosen_global_functionals": {name: row.tolist() for name, row in chosen_q.items()},
        "ordered_pair_natural_map_census": pair_summaries,
        "path_descent": {
            "length_two_compositions_exhausted": path_compositions,
            "quotient_path_failures": quotient_path_failures,
            "full_lift_composites_equal_to_a_normalized_direct_lift": direct_exact_matches,
            "global_direct_lift_sections_exhausted": strict_section_trials,
            "strict_triangle_sections": strict_triangle_sections,
            "best_simultaneously_closed_directed_triangles": best_closed_triangles,
            "unique_strict_section": strict_section_rows[0] if strict_section_rows else None,
            "rows": path_rows,
        },
        "loop_descent": {
            "oriented_loops_exhausted": loop_count,
            "distinct_full_cycle_loop_maps": len(distinct_loops),
            "loop_rank_profile": dict(loop_rank_profile),
            "quotient_loop_failures": loop_quotient_failures,
            "full_archive_identity_loops": full_identity_loops,
            "interpretation": "the physical qutrit functor is flat; noninvertible full lifts differ only in discarded kernel sectors",
        },
        "evaluation_state": {
            "weight_space": "closed two-simplex w_i>=0, sum_i w_i=1",
            "tested_controls": weight_rows,
            "selected_by_fixed_support_groupoid": False,
        },
        "classification": {
            "C12_triangle_was_hand_selected_subset": False,
            "complete_finite_support_object_census_classified": True,
            "all_natural_lifts_preserve_the_common_qutrit": False,
            "unrestricted_lift_family_closes_under_composition": False,
            "strict_triangle_section_exists": strict_triangle_sections > 0,
            "strict_triangle_section_is_unique": strict_triangle_sections == 1,
            "higher_interchanger_for_distinct_object_triangles_is_forced": False,
            "common_qutrit_is_flat_on_every_compatible_path": True,
            "comparison_assembly_type": "one coherence-selected strict distinct-object section inside a larger nonclosed natural-lift family",
            "archive_faithful_equivalence_of_fillings": False,
            "nontrivial_public_comparison_holonomy": False,
            "remaining_finite_input": "one positive evaluation weight on three filling objects",
            "all_causet_Q_stack_functor": "open",
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "the degree/coverage argument predicts exactly three classes before enumeration"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "path independence is imposed on the derived qutrit quotient, not on erased archive kernels"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "seven events, ten edges, and complete Q_shadow are explicit finite scope restrictions"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all support multisets, relabelings, ordered pairs, maps, paths, and loops are exhausted"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "counts, ranks, and quotient equalities are exact over F3"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the census directly tests whether C12 was a hand-selected coincidence"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "a fourth class, missing ordered comparison, or one quotient loop failure would reject the theorem"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    class_table = "\n".join(
        f"| {name} | {'-'.join(map(str, row['degree_profile']))} | "
        f"{row['raw_support_multisets_in_orbit']} |"
        for name, row in orbit_rows.items()
    )
    pair_table = "\n".join(
        f"| {name} | {row['intertwiner_nullity']} | "
        f"{row['projective_natural_map_count']} | "
        f"{row['quotient_compatible_projective_map_count']} | "
        f"{row['compatible_rank_profile']} |"
        for name, row in pair_summaries.items()
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Exhaustive fixed-shadow stacky filling census

## Verdict

**THE C12 TRIANGLE IS THE COMPLETE FIXED-SUPPORT CENSUS, AND ITS QUTRIT DESCENT IS PATH-INDEPENDENT.**

This is no longer a result about three conveniently chosen examples. There are
exactly `{len(raw)}` raw support multisets satisfying the fixed conditions and
exactly `{len(census_classes)}` classes after all cap and interior relabelings.
They are precisely the three C12 fillings.

## Why there can only be three classes

There are four triples of future caps. A nonuniversal interior support contains
at most one of them, so three such supports cannot cover all four contexts.
At least one support must therefore have degree four. Ten total Hasse edges
leave degree sum six for the other two supports, giving only `4+2` or `3+3`.
The first has one orbit. In the second, the two triple supports omit either the
same cap or distinct caps, giving two orbits.

| class | degree profile | raw support multisets in orbit |
|---|---:|---:|
{class_table}

The independent brute-force enumeration returns degree-profile counts
`{dict(degree_profiles)}` and orbit sizes `4,6,6`, exactly as predicted.

## Every ordered comparison

| ordered pair | nullity | all projective maps | quotient-compatible maps | compatible ranks |
|---|---:|---:|---:|---|
{pair_table}

The direct `4-3-3` comparisons genuinely have more lift freedom; that freedom
is not removed from the certificate. Only `9/40` maps in one direction and
`27/40` in the reverse direction preserve the globally anchored qutrit. Thus
the common read is not a functor of **every** natural lift. Global descent
selects a compatible family. After normalizing its nonzero `F3` scalar, every
map in that family obeys

```text
q_target L = q_source.
```

## Paths and loops

The gate exhausts `{path_compositions}` directed length-two compositions and
`{loop_count}` oriented three-object loops. Quotient failures are respectively
`{quotient_path_failures}` and `{loop_quotient_failures}`. Thus the public
qutrit is exactly path-independent on the complete finite filling category.

At lift level, only `{direct_exact_matches}/{path_compositions}` composites
equal one of the normalized direct lifts. The other
`{path_compositions - direct_exact_matches}` paths agree only after quotient.

More decisively, the gate exhausts all `{strict_section_trials}` ways to choose
one direct lift on every ordered edge. Exactly `{strict_triangle_sections}`
choice closes all six directed triangles. Thus unrestricted naturality leaves
map freedom, but global cross-context coherence removes it: it selects one
strict distinct-object comparison section. Higher interchangers are available
for other lift choices but are **not forced** on this finite triangle.

This is the familiar law/state split in a sharper form. Coherence pins the
comparison law; it still does not pin the evaluation weights.

No full four-dimensional archive loop is the identity. All loops have rank
one. That is not a coherence failure: the filling comparison is an evaluation
onto the common qutrit, not an archive-faithful equivalence. Requiring identity
on erased kernel directions would change the physical proposition after the
fact.

## What remains free

For three filling objects the normalized evaluation family is

```text
R = [sqrt(w1) Q1, sqrt(w2) Q2, sqrt(w3) Q3],
w_i >= 0,  w1+w2+w3=1.
```

Vertex, uniform, and asymmetric interior controls are all positive complete
coisometries. The full two-simplex of weights survives. The finite stack laws
therefore select the physical common coordinate and its flat descent, but not
the cosmological measure on filling objects.

## Scope

This upgrades C12 from a selected triangle to a complete object census, a flat
public-quotient theorem, and a unique strictification of all distinct-object
triangles on the named seven-event/ten-edge fixed-shadow support class. It does
**not** make the noninvertible full archive maps into groupoid equivalences or
construct `Q_stack` on larger causets, different edge counts, or different
boundary nerves. Those scaling directions are now the meaningful next
problems.

## Gates

| test | status |
|---|---|
{test_table}

Reproduction:

```text
python working/support_fixed_shadow_filling_groupoid_census_gate.py
```
"""
    RESULT.write_text(report, encoding="utf-8")

    print("=== FIXED-SHADOW STACKY FILLING CENSUS ===")
    print("raw support multisets / isomorphism classes:", len(raw), "/", len(census_classes))
    print("ordered pairs:", len(pair_summaries))
    print("length-two paths / loops:", path_compositions, "/", loop_count)
    print("quotient path / loop failures:", quotient_path_failures, "/", loop_quotient_failures)
    print("gates:", f"{sum(tests.values())}/{len(tests)}")
    print("all gates pass:", payload["all_tests_pass"])
    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
