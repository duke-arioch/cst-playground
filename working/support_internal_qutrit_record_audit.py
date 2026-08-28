"""Audit whether the internal qutrit alternatives have a durable record.

This separates three logically different statements:

1. current causal-invariant observables can distinguish raw labels;
2. current append/cap maps decohere the label basis; and
3. an equivariant external pointer could be added to record the labels.

The absence of a current record is not treated as proof of a gauge-singlet
constraint.  That would be a separate Gauss-law postulate.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

import support_quantum_exchangeable_phase_gate as quantum
import support_three_patch_cst_carrier_gate as three


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_internal_qutrit_record_audit.json"
MD_PATH = HERE / "support_internal_qutrit_record_audit_result.md"
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def dephase(matrix):
    return np.diag(np.diag(matrix))


def partial_trace_pointer(matrix):
    reshaped = np.asarray(matrix).reshape(3, 3, 3, 3)
    return np.trace(reshaped, axis1=1, axis2=3)


def channel_choi(channel):
    choi = np.zeros((9, 9), dtype=complex)
    for row in range(3):
        for column in range(3):
            unit = np.zeros((3, 3), dtype=complex)
            unit[row, column] = 1.0
            outer = np.zeros((3, 3), dtype=complex)
            outer[row, column] = 1.0
            choi += np.kron(outer, channel(unit)) / 3.0
    return choi


def partial_transpose_second(matrix):
    return np.asarray(matrix).reshape(3, 3, 3, 3).transpose(
        0, 3, 2, 1
    ).reshape(9, 9)


def twirl(matrix):
    return sum(
        (operator @ matrix @ operator.conj().T
         for operator in quantum.LABEL_OPERATORS),
        np.zeros((3, 3), dtype=complex),
    ) / len(quantum.LABEL_OPERATORS)


def trace_distance(left, right):
    delta = (left - right + (left - right).conj().T) / 2.0
    return float(np.sum(np.abs(np.linalg.eigvalsh(delta))) / 2.0)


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
    p_plus = np.ones((3, 3), dtype=complex) / 3.0
    p_standard = np.eye(3, dtype=complex) - p_plus

    group1 = quantum.canonical_group(1)
    basis1 = three.commutant_basis(group1, dimension=3)
    assert len(basis1) == 2
    plus_projection_residual = max_abs(
        p_plus - quantum.hs_projection(p_plus, basis1)
    )
    standard_projection_residual = max_abs(
        p_standard - quantum.hs_projection(p_standard, basis1)
    )
    assert plus_projection_residual < TOL
    assert standard_projection_residual < TOL

    raw_projectors = []
    raw_rows = []
    for label in range(3):
        projector = np.zeros((3, 3), dtype=complex)
        projector[label, label] = 1.0
        raw_projectors.append(projector)
        invariant_restriction = quantum.hs_projection(projector, basis1)
        commutator = max(
            max_abs(projector @ operator - operator @ projector)
            for operator in quantum.LABEL_OPERATORS
        )
        raw_rows.append({
            "label": label,
            "maximum_causal_commutator": commutator,
            "invariant_restriction_residual_from_I3_over_3": max_abs(
                invariant_restriction - np.eye(3) / 3.0
            ),
        })
        assert commutator > 0.5
        assert raw_rows[-1][
            "invariant_restriction_residual_from_I3_over_3"
        ] < TOL

    # The complete one-top invariant algebra is C P_plus + C P_standard.
    # Its only nonzero proper projections are P_plus and P_standard, of ranks
    # one and two.  Hence no invariant three-outcome orthogonal label record
    # exists without an added reference/pointer system.
    invariant_projection_ranks = [
        int(np.linalg.matrix_rank(p_plus, tol=TOL)),
        int(np.linalg.matrix_rank(p_standard, tol=TOL)),
    ]
    assert invariant_projection_ranks == [1, 2]

    # Equality is a lawful relational read at two and three tops, but it does
    # not distinguish the coherent phase coordinate s.
    basis2 = three.commutant_basis(quantum.canonical_group(2), dimension=9)
    basis3 = three.commutant_basis(quantum.canonical_group(3), dimension=27)
    equality2 = np.zeros((9, 9), dtype=complex)
    equality3 = np.zeros((27, 27), dtype=complex)
    for label in range(3):
        index2 = np.ravel_multi_index((label, label), (3, 3))
        index3 = np.ravel_multi_index((label, label, label), (3, 3, 3))
        equality2[index2, index2] = 1.0
        equality3[index3, index3] = 1.0
    equality2_residual = max_abs(
        equality2 - quantum.hs_projection(equality2, basis2)
    )
    equality3_residual = max_abs(
        equality3 - quantum.hs_projection(equality3, basis3)
    )
    assert equality2_residual < TOL and equality3_residual < TOL
    equality_rows = []
    for s in (0.0, 1.0 / 3.0, 0.71, 1.0):
        sigma = quantum.family_state(s)
        pair = quantum.kron_power(sigma, 2)
        triple = quantum.kron_power(sigma, 3)
        pair_probability = float(np.trace(pair @ equality2).real)
        triple_probability = float(np.trace(triple @ equality3).real)
        equality_rows.append({
            "s": s,
            "pair_equality_probability": pair_probability,
            "triple_equality_probability": triple_probability,
            "P_plus_expectation": float(np.trace(sigma @ p_plus).real),
        })
        assert abs(pair_probability - 1.0 / 3.0) < TOL
        assert abs(triple_probability - 1.0 / 9.0) < TOL

    # Existing qutrit transport is the identity channel.  Its Choi state is
    # maximally entangled (NPT), so the channel is not record/dephase or
    # entanglement breaking.
    sector_state = np.ones(4, dtype=complex) / 2.0
    sector_kernel = np.outer(sector_state, sector_state.conj())
    q_boundary = np.kron(sector_state.conj().reshape(1, 4), np.eye(3))

    def existing_q_channel(matrix):
        return q_boundary @ np.kron(sector_kernel, matrix) @ q_boundary.conj().T

    q_channel_identity_residual = max(
        max_abs(existing_q_channel(unit) - unit)
        for row in range(3)
        for column in range(3)
        for unit in [np.eye(3, dtype=complex)[row:row + 1].T
                     @ np.eye(3, dtype=complex)[column:column + 1]]
    )
    identity_choi = channel_choi(existing_q_channel)
    identity_choi_pt_min = float(np.min(np.linalg.eigvalsh(
        partial_transpose_second(identity_choi)
    )))
    e01 = np.zeros((3, 3), dtype=complex)
    e01[0, 1] = 1.0
    identity_coherence_residual = max_abs(existing_q_channel(e01) - e01)
    assert q_channel_identity_residual < TOL
    assert abs(identity_choi_pt_min + 1.0 / 3.0) < TOL

    # Causal twirling is a lawful invariant conditional expectation, but it
    # measures only the trivial-vs-standard irrep sector.  It preserves s.
    test_matrix = np.asarray([
        [0.4, 0.08 + 0.03j, -0.02j],
        [0.08 - 0.03j, 0.35, 0.04],
        [0.02j, 0.04, 0.25],
    ], dtype=complex)
    test_matrix /= np.trace(test_matrix)
    twirled = twirl(test_matrix)
    twirl_measure_prepare = (
        np.trace(test_matrix @ p_plus) * p_plus
        + np.trace(test_matrix @ p_standard) * p_standard / 2.0
    )
    twirl_formula_residual = max_abs(twirled - twirl_measure_prepare)
    twirl_s_residuals = []
    for s in (0.0, 1.0 / 3.0, 0.71, 1.0):
        sigma = quantum.family_state(s)
        twirl_s_residuals.append(max_abs(twirl(sigma) - sigma))
    assert twirl_formula_residual < TOL
    assert max(twirl_s_residuals) < TOL

    # An orthogonal raw-label pointer is possible and exactly equivariant, but
    # it enlarges the output Hilbert space.  Tracing that new pointer gives the
    # dephasing channel; it is not present in Q=<Omega| tensor I3.
    copy_isometry = np.zeros((9, 3), dtype=complex)
    for label in range(3):
        copy_isometry[3 * label + label, label] = 1.0
    copy_isometry_residual = max_abs(
        copy_isometry.conj().T @ copy_isometry - np.eye(3)
    )
    copy_covariance_residual = max(
        max_abs(
            np.kron(operator, operator) @ copy_isometry
            - copy_isometry @ operator
        )
        for operator in quantum.LABEL_OPERATORS
    )
    copied = copy_isometry @ test_matrix @ copy_isometry.conj().T
    copied_reduced = partial_trace_pointer(copied)
    copy_dephasing_residual = max_abs(copied_reduced - dephase(test_matrix))
    assert copy_isometry_residual < TOL
    assert copy_covariance_residual < TOL
    assert copy_dephasing_residual < TOL

    dephasing_choi = channel_choi(dephase)
    dephasing_choi_pt_min = float(np.min(np.linalg.eigvalsh(
        partial_transpose_second(dephasing_choi)
    )))
    assert dephasing_choi_pt_min > -TOL

    # Applying the record channel to the coherent internal cone produces the
    # maximally mixed endpoint, but this requires the new pointer factor.
    sigma_coherent = quantum.family_state(1.0)
    recorded_from_coherent = partial_trace_pointer(
        copy_isometry @ sigma_coherent @ copy_isometry.conj().T
    )
    record_endpoint_residual = max_abs(
        recorded_from_coherent - np.eye(3) / 3.0
    )
    endpoint_distance = trace_distance(
        sigma_coherent, recorded_from_coherent
    )
    assert record_endpoint_residual < TOL
    assert abs(endpoint_distance - 2.0 / 3.0) < TOL

    with (HERE / "support_boundary_Q_cross_context_gate.json").open() as handle:
        boundary = json.load(handle)
    with (HERE / "support_relational_pair_anchor_gate.json").open() as handle:
        anchor = json.load(handle)
    with (HERE / "support_completed_carrier_commutant_gate.json").open() as handle:
        completed = json.load(handle)
    assert boundary["marked_support_data"]["sectors"] == ["F", "P", "Q", "R"]
    assert not anchor["summary"]["current_Q_raw_retains_sector"]
    assert completed["reachability"][
        "Kt_sector_internal_factorization_residual"
    ] < TOL

    result = {
        "experiment": "internal qutrit durable-record audit",
        "verdict": (
            "the current invariant algebra has no three-outcome raw-label "
            "record and existing Q/caps transport qutrit coherence; an exact "
            "equivariant copy-to-pointer record exists only after adding a new "
            "output factor, while absence of that record does not itself impose "
            "the gauge-singlet s=1 sector"
        ),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "A1=C plus C and the channel Choi states decide the audit"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "raw projectors are controls; P_plus and equality are invariant"},
            {"check": "3. Smuggled assumptions", "status": "FLAG CAUGHT",
             "note": "no-record is not identified with gauge-singlet projection"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "all channels are compared covariantly through Choi/isometry invariants"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "identity Choi NPT is -1/3 and pointer recording changes s=1 to s=1/3"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "missing environment/pointer explains the absence of dephasing"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "an existing invariant three-label PVM or EB Q channel would reverse the conclusion"},
        ],
        "one_top_invariant_algebra": {
            "dimension": len(basis1),
            "wedderburn": "C P_trivial + C P_standard",
            "minimal_projection_ranks": invariant_projection_ranks,
            "P_trivial_projection_residual": plus_projection_residual,
            "P_standard_projection_residual": standard_projection_residual,
            "raw_label_projectors": raw_rows,
            "invariant_three_outcome_label_PVM_exists": False,
            "maximum_invariant_orthogonal_nonzero_outcomes": 2,
        },
        "lawful_relational_equality_reads": {
            "pair_projection_residual": equality2_residual,
            "triple_projection_residual": equality3_residual,
            "phase_rows": equality_rows,
            "distinguish_s": False,
        },
        "current_transport": {
            "qutrit_channel": "identity",
            "Q_induced_channel_identity_residual": q_channel_identity_residual,
            "identity_choi_partial_transpose_minimum": identity_choi_pt_min,
            "identity_channel_entanglement_breaking": False,
            "offdiagonal_matrix_unit_transmission_residual": identity_coherence_residual,
            "Kt_cap_internal_factorization_residual": completed["reachability"][
                "Kt_sector_internal_factorization_residual"
            ],
            "history_record_sectors": boundary["marked_support_data"]["sectors"],
            "history_record_is_internal_label_record": False,
            "top_provenance_sector_retained_by_Q": anchor["summary"][
                "current_Q_raw_retains_sector"
            ],
        },
        "causal_twirl": {
            "formula": (
                "T(rho)=Tr(P_trivial rho)P_trivial + "
                "Tr(P_standard rho)P_standard/2"
            ),
            "measure_prepare_formula_residual": twirl_formula_residual,
            "is_entanglement_breaking_irrep_measurement": True,
            "sigma_s_fixed_point_residuals": twirl_s_residuals,
            "selects_s": False,
            "raw_basis_projectors_all_restrict_to_I3_over_3": True,
        },
        "new_equivariant_pointer_control": {
            "isometry": "V_copy |a> = |a>_system tensor |a>_record",
            "isometry_residual": copy_isometry_residual,
            "S3_covariance_residual": copy_covariance_residual,
            "trace_record_equals_dephasing_residual": copy_dephasing_residual,
            "dephasing_choi_partial_transpose_minimum": dephasing_choi_pt_min,
            "coherent_s1_to_recorded_s1_over_3_residual": record_endpoint_residual,
            "single_qutrit_endpoint_trace_distance": endpoint_distance,
            "exists_mathematically": True,
            "exists_in_current_Q_cap_output": False,
            "adding_pointer_is_new_durable_record_law": True,
        },
        "symmetry_interpretation": {
            "current_rule": "causal S3 covariance / invariant observable commutant",
            "current_rule_is_singlet_Hilbert_quotient": False,
            "evidence": (
                "the physical invariant algebra contains both P_trivial and "
                "P_standard sectors, and positive states with s=0 are admitted"
            ),
            "Gauss_singlet_projection_would_select_s": 1.0,
            "Gauss_singlet_projection_is_currently_derived": False,
        },
        "decision": {
            "existing_durable_raw_label_record": False,
            "existing_maps_dephase_internal_labels": False,
            "lawful_relational_equality_record_exists": True,
            "relational_equality_record_selects_s": False,
            "equivariant_raw_label_pointer_can_be_added": True,
            "adding_pointer_is_new_law": True,
            "absence_of_pointer_proves_gauge_redundancy": False,
            "recorded_endpoint_s_one_third_derived": False,
            "coherent_singlet_endpoint_s_one_derived": False,
            "remaining_foundational_fork": (
                "global/reference symmetry with retained pointer versus closed-"
                "universe Gauss singlet, with current covariance theory between them"
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2) + "\n")

    md = fr"""# Internal-qutrit durable-record audit

## Verdict

**No existing lawful register records the three raw qutrit labels, and no
existing append/cap map dephases them.  But this does not yet make the labels
gauge redundancy.**

The one-top causal-invariant algebra is exactly

\[
 \mathcal A_1=\mathbb C P_+\oplus\mathbb C P_\perp.
\]

Its two minimal projections have ranks one and two.  Every named-label
projector `|a><a|` fails causal invariance and restricts to `I3/3`.  Therefore
there is no invariant three-outcome PVM capable of recording `a=0,1,2` in the
current output algebra.

## What is physically readable

Pair and triple equality are exact invariant observables, with algebra
projection residuals `{equality2_residual:.3e}` and
`{equality3_residual:.3e}`.  But every state in the unbroken family `sigma_s`
has

```text
Pr(X1=X2)=1/3,   Pr(X1=X2=X3)=1/9,
```

for all `s`.  Relational equality is a lawful record of classical alignment;
it is not a record of the coherent phase coordinate.

## What the present channel does

The certified history-cone contraction, `K_t`, and caps induce the identity
channel on the internal qutrit.  Its normalized Choi state has partial-
transpose minimum `{identity_choi_pt_min:.6f}=-1/3`, so it is decisively not
entanglement breaking.  Off-diagonal matrix units are transmitted exactly.

Causal twirling does not solve the selection problem either.  It is the
two-outcome irrep measurement

\[
 \mathcal T(\rho)=\operatorname{{Tr}}(P_+\rho)P_+
 +\operatorname{{Tr}}(P_\perp\rho){{P_\perp\over2}},
\]

and fixes every `sigma_s`.  It removes the named label frame while preserving
the invariant coordinate `s`.

The existing retained history sectors record `F/P/Q/R`, not internal label
value.  The three-state top-provenance anchor records which full top was
newborn, and the present `Q` quotients even that sector.  Neither is the
missing three-label environment.

## A record is possible, but new

The copy isometry

\[
 V_{{\rm copy}}|a\rangle=|a\rangle_{{\rm system}}|a\rangle_{{\rm record}}
\]

is exactly `S3`-equivariant, with covariance residual
`{copy_covariance_residual:.3e}`.  Tracing the new pointer gives computational
dephasing exactly.  Applied to the coherent cone it changes `s=1` into
`s=1/3`; their one-qutrit trace distance is `2/3`.

So recording is not forbidden by covariance.  It requires adding a durable
pointer factor and a copy interaction that current `Q` and caps do not have.

## The remaining fork

The present theory implements covariance and the invariant observable
commutant.  That is weaker than either endpoint interpretation:

```text
global/reference symmetry + durable pointer -> recorded/dephased branch
closed-universe Gauss singlet               -> coherent P+ branch
current covariance theory                   -> admits both sectors
```

The absence of a pointer does not derive a Gauss constraint.  Conversely, the
mathematical existence of an equivariant pointer does not add it to the
growth law.  Thus neither `s=1/3` nor `s=1` is selected by this audit.

The next genuinely foundational gate is whether cap/refoliation naturality in
a closed causet demands the singlet Hilbert-space quotient, rather than the
larger invariant commutant used so far.  That is now the only route to `s=1`
that could still be a theorem rather than a boundary-state preference.

No new record or Gauss-law axiom was installed.
"""
    MD_PATH.write_text(md)
    print(json.dumps(serializable(result), indent=2))


if __name__ == "__main__":
    main()
