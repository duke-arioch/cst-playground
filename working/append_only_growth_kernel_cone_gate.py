"""Complete local growth-kernel cone on the minimal triple-top core.

Scope: a kernel receives the current K=F_3^2 aggregate boundary label B,
preserves that old append-basis label, and appends a new K label g.  The most
general such CP channel is encoded by a positive 81x81 matrix X with blocks

    Phi_X(|B><B'|) = |B><B'| tensor X[B,B'].

Trace preservation is Tr X[B,B]=1.  Decoration naturality is invariance of X
under the diagonal AGL(2,3) action on (B,g).  This is a complete Choi
parametrization for basis-preserving channels on this one core; it is not a
classification of arbitrary causets or channels that overwrite old records.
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

from append_only_hesse_cech_descent_gate import (  # noqa: E402
    MOD,
    add,
    closed_histories,
    gl2,
    hesse_frame,
    negate,
    permutation_matrix,
    quotient_fold,
)


TOL = 1.0e-10


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def affine_mapping(labels, matrix, translation):
    index = {label: position for position, label in enumerate(labels)}
    return tuple(
        index[tuple((matrix @ np.asarray(label, dtype=int)
                     + np.asarray(translation, dtype=int)) % MOD)]
        for label in labels
    )


def point_orbits(mappings, size):
    remaining = set(range(size))
    orbits = []
    while remaining:
        seed = next(iter(remaining))
        orbit = {mapping[seed] for mapping in mappings}
        remaining -= orbit
        orbits.append(tuple(sorted(orbit)))
    return tuple(orbits)


def orbital_partition(mappings, size):
    remaining = set(range(size * size))
    orbitals = []
    while remaining:
        seed = next(iter(remaining))
        first, second = divmod(seed, size)
        orbital = {
            mapping[first] * size + mapping[second]
            for mapping in mappings
        }
        remaining -= orbital
        orbitals.append(tuple(sorted(orbital)))
    return tuple(orbitals)


def conditional_vector(labels, same_amplitude, distinct_total_amplitude):
    """The GL-stabilizer-invariant state at base boundary B=0."""
    vector = np.zeros(len(labels), dtype=complex)
    vector[0] = same_amplitude
    vector[1:] = distinct_total_amplitude / np.sqrt(8.0)
    return vector


def coherent_append_isometry(labels, affine_translations, same, distinct):
    """V|B> = |B> tensor T_B (same|0>+distinct|nonzero>)."""
    pair_labels = tuple(itertools.product(labels, labels))
    pair_index = {pair: position for position, pair in enumerate(pair_labels)}
    base = conditional_vector(labels, same, distinct)
    operator = np.zeros((len(pair_labels), len(labels)), dtype=complex)
    for boundary_position, boundary in enumerate(labels):
        translation_mapping = affine_translations[boundary]
        translated = permutation_matrix(translation_mapping) @ base
        for new_position, amplitude in enumerate(translated):
            operator[pair_index[(boundary, labels[new_position])],
                     boundary_position] = amplitude
    return operator


def top_action(histories, permutation):
    index = {history: position for position, history in enumerate(histories)}
    mapping = tuple(
        index[tuple(history[permutation[position]] for position in range(3))]
        for history in histories
    )
    return permutation_matrix(mapping)


def reduced_core_from_pure(vector, core_dim, spectator_dim):
    matrix = vector.reshape(core_dim, spectator_dim)
    return matrix @ matrix.conj().T


def main():
    labels, _states, comparison, _parity = hesse_frame()
    label_index = {label: position for position, label in enumerate(labels)}
    pair_labels = tuple(itertools.product(labels, labels))
    pair_index = {pair: position for position, pair in enumerate(pair_labels)}
    histories = closed_histories(labels)
    history_index = {history: position for position, history in enumerate(histories)}

    affine_rows = tuple(
        (matrix, translation)
        for matrix in gl2() for translation in labels
    )
    label_mappings = tuple(
        affine_mapping(labels, matrix, translation)
        for matrix, translation in affine_rows
    )
    pair_mappings = tuple(
        tuple(pair_index[(labels[mapping[first]], labels[mapping[second]])]
              for first, second in itertools.product(range(9), repeat=2))
        for mapping in label_mappings
    )

    # Complete invariant Choi/X space.  For a permutation representation, its
    # operator commutant dimension is the number of orbitals on ordered pairs.
    pair_point_orbits = point_orbits(pair_mappings, len(pair_labels))
    pair_orbitals = orbital_partition(pair_mappings, len(pair_labels))
    orbital_size_histogram = Counter(len(orbital) for orbital in pair_orbitals)
    invariant_hermitian_dimension = len(pair_orbitals)
    # The invariant interior point X=I/9 satisfies every diagonal-block trace
    # condition.  Transitivity makes those nine conditions one independent
    # equation inside the invariant space.
    normalized_cone_affine_dimension = invariant_hermitian_dimension - 1
    interior = np.eye(81, dtype=complex) / 9.0
    interior_tp_residual = max(
        abs(float(np.trace(
            interior[np.ix_(
                [pair_index[(boundary, new)] for new in labels],
                [pair_index[(boundary, new)] for new in labels],
            )]
        ).real) - 1.0)
        for boundary in labels
    )

    # Diagonal stochastic subcone.  AGL is 2-transitive, so (B,g) has only
    # the same and distinct orbits.  Normalization leaves one interval.
    diagonal_orbit_sizes = tuple(sorted(
        (len(orbit) for orbit in pair_point_orbits), reverse=True
    ))

    # The aggregate-controlled closer is the unique incidence-conserving
    # append: k2=-(B+g).  Characteristic three makes common affine translations
    # commute with closure.
    closer = np.zeros((len(histories), len(pair_labels)), dtype=complex)
    maximum_incidence_residual = 0
    for column, (boundary, new) in enumerate(pair_labels):
        closing = negate(add(boundary, new))
        history = (boundary, new, closing)
        closer[history_index[history], column] = 1.0
        total = add(add(boundary, new), closing)
        maximum_incidence_residual = max(maximum_incidence_residual, max(total))
    closer_isometry_residual = max_abs(
        closer.conj().T @ closer - np.eye(81)
    )
    closer_affine_residual = 0.0
    for (matrix, translation), pair_mapping in zip(affine_rows, pair_mappings):
        history_mapping = tuple(
            history_index[tuple(
                tuple((matrix @ np.asarray(entry, dtype=int)
                       + np.asarray(translation, dtype=int)) % MOD)
                for entry in history
            )]
            for history in histories
        )
        closer_affine_residual = max(
            closer_affine_residual,
            max_abs(
                permutation_matrix(history_mapping) @ closer
                - closer @ permutation_matrix(pair_mapping)
            ),
        )

    # Translation maps used to transport the base conditional state at B=0.
    identity_matrix = np.eye(2, dtype=int)
    affine_translations = {
        translation: affine_mapping(labels, identity_matrix, translation)
        for translation in labels
    }

    # Strictly natural coherent isometries are exactly the CP^1 family of
    # unit vectors in span{|same>, |uniform-distinct>}.
    samples = {
        "all_equal": (1.0 + 0j, 0.0 + 0j),
        "all_distinct": (0.0 + 0j, 1.0 + 0j),
        "independent_Haar": (1.0 / 3.0, np.sqrt(8.0) / 3.0),
        "phase_twisted": (1.0 / np.sqrt(2.0), 1j / np.sqrt(2.0)),
    }
    plus = np.ones(9, dtype=complex) / 3.0
    fold, _quotient_labels = quotient_fold(histories, labels)
    terminal_map = comparison @ fold
    terminal_effect = terminal_map.conj().T @ terminal_map
    top_actions = tuple(
        top_action(histories, permutation)
        for permutation in itertools.permutations(range(3))
    )

    sample_rows = []
    output_states = {}
    maximum_isometry_residual = 0.0
    maximum_covariance_residual = 0.0
    maximum_top_sewing_residual = 0.0
    maximum_bell_residual = 0.0
    rng = np.random.default_rng(20260825)
    spectator_dim = 3
    for name, (same, distinct) in samples.items():
        append = coherent_append_isometry(
            labels, affine_translations, same, distinct
        )
        isometry_residual = max_abs(
            append.conj().T @ append - np.eye(9)
        )
        covariance_residual = 0.0
        for label_mapping, pair_mapping in zip(label_mappings, pair_mappings):
            covariance_residual = max(
                covariance_residual,
                max_abs(
                    permutation_matrix(pair_mapping) @ append
                    - append @ permutation_matrix(label_mapping)
                ),
            )
        growth = closer @ append
        final_state = growth @ plus
        output_states[name] = final_state
        top_sewing_residual = max(
            max_abs(action @ final_state - final_state)
            for action in top_actions
        )
        terminal_probability = float(np.vdot(
            final_state, terminal_effect @ final_state
        ).real)

        # Neutral-spectator naturality/Bell locality for arbitrary entangled
        # inputs: growth tensor I_S and E_terminal tensor I_S reduce exactly.
        joint_growth = np.kron(growth, np.eye(spectator_dim))
        joint_effect = np.kron(terminal_effect, np.eye(spectator_dim))
        local_heisenberg_effect = growth.conj().T @ terminal_effect @ growth
        bell_residual = 0.0
        for _ in range(10):
            vector = (
                rng.normal(size=9 * spectator_dim)
                + 1j * rng.normal(size=9 * spectator_dim)
            )
            vector /= np.linalg.norm(vector)
            output = joint_growth @ vector
            joint_probability = float(np.vdot(
                output, joint_effect @ output
            ).real)
            reduced = reduced_core_from_pure(vector, 9, spectator_dim)
            local_probability = float(np.trace(
                local_heisenberg_effect @ reduced
            ).real)
            bell_residual = max(
                bell_residual, abs(joint_probability - local_probability)
            )

        # Rank-one invariant X is an extremal ray of the complete PSD cone.
        # X blocks are |phi_B><phi_B'| and therefore rank one.
        x_vector = np.zeros(81, dtype=complex)
        for boundary_position, boundary in enumerate(labels):
            column = append[:, boundary_position]
            for new_position, new in enumerate(labels):
                x_vector[pair_index[(boundary, new)]] = column[
                    pair_index[(boundary, new)]
                ]
        x_matrix = np.outer(x_vector, x_vector.conj())
        choi_rank = int(np.sum(np.linalg.eigvalsh(x_matrix) > TOL))
        choi_invariance_residual = max(
            max_abs(
                x_matrix[np.ix_(pair_mapping, pair_mapping)] - x_matrix
            )
            for pair_mapping in pair_mappings
        )

        maximum_isometry_residual = max(
            maximum_isometry_residual, isometry_residual
        )
        maximum_covariance_residual = max(
            maximum_covariance_residual, covariance_residual,
            choi_invariance_residual,
        )
        maximum_top_sewing_residual = max(
            maximum_top_sewing_residual, top_sewing_residual
        )
        maximum_bell_residual = max(maximum_bell_residual, bell_residual)
        sample_rows.append({
            "kernel": name,
            "same_amplitude": [float(np.real(same)), float(np.imag(same))],
            "uniform_distinct_total_amplitude": [
                float(np.real(distinct)), float(np.imag(distinct))
            ],
            "isometry_residual": isometry_residual,
            "affine_covariance_residual": covariance_residual,
            "rank_one_Choi_invariance_residual": choi_invariance_residual,
            "Choi_rank": choi_rank,
            "top_birth_order_sewing_residual": top_sewing_residual,
            "neutral_spectator_Bell_residual": bell_residual,
            "terminal_Hesse_probability": terminal_probability,
        })

    pairwise_state_distances = {
        f"{first}__{second}": float(np.linalg.norm(
            output_states[first] - output_states[second]
        ))
        for first, second in itertools.combinations(samples, 2)
    }
    minimum_distinct_state_distance = min(pairwise_state_distances.values())
    hesse_probabilities = [row["terminal_Hesse_probability"] for row in sample_rows]
    hesse_response_range = max(hesse_probabilities) - min(hesse_probabilities)

    # Strict invariant vectors on pair space are exactly functions constant on
    # its two AGL orbits, confirming completeness of the CP^1 pure family.
    invariant_vector_dimension = len(pair_point_orbits)

    result = {
        "experiment": (
            "complete AGL-covariant basis-preserving CP append-kernel cone on "
            "the minimal triple-top core"
        ),
        "scope": {
            "input": "current local aggregate boundary B in F3^2",
            "output": "unchanged old append-basis label B plus new g in F3^2",
            "excluded": (
                "channels that overwrite old records, arbitrary precursor "
                "types, and arbitrary larger causets"
            ),
        },
        "complete_local_CP_cone": {
            "affine_group_size": len(affine_rows),
            "pair_space_size": len(pair_labels),
            "pair_point_orbit_sizes": diagonal_orbit_sizes,
            "operator_orbital_count": invariant_hermitian_dimension,
            "operator_orbital_size_histogram": {
                str(size): count
                for size, count in sorted(orbital_size_histogram.items())
            },
            "normalized_affine_dimension": normalized_cone_affine_dimension,
            "interior_TP_residual": interior_tp_residual,
            "cone_description": (
                "X positive semidefinite in the 27-dimensional diagonal-AGL "
                "commutant, with one independent trace-preserving equation"
            ),
        },
        "classical_diagonal_subcone": {
            "dimension": 1,
            "parameterization": (
                "p(g=B|B)=alpha; p(g!=B|B)=(1-alpha)/8, 0<=alpha<=1"
            ),
            "extreme_points": ["always_equal", "uniformly_distinct"],
        },
        "pure_coherent_extremal_family": {
            "invariant_vector_dimension": invariant_vector_dimension,
            "normalized_rays": "CP^1",
            "parameterization": (
                "u|g=B> + v/sqrt(8) sum_{g!=B}|g>, |u|^2+|v|^2=1"
            ),
            "samples": sample_rows,
            "pairwise_output_state_distances": pairwise_state_distances,
            "minimum_pairwise_output_state_distance": (
                minimum_distinct_state_distance
            ),
            "terminal_Hesse_probability_range": hesse_response_range,
        },
        "conservation_and_locality": {
            "closer": "k2=-(B+g)",
            "maximum_final_incidence_residual": maximum_incidence_residual,
            "closer_isometry_residual": closer_isometry_residual,
            "closer_affine_naturality_residual": closer_affine_residual,
            "maximum_kernel_isometry_residual": maximum_isometry_residual,
            "maximum_kernel_affine_covariance_residual": (
                maximum_covariance_residual
            ),
            "maximum_top_sewing_residual": maximum_top_sewing_residual,
            "maximum_neutral_spectator_Bell_residual": maximum_bell_residual,
        },
        "premortem": {
            "analytical_test_first": (
                "Choi positivity plus group orbitals gives the cone before "
                "testing sample kernels"
            ),
            "observable": (
                "invariant Choi dimension and physically distinct final-state "
                "and terminal-effect responses"
            ),
            "smuggled_assumption": (
                "basis-preserving append channels and pure affine decoration "
                "naturality are the declared finite scope"
            ),
            "algorithm_artifact": (
                "all 432 affine maps and all 6561 operator entries are exhausted"
            ),
            "effect_size": (
                "cone dimensions are exact; Hesse probability range measures "
                "physical inequivalence"
            ),
            "simplest_alternative": (
                "locality constrains spectator dependence but not internal "
                "boundary-conditioned dynamics"
            ),
            "falsifier": (
                "a zero-dimensional normalized cone or a single CP^1 sewing "
                "solution would establish unique dynamics"
            ),
        },
    }

    result["gates"] = {
        "complete_local_CP_cone_has_positive_dimension": (
            invariant_hermitian_dimension == 27
            and normalized_cone_affine_dimension == 26
            and interior_tp_residual < TOL
        ),
        "classical_covariant_growth_retains_one_parameter": (
            diagonal_orbit_sizes == (72, 9)
        ),
        "pure_extremal_sewing_family_is_CP1_not_unique": (
            invariant_vector_dimension == 2
            and all(row["Choi_rank"] == 1 for row in sample_rows)
            and minimum_distinct_state_distance > 0.1
        ),
        "all_sample_kernels_conserve_and_sew": (
            maximum_incidence_residual == 0
            and closer_isometry_residual < TOL
            and closer_affine_residual < TOL
            and maximum_isometry_residual < TOL
            and maximum_covariance_residual < TOL
            and maximum_top_sewing_residual < TOL
        ),
        "all_sample_kernels_are_register_aware_Bell_local": (
            maximum_bell_residual < TOL
        ),
        "remaining_kernel_parameter_is_physically_visible": (
            hesse_response_range > 0.01
        ),
    }
    result["all_gates_pass"] = all(result["gates"].values())
    result["decision"] = (
        "the stated structural principles do not select a unique growth "
        "kernel: the complete local CP body has affine dimension 26, its "
        "classical subcone is an interval, and even pure coherent "
        "order-independent kernels form a CP1 family"
    )

    output_path = HERE / "append_only_growth_kernel_cone_gate.json"
    output_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
