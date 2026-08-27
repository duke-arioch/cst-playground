"""Unlabeled Morita amplitude-cylinder compatibility gate.

This gate asks whether the refoliation measure q_N=1 can be installed inside
ordinary CSG evolution rather than only at a terminal cap.  It keeps three
notions separate:

1. the stochastic CSG cylinder (probabilities add);
2. the fine labelled Hilbert cylinder (square-root branches are orthogonal);
3. a causet-only Morita quotient (one vector per unlabeled final causet).

The test exhausts naturally labelled causets through five events, checks exact
orbit aggregation and two-step composition, and compares the causet-only
quotient with the minimal parent-stem provenance refinement.
"""

from __future__ import annotations

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import append_only_all_birth_wilson_kernel_gate as all_birth  # noqa: E402
import append_only_geometry_multiplicity_gate as geometry  # noqa: E402
import bond2_cap_covariance_gate as cap  # noqa: E402
import bond2_refoliation_groupoid_measure_gate as groupoid_gate  # noqa: E402


peer = cap.peer
TOL = 1.0e-10
MAX_SIZE = 5
JSON_PATH = HERE / "unlabeled_morita_amplitude_cylinder_gate.json"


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


def canonical_key(relation, size):
    return geometry.canonical_induced(relation, tuple(range(size)))


def build_level(size):
    relations = tuple(geometry.naturally_labelled_posets(size))
    keys = tuple(canonical_key(relation, size) for relation in relations)
    classes = defaultdict(list)
    for index, key in enumerate(keys):
        classes[key].append(index)
    class_keys = tuple(sorted(classes))
    class_index = {key: index for index, key in enumerate(class_keys)}
    labelled_index = {relation: index for index, relation in enumerate(relations)}
    normalized_embedding = np.zeros((len(relations), len(class_keys)))
    probability_embedding = np.zeros_like(normalized_embedding)
    aggregation = np.zeros((len(class_keys), len(relations)))
    for key, members in classes.items():
        column = class_index[key]
        for member in members:
            normalized_embedding[member, column] = 1.0 / math.sqrt(len(members))
            probability_embedding[member, column] = 1.0 / len(members)
            aggregation[column, member] = 1.0
    return {
        "size": size,
        "relations": relations,
        "keys": keys,
        "classes": {key: tuple(value) for key, value in classes.items()},
        "class_keys": class_keys,
        "class_index": class_index,
        "labelled_index": labelled_index,
        "J": normalized_embedding,
        "R": probability_embedding,
        "Q": aggregation,
    }


def csg_probability(relation, size, ideal, couplings):
    numerator = peer.lambda_value(*peer.signature(ideal, relation), couplings)
    denominator = peer.lambda_value(size, 0, couplings)
    return numerator / denominator


def transition_data(parent, child, couplings):
    size = parent["size"]
    fine = np.zeros((len(child["relations"]), len(parent["relations"])))
    child_hits = np.zeros(len(child["relations"]), dtype=int)
    fine_normalization_residual = 0.0
    generated_children = set()
    for parent_index, relation in enumerate(parent["relations"]):
        ideals = all_birth.order_ideals(relation, tuple(range(size)))
        total = 0.0
        for ideal in ideals:
            probability = csg_probability(relation, size, ideal, couplings)
            child_relation = peer.add_birth(relation, size, ideal)
            child_index = child["labelled_index"][child_relation]
            fine[child_index, parent_index] = math.sqrt(probability)
            child_hits[child_index] += 1
            generated_children.add(child_relation)
            total += probability
        fine_normalization_residual = max(
            fine_normalization_residual, abs(total - 1.0)
        )

    fine_isometry_residual = max_abs(
        fine.conj().T @ fine - np.eye(fine.shape[1])
    )
    unique_parent_failures = int(np.sum(child_hits != 1))
    all_children_generated = len(generated_children) == len(child["relations"])

    probability_fine = np.abs(fine) ** 2
    probability_quotient = child["Q"] @ probability_fine @ parent["R"]
    probability_normalization_residual = max_abs(
        np.sum(probability_quotient, axis=0) - 1.0
    )

    amplitude_quotient = child["J"].T @ fine @ parent["J"]
    amplitude_isometry_residual = max_abs(
        amplitude_quotient.conj().T @ amplitude_quotient
        - np.eye(amplitude_quotient.shape[1])
    )
    projected_image = child["J"] @ amplitude_quotient
    image = fine @ parent["J"]
    quotient_leakage = max_abs(image - projected_image)
    lost_norm = np.eye(amplitude_quotient.shape[1]) - (
        amplitude_quotient.conj().T @ amplitude_quotient
    )
    minimum_lost_norm_eigenvalue = float(
        np.linalg.eigvalsh((lost_norm + lost_norm.conj().T) / 2.0).min()
    )
    maximum_lost_norm_eigenvalue = float(
        np.linalg.eigvalsh((lost_norm + lost_norm.conj().T) / 2.0).max()
    )

    # Parent-stem provenance: distinguish labelled children by the unlabeled
    # type of both the child and its unique stage-n parent.
    edge_classes = defaultdict(list)
    for child_index, relation in enumerate(child["relations"]):
        parent_relation = frozenset(
            (first, second) for first, second in relation
            if first < size and second < size
        )
        edge_key = (
            child["keys"][child_index], canonical_key(parent_relation, size)
        )
        edge_classes[edge_key].append(child_index)
    edge_keys = tuple(sorted(edge_classes))
    edge_embedding = np.zeros((len(child["relations"]), len(edge_keys)))
    for column, key in enumerate(edge_keys):
        members = edge_classes[key]
        for member in members:
            edge_embedding[member, column] = 1.0 / math.sqrt(len(members))
    provenance_transfer = edge_embedding.T @ fine @ parent["J"]
    provenance_image = edge_embedding @ provenance_transfer
    provenance_leakage = max_abs(image - provenance_image)
    provenance_isometry_residual = max_abs(
        provenance_transfer.conj().T @ provenance_transfer
        - np.eye(provenance_transfer.shape[1])
    )

    # Three direct orbit contractions on a representative labelled parent.
    candidate_matrices = {
        "Morita_representative": np.zeros_like(probability_quotient),
        "Hilbert_orbit": np.zeros_like(probability_quotient),
        "coherent_counting": np.zeros_like(probability_quotient),
    }
    within_child_amplitude_residual = 0.0
    relabelling_candidate_residual = 0.0
    candidate_by_parent = {}
    for parent_key, parent_members in parent["classes"].items():
        parent_column = parent["class_index"][parent_key]
        member_candidates = []
        for parent_index in parent_members:
            relation = parent["relations"][parent_index]
            grouped = defaultdict(list)
            for ideal in all_birth.order_ideals(relation, tuple(range(size))):
                probability = csg_probability(relation, size, ideal, couplings)
                child_relation = peer.add_birth(relation, size, ideal)
                key = canonical_key(child_relation, size + 1)
                grouped[key].append(math.sqrt(probability))
            contractions = {}
            for key, amplitudes in grouped.items():
                within_child_amplitude_residual = max(
                    within_child_amplitude_residual,
                    max(abs(value - amplitudes[0]) for value in amplitudes),
                )
                contractions[key] = (
                    amplitudes[0],
                    math.sqrt(sum(value * value for value in amplitudes)),
                    sum(amplitudes),
                )
            member_candidates.append(contractions)
        reference = member_candidates[0]
        for candidate in member_candidates[1:]:
            if candidate.keys() != reference.keys():
                relabelling_candidate_residual = math.inf
                continue
            for key in reference:
                relabelling_candidate_residual = max(
                    relabelling_candidate_residual,
                    max(abs(first - second) for first, second in zip(
                        reference[key], candidate[key]
                    )),
                )
        candidate_by_parent[parent_key] = reference
        for child_key, values in reference.items():
            row = child["class_index"][child_key]
            for name, value in zip(candidate_matrices, values):
                candidate_matrices[name][row, parent_column] = value

    candidate_diagnostics = {}
    for name, matrix in candidate_matrices.items():
        norm_squares = np.sum(np.abs(matrix) ** 2, axis=0)
        coherent_sums = np.sum(matrix, axis=0)
        candidate_diagnostics[name] = {
            "maximum_Hilbert_column_normalization_residual": max_abs(
                norm_squares - 1.0
            ),
            "maximum_coherent_column_normalization_residual": max_abs(
                coherent_sums - 1.0
            ),
            "minimum_Hilbert_column_norm_squared": float(norm_squares.min()),
            "maximum_Hilbert_column_norm_squared": float(norm_squares.max()),
            "minimum_coherent_column_sum": float(coherent_sums.min()),
            "maximum_coherent_column_sum": float(coherent_sums.max()),
        }

    morita = candidate_matrices["Morita_representative"]
    morita_norms = np.sqrt(np.sum(np.abs(morita) ** 2, axis=0))
    morita_sums = np.sum(morita, axis=0)
    normalized_morita_hilbert = morita / morita_norms[None, :]
    normalized_morita_coherent = morita / morita_sums[None, :]
    representative_ratio_residual = 0.0
    for column in range(morita.shape[1]):
        support = np.flatnonzero(np.abs(morita[:, column]) > TOL)
        for first in support:
            for second in support:
                representative_ratio_residual = max(
                    representative_ratio_residual,
                    abs(
                        (normalized_morita_hilbert[first, column]
                         / normalized_morita_hilbert[second, column])
                        - (morita[first, column] / morita[second, column])
                    ),
                )
    hilbert_probability_residual = max_abs(
        np.abs(normalized_morita_hilbert) ** 2 - probability_quotient
    )
    orbit_probability_residual = max_abs(
        np.abs(candidate_matrices["Hilbert_orbit"]) ** 2
        - probability_quotient
    )

    return {
        "size": size,
        "fine": fine,
        "probability_fine": probability_fine,
        "probability_quotient": probability_quotient,
        "amplitude_quotient": amplitude_quotient,
        "candidate_matrices": candidate_matrices,
        "morita_hilbert_normalizers": {
            key: float(1.0 / morita_norms[parent["class_index"][key]])
            for key in parent["class_keys"]
        },
        "morita_coherent_normalizers": {
            key: float(1.0 / morita_sums[parent["class_index"][key]])
            for key in parent["class_keys"]
        },
        "diagnostics": {
            "labelled_parent_count": len(parent["relations"]),
            "unlabeled_parent_count": len(parent["class_keys"]),
            "labelled_child_count": len(child["relations"]),
            "unlabeled_child_count": len(child["class_keys"]),
            "fine_probability_normalization_residual": (
                fine_normalization_residual
            ),
            "fine_labelled_isometry_residual": fine_isometry_residual,
            "unique_parent_failures": unique_parent_failures,
            "all_labelled_children_generated": all_children_generated,
            "unlabeled_probability_normalization_residual": (
                probability_normalization_residual
            ),
            "causet_only_amplitude_isometry_residual": (
                amplitude_isometry_residual
            ),
            "causet_only_image_leakage": quotient_leakage,
            "minimum_lost_norm_eigenvalue": minimum_lost_norm_eigenvalue,
            "maximum_lost_norm_eigenvalue": maximum_lost_norm_eigenvalue,
            "provenance_class_count": len(edge_keys),
            "provenance_image_leakage": provenance_leakage,
            "provenance_isometry_residual": provenance_isometry_residual,
            "within_child_amplitude_residual": (
                within_child_amplitude_residual
            ),
            "candidate_relabelling_residual": relabelling_candidate_residual,
            "normalized_Morita_probability_residual_from_CSG": (
                hilbert_probability_residual
            ),
            "normalized_Morita_representative_ratio_residual": (
                representative_ratio_residual
            ),
            "Hilbert_orbit_probability_residual_from_CSG": (
                orbit_probability_residual
            ),
            "Morita_Hilbert_normalizer_spread": float(
                (1.0 / morita_norms).max() - (1.0 / morita_norms).min()
            ),
            "Morita_coherent_normalizer_spread": float(
                (1.0 / morita_sums).max() - (1.0 / morita_sums).min()
            ),
            "candidate_diagnostics": candidate_diagnostics,
        },
    }


def two_step_diagnostics(levels, transitions, start):
    first = transitions[start]
    second = transitions[start + 1]
    direct_amplitude = (
        levels[start + 2]["J"].T @ second["fine"] @ first["fine"]
        @ levels[start]["J"]
    )
    composed_amplitude = (
        second["amplitude_quotient"] @ first["amplitude_quotient"]
    )
    direct_probability = (
        levels[start + 2]["Q"] @ second["probability_fine"]
        @ first["probability_fine"] @ levels[start]["R"]
    )
    composed_probability = (
        second["probability_quotient"] @ first["probability_quotient"]
    )
    return {
        "start_size": start,
        "amplitude_projection_composition_residual": max_abs(
            direct_amplitude - composed_amplitude
        ),
        "probability_composition_residual": max_abs(
            direct_probability - composed_probability
        ),
        "direct_amplitude_maximum": max_abs(direct_amplitude),
    }


def multistep_diagnostics(levels, transitions, start, length):
    end = start + length
    fine_product = np.eye(len(levels[start]["relations"]))
    probability_product_fine = np.eye(len(levels[start]["relations"]))
    amplitude_product = np.eye(len(levels[start]["class_keys"]))
    probability_product = np.eye(len(levels[start]["class_keys"]))
    morita_product = np.eye(len(levels[start]["class_keys"]))
    for stage in range(start, end):
        transition = transitions[stage]
        fine_product = transition["fine"] @ fine_product
        probability_product_fine = (
            transition["probability_fine"] @ probability_product_fine
        )
        amplitude_product = (
            transition["amplitude_quotient"] @ amplitude_product
        )
        probability_product = (
            transition["probability_quotient"] @ probability_product
        )
        morita_product = (
            transition["candidate_matrices"]["Morita_representative"]
            @ morita_product
        )
    direct_amplitude = (
        levels[end]["J"].T @ fine_product @ levels[start]["J"]
    )
    direct_probability = (
        levels[end]["Q"] @ probability_product_fine @ levels[start]["R"]
    )
    direct_morita = np.zeros((
        len(levels[end]["class_keys"]),
        len(levels[start]["class_keys"]),
    ))
    within_final_orbit_residual = 0.0
    initial_relabelling_residual = 0.0
    for parent_key, parent_members in levels[start]["classes"].items():
        member_maps = []
        for parent_member in parent_members:
            grouped = defaultdict(list)
            column = fine_product[:, parent_member]
            for final_index, amplitude in enumerate(column):
                if abs(amplitude) > TOL:
                    grouped[levels[end]["keys"][final_index]].append(amplitude)
            representative = {}
            for final_key, amplitudes in grouped.items():
                within_final_orbit_residual = max(
                    within_final_orbit_residual,
                    max(abs(value - amplitudes[0]) for value in amplitudes),
                )
                representative[final_key] = amplitudes[0]
            member_maps.append(representative)
        reference = member_maps[0]
        for candidate in member_maps[1:]:
            if candidate.keys() != reference.keys():
                initial_relabelling_residual = math.inf
                continue
            initial_relabelling_residual = max(
                initial_relabelling_residual,
                max(abs(candidate[key] - reference[key]) for key in reference),
            )
        column = levels[start]["class_index"][parent_key]
        for final_key, amplitude in reference.items():
            row = levels[end]["class_index"][final_key]
            direct_morita[row, column] = amplitude
    return {
        "start_size": start,
        "length": length,
        "end_size": end,
        "amplitude_projection_composition_residual": max_abs(
            direct_amplitude - amplitude_product
        ),
        "probability_composition_residual": max_abs(
            direct_probability - probability_product
        ),
        "Morita_quotient_composition_residual": max_abs(
            direct_morita - morita_product
        ),
        "Morita_direct_within_final_orbit_DGC_residual": (
            within_final_orbit_residual
        ),
        "Morita_direct_initial_relabelling_residual": (
            initial_relabelling_residual
        ),
    }


def prefix_relation(relation, size):
    return frozenset(
        (first, second) for first, second in relation
        if first < size and second < size
    )


def path_amplitude(relation, size, couplings, normalizers=None):
    amplitude = 1.0
    for event in range(size):
        parent_relation = prefix_relation(relation, event)
        past = frozenset(
            first for first, second in relation if second == event
        )
        probability = csg_probability(
            parent_relation, event, past, couplings
        )
        if normalizers is not None:
            key = canonical_key(parent_relation, event)
            amplitude *= normalizers[event][key]
        amplitude *= math.sqrt(probability)
    return amplitude


def dgc_normalizer_audit(levels, transitions, couplings, kind):
    normalizers = {
        stage: transitions[stage][f"morita_{kind}_normalizers"]
        for stage in transitions
    }
    rows = []
    maximum_standard = 0.0
    maximum_modified = 0.0
    earliest_failure = None
    for size in range(2, MAX_SIZE + 1):
        class_values = defaultdict(lambda: {"standard": [], "modified": []})
        for relation in levels[size]["relations"]:
            key = canonical_key(relation, size)
            class_values[key]["standard"].append(
                path_amplitude(relation, size, couplings)
            )
            class_values[key]["modified"].append(
                path_amplitude(relation, size, couplings, normalizers)
            )
        size_standard = 0.0
        size_modified = 0.0
        for values in class_values.values():
            for name, destination in (
                ("standard", "standard"), ("modified", "modified")
            ):
                sample = values[name]
                reference = sample[0]
                residual = max(abs(value / reference - 1.0) for value in sample)
                if destination == "standard":
                    size_standard = max(size_standard, residual)
                else:
                    size_modified = max(size_modified, residual)
        maximum_standard = max(maximum_standard, size_standard)
        maximum_modified = max(maximum_modified, size_modified)
        if earliest_failure is None and size_modified > TOL:
            earliest_failure = size
        rows.append({
            "size": size,
            "standard_relative_DGC_residual": size_standard,
            "normalized_Morita_relative_DGC_residual": size_modified,
        })
    return {
        "normalization_kind": kind,
        "maximum_standard_relative_DGC_residual": maximum_standard,
        "maximum_normalized_Morita_relative_DGC_residual": maximum_modified,
        "earliest_normalized_Morita_DGC_failure_size": earliest_failure,
        "rows": rows,
    }


def compact_transition(transition):
    return transition["diagnostics"]


def main():
    levels = {size: build_level(size) for size in range(MAX_SIZE + 1)}
    family_results = {}
    for family, couplings in peer.coupling_families().items():
        transitions = {
            size: transition_data(levels[size], levels[size + 1], couplings)
            for size in range(MAX_SIZE)
        }
        two_step = tuple(
            two_step_diagnostics(levels, transitions, start)
            for start in range(MAX_SIZE - 1)
        )
        multistep = tuple(
            multistep_diagnostics(levels, transitions, start, length)
            for length in range(2, MAX_SIZE + 1)
            for start in range(MAX_SIZE - length + 1)
        )
        hilbert_dgc = dgc_normalizer_audit(
            levels, transitions, couplings, "hilbert"
        )
        coherent_dgc = dgc_normalizer_audit(
            levels, transitions, couplings, "coherent"
        )
        family_results[family] = {
            "couplings": couplings,
            "transitions": {
                size: compact_transition(value)
                for size, value in transitions.items()
            },
            "two_step": two_step,
            "multistep": multistep,
            "Hilbert_normalized_Morita_DGC": hilbert_dgc,
            "coherent_normalized_Morita_DGC": coherent_dgc,
        }

    diagnostics = [
        transition
        for family in family_results.values()
        for transition in family["transitions"].values()
    ]
    two_steps = [
        row for family in family_results.values() for row in family["two_step"]
    ]
    multisteps = [
        row for family in family_results.values()
        for row in family["multistep"]
    ]
    cap_censuses = {
        size: cap.common_future_representatives(size) for size in (5, 6)
    }
    morita_bond_cap = groupoid_gate.cap_effects_for_alpha(
        cap_censuses, 0.0
    )
    hilbert_bond_cap = groupoid_gate.cap_effects_for_alpha(
        cap_censuses, 0.5
    )
    counting_bond_cap = groupoid_gate.cap_effects_for_alpha(
        cap_censuses, 1.0
    )
    decision = {
        "fine_labelled_CSG_isometry_passes": max(
            row["fine_labelled_isometry_residual"] for row in diagnostics
        ) < TOL,
        "unlabeled_probability_cylinder_passes": max(
            row["unlabeled_probability_normalization_residual"]
            for row in diagnostics
        ) < TOL and max(
            row["probability_composition_residual"] for row in two_steps
        ) < TOL,
        "bare_Morita_amplitude_normalizes": max(
            row["candidate_diagnostics"]["Morita_representative"][
                "maximum_Hilbert_column_normalization_residual"
            ] for row in diagnostics
        ) < TOL,
        "normalized_orbit_Hilbert_quotient_is_isometric": max(
            row["causet_only_amplitude_isometry_residual"]
            for row in diagnostics
        ) < TOL,
        "normalized_orbit_Hilbert_quotient_is_contractive": min(
            row["minimum_lost_norm_eigenvalue"] for row in diagnostics
        ) > -TOL,
        "normalized_orbit_Hilbert_quotient_composes": max(
            row["amplitude_projection_composition_residual"]
            for row in multisteps
        ) < TOL,
        "bare_Morita_quotient_composes": max(
            row["Morita_quotient_composition_residual"]
            for row in multisteps
        ) < TOL,
        "parent_stem_provenance_restores_one_step_isometry": max(
            max(row["provenance_image_leakage"],
                row["provenance_isometry_residual"])
            for row in diagnostics
        ) < TOL,
        "normalizing_bare_Morita_preserves_DGC": max(
            family["Hilbert_normalized_Morita_DGC"][
                "maximum_normalized_Morita_relative_DGC_residual"
            ] for family in family_results.values()
        ) < TOL,
        "normalizing_bare_Morita_preserves_representative_ratios": max(
            row["normalized_Morita_representative_ratio_residual"]
            for row in diagnostics
        ) < TOL,
        "sqrt_orbit_counterterm_recovers_CSG_columns": max(
            row["Hilbert_orbit_probability_residual_from_CSG"]
            for row in diagnostics
        ) < TOL,
        "Morita_bond_cap_is_positive_and_covariant": (
            morita_bond_cap["maximum_projective_spread"] < TOL
            and morita_bond_cap["minimum_effect_eigenvalue"] > -TOL
            and morita_bond_cap["minimum_complement_eigenvalue"] > -TOL
        ),
        "CSG_forced_sqrt_orbit_cap_is_covariant": (
            hilbert_bond_cap["maximum_projective_spread"] < TOL
        ),
        "local_measurement_derived_inside_standard_CSG": False,
    }
    verdict = (
        "The stochastic unlabeled CSG cylinder is consistent, but bare Morita "
        "amplitudes do not normalize. Parent-dependent normalization changes "
        "CSG probabilities and breaks DGC. The normalized-orbit Hilbert quotient "
        "is a composing contraction, but it is the sqrt-multiplicity measure and "
        "is cap dependent. The actual q_N=1 Morita contraction is cap covariant "
        "but fails sequential composition when applied after each birth. Retaining "
        "parent-stem provenance restores the fine one-step isometry. Thus q_N=1 "
        "remains a distinguished cap/boundary operation, not a normalized local "
        "growth law derived from standard CSG."
    )
    result = {
        "experiment": "unlabeled Morita amplitude-cylinder compatibility gate",
        "premortem": {
            "analytical_first": "one-parent orbit normalization precedes census",
            "observable": (
                "stochastic normalization, Hilbert isometry, coherent sum, and "
                "two-step composition are reported separately"
            ),
            "smuggled_assumption": (
                "Morita, Hilbert orbit, and coherent counting contractions are "
                "not identified"
            ),
            "algorithm_artifact": (
                "all naturally labelled causets through five events are quotiented"
            ),
            "effect_size": "deterministic norm, DGC, and composition residuals",
            "simplest_alternative": (
                "sqrt multiplicity is ordinary orbit aggregation, not new physics"
            ),
            "falsifier": (
                "a normalized composing causet-only Morita map would reverse the result"
            ),
        },
        "level_census": {
            size: {
                "labelled_causets": len(level["relations"]),
                "unlabeled_causets": len(level["class_keys"]),
                "maximum_natural_labelling_multiplicity": max(
                    map(len, level["classes"].values())
                ),
            }
            for size, level in levels.items()
        },
        "family_results": family_results,
        "Morita_bond_cap": morita_bond_cap,
        "Hilbert_orbit_bond_cap": hilbert_bond_cap,
        "counting_bond_cap": counting_bond_cap,
        "decision": decision,
        "verdict": verdict,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== unlabeled Morita amplitude cylinder gate ===")
    print("levels:", result["level_census"])
    print("max fine isometry residual:", max(
        row["fine_labelled_isometry_residual"] for row in diagnostics
    ))
    print("max probability composition residual:", max(
        row["probability_composition_residual"] for row in two_steps
    ))
    print("max causet-only isometry/composition residual:",
          max(row["causet_only_amplitude_isometry_residual"]
              for row in diagnostics),
          max(row["amplitude_projection_composition_residual"]
              for row in multisteps))
    print("max provenance residual:", max(
        max(row["provenance_image_leakage"],
            row["provenance_isometry_residual"])
        for row in diagnostics
    ))
    print("max normalized-Morita DGC residual:", max(
        family["Hilbert_normalized_Morita_DGC"][
            "maximum_normalized_Morita_relative_DGC_residual"
        ] for family in family_results.values()
    ))
    print("max Morita sequential-composition residual:", max(
        row["Morita_quotient_composition_residual"] for row in multisteps
    ))
    print("Morita bond cap diameter:",
          morita_bond_cap["maximum_projective_spread"])
    print("Hilbert/counting bond cap diameters:",
          hilbert_bond_cap["maximum_projective_spread"],
          counting_bond_cap["maximum_projective_spread"])
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
