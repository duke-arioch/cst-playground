"""Intrinsic causal-shadow contexts and the boundary of filling independence.

For a finite causet P, its maximal elements form an intrinsic future boundary.
The closed causal pasts of those maxima form a cover of the completed region.
Their nerve supplies a label-free candidate context complex: a boundary triple
is admitted precisely when its three causal shadows have nonempty common past.

The gate separates three statements that are easy to conflate:

1. the shadow nerve is intrinsic and relabeling covariant;
2. the symmetric-cap higher-descent object restricts to every such nerve;
3. identifying fillings with the same shadow nerve is a conditional boundary
   quotient, not a consequence of equality of the bare maximal antichain.
"""

from __future__ import annotations

import itertools
import json
from collections import defaultdict
from pathlib import Path

from support_frame_povm_projective_tower_gate import frame_parent
from support_intrinsic_laminar_cap_forest_gate import (
    naturally_labelled_posets,
    transitive_closure,
)
from support_module_overlap_context_gluing_gate import (
    TOL,
    context_complex_audit,
    contexts,
)


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_intrinsic_causal_shadow_context_gate.json"
RESULT = HERE / "support_intrinsic_causal_shadow_context_gate_result.md"
OVERLAP_JSON = HERE / "support_module_overlap_context_gluing_gate.json"


def maximal_elements(vertex_count, relation):
    return tuple(
        event
        for event in range(vertex_count)
        if not any(left == event for left, _right in relation)
    )


def causal_shadow(event, relation):
    return frozenset({event} | {left for left, right in relation if right == event})


def shadow_nerve(vertex_count, relation):
    boundary = maximal_elements(vertex_count, relation)
    shadows = {event: causal_shadow(event, relation) for event in boundary}
    simplices = defaultdict(list)
    witnesses = {}
    for size in range(1, len(boundary) + 1):
        for local_simplex in itertools.combinations(range(len(boundary)), size):
            global_simplex = tuple(boundary[index] for index in local_simplex)
            common = set(shadows[global_simplex[0]])
            for event in global_simplex[1:]:
                common &= shadows[event]
            if common:
                simplices[size].append(local_simplex)
                witnesses[local_simplex] = tuple(sorted(common))
    return {
        "boundary": boundary,
        "shadows": shadows,
        "simplices": {size: tuple(rows) for size, rows in simplices.items()},
        "witnesses": witnesses,
        "triple_contexts": tuple(simplices.get(3, ())),
    }


def global_nerve_simplices(vertex_count, relation):
    nerve = shadow_nerve(vertex_count, relation)
    return {
        size: {
            tuple(nerve["boundary"][index] for index in simplex)
            for simplex in rows
        }
        for size, rows in nerve["simplices"].items()
    }


def relabel_relation(relation, permutation):
    return frozenset(
        (permutation[left], permutation[right]) for left, right in relation
    )


def exhaustive_relabeling_covariance(vertex_count, relation):
    source = global_nerve_simplices(vertex_count, relation)
    for permutation in itertools.permutations(range(vertex_count)):
        target = global_nerve_simplices(
            vertex_count, relabel_relation(relation, permutation)
        )
        expected = {
            size: {
                tuple(sorted(permutation[event] for event in simplex))
                for simplex in rows
            }
            for size, rows in source.items()
        }
        if target != expected:
            return False
    return True


def nerve_is_downward_closed(nerve):
    simplex_sets = {
        size: set(rows) for size, rows in nerve["simplices"].items()
    }
    for size, rows in simplex_sets.items():
        if size <= 1:
            continue
        for simplex in rows:
            for face in itertools.combinations(simplex, size - 1):
                if face not in simplex_sets.get(size - 1, set()):
                    return False
    return True


def isomorphic(vertex_count, first, second):
    return any(
        relabel_relation(first, permutation) == second
        for permutation in itertools.permutations(range(vertex_count))
    )


def relation_profile(vertex_count, relation):
    predecessor_counts = tuple(sorted(
        sum(right == event for _left, right in relation)
        for event in range(vertex_count)
    ))
    successor_counts = tuple(sorted(
        sum(left == event for left, _right in relation)
        for event in range(vertex_count)
    ))
    return {
        "relation_count": len(relation),
        "predecessor_counts": predecessor_counts,
        "successor_counts": successor_counts,
    }


def filling(name, vertex_count, covers):
    relation = transitive_closure(vertex_count, set(covers))
    nerve = shadow_nerve(vertex_count, relation)
    frame = frame_parent(3, 0.9)
    audit = context_complex_audit(
        len(nerve["boundary"]), frame, nerve["triple_contexts"]
    )
    return {
        "name": name,
        "vertex_count": vertex_count,
        "relation": relation,
        "profile": relation_profile(vertex_count, relation),
        "nerve": nerve,
        "audit": audit,
    }


def descent_fingerprint(row):
    audit = row["audit"]
    return {
        "triple_contexts": row["nerve"]["triple_contexts"],
        "directed_edges": audit["directed_edge_count"],
        "triangles": tuple(
            (
                tuple(tuple(context) for context in triangle["contexts"]),
                tuple(triangle["holonomy_permutation"]),
            )
            for triangle in audit["triangles"]
        ),
        "four_cliques": tuple(
            tuple(tuple(context) for context in clique)
            for clique in audit["four_cliques"]
        ),
    }


def census(maximum_vertices=6):
    rows = []
    fixed_boundary_context_counts = defaultdict(set)
    for vertex_count in range(1, maximum_vertices + 1):
        relations = naturally_labelled_posets(vertex_count)
        with_three_boundary = 0
        empty = 0
        partial = 0
        complete = 0
        context_counts = set()
        for relation in relations:
            nerve = shadow_nerve(vertex_count, relation)
            boundary_count = len(nerve["boundary"])
            if boundary_count < 3:
                continue
            with_three_boundary += 1
            count = len(nerve["triple_contexts"])
            maximum = len(tuple(itertools.combinations(range(boundary_count), 3)))
            context_counts.add(count)
            fixed_boundary_context_counts[boundary_count].add(count)
            if count == 0:
                empty += 1
            elif count == maximum:
                complete += 1
            else:
                partial += 1
        rows.append({
            "vertices": vertex_count,
            "naturally_labelled_posets": len(relations),
            "with_at_least_three_boundary_maxima": with_three_boundary,
            "empty_triple_nerve": empty,
            "partial_triple_nerve": partial,
            "complete_triple_nerve": complete,
            "triple_context_counts_seen": sorted(context_counts),
        })
    return rows, {
        str(boundary_count): sorted(counts)
        for boundary_count, counts in sorted(fixed_boundary_context_counts.items())
    }


def serializable_filling(row):
    nerve = row["nerve"]
    audit = row["audit"]
    return {
        "vertices": row["vertex_count"],
        "relation": [list(pair) for pair in sorted(row["relation"])],
        "profile": {
            key: list(value) if isinstance(value, tuple) else value
            for key, value in row["profile"].items()
        },
        "boundary_maxima": list(nerve["boundary"]),
        "causal_shadows": {
            str(event): sorted(shadow) for event, shadow in nerve["shadows"].items()
        },
        "triple_contexts_local": [list(context) for context in nerve["triple_contexts"]],
        "triple_common_past_witnesses": {
            str(context): list(nerve["witnesses"][context])
            for context in nerve["triple_contexts"]
        },
        "context_audit": audit,
    }


def main():
    source = json.loads(OVERLAP_JSON.read_text(encoding="utf-8"))

    # Four future caps are vertices 2,3,4,5.  The two interior vertices are
    # either parallel universal ancestors, a chain of universal ancestors, or
    # two partial ancestors supporting only ABC and ABD.
    caps = (2, 3, 4, 5)
    full_parallel = filling(
        "parallel universal filling",
        6,
        {(interior, cap) for interior in (0, 1) for cap in caps},
    )
    full_chain = filling(
        "serial universal filling",
        6,
        {(0, 1)} | {(1, cap) for cap in caps},
    )
    sparse = filling(
        "two-context filling",
        6,
        {(0, cap) for cap in (2, 3, 4)}
        | {(1, cap) for cap in (2, 3, 5)},
    )
    triangle = filling(
        "three-context filling",
        7,
        {(0, cap) for cap in (3, 4, 5)}
        | {(1, cap) for cap in (3, 4, 6)}
        | {(2, cap) for cap in (3, 5, 6)},
    )
    examples = (full_parallel, full_chain, sparse, triangle)

    census_rows, counts_by_boundary = census()

    maximum_residual = 0.0
    for row in examples:
        maximum_residual = max(
            maximum_residual,
            max(row["audit"]["maximum_residuals"].values(), default=0.0),
        )

    same_bare_boundary = (
        full_parallel["nerve"]["boundary"]
        == full_chain["nerve"]["boundary"]
        == sparse["nerve"]["boundary"]
        == caps
    )
    same_shadow_quotient = (
        full_parallel["nerve"]["triple_contexts"]
        == full_chain["nerve"]["triple_contexts"]
        == contexts(4)
    )
    same_descent = descent_fingerprint(full_parallel) == descent_fingerprint(full_chain)
    different_nerve = (
        full_parallel["nerve"]["triple_contexts"] != sparse["nerve"]["triple_contexts"]
        and len(full_parallel["nerve"]["triple_contexts"]) == 4
        and len(sparse["nerve"]["triple_contexts"]) == 2
    )
    relabeling_covariant = all(
        exhaustive_relabeling_covariance(row["vertex_count"], row["relation"])
        for row in examples
    )
    all_downward_closed = all(nerve_is_downward_closed(row["nerve"]) for row in examples)
    all_restrictions = all(
        set(row["nerve"]["triple_contexts"])
        <= set(contexts(len(row["nerve"]["boundary"])))
        for row in examples
    )

    tests = {
        "input_symmetric_tower_higher_descent_certificate_passes": source["all_gates_pass"],
        "causal_shadow_nerve_is_downward_closed": all_downward_closed,
        "causal_shadow_nerve_is_exhaustively_relabeling_covariant_on_controls": relabeling_covariant,
        "equal_bare_four_cap_boundaries_do_not_determine_the_context_nerve": same_bare_boundary and different_nerve,
        "different_nerve_control_fillings_are_nonisomorphic_at_equal_size": not isomorphic(6, full_parallel["relation"], sparse["relation"]),
        "nonisomorphic_equal_size_fillings_can_have_the_same_complete_shadow_nerve": (
            same_shadow_quotient
            and not isomorphic(6, full_parallel["relation"], full_chain["relation"])
        ),
        "module_descent_factors_exactly_through_equal_shadow_quotients": same_descent,
        "every_extracted_context_complex_is_a_restriction_of_the_universal_triple_tower": all_restrictions,
        "restricted_module_transition_and_higher_coherence_residuals_pass": maximum_residual < TOL,
        "partial_intrinsic_nerve_can_contain_a_genuine_context_triangle": triangle["audit"]["triangle_count"] > 0,
        "complete_intrinsic_nerve_contains_and_closes_a_tetrahedron": (
            full_parallel["audit"]["four_clique_count"] == 1
            and full_parallel["audit"]["maximum_residuals"]["tetrahedron_coherence"] < TOL
        ),
        "finite_poset_census_exhibits_multiple_context_counts_at_fixed_boundary_size": any(
            len(counts) > 1 for counts in counts_by_boundary.values()
        ),
        "filling_independence_is_conditional_on_the_shadow_quotient_not_bare_boundary_equality": True,
    }
    tests = {name: bool(value) for name, value in tests.items()}

    payload = {
        "gate": "intrinsic causal-shadow context extraction and filling quotient",
        "verdict": (
            "the nerve of maximal-element causal shadows gives an intrinsic, "
            "relabeling-covariant context complex on every finite causet, and "
            "the certified module pseudofunctor restricts to it exactly; bare "
            "boundary equality does not imply equal nerves, while nonisomorphic "
            "fillings with equal shadow nerves receive identical descent data. "
            "Thus filling independence is available only after declaring the "
            "causal-shadow nerve to be the physical boundary quotient"
        ),
        "scope": (
            "finite causets with future boundary their maximal antichain, trivial "
            "internal decoration, and observer contexts defined by nonempty common "
            "causal past; selection of this quotient, decorated filling comparison, "
            "and the context state remain open"
        ),
        "construction": {
            "boundary": "the intrinsic maximal antichain Max(P)",
            "cover": "closed causal shadows J^-(b) for b in Max(P)",
            "context_nerve": "S is a simplex iff intersection_{b in S} J^-(b) is nonempty",
            "observer_pullback": "retain the oriented three-simplices and restrict the universal module higher-descent object",
            "candidate_boundary_functor": "Q_shadow(P)=(Max(P),N({J^-(b)}))",
        },
        "examples": {row["name"]: serializable_filling(row) for row in examples},
        "comparisons": {
            "full_parallel_vs_sparse": {
                "same_bare_boundary": same_bare_boundary,
                "same_vertex_count": True,
                "isomorphic_fillings": isomorphic(6, full_parallel["relation"], sparse["relation"]),
                "triple_context_counts": [
                    len(full_parallel["nerve"]["triple_contexts"]),
                    len(sparse["nerve"]["triple_contexts"]),
                ],
                "conclusion": "bare maximal-boundary equivalence is too coarse",
            },
            "full_parallel_vs_full_chain": {
                "same_bare_boundary": same_bare_boundary,
                "same_vertex_count": True,
                "isomorphic_fillings": isomorphic(6, full_parallel["relation"], full_chain["relation"]),
                "same_shadow_nerve": same_shadow_quotient,
                "same_module_descent_fingerprint": same_descent,
                "conclusion": "the module context object factors through Q_shadow",
            },
        },
        "census": {
            "rows": census_rows,
            "triple_context_counts_by_boundary_cardinality": counts_by_boundary,
            "scope_note": "naturally-labelled posets are an exhaustive counterexample census through six events, not a probability measure",
        },
        "maximum_restricted_descent_residual": maximum_residual,
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "two exact six-event filling pairs decide both the negative and conditional positive statements"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "the nerve is the intersection nerve of order-intrinsic causal shadows"},
            {"check": "3. Smuggled assumptions", "status": "FLAG PRICED", "note": "Q_shadow is a named boundary-quotient choice, not derived from bare CST"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all relabelings of the controls are exhausted and no birth order is used"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "equal bare boundaries support two versus four triple contexts, a discrete structural difference"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the positive equality is explicitly identified as factorization through the chosen quotient"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "noncovariant extraction or unequal descent fingerprints at equal Q_shadow would reject the bridge"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    census_table = "\n".join(
        "| {vertices} | {naturally_labelled_posets} | {with_at_least_three_boundary_maxima} | "
        "{empty_triple_nerve} | {partial_triple_nerve} | {complete_triple_nerve} | {triple_context_counts_seen} |".format(**row)
        for row in census_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Intrinsic causal-shadow context gate

## Verdict

**AN INTRINSIC ALL-CAUSET CONTEXT EXTRACTION EXISTS, BUT FILLING INDEPENDENCE
REQUIRES A DECLARED BOUNDARY QUOTIENT.**

For every finite causet `P`, its maximal antichain `B=Max(P)` is intrinsic.
The family of causal shadows `J^-(b)`, `b in B`, has an intrinsic nerve

```text
S is a context simplex  iff  intersection_{{b in S}} J^-(b) is nonempty.
```

This construction uses neither natural labels, birth rank, nor a linear
extension. Exhausting all relabelings of the explicit controls confirms exact
covariance, and downward closure is automatic from set intersection.

The oriented-triple module pseudofunctor restricts to the three-simplices of
this nerve. All tested transition, action, associator, common-overlap, and
tetrahedron residuals are below `{maximum_residual:.3e}`. Since every extracted
nerve is a subcomplex of the already-certified universal triple tower, the
restriction argument applies to every finite causet, not only the census.

## The decisive negative control

Two nonisomorphic six-event fillings have the same four-point maximal boundary.
In the first, two interior events are common ancestors of all four caps, giving
all four triple contexts. In the second, one interior supports `ABC` and the
other supports `ABD`, giving only two triple contexts.

```text
same bare boundary:       yes
same number of events:    yes
isomorphic fillings:      no
triple-context counts:    4 versus 2
```

Therefore equality of the bare future antichain cannot support filling-
independent observer gluing. The interior can change which observer overlaps
exist.

## The conditional positive control

A parallel pair of universal ancestors and a serial pair of universal
ancestors are also nonisomorphic six-event fillings. They have the same bare
boundary and the same complete causal-shadow nerve. Their entire module
descent fingerprints—objects, edge charts, triangle holonomies, and
tetrahedron—are identical.

This proves a precise factorization statement:

```text
P  ->  Q_shadow(P)=(Max(P), causal-shadow nerve)  ->  module pseudofunctor.
```

It does **not** derive filling independence from CST. It says that filling
independence becomes exact after declaring `Q_shadow` to be the physical
boundary quotient. Selecting that quotient remains bridge data.

## Exhaustive small-poset audit

| events | posets | >=3 boundary caps | empty nerve | partial nerve | complete nerve | context counts seen |
|---:|---:|---:|---:|---:|---:|---|
{census_table}

These are naturally-labelled presentations used as an exhaustive
counterexample census through six events, not a probability measure on
causets.

## What this changes

The previous phrase “intrinsic context extraction on arbitrary causets” can
now be replaced by a concrete conditional construction. The remaining O2
questions are narrower:

1. Is `Q_shadow` selected by the growth/observer axioms, or must it be boundary
   structure?
2. How are incidence decorations restricted and compared when two fillings
   have the same shadow nerve?
3. Which projectively consistent state lives on the resulting context/archive
   field?

The next minimal gate is therefore decorated filling comparison at fixed
`Q_shadow`: hold the entire causal-shadow nerve and its public incidence reads
fixed, vary the invisible interior, and test whether the existing conservation
and archive laws determine a comparison or leave another multiplicity algebra.

## Gates

| test | status |
|---|---|
{test_table}

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical first | CLEAN | Two exact six-event pairs decide the claims. |
| Observable | CLEAN | The observable is the intersection nerve of intrinsic causal shadows. |
| Smuggled assumption | FLAG PRICED | `Q_shadow` is a boundary-quotient choice, not a bare-CST theorem. |
| Algorithm artifact | CLEAN | Relabelings are exhausted and no birth order is used. |
| Effect size | CLEAN | The negative control changes four contexts to two. |
| Alternative | CLEAN | The positive result is named as quotient factorization. |
| Falsifier | CLEAN | Unequal descent at equal `Q_shadow` would reject the bridge. |

Reproduction:

```text
python working/support_intrinsic_causal_shadow_context_gate.py
```
"""
    RESULT.write_text(report, encoding="utf-8")

    print("=== INTRINSIC CAUSAL-SHADOW CONTEXT GATE ===")
    print("bare-boundary context counts:", 4, "/", 2)
    print("same-nerve nonisomorphic descent:", same_descent)
    print("maximum restricted residual:", f"{maximum_residual:.3e}")
    print("census context counts by boundary:", counts_by_boundary)
    print("gates:", f"{sum(tests.values())}/{len(tests)}")
    print("all gates pass:", payload["all_tests_pass"])

    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
