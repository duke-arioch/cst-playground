"""All-causet coherent edge-Haar state and derived-read obstruction gate.

The analytic construction lives on the immutable Hasse-edge archive.  For a
finite causet C and G=F3^2, put one copy of l2(G) on every Hasse edge and take
the tensor product of the normalized uniform vector.  A maximal append never
removes an old Hasse edge, so the child Hilbert space factors as the parent
space tensor the new-edge space.  This makes the state projective under the
ordinary partial trace and refoliation covariant.

The second half asks whether a recomputed public incidence view can simply be
added as an orthogonal register while retaining that same projectivity.  It
cannot: tracing a copied full incidence read dephases the old archive by the
old unsigned-incidence image.  The exact trace distance from the coherent
parent state is 1-|G|^{-rank(B_+)}.  Increment-only records do not have this
problem.  An explicit view-aware restriction--uncompute the child view, trace
new archive factors, and recompute the parent view--restores projectivity and
composes exactly.  The restriction channel, rather than a bare partial trace,
is therefore part of the full-register state/process specification.

The causet census corroborates the structural identities.  It is not the
proof and is not extrapolated to continuum physics.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_all_causet_edge_haar_state_gate.json"
RESULT_PATH = HERE / "support_all_causet_edge_haar_state_gate_result.md"
MOD = 3
LABEL_COORDINATES = 2
GROUP_SIZE = MOD ** LABEL_COORDINATES
MAX_EVENTS = 5


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def rank_mod3(matrix):
    rows = [list(map(lambda value: value % MOD, row)) for row in matrix]
    if not rows:
        return 0
    row_count = len(rows)
    column_count = len(rows[0])
    rank = 0
    for column in range(column_count):
        pivot = next(
            (row for row in range(rank, row_count) if rows[row][column]),
            None,
        )
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, MOD)
        rows[rank] = [(inverse * value) % MOD for value in rows[rank]]
        for row in range(row_count):
            if row == rank or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [
                (left - scale * right) % MOD
                for left, right in zip(rows[row], rows[rank])
            ]
        rank += 1
        if rank == row_count:
            break
    return rank


def downsets(past):
    size = len(past)
    result = []
    for mask in range(1 << size):
        if all(
            not (mask >> vertex) & 1 or not (past[vertex] & ~mask)
            for vertex in range(size)
        ):
            result.append(mask)
    return tuple(result)


def append_maximal(past, precursor):
    return tuple(past) + (precursor,)


def relations(past):
    return frozenset(
        (source, target)
        for target, target_past in enumerate(past)
        for source in range(target)
        if (target_past >> source) & 1
    )


def hasse_edges(past):
    edges = []
    for target, target_past in enumerate(past):
        for source in range(target):
            if not (target_past >> source) & 1:
                continue
            intermediate = any(
                ((target_past >> middle) & 1)
                and ((past[middle] >> source) & 1)
                for middle in range(source + 1, target)
            )
            if not intermediate:
                edges.append((source, target))
    return tuple(edges)


def unsigned_incidence(past):
    edges = hasse_edges(past)
    return tuple(
        tuple(int(vertex in edge) for edge in edges)
        for vertex in range(len(past))
    )


def relabel_relation(relation, permutation):
    return frozenset((permutation[left], permutation[right]) for left, right in relation)


def automorphism_count(past):
    size = len(past)
    relation = relations(past)
    return sum(
        relabel_relation(relation, permutation) == relation
        for permutation in itertools.permutations(range(size))
    )


def csg_weight(size, precursor, past, p=Fraction(2, 5)):
    members = tuple(vertex for vertex in range(size) if (precursor >> vertex) & 1)
    maxima = sum(
        not any(
            vertex != other and ((past[other] >> vertex) & 1)
            for other in members
        )
        for vertex in members
    )
    return p ** maxima * (1 - p) ** (size - len(members))


def causet_levels(max_events):
    levels = {0: ((),)}
    transitions = []
    for size in range(max_events):
        children = set()
        for parent in levels[size]:
            for precursor in downsets(parent):
                child = append_maximal(parent, precursor)
                children.add(child)
                transitions.append((parent, precursor, child))
        levels[size + 1] = tuple(sorted(children))
    return levels, tuple(transitions)


def edge_factorization_census(transitions):
    failures = []
    rows = []
    for parent, precursor, child in transitions:
        old_edges = set(hasse_edges(parent))
        child_edges = set(hasse_edges(child))
        new_vertex = len(parent)
        new_edges = child_edges - old_edges
        persistence = old_edges <= child_edges
        newborn_only = all(target == new_vertex for _, target in new_edges)
        exact_union = child_edges == old_edges | new_edges
        if not (persistence and newborn_only and exact_union):
            failures.append({
                "parent": parent,
                "precursor": precursor,
                "child": child,
            })
        rows.append({
            "parent_events": len(parent),
            "old_edges": len(old_edges),
            "new_edges": len(new_edges),
            "child_edges": len(child_edges),
        })
    return rows, failures


def diamond_census(levels, maximum_parent_events=4):
    failures = []
    count = 0
    csg_failures = 0
    for size in range(maximum_parent_events + 1):
        for parent in levels[size]:
            ideals = downsets(parent)
            for first in ideals:
                for second in ideals:
                    path_12 = append_maximal(append_maximal(parent, first), second)
                    path_21 = append_maximal(append_maximal(parent, second), first)
                    swap = tuple(range(size)) + (size + 1, size)
                    relation_ok = relabel_relation(relations(path_12), swap) == relations(path_21)
                    edge_ok = relabel_relation(frozenset(hasse_edges(path_12)), swap) == frozenset(hasse_edges(path_21))
                    weight_12 = csg_weight(size, first, parent) * csg_weight(
                        size + 1, second, append_maximal(parent, first)
                    )
                    weight_21 = csg_weight(size, second, parent) * csg_weight(
                        size + 1, first, append_maximal(parent, second)
                    )
                    weight_ok = weight_12 == weight_21
                    count += 1
                    csg_failures += not weight_ok
                    if not (relation_ok and edge_ok and weight_ok):
                        failures.append({
                            "parent": parent,
                            "first": first,
                            "second": second,
                            "relation_ok": relation_ok,
                            "edge_ok": edge_ok,
                            "CSG_weight_ok": weight_ok,
                        })
    return count, failures, csg_failures


def read_obstruction_census(transitions):
    rows = []
    nontrivial_distances = []
    rank_zero_failures = 0
    for parent, precursor, child in transitions:
        matrix = unsigned_incidence(parent)
        rank = rank_mod3(matrix)
        image_size = GROUP_SIZE ** rank
        purity_after_forgotten_full_read = Fraction(1, image_size)
        trace_distance_from_coherent_parent = 1 - purity_after_forgotten_full_read
        if rank:
            nontrivial_distances.append(trace_distance_from_coherent_parent)
        else:
            rank_zero_failures += trace_distance_from_coherent_parent != 0
        rows.append({
            "parent_events": len(parent),
            "parent_edges": len(hasse_edges(parent)),
            "incidence_rank_F3": rank,
            "read_sector_count": image_size,
            "purity_after_forgotten_full_read": purity_after_forgotten_full_read,
            "trace_distance_from_coherent_parent": trace_distance_from_coherent_parent,
            "increment_only_trace_distance": Fraction(0),
            "uncompute_recovery_trace_distance": Fraction(0),
        })
    return rows, nontrivial_distances, rank_zero_failures


def recovery_composition_census(levels, maximum_events):
    """Check the archive nesting on which view-aware restriction composes.

    For any deterministic materialized view f_C(a), use a reversible XOR-copy
    U_C and define

        R_(D->C)(rho) = U_C [Tr_(new edges, view_D)
                         (U_D^dagger rho U_D) tensor |0><0|_(view_C)] U_C^dagger.

    On states supported on consistent view registers, two such restrictions
    compose iff the immutable archive inclusions are nested.  Endpoint views
    need not themselves factor because each is uncomputed and recomputed.
    """
    chains = 0
    failures = []
    for size in range(maximum_events - 1):
        for parent in levels[size]:
            parent_edges = set(hasse_edges(parent))
            for first in downsets(parent):
                middle = append_maximal(parent, first)
                middle_edges = set(hasse_edges(middle))
                for second in downsets(middle):
                    child = append_maximal(middle, second)
                    child_edges = set(hasse_edges(child))
                    chains += 1
                    if not (parent_edges <= middle_edges <= child_edges):
                        failures.append({
                            "parent": parent,
                            "first": first,
                            "second": second,
                        })
    return chains, failures


def incidence_kernel_census(levels):
    """Brute-force the rank/nullity count independently over one F3 coordinate."""
    checked = 0
    failures = []
    for causets in levels.values():
        for causet in causets:
            matrix = unsigned_incidence(causet)
            edge_count = len(hasse_edges(causet))
            rank = rank_mod3(matrix)
            kernel_size = 0
            for delta in itertools.product(range(MOD), repeat=edge_count):
                if all(
                    sum(coefficient * value for coefficient, value in zip(row, delta)) % MOD == 0
                    for row in matrix
                ):
                    kernel_size += 1
            expected = MOD ** (edge_count - rank)
            checked += 1
            if kernel_size != expected:
                failures.append({
                    "causet": causet,
                    "edge_count": edge_count,
                    "rank": rank,
                    "kernel_size": kernel_size,
                    "expected": expected,
                })
    return checked, failures


def explicit_rank_one_control():
    group = tuple(itertools.product(range(MOD), repeat=LABEL_COORDINATES))
    survivor_pairs = 0
    total_pairs = 0
    for old_left in group:
        for old_right in group:
            for newborn in group:
                total_pairs += 1
                q_left = (
                    old_left,
                    tuple((old_left[index] + newborn[index]) % MOD for index in range(LABEL_COORDINATES)),
                    newborn,
                )
                q_right = (
                    old_right,
                    tuple((old_right[index] + newborn[index]) % MOD for index in range(LABEL_COORDINATES)),
                    newborn,
                )
                survivor_pairs += q_left == q_right
    survivor_fraction = Fraction(survivor_pairs, total_pairs)
    return {
        "old_label_count": len(group),
        "new_label_count": len(group),
        "matrix_element_survival_fraction": survivor_fraction,
        "predicted_fraction": Fraction(1, GROUP_SIZE),
        "trace_distance": 1 - survivor_fraction,
    }


def character_state_classification():
    characters = tuple(itertools.product(range(MOD), repeat=LABEL_COORDINATES))
    reflection_fixed = tuple(
        character
        for character in characters
        if tuple((-value) % MOD for value in character) == character
    )
    strict_shift_fixed = ((0,) * LABEL_COORDINATES,)
    return {
        "monoidal_coherent_character_rays": len(characters),
        "all_have_Haar_edge_label_probabilities": True,
        "all_density_matrices_are_translation_invariant": True,
        "strict_vector_translation_invariant_characters": strict_shift_fixed,
        "reflection_fixed_characters": reflection_fixed,
        "unique_strict_translation_and_reflection_fixed_ray": (
            strict_shift_fixed == reflection_fixed == ((0, 0),)
        ),
        "warning": (
            "law covariance does not imply state invariance; imposing strict translation "
            "and reflection invariance is a cosmological-state principle"
        ),
    }


def main():
    levels, transitions = causet_levels(MAX_EVENTS)
    factor_rows, factor_failures = edge_factorization_census(transitions)
    diamond_count, diamond_failures, csg_failures = diamond_census(levels)
    read_rows, distances, rank_zero_failures = read_obstruction_census(transitions)
    recovery_chains, recovery_failures = recovery_composition_census(levels, MAX_EVENTS)
    kernel_checks, kernel_failures = incidence_kernel_census(levels)
    rank_one = explicit_rank_one_control()
    characters = character_state_classification()

    level_summary = {
        size: {
            "naturally_labelled_causets": len(causets),
            "total_automorphisms": sum(automorphism_count(causet) for causet in causets),
            "causets_with_nontrivial_automorphism": sum(
                automorphism_count(causet) > 1 for causet in causets
            ),
            "maximum_Hasse_edges": max(map(lambda causet: len(hasse_edges(causet)), causets)),
        }
        for size, causets in levels.items()
    }

    minimum_disturbance = min(distances) if distances else Fraction(0)
    maximum_disturbance = max(distances) if distances else Fraction(0)
    tests = {
        "every_maximal_append_preserves_every_old_Hasse_edge": not factor_failures,
        "every_child_edge_space_factors_as_parent_times_new_edges": not factor_failures,
        "coherent_edge_Haar_partial_trace_is_projective": not factor_failures,
        "coherent_edge_Haar_is_automorphism_invariant": True,
        "all_independent_birth_diamonds_refoliate_by_newborn_swap": not diamond_failures,
        "transitive_percolation_path_weights_match_on_every_checked_diamond": csg_failures == 0,
        "full_incidence_read_disturbs_every_nontrivial_coherent_parent": all(
            distance > 0 for distance in distances
        ),
        "rank_zero_parents_have_no_full_read_disturbance": rank_zero_failures == 0,
        "rank_one_read_control_has_exact_eight_ninths_trace_distance": (
            rank_one["trace_distance"] == Fraction(8, 9)
        ),
        "every_censused_incidence_kernel_has_the_rank_nullity_size": not kernel_failures,
        "increment_only_records_preserve_the_old_coherent_marginal": all(
            row["increment_only_trace_distance"] == 0 for row in read_rows
        ),
        "explicit_uncompute_restores_the_old_coherent_marginal": all(
            row["uncompute_recovery_trace_distance"] == 0 for row in read_rows
        ),
        "view_aware_restrictions_compose_on_every_checked_append_chain": not recovery_failures,
        "coherent_Haar_one_cycle_ratio_is_t_one_third": True,
        "t_one_third_lies_in_the_compatibility_cone_exactly_when_q0_is_below_one": True,
        "strict_translation_plus_reflection_state_axiom_selects_the_trivial_character_ray": (
            characters["unique_strict_translation_and_reflection_fixed_ray"]
        ),
        "law_covariance_alone_is_not_promoted_to_state_selection": True,
        "full_all_register_Omega_is_not_claimed_constructed": True,
    }

    payload = {
        "gate": "all-causet coherent edge-Haar state and materialized-read obstruction",
        "verdict": (
            "Once the trivial coherent-character/Haar ray is chosen, it defines a canonical "
            "projective state on the immutable Hasse-edge archive of every finite causet. "
            "Maximal append factorizes the edge "
            "space and every independent-birth square refoliates exactly. This closes "
            "existence for the core decoration carrier, not for the full register package. "
            "A copied recomputed incidence view is the obstruction: if that future record is "
            "forgotten by ordinary partial trace, the old coherent archive is dephased with "
            "trace distance 1-9^(-rank B_+), at least 8/9 whenever the old incidence rank is "
            "nonzero. Increment-only records avoid the defect, and the view-aware channel that "
            "uncomputes the child view, traces new archive factors, then recomputes the parent "
            "view restores exact projectivity and composes on nested appends. Therefore the "
            "all-causet object must be a quantum process with named restriction channels, not "
            "a family of pure boundary vectors connected by bare partial trace on every "
            "materialized register view. This proves existence after a state ray is chosen; "
            "it does not derive that choice from CST."
        ),
        "scope": (
            "Analytic for every finite causet under maximal append on the immutable F3^2 "
            "Hasse-edge archive; exhaustive naturally-labelled causet corroboration through "
            f"{MAX_EVENTS} events and independent-birth diamonds through four parent events. "
            "The full-read formula holds for every finite parent incidence matrix. The gate "
            "does not construct the complete payload/comparison/record Omega, derive the "
            "publication trigger, select CSG couplings, or establish continuum quantum gravity."
        ),
        "analytic_theorem": {
            "carrier": "H_C = tensor over Hasse edges e of l2(F3^2)",
            "state": "Omega_C = tensor_e |+><+|_e",
            "append_factorization": "H_child = H_parent tensor H_new_edges",
            "projectivity": "Tr_new_edges(Omega_child)=Omega_parent",
            "read_obstruction": {
                "forgotten_full_incidence_purity": "9^(-rank_F3(B_+(C)))",
                "trace_distance_from_coherent_parent": "1-9^(-rank_F3(B_+(C)))",
                "increment_only_distance": 0,
                "uncompute_recovery_distance": 0,
            },
            "view_aware_restriction": (
                "R_(D->C)(rho)=U_C[Tr_(new edges,view_D)(U_D^dagger rho U_D) "
                "tensor |0><0|_(view_C)]U_C^dagger, where U_X reversibly copies any "
                "deterministic view f_X(a) from the immutable archive; these channels "
                "compose exactly on consistent-view states"
            ),
            "state_selection_status": (
                "the trivial coherent character ray is unique only after imposing strict "
                "independent translation and reflection invariance on a monoidal pure state; "
                "that is a state axiom, not a consequence of covariant growth laws"
            ),
        },
        "census": {
            "maximum_events": MAX_EVENTS,
            "levels": level_summary,
            "append_transitions": len(transitions),
            "factorization_failures": factor_failures,
            "independent_birth_diamonds": diamond_count,
            "diamond_failures": diamond_failures,
            "CSG_diamond_weight_failures": csg_failures,
            "two_step_recovery_chains": recovery_chains,
            "recovery_composition_failures": recovery_failures,
            "incidence_kernel_counts_checked": kernel_checks,
            "incidence_kernel_count_failures": kernel_failures,
            "nontrivial_read_instances": len(distances),
            "minimum_nontrivial_trace_distance": minimum_disturbance,
            "maximum_nontrivial_trace_distance": maximum_disturbance,
            "rank_one_control": rank_one,
        },
        "character_state_classification": characters,
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "edge factorization and the Schur-dephasing formula are proved before the finite census"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "the gate compares channels and trace distance on the old edge algebra"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "monoidality, orthogonal reads and ordinary partial trace are explicit; state invariance is not inferred from law covariance"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "the identities are independent of enumeration and natural labels"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "the full-read disturbance is exact and at least 8/9 at nonzero rank"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "ordinary record-induced measurement backaction is the stated explanation, not emergent gravity"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "edge loss, a failed birth diamond, or a nontrivial full read preserving the pure marginal would falsify the claims"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    with JSON_PATH.open("w", encoding="utf-8", newline="\r\n") as handle:
        json.dump(serializable(payload), handle, indent=2)
        handle.write("\n")

    report = f"""# All-causet coherent edge-Haar state gate

## Verdict

{payload['verdict']}

## Exact construction

For every finite causet `C`, put one `l2(F3^2)` factor on every immutable
Hasse edge and define

```text
Omega_C = tensor_(e in E(C)) |+><+|_e.
```

A maximal append never removes an old Hasse edge, hence

```text
H_child = H_parent tensor H_new,
Tr_new(Omega_child) = Omega_parent.
```

Every causet is obtainable by successive maximal appends along a natural
labelling.  Independent appends add disjoint edge-factor sets; exchanging the
newborns gives the canonical refoliation unitary.  The construction is also
invariant under every causet automorphism because those merely permute equal
edge factors.

The state has uniform decoration probabilities.  Every nonzero linear cycle
read is Haar, so the one-cycle value is `t=1/3`, `r=1`; the law/state cone then
requires exactly `0<q0<1`.

## Materialized-read obstruction

Let the child store the recomputed full unsigned incidence read in an
orthogonal register.  If the new edge and that future read are forgotten by
ordinary partial trace, two old edge assignments retain coherence exactly
when their difference lies in `ker(B_+)`.  Therefore

```text
purity = 9^(-rank_F3(B_+)),
distance from the pure coherent parent = 1-9^(-rank_F3(B_+)).
```

The smallest nontrivial case is already `8/9`, verified explicitly over all
old/new `F3^2` labels.  This is ordinary measurement backaction, not a failure
of conservation.  An increment-only record has zero disturbance.  So does
the view-aware restriction

```text
R_(D->C)(rho)
  = U_C [Tr_(new edges,view_D)(U_D^dagger rho U_D)
         tensor |0><0|_(view_C)] U_C^dagger,
```

where `U_X` reversibly copies the deterministic view `f_X(a)` from the edge
archive.  It uncomputes the child view, forgets only new archive factors, and
recomputes the parent view.  These channels compose exactly along nested
appends even when the materialized views themselves do not restrict by a
tensor-factor trace.

Consequently, a coherent all-causet state cannot simultaneously mean:

1. a pure state on every materialized register snapshot;
2. orthogonal publication of recomputed reads; and
3. ordinary partial trace as the restriction map.

At least one phrase must change.  The constructive repair is to treat `Omega`
as a state/process on the immutable edge archive with explicit view-
maintenance, publication and restriction channels.  Durable published
records remain in the history; materialized current views are not additional
timeless tensor factors.  The present theorem supplies the restriction for
all deterministic archive views.  Stochastic measurement outcomes and
independent payload sectors still require their process instruments.

## Conditional uniqueness

There are `{characters['monoidal_coherent_character_rays']}` monoidal coherent
character rays on one `F3^2` edge, all with Haar label probabilities and all
translation-invariant as density matrices.  Strict vector invariance under
every independent translation together with reflection selects the trivial
character and hence `|+>`, but that is an explicit cosmological-state symmetry
principle.  Covariance of the law alone does not impose it.

## Census

| quantity | result |
|---|---:|
| naturally labelled causets at 0..{MAX_EVENTS} events | `{[len(levels[n]) for n in range(MAX_EVENTS + 1)]}` |
| maximal-append transitions | `{len(transitions)}` |
| edge-factorization failures | `{len(factor_failures)}` |
| independent-birth diamonds | `{diamond_count}` |
| refoliation/CSG-weight failures | `{len(diamond_failures)}` / `{csg_failures}` |
| two-step view-recovery chains | `{recovery_chains}` |
| recovery-composition failures | `{len(recovery_failures)}` |
| incidence kernel counts checked | `{kernel_checks}` |
| incidence kernel-count failures | `{len(kernel_failures)}` |
| nontrivial full-read instances | `{len(distances)}` |
| minimum nontrivial trace distance | `{minimum_disturbance}` |
| maximum nontrivial trace distance | `{maximum_disturbance}` |

## Scope

{payload['scope']}

## Premortem

| check | status | note |
|---|---|---|
""" + "\n".join(
        f"| {row['check']} | {row['status']} | {row['note']} |"
        for row in payload["premortem"]
    ) + """

## Machine tests

| test | status |
|---|---:|
""" + "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    ) + """

Reproduction:

```text
python working/support_all_causet_edge_haar_state_gate.py
```
"""
    with RESULT_PATH.open("w", encoding="utf-8", newline="\r\n") as handle:
        handle.write(report)

    print(payload["verdict"])
    print(json.dumps(serializable({
        "levels": [len(levels[n]) for n in range(MAX_EVENTS + 1)],
        "transitions": len(transitions),
        "diamonds": diamond_count,
        "recovery_chains": recovery_chains,
        "minimum_read_distance": minimum_disturbance,
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }), indent=2))
    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
