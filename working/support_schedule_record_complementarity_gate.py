"""Complementarity for the ternary CST schedule at the actual record algebra.

For two schedule values lambda and lambda', compare:

* V: the coherence multiplier between their controlled Lueders dilations;
* D_record: optimal discrimination using only the published outcome record;
* B_record: the classical root fidelity of those outcome distributions; and
* D_full for pure inputs: optimal discrimination using the complete quantum
  dilation, not merely the published record.

The analytical chain is

    |V| <= B_record,
    B_record^2 + D_record^2 <= 1,

so V^2 + D_record^2 <= 1.  Full-dilation saturation for pure controls is kept
as a tautological Hilbert-space control, not reported as a CST-specific law.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_append_only_coloring_bell_gate as bell  # noqa: E402
import support_bounded_incidence_colored_effect_net_gate as colored  # noqa: E402
import support_coherent_schedule_pointer_gate as pointer  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-10
JSON_PATH = HERE / "support_schedule_record_complementarity_gate.json"
RESULT_PATH = HERE / "support_schedule_record_complementarity_gate_result.md"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def pure_density(vector):
    vector = np.asarray(vector, dtype=complex)
    vector /= np.linalg.norm(vector)
    return np.outer(vector, vector.conj())


def record_distribution(state, effects):
    return np.asarray([
        float(np.real(np.trace(state @ effects[outcome])))
        for outcome in effects
    ])


def pair_row(context, state_name, pure, left, right, visibility, branches, state):
    p_left = record_distribution(state, branches[left])
    p_right = record_distribution(state, branches[right])
    d_record = float(0.5 * np.sum(np.abs(p_left - p_right)))
    b_record = float(np.sum(np.sqrt(np.maximum(p_left, 0.0) * np.maximum(p_right, 0.0))))
    v = float(abs(visibility[left, right]))
    full_d = float(np.sqrt(max(0.0, 1.0 - v * v))) if pure else None
    return {
        "context": context,
        "geometry_state": state_name,
        "pure_input": pure,
        "schedule_pair": (left, right),
        "visibility_V": v,
        "record_distinguishability_D": d_record,
        "record_root_fidelity_B": b_record,
        "V_leq_B_gap": b_record - v,
        "record_fidelity_duality_gap": 1.0 - b_record * b_record - d_record * d_record,
        "record_complementarity_gap": 1.0 - v * v - d_record * d_record,
        "full_dilation_distinguishability_D": full_d,
        "full_dilation_pure_duality_residual": (
            abs(v * v + full_d * full_d - 1.0) if pure else None
        ),
    }


def main():
    bridge = two.bridge_data()["bridge"]
    contexts = {
        "path_010": (colored.path_observables(bridge, 3), (0, 1, 0)),
        "star_012": (colored.star_observables(bridge, 3), (0, 1, 2)),
    }

    rng = np.random.default_rng(20260828)
    coherent = np.ones(81, dtype=complex) / 9.0
    zero = np.zeros(81, dtype=complex)
    zero[0] = 1.0
    random_vectors = []
    for _ in range(3):
        vector = rng.normal(size=81) + 1.0j * rng.normal(size=81)
        random_vectors.append(vector / np.linalg.norm(vector))
    states = {
        "coherent_product": (pure_density(coherent), True),
        "raw_zero_product": (pure_density(zero), True),
        **{
            f"seeded_random_pure_{index}": (pure_density(vector), True)
            for index, vector in enumerate(random_vectors)
        },
        "maximally_mixed": (np.eye(81, dtype=complex) / 81.0, False),
        "generic_product_mixed": (
            quantum.kron_power(two.generic_sigma(), 4), False
        ),
    }

    rows = []
    normalization_residual = 0.0
    for context, (observables, colors) in contexts.items():
        branches = {
            label: bell.branch_effects(observables, colors, 3, label)
            for label in range(3)
        }
        identity = np.eye(81, dtype=complex)
        normalization_residual = max(
            normalization_residual,
            max(pointer.max_abs(sum(effects.values()) - identity) for effects in branches.values()),
        )
        for state_name, (state, pure) in states.items():
            visibility = pointer.schedule_cross_visibility(branches, state)
            for left, right in itertools.combinations(range(3), 2):
                rows.append(pair_row(
                    context, state_name, pure, left, right,
                    visibility, branches, state,
                ))

    coherent_path_rows = [
        row for row in rows
        if row["context"] == "path_010"
        and row["geometry_state"] == "coherent_product"
    ]
    expected_coherent_path = {
        (0, 1): {
            "V": 1.0 / (2.0 * np.sqrt(2.0)),
            "D": 1.0 / np.sqrt(2.0),
            "B": 2.0 * np.sqrt(6.0) / 9.0,
        },
        (0, 2): {
            "V": 0.5,
            "D": 2.0 / 9.0 + np.sqrt(2.0) / 3.0,
            "B": 2.0 / 3.0,
        },
        (1, 2): {
            "V": 1.0 / np.sqrt(2.0),
            "D": np.sqrt(2.0) / 3.0,
            "B": np.sqrt(6.0) / 3.0,
        },
    }
    exact_value_residual = max(
        max(
            abs(row["visibility_V"] - expected_coherent_path[tuple(row["schedule_pair"])]["V"]),
            abs(row["record_distinguishability_D"] - expected_coherent_path[tuple(row["schedule_pair"])]["D"]),
            abs(row["record_root_fidelity_B"] - expected_coherent_path[tuple(row["schedule_pair"])]["B"]),
        )
        for row in coherent_path_rows
    )

    minimum_v_leq_b_gap = min(row["V_leq_B_gap"] for row in rows)
    minimum_record_fidelity_gap = min(row["record_fidelity_duality_gap"] for row in rows)
    minimum_record_complementarity_gap = min(row["record_complementarity_gap"] for row in rows)
    maximum_record_complementarity_gap = max(row["record_complementarity_gap"] for row in rows)
    maximum_full_pure_residual = max(
        row["full_dilation_pure_duality_residual"]
        for row in rows if row["pure_input"]
    )
    minimum_coherent_path_gap = min(
        row["record_complementarity_gap"] for row in coherent_path_rows
    )

    tests = {
        "every_conditional_schedule_instrument_is_normalized": normalization_residual < TOL,
        "coherent_path_values_match_exact_algebraic_numbers": exact_value_residual < 1.0e-8,
        "instrument_visibility_never_exceeds_record_root_fidelity": minimum_v_leq_b_gap > -TOL,
        "classical_record_fidelity_and_TV_obey_duality_bound": minimum_record_fidelity_gap > -TOL,
        "record_algebra_visibility_and_distinguishability_obey_complementarity": minimum_record_complementarity_gap > -TOL,
        "published_record_is_strictly_below_saturation_on_coherent_path": minimum_coherent_path_gap > 0.25,
        "full_quantum_dilation_saturates_for_all_pure_controls": maximum_full_pure_residual < TOL,
        "record_and_full_dilation_distinguishability_are_not_conflated": all(
            row["record_distinguishability_D"]
            < row["full_dilation_distinguishability_D"] - TOL
            for row in rows if row["pure_input"]
        ),
    }

    payload = {
        "experiment": "record-algebra complementarity for the ternary CST schedule",
        "verdict": (
            "STRICT RECORD-ALGEBRA COMPLEMENTARITY PASS / ENGLERT SATURATION "
            "ONLY IN THE FULL DILATION. For every tested schedule pair, support "
            "context, and pure or mixed geometry control, |V|<=B_record and "
            "B_record^2+D_record^2<=1, hence V^2+D_record^2<=1. The published "
            "classical record lies strictly below saturation; on the coherent "
            "path its gaps are 0.375, 0.268882, and 0.277778. Pure controls "
            "saturate V^2+D_full^2=1 only when D_full is allowed to use the "
            "complete quantum Stinespring output. That saturation is a general "
            "pure-state identity, not additional CST dynamics. The CST-specific "
            "content is the derived placement of geometry in the smaller record "
            "algebra and the resulting information deficit."
        ),
        "analytical_theorem": {
            "visibility_bound": "|V| <= B_record by triangle inequality within each published outcome block",
            "classical_bound": "B_record^2 + D_record^2 <= 1",
            "record_complementarity": "V^2 + D_record^2 <= 1",
            "full_pure_control": "D_full=sqrt(1-|V|^2) for the two conditional pure dilation states",
            "scope": "D_record uses only the durable published outcome algebra; D_full additionally reads coherent postmeasurement geometry",
        },
        "coherent_path_exact_values": coherent_path_rows,
        "all_rows": rows,
        "summary": {
            "contexts": list(contexts),
            "geometry_states": list(states),
            "pairwise_rows": len(rows),
            "branch_normalization_residual": normalization_residual,
            "exact_value_residual": exact_value_residual,
            "minimum_V_leq_B_gap": minimum_v_leq_b_gap,
            "minimum_record_fidelity_duality_gap": minimum_record_fidelity_gap,
            "minimum_record_complementarity_gap": minimum_record_complementarity_gap,
            "maximum_record_complementarity_gap": maximum_record_complementarity_gap,
            "maximum_full_pure_saturation_residual": maximum_full_pure_residual,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "the two inequalities prove the record-algebra relation before the finite census"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "D_record and D_full are defined on explicitly different algebras and never interchanged"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN WITH SCOPE", "note": "the Lueders instrument is inherited from the coherent-pointer gate and is not claimed unique"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "both path and symmetric star, five pure controls, and two mixed controls are included"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "the strict record gaps are order one and reported pairwise"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "full-dilation saturation is explicitly identified as the general pure-state identity"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "V>B_record, a negative classical gap, or equality of record and full distinguishability would reject the ledger"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "read_unread_exclusivity_has_quantitative_record_bound": True,
            "published_record_saturates_Englert_relation": False,
            "complete_pure_dilation_saturates_Englert_relation": True,
            "full_dilation_saturation_is_new_CST_dynamics": False,
            "CST_specific_result": "geometry is confined to a strict subalgebra and therefore receives less which-schedule information than exists globally",
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    coherent_table = "\n".join(
        f"| {tuple(row['schedule_pair'])} | {row['visibility_V']:.6f} | {row['record_distinguishability_D']:.6f} | {row['record_root_fidelity_B']:.6f} | {row['record_complementarity_gap']:.6f} | {row['full_dilation_distinguishability_D']:.6f} |"
        for row in coherent_path_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    markdown = rf"""# Record-algebra complementarity gate

## Verdict

**STRICT RECORD-ALGEBRA COMPLEMENTARITY PASS / FULL-DILATION SATURATION
CONTROL.**

For schedule values `i,j`, let `V_ij` be the offdiagonal multiplier of the
controlled Lüders dilation, let `D_record` be the total-variation
distinguishability of the published geometry outcomes, and let `B_record` be
their classical root fidelity.  Then

\[
|V_{{ij}}|\le B_{{\rm record}},\qquad
B_{{\rm record}}^2+D_{{\rm record}}^2\le1,
\]

so

\[
|V_{{ij}}|^2+D_{{\rm record}}^2\le1.
\]

The first inequality is the triangle inequality after resolving the dilation
by published outcome.  The second is the classical fidelity/variation bound.
The finite gate checks `{len(rows)}` rows spanning the asymmetric path, the
symmetric star, five pure controls, and two mixed controls.

## Exact coherent-path values

| pair | `V` | `D_record` | `B_record` | `1-V^2-D_record^2` | `D_full` |
|---|---:|---:|---:|---:|---:|
{coherent_table}

The `1/sqrt(2)` family is exact, but the published record is strictly below
saturation.  Its three gaps are order one.  If the complete coherent
postmeasurement geometry is also available, the two conditional outputs are
pure and

\[
D_{{\rm full}}=\sqrt{{1-|V|^2}}.
\]

Hence `V^2+D_full^2=1` to residual
`{maximum_full_pure_residual:.3e}` for every pure control.  This is the general
two-pure-state identity.  It is not evidence that the classical geometry
record possesses the missing information.

## Physical content

The model-specific theorem is therefore not a new derivation of the abstract
Englert inequality.  It is the placement theorem:

```text
complete quantum dilation   contains the saturating which-schedule information
published geometry record   receives a strict coarse-graining of that information
```

That makes the earlier read/unread exclusivity principle quantitative and
observer-algebra relative.

## Gates

| test | status |
|---|---|
{test_table}
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "rows": len(rows),
        "coherent_path_record_gaps": [row["record_complementarity_gap"] for row in coherent_path_rows],
        "maximum_full_pure_residual": maximum_full_pure_residual,
    }), indent=2))


if __name__ == "__main__":
    main()
