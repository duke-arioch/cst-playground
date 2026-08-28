"""Does the certified cone completion select the internal qutrit phase?

The cross-context boundary cone is a state on history/shape multiplicity and
its coisometry is <Omega| tensor I_3.  This gate tests the load-bearing
question exposed by the quantum-exchangeable phase classification: whether
that cone fixes s in

    sigma_s = s P_trivial + (1-s) P_standard / 2.

It also constructs, but keeps separate, the two natural extra lifts:
recorded internal labels (s=1/3) and a coherent positive internal cone (s=1).
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

import support_AFG_collective_evaluation_state_gate as collective
import support_boundary_Q_cross_context_gate as boundary
import support_quantum_exchangeable_phase_gate as quantum
import support_three_patch_cst_carrier_gate as three


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_cone_internal_state_selection_gate.json"
MD_PATH = HERE / "support_cone_internal_state_selection_gate_result.md"
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def density(vector):
    vector = np.asarray(vector, dtype=complex)
    return np.outer(vector, vector.conj())


def normalize_density(matrix):
    trace = np.trace(matrix)
    if abs(trace) < TOL:
        raise AssertionError("zero-probability conditioned state")
    return matrix / trace


def internal_s(sigma):
    p_plus = np.ones((3, 3), dtype=complex) / 3.0
    return float(np.trace(sigma @ p_plus).real)


def partial_trace_tail(matrix, top_dimension=27, tail_dimension=8):
    reshaped = np.asarray(matrix).reshape(
        top_dimension, tail_dimension, top_dimension, tail_dimension
    )
    return np.trace(reshaped, axis1=1, axis2=3)


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def main():
    evaluation = boundary.cone_evaluation()
    sector_state = np.asarray(evaluation["sector_state"], dtype=complex)
    history_state = np.asarray(evaluation["history_state"], dtype=complex)
    assert sector_state.shape == (4,)
    assert history_state.shape == (24,)

    # Reconstruct the certified boundary coisometry exactly as used by the
    # cross-context gate.  It pairs the sector cone and acts identically on
    # the common internal qutrit.
    q = np.kron(sector_state.conj().reshape(1, 4), np.eye(3))
    q_residual = max_abs(q @ q.conj().T - np.eye(3))
    assert q_residual < TOL

    coherent_history_kernel = density(sector_state)
    recorded_history_kernel = np.eye(4, dtype=complex) / 4.0

    contraction_rows = []
    for visibility in (0.0, 0.5, 1.0):
        history_kernel = (
            (1.0 - visibility) * recorded_history_kernel
            + visibility * coherent_history_kernel
        )
        for name, s in (
            ("standard", 0.0),
            ("maximally_mixed", 1.0 / 3.0),
            ("coherent_uniform", 1.0),
            ("generic", 0.71),
        ):
            sigma = quantum.family_state(s)
            joint = np.kron(history_kernel, sigma)
            unnormalized = q @ joint @ q.conj().T
            probability = float(np.trace(unnormalized).real)
            conditioned = normalize_density(unnormalized)
            residual = max_abs(conditioned - sigma)
            contraction_rows.append({
                "history_visibility": visibility,
                "internal_state": name,
                "input_s": s,
                "contraction_probability": probability,
                "output_s": internal_s(conditioned),
                "conditioned_state_residual": residual,
            })
            assert residual < TOL

    # The history visibility changes the success scalar, never the normalized
    # internal state: <Omega|K_t|Omega> sigma.
    probability_formula_rows = []
    for visibility in (0.0, 0.5, 1.0):
        expected = (1.0 - visibility) / 4.0 + visibility
        observed = next(
            row["contraction_probability"] for row in contraction_rows
            if row["history_visibility"] == visibility
        )
        probability_formula_rows.append({
            "history_visibility": visibility,
            "observed": observed,
            "expected_(1-t)/4+t": expected,
            "residual": abs(observed - expected),
        })
        assert abs(observed - expected) < TOL

    # Two extra internal lifts.  Both are compatible with the history cone,
    # but neither is supplied by it.
    sigma_recorded = np.eye(3, dtype=complex) / 3.0
    sigma_coherent = np.ones((3, 3), dtype=complex) / 3.0
    assert abs(internal_s(sigma_recorded) - 1.0 / 3.0) < TOL
    assert abs(internal_s(sigma_coherent) - 1.0) < TOL

    _, _, _, top_basis = collective.groups_and_basis()
    recorded_three = quantum.kron_power(sigma_recorded, 3)
    coherent_three = quantum.kron_power(sigma_coherent, 3)
    recorded_projection_residual = max_abs(
        recorded_three - quantum.hs_projection(recorded_three, top_basis)
    )
    coherent_projection_residual = max_abs(
        coherent_three - quantum.hs_projection(coherent_three, top_basis)
    )
    trace_distance = quantum.trace_distance(recorded_three, coherent_three)
    assert recorded_projection_residual < TOL
    assert coherent_projection_residual < TOL
    assert abs(trace_distance - 26.0 / 27.0) < TOL

    # Reconstruct the two full 216-carrier proposals.  The positive cone
    # factorizes across top and P/Q/R factors and restricts to s=1.  Uniform
    # resolved-label recording restricts to s=1/3.
    full_dimension = math.prod(three.DIMS)
    assert full_dimension == 216
    full_cone_vector = np.ones(full_dimension, dtype=complex) / math.sqrt(
        full_dimension
    )
    full_cone = density(full_cone_vector)
    full_recorded = np.eye(full_dimension, dtype=complex) / full_dimension
    cone_top = partial_trace_tail(full_cone)
    recorded_top = partial_trace_tail(full_recorded)
    full_cone_top_residual = max_abs(cone_top - coherent_three)
    full_recorded_top_residual = max_abs(recorded_top - recorded_three)
    assert full_cone_top_residual < TOL
    assert full_recorded_top_residual < TOL

    # Positive, S3-invariant internal fixed-diagonal completions form the
    # segment from recorded to coherent.  Identifying its visibility with the
    # history visibility would be an extra law.
    internal_segment = []
    for visibility in (0.0, 0.25, 0.5, 0.75, 1.0):
        sigma = (
            (1.0 - visibility) * sigma_recorded
            + visibility * sigma_coherent
        )
        s = internal_s(sigma)
        minimum = float(np.min(np.linalg.eigvalsh(sigma)))
        off_diagonal = float(sigma[0, 1].real)
        internal_segment.append({
            "internal_visibility": visibility,
            "s": s,
            "expected_s_(1+2v)/3": (1.0 + 2.0 * visibility) / 3.0,
            "minimum_eigenvalue": minimum,
            "off_diagonal": off_diagonal,
            "uniform_diagonal_residual": max_abs(
                np.diag(sigma).real - np.ones(3) / 3.0
            ),
        })
        assert minimum > -TOL
        assert abs(s - (1.0 + 2.0 * visibility) / 3.0) < TOL

    with (HERE / "support_boundary_Q_cross_context_gate.json").open() as handle:
        boundary_result = json.load(handle)
    with (HERE / "support_completed_carrier_commutant_gate.json").open() as handle:
        completed = json.load(handle)
    phase_zero = boundary_result["phase_controls"][0]
    cap = completed["reachability"]
    assert phase_zero["maximum_growth_square_residual"] < TOL
    assert cap["Kt_sector_internal_factorization_residual"] < TOL
    assert cap["maximum_conditioned_internal_state_residual"] < TOL

    result = {
        "experiment": "cone completion versus internal qutrit phase selection",
        "verdict": (
            "the certified cone completion fixes history coherence but acts as "
            "identity on the internal qutrit, so it selects neither s=1/3 nor "
            "s=1; those arise from distinct additional record-policy lifts"
        ),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "the tensor factorization <Omega| tensor I3 decides the question"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "s=Tr(sigma P_trivial) is causal-label invariant"},
            {"check": "3. Smuggled assumptions", "status": "FLAG CAUGHT",
             "note": "extending history coherence to internal labels is not part of the certified cone map"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "all visibility and phase-state controls use normalized density operators"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "s=1/3 and s=1 differ by three-top trace distance 26/27"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "a free internal boundary state explains the factorization exactly"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "any normalized contraction changing sigma would falsify nonselection"},
        ],
        "certified_history_cone": {
            "sector_dimension": 4,
            "history_dimension": 24,
            "Q_formula": "<Omega_sector| tensor I3",
            "Q_coisometry_residual": q_residual,
            "contraction_rows": contraction_rows,
            "probability_formula_rows": probability_formula_rows,
            "maximum_conditioned_internal_state_residual": max(
                row["conditioned_state_residual"] for row in contraction_rows
            ),
        },
        "extra_internal_lifts": {
            "recorded_resolved_labels": {
                "sigma": "I3/3",
                "s": internal_s(sigma_recorded),
                "three_top_algebra_projection_residual": recorded_projection_residual,
            },
            "coherent_positive_internal_cone": {
                "sigma": "|+><+|",
                "s": internal_s(sigma_coherent),
                "three_top_algebra_projection_residual": coherent_projection_residual,
            },
            "three_top_trace_distance": trace_distance,
            "full_216_cone_restricts_to_coherent_residual": full_cone_top_residual,
            "full_216_uniform_record_restricts_to_recorded_residual": (
                full_recorded_top_residual
            ),
            "positive_fixed_diagonal_internal_segment": internal_segment,
            "history_and_internal_visibility_identification_is_derived": False,
        },
        "inherited_composition_cap_checks": {
            "Q_growth_square_residual": phase_zero[
                "maximum_growth_square_residual"
            ],
            "Kt_sector_internal_factorization_residual": cap[
                "Kt_sector_internal_factorization_residual"
            ],
            "conditioned_cap_internal_state_residual": cap[
                "maximum_conditioned_internal_state_residual"
            ],
            "consequence": "both internal lifts and every sigma_s are transported",
        },
        "decision": {
            "certified_history_cone_selects_internal_s": False,
            "certified_history_cone_outcome": "neither",
            "full_positive_internal_cone_would_select_s": 1.0,
            "recorded_internal_labels_would_select_s": 1.0 / 3.0,
            "either_internal_lift_is_existing_Q_cap_compatible": True,
            "reflection_positivity_selects_between_internal_lifts": False,
            "remaining_datum": (
                "whether internal decoration alternatives are coherently "
                "summed, retained as records, or completed by another sigma"
            ),
            "new_state_axiom_installed": False,
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n")

    md = fr"""# Cone completion and internal-state selection gate

## Verdict

**The certified cone completion selects neither `s=1/3` nor `s=1`.**

The reason is exact and structural.  The cross-context cone lives in the
four-dimensional history/shape multiplicity space, while its qutrit boundary
map is

\[
 Q=\langle\Omega_{{\rm history}}|\otimes I_3.
\]

For every history visibility `t` and every internal density matrix `sigma`,

\[
 Q(K_t\otimes\sigma)Q^*
 =\langle\Omega|K_t|\Omega\rangle\,\sigma.
\]

After normalization the output is exactly `sigma`.  Twelve controls covering
`t=0,1/2,1` and `s=0,1/3,0.71,1` give maximum conditioned-state residual
`{max(row['conditioned_state_residual'] for row in contraction_rows):.3e}`.
The visibility changes only the contraction probability,
`(1-t)/4+t`.

## Where the two familiar states actually come from

There are two natural but additional lifts of the history cone:

| internal record policy | one-qutrit state | `s` | three-top state |
|---|---|---:|---|
| resolved labels retained/dephased | `I3/3` | `1/3` | `I27/27` |
| internal alternatives coherently summed | `|+><+|` | `1` | `|+>^tensor3` |

Their three-top trace distance is exactly `26/27`.  The full 216-carrier
positive cone restricts to the coherent state with residual
`{full_cone_top_residual:.3e}`; the uniform resolved-label mixture restricts
to the recorded state with residual `{full_recorded_top_residual:.3e}`.
So both proposals are mathematically natural, but they encode different
internal record policies.

More generally, positive fixed-diagonal internal completions include

\[
 \sigma_v=(1-v){{I_3\over3}}+v|+\rangle\langle+|,
 \qquad s={{1+2v\over3}},\quad 0\le v\le1.
\]

Identifying this internal visibility `v` with the independently defined
history visibility `t` would be a new coupling law.  Reflection positivity of
the history kernel does not make that identification and does not select a
point of the internal segment.

## Composition and caps

The inherited cross-context growth square still closes exactly.  The
certified `K_t` and cap operations factor as identity on the internal carrier,
with conditioned-state residual
`{cap['maximum_conditioned_internal_state_residual']:.3e}`.  Therefore both
`s=1/3`, `s=1`, and every other `sigma` are equally compatible with the
existing append/cap architecture.

## Decision

The constructive cone result must now be stated with its factor labels:

```text
derived: normalized coherent evaluation of history multiplicity
free:    internal qutrit evaluation state / record policy
```

Calling the full positive carrier cone "grown from nothing" chooses `s=1`.
Calling resolved decoration alternatives records chooses `s=1/3`.  Neither
choice follows from the already-certified history cone.  The remaining
Hartle--Hawking-like datum is precisely whether internal alternatives are
summed coherently, recorded, or assigned another positive state.

No new state axiom was installed.
"""
    MD_PATH.write_text(md)
    print(json.dumps(serializable(result), indent=2))


if __name__ == "__main__":
    main()
