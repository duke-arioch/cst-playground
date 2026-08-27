"""Eight-event cylinder gate for timelike Wilson-conditioned growth.

Two spacelike cap events are appended to the six-event cyclic parent.  One has
the Wilson square as precursor (A), the other has the complete original parent
as precursor (B); each excludes the other newborn.  The orders A-then-B and
B-then-A therefore reach the same unlabeled eight-event causet.

The previously used uniform-ideal baseline is included as a premortem control.
It normalizes at one parent but fails the cylinder because the two intermediate
ideal lattices have sizes 20 and 18.  The actual CSG lambda(varpi,m) weights
replace that exploratory baseline.  A constant-total Wilson redistribution of
the A/B pair is then tested for normalization, Bell locality, DGC, and coherent
archive sewing.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import append_only_seven_event_timelike_wilson_gate as seven  # noqa: E402
import append_only_all_birth_wilson_kernel_gate as all_birth  # noqa: E402
import append_only_decorated_common_future_holonomy_gate as prior  # noqa: E402


MOD = 3
TOL = 1.0e-10
GROUP = seven.GROUP
INDEX = seven.INDEX
ZERO = seven.ZERO
X_RELATION = seven.BASE_RELATION
X_VERTICES = tuple(range(6))
CORE = frozenset(seven.PRECURSOR)
FULL = frozenset(X_VERTICES)
JSON_PATH = HERE / "append_only_eight_event_wilson_cylinder_gate.json"
RESULT_PATH = HERE / "append_only_eight_event_wilson_cylinder_gate_result.md"


def add_birth(relation, new_event, precursor):
    return seven.transitive_closure(
        new_event + 1,
        relation | {(vertex, new_event) for vertex in precursor},
    )


def maximal_elements_of_ideal(ideal, relation):
    return tuple(sorted(
        event for event in ideal
        if not any(
            first == event and second in ideal for first, second in relation
        )
    ))


def signature(ideal, relation):
    return len(ideal), len(maximal_elements_of_ideal(ideal, relation))


def lambda_value(varpi, maxima, couplings):
    return sum(
        math.comb(varpi - maxima, index - maxima) * couplings[index]
        for index in range(maxima, varpi + 1)
    )


def coupling_families():
    output = {}
    for value in (0.2, 0.7, 1.4):
        output[f"percolation_{value}"] = tuple(value ** index for index in range(9))
    output["generic_positive"] = (
        1.0, 0.61, 0.23, 0.087, 0.031, 0.011, 0.004, 0.0015, 0.0005
    )
    return output


def wilson_fraction(value):
    return 0.75 if value == ZERO else 0.25


def csg_raw_weights(relation, vertices, couplings):
    ideals = all_birth.order_ideals(relation, vertices)
    weights = {
        ideal: lambda_value(*signature(ideal, relation), couplings)
        for ideal in ideals
    }
    return ideals, weights


def deformed_kernel(relation, vertices, couplings, value):
    ideals, weights = csg_raw_weights(relation, vertices, couplings)
    if CORE not in weights or FULL not in weights:
        raise ValueError("marked core/full precursor missing")
    pair_total = weights[CORE] + weights[FULL]
    probability = wilson_fraction(value)
    weights[CORE] = pair_total * probability
    weights[FULL] = pair_total * (1.0 - probability)
    denominator = lambda_value(len(vertices), 0, couplings)
    normalized = {ideal: weight / denominator for ideal, weight in weights.items()}
    return {
        "ideals": ideals,
        "raw": weights,
        "pair_total": pair_total,
        "denominator": denominator,
        "probabilities": normalized,
        "normalization_residual": abs(sum(normalized.values()) - 1.0),
    }


def parent_automorphism_invariance(relation, vertices, responsive_ideals):
    automorphisms = seven.poset_automorphisms(relation, vertices)
    failures = 0
    for mapping in automorphisms:
        for ideal in responsive_ideals:
            if all_birth.apply_mapping(mapping, ideal) != ideal:
                failures += 1
    return automorphisms, failures


def isometry_residual(kernels):
    # kernels[value] maps ideal -> probability for one parent.
    ideals = kernels[ZERO]["ideals"]
    matrix = np.zeros((len(ideals) * len(GROUP), len(GROUP)), dtype=complex)
    for value in GROUP:
        for ideal_index, ideal in enumerate(ideals):
            probability = kernels[value]["probabilities"][ideal]
            matrix[ideal_index * len(GROUP) + INDEX[value], INDEX[value]] = (
                math.sqrt(probability)
            )
    return float(np.max(np.abs(
        matrix.conj().T @ matrix - np.eye(len(GROUP))
    )))


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.generic):
        return value.item()
    return value


def main():
    # A-parent: event 6 is the core cap. B-parent: event 6 is the full cap.
    a_parent = add_birth(X_RELATION, 6, CORE)
    b_parent = add_birth(X_RELATION, 6, FULL)

    # In both second moves, the precursor is a subset of the original six
    # events and excludes the first newborn, so the caps remain incomparable.
    final_ab = add_birth(a_parent, 7, FULL)
    final_ba = add_birth(b_parent, 7, CORE)
    swapped_ba = frozenset(
        ((7 if first == 6 else 6 if first == 7 else first),
         (7 if second == 6 else 6 if second == 7 else second))
        for first, second in final_ba
    )
    final_keys_match = prior.canonical_induced(
        final_ab, tuple(range(8))
    ) == prior.canonical_induced(final_ba, tuple(range(8)))

    x_ideals = all_birth.order_ideals(X_RELATION, X_VERTICES)
    a_ideals = all_birth.order_ideals(a_parent, tuple(range(7)))
    b_ideals = all_birth.order_ideals(b_parent, tuple(range(7)))

    # Premortem control: uniform labelled-ideal normalization produces a
    # cylinder ratio |J(B-parent)|/|J(A-parent)| = 18/20.
    uniform_path_rows = []
    uniform_max_absolute_residual = 0.0
    uniform_relative_ratio = None
    for value in GROUP:
        p_value = wilson_fraction(value)
        pair_total = 2.0
        path_ab = (
            pair_total * p_value / len(x_ideals)
            * pair_total * (1.0 - p_value) / len(a_ideals)
        )
        path_ba = (
            pair_total * (1.0 - p_value) / len(x_ideals)
            * pair_total * p_value / len(b_ideals)
        )
        ratio = path_ab / path_ba
        uniform_relative_ratio = ratio
        uniform_max_absolute_residual = max(
            uniform_max_absolute_residual, abs(path_ab - path_ba)
        )
        uniform_path_rows.append({
            "h": value,
            "path_ab_probability": path_ab,
            "path_ba_probability": path_ba,
            "ratio": ratio,
        })

    family_rows = []
    maximum_csg_sum_residual = 0.0
    maximum_kernel_normalization_residual = 0.0
    maximum_probability_cylinder_residual = 0.0
    maximum_amplitude_cylinder_residual = 0.0
    maximum_pair_total_stage_residual = 0.0
    maximum_nonreading_ratio_residual = 0.0
    maximum_isometry_residual = 0.0
    minimum_probability = 1.0
    all_kernel_cache = {}

    for family_name, couplings in coupling_families().items():
        parent_specs = (
            ("X", X_RELATION, X_VERTICES),
            ("A", a_parent, tuple(range(7))),
            ("B", b_parent, tuple(range(7))),
        )
        csg_sum_rows = {}
        kernels_by_parent = {}
        for parent_name, relation, vertices in parent_specs:
            ideals, baseline = csg_raw_weights(relation, vertices, couplings)
            denominator = lambda_value(len(vertices), 0, couplings)
            sum_residual = abs(sum(baseline.values()) - denominator)
            maximum_csg_sum_residual = max(maximum_csg_sum_residual, sum_residual)
            csg_sum_rows[parent_name] = {
                "ideal_count": len(ideals),
                "baseline_sum": sum(baseline.values()),
                "lambda_denominator": denominator,
                "sum_identity_residual": sum_residual,
                "core_signature": signature(CORE, relation),
                "full_signature": signature(FULL, relation),
            }
            kernels = {
                value: deformed_kernel(relation, vertices, couplings, value)
                for value in GROUP
            }
            kernels_by_parent[parent_name] = kernels
            maximum_kernel_normalization_residual = max(
                maximum_kernel_normalization_residual,
                max(kernel["normalization_residual"] for kernel in kernels.values()),
            )
            maximum_isometry_residual = max(
                maximum_isometry_residual, isometry_residual(kernels)
            )
            minimum_probability = min(
                minimum_probability,
                min(
                    probability
                    for kernel in kernels.values()
                    for probability in kernel["probabilities"].values()
                ),
            )

            # Ratios between every pair of nonresponsive moves cannot acquire h.
            nonresponsive = tuple(
                ideal for ideal in ideals if ideal not in (CORE, FULL)
            )
            for first, second in itertools.combinations(nonresponsive, 2):
                ratios = [
                    kernels[value]["raw"][first]
                    / kernels[value]["raw"][second]
                    for value in GROUP
                ]
                maximum_nonreading_ratio_residual = max(
                    maximum_nonreading_ratio_residual, float(np.ptp(ratios))
                )

        path_rows = []
        for value in GROUP:
            x_kernel = kernels_by_parent["X"][value]
            a_kernel = kernels_by_parent["A"][value]
            b_kernel = kernels_by_parent["B"][value]
            path_ab_probability = (
                x_kernel["probabilities"][CORE]
                * a_kernel["probabilities"][FULL]
            )
            path_ba_probability = (
                x_kernel["probabilities"][FULL]
                * b_kernel["probabilities"][CORE]
            )
            path_ab_amplitude = math.sqrt(path_ab_probability)
            path_ba_amplitude = math.sqrt(path_ba_probability)
            probability_residual = abs(path_ab_probability - path_ba_probability)
            amplitude_residual = abs(path_ab_amplitude - path_ba_amplitude)
            maximum_probability_cylinder_residual = max(
                maximum_probability_cylinder_residual, probability_residual
            )
            maximum_amplitude_cylinder_residual = max(
                maximum_amplitude_cylinder_residual, amplitude_residual
            )
            maximum_pair_total_stage_residual = max(
                maximum_pair_total_stage_residual,
                abs(x_kernel["pair_total"] - a_kernel["pair_total"]),
                abs(x_kernel["pair_total"] - b_kernel["pair_total"]),
            )
            path_rows.append({
                "h": value,
                "path_ab_probability": path_ab_probability,
                "path_ba_probability": path_ba_probability,
                "probability_residual": probability_residual,
                "path_ab_amplitude": path_ab_amplitude,
                "path_ba_amplitude": path_ba_amplitude,
                "amplitude_residual": amplitude_residual,
            })

        family_rows.append({
            "family": family_name,
            "couplings": couplings,
            "parent_csg_sums": csg_sum_rows,
            "pair_total": kernels_by_parent["X"][ZERO]["pair_total"],
            "path_rows": path_rows,
            "maximum_probability_cylinder_residual": max(
                row["probability_residual"] for row in path_rows
            ),
            "maximum_amplitude_cylinder_residual": max(
                row["amplitude_residual"] for row in path_rows
            ),
        })
        all_kernel_cache[family_name] = kernels_by_parent

    # Automorphism/marking audit. The responsive ideals must be invariant in
    # every parent; otherwise the construction would depend on a natural label.
    automorphism_rows = []
    total_automorphism_failures = 0
    for name, relation, vertices in (
        ("X", X_RELATION, X_VERTICES),
        ("A", a_parent, tuple(range(7))),
        ("B", b_parent, tuple(range(7))),
    ):
        automorphisms, failures = parent_automorphism_invariance(
            relation, vertices, (CORE, FULL)
        )
        total_automorphism_failures += failures
        automorphism_rows.append({
            "parent": name,
            "automorphism_count": len(automorphisms),
            "responsive_ideal_failures": failures,
        })

    # Archive sewing: after canonical exchange AB <-> BA, the two amplitudes
    # coincide.  Retaining unexchanged temporal words would make them orthogonal
    # and is included only as an archive-control interpretation.
    coherent_rows = []
    minimum_visibility = 1.0
    for family in family_rows:
        for row in family["path_rows"]:
            vector = np.asarray([
                row["path_ab_amplitude"], row["path_ba_amplitude"]
            ], dtype=complex)
            gram = np.outer(vector.conj(), vector)
            denominator = math.sqrt(float(np.real(gram[0, 0] * gram[1, 1])))
            visibility = float(abs(gram[0, 1]) / denominator) if denominator else 0.0
            minimum_visibility = min(minimum_visibility, visibility)
            coherent_rows.append({
                "family": family["family"],
                "h": row["h"],
                "gram_eigenvalues": [
                    float(value) for value in np.linalg.eigvalsh(gram)
                ],
                "visibility": visibility,
            })

    tests = {
        "both_orders_reach_identical_labelled_relation_after_swap": swapped_ba == final_ab,
        "both_orders_reach_same_unlabelled_eight_event_causet": final_keys_match,
        "core_and_full_are_legal_ideals_in_all_three_parents": all(
            CORE in all_birth.order_ideals(relation, vertices)
            and FULL in all_birth.order_ideals(relation, vertices)
            for relation, vertices in (
                (X_RELATION, X_VERTICES),
                (a_parent, tuple(range(7))),
                (b_parent, tuple(range(7))),
            )
        ),
        "uniform_ideal_baseline_fails_cylinder": (
            len(x_ideals) == 17
            and len(a_ideals) == 20
            and len(b_ideals) == 18
            and abs(uniform_relative_ratio - 0.9) < TOL
            and uniform_max_absolute_residual > TOL
        ),
        "csg_sum_identity_holds_at_every_parent": maximum_csg_sum_residual < TOL,
        "wilson_deformed_kernels_are_positive_and_normalized": (
            minimum_probability > 0.0 and maximum_kernel_normalization_residual < TOL
        ),
        "responsive_pair_total_is_stage_independent": (
            maximum_pair_total_stage_residual < TOL
        ),
        "probability_cylinder_sews": maximum_probability_cylinder_residual < TOL,
        "coherent_amplitude_cylinder_sews": maximum_amplitude_cylinder_residual < TOL,
        "all_birth_quantum_maps_are_isometric": maximum_isometry_residual < TOL,
        "nonreading_ratios_remain_wilson_independent": (
            maximum_nonreading_ratio_residual < TOL
        ),
        "responsive_ideals_are_parent_automorphism_invariant": (
            total_automorphism_failures == 0
        ),
        "canonical_archive_interchanger_has_unit_visibility": (
            minimum_visibility > 1.0 - TOL
        ),
    }

    payload = {
        "experiment": "eight-event Wilson cylinder consistency",
        "geometry": {
            "six_event_parent": sorted(X_RELATION),
            "a_parent_core_cap": sorted(a_parent),
            "b_parent_full_cap": sorted(b_parent),
            "final_ab": sorted(final_ab),
            "final_ba": sorted(final_ba),
            "swap_6_7_maps_ba_to_ab": swapped_ba == final_ab,
            "unlabelled_final_keys_match": final_keys_match,
            "responsive_precursors": {
                "A_core": sorted(CORE),
                "B_full_original_parent": sorted(FULL),
            },
        },
        "premortem_uniform_control": {
            "ideal_counts": {
                "X": len(x_ideals),
                "A_parent": len(a_ideals),
                "B_parent": len(b_ideals),
            },
            "path_rows": uniform_path_rows,
            "path_ratio_ab_over_ba": uniform_relative_ratio,
            "maximum_absolute_residual": uniform_max_absolute_residual,
            "verdict": (
                "The uniform-ideal one-step baseline is not cylinder "
                "consistent and is rejected as a fundamental growth law."
            ),
        },
        "csg_wilson_cylinders": family_rows,
        "global_residuals": {
            "maximum_csg_sum_identity_residual": maximum_csg_sum_residual,
            "maximum_kernel_normalization_residual": (
                maximum_kernel_normalization_residual
            ),
            "minimum_transition_probability": minimum_probability,
            "maximum_pair_total_stage_residual": maximum_pair_total_stage_residual,
            "maximum_probability_cylinder_residual": (
                maximum_probability_cylinder_residual
            ),
            "maximum_amplitude_cylinder_residual": maximum_amplitude_cylinder_residual,
            "maximum_isometry_residual": maximum_isometry_residual,
            "maximum_nonreading_ratio_residual": maximum_nonreading_ratio_residual,
            "minimum_canonical_visibility": minimum_visibility,
            "automorphism_failures": total_automorphism_failures,
        },
        "automorphism_audit": automorphism_rows,
        "coherent_archive_rows": coherent_rows,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "The 17/20/18 ideal counts expose the naive failure before simulation.",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "Both orders reach the same final relation after the canonical newborn swap.",
            },
            "3_smuggled_assumption": {
                "status": "FLAG_RESOLVED",
                "note": "Uniform ideal weights are rejected; the pre-existing CSG lambda family supplies the baseline. p0/p1 remain explicit couplings.",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "Parent automorphisms and the canonical archive interchanger remove natural-label order.",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "Exact path probabilities and residuals are reported for four positive CSG families.",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "Different intermediate ideal counts fully explain the naive 10 percent defect.",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "Any CSG sum defect, unequal path product, illegal ideal, or archive visibility below one would reject the cylinder.",
            },
        },
        "conclusion": {
            "negative": (
                "The earlier uniform-ideal all-birth baseline is only a one-step "
                "stochastic witness and must not be retained as fundamental."
            ),
            "positive": (
                "On every tested positive CSG coupling family, the constant-"
                "total Wilson redistribution preserves all-birth normalization, "
                "Bell ratios, and the smallest eight-event DGC cylinder."
            ),
            "remaining_scope": (
                "The result covers the minimal peer-cap cylinder at one marked "
                "Wilson core; it is not yet a theorem for arbitrary overlaps or "
                "multiple independent cycles."
            ),
            "next_gate": (
                "Test two timelike caps that share the Wilson core and are "
                "causally nested rather than peer-spacelike. This decides "
                "whether the nondemolition zero/nonzero response composes or "
                "reintroduces the earlier overlapping-backreaction obstruction."
            ),
        },
    }

    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2), encoding="utf-8"
    )

    status = "PASS" if payload["all_tests_pass"] else "FAIL"
    result = rf"""# Eight-event Wilson cylinder gate

## Verdict: **{status}: CSG baseline sews; uniform-ideal baseline does not**

The two cap events are kept incomparable.  In the first route, event 6 is the
core cap and event 7 uses the original six-event full precursor.  In the second
route their roles are exchanged.  Swapping newborn labels 6 and 7 maps the two
final relations exactly, so this is a genuine DGC cylinder rather than a
comparison of different causets.

## Premortem control: a real failure

The original parent has **{len(x_ideals)}** ideals.  The core-cap intermediate
has **{len(a_ideals)}**, while the full-cap intermediate has **{len(b_ideals)}**.
Normalizing uniform ideal weights separately therefore gives

\[
\frac{{P(A\!\to\!B)}}{{P(B\!\to\!A)}}
=\frac{{18}}{{20}}=0.9.
\]

The mismatch is 10%, independent of \(h\).  Thus the preceding uniform-ideal
all-birth kernel was a valid one-step witness but **not** a fundamental
cylinder-consistent law.  It is retired.

## CSG repair and Wilson deformation

For CSG couplings \(t_k>0\), each precursor ideal \(I\) has raw weight

\[
\lambda(|I|,m_I)
=\sum_{{k=m_I}}^{{|I|}}
\binom{{|I|-m_I}}{{k-m_I}}t_k,
\]

and the exhaustive ideal sum equals \(\lambda(n,0)\) for the original parent
and both intermediates.  The largest identity residual across all four tested
coupling families is `{maximum_csg_sum_residual:.3e}`.

At every parent, replace only the core/full pair by

\[
w_A(h)=B p(h),
\qquad
w_B(h)=B[1-p(h)],
\]

where \(B\) is their unchanged CSG total.  Because both marked precursors have
the same intrinsic signatures before and after the peer append, \(B\) is
stage-independent to `{maximum_pair_total_stage_residual:.3e}`.  Consequently

\[
P(A\!\to\!B\mid h)=P(B\!\to\!A\mid h)
\]

for all nine Wilson sectors and all four coupling families.  The maximum
probability residual is `{maximum_probability_cylinder_residual:.3e}` and the
coherent square-root amplitude residual is
`{maximum_amplitude_cylinder_residual:.3e}`.

## Positivity, locality, and archives

- every deformed all-birth kernel is positive and normalized, with maximum
  residual `{maximum_kernel_normalization_residual:.3e}`;
- every all-birth quantum map is isometric to
  `{maximum_isometry_residual:.3e}`;
- every ratio among nonreading transitions is Wilson-independent to
  `{maximum_nonreading_ratio_residual:.3e}`;
- the marked core/full ideals are invariant under every parent automorphism;
- after the canonical AB/BA archive exchange, the minimum coherent visibility
  is `{minimum_visibility:.12f}`.

No fitted phase or interchanger is required beyond exchanging the two peer
archive records.

## Premortem ledger

| Check | Status | Result |
|---|---|---|
| Analytical test first | CLEAN | The 17/20/18 ideal counts expose the naive defect. |
| Observable well-defined | CLEAN | Both paths reach the same final causet after newborn exchange. |
| Smuggled assumption | FLAG RESOLVED | Uniform weights retired; existing CSG \(\lambda\) baseline used. |
| Physical vs artifact | CLEAN | Automorphism and archive exchanges remove natural labels. |
| Effect size | CLEAN | The rejected defect is 10%; accepted residuals are exact zeros/numerical roundoff. |
| Simplest alternative | CLEAN | Intermediate normalization fully explains the naive failure. |
| Falsifiability | CLEAN | CSG sums, path products, or archive visibility could have failed. |

## Consequence

The Wilson-conditioned response survives its first nontrivial cylinder, but
only after replacing the exploratory uniform-ideal baseline with genuine CSG
weights.  The free zero/nonzero response is not constrained by this peer
square: its \(p(h)[1-p(h)]\) factors commute and cancel between routes.

The next decisive gate is nested rather than peer growth: append a second
timelike cap causally above the first while both read the same durable Wilson
core.  That will show whether this nondemolition response composes cleanly or
recreates the overlapping-backreaction obstruction that killed repeated Hesse
updates.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(f"all_tests_pass={payload['all_tests_pass']}")
    print(f"ideal_counts={len(x_ideals)}/{len(a_ideals)}/{len(b_ideals)}")
    print(f"uniform_path_ratio={uniform_relative_ratio:.6f}")
    print(f"csg_sum_residual={maximum_csg_sum_residual:.3e}")
    print(f"probability_cylinder_residual={maximum_probability_cylinder_residual:.3e}")
    print(f"amplitude_cylinder_residual={maximum_amplitude_cylinder_residual:.3e}")
    print(f"normalization_residual={maximum_kernel_normalization_residual:.3e}")
    print(f"isometry_residual={maximum_isometry_residual:.3e}")
    print(f"minimum_visibility={minimum_visibility:.12f}")
    for name, passed in tests.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")


if __name__ == "__main__":
    main()
