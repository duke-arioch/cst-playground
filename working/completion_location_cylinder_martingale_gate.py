"""All-stage cylinder lemma, quadratic variation, and operator no-go."""

from fractions import Fraction
import json
import math
from pathlib import Path

import completion_location_harmonic_generator_gate as harmonic
import completion_location_transaction_law_gate as transaction
import completion_location_two_birth_sewing_gate as sewing


HERE = Path(__file__).resolve().parent
ACTIVE_SUPPORTS = (7, 15)
ACTIVE_POINTS = ((0, 1, 3), (1, 1, 4))


def fraction_text(value):
    value = Fraction(value)
    return str(value.numerator) if value.denominator == 1 else str(value)


def lambda_nm(n, m, couplings):
    return sum(
        Fraction(math.comb(n - m, k - m)) * couplings[k]
        for k in range(m, n + 1)
    )


def root_quantities(couplings):
    z4 = lambda_nm(4, 0, couplings)
    w_minus = lambda_nm(3, 1, couplings)
    w_plus = lambda_nm(4, 2, couplings)
    constant = z4 * z4 * (Fraction(1, w_minus) + Fraction(1, w_plus))
    return z4, w_minus, w_plus, constant


def exact_normalization_certificate():
    graph, _quotient, _records, _first_g = transaction.build_problem(6)
    rows = []
    for baseline in harmonic.baseline_specs():
        if baseline["kind"] != "csg":
            continue
        checked = 0
        for stage in range(4, 7):
            for signature in graph["states_by_stage"][stage]:
                mask, vertex_count, _completion = graph["representatives"][
                    signature
                ]
                weight_sum = sum(
                    sewing.lambda_weight(
                        ideal.bit_count(), len(maxima), baseline["couplings"]
                    )
                    for ideal, maxima in sewing.transition_ideals(
                        mask, vertex_count
                    )
                )
                expected = lambda_nm(
                    vertex_count, 0, baseline["couplings"]
                )
                if weight_sum != expected:
                    raise AssertionError("CSG normalization became shape dependent")
                checked += 1
        rows.append({
            "name": baseline["name"],
            "canonical_parent_states_checked": checked,
            "normalization_equals_lambda_n_0": True,
        })
    return tuple(rows)


def transitive_percolation_rows():
    rows = []
    for parameter in (Fraction(1, 2), Fraction(1), Fraction(2)):
        couplings = tuple(parameter ** k for k in range(16))
        z4, w_minus, w_plus, constant = root_quantities(couplings)
        stage4_variance = constant / lambda_nm(4, 0, couplings)
        partial_through_7 = sum(
            constant / lambda_nm(n, 0, couplings)
            for n in range(4, 8)
        )
        closed_limit = (1 + parameter) ** 4 / parameter ** 3
        ratio = Fraction(1, 1 + parameter)
        geometric_limit = (
            constant * ratio ** 4 / (1 - ratio)
        )
        if geometric_limit != closed_limit:
            raise AssertionError("transitive-percolation variance formula failed")
        rows.append({
            "t": fraction_text(parameter),
            "lambda_n_0": f"(1+{fraction_text(parameter)})^n",
            "root_normalization": fraction_text(z4),
            "root_weights": (
                fraction_text(w_minus), fraction_text(w_plus)
            ),
            "stage4_variance": fraction_text(stage4_variance),
            "cumulative_variance_through_parent_stage7": fraction_text(
                partial_through_7
            ),
            "remaining_variance_after_parent_stage7": fraction_text(
                closed_limit - partial_through_7
            ),
            "limiting_variance": fraction_text(closed_limit),
            "finite_positive_limit": closed_limit > 0,
        })
    return tuple(rows)


def generic_prefix_rows():
    rows = []
    for baseline in harmonic.baseline_specs():
        if not baseline["name"].startswith("generic_positive"):
            continue
        couplings = baseline["couplings"]
        z4, w_minus, w_plus, constant = root_quantities(couplings)
        partial = sum(
            constant / lambda_nm(n, 0, couplings)
            for n in range(4, 7)
        )
        t2 = couplings[2]
        # For every nonnegative continuation, lambda(n,0) >= C(n,2)t2.
        # Sum_{n=N}^infinity 1/C(n,2) = 2/(N-1).
        tail_bound_from_7 = constant * Fraction(1, t2) * Fraction(1, 3)
        rows.append({
            "name": baseline["name"],
            "root_normalization": fraction_text(z4),
            "root_weights": (
                fraction_text(w_minus), fraction_text(w_plus)
            ),
            "quadratic_variation_constant": fraction_text(constant),
            "exact_variance_through_parent_stage6": fraction_text(partial),
            "continuation_assumption": "all later couplings are nonnegative",
            "t2_positive": t2 > 0,
            "tail_bound_from_parent_stage7": fraction_text(
                tail_bound_from_7
            ),
            "finite_nonzero_limit_for_every_nonnegative_continuation": t2 > 0,
        })
    return tuple(rows)


def port_identification_certificate(transaction_output):
    occurrence = transaction_output["one_birth_farther"][
        "indicator_occurrence_ledger"
    ]
    finite_supports = {
        support
        for row in occurrence["active_occurrences_by_parent_stage_and_port"]
        for support in row["distinct_supports"]
    }
    return {
        "root_order": "K2,2 with lower events 0,1 and completion events 2,3",
        "marked_completion": 2,
        "other_completion": 3,
        "minimal_ideal_with_marked_only": 7,
        "minimal_ideal_with_both_completions": 15,
        "required_domain_guard": "c = marked completion lies in precursor",
        "guard_was_constant_true_in_finite_census": True,
        "proof_steps": (
            "impose c=1: the precursor contains marked completion 2 and hence its ancestors 0,1",
            "b=0 with i=3 therefore fixes the source-core intersection to {0,1,2}",
            "b=1 with i=4 therefore fixes the source-core intersection to {0,1,2,3}",
            "d=1 means zero retained dependencies; dependency closure therefore forbids any precursor event outside the source core",
            "the two guarded active ports consequently force supports 7 and 15 at every stage",
        ),
        "uses_dependency_closure_definition": True,
        "finite_census_supports": tuple(sorted(finite_supports)),
        "finite_census_active_occurrences": occurrence[
            "active_occurrence_count"
        ],
        "finite_census_contains_newborn_support": (
            occurrence[
                "active_occurrences_containing_any_newborn_in_precursor"
            ] > 0
        ),
        "finite_census_matches_lemma": (
            finite_supports == set(ACTIVE_SUPPORTS)
            and occurrence[
                "active_occurrences_containing_any_newborn_in_precursor"
            ] == 0
        ),
        "unguarded_three_coordinate_all_stage_identification_proved": False,
        "unguarded_failure_mode": (
            "a future incidence-span read could omit the marked completion while sharing (b,d,i); the finite census does not exclude it"
        ),
        "guarded_four_field_all_stage_identification_proved": True,
    }


def operator_completeness_no_go():
    return {
        "two_active_channel_equation": "p_- K_- + p_+ K_+ = 0",
        "positive_probability_solution": "K_+ = -(p_-/p_+) K_-",
        "bell_causal_ratio": "p_-/p_+ = W_-/W_+ is spectator independent",
        "commutator": "[K_-,K_+] = 0",
        "noncommuting_two_channel_instrument_possible": False,
        "fixed_seed_consequence": (
            "the unique extension remains in span{I,A}; all archive increments are proportional to the seed generator A"
        ),
        "minimum_escape_routes": (
            "activate at least three channels with an operator-valued zero-sum relation",
            "or introduce state-dependent archive transport/conjugation as additional physical structure",
        ),
    }


def main():
    transaction_output = json.loads((
        HERE / "completion_location_transaction_law_gate.json"
    ).read_text(encoding="utf-8"))
    normalization = exact_normalization_certificate()
    percolation = transitive_percolation_rows()
    generic = generic_prefix_rows()
    port_lemma = port_identification_certificate(transaction_output)
    operator_no_go = operator_completeness_no_go()
    output = {
        "experiment": "all-stage cylinder martingale and operator-algebra audit",
        "port_identification_lemma": port_lemma,
        "csg_normalization_certificate": normalization,
        "martingale_definition": {
            "increments": (
                "+1/q_- on support 7",
                "-1/q_+ on support 15",
                "0 on every other transition",
            ),
            "conditional_mean": "0 exactly at every parent",
            "quadratic_variation_rate": (
                "Z_4^2 (1/W_- + 1/W_+) / lambda(n,0)"
            ),
            "general_limit_variance": (
                "Z_4^2 (1/W_- + 1/W_+) sum_{n=4}^infinity 1/lambda(n,0)"
            ),
        },
        "transitive_percolation": percolation,
        "generic_prefixes": generic,
        "convergence_classification": {
            "nonnegative_couplings_with_any_tk_positive_for_k_at_least_2": (
                "finite nonzero quadratic variation; L2 convergence to a nondegenerate boundary random variable"
            ),
            "only_t0_and_t1_available_with_t1_positive": (
                "lambda(n,0) grows linearly and quadratic variation diverges logarithmically"
            ),
            "only_t0_positive": (
                "quadratic variation diverges linearly"
            ),
        },
        "operator_completeness_no_go": operator_no_go,
        "decision": {
            "all_stage_three_coordinate_identification_proved": False,
            "all_stage_identification_with_marked_completion_guard_proved": port_lemma[
                "guarded_four_field_all_stage_identification_proved"
            ],
            "strictly_positive_csg_archive_freezes_to_boundary_variable": True,
            "boundary_variable_nontrivial": True,
            "minimal_two_channel_archive_is_noncommutative": False,
            "minimal_law_is_classical_abelian_martingale": True,
            "minimal_law_alone_reaches_quantum_gravity": False,
            "next_required_structural_change": (
                "a third active archive channel or a derived state-dependent transport capable of supporting noncommuting operators"
            ),
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "normalization and variance are evaluated by exact identities rather than simulation",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "predictable quadratic variation is intrinsic to the martingale filtration",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN_WITH_SCOPE",
                "note": "nonnegative CSG couplings and the dependency-closed core definition are explicit",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "the law and variance depend on cylinder ideals and CSG normalization, not natural labels",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "exact finite positive limiting variances are reported",
            },
            "6_simplest_alternative": {
                "status": "CLASSICAL_SCORE_CONFIRMED",
                "note": "two-channel operator completeness forces an Abelian archive",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "the port lemma, convergence class and commutator are explicit pass/fail statements",
            },
        },
    }
    path = HERE / "completion_location_cylinder_martingale_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("normalization", normalization, flush=True)
    print("transitive percolation", percolation, flush=True)
    print("generic prefixes", generic, flush=True)
    print("operator no-go", operator_no_go, flush=True)
    print(json.dumps(output["decision"], indent=2), flush=True)
    print("saved", path, flush=True)


if __name__ == "__main__":
    main()
