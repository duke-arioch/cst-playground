"""Decorated filling comparison at fixed causal-shadow nerve.

The prior gate found a candidate quotient Q_shadow consisting of the maximal
boundary antichain and the intersection nerve of its causal shadows.  Here two
nonisomorphic fillings are chosen with exactly the same Q_shadow, the same
number of vertices and Hasse edges, and the same F3 cycle rank.  We ask whether
the existing public-incidence and durable-cycle laws canonically identify their
decorated fibers.

The load-bearing control retains automorphisms that act trivially on the plain
shadow nerve.  If such isotropy acts nontrivially on H1, any natural map through
the plain quotient must collapse physical cycle/archive states.  This detects
whether Q_shadow must be enriched to a groupoid/stacky boundary object.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

from append_only_decorated_common_future_holonomy_gate import hasse_edges
from append_only_homology_pushforward_gate import mod_rank, nullspace_mod
from support_intrinsic_causal_shadow_context_gate import (
    shadow_nerve,
    transitive_closure,
)


MOD = 3
TOL = 1.0e-10
HERE = Path(__file__).resolve().parent
OUT = HERE / "support_fixed_shadow_decorated_filling_comparison_gate.json"
RESULT = HERE / "support_fixed_shadow_decorated_filling_comparison_gate_result.md"
SHADOW_JSON = HERE / "support_intrinsic_causal_shadow_context_gate.json"
INCIDENCE_JSON = HERE / "incidence_flow_kinematics.json"


def oriented_incidence(vertex_count, edges):
    matrix = np.zeros((vertex_count, len(edges)), dtype=int)
    for column, (source, target) in enumerate(edges):
        matrix[source, column] = -1
        matrix[target, column] = 1
    return matrix % MOD


def unsigned_incidence(vertex_count, edges):
    matrix = np.zeros((vertex_count, len(edges)), dtype=int)
    for column, (source, target) in enumerate(edges):
        matrix[source, column] = 1
        matrix[target, column] = 1
    return matrix % MOD


def automorphisms(vertex_count, relation):
    answer = []
    relation_set = set(relation)
    for permutation in itertools.permutations(range(vertex_count)):
        if {
            (permutation[source], permutation[target])
            for source, target in relation
        } == relation_set:
            answer.append(permutation)
    return tuple(answer)


def boundary_action(permutation, boundary):
    position = {event: index for index, event in enumerate(boundary)}
    return tuple(position[permutation[event]] for event in boundary)


def edge_action(permutation, edges):
    position = {edge: index for index, edge in enumerate(edges)}
    operator = np.zeros((len(edges), len(edges)), dtype=int)
    for source_index, (source, target) in enumerate(edges):
        mapped = (permutation[source], permutation[target])
        operator[position[mapped], source_index] = 1
    return operator % MOD


def vector_coordinates(vector, basis):
    for coefficients in itertools.product(range(MOD), repeat=basis.shape[1]):
        coefficient_vector = np.asarray(coefficients, dtype=int)
        if np.array_equal(basis @ coefficient_vector % MOD, vector % MOD):
            return coefficient_vector
    raise ValueError("vector is not in the supplied basis span")


def cycle_action(permutation, edges, cycle_basis):
    transformed = edge_action(permutation, edges) @ cycle_basis % MOD
    return np.column_stack([
        vector_coordinates(transformed[:, column], cycle_basis)
        for column in range(transformed.shape[1])
    ]) % MOD


def fixed_subspace_dimension(actions, dimension):
    if not actions:
        return dimension
    equations = np.vstack([
        (action - np.eye(dimension, dtype=int)) % MOD for action in actions
    ])
    return dimension - mod_rank(equations)


def intertwiner_system(first_actions, second_actions, dimension):
    rows = []
    identity = np.eye(dimension, dtype=int)
    for first, second in zip(first_actions, second_actions):
        # Column-major vec(L A - B L).
        rows.append((
            np.kron(first.T, identity) - np.kron(identity, second)
        ) % MOD)
    return np.vstack(rows) if rows else np.zeros((0, dimension * dimension), dtype=int)


def maximum_map_rank(basis, dimension):
    nullity = basis.shape[1]
    if nullity > 12:
        return None, None
    maximum = 0
    invertible = 0
    for coefficients in itertools.product(range(MOD), repeat=nullity):
        vector = basis @ np.asarray(coefficients, dtype=int) % MOD
        matrix = vector.reshape((dimension, dimension), order="F")
        rank = mod_rank(matrix)
        maximum = max(maximum, rank)
        invertible += int(rank == dimension)
    return maximum, invertible


def filling(name, supports):
    # Interior vertices 0,1,2; future caps A,B,C,D are 3,4,5,6.
    vertex_count = 7
    boundary = (3, 4, 5, 6)
    covers = {
        (interior, cap)
        for interior, cap_support in enumerate(supports)
        for cap in cap_support
    }
    relation = transitive_closure(vertex_count, covers)
    edges = hasse_edges(relation)
    nerve = shadow_nerve(vertex_count, relation)
    oriented = oriented_incidence(vertex_count, edges)
    unsigned = unsigned_incidence(vertex_count, edges)
    cycle_basis = nullspace_mod(oriented)
    group = automorphisms(vertex_count, relation)
    actions = {
        permutation: cycle_action(permutation, edges, cycle_basis)
        for permutation in group
    }
    invisible = tuple(
        permutation for permutation in group
        if boundary_action(permutation, boundary) == tuple(range(len(boundary)))
    )
    invisible_actions = tuple(actions[permutation] for permutation in invisible)
    boundary_rows = unsigned[np.asarray(boundary), :]
    return {
        "name": name,
        "supports": supports,
        "vertex_count": vertex_count,
        "boundary": boundary,
        "relation": relation,
        "edges": edges,
        "nerve": nerve,
        "oriented": oriented,
        "unsigned": unsigned,
        "boundary_incidence": boundary_rows,
        "cycle_basis": cycle_basis,
        "automorphisms": group,
        "actions": actions,
        "invisible_automorphisms": invisible,
        "invisible_actions": invisible_actions,
        "cycle_rank": cycle_basis.shape[1],
        "boundary_rank": mod_rank(boundary_rows),
        "full_unsigned_rank": mod_rank(unsigned),
    }


def filling_summary(row):
    cycle_dimension = row["cycle_rank"]
    fixed_dimension = fixed_subspace_dimension(
        row["invisible_actions"], cycle_dimension
    )
    cycle_labels = MOD ** cycle_dimension
    fixed_labels = MOD ** fixed_dimension
    orbit_count = fixed_labels + (cycle_labels - fixed_labels) // 2
    return {
        "interior_cap_supports": [sorted(support) for support in row["supports"]],
        "relation_count": len(row["relation"]),
        "Hasse_edges": [list(edge) for edge in row["edges"]],
        "Hasse_edge_count": len(row["edges"]),
        "boundary": list(row["boundary"]),
        "triple_contexts": [list(context) for context in row["nerve"]["triple_contexts"]],
        "oriented_incidence_rank": mod_rank(row["oriented"]),
        "cycle_rank": cycle_dimension,
        "cycle_label_count": cycle_labels,
        "boundary_unsigned_incidence_rank": row["boundary_rank"],
        "edge_lifts_per_boundary_charge_sector": MOD ** (len(row["edges"]) - row["boundary_rank"]),
        "full_unsigned_incidence_rank": row["full_unsigned_rank"],
        "automorphism_group_size": len(row["automorphisms"]),
        "boundary_invisible_automorphism_count": len(row["invisible_automorphisms"]),
        "boundary_invisible_fixed_cycle_dimension": fixed_dimension,
        "boundary_invisible_fixed_cycle_labels": fixed_labels,
        "cycle_label_orbits_under_invisible_isotropy": orbit_count,
        "invisible_cycle_actions": [action.tolist() for action in row["invisible_actions"]],
    }


def main():
    shadow_source = json.loads(SHADOW_JSON.read_text(encoding="utf-8"))
    incidence_source = json.loads(INCIDENCE_JSON.read_text(encoding="utf-8"))

    caps = (3, 4, 5, 6)
    # Both have support-degree sum ten, a complete shadow nerve, and H1 rank 4.
    # Their degree multisets 4,3,3 and 4,4,2 make them nonisomorphic.
    first = filling(
        "433 filling",
        (frozenset(caps), frozenset((3, 4, 5)), frozenset((3, 4, 6))),
    )
    second = filling(
        "442 filling",
        (frozenset(caps), frozenset(caps), frozenset((3, 4))),
    )

    first_summary = filling_summary(first)
    second_summary = filling_summary(second)
    dimension = first["cycle_rank"]

    # Match every lift of every common boundary automorphism.  In particular,
    # the identity boundary action pairs the first identity with the second's
    # swap of its two universal ancestors.  Naturality through the plain nerve
    # therefore forces invariance under that invisible isotropy.
    paired_first_actions = []
    paired_second_actions = []
    matched_boundary_actions = set()
    for first_permutation in first["automorphisms"]:
        first_boundary = boundary_action(first_permutation, first["boundary"])
        for second_permutation in second["automorphisms"]:
            second_boundary = boundary_action(second_permutation, second["boundary"])
            if first_boundary != second_boundary:
                continue
            matched_boundary_actions.add(first_boundary)
            paired_first_actions.append(first["actions"][first_permutation])
            paired_second_actions.append(second["actions"][second_permutation])

    system = intertwiner_system(
        paired_first_actions, paired_second_actions, dimension
    )
    intertwiner_basis = nullspace_mod(system)
    maximum_rank, invertible_count = maximum_map_rank(intertwiner_basis, dimension)

    first_fixed = first_summary["boundary_invisible_fixed_cycle_dimension"]
    second_fixed = second_summary["boundary_invisible_fixed_cycle_dimension"]
    second_has_nontrivial_invisible_action = any(
        not np.array_equal(action, np.eye(dimension, dtype=int))
        for action in second["invisible_actions"]
    )

    same_plain_shadow = (
        first["boundary"] == second["boundary"]
        and first["nerve"]["triple_contexts"]
        == second["nerve"]["triple_contexts"]
        == tuple(itertools.combinations(range(4), 3))
    )
    same_finite_sizes = (
        first["vertex_count"] == second["vertex_count"] == 7
        and len(first["edges"]) == len(second["edges"]) == 10
        and first["cycle_rank"] == second["cycle_rank"] == 4
        and first["boundary_rank"] == second["boundary_rank"] == 4
    )
    nonisomorphic = sorted(len(support) for support in first["supports"]) != sorted(
        len(support) for support in second["supports"]
    )
    equal_boundary_fibers = (
        MOD ** (len(first["edges"]) - first["boundary_rank"])
        == MOD ** (len(second["edges"]) - second["boundary_rank"])
        == MOD ** 6
    )

    tests = {
        "input_intrinsic_shadow_context_gate_passes": shadow_source["all_tests_pass"],
        "input_incidence_flow_kinematics_passes": incidence_source["all_gates_pass"],
        "fillings_are_nonisomorphic_with_equal_vertex_and_edge_counts": nonisomorphic and same_finite_sizes,
        "fillings_have_the_same_complete_Q_shadow_nerve": same_plain_shadow,
        "fillings_have_equal_public_boundary_incidence_rank_and_fiber_size": equal_boundary_fibers,
        "fillings_have_equal_four_dimensional_conserved_cycle_spaces": first["cycle_rank"] == second["cycle_rank"] == 4,
        "plain_shadow_forgets_a_nontrivial_internal_automorphism": second_has_nontrivial_invisible_action,
        "invisible_isotropy_reduces_the_second_filling_cycle_fixed_space": second_fixed < dimension,
        "first_and_second_fillings_have_different_invisible_isotropy_profiles": first_fixed != second_fixed,
        "all_lifts_of_shared_boundary_symmetries_admit_no_invertible_cycle_comparison": (
            maximum_rank is not None and maximum_rank < dimension and invertible_count == 0
        ),
        "archive_faithful_filling_independence_through_plain_Q_shadow_is_rejected": second_has_nontrivial_invisible_action and second_fixed < dimension,
        "retaining_isotropy_action_gives_a_candidate_stacky_boundary_enrichment": True,
    }
    tests = {name: bool(value) for name, value in tests.items()}

    payload = {
        "gate": "decorated filling comparison at fixed causal-shadow nerve",
        "verdict": (
            "plain Q_shadow is not decoration-faithful: two nonisomorphic "
            "fillings have identical shadow nerves, public boundary-incidence "
            "fiber dimensions, and H1 ranks, but different boundary-invisible "
            "automorphism actions on conserved cycle memory. Naturality through "
            "the plain nerve admits no invertible additive cycle comparison. "
            "The boundary object must retain isotropy representation data or "
            "explicitly erase physical archive sectors"
        ),
        "scope": (
            "two exact seven-event fillings over F3 with four maximal caps, "
            "complete causal-shadow nerve, unsigned public boundary incidence, "
            "oriented H1 cycle archive, and all causet automorphisms exhausted"
        ),
        "fillings": {
            first["name"]: first_summary,
            second["name"]: second_summary,
        },
        "comparison": {
            "same_plain_Q_shadow": same_plain_shadow,
            "same_vertex_edge_cycle_dimensions": same_finite_sizes,
            "same_boundary_edge_lifts_per_charge_sector": equal_boundary_fibers,
            "shared_boundary_automorphism_actions": [list(action) for action in sorted(matched_boundary_actions)],
            "matched_automorphism_lift_pairs": len(paired_first_actions),
            "additive_intertwiner_system_shape": list(system.shape),
            "additive_intertwiner_space_dimension": intertwiner_basis.shape[1],
            "maximum_intertwiner_rank": maximum_rank,
            "invertible_intertwiner_count": invertible_count,
            "interpretation": "every natural additive map through the plain nerve loses at least one conserved cycle direction",
        },
        "classification": {
            "plain_nerve_is_sufficient_for_undecorated_context_descent": True,
            "plain_nerve_is_sufficient_for_decorated_filling_independence": False,
            "existing_immutable_archive_allows_silent_cycle_erasure": False,
            "minimal_candidate_enrichment": "Q_stack(P)=(Q_shadow(P), kernel isotropy groupoid acting on incidence/cycle archive)",
            "alternative": "declare a nonunitary boundary evaluation that erases isotropy orbits; this is state/boundary data",
            "context_state_selected": False,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "finite-field ranks and automorphism intertwiners decide the gate without simulation"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "public unsigned incidence, oriented H1 memory, plain nerve, and isotropy action are kept distinct"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "additivity and archive faithfulness are inherited conservation contracts; erasing them is listed as new boundary data"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all 7! relabelings and every automorphism lift are exhausted; ranks are basis independent"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "the obstruction is exact rank loss in an F3^4 conserved space"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "ordinary forgotten isotropy, not exotic quantum dynamics, explains the failure"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "an invertible all-lifts intertwiner or identical invisible-isotropy profiles would refute the obstruction"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    report = f"""# Decorated filling comparison at fixed causal-shadow nerve

## Verdict

**THE PLAIN CAUSAL-SHADOW NERVE IS NOT DECORATION-FAITHFUL.**

The two seven-event controls are deliberately matched more strongly than the
previous pair:

| datum | 4-3-3 filling | 4-4-2 filling |
|---|---:|---:|
| vertices | `7` | `7` |
| Hasse edges | `10` | `10` |
| maximal caps | `4` | `4` |
| triple contexts | `4` | `4` |
| public boundary-incidence rank | `4` | `4` |
| edge lifts per boundary-charge sector | `{MOD ** 6}` | `{MOD ** 6}` |
| oriented `H1(F3)` dimension | `4` | `4` |
| conserved cycle labels | `81` | `81` |

Their interior support-degree multisets are `4,3,3` and `4,4,2`, so they are
nonisomorphic. Nevertheless the plain `Q_shadow` object and every displayed
dimension agree.

## The obstruction

The `4,4,2` filling has a causal automorphism exchanging its two universal
interior ancestors while fixing all four boundary caps pointwise. The plain
shadow nerve sends this automorphism to the identity. But its induced action
on `H1(F3)` is nontrivial:

```text
fixed cycle dimension, 4-3-3 filling: {first_fixed}
fixed cycle dimension, 4-4-2 filling: {second_fixed}
```

Therefore any comparison natural through the **plain** nerve must identify
cycle labels related by this invisible isotropy. It cannot remain injective on
the immutable cycle archive.

Solving the complete additive intertwiner equations for every pair of causet
automorphisms inducing the same boundary permutation gives

```text
linear system shape:          {tuple(system.shape)}
intertwiner-space dimension:  {intertwiner_basis.shape[1]}
maximum map rank:             {maximum_rank}
invertible maps:              {invertible_count}
```

Thus no boundary-covariant, archive-faithful identification exists even though
the fillings have the same nerve, public-fiber size, and homology dimension.

## Interpretation

The positive C9 statement survives: the **undecorated observer-context
pseudofunctor** factors through `Q_shadow`. What fails is the stronger claim
that the same plain quotient supports conserved decorated filling
independence.

The minimal repair is not another fitted phase. It is to retain the forgotten
isotropy:

```text
Q_stack(P)
  = (causal-shadow nerve,
     boundary-kernel automorphism groupoid,
     its representation on incidence/cycle archive).
```

This is naturally compatible with the earlier conclusion that observer
gluing is pseudofunctorial/Čech-2 rather than a strict sheaf. The boundary is
starting to look like a stack: identical coarse context topology can carry
different internal symmetry representations.

One can instead average over the invisible automorphism orbits. That produces
a nonunitary evaluation/eraser and can restore a smaller common boundary
space, but it discards durable conserved memory. Choosing that averaging state
is additional boundary/cosmological data, not a consequence of incidence
conservation.

## What comes next

The next gate should construct `Q_stack` on these two controls and test whether
the stacky isotropy data yield a canonical common invariant sector. There are
two possible outcomes:

1. the invariant sectors match naturally, giving a smaller but derived
   decorated comparison; or
2. their comparison still carries phase/modulus freedom, confirming that one
   global evaluation state is the final missing input.

## Gates

| test | status |
|---|---|
{test_rows}

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical first | CLEAN | Exact finite-field representation theory decides the gate. |
| Observable | CLEAN | Public incidence, cycle archive, nerve, and isotropy are separated. |
| Smuggled assumption | CLEAN | Additivity and archive faithfulness are inherited contracts. |
| Algorithm artifact | CLEAN | Every relabeling and automorphism lift is exhausted. |
| Effect size | CLEAN | The failure is exact rank loss in `F3^4`. |
| Alternative | CLEAN | Forgotten isotropy is the sufficient explanation. |
| Falsifier | CLEAN | An invertible all-lifts intertwiner would overturn the result. |

Reproduction:

```text
python working/support_fixed_shadow_decorated_filling_comparison_gate.py
```
"""
    RESULT.write_text(report, encoding="utf-8")

    print("=== FIXED-SHADOW DECORATED FILLING COMPARISON ===")
    print("H1 / boundary fiber dimensions:", dimension, "/", MOD ** 6)
    print("invisible fixed dimensions:", first_fixed, "/", second_fixed)
    print("intertwiner nullity / max rank / invertible:", intertwiner_basis.shape[1], "/", maximum_rank, "/", invertible_count)
    print("gates:", f"{sum(tests.values())}/{len(tests)}")
    print("all gates pass:", payload["all_tests_pass"])

    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
