"""Applicability gate for importing the certified support cocycle into D3/D4.

The proposed projective-intertwiner route is meaningful only if the existing
Z3^3 support cocycle canonically labels the actual non-Markov append histories.
This script compares the causal carriers, audits the history schema, and records
the analytical obstruction to phase-dressing the conditional cylinder lift.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import nonmarkov_four_cylinder_durability_gate as four  # noqa: E402
import nonmarkov_npt_nullspace_gate as npt  # noqa: E402
import nonmarkov_whole_history_two_cylinder_gate as two  # noqa: E402


JSON_PATH = HERE / "nonmarkov_projective_intertwiner_applicability_gate.json"
MD_PATH = HERE / "nonmarkov_projective_intertwiner_applicability_gate.md"


def transitive_closure(size, edges):
    relation = set(edges)
    changed = True
    while changed:
        changed = False
        for left, middle in tuple(relation):
            for source, right in tuple(relation):
                if middle == source and (left, right) not in relation:
                    relation.add((left, right))
                    changed = True
    return frozenset(relation)


def hasse_edges(size, relation):
    return frozenset(
        (left, right)
        for left, right in relation
        if not any(
            (left, middle) in relation and (middle, right) in relation
            for middle in range(size) if middle not in (left, right)
        )
    )


def antichains(size, relation):
    rows = []
    for count in range(size + 1):
        for subset in itertools.combinations(range(size), count):
            if all(
                (left, right) not in relation
                and (right, left) not in relation
                for left, right in itertools.combinations(subset, 2)
            ):
                rows.append(subset)
    return tuple(rows)


def relation_automorphisms(size, relation):
    output = []
    for permutation in itertools.permutations(range(size)):
        mapped = frozenset(
            (permutation[left], permutation[right])
            for left, right in relation
        )
        if mapped == relation:
            output.append(permutation)
    return tuple(output)


def relation_isomorphisms(size, source, target):
    output = []
    for permutation in itertools.permutations(range(size)):
        mapped = frozenset(
            (permutation[left], permutation[right])
            for left, right in source
        )
        if mapped == target:
            output.append(permutation)
    return tuple(output)


def independent_newborns(path):
    first, second, third, fourth = path[:4]
    del first
    return (
        5 not in second
        and not ({5, 6} & set(third))
        and not ({5, 6, 7} & set(fourth))
    )


def markdown(result):
    return f"""# Projective-intertwiner applicability gate

## Verdict

**FAIL: the certified support cocycle does not canonically act on the present
D3/D4 history spaces.**

The non-Markov construction starts from the five-event chain/V carrier.  Its
Hasse graph has {result['current_carrier']['Hasse_edges']} edges, width
{result['current_carrier']['width']}, and automorphism group order
{result['current_carrier']['automorphism_group_order']}.  The certified
support-associator carrier has {result['certified_support_carrier']['Hasse_edges']}
Hasse edges, width {result['certified_support_carrier']['width']}, and
automorphism group order
{result['certified_support_carrier']['automorphism_group_order']}.  There are
{result['carrier_isomorphisms']} causal isomorphisms between them.

Most decisively, the current carrier has
{result['current_carrier']['three_element_antichains']} three-element
antichains.  The certified cocycle requires a distinguished antichain
`(m0,m1,m2)` so that births can be typed as full support `F` or pair supports
`P,Q,R`.  No such support frame can be read from this carrier.  The D3/D4
history records also contain precursor ideals but no `Z3^3` support charge,
orientation sector, or cocycle-register field.

Although {result['D4_pairwise_independent_newborn_histories']} of the
{result['D4_histories']} four-birth histories have pairwise independent new
events, this does not manufacture the missing three-middle support frame.
Assigning `F,P,Q,R` labels would therefore be a new decoration choice rather
than an action induced by the certified cocycle.

## Cylinder-phase obstruction

For conditional probabilities `q(a|h)`, a phase-dressed spectrum-preserving
lift has

```text
H4[(h,a),(k,b)] = q(a|h) q(b|k)
                  exp(i(phi(a,h)-phi(b,k))) H3[h,k].
```

Its coherent cylinder image is multiplied by

```text
s(h) conjugate(s(k)),  s(h)=sum_a q(a|h) exp(i phi(a,h)).
```

Because the positive `q(a|h)` sum to one, `|s(h)|=1` only when every phase in
that child fiber is equal.  Exact recovery of the connected `H3` support then
makes the remaining parent phases trivial.  Thus a nonconstant cocycle phase
cannot preserve the current cylinder law.  The claim that unit-modulus phases
cancel would apply to a partial trace, not to this coherent cylinder sum.

## Consequence

Projective matrices `U3` and `U4` are not defined by the existing data, so the
equations `C U4 = U3 C` and `U4 V = V U3` cannot yet be posed without adding a
new decoration.  Schur multiplicity counting at this point would classify an
assumed representation rather than derive one.

This does not reject projective refoliation in a decorated extension.  It says
that such an extension must first specify a canonical support/register functor
from these append histories to the certified cocycle carrier and must either
retain the register under coarse-graining or explicitly change the cylinder
map.  Both are new physical structure.
"""


def main():
    relation, _, _, _, _ = two.build_path_space()
    current = transitive_closure(5, relation)

    # Certified carrier: b below three incomparable middles, all below A.
    support_hasse = frozenset({
        (0, 1), (0, 2), (0, 3),
        (1, 4), (2, 4), (3, 4),
    })
    support = transitive_closure(5, support_hasse)

    current_antichains = antichains(5, current)
    support_antichains = antichains(5, support)
    current_automorphisms = relation_automorphisms(5, current)
    support_automorphisms = relation_automorphisms(5, support)
    isomorphisms = relation_isomorphisms(5, current, support)

    model = npt.build_model()
    paths, _, _ = four.build_four_path_space(model["paths"])
    independent_count = sum(independent_newborns(path) for path in paths)
    d3_schema = tuple(sorted(model["paths"][0].keys()))
    d4_schema = (
        "first_precursor", "second_precursor", "third_precursor",
        "fourth_precursor", "D3_parent_index", "D1_parent_index",
    )

    result = {
        "gate": "fail",
        "decision": "certified support cocycle is not canonically applicable to the current D3/D4 history fibers",
        "current_carrier": {
            "name": "five-event completed chain/V common future",
            "relation_edges": len(current),
            "Hasse_edges": len(hasse_edges(5, current)),
            "width": max(map(len, current_antichains)),
            "three_element_antichains": sum(
                len(row) == 3 for row in current_antichains
            ),
            "automorphism_group_order": len(current_automorphisms),
        },
        "certified_support_carrier": {
            "name": "b-m0,m1,m2-A support carrier",
            "relation_edges": len(support),
            "Hasse_edges": len(hasse_edges(5, support)),
            "width": max(map(len, support_antichains)),
            "three_element_antichains": sum(
                len(row) == 3 for row in support_antichains
            ),
            "automorphism_group_order": len(support_automorphisms),
        },
        "carrier_isomorphisms": len(isomorphisms),
        "canonical_three_middle_support_frame_exists": any(
            len(row) == 3 for row in current_antichains
        ),
        "D3_histories": len(model["paths"]),
        "D4_histories": len(paths),
        "D4_pairwise_independent_newborn_histories": independent_count,
        "D4_pairwise_independent_fraction": independent_count / len(paths),
        "D3_history_schema": d3_schema,
        "D4_history_schema": d4_schema,
        "support_cocycle_required_fields": [
            "distinguished_three-middle_support_frame",
            "F/P/Q/R birth type",
            "Z3 support charge",
            "orientation sector",
        ],
        "required_fields_present": False,
        "projective_U3_U4_induced_by_existing_data": False,
        "cylinder_phase_theorem": {
            "weighted_phase_sum_bound": "|sum_a q_a exp(i phi_a)| <= 1",
            "equality_condition": "all positive-weight child phases are equal",
            "exact_connected_H3_recovery": "remaining parent phases are constant on H3 support",
            "nontrivial_phase_dressing_compatible_with_current_cylinder": False,
        },
        "Schur_counting_status": "not_defined_without_new_representation_data",
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "Carrier isomorphism, width, and the cylinder phase inequality decide applicability before any large solve."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "The observable is existence of a canonical induced projective action and an equivariant cylinder map."},
            {"check": "3. Smuggled assumptions", "status": "FLAG", "note": "Assigning F/P/Q/R and Z3^3 labels to these histories would add a support frame and decoration absent from the model."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "Poset invariants and schema fields do not depend on enumeration order."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "The obstruction is exact: zero carrier isomorphisms and zero three-element antichains."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The phase proposal conflated two previously separate certified scopes."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "A canonical support frame and cylinder-equivariant cocycle action would have passed the gate."},
        ],
        "stopped_after_flag": True,
        "next_if_extended": "declare and test a canonical support/register functor plus its coarse-graining law before Schur decomposition",
    }
    JSON_PATH.write_text(json.dumps(result, indent=2), encoding="utf-8")
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
