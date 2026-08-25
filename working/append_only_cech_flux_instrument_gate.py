"""Cech composition gate for simultaneous cut-flux interfaces.

For the common three-component cut, the three oriented pair registers

    z_01, z_12, z_20 in K = F3^2

have the diagonal Cech redundancy (z_01,z_12,z_20) ~ (+t,+t,+t).  The raw
729-state presentation must descend to the 81-state closed event-cut ledger.
This gate checks that the terminal Hesse instrument and every delayed
publication instrument descend, sew across all pair orders/parenthesizations,
and remain Bell-local to a boundary-neutral spectator.  It also tests the
failure of choosing two independent raw pair registers or publishing a Cech
representative as if it were physical.
"""

from __future__ import annotations

import itertools
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import append_only_delayed_publication_instrument as delayed  # noqa: E402
from append_only_homology_pushforward_gate import mod_rank  # noqa: E402


MOD = 3
TOL = 1.0e-10
PUBLICATIONS = (
    "none",
    "final_aggregate",
    "event_0",
    "event_1",
    "event_2",
    "event_pair_01",
    "event_pair_12",
    "event_pair_20",
    "quotient_d",
    "full_log",
)


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def add(*labels):
    return tuple(sum((np.asarray(label, dtype=int) for label in labels),
                     np.zeros(2, dtype=int)) % MOD)


def negate(label):
    return tuple((-np.asarray(label, dtype=int)) % MOD)


def subtract(first, second):
    return tuple((np.asarray(first, dtype=int)
                  - np.asarray(second, dtype=int)) % MOD)


def pair_to_history(first, second, third):
    # Oriented pairs are 01,12,20.  Their boundary contributions are
    # (a,-a,0), (0,b,-b), and (-c,0,c).
    return (
        subtract(first, third),
        subtract(second, first),
        subtract(third, second),
    )


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def fold_from_labels(input_labels, output_labels, label_function, amplitude):
    output_index = {label: position for position, label in enumerate(output_labels)}
    fold = np.zeros((len(output_labels), len(input_labels)), dtype=complex)
    derived = []
    for column, input_label in enumerate(input_labels):
        label = label_function(input_label)
        derived.append(label)
        fold[output_index[label], column] = amplitude
    return fold, tuple(derived)


def partition_survival_on_orbit(orbit, label_function):
    counts = Counter(label_function(label) for label in orbit)
    size = len(orbit)
    return sum(count * count for count in counts.values()) / float(size * size)


def main():
    labels, _states, comparison, _parity = delayed.hesse_frame()
    physical_histories = delayed.closed_histories(labels)
    physical_index = {
        history: position for position, history in enumerate(physical_histories)
    }
    raw_labels = tuple(itertools.product(labels, repeat=3))
    raw_index = {label: position for position, label in enumerate(raw_labels)}

    # Linear Cech boundary map K^3 -> W.  Display only k0,k1 because k2 is
    # fixed by closure.  Its kernel must be the diagonal K relation.
    pair_boundary = np.asarray((
        (1, 0, 0, 0, -1, 0),
        (0, 1, 0, 0, 0, -1),
        (-1, 0, 1, 0, 0, 0),
        (0, -1, 0, 1, 0, 0),
    ), dtype=int) % MOD
    relation_basis = np.asarray((
        (1, 0), (0, 1),
        (1, 0), (0, 1),
        (1, 0), (0, 1),
    ), dtype=int) % MOD
    pair_boundary_rank = mod_rank(pair_boundary)
    relation_rank = mod_rank(relation_basis)
    relation_kernel_residual = int(np.max(
        pair_boundary @ relation_basis % MOD
    ))

    # The normalized Cech fold coherently identifies the nine diagonal
    # representatives of each physical event-cut history.
    cech_fold, derived_histories = fold_from_labels(
        raw_labels,
        physical_histories,
        lambda raw: pair_to_history(*raw),
        1.0 / 3.0,
    )
    cech_embedding = cech_fold.conj().T
    cech_coisometry_residual = max_abs(
        cech_fold @ cech_fold.conj().T - np.eye(81)
    )
    fiber_counts = Counter(derived_histories)

    # Every fiber is exactly one diagonal-relation orbit.
    orbit_residual = 0
    for raw, history in zip(raw_labels, derived_histories):
        orbit = {
            tuple(add(entry, translation) for entry in raw)
            for translation in labels
        }
        fiber = {
            candidate for candidate, candidate_history
            in zip(raw_labels, derived_histories)
            if candidate_history == history
        }
        if orbit != fiber:
            orbit_residual = 1
            break

    # The physical terminal Hesse read and its direct raw-pair expression.
    physical_fold, physical_d_labels = delayed.quotient_fold(
        physical_histories, labels
    )
    physical_hesse_map = comparison @ physical_fold
    physical_effect = physical_hesse_map.conj().T @ physical_hesse_map

    def direct_d(raw):
        first, second, third = raw
        # d=k0-k1=2*z01-z12-z20=-(z01+z12+z20) in characteristic three.
        return negate(add(first, second, third))

    direct_fold, direct_d_labels = fold_from_labels(
        raw_labels, labels, direct_d, 1.0 / 9.0
    )
    raw_hesse_map = comparison @ direct_fold
    raw_effect = raw_hesse_map.conj().T @ raw_hesse_map
    composed_map_residual = max_abs(
        direct_fold - physical_fold @ cech_fold
    )
    hesse_map_composition_residual = max_abs(
        raw_hesse_map - physical_hesse_map @ cech_fold
    )
    raw_coisometry_residual = max_abs(
        raw_hesse_map @ raw_hesse_map.conj().T - np.eye(3)
    )
    physical_pullback_residual = max_abs(
        cech_fold @ raw_effect @ cech_fold.conj().T - physical_effect
    )

    # Diagonal Cech shifts leave the direct Hesse label, map, and effect fixed.
    gauge_map_residual = 0.0
    gauge_effect_residual = 0.0
    embedding_gauge_residual = 0.0
    gauge_mappings = []
    for translation in labels:
        mapping = np.asarray([
            raw_index[tuple(add(entry, translation) for entry in raw)]
            for raw in raw_labels
        ], dtype=int)
        gauge_mappings.append(mapping)
        gauge_map_residual = max(
            gauge_map_residual,
            max_abs(raw_hesse_map[:, mapping] - raw_hesse_map),
        )
        gauge_effect_residual = max(
            gauge_effect_residual,
            max_abs(raw_effect[np.ix_(mapping, mapping)] - raw_effect),
        )
        embedding_gauge_residual = max(
            embedding_gauge_residual,
            max_abs(cech_embedding[mapping, :] - cech_embedding),
        )

    # All pair-interface append orders and both binary parenthesizations give
    # the same event cuts and, specifically in characteristic three, the same
    # symmetric terminal d label.
    pair_order_residual = 0
    parenthesization_residual = 0
    symmetric_d_residual = 0
    for raw in raw_labels:
        contributions = (
            (raw[0], negate(raw[0]), (0, 0)),
            ((0, 0), raw[1], negate(raw[1])),
            (negate(raw[2]), (0, 0), raw[2]),
        )
        canonical_history = pair_to_history(*raw)
        canonical_d = direct_d(raw)
        left = negate(add(add(raw[0], raw[1]), raw[2]))
        right = negate(add(raw[0], add(raw[1], raw[2])))
        if left != right:
            parenthesization_residual = 1
        for order in itertools.permutations(range(3)):
            accumulated = [(0, 0), (0, 0), (0, 0)]
            ordered_sum = (0, 0)
            for position in order:
                accumulated = [
                    add(accumulated[index], contributions[position][index])
                    for index in range(3)
                ]
                ordered_sum = add(ordered_sum, raw[position])
            if tuple(accumulated) != canonical_history:
                pair_order_residual = 1
            if negate(ordered_sum) != canonical_d:
                symmetric_d_residual = 1

    # Raw pair-block permutations leave the characteristic-three sum read
    # exactly unchanged, so the terminal map is independent of which interface
    # was appended or merged first.
    pair_permutation_residual = 0.0
    for permutation in itertools.permutations(range(3)):
        mapping = np.asarray([
            raw_index[tuple(raw[permutation[index]] for index in range(3))]
            for raw in raw_labels
        ], dtype=int)
        pair_permutation_residual = max(
            pair_permutation_residual,
            max_abs(raw_hesse_map[:, mapping] - raw_hesse_map),
        )

    # Negative control: choose two absolute pair registers and omit the third.
    # Each such map is a valid coisometry/CP effect, but it varies around every
    # Cech orbit and therefore cannot descend to the physical ledger.
    naive_rows = []
    worst_naive_relative_gauge_defect = 0.0
    worst_naive_physical_mismatch = 0.0
    minimum_naive_orbit_label_count = 9
    for omitted in range(3):
        def naive_label(raw, omitted=omitted):
            kept = [raw[index] for index in range(3) if index != omitted]
            return negate(add(*kept))

        naive_fold, naive_labels = fold_from_labels(
            raw_labels, labels, naive_label, 1.0 / 9.0
        )
        naive_map = comparison @ naive_fold
        naive_effect = naive_map.conj().T @ naive_map
        naive_scale = max_abs(naive_effect)
        gauge_defect = 0.0
        for mapping in gauge_mappings:
            gauge_defect = max(
                gauge_defect,
                max_abs(naive_effect[np.ix_(mapping, mapping)] - naive_effect),
            )
        compressed_map = naive_map @ cech_embedding
        compressed_effect = compressed_map.conj().T @ compressed_map
        physical_mismatch = max_abs(compressed_effect - physical_effect)
        compressed_response = float(
            np.max(np.linalg.eigvalsh(compressed_effect))
            - np.min(np.linalg.eigvalsh(compressed_effect))
        )
        orbit_label_count = min(
            len({naive_label(tuple(add(entry, translation) for entry in raw))
                 for translation in labels})
            for raw in raw_labels
        )
        minimum_naive_orbit_label_count = min(
            minimum_naive_orbit_label_count, orbit_label_count
        )
        relative_gauge_defect = gauge_defect / naive_scale
        naive_rows.append({
            "omitted_pair_register": omitted,
            "coisometry_residual": max_abs(
                naive_map @ naive_map.conj().T - np.eye(3)
            ),
            "gauge_effect_defect": gauge_defect,
            "relative_gauge_effect_defect": relative_gauge_defect,
            "labels_seen_on_each_Cech_orbit": orbit_label_count,
            "compressed_physical_effect_mismatch": physical_mismatch,
            "compressed_physical_response": compressed_response,
        })
        worst_naive_relative_gauge_defect = max(
            worst_naive_relative_gauge_defect, relative_gauge_defect
        )
        worst_naive_physical_mismatch = max(
            worst_naive_physical_mismatch, physical_mismatch
        )

    # Publishing a raw pair representative distinguishes all nine elements of
    # a Cech orbit and ejects 8/9 of an invariant state's norm from the physical
    # quotient subspace.  Gauge-invariant publications do not.
    seed_raw = raw_labels[0]
    seed_orbit = tuple(
        tuple(add(entry, translation) for entry in seed_raw)
        for translation in labels
    )
    publication_survival = {
        "none": partition_survival_on_orbit(seed_orbit, lambda raw: 0),
        "one_raw_pair_register": partition_survival_on_orbit(
            seed_orbit, lambda raw: raw[0]
        ),
        "complete_raw_pair_triple": partition_survival_on_orbit(
            seed_orbit, lambda raw: raw
        ),
        "Cech_invariant_pair_difference": partition_survival_on_orbit(
            seed_orbit, lambda raw: subtract(raw[0], raw[2])
        ),
        "terminal_d": partition_survival_on_orbit(seed_orbit, direct_d),
    }

    # Every previously studied physical publication instrument descends by
    # J A_f J*.  Its full-raw Stinespring completion acts as identity on the
    # orthogonal, nonphysical presentation sector.  Bell locality is tested on
    # the physical quotient with the certified boundary-neutral cycle factor.
    publication_rows = []
    worst_publication_cp = 0.0
    worst_descended_pullback = 0.0
    worst_neutral_bell = 0.0
    rng = np.random.default_rng(8272026)
    state_controls = []
    for _ in range(18):
        state = rng.normal(size=243) + 1j * rng.normal(size=243)
        state /= np.linalg.norm(state)
        state_controls.append(state)

    for publication_name in PUBLICATIONS:
        partition = delayed.partition_data(physical_histories, publication_name)
        selected = physical_effect * partition["mask"]
        rejected = (np.eye(81, dtype=complex) - physical_effect) * partition["mask"]
        normalization_residual = max_abs(
            selected + rejected - np.eye(81, dtype=complex)
        )
        positivity_residual = max(
            0.0,
            -float(np.min(np.linalg.eigvalsh(selected))),
            -float(np.min(np.linalg.eigvalsh(rejected))),
        )
        selected_sqrt = positive_sqrt(selected)
        rejected_sqrt = positive_sqrt(rejected)
        cp_residual = max_abs(
            selected_sqrt.conj().T @ selected_sqrt
            + rejected_sqrt.conj().T @ rejected_sqrt
            - np.eye(81, dtype=complex)
        )

        # Pulling J A J* back through the Cech quotient returns A exactly.
        quotient_identity = cech_fold @ cech_embedding
        descended_pullback_residual = max_abs(
            quotient_identity @ selected @ quotient_identity - selected
        )

        joint_selected = np.kron(selected, np.eye(3, dtype=complex))
        joint_rejected = np.kron(rejected, np.eye(3, dtype=complex))
        bell_cross_residual = 0.0
        for state in state_controls:
            matrix = state.reshape(81, 3)
            reduced = matrix @ matrix.conj().T
            local_selected = delayed.trace_real(selected @ reduced)
            local_rejected = delayed.trace_real(rejected @ reduced)
            joint_selected_probability = float(np.real_if_close(
                np.vdot(state, joint_selected @ state)
            ))
            joint_rejected_probability = float(np.real_if_close(
                np.vdot(state, joint_rejected @ state)
            ))
            bell_cross_residual = max(
                bell_cross_residual,
                abs(joint_selected_probability * local_rejected
                    - joint_rejected_probability * local_selected),
            )

        response = float(
            np.max(np.linalg.eigvalsh(selected))
            - np.min(np.linalg.eigvalsh(selected))
        )
        publication_rows.append({
            "publication": publication_name,
            "physical_response": response,
            "CP_normalization_residual": max(
                normalization_residual, positivity_residual, cp_residual
            ),
            "Cech_descended_pullback_residual": descended_pullback_residual,
            "boundary_neutral_Bell_cross_ratio_residual": bell_cross_residual,
        })
        worst_publication_cp = max(
            worst_publication_cp,
            normalization_residual,
            positivity_residual,
            cp_residual,
        )
        worst_descended_pullback = max(
            worst_descended_pullback, descended_pullback_residual
        )
        worst_neutral_bell = max(worst_neutral_bell, bell_cross_residual)

    field_relation_table = [
        {
            "prime": prime,
            "diagonal_shift_of_symmetric_pair_sum": 3 % prime,
            "symmetric_sum_descends": 3 % prime == 0,
        }
        for prime in (2, 3, 5, 7)
    ]

    checks = {
        "raw_pair_map_has_exact_diagonal_Cech_kernel": (
            pair_boundary_rank == 4
            and relation_rank == 2
            and relation_kernel_residual == 0
        ),
        "Cech_fold_is_9_to_1_coisometry": (
            cech_coisometry_residual < TOL
            and len(fiber_counts) == 81
            and set(fiber_counts.values()) == {9}
            and orbit_residual == 0
        ),
        "direct_Hesse_read_equals_Cech_then_physical_read": (
            composed_map_residual < TOL
            and hesse_map_composition_residual < TOL
            and raw_coisometry_residual < TOL
            and physical_pullback_residual < TOL
        ),
        "Hesse_instrument_is_exactly_Cech_gauge_invariant": (
            gauge_map_residual < TOL
            and gauge_effect_residual < TOL
            and embedding_gauge_residual < TOL
        ),
        "all_pair_orders_and_parenthesizations_sew": (
            pair_order_residual == 0
            and parenthesization_residual == 0
            and symmetric_d_residual == 0
            and pair_permutation_residual < TOL
        ),
        "choosing_two_independent_pair_registers_fails_descent": (
            all(row["coisometry_residual"] < TOL for row in naive_rows)
            and worst_naive_relative_gauge_defect > 0.5
            and worst_naive_physical_mismatch > 1.0e-3
            and minimum_naive_orbit_label_count == 9
        ),
        "publishing_a_Cech_representative_leaks_8_over_9": (
            abs(publication_survival["one_raw_pair_register"] - 1.0 / 9.0) < TOL
            and abs(publication_survival["complete_raw_pair_triple"] - 1.0 / 9.0) < TOL
            and abs(publication_survival["Cech_invariant_pair_difference"] - 1.0) < TOL
            and abs(publication_survival["terminal_d"] - 1.0) < TOL
        ),
        "all_physical_publication_instruments_descend_and_are_CP": (
            worst_publication_cp < TOL and worst_descended_pullback < TOL
        ),
        "all_descended_instruments_are_neutral_spectator_Bell_local": (
            worst_neutral_bell < TOL
        ),
        "symmetric_pair_sum_descent_is_characteristic_three_specific": (
            [row["symmetric_sum_descends"] for row in field_relation_table]
            == [False, True, False, False]
        ),
    }

    result = {
        "experiment": (
            "Cech composition of simultaneous pairwise cut-flux instruments"
        ),
        "ledger": {
            "decoration_group": "K=F3^2",
            "oriented_pair_registers": ["z01", "z12", "z20"],
            "raw_pair_register_count": len(raw_labels),
            "Cech_relation": "(z01,z12,z20) ~ (z01+t,z12+t,z20+t)",
            "relation_rank_over_F3": relation_rank,
            "physical_closed_history_count": len(physical_histories),
            "representatives_per_physical_history": sorted(set(fiber_counts.values())),
            "pair_boundary_rank": pair_boundary_rank,
        },
        "Hesse_descent": {
            "physical_label": "d=k0-k1",
            "raw_pair_formula_in_characteristic_three": (
                "d=-(z01+z12+z20)"
            ),
            "Cech_fold_coisometry_residual": cech_coisometry_residual,
            "direct_vs_composed_fold_residual": composed_map_residual,
            "direct_vs_composed_Hesse_map_residual": (
                hesse_map_composition_residual
            ),
            "raw_Hesse_coisometry_residual": raw_coisometry_residual,
            "physical_effect_pullback_residual": physical_pullback_residual,
            "gauge_map_residual": gauge_map_residual,
            "gauge_effect_residual": gauge_effect_residual,
            "pair_permutation_residual": pair_permutation_residual,
        },
        "sewing": {
            "pair_order_residual": pair_order_residual,
            "parenthesization_residual": parenthesization_residual,
            "symmetric_d_residual": symmetric_d_residual,
        },
        "naive_independent_pair_controls": naive_rows,
        "publication_of_raw_representatives": {
            "physical_subspace_survival": publication_survival,
            "one_pair_or_full_raw_leakage": 1.0 - 1.0 / 9.0,
        },
        "publication_rows": publication_rows,
        "worst_publication_residuals": {
            "CP_normalization": worst_publication_cp,
            "Cech_pullback": worst_descended_pullback,
            "neutral_spectator_Bell": worst_neutral_bell,
        },
        "field_relation_table": field_relation_table,
        "checks": checks,
        "premortem": {
            "analytical_test_first": (
                "exact K^3 boundary map, diagonal kernel, and finite Kraus identities"
            ),
            "observable": (
                "Cech-invariant physical effects, quotient-subspace survival, and "
                "register-matched Bell cross-ratios"
            ),
            "smuggled_assumption": (
                "the Hesse comparison remains additional boundary structure; the "
                "test asks only whether it descends and composes"
            ),
            "algorithm_artifact": (
                "all 729 raw representatives, nine relation shifts, six pair orders, "
                "both parenthesizations, and ten publications are exhausted"
            ),
            "effect_size": (
                "publishing a redundant representative ejects exactly 8/9 of an "
                "invariant state's support from the physical quotient"
            ),
            "simplest_alternative": (
                "the success is the Cech boundary identity plus characteristic-three "
                "cancellation, not an emergent numerical coincidence"
            ),
            "falsifier": (
                "a non-diagonal kernel, order-dependent composite map, failed CP "
                "pullback, or residual Bell dependence after quotienting"
            ),
        },
        "decision": {
            "pairwise_flux_instruments_compose_after_Cech_quotient": all(
                checks.values()
            ),
            "independent_pairwise_flux_registers_are_physical": False,
            "Cech_invariant_publications_are_allowed": all(checks.values()),
            "raw_pair_representative_publication_is_allowed": False,
            "arbitrary_cover_descent_theorem_proved": False,
            "structural_rule": (
                "form the Cech-invariant event-boundary ledger before applying or "
                "publishing the quantum read; never instrument redundant pair charts"
            ),
            "next_gate": (
                "promote the finite construction to a chain-complex theorem: show "
                "that any read factoring through the total boundary kernel inherits "
                "associativity and register-aware Bell locality under refinement"
            ),
        },
    }

    def default(value):
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(type(value).__name__)

    output = HERE / "append_only_cech_flux_instrument_gate.json"
    output.write_text(
        json.dumps(result, indent=2, default=default) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, default=default))
    if not all(checks.values()):
        raise AssertionError("Cech flux instrument gate failed")


if __name__ == "__main__":
    main()
