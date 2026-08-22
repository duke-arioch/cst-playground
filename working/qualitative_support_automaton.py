"""Intrinsic qualitative-support types and their candidate CST automaton.

This script follows up ``causal_state_refinement.py`` without using its
finite-horizon class numbers.  It assigns types by intrinsic, stage-independent
support signatures and then asks whether those types form a quotient of
unlabeled causet growth.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import json
from pathlib import Path

import causal_state_refinement as csr


HERE = Path(__file__).resolve().parent
STAGES = tuple(range(4, 9))
SHAPE_NAMES = {
    0: "isolated",
    1: "one-parent shallow",
    2: "multi-parent shallow",
    3: "one-parent deep",
    4: "multi-parent deep",
}
TYPE_NAMES = {
    "T1": "antichain",
    "T2": "one-top cone over an antichain",
    "T3": "antichain feeding a chain of length at least two",
    "T4": "multi-root mixed order",
    "T5": "chain",
    "T6": "rooted non-chain",
}


def related(mask, n, i, j):
    """Whether two distinct elements are comparable."""
    return bool(((mask >> (i*n+j)) & 1) or ((mask >> (j*n+i)) & 1))


def intrinsic_one_step_signature(mask, n):
    """Exact set of possible newborn h_sigma shapes, without growing.

    The last three tests are respectively equivalent to availability of
    shapes (2,0), (1,1), and (2,1).
    """
    hasse = csr.growth.hasse_mask(mask, n)
    minimal = [
        vertex for vertex in range(n)
        if not any((mask >> (other*n+vertex)) & 1 for other in range(n))
    ]
    nonminimal = [vertex for vertex in range(n) if vertex not in minimal]
    has_relation = bool(mask)
    deep_incomparable = any(
        not related(mask, n, vertex, other)
        for vertex in nonminimal
        for other in range(n)
        if other != vertex
    )
    # ``hasse`` is evaluated deliberately: it makes the test robust if the
    # stored order representation is later changed from transitive closure.
    assert has_relation == bool(hasse)
    shapes = [0, 1]
    if len(minimal) >= 2:
        shapes.append(2)
    if has_relation:
        shapes.append(3)
    if deep_incomparable:
        shapes.append(4)
    return tuple(sorted(shapes))


def enumerated_one_step_signature(mask, n):
    return tuple(sorted({
        csr.SHAPE_INDEX[csr.newborn_shape(mask, n, maxima)]
        for _ideal, maxima in csr.growth.ideals_and_maxelts(mask, n)
    }))


def structural_type(mask, n):
    """Closed-form six-type classification conjectured from the support rows."""
    if not mask:
        return "T1"
    minimal = [
        vertex for vertex in range(n)
        if not any((mask >> (other*n+vertex)) & 1 for other in range(n))
    ]
    is_chain = all(
        related(mask, n, i, j) for i in range(n) for j in range(i+1, n)
    )
    if len(minimal) == 1:
        return "T5" if is_chain else "T6"
    nonminimal = [vertex for vertex in range(n) if vertex not in minimal]
    has_deep_incomparable = any(
        not related(mask, n, vertex, other)
        for vertex in nonminimal for other in range(n) if other != vertex
    )
    if has_deep_incomparable:
        return "T4"
    # With several minima and no deep incomparable pair, every nonminimal
    # element lies above every minimum and the nonminimal elements form a
    # chain: the order is A_k ordinal-sum C_l.
    return "T2" if len(nonminimal) == 1 else "T3"


def two_step_signature(mask, n):
    """Support row into intrinsic one-step types."""
    row = set()
    for ideal, maxima in csr.growth.ideals_and_maxelts(mask, n):
        shape = csr.SHAPE_INDEX[csr.newborn_shape(mask, n, maxima)]
        child = csr.growth.child_mask(mask, n, ideal)
        row.add((shape, intrinsic_one_step_signature(child, n+1)))
    return tuple(sorted(row))


def order_invariants(mask, n):
    hasse = csr.growth.hasse_mask(mask, n)
    minimal = sum(
        not any((mask >> (other*n+vertex)) & 1 for other in range(n))
        for vertex in range(n)
    )
    maximal = sum(
        not any((mask >> (vertex*n+other)) & 1 for other in range(n))
        for vertex in range(n)
    )

    # Longest path in the Hasse DAG, computed by memoized recursion rather
    # than relying on a particular canonical labelling order.
    children = {
        i: tuple(j for j in range(n) if (hasse >> (i*n+j)) & 1)
        for i in range(n)
    }
    memo = {}

    def height_from(i):
        if i not in memo:
            memo[i] = 1 + max((height_from(j) for j in children[i]), default=0)
        return memo[i]

    height = max(height_from(i) for i in range(n))

    width = 0
    for subset in range(1 << n):
        size = subset.bit_count()
        if size <= width:
            continue
        members = [i for i in range(n) if (subset >> i) & 1]
        if all(not related(mask, n, i, j)
               for offset, i in enumerate(members)
               for j in members[offset+1:]):
            width = size

    seen = set()
    components = 0
    for root in range(n):
        if root in seen:
            continue
        components += 1
        stack = [root]
        seen.add(root)
        while stack:
            i = stack.pop()
            neighbors = [
                j for j in range(n) if i != j and
                (((hasse >> (i*n+j)) & 1) or ((hasse >> (j*n+i)) & 1))
            ]
            for j in neighbors:
                if j not in seen:
                    seen.add(j)
                    stack.append(j)

    edges = hasse.bit_count()
    return {
        "relations": mask.bit_count(),
        "hasse_edges": edges,
        "minimal": minimal,
        "maximal": maximal,
        "height": height,
        "width": width,
        "components": components,
        "hasse_cycle_rank": edges - n + components,
    }


def compact_row(row, child_labels):
    return [
        {"birth": SHAPE_NAMES[shape], "child_type": child_labels[child]}
        for shape, child in row
    ]


def main():
    masks, transitions = csr.build_sparse_growth(8)
    tested_parent_rows = sum(len(masks[n]) for n in range(4, 8))
    tested_canonical_edges = sum(
        len(transitions[n][mask]) for n in range(4, 8) for mask in masks[n]
    )
    tested_precursor_moves = sum(
        sum(transitions[n][mask].values())
        for n in range(4, 8) for mask in masks[n]
    )

    one = {
        n: {mask: intrinsic_one_step_signature(mask, n) for mask in masks[n]}
        for n in STAGES
    }
    direct_mismatches = sum(
        intrinsic_one_step_signature(mask, n) !=
        enumerated_one_step_signature(mask, n)
        for n in STAGES for mask in masks[n]
    )
    one_signatures = sorted({value for rows in one.values() for value in rows.values()})
    one_labels = {signature: f"Q{index+1}" for index, signature in enumerate(one_signatures)}

    two = {
        n: {mask: two_step_signature(mask, n) for mask in masks[n]}
        for n in STAGES
    }
    two_sets = {n: set(rows.values()) for n, rows in two.items()}
    common_two = set.intersection(*(two_sets[n] for n in STAGES))
    union_two = set.union(*(two_sets[n] for n in STAGES))
    two_signatures = sorted(union_two)
    two_labels = {signature: f"T{index+1}" for index, signature in enumerate(two_signatures)}
    structural_mismatches = [
        {"stage": n, "canonical_mask": mask,
         "signature_type": two_labels[two[n][mask]],
         "structural_type": structural_type(mask, n)}
        for n in STAGES for mask in masks[n]
        if two_labels[two[n][mask]] != structural_type(mask, n)
    ]

    stage_counts = []
    for n in STAGES:
        qcounts = Counter(one_labels[value] for value in one[n].values())
        tcounts = Counter(two_labels[value] for value in two[n].values())
        stage_counts.append({
            "stage": n,
            "causets": len(masks[n]),
            "one_step": dict(sorted(qcounts.items())),
            "two_step": dict(sorted(tcounts.items())),
        })

    # Test whether T is a true support-lumpable quotient.  We can test all
    # transitions 4->5 through 7->8 using the intrinsic assignment above.
    quotient_rows = defaultdict(set)
    multiplicity_rows = defaultdict(set)
    witnesses = []
    for n in range(4, 8):
        for mask in masks[n]:
            parent_type = two_labels[two[n][mask]]
            support = tuple(sorted({
                (shape, two_labels[two[n+1][child]])
                for shape, child in transitions[n][mask]
            }))
            counts = Counter()
            for (shape, child), multiplicity in transitions[n][mask].items():
                counts[(shape, two_labels[two[n+1][child]])] += multiplicity
            counting = tuple(sorted(
                (shape, child_type, multiplicity)
                for (shape, child_type), multiplicity in counts.items()
            ))
            quotient_rows[parent_type].add(support)
            multiplicity_rows[parent_type].add(counting)
            if len(quotient_rows[parent_type]) > 1 and len(witnesses) < 8:
                witnesses.append({
                    "stage": n,
                    "parent_type": parent_type,
                    "canonical_mask": mask,
                    "support_row": support,
                })

    support_closed = all(len(rows) == 1 for rows in quotient_rows.values())
    counting_closed = all(len(rows) == 1 for rows in multiplicity_rows.values())

    type_descriptions = []
    for signature in two_signatures:
        label = two_labels[signature]
        members = [
            (n, mask) for n in STAGES for mask, value in two[n].items()
            if value == signature
        ]
        invs = [order_invariants(mask, n) for n, mask in members]
        invariant_ranges = {
            key: [min(inv[key] for inv in invs), max(inv[key] for inv in invs)]
            for key in invs[0]
        }
        own_q = sorted({one_labels[one[n][mask]] for n, mask in members})
        type_descriptions.append({
            "type": label,
            "intrinsic_name": TYPE_NAMES[label],
            "own_one_step_types": own_q,
            "defining_row_into_Q": compact_row(signature, one_labels),
            "member_count_stages_4_to_8": len(members),
            "invariant_ranges": invariant_ranges,
        })

    quotient_table = []
    for label in sorted(quotient_rows):
        rows = quotient_rows[label]
        quotient_table.append({
            "parent_type": label,
            "distinct_support_rows": len(rows),
            "rows": [
                [{"birth": SHAPE_NAMES[s], "child_type": t} for s, t in row]
                for row in sorted(rows)
            ],
            "distinct_counting_rows": len(multiplicity_rows[label]),
        })

    one_descriptions = [{
        "type": one_labels[signature],
        "available_births": [SHAPE_NAMES[index] for index in signature],
        "signature": [list(csr.SHAPES[index]) for index in signature],
    } for signature in one_signatures]

    result = {
        "scope": {
            "stages": list(STAGES),
            "tested_transitions": ["4->5", "5->6", "6->7", "7->8"],
            "tested_parent_rows": tested_parent_rows,
            "tested_canonical_edges": tested_canonical_edges,
            "tested_precursor_moves": tested_precursor_moves,
        },
        "one_step_theorem": {
            "direct_enumeration_mismatches": direct_mismatches,
            "number_of_types": len(one_signatures),
            "types": one_descriptions,
        },
        "two_step_stability": {
            "types_per_stage": {str(n): len(two_sets[n]) for n in STAGES},
            "union_type_count": len(union_two),
            "common_type_count": len(common_two),
            "identical_type_sets_all_stages": all(two_sets[n] == two_sets[4] for n in STAGES),
            "structural_classification_mismatches": len(structural_mismatches),
            "structural_mismatch_witnesses": structural_mismatches[:8],
            "types": type_descriptions,
        },
        "stage_counts": stage_counts,
        "quotient_gate": {
            "support_closed": support_closed,
            "counting_closed": counting_closed,
            "table": quotient_table,
            "support_nonclosure_witnesses": witnesses,
        },
    }

    json_path = HERE / "qualitative_support_automaton.json"
    json_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    lines = [
        "# Intrinsic qualitative-support automaton", "",
        "## Verdict", "",
        f"- The intrinsic one-step formula disagrees with exhaustive ideal enumeration on **{direct_mismatches}** causets.",
        f"- One-step types: **{len(one_signatures)}**.",
        f"- Two-step types per stage 4--8: **{', '.join(str(len(two_sets[n])) for n in STAGES)}**.",
        f"- Exact type sets identical at every stage: **{all(two_sets[n] == two_sets[4] for n in STAGES)}**.",
        f"- Closed-form structural names disagree with support types on **{len(structural_mismatches)}** causets.",
        f"- Six-type qualitative quotient closes on stages 4->8: **{support_closed}**.",
        f"- The same quotient closes with canonical precursor multiplicities: **{counting_closed}**.",
        f"- Closure census: **{tested_parent_rows}** parent rows, **{tested_canonical_edges}** canonical edges, **{tested_precursor_moves}** precursor moves.",
        "",
        "## One-step intrinsic types", "",
    ]
    for item in one_descriptions:
        lines.append(f"- **{item['type']}**: {', '.join(item['available_births'])}")
    lines.extend(["", "## Stage census", "", "| stage | causets | Q counts | T counts |", "|---:|---:|---|---|"])
    for item in stage_counts:
        q = ", ".join(f"{key}:{value}" for key, value in item["one_step"].items())
        t = ", ".join(f"{key}:{value}" for key, value in item["two_step"].items())
        lines.append(f"| {item['stage']} | {item['causets']} | {q} | {t} |")
    lines.extend(["", "## Two-step types", ""])
    for item in type_descriptions:
        transitions_text = "; ".join(
            f"{edge['birth']} -> {edge['child_type']}"
            for edge in item["defining_row_into_Q"]
        )
        lines.append(
            f"- **{item['type']} -- {item['intrinsic_name']}** (own {','.join(item['own_one_step_types'])}): {transitions_text}"
        )
    lines.extend(["", "## Candidate quotient transition table", ""])
    for item in quotient_table:
        for row_index, row in enumerate(item["rows"]):
            row_text = "; ".join(f"{edge['birth']} -> {edge['child_type']}" for edge in row)
            prefix = item["parent_type"] if row_index == 0 else f"{item['parent_type']} alternative"
            lines.append(f"- **{prefix}**: {row_text}")
        lines.append(
            f"  Multiplicity-sensitive rows inside this type: {item['distinct_counting_rows']}."
        )
    lines.extend([
        "", "## Interpretation", "",
        "The Q labels are exact availability classes, not fitted states.  The T labels are exact two-step support rows into Q.  A closed T table would therefore be a stage-independent qualitative automaton.  Failure of multiplicity closure means that such an automaton is only a finite control layer: the full causet must still carry geometric counting data.",
    ])
    md_path = HERE / "qualitative_support_automaton_result.md"
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({
        "one_step_types": len(one_signatures),
        "direct_mismatches": direct_mismatches,
        "two_step_types_per_stage": {n: len(two_sets[n]) for n in STAGES},
        "identical_two_step_sets": all(two_sets[n] == two_sets[4] for n in STAGES),
        "structural_mismatches": len(structural_mismatches),
        "support_closed": support_closed,
        "counting_closed": counting_closed,
        "tested_parent_rows": tested_parent_rows,
        "tested_canonical_edges": tested_canonical_edges,
        "tested_precursor_moves": tested_precursor_moves,
        "support_row_counts": {key: len(value) for key, value in quotient_rows.items()},
        "counting_row_counts": {key: len(value) for key, value in multiplicity_rows.items()},
        "json": str(json_path),
        "report": str(md_path),
    }, indent=2))


if __name__ == "__main__":
    main()
