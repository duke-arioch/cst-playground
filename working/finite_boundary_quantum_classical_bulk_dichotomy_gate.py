"""Cross-ledger certificate for the finite boundary-quantum/classical-bulk theorem.

This script does not rerun the constituent censuses.  It treats their JSON
ledgers as proof certificates, checks the exact decisions and numerical margins
used by the theorem, and records the dependency graph.  The theorem is finite
and conditional; the script deliberately refuses any universal extrapolation.
"""

from __future__ import annotations

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
TOL = 1.0e-10
JSON_PATH = HERE / "finite_boundary_quantum_classical_bulk_dichotomy_gate.json"


FILES = {
    "decorated_growth": "append_only_wilson_local_diamond_census.json",
    "record_genesis": "common_past_retained_record_genesis_gate.json",
    "carrier": "minimal_future_geometry_carrier_gate.json",
    "sequential_morita": "unlabeled_morita_amplitude_cylinder_gate.json",
    "categorical_morita": "morita_groupoid_convolution_gate.json",
    "boundary": "completed_region_decoherence_functional_gate.json",
    "composition": "completed_region_composition_gate.json",
    "transfer": "completed_region_interboundary_transfer_gate.json",
    "tangent": "read_local_kraus_tangent_classification_gate.json",
}


def load(name):
    path = HERE / FILES[name]
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def main():
    ledgers = {name: load(name) for name in FILES}
    growth = ledgers["decorated_growth"]
    record = ledgers["record_genesis"]
    carrier = ledgers["carrier"]
    sequential = ledgers["sequential_morita"]
    categorical = ledgers["categorical_morita"]
    boundary = ledgers["boundary"]
    composition = ledgers["composition"]
    transfer = ledgers["transfer"]
    tangent = ledgers["tangent"]

    lemmas = {
        "L1_decorated_Markov_growth_is_consistent": all((
            growth["tests"]["durable_archive_policy_normalizes"],
            growth["tests"][
                "durable_archive_policy_sews_every_responsive_diamond"
            ],
            growth["tests"][
                "durable_archive_policy_passes_every_bc_comparison"
            ],
            record["gates"]["retained_record_write_is_covariant"],
            record["gates"]["keyed_provenance_is_exact_join"],
        )),
        "L2_exactly_one_physical_local_probability_contrast": all((
            tangent["decision"][
                "one_physical_probability_backreaction_direction_survives"
            ],
            tangent["decision"][
                "probability_direction_integrates_with_Bell_and_DGC"
            ],
            tangent["decision"]["probability_direction_is_cap_positive"],
            tangent["summary"][
                "physical_record_geometry_probability_dimension"
            ] == 1,
        )),
        "L3_local_independent_birth_phase_is_gauge": all((
            tangent["decision"][
                "independent_birth_phase_cohomology_is_trivial"
            ],
            tangent["decision"][
                "intrinsic_phase_control_is_pure_coboundary"
            ],
            tangent["summary"][
                "physical_phase_cohomology_dimension"
            ] == 0,
        )),
        "L4_no_Bell_local_generated_future_geometry_carrier": all((
            carrier["gates"]["dimension_two_algebraic_carrier_exists"],
            carrier["gates"]["dimension_one_is_excluded"],
            not carrier["gates"]["finite_peer_quota_is_Bell_local"],
            not carrier["gates"][
                "minimal_chain_fork_scalar_response_is_Bell_local"
            ],
            not carrier["gates"]["minimal_coherent_carrier_can_be_broadcast"],
        )),
        "L5_automatic_local_Morita_erasure_is_excluded": all((
            sequential["decision"]["fine_labelled_CSG_isometry_passes"],
            sequential["decision"]["unlabeled_probability_cylinder_passes"],
            not sequential["decision"]["bare_Morita_amplitude_normalizes"],
            not sequential["decision"]["bare_Morita_quotient_composes"],
            not sequential["decision"][
                "local_measurement_derived_inside_standard_CSG"
            ],
            not categorical["decision"][
                "universal_coupling_independent_intermediate_weight_exists"
            ],
            not categorical["decision"]["categorical_Morita_rescue_passes"],
        )),
        "L6_completed_boundary_quantum_functional_exists": all((
            boundary["decision"]["strong_positivity_passes"],
            boundary["decision"]["completed_region_normalizes"],
            boundary["decision"][
                "unread_boundary_recovers_classical_decorated_growth"
            ],
            boundary["decision"][
                "conditioned_boundary_has_genuine_interference"
            ],
            boundary["decision"][
                "completed_region_decoherence_functional_passes"
            ],
        )),
        "L7_completed_boundaries_compose_operationally": all((
            composition["decision"][
                "nested_joint_is_strongly_positive_and_normalized"
            ],
            composition["decision"][
                "disjoint_marginals_are_no_signalling"
            ],
            composition["decision"]["spacelike_order_independence_passes"],
            composition["decision"][
                "durable_completed_region_composition_passes"
            ],
        )),
        "L8_standard_CSG_transport_is_consistent_but_not_quantum_selected": all((
            transfer["decision"]["legal_birth_instrument_is_CPTP"],
            transfer["decision"]["direct_and_staged_cylinders_agree"],
            transfer["decision"]["compatible_interboundary_transport_exists"],
            not transfer["decision"][
                "standard_CSG_induces_nontrivial_carrier_dynamics"
            ],
            not transfer["decision"][
                "CSG_probabilities_and_DGC_uniquely_select_positive_lift"
            ],
        )),
    }

    margins = {
        "decorated_growth_maximum_DGC_residual": growth["metrics"][
            "maximum_archive_dgc_residual"
        ],
        "decorated_growth_maximum_Bell_residual": growth["metrics"][
            "maximum_archive_bc_residual"
        ],
        "probability_contrast_maximum_DGC_residual": tangent["summary"][
            "contrast_integration"
        ]["maximum_DGC_residual"],
        "probability_contrast_maximum_Bell_residual": tangent["summary"][
            "contrast_integration"
        ]["maximum_Bell_residual"],
        "phase_H1_dimension": tangent["summary"][
            "physical_phase_cohomology_dimension"
        ],
        "boundary_minimum_conditioned_interference": boundary["summary"][
            "minimum_conditioned_interference"
        ],
        "boundary_minimum_kernel_eigenvalue": min(
            boundary["summary"]["minimum_yes_eigenvalue"],
            boundary["summary"]["minimum_no_eigenvalue"],
        ),
        "composition_maximum_repeat_mismatch": composition["summary"][
            "maximum_repeat_mismatch_probability"
        ],
        "transfer_maximum_non_scalar_component": max(
            transfer["summary"][
                "maximum_one_step_kraus_non_scalar_residual"
            ],
            transfer["summary"][
                "maximum_two_step_kraus_non_scalar_residual"
            ],
        ),
    }
    numerical_certificate = all((
        margins["decorated_growth_maximum_DGC_residual"] < TOL,
        margins["decorated_growth_maximum_Bell_residual"] < TOL,
        margins["probability_contrast_maximum_DGC_residual"] < TOL,
        margins["probability_contrast_maximum_Bell_residual"] < TOL,
        margins["phase_H1_dimension"] == 0,
        margins["boundary_minimum_conditioned_interference"] > TOL,
        margins["boundary_minimum_kernel_eigenvalue"] > -TOL,
        margins["composition_maximum_repeat_mismatch"] < TOL,
        margins["transfer_maximum_non_scalar_component"] < TOL,
    ))

    theorem = {
        "decorated_classical_bulk_exists": lemmas[
            "L1_decorated_Markov_growth_is_consistent"
        ] and lemmas["L2_exactly_one_physical_local_probability_contrast"],
        "coherent_local_Markov_bulk_is_not_derived": all((
            lemmas["L3_local_independent_birth_phase_is_gauge"],
            lemmas["L4_no_Bell_local_generated_future_geometry_carrier"],
            lemmas["L5_automatic_local_Morita_erasure_is_excluded"],
            lemmas[
                "L8_standard_CSG_transport_is_consistent_but_not_quantum_selected"
            ],
        )),
        "positive_composable_quantum_boundary_exists": (
            lemmas["L6_completed_boundary_quantum_functional_exists"]
            and lemmas["L7_completed_boundaries_compose_operationally"]
        ),
        "finite_dichotomy_is_certified": False,
    }
    theorem["finite_dichotomy_is_certified"] = (
        all(lemmas.values())
        and numerical_certificate
        and theorem["decorated_classical_bulk_exists"]
        and theorem["coherent_local_Markov_bulk_is_not_derived"]
        and theorem["positive_composable_quantum_boundary_exists"]
    )

    result = {
        "experiment": (
            "finite boundary-quantum/classical-bulk dichotomy cross-ledger certificate"
        ),
        "scope": (
            "the certified finite Wilson/archive and completed-region sectors; "
            "not arbitrary causal sets or continuum quantum gravity"
        ),
        "dependencies": {
            name: {"file": filename, "experiment": ledgers[name]["experiment"]}
            for name, filename in FILES.items()
        },
        "lemmas": lemmas,
        "margins": margins,
        "numerical_certificate": numerical_certificate,
        "theorem": theorem,
        "escape_clauses": [
            "timelike field/interface transport not represented by commuting-birth H1",
            "non-Markov whole-history quantum measure with endpoint-dependent composition",
            "higher-categorical provenance/refoliation state",
            "a new covariantly generated local carrier outside the tested Bell assumptions",
        ],
        "verdict": (
            "Under the certified finite Markov, read-local, durable-record, and "
            "independent-birth hypotheses, the bulk has one classical decorated "
            "backreaction direction and no gauge-inequivalent coherent local phase, "
            "while a positive composable completed-boundary quantum functional exists."
        ),
    }
    JSON_PATH.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== finite boundary-quantum/classical-bulk theorem gate ===")
    print("lemmas:", lemmas)
    print("numerical certificate:", numerical_certificate)
    print("theorem:", theorem)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
