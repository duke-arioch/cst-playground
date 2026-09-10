"""Two-birth DGC curvature gate for the actual decorated-CST mark law.

The symmetric endpoint-kernel theorem (D41) assumes an iid newborn type law
mu(phi).  This gate substitutes the existing charge-conditioned one-edge law
P(phi|q), without changing it, and asks whether two spacelike births from a
shared charged predecessor commute.

For birth marks phi and psi the two sequential weights are

    A(q;phi,psi) = P(phi|q) P(psi|q+phi),
    B(q;phi,psi) = P(psi|q) P(phi|q+psi).

Three nested questions are separated deliberately:

1. A symmetric D41 endpoint factor cancels between the two orders, so the
   direct join requires A=B.
2. A fixed, possibly asymmetric endpoint factor n(phi,psi) can compensate
   only if B/A is independent of q for every ordered mark pair.
3. A q-dependent compensator always exists locally.  We exhibit a bounded
   Barker-like witness only to demonstrate what new law would be required;
   it is not selected or adopted.

This is a finite obstruction test, not a modification of the programme.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth


TOLERANCE = 1.0e-10
SOURCE = HERE / "chain_cp_archive_bridge_gate.json"
JSON_OUTPUT = HERE / "support_context_dependent_mark_dgc_curvature_gate.json"
REPORT_OUTPUT = HERE / "support_context_dependent_mark_dgc_curvature_gate_result.md"


def element_record(index):
    return {"index": int(index), "element": list(joint.ELEMENTS[index])}


def main():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    profiles = np.asarray(
        source["mark_law"]["chain_growth_probability_profiles"], dtype=float
    )
    group = joint.GROUP
    order = group.order

    if profiles.shape != (order, order):
        raise AssertionError(f"expected a {order}x{order} conditional law")
    if np.min(profiles) <= 0:
        raise AssertionError("the theorem comparison requires full support")
    row_sum_residual = float(np.max(np.abs(np.sum(profiles, axis=1) - 1.0)))
    if row_sum_residual > TOLERANCE:
        raise AssertionError("conditional mark law is not normalized")

    # Recover the source transfer before row normalization.  This control is
    # load-bearing: the source amplitude has the coboundary form
    #
    #   W(q,phi)=af(phi) cf(phi) cf(q+phi)/cf(q),
    #
    # so its two-step products may be flat even when P(phi|q)=|W|^2/Z(q)
    # is not.  Confusing these would falsely blame the decorated dynamics for
    # curvature introduced only by conditional normalization.
    raw_amplitude = np.empty((order, order), dtype=complex)
    for q in range(order):
        for phi in range(order):
            raw_amplitude[q, phi] = growth.event_weight(
                group, (q, q), (1,), (phi,)
            )
    raw_positive = np.abs(raw_amplitude) ** 2
    row_partition = np.sum(raw_positive, axis=1)
    reconstructed_profiles = raw_positive / row_partition[:, None]
    source_profile_reconstruction_residual = float(
        np.max(np.abs(reconstructed_profiles - profiles))
    )

    rows = []
    nonflat_count = 0
    nonflat_offdiagonal_count = 0
    worst = None
    max_symmetric_relative_residual = 0.0
    compensator_identity_residual = 0.0
    compensator_values = []
    raw_amplitude_flatness_residual = 0.0
    raw_positive_flatness_residual = 0.0
    normalization_curvature_identity_residual = 0.0

    for q in range(order):
        for phi in range(order):
            for psi in range(order):
                q_phi = int(group.add[q, phi])
                q_psi = int(group.add[q, psi])
                forward = float(profiles[q, phi] * profiles[q_phi, psi])
                reverse = float(profiles[q, psi] * profiles[q_psi, phi])
                log_curvature = math.log(forward / reverse)
                relative_residual = 2.0 * abs(forward - reverse) / (forward + reverse)
                if abs(log_curvature) > TOLERANCE:
                    nonflat_count += 1
                    if phi != psi:
                        nonflat_offdiagonal_count += 1
                if worst is None or abs(log_curvature) > abs(
                    worst["log_curvature_log_A_over_B"]
                ):
                    worst = {
                        "q": element_record(q),
                        "phi": element_record(phi),
                        "psi": element_record(psi),
                        "forward_weight_A": forward,
                        "reverse_weight_B": reverse,
                        "log_curvature_log_A_over_B": log_curvature,
                        "ratio_B_over_A": reverse / forward,
                        "symmetric_relative_residual": relative_residual,
                    }
                max_symmetric_relative_residual = max(
                    max_symmetric_relative_residual, relative_residual
                )

                raw_forward_amplitude = (
                    raw_amplitude[q, phi] * raw_amplitude[q_phi, psi]
                )
                raw_reverse_amplitude = (
                    raw_amplitude[q, psi] * raw_amplitude[q_psi, phi]
                )
                raw_amplitude_flatness_residual = max(
                    raw_amplitude_flatness_residual,
                    abs(raw_forward_amplitude - raw_reverse_amplitude),
                )
                raw_forward_positive = raw_positive[q, phi] * raw_positive[q_phi, psi]
                raw_reverse_positive = raw_positive[q, psi] * raw_positive[q_psi, phi]
                raw_positive_flatness_residual = max(
                    raw_positive_flatness_residual,
                    abs(raw_forward_positive - raw_reverse_positive),
                )
                predicted_log_curvature = math.log(
                    row_partition[q_psi] / row_partition[q_phi]
                )
                normalization_curvature_identity_residual = max(
                    normalization_curvature_identity_residual,
                    abs(log_curvature - predicted_log_curvature),
                )

                # A bounded local witness.  It equalizes the two path weights:
                # A*n_forward = B*n_reverse = A*B/(A+B).
                n_forward = reverse / (forward + reverse)
                n_reverse = forward / (forward + reverse)
                compensator_values.extend((n_forward, n_reverse))
                compensator_identity_residual = max(
                    compensator_identity_residual,
                    abs(forward * n_forward - reverse * n_reverse),
                )
                rows.append(
                    {
                        "q": q,
                        "phi": phi,
                        "psi": psi,
                        "A": forward,
                        "B": reverse,
                        "log_A_over_B": log_curvature,
                    }
                )

    pair_spreads = []
    context_dependent_pairs = 0
    context_dependent_offdiagonal_pairs = 0
    worst_pair = None
    for phi in range(order):
        for psi in range(order):
            values = [
                row["log_A_over_B"]
                for row in rows
                if row["phi"] == phi and row["psi"] == psi
            ]
            # Fixed compensation needs log(B/A)=-log(A/B) independent of q;
            # the spread is unchanged by the sign.
            spread = max(values) - min(values)
            if spread > TOLERANCE:
                context_dependent_pairs += 1
                if phi != psi:
                    context_dependent_offdiagonal_pairs += 1
            record = {
                "phi": element_record(phi),
                "psi": element_record(psi),
                "log_B_over_A_by_q": [-value for value in values],
                "log_ratio_spread": spread,
                "ratio_range_factor": math.exp(spread),
            }
            pair_spreads.append(record)
            if worst_pair is None or spread > worst_pair["log_ratio_spread"]:
                worst_pair = record

    direct_pass = nonflat_count == 0
    fixed_endpoint_pass = context_dependent_pairs == 0
    local_witness_pass = compensator_identity_residual <= TOLERANCE

    output = {
        "experiment": "actual conditional mark-law two-birth DGC curvature gate",
        "scope": {
            "tested_configuration": (
                "two spacelike births with marks phi,psi from one shared "
                "charged predecessor q"
            ),
            "source_mark_law": SOURCE.name,
            "group": group.name,
            "group_elements": [element_record(i) for i in range(order)],
            "conditional_law_shape": list(profiles.shape),
            "full_support": bool(np.min(profiles) > 0),
            "row_sum_residual": row_sum_residual,
            "numerical_tolerance": TOLERANCE,
            "certificate_kind": (
                "deterministic exhaustive finite evaluation of the fixed "
                "floating-point analytic kernel; not a symbolic exact proof"
            ),
        },
        "direct_symmetric_D41_join": {
            "condition": "A(q;phi,psi)=B(q;phi,psi) for every triple",
            "triples_tested": len(rows),
            "offdiagonal_triples_tested": order * order * (order - 1),
            "nonflat_triples": nonflat_count,
            "nonflat_offdiagonal_triples": nonflat_offdiagonal_count,
            "maximum_absolute_log_curvature": abs(worst["log_curvature_log_A_over_B"]),
            "maximum_symmetric_relative_residual": max_symmetric_relative_residual,
            "worst_witness": worst,
            "pass": direct_pass,
        },
        "raw_source_transfer_control": {
            "source_profile_reconstruction_residual": (
                source_profile_reconstruction_residual
            ),
            "row_partition_values_Z_q": row_partition.tolist(),
            "row_partition_max_over_min": float(
                np.max(row_partition) / np.min(row_partition)
            ),
            "raw_complex_amplitude_two_birth_residual": float(
                raw_amplitude_flatness_residual
            ),
            "raw_positive_weight_two_birth_residual": float(
                raw_positive_flatness_residual
            ),
            "normalization_identity": (
                "log(A/B)=log[Z(q+psi)/Z(q+phi)] because the raw two-step "
                "products commute"
            ),
            "normalization_identity_residual": float(
                normalization_curvature_identity_residual
            ),
            "all_depth_mark_sequence_factorization": (
                "For marks phi_1,...,phi_n, product_i W(q+s_{i-1},phi_i) "
                "= [product_i af(phi_i)cf(phi_i)] cf(q+sum_i phi_i)/cf(q)."
            ),
            "all_depth_mark_permutation_flatness_is_analytic": True,
            "all_depth_scope_caveat": (
                "This proves permutation-flatness of the raw mark-transfer "
                "factor only, not normalization or full DGC of the combined "
                "geometry-growth law."
            ),
            "raw_transfer_is_two_birth_flat": bool(
                raw_amplitude_flatness_residual <= TOLERANCE
                and raw_positive_flatness_residual <= TOLERANCE
            ),
            "interpretation": (
                "The curvature is introduced entirely by separately "
                "normalizing the conditional mark distribution in each "
                "charge context.  The existing unnormalized decorated event "
                "amplitude is a flat multiplicative coboundary on this square."
            ),
        },
        "fixed_endpoint_only_compensation": {
            "condition": (
                "B/A is independent of q for every ordered pair (phi,psi); "
                "the endpoint kernel may be asymmetric"
            ),
            "ordered_pairs_tested": order * order,
            "offdiagonal_ordered_pairs_tested": order * (order - 1),
            "context_dependent_pairs": context_dependent_pairs,
            "context_dependent_offdiagonal_pairs": context_dependent_offdiagonal_pairs,
            "maximum_log_ratio_spread_across_q": worst_pair["log_ratio_spread"],
            "maximum_ratio_range_factor_across_q": worst_pair["ratio_range_factor"],
            "worst_pair": worst_pair,
            "pass": fixed_endpoint_pass,
        },
        "context_dependent_control_not_adopted": {
            "construction": (
                "n_q(phi,psi)=B/(A+B), with reversed endpoint order "
                "n_q(psi,phi)=A/(A+B)"
            ),
            "minimum_n": min(compensator_values),
            "maximum_n": max(compensator_values),
            "maximum_deviation_from_one_half": max(
                abs(value - 0.5) for value in compensator_values
            ),
            "equalized_path_weight_residual": compensator_identity_residual,
            "local_two_birth_identity_pass": local_witness_pass,
            "nonuniqueness": (
                "For any common path mass 0<W<=min(A,B), choosing "
                "n_forward=W/A and n_reverse=W/B also works.  The data do "
                "not select a compensator."
            ),
            "status": (
                "algebraic witness only: it has not passed normalization, "
                "Bell causality, covariance on general causets, or all-depth DGC"
            ),
        },
        "premortem": {
            "analytical_test_first": "CLEAN: the finite curvature identity is specified before evaluation",
            "observable_matches_claim": "CLEAN: complete normalized two-path weights are compared",
            "assumptions_explicit": (
                "CLEAN: symmetric, fixed asymmetric, and q-dependent endpoint "
                "rules are tested and reported separately"
            ),
            "algorithm_dependence": "CLEAN: no optimization, sampling, or initialization",
            "effect_size": "CLEAN: log curvature, relative residual, and ratio spread are reported",
            "simplest_alternative": (
                "CLEAN: the raw source transfer is tested and found flat, and "
                "a local q-dependent control prevents a false impossibility claim"
            ),
            "falsifiability": (
                "CLEAN: A=B would pass the direct join; q-independent B/A "
                "would pass fixed endpoint compensation"
            ),
        },
        "decision": {
            "actual_mark_law_is_two_birth_flat": direct_pass,
            "existing_symmetric_D41_kernel_can_be_reused_unchanged": direct_pass,
            "any_fixed_endpoint_only_kernel_can_compensate": fixed_endpoint_pass,
            "raw_existing_event_amplitude_is_two_birth_flat": bool(
                raw_amplitude_flatness_residual <= TOLERANCE
            ),
            "conditional_curvature_is_entirely_row_normalization": bool(
                normalization_curvature_identity_residual <= TOLERANCE
            ),
            "a_local_q_dependent_compensator_exists": local_witness_pass,
            "context_dependent_compensator_is_derived_or_selected": False,
            "programme_status_changed": False,
        },
        "interpretation": (
            "The normalized conditional incidence-mark law has nonzero "
            "two-birth curvature.  A symmetric D41 endpoint factor cancels, "
            "and no fixed endpoint-only kernel repairs the charge-dependent "
            "ratio.  However, the underlying existing event amplitude is "
            "two-birth flat: its charge-potential ratios telescope.  Thus the "
            "obstruction belongs to the attempted split into a separately "
            "normalized type state, not to the raw decorated dynamics.  A "
            "valid join would need joint normalization on geometry plus "
            "archive context; that construction remains open."
        ),
    }

    JSON_OUTPUT.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")

    w = output["direct_symmetric_D41_join"]["worst_witness"]
    p = output["fixed_endpoint_only_compensation"]["worst_pair"]
    report = f"""# Context-dependent mark-law DGC curvature gate

## Question

Can the actual charge-conditioned one-edge law `P(phi|q)` replace the iid
newborn type state in the symmetric D41 endpoint-kernel theorem without adding
new dynamics?  If not, can any fixed endpoint-only asymmetric kernel repair
the two-birth diamond?

For two spacelike births from one shared predecessor,

```text
A(q;phi,psi) = P(phi|q) P(psi|q+phi)
B(q;phi,psi) = P(psi|q) P(phi|q+psi).
```

This is an internal obstruction test only.  No compensator is admitted to the
programme by this gate.

## Result

**Direct join: FAIL.**  The conditional mark law is not two-birth flat.
Of {len(rows)} charge/mark triples, {nonflat_count} have nonzero curvature at
tolerance {TOLERANCE:.0e}; among the {order * order * (order - 1)} distinct-mark
triples, {nonflat_offdiagonal_count} are nonflat.  The maximum absolute log
curvature is {abs(w['log_curvature_log_A_over_B']):.12g}, with symmetric relative
path residual {w['symmetric_relative_residual']:.12g}.

The worst witness is

```text
q   = {tuple(w['q']['element'])}  [index {w['q']['index']}]
phi = {tuple(w['phi']['element'])}  [index {w['phi']['index']}]
psi = {tuple(w['psi']['element'])}  [index {w['psi']['index']}]
A   = {w['forward_weight_A']:.16g}
B   = {w['reverse_weight_B']:.16g}
B/A = {w['ratio_B_over_A']:.12g}
```

The symmetric D41 factor cannot help: it occurs identically in both birth
orders and cancels from the equality.

## Strengthening control: the raw decorated transfer is flat

The failure is **not** curvature of the underlying decorated event amplitude.
Reconstructing the source weights before row normalization gives maximum
two-birth residuals

```text
complex amplitude: {raw_amplitude_flatness_residual:.3e}
positive weight:   {raw_positive_flatness_residual:.3e}
```

The source has the multiplicative-potential form

```text
W(q,phi) = af(phi) cf(phi) cf(q+phi)/cf(q),
```

so the `cf` factors telescope and the two orders commute.  Writing
`P(phi|q)=|W(q,phi)|^2/Z(q)`, the measured curvature obeys

```text
log(A/B) = log[Z(q+psi)/Z(q+phi)]
```

to residual {normalization_curvature_identity_residual:.3e}.  Here the nine
row partitions have max/min ratio
{float(np.max(row_partition) / np.min(row_partition)):.12g}, exactly the worst
path ratio.  The obstruction is therefore caused entirely by normalizing the
mark draw separately in each charge context.

Indeed this part is analytic at every depth.  For any sequence of marks,

```text
product_i W(q+s_(i-1),phi_i)
  = [product_i af(phi_i)cf(phi_i)] cf(q+sum_i phi_i)/cf(q),
```

which depends on the multiset and total of the marks, not their ordering.
This is all-depth permutation-flatness of the **raw mark factor**, not yet a
proof of normalization or DGC for the combined geometry-growth law.

**Any fixed endpoint-only repair: FAIL.**  Even allowing an asymmetric factor
`n(phi,psi)`, its required ratio `n(phi,psi)/n(psi,phi)=B/A` must be independent
of `q`.  It is context-dependent for {context_dependent_offdiagonal_pairs} of
{order * (order - 1)} distinct ordered mark pairs.  The largest log-ratio spread
is {p['log_ratio_spread']:.12g}, a multiplicative range factor of
{p['ratio_range_factor']:.12g}, for
`phi={tuple(p['phi']['element'])}`, `psi={tuple(p['psi']['element'])}`.

## Important control

A context-dependent local correction is algebraically possible.  The bounded
Barker-like choice

```text
n_q(phi,psi) = B/(A+B),   n_q(psi,phi) = A/(A+B)
```

equalizes this one diamond to residual {compensator_identity_residual:.3e}.  Its
values range from {min(compensator_values):.12g} to
{max(compensator_values):.12g}, with maximum displacement
{max(abs(value - 0.5) for value in compensator_values):.12g} from one half.
This does **not** derive the correction: infinitely many local corrections
exist, and none has yet passed general normalization, register-aware Bell
causality, causet covariance, or all-depth path independence.

## What the gate establishes

The existing pieces do not compose by merely replacing the iid D41 type state
with the separately normalized incidence-mark state.  Nor can a fixed kernel
of the two birth marks alone make that factorization compose.  But the raw
decorated transfer already carries the needed flatness.  The live possibility
is consequently narrower and better motivated: normalize a **joint** append
law on geometry plus durable charge/archive state while preserving the source
coboundary, rather than inventing an independent endpoint compensator.

This is a finite shared-predecessor obstruction.  It rejects the direct and
fixed-endpoint joins; it does not reject every possible contextual joint law.

## Premortem ledger

- Analytic identity specified before evaluation: CLEAN.
- Full normalized two-path weights used: CLEAN.
- Symmetric, fixed asymmetric, and contextual rules separated: CLEAN.
- Exhaustive deterministic evaluation; no fit or seed: CLEAN.
- Curvature and ratio effect sizes reported: CLEAN.
- Raw source transfer and context-dependent counter-controls exhibited: CLEAN.
- Explicit pass conditions registered: CLEAN.
"""
    REPORT_OUTPUT.write_text(report, encoding="utf-8")

    print(json.dumps({
        "direct_join_pass": direct_pass,
        "nonflat_triples": nonflat_count,
        "max_abs_log_curvature": abs(worst["log_curvature_log_A_over_B"]),
        "fixed_endpoint_compensation_pass": fixed_endpoint_pass,
        "context_dependent_offdiagonal_pairs": context_dependent_offdiagonal_pairs,
        "max_log_ratio_spread": worst_pair["log_ratio_spread"],
        "raw_amplitude_flatness_residual": raw_amplitude_flatness_residual,
        "normalization_curvature_identity_residual": normalization_curvature_identity_residual,
        "local_contextual_control_pass": local_witness_pass,
        "contextual_control_n_range": [min(compensator_values), max(compensator_values)],
    }, indent=2))


if __name__ == "__main__":
    main()
