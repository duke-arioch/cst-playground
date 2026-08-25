"""Reduced-H0 cut-flux Bell gate for the two-vertex overlap.

Start with the K_(3,3) three-top core and append one incomparable top above
two of its minima.  The new V-shaped support is a tree, but its intersection
with the old core consists of two disconnected events.  Mayer--Vietoris then
adds one final H1 direction, canonically labelled by the reduced-H0 cut flux.

The gate tests whether that flux is exactly the extra register needed by the
delayed-publication Hesse continuation.  It separates three requirements:
inherit the certified zero-flux effect, retain S3 covariance of the three old
tops, and impose Bell comparisons only between equal read classes.  It also
tests every publication-conditioned CP instrument and a coherent flux-erasure
control.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import append_only_delayed_publication_instrument as delayed  # noqa: E402
from append_only_hesse_cech_descent_gate import gl2  # noqa: E402
from append_only_homology_pushforward_gate import (  # noqa: E402
    mod_rank,
    nullspace_mod,
    span_set,
)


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


def oriented_incidence(vertex_count, edges):
    incidence = np.zeros((vertex_count, len(edges)), dtype=int)
    for column, (source, target) in enumerate(edges):
        incidence[source, column] = -1
        incidence[target, column] = 1
    return incidence % MOD


def geometry():
    # Core vertices: minima a0,a1,a2 and old tops t0,t1,t2.
    # The new top s=6 is above a0,a1 only.  Its support intersects the core
    # in the disconnected two-point set {a0,a1}.
    core_edges = tuple(
        (minimum, top)
        for top in (3, 4, 5)
        for minimum in (0, 1, 2)
    )
    attachment_edges = ((0, 6), (1, 6))
    final_edges = core_edges + attachment_edges
    final_incidence = oriented_incidence(7, final_edges)
    core_incidence = final_incidence[np.ix_(range(6), range(9))]
    attachment_incidence = final_incidence[np.ix_((0, 1, 6), (9, 10))]
    core_basis = nullspace_mod(core_incidence)
    attachment_basis = nullspace_mod(attachment_incidence)
    final_basis = nullspace_mod(final_incidence)
    core_push = np.zeros((11, core_basis.shape[1]), dtype=int)
    core_push[:9, :] = core_basis
    return {
        "core_edges": core_edges,
        "attachment_edges": attachment_edges,
        "final_edges": final_edges,
        "final_incidence": final_incidence,
        "core_incidence": core_incidence,
        "attachment_incidence": attachment_incidence,
        "core_basis": core_basis,
        "attachment_basis": attachment_basis,
        "final_basis": final_basis,
        "core_push": core_push,
    }


def flux_sum(flux):
    # The three old top cuts sum to r(g)=(-g,+g).  Its boundary on the three
    # minima is (+g,-g,0), cancelling the new V-chain boundary.
    return ((-flux) % MOD, flux % MOD)


def extended_histories(labels, flux):
    aggregate = np.asarray(flux_sum(flux), dtype=int)
    histories = []
    for first in labels:
        for second in labels:
            third = tuple(
                (aggregate - np.asarray(first) - np.asarray(second)) % MOD
            )
            histories.append((first, second, third))
    return tuple(histories)


def core_edge_chain(history):
    chain = []
    for first, second in history:
        chain.extend((first, second, (-first - second) % MOD))
    return np.asarray(chain, dtype=int) % MOD


def final_edge_chain(history, flux):
    return np.concatenate((
        core_edge_chain(history),
        np.asarray((flux, -flux), dtype=int) % MOD,
    )) % MOD


def permutation_matrix(mapping):
    operator = np.zeros((len(mapping), len(mapping)), dtype=complex)
    operator[mapping, np.arange(len(mapping))] = 1.0
    return operator


def chart_permutation(labels, chart):
    index = {label: position for position, label in enumerate(labels)}
    mapping = [
        index[tuple((chart @ np.asarray(label, dtype=int)) % MOD)]
        for label in labels
    ]
    return permutation_matrix(mapping)


def quotient_fold(histories, labels, chart):
    index = {label: position for position, label in enumerate(labels)}
    fold = np.zeros((len(labels), len(histories)), dtype=complex)
    for column, history in enumerate(histories):
        difference = (
            np.asarray(history[0], dtype=int)
            - np.asarray(history[1], dtype=int)
        ) % MOD
        quotient = tuple((chart @ difference) % MOD)
        fold[index[quotient], column] = 1.0 / 3.0
    return fold


def hesse_effect(histories, labels, comparison, chart):
    fold = quotient_fold(histories, labels, chart)
    hesse_map = comparison @ fold
    return hesse_map.conj().T @ hesse_map


def top_action(histories, permutation):
    index = {history: position for position, history in enumerate(histories)}
    mapping = [
        index[tuple(history[permutation[position]] for position in range(3))]
        for history in histories
    ]
    return permutation_matrix(mapping)


def symmetry_residual(effect, histories):
    return max(
        max_abs(action.conj().T @ effect @ action - effect)
        for action in (
            top_action(histories, permutation)
            for permutation in itertools.permutations(range(3))
        )
    )


def block_diagonal(blocks):
    block_size = blocks[0].shape[0]
    result = np.zeros(
        (block_size * len(blocks), block_size * len(blocks)), dtype=complex
    )
    for block_index, block in enumerate(blocks):
        start = block_index * block_size
        result[start:start + block_size, start:start + block_size] = block
    return result


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def ratio_witness(first_effect, second_effect):
    difference = second_effect - first_effect
    values, vectors = np.linalg.eigh(difference)
    vector = vectors[:, int(np.argmax(np.abs(values)))]
    dimension = first_effect.shape[0]
    density = (
        0.5 * np.outer(vector, vector.conj())
        + 0.5 * np.eye(dimension, dtype=complex) / dimension
    )
    first_probability = delayed.trace_real(first_effect @ density)
    second_probability = delayed.trace_real(second_effect @ density)
    first_ratio = first_probability / (1.0 - first_probability)
    second_ratio = second_probability / (1.0 - second_probability)
    return {
        "first_probability": first_probability,
        "second_probability": second_probability,
        "first_ratio": first_ratio,
        "second_ratio": second_ratio,
        "ratio_shift": abs(second_ratio - first_ratio),
    }


def main():
    geo = geometry()
    labels, _states, comparison, _parity = delayed.hesse_frame()
    histories_by_flux = {
        flux: extended_histories(labels, flux) for flux in range(MOD)
    }

    # Exact Mayer--Vietoris geometry and the canonical connecting coordinate.
    core_rank = geo["core_basis"].shape[1]
    attachment_rank = geo["attachment_basis"].shape[1]
    final_rank = geo["final_basis"].shape[1]
    embedded_core_rank = mod_rank(geo["core_push"])
    final_records = set()
    sector_records = {}
    boundary_residual = 0
    recovered_flux_residual = 0
    for flux, histories in histories_by_flux.items():
        records = set()
        for history in histories:
            record = final_edge_chain(history, flux)
            records.add(tuple(record.tolist()))
            final_records.add(tuple(record.tolist()))
            boundary_residual = max(
                boundary_residual,
                int(np.max((geo["final_incidence"] @ record) % MOD)),
            )
            recovered_flux_residual = max(
                recovered_flux_residual,
                int((record[9] - flux) % MOD),
                int((record[10] + flux) % MOD),
            )
        sector_records[flux] = records
    final_span_residual = int(final_records != span_set(geo["final_basis"]))
    sector_overlap_count = sum(
        len(sector_records[first] & sector_records[second])
        for first in range(MOD) for second in range(first + 1, MOD)
    )

    # The V support is a tree, so each displayed boundary has one unique lift.
    lift_uniqueness_residual = 0
    for flux in range(MOD):
        chain = np.asarray((flux, -flux), dtype=int) % MOD
        target = np.asarray((-flux, flux, 0), dtype=int) % MOD
        lift_uniqueness_residual = max(
            lift_uniqueness_residual,
            int(np.max((geo["attachment_incidence"] @ chain - target) % MOD)),
        )

    identity_chart = np.eye(2, dtype=int)
    zero_effect = hesse_effect(
        histories_by_flux[0], labels, comparison, identity_chart
    )
    zero_symmetry_residual = symmetry_residual(
        zero_effect, histories_by_flux[0]
    )
    inherited_nonzero_residual = max(
        symmetry_residual(
            hesse_effect(histories_by_flux[flux], labels, comparison, identity_chart),
            histories_by_flux[flux],
        )
        for flux in (1, 2)
    )
    inherited_effect_scale = max_abs(zero_effect)
    inherited_nonzero_relative_residual = (
        inherited_nonzero_residual / inherited_effect_scale
    )

    # Exhaust the 48 decoration charts.  A chart passes only if its pulled-back
    # effect is invariant in both nonzero affine cut sectors.
    chart_rows = []
    passing_charts = []
    passing_effects = []
    for chart in gl2():
        flux_residuals = []
        effects = []
        for flux in (1, 2):
            effect = hesse_effect(
                histories_by_flux[flux], labels, comparison, chart
            )
            effects.append(effect)
            flux_residuals.append(
                symmetry_residual(effect, histories_by_flux[flux])
            )
        residual = max(flux_residuals)
        transported_flux = tuple(
            (chart @ np.asarray(flux_sum(1), dtype=int)) % MOD
        )
        row = {
            "chart": chart.tolist(),
            "transported_unit_flux": transported_flux,
            "nonzero_sector_S3_residual": residual,
            "passes": residual < TOL,
        }
        chart_rows.append(row)
        if row["passes"]:
            passing_charts.append(chart)
            passing_effects.append(effects[0])

    distinct_passing_effects = []
    for effect in passing_effects:
        if not any(max_abs(effect - previous) < TOL
                   for previous in distinct_passing_effects):
            distinct_passing_effects.append(effect)
    adapted_chart = min(
        passing_charts, key=lambda matrix: tuple(int(x) for x in matrix.flat)
    )
    adapted_effects = {
        flux: hesse_effect(
            histories_by_flux[flux], labels, comparison,
            identity_chart if flux == 0 else adapted_chart,
        )
        for flux in range(MOD)
    }
    adapted_nonzero_residual = max(
        symmetry_residual(adapted_effects[flux], histories_by_flux[flux])
        for flux in (1, 2)
    )
    inherited_to_adapted_distance = min(
        max_abs(effect - zero_effect) for effect in distinct_passing_effects
    )
    inherited_to_adapted_relative_distance = (
        inherited_to_adapted_distance / inherited_effect_scale
    )

    # The flux-conditioned direct sum inherits the certified effect at g=0
    # and uses an interface-adapted effect in the two nonzero sectors.
    conditioned_effect = block_diagonal([
        adapted_effects[flux] for flux in range(MOD)
    ])
    conditioned_complement = np.eye(243, dtype=complex) - conditioned_effect
    conditioned_cp_residual = max_abs(
        positive_sqrt(conditioned_effect).conj().T
        @ positive_sqrt(conditioned_effect)
        + positive_sqrt(conditioned_complement).conj().T
        @ positive_sqrt(conditioned_complement)
        - np.eye(243, dtype=complex)
    )
    global_action_residual = 0.0
    for permutation in itertools.permutations(range(3)):
        action = block_diagonal([
            top_action(histories_by_flux[flux], permutation)
            for flux in range(MOD)
        ])
        global_action_residual = max(
            global_action_residual,
            max_abs(action.conj().T @ conditioned_effect @ action
                    - conditioned_effect),
        )

    # Coherently deleting the flux output is not the same as retaining it and
    # ignoring its value.  It projects onto |+> in the flux factor and makes a
    # purportedly unread register observable to the continuation.
    plus_flux = np.ones(3, dtype=complex) / np.sqrt(3.0)
    plus_projector = np.outer(plus_flux, plus_flux.conj())
    erase_effect = np.kron(plus_projector, adapted_effects[1])
    erase_complement = np.eye(243, dtype=complex) - erase_effect
    flux_dephase_mask = np.kron(
        np.eye(3, dtype=bool), np.ones((81, 81), dtype=bool)
    )
    coherent_erase_off_block_residual = max_abs(
        erase_effect - erase_effect * flux_dephase_mask
    )
    coherent_erase_relative_off_block = (
        coherent_erase_off_block_residual / max_abs(erase_effect)
    )
    erase_cp_residual = max_abs(
        positive_sqrt(erase_effect).conj().T @ positive_sqrt(erase_effect)
        + positive_sqrt(erase_complement).conj().T
        @ positive_sqrt(erase_complement)
        - np.eye(243, dtype=complex)
    )
    values, vectors = np.linalg.eigh(adapted_effects[1])
    selected_vector = vectors[:, int(np.argmax(values))]
    rejected_vector = vectors[:, int(np.argmin(values))]
    balanced_core = selected_vector + rejected_vector
    balanced_core /= np.linalg.norm(balanced_core)
    orthogonal_flux = np.asarray((1.0, -1.0, 0.0), dtype=complex) / np.sqrt(2.0)
    erase_ratios = []
    for flux_state in (plus_flux, orthogonal_flux):
        state = np.kron(flux_state, balanced_core)
        selected_probability = float(np.real_if_close(
            np.vdot(state, erase_effect @ state)
        ))
        erase_ratios.append(
            selected_probability / (1.0 - selected_probability)
        )
    erase_ratio_shift = abs(erase_ratios[1] - erase_ratios[0])

    # Publication-conditioned Bell ledger.  The zero and nonzero flux blocks
    # may differ only because flux is included in the read signature.  Any
    # further boundary-neutral spectator must remain an identity factor.
    publication_rows = []
    worst_publication_cp = 0.0
    worst_flux_aware_spectator = 0.0
    maximum_flux_blind_mismatch = 0.0
    maximum_flux_blind_ratio_shift = 0.0
    complete_publication_mismatch = 0.0
    rng = np.random.default_rng(8262026)
    neutral_controls = []
    for _ in range(12):
        state = rng.normal(size=243) + 1j * rng.normal(size=243)
        state /= np.linalg.norm(state)
        neutral_controls.append(state)

    for publication_name in PUBLICATIONS:
        selected_blocks = []
        rejected_blocks = []
        for flux in range(MOD):
            partition = delayed.partition_data(
                histories_by_flux[flux], publication_name
            )
            selected = adapted_effects[flux] * partition["mask"]
            rejected = (
                np.eye(81, dtype=complex) - adapted_effects[flux]
            ) * partition["mask"]
            selected_blocks.append(selected)
            rejected_blocks.append(rejected)

        normalization_residual = max(
            max_abs(selected + rejected - np.eye(81, dtype=complex))
            for selected, rejected in zip(selected_blocks, rejected_blocks)
        )
        positivity_residual = max(
            0.0,
            *(-float(np.min(np.linalg.eigvalsh(operator)))
              for operator in (*selected_blocks, *rejected_blocks)),
        )
        cp_residual = max(
            max_abs(
                positive_sqrt(selected).conj().T @ positive_sqrt(selected)
                + positive_sqrt(rejected).conj().T @ positive_sqrt(rejected)
                - np.eye(81, dtype=complex)
            )
            for selected, rejected in zip(selected_blocks, rejected_blocks)
        )

        flux_blind_mismatch = max(
            max_abs(selected_blocks[flux] - selected_blocks[0])
            for flux in (1, 2)
        )
        witness = ratio_witness(selected_blocks[0], selected_blocks[1])

        # The already-certified boundary-neutral diamond supplies a nontrivial
        # unread cycle control.  For each fixed cut-flux class its effect is
        # exactly selected(g) tensor I_3.
        spectator_factor_residual = 0.0
        bell_cross_residual = 0.0
        for flux in range(MOD):
            selected = selected_blocks[flux]
            rejected = rejected_blocks[flux]
            joint_selected = np.kron(selected, np.eye(3, dtype=complex))
            joint_rejected = np.kron(rejected, np.eye(3, dtype=complex))
            blocks = joint_selected.reshape(81, 3, 81, 3)
            for first in range(3):
                for second in range(3):
                    target = selected if first == second else 0.0 * selected
                    spectator_factor_residual = max(
                        spectator_factor_residual,
                        max_abs(blocks[:, first, :, second] - target),
                    )
            for state in neutral_controls:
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

        response_by_flux = [
            float(np.max(np.linalg.eigvalsh(effect))
                  - np.min(np.linalg.eigvalsh(effect)))
            for effect in selected_blocks
        ]
        publication_rows.append({
            "publication": publication_name,
            "response_by_cut_flux": response_by_flux,
            "CP_normalization_residual": max(
                normalization_residual, positivity_residual, cp_residual
            ),
            "flux_blind_effect_mismatch": flux_blind_mismatch,
            "flux_blind_ratio_witness": witness,
            "flux_aware_neutral_spectator_factorization_residual": (
                spectator_factor_residual
            ),
            "flux_aware_Bell_cross_ratio_residual": bell_cross_residual,
        })
        worst_publication_cp = max(
            worst_publication_cp,
            normalization_residual,
            positivity_residual,
            cp_residual,
        )
        worst_flux_aware_spectator = max(
            worst_flux_aware_spectator,
            spectator_factor_residual,
            bell_cross_residual,
        )
        maximum_flux_blind_mismatch = max(
            maximum_flux_blind_mismatch, flux_blind_mismatch
        )
        maximum_flux_blind_ratio_shift = max(
            maximum_flux_blind_ratio_shift, witness["ratio_shift"]
        )
        if publication_name in (
            "event_pair_01", "event_pair_12", "event_pair_20", "full_log"
        ):
            complete_publication_mismatch = max(
                complete_publication_mismatch, flux_blind_mismatch
            )

    maximum_flux_blind_relative_mismatch = (
        maximum_flux_blind_mismatch / inherited_effect_scale
    )

    checks = {
        "core_attachment_final_cycle_ranks_are_4_0_5": (
            core_rank, attachment_rank, final_rank
        ) == (4, 0, 5),
        "two_point_overlap_contributes_one_connecting_direction": (
            embedded_core_rank == 4 and final_rank - embedded_core_rank == 1
        ),
        "cut_flux_is_canonical_and_complete": (
            len(final_records) == 243
            and final_span_residual == 0
            and sector_overlap_count == 0
            and all(len(records) == 81 for records in sector_records.values())
            and boundary_residual == 0
            and recovered_flux_residual == 0
            and lift_uniqueness_residual == 0
        ),
        "zero_flux_inherited_Hesse_effect_is_S3_invariant": (
            zero_symmetry_residual < TOL
        ),
        "naive_inherited_effect_fails_in_nonzero_flux_sectors": (
            inherited_nonzero_relative_residual > 0.5
        ),
        "exactly_12_of_48_charts_restore_nonzero_flux_covariance": (
            len(passing_charts) == 12 and adapted_nonzero_residual < TOL
        ),
        "adapted_charts_leave_six_unselected_Hesse_effects": (
            len(distinct_passing_effects) == 6
            and inherited_to_adapted_relative_distance > 0.5
        ),
        "flux_conditioned_instrument_is_CP_and_S3_covariant": (
            conditioned_cp_residual < TOL and global_action_residual < TOL
        ),
        "coherent_flux_erasure_is_CP_but_Bell_nonlocal": (
            erase_cp_residual < TOL
            and coherent_erase_relative_off_block > 0.5
            and erase_ratio_shift > 0.1
        ),
        "all_publication_conditioned_instruments_are_CP": (
            worst_publication_cp < TOL
        ),
        "cut_flux_read_restores_neutral_spectator_Bell_locality": (
            worst_flux_aware_spectator < TOL
        ),
        "erasing_cut_flux_fails_before_complete_publication": (
            maximum_flux_blind_relative_mismatch > 0.5
            and maximum_flux_blind_ratio_shift > 0.1
        ),
        "history_complete_publication_scalarizes_flux_dependence": (
            complete_publication_mismatch < TOL
        ),
    }

    result = {
        "experiment": (
            "two-vertex overlap reduced-H0 cut-flux Bell gate"
        ),
        "geometry": {
            "core": "K3,3 triple-cover Hasse graph",
            "attachment": "new incomparable top above minima a0,a1",
            "intersection": "two disconnected events {a0,a1}",
            "cycle_ranks": {
                "core": core_rank,
                "attachment": attachment_rank,
                "final": final_rank,
            },
            "embedded_core_rank": embedded_core_rank,
            "cut_flux_values": MOD,
            "records_per_flux_sector": {
                str(flux): len(records)
                for flux, records in sector_records.items()
            },
            "complete_final_cycle_count": len(final_records),
            "boundary_residual": boundary_residual,
            "cut_flux_recovery_residual": recovered_flux_residual,
            "relative_lift_residual": lift_uniqueness_residual,
        },
        "Hesse_chart_census": {
            "zero_flux_inherited_S3_residual": zero_symmetry_residual,
            "nonzero_flux_inherited_S3_residual": inherited_nonzero_residual,
            "inherited_effect_entry_scale": inherited_effect_scale,
            "nonzero_flux_inherited_relative_S3_residual": (
                inherited_nonzero_relative_residual
            ),
            "passing_adapted_charts": len(passing_charts),
            "distinct_passing_effects": len(distinct_passing_effects),
            "chosen_adapted_chart": adapted_chart.tolist(),
            "chosen_adapted_nonzero_S3_residual": adapted_nonzero_residual,
            "minimum_distance_from_inherited_effect": (
                inherited_to_adapted_distance
            ),
            "minimum_relative_distance_from_inherited_effect": (
                inherited_to_adapted_relative_distance
            ),
            "rows": chart_rows,
        },
        "conditioned_instrument": {
            "CP_normalization_residual": conditioned_cp_residual,
            "global_S3_covariance_residual": global_action_residual,
        },
        "coherent_flux_erasure_control": {
            "CP_normalization_residual": erase_cp_residual,
            "off_diagonal_flux_block_residual": (
                coherent_erase_off_block_residual
            ),
            "relative_off_diagonal_flux_block_residual": (
                coherent_erase_relative_off_block
            ),
            "same_core_flux_state_ratios": erase_ratios,
            "Bell_ratio_shift": erase_ratio_shift,
        },
        "publication_rows": publication_rows,
        "worst_publication_residuals": {
            "CP_normalization": worst_publication_cp,
            "flux_aware_neutral_spectator_Bell": worst_flux_aware_spectator,
            "flux_blind_effect_mismatch": maximum_flux_blind_mismatch,
            "flux_blind_relative_effect_mismatch": (
                maximum_flux_blind_relative_mismatch
            ),
            "flux_blind_ratio_shift": maximum_flux_blind_ratio_shift,
            "history_complete_flux_mismatch": complete_publication_mismatch,
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": (
                "exact F3 incidence, affine closure fibers, and all 48 charts"
            ),
            "observable": (
                "the canonical reduced-H0 connecting flux and normalized, "
                "cross-multiplied register-matched Bell ratios"
            ),
            "smuggled_assumption": (
                "the Hesse frame and the choice among six adapted effects remain "
                "explicit extra structure; only the need for the flux read is tested"
            ),
            "algorithm_artifact": (
                "all 243 cycles, three flux sectors, six top permutations, 48 "
                "charts, and ten publication choices are exhausted"
            ),
            "effect_size": (
                "the covariance defect is 0.866 of the effect-entry scale and "
                "the maximum finite Bell-ratio shift is about 1.058"
            ),
            "simplest_alternative": (
                "Mayer--Vietoris supplies the flux and the Hesse stabilizer of its "
                "interface line explains the 12-chart subset"
            ),
            "falsifier": (
                "no adapted chart, a non-CP conditioned instrument, or a residual "
                "neutral-spectator Bell dependence after conditioning on flux"
            ),
        },
        "decision": {
            "reduced_H0_flux_is_necessary_for_covariant_read_matching": all(
                checks.values()
            ),
            "reduced_H0_flux_is_sufficient_on_minimal_two_vertex_overlap": all(
                checks.values()
            ),
            "Hesse_frame_selected_by_flux": False,
            "arbitrary_overlap_theorem_proved": False,
            "structural_rule": (
                "retain reduced-H0 cut flux as an orthogonal read sector; within "
                "each sector transport unread boundary-neutral memory identically"
            ),
            "next_gate": (
                "test two simultaneous cut-flux interfaces and their Cech relation, "
                "asking whether pairwise flux conditioning composes associatively"
            ),
        },
    }

    def default(value):
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(type(value).__name__)

    output = HERE / "append_only_cut_flux_bell_gate.json"
    output.write_text(
        json.dumps(result, indent=2, default=default) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, default=default))
    if not all(checks.values()):
        raise AssertionError("cut-flux Bell gate failed")


if __name__ == "__main__":
    main()
