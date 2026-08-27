"""Common-past retained-record genesis gate.

This gate separates three statements which are easy to conflate:

1. a read-local retained-record write can commute with peer CST growth;
2. the already-certified fixed Wilson archive kernel can live above that write;
3. the write alone makes that mature kernel switch on covariantly from genesis.

It also exhausts a two-key immutable provenance ledger and keeps the physical
retained-record decoherence functional distinct from the separately classified
decorated cylinder kernel.  No new response parameter or coherent eraser is
introduced.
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
import decorated_diamond_decoherence_kernel as diamond  # noqa: E402
import read_local_retained_record_instrument as record  # noqa: E402


peer = joint.peer
all_birth = joint.all_birth
TOL = 1.0e-10
JSON_PATH = HERE / "common_past_retained_record_genesis_gate.json"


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


def add_birth(relation, event, precursor):
    return peer.add_birth(relation, event, frozenset(precursor))


def swap_events(relation, first, second):
    def image(event):
        if event == first:
            return second
        if event == second:
            return first
        return event

    return frozenset((image(left), image(right)) for left, right in relation)


def k22_cycle():
    # The minimal unsigned-incidence cycle: two minima and two maxima.
    edges = {(0, 2), (0, 3), (1, 2), (1, 3)}
    return peer.seven.transitive_closure(4, edges), tuple(range(4))


def csg_probabilities(relation, vertices, couplings):
    ideals, weights = peer.csg_raw_weights(relation, vertices, couplings)
    denominator = peer.lambda_value(len(vertices), 0, couplings)
    return ideals, {ideal: weights[ideal] / denominator for ideal in ideals}


def incidence_cycle_audit(relation, vertices):
    edges = peer.seven.hasse_edges(relation)
    incidence = peer.seven.unsigned_incidence(vertices, edges)
    rank = peer.seven.mod_rank(incidence)
    return {
        "vertices": len(vertices),
        "Hasse_edges": len(edges),
        "incidence_rank_mod_3": rank,
        "incidence_kernel_dimension": len(edges) - rank,
    }


def instrument_and_write_dgc():
    base, vertices = k22_cycle()
    full = frozenset(vertices)
    ideals = all_birth.order_ideals(base, vertices)
    labels, endpoint = record.sewing.local_canonical_endpoint()
    probe_states = record.phase_states(endpoint)

    maximum_isometry_residual = 0.0
    maximum_effect_residual = 0.0
    maximum_probability_sum_residual = 0.0
    maximum_dgc_residual = 0.0
    final_decorated_mismatches = 0
    instances = 0
    worst = None

    for lam in record.LAMBDAS:
        effects = record.sewing.local_family(lam, endpoint)
        outcome_maps, isometry = record.retained_record_isometry(effects)
        maximum_isometry_residual = max(
            maximum_isometry_residual,
            max_abs(isometry.conj().T @ isometry - np.eye(9)),
        )
        maximum_effect_residual = max(
            maximum_effect_residual,
            max(
                max_abs(operator.conj().T @ operator
                        - np.kron(effect, np.eye(3)))
                for operator, effect in zip(outcome_maps, effects)
            ),
        )

        for probe_index, state in enumerate(probe_states):
            outcome_probabilities = np.asarray([
                float(np.vdot(state, effect @ state).real)
                for effect in effects
            ])
            maximum_probability_sum_residual = max(
                maximum_probability_sum_residual,
                abs(float(np.sum(outcome_probabilities)) - 1.0),
            )

            for family, couplings in peer.coupling_families().items():
                _base_ideals, base_probability = csg_probabilities(
                    base, vertices, couplings
                )
                write_parent = add_birth(base, 4, full)
                _write_ideals, write_probability = csg_probabilities(
                    write_parent, tuple(range(5)), couplings
                )

                for spectator in ideals:
                    spectator_parent = add_birth(base, 4, spectator)
                    _spectator_ideals, spectator_probability = csg_probabilities(
                        spectator_parent, tuple(range(5)), couplings
                    )

                    final_write_then_spectator = add_birth(
                        write_parent, 5, spectator
                    )
                    final_spectator_then_write = add_birth(
                        spectator_parent, 5, full
                    )
                    first_roles = {
                        4: ("record", "cycle_outcome_key"),
                        5: ("spectator", tuple(sorted(spectator))),
                    }
                    second_roles = {
                        4: ("spectator", tuple(sorted(spectator))),
                        5: ("record", "cycle_outcome_key"),
                    }
                    swapped_second_roles = {
                        (5 if event == 4 else 4): role
                        for event, role in second_roles.items()
                    }
                    if (
                        final_write_then_spectator != swap_events(
                            final_spectator_then_write, 4, 5
                        )
                        or first_roles != swapped_second_roles
                    ):
                        final_decorated_mismatches += 1

                    for outcome, outcome_probability in enumerate(
                        outcome_probabilities
                    ):
                        write_then_spectator = (
                            base_probability[full]
                            * outcome_probability
                            * write_probability[spectator]
                        )
                        spectator_then_write = (
                            base_probability[spectator]
                            * spectator_probability[full]
                            * outcome_probability
                        )
                        residual = abs(
                            write_then_spectator - spectator_then_write
                        )
                        instances += 1
                        if residual > maximum_dgc_residual:
                            maximum_dgc_residual = residual
                            worst = {
                                "lambda": float(lam),
                                "probe": probe_index,
                                "family": family,
                                "spectator": spectator,
                                "outcome": labels[outcome],
                                "write_then_spectator": write_then_spectator,
                                "spectator_then_write": spectator_then_write,
                            }

    return {
        "cycle": incidence_cycle_audit(base, vertices),
        "instrument_lambdas": len(record.LAMBDAS),
        "probe_states": len(probe_states),
        "outcomes": len(labels),
        "peer_spectator_ideals": len(ideals),
        "DGC_instances": instances,
        "maximum_isometry_residual": maximum_isometry_residual,
        "maximum_pulled_effect_residual": maximum_effect_residual,
        "maximum_probability_sum_residual": (
            maximum_probability_sum_residual
        ),
        "maximum_write_DGC_residual": maximum_dgc_residual,
        "final_decorated_mismatches": final_decorated_mismatches,
        "worst_case": worst,
        "pass": (
            maximum_isometry_residual < TOL
            and maximum_effect_residual < TOL
            and maximum_probability_sum_residual < TOL
            and maximum_dgc_residual < TOL
            and final_decorated_mismatches == 0
        ),
        "interpretation": (
            "The orthogonal record write is a rectangular isometry and its "
            "outcome probabilities multiply the ordinary CSG diamond equally "
            "on both peer orders when the spectator acts identically on the "
            "read-local cycle register."
        ),
    }


EMPTY = -1


def merge_partial_maps(first, second):
    output = []
    for left, right in zip(first, second):
        if left == EMPTY:
            output.append(right)
        elif right == EMPTY or left == right:
            output.append(left)
        else:
            return None
    return tuple(output)


def keyed_ledger_audit():
    # Two keys are enough to exhaust duplicate-vs-distinct behavior; all nine
    # instrument outcomes are retained as the bounded payload alphabet.
    values = tuple(range(EMPTY, 9))
    states = tuple(itertools.product(values, repeat=2))
    pair_instances = 0
    compatible_pairs = 0
    commutativity_failures = 0
    idempotence_failures = 0
    key_renaming_failures = 0
    conflict_pairs = 0

    for first in states:
        if merge_partial_maps(first, first) != first:
            idempotence_failures += 1
        for second in states:
            pair_instances += 1
            merged = merge_partial_maps(first, second)
            reverse = merge_partial_maps(second, first)
            if merged is None:
                conflict_pairs += 1
                continue
            compatible_pairs += 1
            if merged != reverse:
                commutativity_failures += 1
            renamed = merge_partial_maps(
                tuple(reversed(first)), tuple(reversed(second))
            )
            if renamed != tuple(reversed(merged)):
                key_renaming_failures += 1

    associativity_instances = 0
    associativity_failures = 0
    # Enumerate compatible triples directly.  Each key is either empty in all
    # three states, or has one common outcome on a nonempty subset of them.
    one_key_triples = [(EMPTY, EMPTY, EMPTY)]
    for outcome in range(9):
        for mask in range(1, 8):
            one_key_triples.append(tuple(
                outcome if mask & (1 << index) else EMPTY
                for index in range(3)
            ))
    for first_key, second_key in itertools.product(
        one_key_triples, repeat=2
    ):
        first = (first_key[0], second_key[0])
        second = (first_key[1], second_key[1])
        third = (first_key[2], second_key[2])
        left = merge_partial_maps(merge_partial_maps(first, second), third)
        right = merge_partial_maps(first, merge_partial_maps(second, third))
        associativity_instances += 1
        if left != right:
            associativity_failures += 1

    duplicate_left = (0, EMPTY)
    duplicate_right = (0, EMPTY)
    distinct_right = (EMPTY, 0)
    duplicate_union = merge_partial_maps(duplicate_left, duplicate_right)
    distinct_union = merge_partial_maps(duplicate_left, distinct_right)
    aggregate_input_collision = (
        (1, 1) == (1, 1)
        and sum(value != EMPTY for value in duplicate_union)
        != sum(value != EMPTY for value in distinct_union)
    )

    return {
        "keys_exhausted": 2,
        "outcomes_per_key": 9,
        "states": len(states),
        "pair_instances": pair_instances,
        "compatible_pairs": compatible_pairs,
        "conflict_pairs": conflict_pairs,
        "associativity_instances": associativity_instances,
        "commutativity_failures": commutativity_failures,
        "associativity_failures": associativity_failures,
        "idempotence_failures": idempotence_failures,
        "key_renaming_failures": key_renaming_failures,
        "aggregate_histogram_collision_confirmed": aggregate_input_collision,
        "bounded_payload_not_bounded_total_memory": True,
        "pass": (
            commutativity_failures == 0
            and associativity_failures == 0
            and idempotence_failures == 0
            and key_renaming_failures == 0
            and aggregate_input_collision
        ),
        "interpretation": (
            "Compatible immutable event-keyed records form a join-semilattice; "
            "same-key/different-outcome writes are rejected as conflicts. "
            "The payload is bounded per event, while total provenance is not."
        ),
    }


def common_past_root():
    base, _vertices = k22_cycle()
    core = frozenset(range(4))
    write = 4
    write_past = core | {write}
    relation = add_birth(base, write, core)
    relation = add_birth(relation, 5, write_past)
    relation = add_birth(relation, 6, write_past | {5})
    archives = (
        write_past,
        write_past | {5},
        write_past | {5, 6},
    )
    classes = ((archives[0],), (archives[1], archives[2]))
    return relation, tuple(range(7)), write, archives, classes


def matured_common_past_census():
    relation, vertices, write, archives, classes = common_past_root()
    ideals = all_birth.order_ideals(relation, vertices)
    archive_set = frozenset(archives)
    ideals_reading_record = frozenset(
        ideal for ideal in ideals if write in ideal
    )
    responsive_pairs = tuple(
        (ideals[first], ideals[second])
        for first in range(len(ideals))
        for second in range(first, len(ideals))
        if ideals[first] in archive_set or ideals[second] in archive_set
    )
    responsive_distinct_pairs = tuple(
        pair for pair in responsive_pairs if pair[0] != pair[1]
    )
    parents = {
        spectator: add_birth(relation, 7, spectator)
        for spectator in ideals
    }

    dgc_instances = 0
    dgc_failures = 0
    maximum_dgc_residual = 0.0
    maximum_amplitude_residual = 0.0
    final_relation_mismatches = 0
    bell_instances = 0
    bell_failures = 0
    maximum_bell_residual = 0.0
    maximum_normalization_residual = 0.0
    rank_rows = []

    for family, couplings in peer.coupling_families().items():
        root = {
            h: joint.joint_kernel(
                relation, vertices, couplings, h, archives, classes
            )
            for h in peer.GROUP
        }
        parent = {
            spectator: {
                h: joint.joint_kernel(
                    parents[spectator], tuple(range(8)), couplings, h,
                    archives, classes,
                )
                for h in peer.GROUP
            }
            for spectator in ideals
        }

        amplitude = np.asarray([
            [math.sqrt(root[h]["probabilities"][archive])
             for h in peer.GROUP]
            for archive in archives
        ])
        rank_rows.append({
            "family": family,
            "geometry_record_amplitude_rank": int(
                np.linalg.matrix_rank(amplitude, tol=TOL)
            ),
            "singular_values": np.linalg.svd(
                amplitude, compute_uv=False
            ).tolist(),
        })

        for first, second in responsive_pairs:
            final_first_second = add_birth(
                add_birth(relation, 7, first), 8, second
            )
            final_second_first = add_birth(
                add_birth(relation, 7, second), 8, first
            )
            if final_first_second != swap_events(
                final_second_first, 7, 8
            ):
                final_relation_mismatches += 1
            for h in peer.GROUP:
                first_second = (
                    root[h]["probabilities"][first]
                    * parent[first][h]["probabilities"][second]
                )
                second_first = (
                    root[h]["probabilities"][second]
                    * parent[second][h]["probabilities"][first]
                )
                residual = abs(first_second - second_first)
                amplitude_residual = abs(
                    math.sqrt(first_second) - math.sqrt(second_first)
                )
                dgc_instances += 1
                maximum_dgc_residual = max(
                    maximum_dgc_residual, residual
                )
                maximum_amplitude_residual = max(
                    maximum_amplitude_residual, amplitude_residual
                )
                dgc_failures += int(residual > TOL)
                maximum_normalization_residual = max(
                    maximum_normalization_residual,
                    root[h]["normalization_residual"],
                    parent[first][h]["normalization_residual"],
                    parent[second][h]["normalization_residual"],
                )

        for spectator in ideals:
            for first, second in responsive_distinct_pairs:
                for h in peer.GROUP:
                    root_ratio = (
                        joint.multiplier(root[h], first)
                        / joint.multiplier(root[h], second)
                    )
                    spectator_ratio = (
                        joint.multiplier(parent[spectator][h], first)
                        / joint.multiplier(parent[spectator][h], second)
                    )
                    residual = abs(root_ratio - spectator_ratio)
                    bell_instances += 1
                    maximum_bell_residual = max(
                        maximum_bell_residual, residual
                    )
                    bell_failures += int(residual > TOL)

    automorphisms = peer.seven.poset_automorphisms(relation, vertices)
    key_movers = sum(mapping[write] != write for mapping in automorphisms)
    decorated_automorphisms = tuple(
        mapping for mapping in automorphisms if mapping[write] == write
    )
    family_failures = sum(
        frozenset(
            all_birth.apply_mapping(mapping, archive)
            for archive in archives
        ) != archive_set
        for mapping in decorated_automorphisms
    )

    return {
        "root_events": len(vertices),
        "root_ideals": len(ideals),
        "record_event": write,
        "responsive_archives": archives,
        "all_responsive_archives_contain_record": all(
            write in archive for archive in archives
        ),
        "record_reading_ideals_equal_responsive_family": (
            ideals_reading_record == archive_set
        ),
        "responsive_diamonds_with_repetition": len(responsive_pairs),
        "DGC_instances": dgc_instances,
        "DGC_failures": dgc_failures,
        "maximum_probability_DGC_residual": maximum_dgc_residual,
        "maximum_amplitude_DGC_residual": maximum_amplitude_residual,
        "final_relation_mismatches": final_relation_mismatches,
        "Bell_instances": bell_instances,
        "Bell_failures": bell_failures,
        "maximum_Bell_residual": maximum_bell_residual,
        "maximum_normalization_residual": maximum_normalization_residual,
        "bare_automorphisms": len(automorphisms),
        "bare_automorphisms_moving_record_key": key_movers,
        "decorated_automorphisms": len(decorated_automorphisms),
        "decorated_family_failures": family_failures,
        "rank_rows": rank_rows,
        "pass": (
            dgc_failures == 0
            and bell_failures == 0
            and final_relation_mismatches == 0
            and maximum_normalization_residual < TOL
            and family_failures == 0
            and all(row["geometry_record_amplitude_rank"] == 2
                    for row in rank_rows)
        ),
        "interpretation": (
            "Once the complete three-archive family exists above the keyed "
            "write, the old constant-total Wilson kernel transfers exactly "
            "and retains geometry-record rank two."
        ),
    }


def nullity_and_genesis_audit():
    triangular = np.asarray([
        [1.0, 0.0, 0.0],
        [1.0, 1.0, 0.0],
        [1.0, 1.0, 1.0],
    ])
    triangular_rank = int(np.linalg.matrix_rank(triangular, tol=TOL))
    triangular_nullity = triangular.shape[1] - triangular_rank

    # Mature two-record-orbit/two-geometry-class response.  Each record orbit
    # has one constant-total equation.  Quotient the record-blind redistribution
    # rather than counting it as backreaction.
    normalization = np.asarray([
        [1.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 1.0],
    ])
    normalization_rank = int(np.linalg.matrix_rank(normalization, tol=TOL))
    mature_nullity = normalization.shape[1] - normalization_rank
    record_blind = np.asarray([1.0, -1.0, 1.0, -1.0])
    record_blind_is_normalized = max_abs(
        normalization @ record_blind
    ) < TOL
    physical_backreaction_dimension = mature_nullity - int(
        record_blind_is_normalized
    )
    contrast = np.asarray([1.0, -1.0, -1.0, 1.0])

    return {
        "strict_scalar_genesis_matrix": triangular,
        "strict_scalar_genesis_rank": triangular_rank,
        "strict_scalar_genesis_nullity": triangular_nullity,
        "mature_orbit_class_normalization_matrix": normalization,
        "mature_normalized_tangent_dimension": mature_nullity,
        "record_blind_tangent_dimension": int(record_blind_is_normalized),
        "physical_record_geometry_contrast_dimension": (
            physical_backreaction_dimension
        ),
        "contrast_basis": contrast,
        "contrast_normalization_residual": max_abs(
            normalization @ contrast
        ),
        "conditional_mature_direction_exists": (
            physical_backreaction_dimension == 1
        ),
        "scalar_genesis_direction_exists": triangular_nullity > 0,
        "verdict": (
            "The mature parent has one genuine zero/nonzero-record geometry "
            "contrast after quotienting record-blind redistribution, but the "
            "successively appearing scalar archive family still has nullity "
            "zero.  A common-past outcome record does not by itself preallocate "
            "a geometry-choice carrier."
        ),
    }


def interference_audit():
    labels, endpoint = record.sewing.local_canonical_endpoint()
    canonical_effects = record.sewing.local_family(0.52, endpoint)
    canonical_probability = np.asarray([
        float(np.trace(effect).real / 3.0) for effect in canonical_effects
    ])

    # Reuse the certified cylinder artifact rather than importing its old RG
    # optimization dependency.  The gate below reconstructs and rechecks the
    # kernel; only the already-classified orbit data are taken as input.
    certified = json.loads(
        (HERE / "decorated_diamond_decoherence_kernel.json").read_text(
            encoding="utf-8"
        )
    )
    retained_labels = tuple(itertools.product(range(3), repeat=2))
    functions = tuple(np.asarray([
        complex(real, imag) for real, imag in function
    ]) for function in certified["orbit_functions"])
    canonical_expectations = np.asarray([
        float(np.dot(canonical_probability, function).real)
        for function in functions
    ])
    canonical_zero_orbits = np.flatnonzero(
        np.abs(canonical_expectations) < TOL
    )

    certified_row = next(
        row for row in certified["rows"]
        if abs(row["scale"] - 0.57) < TOL
        and abs(row["lambda"] - 0.2) < TOL
    )
    scale = certified_row["scale"]
    lam = certified_row["lambda"]
    probability = np.asarray(certified_row["probabilities"])
    expectations = np.asarray(certified_row["orbit_expectations"])
    zero_orbits = np.asarray(certified_row["zero_expectation_orbits"], dtype=int)
    selected = certified_row["selected_orbit"]
    overlap = np.asarray([
        complex(real, imag) for real, imag in certified_row["overlap_z"]
    ])
    kernel = diamond.build_kernel(probability, overlap)
    size = len(probability)
    cross_record_offdiagonal = max(
        abs(kernel[left, size + right])
        for left in range(size) for right in range(size) if left != right
    )
    within_record_offdiagonal = max(
        abs(kernel[h, size + h]) for h in range(size)
    )
    geometry_marginal = np.asarray([
        [sum(kernel[left * size + h, right * size + h]
             for h in range(size))
         for right in range(2)]
        for left in range(2)
    ])

    # Orthogonal fine-history records supplied by the physical instrument are
    # diagonal.  Later alternatives can interfere only if their comparison
    # map has a separately selected nonzero overlap within the same old record.
    retained_history_measure = np.diag(
        np.repeat(canonical_probability / 2.0, 2)
    )

    return {
        "read_local_labels_match_cylinder_labels": (
            tuple(labels) == retained_labels
        ),
        "physical_retained_fine_history_maximum_offdiagonal": max_abs(
            retained_history_measure
            - np.diag(np.diag(retained_history_measure))
        ),
        "canonical_write_outcome_probabilities": canonical_probability,
        "canonical_write_orbit_expectations": canonical_expectations,
        "canonical_write_zero_expectation_orbits": canonical_zero_orbits,
        "canonical_write_selects_unique_overlap_orbit": (
            len(canonical_zero_orbits) == 1
        ),
        "separate_finite_scale_kernel": {
            "scale": scale,
            "lambda": lam,
            "selected_orbit": selected,
            "normalization_residual": abs(
                diamond.quantum_measure(kernel, range(2 * size)) - 1.0
            ),
            "minimum_eigenvalue": float(
                np.min(np.linalg.eigvalsh(kernel)).real
            ),
            "cross_record_offdiagonal": cross_record_offdiagonal,
            "within_same_record_order_offdiagonal": (
                within_record_offdiagonal
            ),
            "covariance_residual": certified_row["S3_covariance_residual"],
            "geometry_marginal_residual_from_half_identity": max_abs(
                geometry_marginal - np.eye(2) / 2.0
            ),
        },
        "instrument_alone_selects_nonclassical_cylinder": False,
        "compatibility_not_derivation": (
            selected is not None
            and cross_record_offdiagonal < TOL
            and within_record_offdiagonal > 1.0e-6
        ),
        "interpretation": (
            "The common orthogonal record kills interference between different "
            "outcomes but not necessarily between later alternatives sharing "
            "the same outcome.  The existing finite-scale cylinder kernel is "
            "compatible with that block structure, yet the canonical write "
            "has a uniform outcome marginal and does not uniquely select its "
            "overlap orbit."
        ),
    }


def main():
    write = instrument_and_write_dgc()
    ledger = keyed_ledger_audit()
    mature = matured_common_past_census()
    nullity = nullity_and_genesis_audit()
    interference = interference_audit()

    gates = {
        "retained_record_write_is_covariant": write["pass"],
        "keyed_provenance_is_exact_join": ledger["pass"],
        "fixed_postwrite_joint_kernel_passes": mature["pass"],
        "mature_physical_backreaction_dimension_is_one": (
            nullity["physical_record_geometry_contrast_dimension"] == 1
        ),
        "strict_scalar_genesis_is_repaired": (
            nullity["strict_scalar_genesis_nullity"] > 0
        ),
        "write_instrument_selects_coherent_cylinder": interference[
            "instrument_alone_selects_nonclassical_cylinder"
        ],
        "separate_cylinder_is_compatible_with_common_record": interference[
            "compatibility_not_derivation"
        ],
    }
    result = {
        "experiment": "common-past retained-record genesis gate",
        "premortem": {
            "analytical_first": (
                "rank/nullity and provenance identities are exact; the census "
                "only tests finite sewing and transfer"
            ),
            "observable": (
                "same final keyed decorated relation for DGC; retained-record "
                "and cylinder offdiagonals reported separately"
            ),
            "no_new_assumption": (
                "existing read-local instrument, existing Wilson fraction, "
                "existing CSG families, and existing classified cylinder only"
            ),
            "artifact_control": "all peer orders and all compatible two-key joins",
            "effect_size": "exact dimensions and algebraic residuals",
            "alternative_explanation": (
                "a diagonal retained record is treated as the classical control"
            ),
            "falsifier": (
                "write DGC failure rejects local record formation; zero scalar "
                "genesis nullity rejects the claim that the write alone solves "
                "activation"
            ),
        },
        "record_write": write,
        "keyed_provenance": ledger,
        "mature_common_past_kernel": mature,
        "nullity_and_genesis": nullity,
        "interference": interference,
        "gates": gates,
        "decision": (
            "partial pass: covariant keyed record formation and the mature "
            "rank-two Wilson kernel coexist above a common-past write, but the "
            "existing instrument alone neither opens a scalar genesis direction "
            "nor selects the nonclassical cylinder overlap"
        ),
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== common-past retained-record genesis gate ===")
    print("write DGC instances/residual:", write["DGC_instances"],
          "%.3e" % write["maximum_write_DGC_residual"])
    print("keyed merge pair/triple failures:",
          ledger["commutativity_failures"],
          ledger["associativity_failures"])
    print("mature DGC instances/failures:", mature["DGC_instances"],
          mature["DGC_failures"])
    print("mature Bell instances/failures:", mature["Bell_instances"],
          mature["Bell_failures"])
    print("mature ranks:", [row["geometry_record_amplitude_rank"]
                            for row in mature["rank_rows"]])
    print("mature/genesis physical nullities:",
          nullity["physical_record_geometry_contrast_dimension"],
          nullity["strict_scalar_genesis_nullity"])
    print("write selects unique overlap:",
          interference["canonical_write_selects_unique_overlap_orbit"])
    print("gates:", gates)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
