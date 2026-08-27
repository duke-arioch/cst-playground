"""Classify the minimal future-geometry carrier and test local realizability.

The mature Wilson response has three geometry outputs but only two independent
record-conditioned amplitude columns.  This script first constructs the exact
minimal rank factorization, then asks whether such a carrier can generate a
finite causal-geometry motif by ordinary append-only Markov growth.

The distinction is essential: an internal predictive carrier may reproduce a
terminal amplitude matrix while failing to provide a Bell-local one-event
genesis law for the causal geometry itself.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import append_only_archive_joint_kernel_gate as joint  # noqa: E402
import common_past_retained_record_genesis_gate as common  # noqa: E402


peer = joint.peer
TOL = 1.0e-10
JSON_PATH = HERE / "minimal_future_geometry_carrier_gate.json"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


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


def permutation_matrix(mapping):
    matrix = np.zeros((len(mapping), len(mapping)), dtype=complex)
    for source, target in enumerate(mapping):
        matrix[target, source] = 1.0
    return matrix


def gl2_mod3():
    matrices = []
    for entries in itertools.product(range(3), repeat=4):
        matrix = np.asarray(entries, dtype=int).reshape(2, 2)
        determinant = int(round(np.linalg.det(matrix))) % 3
        if determinant != 0:
            matrices.append(matrix)
    return tuple(matrices)


def normalized_mature_amplitudes(couplings):
    relation, vertices, _write, archives, classes = common.common_past_root()
    kernels = {
        h: joint.joint_kernel(
            relation, vertices, couplings, h, archives, classes
        )
        for h in peer.GROUP
    }
    amplitude = np.zeros((3, len(peer.GROUP)), dtype=float)
    for column, h in enumerate(peer.GROUP):
        total = sum(kernels[h]["raw"][archive] for archive in archives)
        for row, archive in enumerate(archives):
            amplitude[row, column] = math.sqrt(
                kernels[h]["raw"][archive] / total
            )
    baseline_nontrivial = np.asarray([
        kernels[peer.ZERO]["baseline"][archives[1]],
        kernels[peer.ZERO]["baseline"][archives[2]],
    ])
    split = baseline_nontrivial / np.sum(baseline_nontrivial)
    return amplitude, split


def carrier_factorization_audit():
    group_size = len(peer.GROUP)
    family_rows = []
    all_targets = []
    maximum_reconstruction_residual = 0.0
    maximum_preparation_isometry_residual = 0.0
    maximum_decoder_isometry_residual = 0.0
    maximum_full_isometry_residual = 0.0
    maximum_covariance_residual = 0.0
    minimum_rank1_error = math.inf

    record_actions = []
    for matrix in gl2_mod3():
        mapping = tuple(
            peer.INDEX[tuple(int(value) for value in
                             (matrix @ np.asarray(h, dtype=int)) % 3)]
            for h in peer.GROUP
        )
        record_actions.append(permutation_matrix(mapping))

    carrier_columns = np.asarray([
        [
            math.sqrt(peer.wilson_fraction(h)),
            math.sqrt(1.0 - peer.wilson_fraction(h)),
        ]
        for h in peer.GROUP
    ]).T
    carrier_gram = carrier_columns.T @ carrier_columns
    zero_column = carrier_columns[:, peer.INDEX[peer.ZERO]]
    nonzero_column = carrier_columns[:, next(
        peer.INDEX[h] for h in peer.GROUP if h != peer.ZERO
    )]
    orbit_overlap = float(np.dot(zero_column, nonzero_column))

    # Retain the orthogonal h record while preparing the two-dimensional
    # predictive state.  This controlled preparation is an isometry even
    # though the two orbit states themselves are nonorthogonal.
    preparation = np.zeros((group_size * 2, group_size), dtype=complex)
    for h_index in range(group_size):
        preparation[2 * h_index:2 * h_index + 2, h_index] = (
            carrier_columns[:, h_index]
        )

    for family, couplings in peer.coupling_families().items():
        target, split = normalized_mature_amplitudes(couplings)
        all_targets.append(target)
        decoder = np.asarray([
            [1.0, 0.0],
            [0.0, math.sqrt(split[0])],
            [0.0, math.sqrt(split[1])],
        ], dtype=complex)
        reconstruction = decoder @ carrier_columns

        full_decoder = np.kron(np.eye(group_size), decoder)
        full_growth = full_decoder @ preparation
        expected_full = np.zeros_like(full_growth)
        for h_index in range(group_size):
            expected_full[3 * h_index:3 * h_index + 3, h_index] = (
                target[:, h_index]
            )

        singular_values = np.linalg.svd(target, compute_uv=False)
        rank = int(np.linalg.matrix_rank(target, tol=TOL))
        rank1_error = float(np.linalg.norm(singular_values[1:]))
        minimum_rank1_error = min(minimum_rank1_error, rank1_error)

        covariance_residual = 0.0
        for action in record_actions:
            covariance_residual = max(
                covariance_residual,
                max_abs(
                    np.kron(action, np.eye(2)) @ preparation
                    - preparation @ action
                ),
                max_abs(
                    np.kron(action, np.eye(3)) @ full_growth
                    - full_growth @ action
                ),
            )

        reconstruction_residual = max_abs(reconstruction - target)
        preparation_residual = max_abs(
            preparation.conj().T @ preparation - np.eye(group_size)
        )
        decoder_residual = max_abs(
            decoder.conj().T @ decoder - np.eye(2)
        )
        full_residual = max_abs(
            full_growth.conj().T @ full_growth - np.eye(group_size)
        )

        maximum_reconstruction_residual = max(
            maximum_reconstruction_residual, reconstruction_residual
        )
        maximum_preparation_isometry_residual = max(
            maximum_preparation_isometry_residual, preparation_residual
        )
        maximum_decoder_isometry_residual = max(
            maximum_decoder_isometry_residual, decoder_residual
        )
        maximum_full_isometry_residual = max(
            maximum_full_isometry_residual, full_residual
        )
        maximum_covariance_residual = max(
            maximum_covariance_residual, covariance_residual
        )

        family_rows.append({
            "family": family,
            "target_rank": rank,
            "singular_values": singular_values,
            "best_rank1_Frobenius_error": rank1_error,
            "nontrivial_geometry_split": split,
            "reconstruction_residual": reconstruction_residual,
            "preparation_isometry_residual": preparation_residual,
            "decoder_isometry_residual": decoder_residual,
            "full_isometry_residual": full_residual,
            "GL2_covariance_residual": covariance_residual,
        })

    universal_target = np.concatenate(all_targets, axis=1)
    universal_rank = int(np.linalg.matrix_rank(universal_target, tol=TOL))
    universal_singular_values = np.linalg.svd(
        universal_target, compute_uv=False
    )

    return {
        "record_orbits": ["h=0", "h!=0"],
        "geometry_outputs": 3,
        "per_fixed_CSG_family_minimal_carrier_dimension": 2,
        "dimension_one_excluded": minimum_rank1_error > TOL,
        "minimum_best_rank1_error": minimum_rank1_error,
        "orbit_carrier_overlap": orbit_overlap,
        "expected_orbit_overlap": math.sqrt(3.0) / 2.0,
        "carrier_gram": carrier_gram,
        "families": family_rows,
        "maximum_reconstruction_residual": (
            maximum_reconstruction_residual
        ),
        "maximum_preparation_isometry_residual": (
            maximum_preparation_isometry_residual
        ),
        "maximum_decoder_isometry_residual": (
            maximum_decoder_isometry_residual
        ),
        "maximum_full_isometry_residual": maximum_full_isometry_residual,
        "maximum_GL2_covariance_residual": maximum_covariance_residual,
        "single_decoder_across_all_test_CSG_families_rank": universal_rank,
        "single_decoder_singular_values": universal_singular_values,
        "family_dependent_decoder_reason": (
            "the A1/A2 baseline CSG split changes with the physical CSG "
            "couplings; a fixed theory uses one decoder, while a decoder "
            "for all four control families would require dimension three"
        ),
        "pass": (
            all(row["target_rank"] == 2 for row in family_rows)
            and maximum_reconstruction_residual < TOL
            and maximum_preparation_isometry_residual < TOL
            and maximum_decoder_isometry_residual < TOL
            and maximum_full_isometry_residual < TOL
            and maximum_covariance_residual < TOL
        ),
        "interpretation": (
            "For any fixed CSG law, a two-dimensional predictive carrier is "
            "necessary and sufficient to reproduce the mature conditional "
            "amplitudes.  It is a rank factorization, not yet a causal-growth "
            "realization."
        ),
    }


def future_motif_census():
    # Event 0 is a common cap/readiness event.  With one future event there is
    # only one causal geometry.  With two there are exactly chain and fork.
    one = frozenset({(0, 1)})
    chain = frozenset({(0, 1), (0, 2), (1, 2)})
    fork = frozenset({(0, 1), (0, 2)})
    motifs = {
        "one_future_event": one,
        "two_event_chain": chain,
        "two_event_fork": fork,
    }

    def extensions(relation, events):
        output = []
        for order in itertools.permutations(events):
            positions = {event: index for index, event in enumerate(order)}
            if all(
                left == 0 or positions[left] < positions[right]
                for left, right in relation if right in positions
            ):
                output.append(order)
        return tuple(output)

    rows = []
    for name, relation in motifs.items():
        future = tuple(sorted(set(range(3)) - {0})) if "two_event" in name else (1,)
        rows.append({
            "motif": name,
            "relations": relation,
            "future_events": len(future),
            "linear_extensions_after_cap": extensions(relation, future),
        })

    return {
        "one_event_unlabelled_geometry_count": 1,
        "two_event_unlabelled_geometry_count": 2,
        "rows": rows,
        "first_pure_geometry_choice_requires_two_future_events": True,
        "fork_requires_two_events_with_identical_local_precursor": True,
        "interpretation": (
            "A common maximal cap leaves no one-birth causal-geometry choice. "
            "The first choice is chain versus fork at two future events, and "
            "the fork events are spacelike copies with the same causal read."
        ),
    }


def peer_quota_audit(max_existing_peers=6):
    # x_n is the effect/multiplier for appending another event with precursor
    # exactly the common cap when n peer copies already exist.  Those peers are
    # outside the new event's causal past, so Bell spectator naturality gives
    # x_(n+1)=x_n.
    difference = np.zeros((max_existing_peers, max_existing_peers + 1))
    for row in range(max_existing_peers):
        difference[row, row] = -1.0
        difference[row, row + 1] = 1.0
    scalar_rank = int(np.linalg.matrix_rank(difference, tol=TOL))
    scalar_nullity = difference.shape[1] - scalar_rank

    # An exact two-peer program needs births at n=0,1 but none at n=2.  Set
    # x_0=1 as scale and x_2=0; the Bell equations make this inconsistent.
    bounded_matrix = np.vstack((
        difference,
        np.eye(1, max_existing_peers + 1, 0),
        np.eye(1, max_existing_peers + 1, 2),
    ))
    bounded_target = np.concatenate((
        np.zeros(max_existing_peers), np.asarray([1.0, 0.0])
    ))
    solution, _residuals, _rank, _singular = np.linalg.lstsq(
        bounded_matrix, bounded_target, rcond=None
    )
    bounded_residual = float(np.linalg.norm(
        bounded_matrix @ solution - bounded_target
    ))

    dimension_rows = []
    for dimension in (1, 2, 3):
        hermitian_coordinates = dimension ** 2
        matrix_constraint = np.kron(
            difference, np.eye(hermitian_coordinates)
        )
        rank = int(np.linalg.matrix_rank(matrix_constraint, tol=TOL))
        nullity = matrix_constraint.shape[1] - rank
        # Add E_2=0.  Together with equality of all E_n, only the zero effect
        # survives, independent of carrier dimension.
        terminal = np.zeros((hermitian_coordinates,
                             (max_existing_peers + 1)
                             * hermitian_coordinates))
        terminal[:, 2 * hermitian_coordinates:3 * hermitian_coordinates] = (
            np.eye(hermitian_coordinates)
        )
        terminated = np.vstack((matrix_constraint, terminal))
        terminated_nullity = (
            terminated.shape[1]
            - int(np.linalg.matrix_rank(terminated, tol=TOL))
        )
        dimension_rows.append({
            "carrier_dimension": dimension,
            "Hermitian_effect_coordinates": hermitian_coordinates,
            "Bell_constraint_rank": rank,
            "Bell_constraint_nullity": nullity,
            "nullity_after_forcing_no_third_peer": terminated_nullity,
        })

    return {
        "peer_counts_tested": max_existing_peers + 1,
        "scalar_Bell_constraint_matrix": difference,
        "scalar_rank": scalar_rank,
        "scalar_nullity": scalar_nullity,
        "scalar_kernel": "constant sequences x_n=x_0",
        "exact_two_peer_normalized_best_residual": bounded_residual,
        "exact_two_peer_constraints_consistent": bounded_residual < TOL,
        "carrier_dimension_controls": dimension_rows,
        "finite_dimension_changes_conclusion": False,
        "theorem": (
            "For any carrier dimension, peer births with the same immutable "
            "common-past read have one common positive effect.  If the effect "
            "is zero after k peers it was zero before the first; an exact "
            "positive finite peer quota is impossible."
        ),
    }


def minimal_chain_fork_bell_gate():
    # Cap 0 followed by one event 1.  At the two-event parent the next birth
    # can use precursor {0} (fork) or {0,1} (chain).  A constant-total mature
    # response changes the old fork multiplier when event 1 is an unread peer.
    relation = frozenset({(0, 1)})
    vertices = (0, 1)
    fork = frozenset({0})
    chain = frozenset({0, 1})
    failures = 0
    instances = 0
    maximum_bell_residual = 0.0
    maximum_normalization_residual = 0.0
    rows = []

    for family, couplings in peer.coupling_families().items():
        ideals, baseline = peer.csg_raw_weights(relation, vertices, couplings)
        denominator = peer.lambda_value(len(vertices), 0, couplings)
        pair_total = baseline[fork] + baseline[chain]
        for h in peer.GROUP:
            chain_probability = peer.wilson_fraction(h)
            deformed_fork = pair_total * (1.0 - chain_probability)
            deformed_chain = pair_total * chain_probability
            fork_multiplier = deformed_fork / baseline[fork]
            chain_multiplier = deformed_chain / baseline[chain]
            bell_residual = abs(fork_multiplier - 1.0)
            normalization_residual = abs(
                (
                    sum(baseline[ideal] for ideal in ideals)
                    - baseline[fork] - baseline[chain]
                    + deformed_fork + deformed_chain
                ) / denominator - 1.0
            )
            instances += 1
            failures += int(bell_residual > TOL)
            maximum_bell_residual = max(
                maximum_bell_residual, bell_residual
            )
            maximum_normalization_residual = max(
                maximum_normalization_residual, normalization_residual
            )
            rows.append({
                "family": family,
                "h": h,
                "fork_multiplier_after_peer": fork_multiplier,
                "chain_multiplier": chain_multiplier,
                "fork_multiplier_before_peer": 1.0,
                "Bell_residual": bell_residual,
            })

    return {
        "instances": instances,
        "failures": failures,
        "maximum_Bell_residual": maximum_bell_residual,
        "maximum_normalization_residual": maximum_normalization_residual,
        "all_parents_normalize": maximum_normalization_residual < TOL,
        "Bell_local_response_exists": failures == 0,
        "rows": rows,
        "interpretation": (
            "The smallest future chain/fork block normalizes by construction "
            "but changes the multiplier of the old fork birth after an unread "
            "peer appears.  This is the triangular obstruction in its minimal "
            "future-geometry form."
        ),
    }


def broadcasting_audit(orbit_overlap):
    # If one isometry copied both pure carrier states, preservation of inner
    # products would require s=s^2.  The mature carrier has s=sqrt(3)/2.
    cloning_inner_product_defect = abs(orbit_overlap - orbit_overlap ** 2)
    return {
        "carrier_orbit_state_overlap": orbit_overlap,
        "exact_copying_requires_overlap_in": [0.0, 1.0],
        "inner_product_copying_defect": cloning_inner_product_defect,
        "exact_quantum_broadcast_possible": cloning_inner_product_defect < TOL,
        "classical_record_regeneration_possible": True,
        "interpretation": (
            "The minimal coherent carrier cannot be copied into independent "
            "spacelike branches.  Because h itself is an orthogonal retained "
            "record, branches may instead regenerate the carrier from h, but "
            "then it is unlimited shared data rather than a consumable token "
            "and cannot enforce a finite peer quota."
        ),
    }


def main():
    factorization = carrier_factorization_audit()
    motifs = future_motif_census()
    quota = peer_quota_audit()
    chain_fork = minimal_chain_fork_bell_gate()
    broadcasting = broadcasting_audit(
        factorization["orbit_carrier_overlap"]
    )

    gates = {
        "dimension_two_algebraic_carrier_exists": factorization["pass"],
        "dimension_one_is_excluded": factorization["dimension_one_excluded"],
        "one_future_birth_has_multiple_causal_geometries": (
            motifs["one_event_unlabelled_geometry_count"] > 1
        ),
        "finite_peer_quota_is_Bell_local": quota[
            "exact_two_peer_constraints_consistent"
        ],
        "minimal_chain_fork_scalar_response_is_Bell_local": chain_fork[
            "Bell_local_response_exists"
        ],
        "minimal_coherent_carrier_can_be_broadcast": broadcasting[
            "exact_quantum_broadcast_possible"
        ],
    }
    result = {
        "experiment": "minimal future-geometry carrier classification",
        "premortem": {
            "analytical_first": (
                "rank factorization and Bell peer constraints precede all "
                "finite motif checks"
            ),
            "observable": (
                "conditional mature amplitudes, actual causal motifs, and "
                "internal decorations are distinguished"
            ),
            "smuggled_assumption": (
                "the three-output decoder is a tested modeling object, not "
                "claimed to follow from CST"
            ),
            "algorithm_artifact": (
                "all minimal future natural orders and peer counts through six"
            ),
            "effect_size": "exact ranks, nullities, and finite Bell residuals",
            "simplest_alternative": (
                "the rank-two carrier may only re-encode the classical h record"
            ),
            "falsifier": (
                "a nonconstant Bell-natural peer effect or a positive exact "
                "finite quota would invalidate the obstruction"
            ),
        },
        "carrier_factorization": factorization,
        "future_motif_census": motifs,
        "peer_quota": quota,
        "minimal_chain_fork_gate": chain_fork,
        "broadcasting": broadcasting,
        "gates": gates,
        "decision": (
            "a minimal rank-two predictive carrier exists algebraically, but "
            "no finite immutable common-past carrier realizes the certified "
            "response as an exact bounded causal-geometry program under "
            "ordinary Bell-local one-event Markov growth; the surviving "
            "rank-two object is a cylinder bond or an internal decoration"
        ),
        "next_gate": (
            "construct the bond-two common-cap cylinder with a physical final "
            "cap comparison, and test coherent pullback, strong positivity, "
            "and whether the cap functional is selected rather than an eraser"
        ),
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== minimal future-geometry carrier gate ===")
    print("fixed-family carrier dimensions:", [
        row["target_rank"] for row in factorization["families"]
    ])
    print("max factorization/covariance residual: %.3e / %.3e" % (
        factorization["maximum_reconstruction_residual"],
        factorization["maximum_GL2_covariance_residual"],
    ))
    print("universal decoder rank:",
          factorization["single_decoder_across_all_test_CSG_families_rank"])
    print("exact two-peer quota residual: %.6f" %
          quota["exact_two_peer_normalized_best_residual"])
    print("chain/fork Bell failures:", chain_fork["failures"], "/",
          chain_fork["instances"], "max %.6f" %
          chain_fork["maximum_Bell_residual"])
    print("carrier copying defect: %.6f" %
          broadcasting["inner_product_copying_defect"])
    print("gates:", gates)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
