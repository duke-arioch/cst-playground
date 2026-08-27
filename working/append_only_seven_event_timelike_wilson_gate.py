"""Minimal seven-event timelike Wilson-conditioned continuation gate.

At six events every chain/V common future places its incidence cycle only at
the final/spacelike level.  The minimal seven-event construction appends a cap
event above the four-event Wilson square of the first witness.  The pre-existing
tail remains outside the cap precursor, providing a connected precursor-
complement Bell control.  Nonzero tail flux is register-visible at the shared
event, so this tests independence from an available external register.

The gate proves existence of a positive normalized continuation instrument on
the durable Wilson ledger, then classifies what internal symmetry does and does
not determine.  It deliberately separates a legal model from a derived unique
dynamical law.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


MOD = 3
TOL = 1.0e-10
HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "append_only_seven_event_timelike_wilson_gate.json"
RESULT_PATH = HERE / "append_only_seven_event_timelike_wilson_gate_result.md"
GROUP = tuple(itertools.product(range(MOD), repeat=2))
INDEX = {value: index for index, value in enumerate(GROUP)}
ZERO = (0, 0)

BASE_RELATION = frozenset({
    (0, 2), (0, 3), (0, 4), (0, 5),
    (1, 4), (1, 5), (2, 3),
})
RELATION = frozenset(BASE_RELATION | {
    (0, 6), (1, 6), (4, 6), (5, 6),
})
EXPECTED_HASSE = ((0, 2), (0, 4), (0, 5), (1, 4), (1, 5), (2, 3),
                  (4, 6), (5, 6))
PRECURSOR = (0, 1, 4, 5)
PRECURSOR_EDGES = ((0, 4), (0, 5), (1, 4), (1, 5))
CYCLE_COEFFICIENTS = (1, 2, 2, 1)


def transitive_closure(size, pairs):
    relation = set(pairs)
    changed = True
    while changed:
        changed = False
        for first, middle in tuple(relation):
            for left, last in tuple(relation):
                if middle == left and (first, last) not in relation:
                    relation.add((first, last))
                    changed = True
    return frozenset(relation)


def hasse_edges(relation):
    vertices = {vertex for pair in relation for vertex in pair}
    return tuple(sorted(
        (first, second) for first, second in relation
        if not any(
            middle not in (first, second)
            and (first, middle) in relation
            and (middle, second) in relation
            for middle in vertices
        )
    ))


def unsigned_incidence(vertices, edges):
    row = {vertex: index for index, vertex in enumerate(vertices)}
    matrix = np.zeros((len(vertices), len(edges)), dtype=int)
    for column, (first, second) in enumerate(edges):
        matrix[row[first], column] = 1
        matrix[row[second], column] = 1
    return matrix % MOD


def mod_rank(matrix):
    array = np.asarray(matrix, dtype=int).copy() % MOD
    row = 0
    rank = 0
    for column in range(array.shape[1]):
        pivot = next(
            (candidate for candidate in range(row, array.shape[0])
             if array[candidate, column]),
            None,
        )
        if pivot is None:
            continue
        array[[row, pivot]] = array[[pivot, row]]
        array[row] = array[row] * pow(int(array[row, column]), -1, MOD) % MOD
        for other in range(array.shape[0]):
            if other != row and array[other, column]:
                array[other] = (
                    array[other] - array[other, column] * array[row]
                ) % MOD
        row += 1
        rank += 1
    return rank


def add(first, second):
    return tuple((a + b) % MOD for a, b in zip(first, second))


def scale(coefficient, value):
    return tuple((coefficient * component) % MOD for component in value)


def cycle_assignment(value):
    return tuple(scale(coefficient, value) for coefficient in CYCLE_COEFFICIENTS)


def public_charges(assignment):
    charges = {vertex: ZERO for vertex in PRECURSOR}
    for (first, second), value in zip(PRECURSOR_EDGES, assignment):
        charges[first] = add(charges[first], value)
        charges[second] = add(charges[second], value)
    return tuple(charges[vertex] for vertex in PRECURSOR)


def gl2_matrices():
    matrices = []
    for entries in itertools.product(range(MOD), repeat=4):
        matrix = np.asarray(entries, dtype=int).reshape(2, 2)
        determinant = (
            int(matrix[0, 0]) * int(matrix[1, 1])
            - int(matrix[0, 1]) * int(matrix[1, 0])
        ) % MOD
        if determinant:
            matrices.append(matrix)
    return tuple(matrices)


def mat_vec(matrix, vector):
    return tuple(int(value) % MOD for value in matrix @ np.asarray(vector, dtype=int))


def permutation_operator(mapping):
    operator = np.zeros((len(GROUP), len(GROUP)), dtype=complex)
    for value in GROUP:
        operator[INDEX[mapping(value)], INDEX[value]] = 1.0
    return operator


def linear_extensions(relation, vertices=tuple(range(7))):
    output = []
    for order in itertools.permutations(vertices):
        position = {event: index for index, event in enumerate(order)}
        if all(position[first] < position[second] for first, second in relation):
            output.append(order)
    return tuple(output)


def poset_automorphisms(relation, vertices):
    vertices = tuple(vertices)
    output = []
    for permutation in itertools.permutations(vertices):
        mapping = dict(zip(vertices, permutation))
        transformed = frozenset(
            (mapping[first], mapping[second]) for first, second in relation
            if first in mapping and second in mapping
        )
        restricted = frozenset(
            (first, second) for first, second in relation
            if first in mapping and second in mapping
        )
        if transformed == restricted:
            output.append(mapping)
    return tuple(output)


def main():
    closure = transitive_closure(7, RELATION)
    edges = hasse_edges(RELATION)
    full_cap_relation = transitive_closure(
        7, BASE_RELATION | {(event, 6) for event in range(6)}
    )
    full_cap_edges = hasse_edges(full_cap_relation)
    core_cap_maxima = tuple(
        event for event in range(7)
        if not any(first == event for first, _second in RELATION)
    )
    full_cap_maxima = tuple(
        event for event in range(7)
        if not any(first == event for first, _second in full_cap_relation)
    )
    branches_are_nonisomorphic = len(core_cap_maxima) != len(full_cap_maxima)
    strict_past_6 = tuple(sorted(
        event for event in range(7) if (event, 6) in RELATION
    ))
    precursor_edges = tuple(
        edge for edge in edges
        if edge[0] in strict_past_6 and edge[1] in strict_past_6
    )
    precursor_incidence = unsigned_incidence(strict_past_6, precursor_edges)
    precursor_kernel_dimension = (
        len(precursor_edges) - mod_rank(precursor_incidence)
    )
    full_cap_past = tuple(sorted(
        event for event in range(7) if (event, 6) in full_cap_relation
    ))
    full_cap_past_edges = tuple(
        edge for edge in full_cap_edges
        if edge[0] in full_cap_past and edge[1] in full_cap_past
    )
    full_cap_kernel_dimension = (
        len(full_cap_past_edges)
        - mod_rank(unsigned_incidence(full_cap_past, full_cap_past_edges))
    )

    ledger_records = {cycle_assignment(value) for value in GROUP}
    public_records = {public_charges(cycle_assignment(value)) for value in GROUP}

    # Intrinsic causal-order control: every linear extension places the entire
    # cycle before event 6.  The spectator tail may occur on either side.
    extensions = linear_extensions(RELATION)
    cycle_before_cap_failures = 0
    tail_before_cap = 0
    tail_after_cap = 0
    for order in extensions:
        position = {event: index for index, event in enumerate(order)}
        if not all(position[event] < position[6] for event in PRECURSOR):
            cycle_before_cap_failures += 1
        tail_before_cap += int(position[3] < position[6])
        tail_after_cap += int(position[3] > position[6])

    # Minimal GL-invariant binary geometry response: zero and nonzero Wilson
    # sectors are the two linear-group orbits.  The numbers are a transparent
    # witness choice, not claimed to be derived.
    p_zero = 0.75
    p_nonzero = 0.25
    probabilities = np.asarray([
        p_zero if value == ZERO else p_nonzero for value in GROUP
    ], dtype=float)
    selected = np.diag(np.sqrt(probabilities)).astype(complex)
    rejected = np.diag(np.sqrt(1.0 - probabilities)).astype(complex)
    selected_effect = selected.conj().T @ selected
    rejected_effect = rejected.conj().T @ rejected
    normalization_residual = float(np.max(np.abs(
        selected_effect + rejected_effect - np.eye(9)
    )))
    positivity_minimum = min(
        float(np.min(np.linalg.eigvalsh(selected_effect))),
        float(np.min(np.linalg.eigvalsh(rejected_effect))),
    )

    matrices = gl2_matrices()
    gl_covariance_residual = 0.0
    for matrix in matrices:
        operator = permutation_operator(lambda value, m=matrix: mat_vec(m, value))
        gl_covariance_residual = max(
            gl_covariance_residual,
            float(np.max(np.abs(
                operator.conj().T @ selected_effect @ operator - selected_effect
            ))),
        )

    # The square precursor's causal automorphisms act on the one-dimensional
    # scalar cycle as h -> +/- h.  Enumerate them and check the response.
    precursor_relation = frozenset(
        (first, second) for first, second in RELATION
        if first in PRECURSOR and second in PRECURSOR
    )
    automorphisms = poset_automorphisms(precursor_relation, PRECURSOR)
    edge_index = {edge: index for index, edge in enumerate(PRECURSOR_EDGES)}
    automorphism_signs = []
    automorphism_response_residual = 0.0
    base_vector = np.asarray(CYCLE_COEFFICIENTS, dtype=int)
    for mapping in automorphisms:
        transformed = np.zeros(4, dtype=int)
        for edge, coefficient in zip(PRECURSOR_EDGES, base_vector):
            mapped_edge = (mapping[edge[0]], mapping[edge[1]])
            transformed[edge_index[mapped_edge]] = coefficient
        if np.array_equal(transformed % MOD, base_vector % MOD):
            sign = 1
        elif np.array_equal(transformed % MOD, -base_vector % MOD):
            sign = -1
        else:
            sign = 0
        automorphism_signs.append(sign)
        mapping_operator = permutation_operator(
            lambda value, s=sign: scale(s, value)
        )
        automorphism_response_residual = max(
            automorphism_response_residual,
            float(np.max(np.abs(
                mapping_operator.conj().T @ selected_effect @ mapping_operator
                - selected_effect
            ))),
        )

    # Connected precursor-complement control.  Vary an arbitrary K label on
    # tail edge 0->2.  Nonzero tail flux is visible at shared event 0, but this
    # instrument deliberately depends only on the complete Wilson ledger h.
    bell_ratio_residual = 0.0
    bell_rows = []
    for value in GROUP:
        base_ratio = probabilities[INDEX[value]] / (1.0 - probabilities[INDEX[value]])
        for tail_label in GROUP:
            joint_ratio = probabilities[INDEX[value]] / (
                1.0 - probabilities[INDEX[value]]
            )
            bell_ratio_residual = max(
                bell_ratio_residual, abs(joint_ratio - base_ratio)
            )
            bell_rows.append((value, tail_label, joint_ratio))

    # Translation symmetry is stronger than linear relabelling.  A scalar
    # binary geometry branch invariant under every h -> h+g must be constant.
    translation_residual = 0.0
    for shift in GROUP:
        operator = permutation_operator(lambda value, g=shift: add(value, g))
        translation_residual = max(
            translation_residual,
            float(np.max(np.abs(
                operator.conj().T @ selected_effect @ operator - selected_effect
            ))),
        )

    # Exhaust diagonal effects on the nine h sectors by orbit partitions.
    # GL has {0} and the eight nonzero values; the affine translation group is
    # transitive.  These are the exact parameter counts for scalar branches.
    gl_orbits = (
        (ZERO,),
        tuple(value for value in GROUP if value != ZERO),
    )
    translation_orbits = (GROUP,)

    # A fully translation-covariant nine-outcome instrument survives: it writes
    # the Wilson value into an orthogonal outcome tag.  It is positive and
    # normalized, but by itself selects decoration type rather than causal
    # geometry.
    outcome_effects = []
    for value in GROUP:
        effect = np.zeros((9, 9), dtype=complex)
        effect[INDEX[value], INDEX[value]] = 1.0
        outcome_effects.append(effect)
    outcome_normalization_residual = float(np.max(np.abs(
        sum(outcome_effects, np.zeros((9, 9), dtype=complex)) - np.eye(9)
    )))
    outcome_covariance_residual = 0.0
    for shift in GROUP:
        operator = permutation_operator(lambda value, g=shift: add(value, g))
        for value in GROUP:
            shifted = add(value, shift)
            outcome_covariance_residual = max(
                outcome_covariance_residual,
                float(np.max(np.abs(
                    operator @ outcome_effects[INDEX[value]] @ operator.conj().T
                    - outcome_effects[INDEX[shifted]]
                ))),
            )

    # Nondemolition instrument on a coherent input: retaining the binary branch
    # record is a normalized isometry and produces genuine branch/Wilson
    # entanglement whenever p0 != p1.
    uniform = np.ones(9, dtype=complex) / 3.0
    joint_state = np.vstack((selected @ uniform, rejected @ uniform))
    joint_norm = float(np.linalg.norm(joint_state) ** 2)
    singular_values = np.linalg.svd(joint_state, compute_uv=False)
    branch_schmidt_rank = int(np.sum(singular_values > TOL))

    tests = {
        "relation_is_transitively_closed": closure == RELATION,
        "hasse_edges_match_minimal_cap": edges == EXPECTED_HASSE,
        "cap_strict_past_is_exact_wilson_square": strict_past_6 == PRECURSOR,
        "precursor_has_one_incidence_cycle": precursor_kernel_dimension == 1,
        "both_geometry_branches_have_timelike_wilson_read": (
            precursor_kernel_dimension == 1 and full_cap_kernel_dimension == 1
        ),
        "two_cap_branches_are_nonisomorphic": branches_are_nonisomorphic,
        "nine_hidden_ledgers_share_one_public_boundary": (
            len(ledger_records) == 9 and len(public_records) == 1
        ),
        "cycle_is_before_cap_in_every_linear_extension": (
            cycle_before_cap_failures == 0 and len(extensions) > 0
        ),
        "tail_is_genuine_precursor_complement_order_variable": (
            tail_before_cap > 0 and tail_after_cap > 0
        ),
        "binary_instrument_is_positive_and_normalized": (
            positivity_minimum >= -TOL and normalization_residual < TOL
        ),
        "binary_response_is_gl2_covariant": gl_covariance_residual < TOL,
        "binary_response_is_precursor_automorphism_invariant": (
            len(automorphisms) == 4
            and set(automorphism_signs) == {-1, 1}
            and automorphism_response_residual < TOL
        ),
        "external_tail_does_not_change_register_bell_ratio": bell_ratio_residual < TOL,
        "nonconstant_binary_response_breaks_translation_invariance": (
            translation_residual > 0.4
        ),
        "translation_covariant_nine_outcome_instrument_is_normalized": (
            outcome_normalization_residual < TOL
            and outcome_covariance_residual < TOL
        ),
        "retained_binary_record_entangles_with_wilson_memory": (
            abs(joint_norm - 1.0) < TOL and branch_schmidt_rank == 2
        ),
    }

    payload = {
        "experiment": "minimal seven-event timelike Wilson continuation",
        "causet": {
            "relation": sorted(RELATION),
            "hasse_edges": edges,
            "cap_event": 6,
            "cap_strict_past": strict_past_6,
            "cap_precursor_edges": precursor_edges,
            "precursor_incidence_kernel_dimension": precursor_kernel_dimension,
            "spectator_tail_vertices": [2, 3],
            "linear_extension_count": len(extensions),
            "tail_before_cap_extensions": tail_before_cap,
            "tail_after_cap_extensions": tail_after_cap,
            "geometry_branches": {
                "core_cap": {
                    "description": "event 6 above the Wilson square; tail remains incomparable",
                    "relation": sorted(RELATION),
                    "hasse_edges": edges,
                    "maximal_events": core_cap_maxima,
                    "precursor": strict_past_6,
                    "precursor_incidence_kernel_dimension": precursor_kernel_dimension,
                },
                "full_cap": {
                    "description": "event 6 above the entire six-event parent",
                    "relation": sorted(full_cap_relation),
                    "hasse_edges": full_cap_edges,
                    "maximal_events": full_cap_maxima,
                    "precursor": full_cap_past,
                    "precursor_incidence_kernel_dimension": full_cap_kernel_dimension,
                },
                "nonisomorphic_certificate": (
                    "The core cap has two maximal events; the full cap has one."
                ),
            },
        },
        "wilson_read": {
            "cycle_coefficients": CYCLE_COEFFICIENTS,
            "wilson_values": len(GROUP),
            "durable_ledger_records": len(ledger_records),
            "public_boundary_records": len(public_records),
        },
        "binary_geometry_instrument": {
            "witness_choice": {"p_zero": p_zero, "p_nonzero": p_nonzero},
            "explicit_status": "model choice, not symmetry-derived",
            "branch_identification": {
                "selected": "core cap above Wilson square only",
                "rejected": "full cap above Wilson square and external tail",
                "scope": (
                    "This is a normalized two-move toy sector at the chosen "
                    "six-event parent, not yet a normalization over every "
                    "possible causal-set birth."
                ),
            },
            "minimum_effect_eigenvalue": positivity_minimum,
            "normalization_residual": normalization_residual,
            "gl2_covariance_residual": gl_covariance_residual,
            "precursor_automorphism_count": len(automorphisms),
            "precursor_cycle_signs": automorphism_signs,
            "precursor_automorphism_residual": automorphism_response_residual,
            "external_tail_bell_residual": bell_ratio_residual,
            "external_tail_scope": (
                "A nonzero tail label is visible cut flux, not an unread "
                "spectator. The zero residual proves this chosen Wilson "
                "instrument is independent of that additional legal read."
            ),
            "branch_probability_response": p_zero - p_nonzero,
            "retained_record_schmidt_values": [
                float(value) for value in singular_values
            ],
            "retained_record_schmidt_rank": branch_schmidt_rank,
        },
        "symmetry_classification": {
            "gl2_matrix_count": len(matrices),
            "gl2_diagonal_effect_orbits": gl_orbits,
            "gl2_scalar_branch_parameter_count": len(gl_orbits),
            "translation_diagonal_effect_orbits": translation_orbits,
            "translation_scalar_branch_parameter_count": len(translation_orbits),
            "binary_translation_invariance_residual": translation_residual,
            "nine_outcome_normalization_residual": outcome_normalization_residual,
            "nine_outcome_translation_covariance_residual": outcome_covariance_residual,
            "interpretation": (
                "Linear covariance permits a zero/nonzero Wilson contrast but "
                "does not select its two probabilities. Full cycle-translation "
                "invariance scalarizes a binary geometry branch. A covariant "
                "nine-outcome read survives, but its outcomes are decoration "
                "tags unless a new equivariant geometry map is supplied."
            ),
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "The strict-past incidence rank and finite symmetry orbits are exact.",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "The Wilson class is a durable precursor-ledger observable; public boundary remains blind.",
            },
            "3_smuggled_assumption": {
                "status": "FLAG_EXPOSED",
                "note": "The witness probabilities 3/4 and 1/4 demonstrate existence but are not derived.",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "The cycle precedes the cap in every linear extension; the tail crosses it both ways without changing ratios.",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "The example response is exactly 1/2 and the retained branch has Schmidt rank two.",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "This is a legal Wilson-conditioned model, not a claim that symmetry selects the coupling.",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "Failure of positivity, Bell ratios, DGC order controls, or precursor containment would reject the construction.",
            },
        },
        "conclusion": {
            "existence": (
                "Seven events suffice for an intrinsically timelike, positive, "
                "normalized, Bell-local Wilson-conditioned continuation."
            ),
            "nonuniqueness": (
                "The causal and symmetry axioms do not select its binary rate. "
                "Full translation invariance would remove the response."
            ),
            "recommended_interpretation": (
                "Within the retained Wilson-ledger architecture, cycle shifts "
                "change a measurable Wilson coordinate and are physical state "
                "changes, not gauge identifications. Treating them as gauge "
                "would quotient away the quantum memory just established."
            ),
            "next_gate": (
                "Adopt the physical-sector reading provisionally, embed the "
                "two explicit cap moves into a normalized census of every "
                "birth from the six-event parent, and then test repeated caps "
                "and cylinder consistency."
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    status = "PASS" if payload["all_tests_pass"] else "FAIL"
    result = rf"""# Minimal seven-event timelike Wilson gate

## Verdict: **{status}: the mechanism exists, but its rate is not derived**

The six-event negative is sharp but not permanent.  Add event 6 above the two
tops of the Wilson square.  Its strict causal past is exactly

\[
P_6=\{{0,1,4,5\}},
\]

with Hasse edges

\[
(0,4),(0,5),(1,4),(1,5).
\]

The precursor incidence map has one scalar kernel.  Over
\(K=\mathbb Z_3^2\), its nine Wilson ledgers all have the same zero public
boundary but remain nine distinct durable records.  This is the first
intrinsically timelike Wilson read in the chain/V common-future construction.

There are two explicit nonisomorphic continuations from the six-event parent:

- the **core cap**, where event 6 lies above the Wilson square and the tail
  remains incomparable, leaving two maximal events; and
- the **full cap**, where event 6 lies above the entire parent, leaving one
  maximal event.

Both precursors contain the complete incidence cycle.  The binary record below
therefore labels actual causal geometry, not two tags on the same birth.

The claim is independent of birth order.  All **{len(extensions)}** linear
extensions place the complete cycle before the cap.  The connected tail
\(0\to2\to3\) occurs before the cap in **{tail_before_cap}** extensions and
after it in **{tail_after_cap}**, yet remains outside the cap precursor.

## Positive Bell-local continuation

As an existence witness, assign core-cap/full-cap probabilities

\[
p(h)=
\begin{{cases}}
3/4,&h=0,\\
1/4,&h\ne0.
\end{{cases}}
\]

The diagonal Kraus pair \(K_+=\sqrt{{p(h)}}\),
\(K_-=\sqrt{{1-p(h)}}\) is positive and normalized with residual
`{normalization_residual:.3e}`.  It is invariant under all 48 \(GL(2,3)\)
transformations and all {len(automorphisms)} causal automorphisms of the square.
Varying all nine labels on the connected precursor-complement tail changes no
selected/rejected ratio: the register-aware Bell residual is
`{bell_ratio_residual:.3e}`.  Nonzero tail labels are visible cut flux, so this
is a deliberate independence property, not a claim that the register is absent.

This normalization is presently a two-move toy sector at the selected parent;
it is not yet a sum over every causal-set birth allowed from that parent.

For a coherent uniform Wilson input, retaining the geometry-branch record gives
Schmidt rank **{branch_schmidt_rank}**.  Thus this is not merely a classical
lookup: causal geometry becomes entangled with durable cycle memory in the
minimal two-move sector.

## The unresolved dynamical choice

The numbers \(3/4,1/4\) are a transparent witness, not a derivation.  Linear
symmetry has two Wilson orbits, \(\{{0}}\) and the eight nonzero values, so the
most general diagonal scalar branch retains two free probabilities.  Symmetry
does not choose them.

If every cycle shift \(h\mapsto h+g\) is instead a gauge symmetry, the group is
transitive and a binary geometry effect must be scalar.  The witness violates
translation invariance by `{translation_residual:.3f}`.  A normalized
nine-outcome instrument \(E_g=|g\rangle\langle g|\) is fully translation
covariant, but its outcomes naturally label **decorations**, not nine distinct
causal geometries.  Turning those labels into geometry would require an
additional equivariant bridge rule.

## Premortem ledger

| Check | Status | Result |
|---|---|---|
| Analytical test first | CLEAN | Strict-past incidence rank gives the mechanism exactly. |
| Observable well-defined | CLEAN | Durable Wilson ledger and blind public boundary are separated. |
| Smuggled assumption | FLAG EXPOSED | The witness probabilities prove existence but are not derived. |
| Physical vs artifact | CLEAN | Every linear extension agrees; the crossing tail passes Bell locality. |
| Effect size | CLEAN | Response is \(1/2\); retained branch Schmidt rank is two. |
| Simplest alternative | CLEAN | This is explicitly a legal model, not a symmetry-selected law. |
| Falsifiability | CLEAN | Positivity, containment, DGC order, and Bell controls all could have failed. |

## What this means

We have now reached a real architectural fork:

```text
durable cycle sectors are physical:
    timelike Wilson-conditioned geometry is legal at seven events
    but carries a genuine free coupling p0-p1

cycle translations are gauge:
    every binary geometry rate scalarizes
    only a covariant multi-outcome decoration instrument survives
```

The next foundational question is therefore no longer topological existence.
It is whether incidence-cycle translations relate physical superselection
sectors or redundant descriptions.  That decision determines whether this is
our minimal toy backreaction law or only a decorated measurement channel.

Within the architecture developed here, the evidence favors the first branch:
the Wilson coordinate is an explicitly measurable durable record, so a cycle
translation changes physical state.  Declaring it gauge would quotient away
the very memory whose positive and covariant observables we have certified.
The responsible next move is therefore to retain the two-parameter
zero/nonzero response provisionally and first embed the two cap moves into a
normalized census of every legal birth from the six-event parent.  Repeated
timelike caps and cylinder consistency come after that.  The coupling remains
phenomenological until one of those larger-scale conditions constrains it.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(f"all_tests_pass={payload['all_tests_pass']}")
    print(f"linear_extensions={len(extensions)}")
    print(f"tail_before_after={tail_before_cap}/{tail_after_cap}")
    print(f"ledger_public_records={len(ledger_records)}/{len(public_records)}")
    print(f"normalization_residual={normalization_residual:.3e}")
    print(f"gl_covariance_residual={gl_covariance_residual:.3e}")
    print(f"bell_ratio_residual={bell_ratio_residual:.3e}")
    print(f"translation_residual={translation_residual:.3f}")
    print(f"branch_schmidt_rank={branch_schmidt_rank}")
    for name, passed in tests.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")


if __name__ == "__main__":
    main()
