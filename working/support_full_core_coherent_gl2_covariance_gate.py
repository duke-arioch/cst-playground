"""Exact GL(2,3)-covariance gate for the C57 tensor-square carrier.

The C57 direct full-core candidate has character set C x C, where C is the
four-character scalar K_(2,4) branch simplex.  A projective unitary
intertwiner for an internal decoration basis change can exist only when the
transformed character set is a common translate of C x C.  This gate exhausts
all 48 GL(2,3) matrices and all possible projective translations exactly.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_full_core_coherent_gl2_covariance_gate.json"
REPORT_PATH = HERE / "support_full_core_coherent_gl2_covariance_gate_result.md"
MOD = 3

SCALAR_CHARACTERS = (
    (1, 1, 1),
    (0, 1, 1),
    (0, 0, 1),
    (0, 0, 0),
)
TENSOR_CHARACTERS = frozenset(
    (first, second)
    for first in SCALAR_CHARACTERS
    for second in SCALAR_CHARACTERS
)


def determinant(matrix):
    return (matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]) % MOD


def gl2():
    return tuple(
        ((a, b), (c, d))
        for a, b, c, d in itertools.product(range(MOD), repeat=4)
        if (a * d - b * c) % MOD
    )


def inverse_transpose(matrix):
    a, b = matrix[0]
    c, d = matrix[1]
    inverse_det = pow(determinant(matrix), -1, MOD)
    inverse = (
        ((inverse_det * d) % MOD, (-inverse_det * b) % MOD),
        ((-inverse_det * c) % MOD, (inverse_det * a) % MOD),
    )
    return (
        (inverse[0][0], inverse[1][0]),
        (inverse[0][1], inverse[1][1]),
    )


def vector_linear(left, first, right, second):
    return tuple((left * x + right * y) % MOD for x, y in zip(first, second))


def transform_character(matrix, character):
    first, second = character
    return (
        vector_linear(matrix[0][0], first, matrix[0][1], second),
        vector_linear(matrix[1][0], first, matrix[1][1], second),
    )


def translate_character(character, shift):
    return tuple(
        tuple((x + y) % MOD for x, y in zip(component, displacement))
        for component, displacement in zip(character, shift)
    )


def negate_character(character):
    return tuple(tuple((-value) % MOD for value in component) for component in character)


def projective_match(matrix):
    dual = inverse_transpose(matrix)
    transformed = frozenset(
        transform_character(dual, character) for character in TENSOR_CHARACTERS
    )

    # Since zero belongs to the transformed set, any successful translate
    # S+t=T has t=-s for one of the 16 original characters.  These candidates
    # are exhaustive; no scan over all 729 ambient translations is needed.
    best_overlap = -1
    best_shifts = []
    exact_shifts = []
    for anchor in TENSOR_CHARACTERS:
        shift = negate_character(anchor)
        translated = frozenset(
            translate_character(character, shift)
            for character in TENSOR_CHARACTERS
        )
        overlap = len(transformed & translated)
        if overlap > best_overlap:
            best_overlap = overlap
            best_shifts = [shift]
        elif overlap == best_overlap:
            best_shifts.append(shift)
        if transformed == translated:
            exact_shifts.append(shift)
    return {
        "matrix": matrix,
        "dual_matrix": dual,
        "passes": bool(exact_shifts),
        "exact_shifts": tuple(exact_shifts),
        "best_overlap": best_overlap,
        "best_overlap_fraction": f"{best_overlap}/16",
        "best_shifts": tuple(best_shifts),
    }


def mod_rank(vectors):
    matrix = [list(vector) for vector in vectors]
    row = 0
    columns = len(matrix[0]) if matrix else 0
    for column in range(columns):
        pivot = next(
            (index for index in range(row, len(matrix)) if matrix[index][column] % MOD),
            None,
        )
        if pivot is None:
            continue
        matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
        inverse = pow(matrix[row][column] % MOD, -1, MOD)
        matrix[row] = [(inverse * value) % MOD for value in matrix[row]]
        for index in range(len(matrix)):
            if index == row or matrix[index][column] % MOD == 0:
                continue
            factor = matrix[index][column] % MOD
            matrix[index] = [
                (left - factor * right) % MOD
                for left, right in zip(matrix[index], matrix[row])
            ]
        row += 1
    return row


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def main():
    matrices = gl2()
    audits = tuple(projective_match(matrix) for matrix in matrices)
    passing = tuple(audit for audit in audits if audit["passes"])
    failing = tuple(audit for audit in audits if not audit["passes"])

    identity = ((1, 0), (0, 1))
    exchange = ((0, 1), (1, 0))
    shear = ((1, 1), (0, 1))
    negation = ((2, 0), (0, 1))
    lookup = {audit["matrix"]: audit for audit in audits}

    flattened = tuple(
        first + second for first, second in TENSOR_CHARACTERS
    )
    character_rank = mod_rank(flattened)
    overlap_histogram = dict(sorted(Counter(
        audit["best_overlap"] for audit in audits
    ).items()))

    decisions = {
        "GL2_has_48_elements": len(matrices) == 48,
        "tensor_candidate_has_16_distinct_one_dimensional_weights": (
            len(TENSOR_CHARACTERS) == 16
        ),
        "tensor_candidate_character_span_is_faithful_rank_six": character_rank == 6,
        "only_identity_and_component_exchange_close_projectively": (
            len(passing) == 2
            and {audit["matrix"] for audit in passing} == {identity, exchange}
        ),
        "all_other_46_internal_basis_changes_fail": len(failing) == 46,
        "elementary_shear_fails": not lookup[shear]["passes"],
        "single_component_negation_fails": not lookup[negation]["passes"],
        "C57_tensor_square_is_an_intrinsic_full_core_carrier": False,
        "C57_center_quotient_is_GL2_canonical": False,
        "the_failure_proves_no_GL2_covariant_coherent_carrier_exists": False,
    }
    expected_false = {
        "C57_tensor_square_is_an_intrinsic_full_core_carrier",
        "C57_center_quotient_is_GL2_canonical",
        "the_failure_proves_no_GL2_covariant_coherent_carrier_exists",
    }
    all_tests_pass = all(
        (not value) if key in expected_false else value
        for key, value in decisions.items()
    )

    premortem = [
        {"check": "1. Analytical test first", "status": "CLEAN", "note": "For an Abelian holonomy representation with distinct one-dimensional weights, covariance is exactly projective closure of the character set; all 48 finite cases are checked symbolically."},
        {"check": "2. Observable well-defined", "status": "CLEAN", "note": "Projective character-set closure is invariant under carrier basis changes and common character translations, so the obstruction is not a coordinate residual."},
        {"check": "3. Smuggled assumptions", "status": "FLAG", "note": "C57 promoted the coordinate tensor split of F3^2 to a candidate full-core carrier. Full decoration-basis covariance rejects that promotion; C57 survives only relative to a chosen internal frame."},
        {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "The result is an exact weight-multiplicity obstruction, independent of outcome ordering, numerical diagonalization, Kraus choice, or tolerance."},
        {"check": "5. Effect size", "status": "CLEAN", "note": "This is not a small defect: 46 of 48 internal chart changes have no projective intertwiner at all."},
        {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The failure is attributed to a preferred component frame in C x C, not to deep quantum-gravity dynamics or failure of coherent archives generally."},
        {"check": "7. Falsifiability", "status": "CLEAN", "note": "One projective translate closing the character set for the displayed shear, or any stabilizer larger than {identity,exchange}, would falsify the obstruction."},
    ]

    payload = {
        "title": "Full-core coherent GL(2,3) covariance obstruction gate",
        "status": "exact finite representation obstruction; C57 premise flagged",
        "candidate": {
            "scalar_character_set": SCALAR_CHARACTERS,
            "tensor_character_count": len(TENSOR_CHARACTERS),
            "ambient_dual_dimension": 6,
            "character_span_rank": character_rank,
            "interpretation": "C x C is faithful as an Abelian holonomy representation but chooses two coordinate axes and scalar branch simplices inside the F3^2 decoration.",
        },
        "covariance_audit": {
            "group": "GL(2,3) acting contragrediently on the two decoration components",
            "group_order": len(matrices),
            "projective_stabilizer_order": len(passing),
            "passing_matrices": tuple(audit["matrix"] for audit in passing),
            "passing_shifts": tuple(audit["exact_shifts"] for audit in passing),
            "failing_matrices": len(failing),
            "best_overlap_histogram": overlap_histogram,
            "elementary_shear_control": lookup[shear],
            "single_component_negation_control": lookup[negation],
            "proof": "Distinct Abelian characters have one-dimensional weight spaces. Any projective unitary intertwiner must therefore permute the transformed weights into one common translate of the original weight set. Because transformed zero forces the translate to be the negative of an original weight, the 16 tested shifts are exhaustive for each GL2 matrix.",
        },
        "consequence_for_C57": {
            "retained": "the S4 and strict-refoliation classification is valid for a supplied decoration-component frame",
            "withdrawn": "the description of M4 tensor M4 or its four-sector center as an intrinsic full-F3^2 coherent carrier/interface",
            "not_implied": "no-go for all GL2-covariant coherent carriers; the regular 729-character carrier is an immediate existence upper bound",
            "next_design_problem": "resolved subsequently by D55/C58: intrinsic minimum 24, frame-preserving minimum 241",
        },
        "premortem": premortem,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )

    report = f"""# Full-core coherent `GL(2,3)` covariance gate

> **Subsequent D55/C58 resolution.** The minimum intrinsic joint-covariant
> carrier has 24 characters and an Abelian five-sector commutant; preserving
> the complete old tensor frame instead requires 241 characters.

## Decision

**THE C57 `M4 tensor M4` CARRIER IS NOT AN INTRINSIC FULL-CORE CARRIER.**

The 16 tensor-product character rays are faithful—they span all six dual
holonomy directions—but full decoration-basis covariance is much stronger
than faithfulness. Of the 48 internal `GL(2,3)` transformations, only two
preserve the character set even up to a common projective character shift:

```text
identity,
exchange of the two chosen F3 components.
```

All other 46 transformations fail. The best-overlap histogram is
`{overlap_histogram}`. In particular, both the elementary shear
`((1,1),(0,1))` and a sign change of one component fail.

## Why this is an exact obstruction

The full holonomy group is Abelian and the 16 carrier weights are distinct.
Every weight space is therefore one-dimensional. A unitary intertwining an
internal basis change must permute the transformed characters into the
original set, possibly after one common character translation corresponding
to an overall projective phase.

Because zero is among the transformed characters, any successful translation
must be the negative of one of the 16 original characters. The gate exhausts
those 16 possibilities for every one of the 48 matrices using exact `F3`
arithmetic. No numerical tolerance or chosen Kraus completion enters.

## Correction to C57

C57 remains a correct conditional theorem **after a decoration-component
frame has been supplied**. Relative to that frame, its noncommutative
`S4` commutant, strict-refoliation obstruction, and informative center quotient
are valid.

What must be withdrawn is the stronger interpretation that `M4 tensor M4`
or its four-sector center is intrinsic to the full `F3^2` decoration. The
tensor product selected coordinate axes and scalar branch simplices that the
existing `GL(2,3)` chart principle does not preserve.

This does not prove that coherent full-core carriers are impossible. The
regular carrier on all 729 characters is an immediate covariant upper bound.
The unresolved problem is the smallest character multiset closed jointly
under internal `GL(2,3)` and causal `S4`, and the invariant/refoliating algebra
on that corrected carrier.

## Premortem verdict

Check 3 is **FLAGGED**: the direct tensor split was a modelling decision that
cannot be promoted to intrinsic physics. In accordance with the stopping
rule, the gate records the correction and does not silently build or adopt an
enlarged carrier. The other six checks are clean.

Reproduce with:

```text
python working/support_full_core_coherent_gl2_covariance_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print(json.dumps(serializable({
        "GL2_order": len(matrices),
        "projective_stabilizer_order": len(passing),
        "passing_matrices": tuple(audit["matrix"] for audit in passing),
        "failing_matrices": len(failing),
        "best_overlap_histogram": overlap_histogram,
        "shear_best_overlap": lookup[shear]["best_overlap_fraction"],
        "negation_best_overlap": lookup[negation]["best_overlap_fraction"],
        "premortem_flag": premortem[2],
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
