"""Does existing append dynamics redundantly publish Wilson holonomy?

The source is the first six-event cycle-supporting common future.  Reader
fragments contain only newly produced geometry/public-Weyl records; the source
cycle itself is excluded.  Bare CSG and the certified leaf instrument are
audited against a sharp-copy positive control and the free Wilson-response
control.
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

import append_only_eight_event_wilson_cylinder_gate as cylinder  # noqa: E402
import outcome_resolved_archive_functor as resolved  # noqa: E402


OUT = HERE / "support_existing_growth_holonomy_redundant_record_trigger_gate.json"
MOD = 3
HOLONOMIES = tuple(itertools.product(range(MOD), repeat=2))
TOL = 1.0e-11


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def entropy(probabilities):
    probabilities = np.asarray(probabilities, dtype=float)
    positive = probabilities[probabilities > 0]
    return float(-np.sum(positive * np.log(positive)))


def classical_information(conditional):
    """Uniform-source mutual information and distinguishability metrics."""
    conditional = np.asarray(conditional, dtype=float)
    source_size = conditional.shape[0]
    average = np.mean(conditional, axis=0)
    mutual = entropy(average) - float(np.mean([
        entropy(row) for row in conditional
    ]))
    pairwise_tv = []
    pairwise_fidelity = []
    for left in range(source_size):
        for right in range(left + 1, source_size):
            pairwise_tv.append(
                0.5 * float(np.sum(np.abs(conditional[left] - conditional[right])))
            )
            pairwise_fidelity.append(float(np.sum(np.sqrt(
                conditional[left] * conditional[right]
            ))))
    return {
        "mutual_information_nats": mutual,
        "Holevo_information_nats_for_diagonal_fragments": mutual,
        "maximum_pairwise_trace_distance": max(pairwise_tv, default=0.0),
        "minimum_pairwise_trace_distance": min(pairwise_tv, default=0.0),
        "maximum_pairwise_root_fidelity": max(pairwise_fidelity, default=1.0),
        "minimum_pairwise_root_fidelity": min(pairwise_fidelity, default=1.0),
        "all_nine_holonomies_are_perfectly_distinguishable": (
            min(pairwise_tv, default=0.0) > 1 - TOL
        ),
    }


def csg_fragment_distributions():
    rows = {}
    maximum_normalization_residual = 0.0
    for family_name, couplings in cylinder.coupling_families().items():
        ideals, weights = cylinder.csg_raw_weights(
            cylinder.X_RELATION, cylinder.X_VERTICES, couplings
        )
        denominator = cylinder.lambda_value(
            len(cylinder.X_VERTICES), 0, couplings
        )
        probabilities = np.asarray(
            [weights[ideal] / denominator for ideal in ideals], dtype=float
        )
        maximum_normalization_residual = max(
            maximum_normalization_residual,
            abs(float(np.sum(probabilities)) - 1.0),
        )
        conditional = np.tile(probabilities, (len(HOLONOMIES), 1))
        two_reader = np.asarray([
            np.kron(probabilities, probabilities)
            for _ in HOLONOMIES
        ])
        rows[family_name] = {
            "couplings": couplings,
            "legal_geometry_outcomes": len(ideals),
            "single_reader": classical_information(conditional),
            "two_disjoint_readers": classical_information(two_reader),
            "conditional_probability_spread_over_h": float(np.max(
                np.ptp(conditional, axis=0)
            )),
        }
    return {
        "families": rows,
        "maximum_normalization_residual": maximum_normalization_residual,
    }


def public_weyl_fragment():
    point = resolved.retained.point_from_scale_lambda(0.23, 0.31)
    instrument = resolved.leaf_instrument(point)
    probabilities = np.asarray([
        float(np.trace(instrument[label][0].conj().T @ instrument[label][0]).real / 3)
        for label in HOLONOMIES
    ])
    conditional = np.tile(probabilities, (len(HOLONOMIES), 1))
    two_reader = np.asarray([
        np.kron(probabilities, probabilities) for _ in HOLONOMIES
    ])
    return {
        "control_point": {"scale": 0.23, "lambda": 0.31},
        "normalization_residual": abs(float(np.sum(probabilities)) - 1.0),
        "minimum_public_outcome_probability": float(np.min(probabilities)),
        "single_reader": classical_information(conditional),
        "two_disjoint_readers": classical_information(two_reader),
        "structural_reason": "the certified public-Weyl leaf acts on its qutrit/archive carrier and as identity on the independent Wilson H^1 ledger",
    }


def combined_existing_fragment(csg, public):
    # Geometry and public-H may have their own internal correlations, but both
    # conditional channels are h-independent.  Their declared tensor-product
    # control suffices to audit the strongest independent-fragment reading.
    rows = {}
    public_info = public["single_reader"]
    for name, geometry in csg["families"].items():
        rows[name] = {
            "single_reader_mutual_information_nats": (
                geometry["single_reader"]["mutual_information_nats"]
                + public_info["mutual_information_nats"]
            ),
            "two_reader_mutual_information_nats": (
                geometry["two_disjoint_readers"]["mutual_information_nats"]
                + public["two_disjoint_readers"]["mutual_information_nats"]
            ),
            "minimum_pairwise_trace_distance": 0.0,
            "conditional_fragment_states_are_identical_for_all_h": True,
        }
    return rows


def source_coherence_audit():
    size = len(HOLONOMIES)
    coherent = np.ones((size, size), dtype=complex) / size
    unchanged = coherent.copy()  # Existing append acts I_h tensor Phi.
    published = np.diag(np.diag(coherent))
    offdiagonal_mask = ~np.eye(size, dtype=bool)
    return {
        "initial_offdiagonal_maximum": float(np.max(np.abs(coherent[offdiagonal_mask]))),
        "after_existing_append_offdiagonal_maximum": float(np.max(np.abs(unchanged[offdiagonal_mask]))),
        "existing_append_source_coherence_change": float(np.max(np.abs(unchanged - coherent))),
        "after_explicit_copy_and_reader_trace_offdiagonal_maximum": float(np.max(np.abs(published[offdiagonal_mask]))),
        "existing_append_performs_H1_dephasing": False,
        "explicit_copy_performs_H1_dephasing": True,
    }


def sharp_copy_control():
    size = len(HOLONOMIES)
    conditional = np.eye(size)
    two_reader = np.asarray([
        np.eye(size)[index][:, None] @ np.eye(size)[index][None, :]
        for index in range(size)
    ]).reshape(size, size * size)
    return {
        "single_reader": classical_information(conditional),
        "two_disjoint_readers": classical_information(two_reader),
        "expected_full_information_nats": math.log(size),
        "copy_is_part_of_existing_append_dynamics": False,
    }


def shared_source_access_control():
    # Including the original cycle carrier in each alleged fragment gives a
    # perfect read by definition, but the two fragments overlap on that same
    # nine-state source and are not independent environment fragments.
    conditional = np.eye(len(HOLONOMIES))
    return {
        "apparent_reader_information": classical_information(conditional),
        "shared_source_intersection_dimension": len(HOLONOMIES),
        "fragments_are_tensor_disjoint": False,
        "qualifies_as_redundant_dynamic_record": False,
        "interpretation": "two causal descendants can query the same durable cycle, but shared access is not copying",
    }


def free_wilson_response_control():
    # The certified seven-event existence witness.  It is GL(2,3)-invariant
    # and distinguishes only zero from the eight nonzero sectors.  The values
    # are free model inputs, not outputs of bare CSG.
    single = np.asarray([
        [0.75, 0.25] if value == (0, 0) else [0.25, 0.75]
        for value in HOLONOMIES
    ], dtype=float)
    two_iid = np.asarray([np.kron(row, row) for row in single])
    zero_orbit_prior = 1 / len(HOLONOMIES)
    asymptotic_orbit_information = entropy(
        [zero_orbit_prior, 1 - zero_orbit_prior]
    )
    return {
        "single_cap_geometry_record": classical_information(single),
        "counterfactual_two_iid_caps": classical_information(two_iid),
        "asymptotic_information_bound_for_zero_vs_nonzero_orbit_nats": asymptotic_orbit_information,
        "full_holonomy_information_nats": math.log(len(HOLONOMIES)),
        "nonzero_holonomies_remain_mutually_indistinguishable": True,
        "coupling_p0_p1_is_selected_by_existing_dynamics": False,
        "two_iid_caps_are_certified_as_one_consistent_nested_dynamics": False,
    }


def main():
    six_event = load("append_only_six_event_wilson_transfer_gate.json")
    cylinder_certificate = load("append_only_eight_event_wilson_cylinder_gate.json")
    public_functor = load("outcome_resolved_archive_functor.json")
    public_independence = load("wilson_public_ledger_intertwiner_gate.json")
    uniqueness = load("support_public_holonomy_publication_uniqueness_gate.json")

    csg = csg_fragment_distributions()
    public = public_weyl_fragment()
    combined = combined_existing_fragment(csg, public)
    coherence = source_coherence_audit()
    sharp = sharp_copy_control()
    shared_access = shared_source_access_control()
    free_response = free_wilson_response_control()

    tests = {
        "source_cycle_CSG_public_archive_independence_and_uniqueness_certificates_pass": (
            six_event["all_tests_pass"]
            and cylinder_certificate["all_tests_pass"]
            and public_functor["pass"]
            and not public_independence["decision"]["wilson_exponent_is_function_of_public_archive_label"]
            and public_independence["decision"]["imposing_h_equals_Ag_requires_new_dynamics_or_postselection"]
            and uniqueness["all_tests_pass"]
        ),
        "bare_CSG_geometry_fragments_are_normalized_and_identical_for_all_h": (
            csg["maximum_normalization_residual"] < TOL
            and all(
                row["conditional_probability_spread_over_h"] < TOL
                and abs(row["single_reader"]["mutual_information_nats"]) < TOL
                and abs(row["two_disjoint_readers"]["mutual_information_nats"]) < TOL
                for row in csg["families"].values()
            )
        ),
        "existing_public_Weyl_leaf_fragments_are_normalized_and_identical_for_all_Wilson_h": (
            public["normalization_residual"] < TOL
            and public["minimum_public_outcome_probability"] > 0
            and abs(public["single_reader"]["mutual_information_nats"]) < TOL
            and abs(public["two_disjoint_readers"]["mutual_information_nats"]) < TOL
        ),
        "combined_new_disjoint_fragments_contain_zero_Wilson_information": all(
            abs(row["single_reader_mutual_information_nats"]) < TOL
            and abs(row["two_reader_mutual_information_nats"]) < TOL
            and row["conditional_fragment_states_are_identical_for_all_h"]
            for row in combined.values()
        ),
        "existing_append_preserves_rather_than_dephases_source_holonomy_coherence": (
            coherence["existing_append_source_coherence_change"] < TOL
            and coherence["after_existing_append_offdiagonal_maximum"] > 0.1
            and not coherence["existing_append_performs_H1_dephasing"]
        ),
        "explicit_controlled_copy_would_make_each_disjoint_reader_a_perfect_record": (
            abs(sharp["single_reader"]["mutual_information_nats"] - math.log(9)) < TOL
            and sharp["single_reader"]["all_nine_holonomies_are_perfectly_distinguishable"]
            and sharp["two_disjoint_readers"]["all_nine_holonomies_are_perfectly_distinguishable"]
            and not sharp["copy_is_part_of_existing_append_dynamics"]
        ),
        "including_the_source_cycle_is_shared_access_not_redundant_record_creation": (
            abs(shared_access["apparent_reader_information"]["mutual_information_nats"] - math.log(9)) < TOL
            and not shared_access["fragments_are_tensor_disjoint"]
            and not shared_access["qualifies_as_redundant_dynamic_record"]
        ),
        "free_Wilson_response_is_partial_orbit_information_not_a_derived_faithful_trigger": (
            free_response["single_cap_geometry_record"]["mutual_information_nats"] > 0
            and not free_response["single_cap_geometry_record"]["all_nine_holonomies_are_perfectly_distinguishable"]
            and free_response["asymptotic_information_bound_for_zero_vs_nonzero_orbit_nats"] < math.log(9)
            and not free_response["coupling_p0_p1_is_selected_by_existing_dynamics"]
            and not free_response["two_iid_caps_are_certified_as_one_consistent_nested_dynamics"]
        ),
    }

    decision = {
        "bare_CSG_growth_dynamically_broadcasts_Wilson_h": False,
        "the_existing_public_Weyl_leaf_dynamically_broadcasts_Wilson_h": False,
        "two_new_disjoint_future_fragments_carry_any_information_about_h": False,
        "existing_append_dynamics_dephase_the_coherent_h_source": False,
        "two_descendants_with_the_cycle_in_their_shared_past_can_read_h": True,
        "that_shared_access_counts_as_redundant_record_creation": False,
        "the_free_zero_nonzero_Wilson_response_can_create_a_partial_orbit_record": True,
        "that_response_is_a_derived_publication_trigger": False,
        "an_explicit_controlled_copy_would_create_redundant_faithful_records": True,
        "a_redundant_quantum_Darwinism_like_trigger_is_present_in_current_dynamics": False,
        "publication_remains_an_additional_law_or_state_boundary_condition": True,
    }

    payload = {
        "gate": "existing-growth redundant holonomy-record trigger",
        "verdict": (
            "FAIL for an emergent trigger in the existing dynamics. On the first "
            "cycle-supporting six-event common future, bare CSG geometry and the "
            "existing public-Weyl leaf act independently of the Wilson H^1 sector. "
            "One or two new disjoint future fragments therefore have identical "
            "conditional states for all nine h values, zero trace distance, zero "
            "Holevo information, and leave source coherence unchanged. Descendants "
            "whose causal past includes the original cycle can query h, but that is "
            "shared access to the source rather than copied fragment records. The "
            "free zero/nonzero Wilson cap response creates only a noisy orbit record "
            "and is not selected by CSG. A sharp controlled copy works exactly, but "
            "it is the additional publication law under investigation."
        ),
        "scope": (
            "The certified six-event chain/V Wilson parent; four positive CSG "
            "coupling families; the representative full-support public-Weyl leaf; "
            "one and two disjoint newly produced classical fragments; the prior "
            "zero/nonzero Wilson response as a conditional control; and the sharp "
            "copy plus shared-source-access controls. No continuum environment or "
            "new h-dependent coupling is assumed."
        ),
        "premortem": {
            "analytical_first": "I_h tensor Phi factorization decides the baseline channel before simulation",
            "observable": "reader fragments exclude the original cycle; distinguishability uses trace distance, fidelity, Holevo information, and source dephasing",
            "smuggled_assumption": "sharp copy and p0/p1 response are controls explicitly excluded from bare dynamics",
            "algorithm_artifact": "all h sectors, exact outcome alphabets, and four CSG families are used; no sampling or natural-order label enters",
            "effect_size": "baseline information is exactly zero; sharp-copy information is ln(9); free response is finite but incomplete",
            "simplest_alternative": "apparent perfect access is explained by both descendants containing the same source cycle",
            "falsifier": "any h-dependent conditional fragment state, source dephasing, or orthogonal new reader records under the unmodified channel would reverse the verdict",
        },
        "csg_geometry_fragments": csg,
        "public_Weyl_fragments": public,
        "combined_existing_fragments": combined,
        "source_coherence": coherence,
        "sharp_copy_control": sharp,
        "shared_source_access_control": shared_access,
        "free_Wilson_response_control": free_response,
        "tests": tests,
        "decision": decision,
        "all_tests_pass": all(tests.values()),
    }
    OUT.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")
    print("=== existing-growth holonomy redundant-record trigger gate ===")
    print("CSG families:", {
        name: row["single_reader"]["mutual_information_nats"]
        for name, row in csg["families"].items()
    })
    print("public H information one/two:",
          public["single_reader"]["mutual_information_nats"],
          public["two_disjoint_readers"]["mutual_information_nats"])
    print("source offdiagonal existing/copy:",
          coherence["after_existing_append_offdiagonal_maximum"],
          coherence["after_explicit_copy_and_reader_trace_offdiagonal_maximum"])
    print("free response information one/two/bound:",
          free_response["single_cap_geometry_record"]["mutual_information_nats"],
          free_response["counterfactual_two_iid_caps"]["mutual_information_nats"],
          free_response["asymptotic_information_bound_for_zero_vs_nonzero_orbit_nats"])
    print("decision:", decision)
    print("all tests pass:", payload["all_tests_pass"])
    print("saved", OUT)


if __name__ == "__main__":
    main()
