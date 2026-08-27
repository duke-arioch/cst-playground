"""Cap/refoliation covariance gate for the minimal bond-two cylinder.

Headline decision, pre-registered:

* a contraction available at every genuine reconvergence and natural under
  cap motion/refoliation supports a local-measurement reading;
* a positive contraction that is coherent only after choosing a distinguished
  terminal cap supports a final-boundary-condition reading;
* failure even at a terminal cap rejects the bond-two cylinder.

The gate keeps three history aggregations separate: one representative path
(equivalently orbit average), the raw coherent sum over completion paths, and
square-root multiplicity weighting.  A local interpretation is not credited
if it exists only because one of these conventions was silently selected.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import append_only_common_future_transfer_gate as transfer  # noqa: E402
import append_only_geometry_multiplicity_gate as geometry  # noqa: E402
import append_only_archive_joint_kernel_gate as joint  # noqa: E402


peer = joint.peer
TOL = 1.0e-10
JSON_PATH = HERE / "bond2_cap_covariance_gate.json"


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


def is_ideal(relation, subset):
    subset = frozenset(subset)
    return all(second not in subset or first in subset
               for first, second in relation)


def induced_type(relation, subset):
    key = geometry.canonical_induced(relation, tuple(subset))
    if key == transfer.CHAIN_KEY:
        return "chain"
    if key == transfer.VEE_KEY:
        return "vee"
    return "other"


def linear_extensions_of_subset(relation, subset):
    subset = tuple(subset)
    output = []
    for order in itertools.permutations(subset):
        position = {event: index for index, event in enumerate(order)}
        if all(
            first not in position or second not in position
            or position[first] < position[second]
            for first, second in relation
        ):
            output.append(order)
    return tuple(output)


def stem_rows(relation, size):
    rows = []
    vertices = tuple(range(size))
    for subset in itertools.combinations(vertices, 3):
        if not is_ideal(relation, subset):
            continue
        kind = induced_type(relation, subset)
        if kind not in ("chain", "vee"):
            continue
        remainder = tuple(event for event in vertices if event not in subset)
        preparation_orders = linear_extensions_of_subset(relation, subset)
        completion_orders = linear_extensions_of_subset(relation, remainder)
        rows.append({
            "kind": kind,
            "stem": frozenset(subset),
            "remainder": frozenset(remainder),
            "preparation_orders": preparation_orders,
            "completion_orders": completion_orders,
            "preparation_count": len(preparation_orders),
            "completion_count": len(completion_orders),
        })
    return tuple(rows)


def common_future_representatives(size):
    seen = set()
    rows = []
    labelled_count = 0
    common_labelled_count = 0
    for relation in geometry.naturally_labelled_posets(size):
        labelled_count += 1
        stems = stem_rows(relation, size)
        if not any(row["kind"] == "chain" for row in stems):
            continue
        if not any(row["kind"] == "vee" for row in stems):
            continue
        common_labelled_count += 1
        key = geometry.canonical_induced(relation, tuple(range(size)))
        if key in seen:
            continue
        seen.add(key)
        rows.append({
            "relation": relation,
            "canonical_key": key,
            "stems": stems,
        })
    return {
        "size": size,
        "naturally_labelled_posets": labelled_count,
        "common_labelled_posets": common_labelled_count,
        "unlabelled_common_futures": len(rows),
        "rows": tuple(rows),
    }


def transition_amplitude(event, stage, relation, couplings):
    varpi, maxima = transfer.precursor_signature(event, relation)
    numerator = transfer.lambda_value(varpi, maxima, couplings)
    denominator = transfer.lambda_value(stage, 0, couplings)
    return math.sqrt(numerator / denominator)


def order_amplitude(order, relation, couplings):
    return np.prod([
        transition_amplitude(event, stage, relation, couplings)
        for stage, event in enumerate(order)
    ], dtype=complex)


def stem_amplitudes(stem, relation, couplings):
    preparation = tuple(
        order_amplitude(order, relation, couplings)
        for order in stem["preparation_orders"]
    )
    completion = []
    for order in stem["completion_orders"]:
        value = np.prod([
            transition_amplitude(event, stage, relation, couplings)
            for stage, event in enumerate(order, start=3)
        ], dtype=complex)
        completion.append(value)
    full = tuple(
        order_amplitude(prep + comp, relation, couplings)
        for prep in stem["preparation_orders"]
        for comp in stem["completion_orders"]
    )
    return {
        "preparation": preparation,
        "completion": tuple(completion),
        "full": full,
        "preparation_representative": preparation[0],
        "completion_representative": completion[0],
        "maximum_preparation_DGC_residual": max(
            abs(value - preparation[0]) for value in preparation
        ),
        "maximum_completion_DGC_residual": max(
            abs(value - completion[0]) for value in completion
        ),
        "maximum_full_DGC_residual": max(
            abs(value - full[0]) for value in full
        ),
    }


def normalized_effect(row):
    row = np.asarray(row, dtype=complex)
    norm = float(np.vdot(row, row).real)
    if norm <= TOL:
        raise ValueError("zero cap row")
    return np.outer(row.conj(), row) / norm


def projective_distance(first, second):
    return float(np.linalg.norm(first - second))


def carrier_columns():
    return np.asarray([
        [
            math.sqrt(peer.wilson_fraction(h)),
            math.sqrt(1.0 - peer.wilson_fraction(h)),
        ]
        for h in peer.GROUP
    ]).T


def effect_diagnostics(effect):
    values = np.linalg.eigvalsh(effect)
    complement_values = np.linalg.eigvalsh(np.eye(2) - effect)
    carrier = carrier_columns()
    kernel = carrier.conj().T @ effect @ carrier
    probabilities = np.real(np.diag(kernel))
    nonzero = [probabilities[peer.INDEX[h]]
               for h in peer.GROUP if h != peer.ZERO]
    covariance_residual = max(nonzero) - min(nonzero)

    rephasing_residual = 0.0
    for first_phase in (0.0, 0.37, 1.11):
        for second_phase in (0.0, -0.52, 2.03):
            unitary = np.diag(np.exp(1j * np.asarray(
                (first_phase, second_phase)
            )))
            transformed_effect = unitary @ effect @ unitary.conj().T
            transformed_carrier = unitary @ carrier
            transformed_kernel = (
                transformed_carrier.conj().T
                @ transformed_effect @ transformed_carrier
            )
            rephasing_residual = max(
                rephasing_residual, max_abs(transformed_kernel - kernel)
            )

    return {
        "minimum_effect_eigenvalue": float(values.min()),
        "minimum_complement_eigenvalue": float(complement_values.min()),
        "effect_completeness_residual": max_abs(
            effect + (np.eye(2) - effect) - np.eye(2)
        ),
        "carrier_kernel_minimum_eigenvalue": float(
            np.linalg.eigvalsh(kernel).min()
        ),
        "zero_record_cap_probability": float(
            probabilities[peer.INDEX[peer.ZERO]]
        ),
        "nonzero_record_cap_probability": float(nonzero[0]),
        "record_response": float(
            probabilities[peer.INDEX[peer.ZERO]] - nonzero[0]
        ),
        "GL2_record_covariance_residual": float(covariance_residual),
        "basis_rephasing_kernel_residual": rephasing_residual,
    }


def pair_cap_rows(chain, vee, relation, couplings):
    chain_amplitude = stem_amplitudes(chain, relation, couplings)
    vee_amplitude = stem_amplitudes(vee, relation, couplings)
    representative = np.asarray((
        chain_amplitude["completion_representative"],
        vee_amplitude["completion_representative"],
    ), dtype=complex)
    counts = np.asarray((
        chain["completion_count"], vee["completion_count"]
    ), dtype=float)
    return {
        "representative": representative,
        "orbit_average": representative,
        "raw_coherent_sum": counts * representative,
        "sqrt_multiplicity": np.sqrt(counts) * representative,
        "counts": counts,
        "chain_amplitudes": chain_amplitude,
        "vee_amplitudes": vee_amplitude,
    }


def append_universal_top(relation, size):
    return geometry.transitive_closure(
        size + 1,
        set(relation) | {(event, size) for event in range(size)},
    )


def extended_stem(stem, old_size, relation):
    remainder = tuple(sorted(
        set(range(old_size + 1)) - set(stem["stem"])
    ))
    return {
        "kind": stem["kind"],
        "stem": stem["stem"],
        "remainder": frozenset(remainder),
        "preparation_orders": stem["preparation_orders"],
        "completion_orders": linear_extensions_of_subset(
            relation, remainder
        ),
        "preparation_count": stem["preparation_count"],
        "completion_count": len(linear_extensions_of_subset(
            relation, remainder
        )),
    }


def run_cap_census():
    censuses = {
        size: common_future_representatives(size) for size in (5, 6)
    }
    aggregations = (
        "representative", "orbit_average", "raw_coherent_sum",
        "sqrt_multiplicity",
    )
    family_effects = {
        family: {aggregation: [] for aggregation in aggregations}
        for family in peer.coupling_families()
    }
    cap_rows = []
    maximum_DGC_residual = 0.0
    maximum_rephasing_residual = 0.0
    minimum_effect_eigenvalue = float("inf")
    minimum_complement_eigenvalue = float("inf")
    minimum_kernel_eigenvalue = float("inf")
    maximum_record_covariance_residual = 0.0
    count_ratio_histogram = Counter()

    for size, census in censuses.items():
        for future_index, future in enumerate(census["rows"]):
            chain_stems = [row for row in future["stems"]
                           if row["kind"] == "chain"]
            vee_stems = [row for row in future["stems"]
                         if row["kind"] == "vee"]
            for chain_index, chain in enumerate(chain_stems):
                for vee_index, vee in enumerate(vee_stems):
                    count_ratio_histogram[(
                        chain["completion_count"],
                        vee["completion_count"],
                    )] += 1
                    family_rows = []
                    for family, couplings in peer.coupling_families().items():
                        rows = pair_cap_rows(
                            chain, vee, future["relation"], couplings
                        )
                        maximum_DGC_residual = max(
                            maximum_DGC_residual,
                            rows["chain_amplitudes"][
                                "maximum_preparation_DGC_residual"
                            ],
                            rows["chain_amplitudes"][
                                "maximum_completion_DGC_residual"
                            ],
                            rows["chain_amplitudes"][
                                "maximum_full_DGC_residual"
                            ],
                            rows["vee_amplitudes"][
                                "maximum_preparation_DGC_residual"
                            ],
                            rows["vee_amplitudes"][
                                "maximum_completion_DGC_residual"
                            ],
                            rows["vee_amplitudes"][
                                "maximum_full_DGC_residual"
                            ],
                            abs(
                                rows["chain_amplitudes"]["full"][0]
                                - rows["vee_amplitudes"]["full"][0]
                            ),
                        )
                        effects = {}
                        diagnostics = {}
                        for aggregation in aggregations:
                            effect = normalized_effect(rows[aggregation])
                            effects[aggregation] = effect
                            family_effects[family][aggregation].append(effect)
                            diagnostic = effect_diagnostics(effect)
                            diagnostics[aggregation] = diagnostic
                            minimum_effect_eigenvalue = min(
                                minimum_effect_eigenvalue,
                                diagnostic["minimum_effect_eigenvalue"],
                            )
                            minimum_complement_eigenvalue = min(
                                minimum_complement_eigenvalue,
                                diagnostic["minimum_complement_eigenvalue"],
                            )
                            minimum_kernel_eigenvalue = min(
                                minimum_kernel_eigenvalue,
                                diagnostic["carrier_kernel_minimum_eigenvalue"],
                            )
                            maximum_record_covariance_residual = max(
                                maximum_record_covariance_residual,
                                diagnostic["GL2_record_covariance_residual"],
                            )
                            maximum_rephasing_residual = max(
                                maximum_rephasing_residual,
                                diagnostic["basis_rephasing_kernel_residual"],
                            )
                        family_rows.append({
                            "family": family,
                            "representative_row": rows["representative"],
                            "raw_row": rows["raw_coherent_sum"],
                            "effects": effects,
                            "diagnostics": diagnostics,
                        })
                    cap_rows.append({
                        "size": size,
                        "future_index": future_index,
                        "chain_stem_index": chain_index,
                        "vee_stem_index": vee_index,
                        "chain_stem": chain["stem"],
                        "vee_stem": vee["stem"],
                        "chain_completion_count": chain[
                            "completion_count"
                        ],
                        "vee_completion_count": vee[
                            "completion_count"
                        ],
                        "family_rows": family_rows,
                    })

    projective_spreads = {}
    projective_diameters = {}
    for family, aggregation_rows in family_effects.items():
        projective_spreads[family] = {}
        projective_diameters[family] = {}
        for aggregation, effects in aggregation_rows.items():
            reference = effects[0]
            projective_spreads[family][aggregation] = max(
                projective_distance(effect, reference) for effect in effects
            )
            projective_diameters[family][aggregation] = max(
                projective_distance(first, second)
                for first in effects for second in effects
            )

    # Move every five-event cap to a universal six-event future top while
    # keeping its two incoming stem embeddings fixed.
    cap_motion_rows = []
    maximum_cap_motion_residual = {
        aggregation: 0.0 for aggregation in aggregations
    }
    for future in censuses[5]["rows"]:
        relation6 = append_universal_top(future["relation"], 5)
        chain_stems = [row for row in future["stems"]
                       if row["kind"] == "chain"]
        vee_stems = [row for row in future["stems"]
                     if row["kind"] == "vee"]
        for chain in chain_stems:
            for vee in vee_stems:
                chain6 = extended_stem(chain, 5, relation6)
                vee6 = extended_stem(vee, 5, relation6)
                for family, couplings in peer.coupling_families().items():
                    before = pair_cap_rows(
                        chain, vee, future["relation"], couplings
                    )
                    after = pair_cap_rows(
                        chain6, vee6, relation6, couplings
                    )
                    residuals = {}
                    for aggregation in aggregations:
                        residual = projective_distance(
                            normalized_effect(before[aggregation]),
                            normalized_effect(after[aggregation]),
                        )
                        residuals[aggregation] = residual
                        maximum_cap_motion_residual[aggregation] = max(
                            maximum_cap_motion_residual[aggregation], residual
                        )
                    cap_motion_rows.append({
                        "family": family,
                        "chain_stem": chain["stem"],
                        "vee_stem": vee["stem"],
                        "residuals": residuals,
                    })

    maximum_aggregation_disagreement = 0.0
    for family, aggregation_rows in family_effects.items():
        for index in range(len(aggregation_rows["representative"])):
            effects = [aggregation_rows[name][index]
                       for name in aggregations]
            for first, second in itertools.combinations(effects, 2):
                maximum_aggregation_disagreement = max(
                    maximum_aggregation_disagreement,
                    projective_distance(first, second),
                )

    return {
        "censuses": {
            size: {
                key: value for key, value in census.items() if key != "rows"
            } for size, census in censuses.items()
        },
        "cap_pair_count": len(cap_rows),
        "completion_count_ratio_histogram": {
            str(key): value for key, value in sorted(
                count_ratio_histogram.items()
            )
        },
        "cap_rows": cap_rows,
        "projective_spreads": projective_spreads,
        "projective_diameters": projective_diameters,
        "maximum_cap_motion_residuals": maximum_cap_motion_residual,
        "maximum_aggregation_disagreement": (
            maximum_aggregation_disagreement
        ),
        "maximum_DGC_residual": maximum_DGC_residual,
        "minimum_effect_eigenvalue": minimum_effect_eigenvalue,
        "minimum_complement_eigenvalue": minimum_complement_eigenvalue,
        "minimum_carrier_kernel_eigenvalue": minimum_kernel_eigenvalue,
        "maximum_record_covariance_residual": (
            maximum_record_covariance_residual
        ),
        "maximum_basis_rephasing_residual": maximum_rephasing_residual,
    }


def classify(census):
    all_positive = (
        census["minimum_effect_eigenvalue"] > -TOL
        and census["minimum_complement_eigenvalue"] > -TOL
        and census["minimum_carrier_kernel_eigenvalue"] > -TOL
    )
    representative_local = (
        max(
            rows["representative"]
            for rows in census["projective_spreads"].values()
        ) < TOL
        and census["maximum_cap_motion_residuals"]["representative"] < TOL
    )
    raw_local = (
        max(
            rows["raw_coherent_sum"]
            for rows in census["projective_spreads"].values()
        ) < TOL
        and census["maximum_cap_motion_residuals"]["raw_coherent_sum"] < TOL
    )
    normalization_independent = (
        census["maximum_aggregation_disagreement"] < TOL
    )
    local_measurement = bool(
        all_positive
        and representative_local
        and raw_local
        and normalization_independent
        and census["maximum_DGC_residual"] < TOL
        and census["maximum_record_covariance_residual"] < TOL
        and census["maximum_basis_rephasing_residual"] < TOL
    )
    terminal_boundary = bool(
        all_positive
        and census["maximum_DGC_residual"] < TOL
        and census["maximum_record_covariance_residual"] < TOL
        and census["maximum_basis_rephasing_residual"] < TOL
        and not local_measurement
    )
    failure = not local_measurement and not terminal_boundary
    return {
        "all_cap_instruments_positive": bool(all_positive),
        "representative_path_cap_is_projectively_global": bool(
            representative_local
        ),
        "raw_all_path_cap_is_projectively_global": bool(raw_local),
        "cap_is_history_normalization_independent": bool(
            normalization_independent
        ),
        "local_measurement_reading": local_measurement,
        "distinguished_terminal_boundary_reading": terminal_boundary,
        "bond_two_cylinder_failure": failure,
    }


def main():
    census = run_cap_census()
    decision = classify(census)
    if decision["local_measurement_reading"]:
        verdict = (
            "the cap contraction is available at every reconvergence with "
            "cap/refoliation covariance; the bond supports a local-measurement "
            "reading"
        )
    elif decision["distinguished_terminal_boundary_reading"]:
        verdict = (
            "positive covariant contractions exist at chosen terminal caps, "
            "but causal structure does not select a normalization-independent "
            "movable cap ray; the bond supports a final-boundary-condition "
            "reading rather than a derived local measurement"
        )
    else:
        verdict = (
            "no positive cap-covariant contraction survives; the bond-two "
            "cylinder is rejected"
        )

    result = {
        "experiment": (
            "bond-two cylinder headline gate: cap/refoliation covariance"
        ),
        "pre_registered_interpretation": {
            "local_measurement": (
                "contraction available at any reconvergence event with "
                "cap/refoliation covariance and no hidden history-normalization "
                "choice"
            ),
            "final_boundary_condition": (
                "contraction consistent only after a distinguished terminal "
                "cap/history aggregation is chosen"
            ),
            "failure": "no positive covariant terminal contraction",
        },
        "premortem": {
            "analytical_first": (
                "DGC predicts representative cap collinearity; the census "
                "tests physical all-path aggregation"
            ),
            "observable": (
                "projective cap effect on one fixed chain/V bond"
            ),
            "smuggled_assumption": (
                "representative, raw coherent, orbit-average, and square-root "
                "multiplicity rules are kept separate"
            ),
            "algorithm_artifact": (
                "all naturally labelled posets through six events, all stem "
                "embeddings, and all completion orders"
            ),
        "effect_size": "deterministic projective distances and PSD spectra",
            "simplest_alternative": (
                "a representative-path convention can fake cap covariance"
            ),
            "falsifier": (
                "noncollinear physical all-path cap effects reject a movable "
                "local contraction"
            ),
        },
        "census": census,
        "decision": decision,
        "verdict": verdict,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== bond-two cap/refoliation covariance gate ===")
    print("common futures n=5/n=6:",
          census["censuses"][5]["unlabelled_common_futures"],
          census["censuses"][6]["unlabelled_common_futures"])
    print("cap pairs:", census["cap_pair_count"])
    print("completion count ratios:",
          census["completion_count_ratio_histogram"])
    print("max representative/raw projective spread:",
          max(row["representative"]
              for row in census["projective_spreads"].values()),
          max(row["raw_coherent_sum"]
              for row in census["projective_spreads"].values()))
    print("max aggregation disagreement:",
          census["maximum_aggregation_disagreement"])
    print("cap motion residuals:",
          census["maximum_cap_motion_residuals"])
    print("DGC/rephasing residuals:",
          census["maximum_DGC_residual"],
          census["maximum_basis_rephasing_residual"])
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
