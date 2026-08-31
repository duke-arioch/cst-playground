"""Mayer-Vietoris seam / pointed-TQFT entropy junction gate.

This gate deliberately separates three quantities that coincide on the C4
witness but need not be the same physical observable:

1. CST conditional seam entropy s ln(3);
2. the categorical topological constant gamma=ln(D) of candidate centers;
3. raw extended-edge entanglement of a uniform flat Z3 gauge state.

The K(2,4) connected-overlap control is the discriminator.  A match only on
C4 is not promoted to a topological-entanglement-entropy theorem.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from support_general_public_holonomy_ledger_theorem_gate import (
    MOD,
    all_subgraphs,
    components,
    cover_audit,
    graph,
    subgraph_union,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_mayer_vietoris_tqft_entropy_junction_gate.json"
TOLERANCE = 1.0e-11


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def edge_rank(vertices, edges):
    """Rank of the oriented vertex-to-edge coboundary over any prime field."""
    return len(vertices) - components(graph(vertices, edges))


def flat_gauge_entropy_exponent(union, selected_edges):
    """Schmidt-entropy coefficient of the uniform trivial-flux gauge state.

    Let C=im(delta_G) be the subgroup of pure-gauge edge configurations and
    |Psi_G>=|C|^{-1/2} sum_{c in C}|c>.  Across an edge split A|A^c, the
    Schmidt rank is p^e with

        e = rank(delta_A)+rank(delta_Ac)-rank(delta_G).

    Hence S_A=e ln(p).  This is an extended-edge graph-state observable, not
    by itself the Kitaev-Preskill/Levin-Wen topological subtraction.
    """
    vertices, union_edges = union
    selected = set(selected_edges)
    complement = tuple(edge for edge in union_edges if edge not in selected)
    return (
        edge_rank(vertices, tuple(sorted(selected)))
        + edge_rank(vertices, complement)
        - edge_rank(vertices, union_edges)
    )


def base_p_digits(index, length, prime):
    digits = []
    for _ in range(length):
        digits.append(index % prime)
        index //= prime
    return tuple(digits)


def encode_digits(digits, prime):
    value = 0
    multiplier = 1
    for digit in digits:
        value += int(digit) * multiplier
        multiplier *= prime
    return value


def explicit_flat_state_entropy(union, selected_edges, prime=3):
    """Direct Schmidt audit of the uniform pure-gauge edge state."""
    vertices, edges = union
    vertex_index = {vertex: index for index, vertex in enumerate(vertices)}
    selected = set(selected_edges)
    a_indices = tuple(index for index, edge in enumerate(edges) if edge in selected)
    b_indices = tuple(index for index, edge in enumerate(edges) if edge not in selected)

    configurations = set()
    for index in range(prime ** len(vertices)):
        potential = base_p_digits(index, len(vertices), prime)
        configuration = tuple(
            (potential[vertex_index[right]] - potential[vertex_index[left]]) % prime
            for left, right in edges
        )
        configurations.add(configuration)

    matrix = np.zeros((prime ** len(a_indices), prime ** len(b_indices)), dtype=complex)
    amplitude = 1.0 / math.sqrt(len(configurations)) if configurations else 1.0
    for configuration in configurations:
        a = encode_digits(tuple(configuration[index] for index in a_indices), prime)
        b = encode_digits(tuple(configuration[index] for index in b_indices), prime)
        matrix[a, b] = amplitude

    singular = np.linalg.svd(matrix, compute_uv=False)
    probabilities = singular ** 2
    probabilities = probabilities[probabilities > TOLERANCE]
    entropy = float(-np.sum(probabilities * np.log(probabilities)))
    return {
        "edge_count": len(edges),
        "selected_edge_count": len(a_indices),
        "flat_configuration_count": len(configurations),
        "schmidt_rank": int(len(probabilities)),
        "entropy_nats": entropy,
        "nonzero_schmidt_probabilities": [float(value) for value in probabilities],
        "normalization_residual": abs(float(np.sum(probabilities)) - 1.0),
    }


def four_vertex_cover_census():
    subgraphs = tuple(all_subgraphs(4))
    joint_histogram = Counter()
    excess_histogram = Counter()
    seam_to_entanglement = defaultdict(set)
    entropy_to_seam = defaultdict(set)
    equality_cases = 0
    cases = 0

    for left, right in itertools.product(subgraphs, repeat=2):
        union = subgraph_union(left, right)
        seam = cover_audit(left, right)["seam_dimension"]
        raw_entanglement = flat_gauge_entropy_exponent(union, left[1])
        joint_histogram[(seam, raw_entanglement)] += 1
        excess_histogram[raw_entanglement - seam] += 1
        seam_to_entanglement[seam].add(raw_entanglement)
        entropy_to_seam[raw_entanglement].add(seam)
        equality_cases += int(seam == raw_entanglement)
        cases += 1

    return {
        "covers_checked": cases,
        "joint_seam_raw_edge_entanglement_histogram": {
            f"seam_{seam}__edge_entropy_{entropy}": count
            for (seam, entropy), count in sorted(joint_histogram.items())
        },
        "raw_edge_entanglement_values_by_seam": {
            str(seam): sorted(values) for seam, values in sorted(seam_to_entanglement.items())
        },
        "seam_values_by_raw_edge_entanglement": {
            str(entropy): sorted(values) for entropy, values in sorted(entropy_to_seam.items())
        },
        "cases_where_raw_edge_entanglement_equals_seam": equality_cases,
        "cases_where_they_differ": cases - equality_cases,
        "raw_minus_seam_excess_histogram": {
            str(excess): count for excess, count in sorted(excess_histogram.items())
        },
        "minimum_raw_minus_seam_excess": min(excess_histogram),
        "conclusion": "raw flat-gauge edge entanglement is not determined by the Mayer-Vietoris seam dimension; on this census the seam is a lower contribution and the excess is cut-local data",
    }


def named_cover_controls():
    c4_left = graph((0, 1, 2), ((0, 1), (1, 2)))
    c4_right = graph((0, 2, 3), ((0, 3), (2, 3)))
    c4_union = subgraph_union(c4_left, c4_right)
    c4_audit = cover_audit(c4_left, c4_right)
    c4_exponent = flat_gauge_entropy_exponent(c4_union, c4_left[1])
    c4_direct = explicit_flat_state_entropy(c4_union, c4_left[1])

    full_edges = tuple((endpoint, middle) for endpoint in (0, 5) for middle in (1, 2, 3, 4))
    first_edges = tuple((endpoint, middle) for endpoint in (0, 5) for middle in (1, 2, 3))
    second_edges = tuple((endpoint, middle) for endpoint in (0, 5) for middle in (2, 3, 4))
    k24_first = graph((0, 1, 2, 3, 5), first_edges)
    k24_second = graph((0, 2, 3, 4, 5), second_edges)
    k24_union = graph((0, 1, 2, 3, 4, 5), full_edges)
    k24_audit = cover_audit(k24_first, k24_second)
    k24_exponent = flat_gauge_entropy_exponent(k24_union, k24_first[1])
    k24_direct = explicit_flat_state_entropy(k24_union, k24_first[1])

    return {
        "C4_disconnected_overlap": {
            "seam_dimension": c4_audit["seam_dimension"],
            "CST_uniform_seam_entropy_nats": c4_audit["seam_dimension"] * math.log(MOD),
            "raw_flat_Z3_edge_entanglement_exponent": c4_exponent,
            "raw_flat_Z3_edge_entanglement_nats": c4_exponent * math.log(MOD),
            "direct_Schmidt_audit": c4_direct,
        },
        "K24_connected_overlap": {
            "seam_dimension": k24_audit["seam_dimension"],
            "CST_uniform_seam_entropy_nats": k24_audit["seam_dimension"] * math.log(MOD),
            "raw_flat_Z3_edge_entanglement_exponent": k24_exponent,
            "raw_flat_Z3_edge_entanglement_nats": k24_exponent * math.log(MOD),
            "direct_Schmidt_audit": k24_direct,
        },
    }


def categorical_entropy_units(quantum_double):
    z3 = quantum_double["analytic_TV_Drinfeld_center_data"]["D_Z3"]
    z3_squared = quantum_double["analytic_TV_Drinfeld_center_data"]["D_Z3_squared"]
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    doubled_fibonacci_total_quantum_dimension = 1.0 + phi ** 2
    seam_unit = math.log(MOD)

    prime_family = {}
    for prime in (2, 3, 5, 7):
        # D(Z_p) has p^2 abelian sectors of dimension one, hence total D=p.
        total_dimension = math.sqrt(prime ** 2)
        prime_family[str(prime)] = {
            "D_Zp_total_quantum_dimension": total_dimension,
            "topological_constant_gamma": math.log(total_dimension),
            "one_Fp_seam_unit": math.log(prime),
            "residual": abs(math.log(total_dimension) - math.log(prime)),
        }

    return {
        "pointed_D_Z3": {
            "simple_sectors": z3["simple_sector_count"],
            "total_quantum_dimension": z3["total_quantum_dimension"],
            "gamma_ln_total_quantum_dimension": math.log(z3["total_quantum_dimension"]),
            "one_CST_F3_seam_unit": seam_unit,
            "residual": abs(math.log(z3["total_quantum_dimension"]) - seam_unit),
            "physical_dictionary_status": "conditional: CST has a D(Z3)-shaped skeleton but no derived full center functor",
        },
        "full_D_Z3_squared_candidate": {
            "simple_sectors": z3_squared["simple_sector_count"],
            "total_quantum_dimension": z3_squared["total_quantum_dimension"],
            "gamma_ln_total_quantum_dimension": math.log(z3_squared["total_quantum_dimension"]),
            "one_CST_F3_seam_unit": seam_unit,
            "residual": abs(math.log(z3_squared["total_quantum_dimension"]) - seam_unit),
        },
        "doubled_Fibonacci_TV": {
            "input_category_D_squared": doubled_fibonacci_total_quantum_dimension,
            "center_total_quantum_dimension": doubled_fibonacci_total_quantum_dimension,
            "gamma_ln_total_quantum_dimension": math.log(doubled_fibonacci_total_quantum_dimension),
            "one_CST_F3_seam_unit": seam_unit,
            "residual": abs(math.log(doubled_fibonacci_total_quantum_dimension) - seam_unit),
            "note": "the Fibonacci TV arm is a positive TQFT control, not numerically the F3 pointed seam unit",
        },
        "prime_pointed_family": prime_family,
    }


def main():
    seam_gate = load("support_all_rank_joint_birth_seam_functor_gate.json")
    quantum_double = load("quantum_double_dictionary_gate.json")
    census = four_vertex_cover_census()
    controls = named_cover_controls()
    categorical = categorical_entropy_units(quantum_double)

    c4 = controls["C4_disconnected_overlap"]
    k24 = controls["K24_connected_overlap"]
    pointed = categorical["pointed_D_Z3"]
    full = categorical["full_D_Z3_squared_candidate"]
    fibonacci = categorical["doubled_Fibonacci_TV"]

    tests = {
        "upstream_seam_and_quantum_double_certificates_pass": (
            seam_gate["all_tests_pass"]
            and quantum_double["decision"]["quantum_double_shaped_kinematic_skeleton_is_certified"]
        ),
        "C4_one_seam_unit_matches_pointed_D_Z3_gamma": (
            c4["seam_dimension"] == 1
            and pointed["residual"] < TOLERANCE
            and abs(c4["CST_uniform_seam_entropy_nats"] - pointed["gamma_ln_total_quantum_dimension"]) < TOLERANCE
        ),
        "direct_C4_flat_state_has_one_uniform_Z3_Schmidt_unit": (
            c4["direct_Schmidt_audit"]["schmidt_rank"] == 3
            and c4["direct_Schmidt_audit"]["normalization_residual"] < TOLERANCE
            and abs(c4["direct_Schmidt_audit"]["entropy_nats"] - math.log(3)) < TOLERANCE
        ),
        "K24_falsifier_separates_zero_seam_from_nonzero_raw_edge_entanglement": (
            k24["seam_dimension"] == 0
            and k24["raw_flat_Z3_edge_entanglement_exponent"] == 1
            and k24["direct_Schmidt_audit"]["schmidt_rank"] == 3
            and abs(k24["direct_Schmidt_audit"]["entropy_nats"] - math.log(3)) < TOLERANCE
        ),
        "exhaustive_cover_census_rejects_raw_entanglement_equals_seam_identity": (
            census["covers_checked"] == 12769
            and census["cases_where_they_differ"] > 0
            and len(census["raw_edge_entanglement_values_by_seam"].get("0", [])) > 1
        ),
        "seam_is_a_lower_contribution_to_raw_edge_entanglement_on_the_exhaustive_census": (
            census["minimum_raw_minus_seam_excess"] == 0
            and set(census["raw_minus_seam_excess_histogram"]) == {"0", "1", "2", "3"}
        ),
        "only_the_group_matched_pointed_center_has_the_one_trit_entropy_unit": (
            pointed["residual"] < TOLERANCE
            and full["residual"] > 0.5
            and fibonacci["residual"] > 0.1
        ),
        "the_pointed_prime_family_matches_one_seam_unit_algebraically": all(
            row["residual"] < TOLERANCE
            for row in categorical["prime_pointed_family"].values()
        ),
    }

    decision = {
        "each_Mayer_Vietoris_F3_seam_trit_equals_one_candidate_D_Z3_topological_entropy_unit": True,
        "this_is_an_exact_group_matched_edge_mode_dictionary": True,
        "the_CST_seam_entropy_is_identical_to_raw_flat_gauge_edge_entanglement_on_all_covers": False,
        "the_K24_control_disproves_that_naive_identity": True,
        "on_the_exhaustive_four_vertex_census_raw_edge_entanglement_splits_as_seam_plus_a_nonnegative_cut_excess": True,
        "the_match_selects_D_Z3_over_every_other_fusion_category": False,
        "the_match_by_itself_derives_a_physical_D_Z3_center_functor": False,
        "the_match_by_itself_is_a_topological_entanglement_entropy_theorem": False,
        "a_two_dimensional_thickening_physical_ground_state_and_area_law_subtraction_are_still_required": True,
        "best_current_interpretation": "the Mayer-Vietoris seam counts pointed Z3 topological edge-mode units; it is the algebraic shadow of the candidate TQFT correction, not yet the physical TEE observable",
    }

    premortem = {
        "1_analytical_test_first": "CLEAN: all quantities reduce to exact ranks and categorical total quantum dimensions",
        "2_observable_well_defined": "CLEAN: CST conditional seam entropy, categorical gamma, and extended-edge entanglement are computed and named separately",
        "3_smuggled_assumptions": "CLEAN: the D(Z3) center dictionary and flat gauge state are explicit conditional comparison choices",
        "4_physical_vs_artifact": "CLEAN: graph ranks and Schmidt spectra are basis/order independent, with an exhaustive cover census",
        "5_effect_size": "CLEAN: matches and mismatches are integer multiples of ln(3), not numerical noise",
        "6_simplest_alternative": "CLEAN: the K24 and alternative-category controls expose the group-order coincidence explanation",
        "7_falsifiability": "CLEAN: K24 already falsifies the naive raw-entanglement identity; a future physical TV subtraction differing from s ln(3) falsifies the stronger junction",
    }

    payload = {
        "gate": "Mayer-Vietoris seam / TQFT entropy junction",
        "four_vertex_cover_census": census,
        "named_cover_controls": controls,
        "categorical_entropy_units": categorical,
        "tests": tests,
        "decision": decision,
        "premortem": premortem,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("=== Mayer-Vietoris / TQFT entropy junction gate ===")
    print("covers/equality/difference:", census["covers_checked"], census["cases_where_raw_edge_entanglement_equals_seam"], census["cases_where_they_differ"])
    print("C4 seam/raw/gamma:", c4["CST_uniform_seam_entropy_nats"], c4["raw_flat_Z3_edge_entanglement_nats"], pointed["gamma_ln_total_quantum_dimension"])
    print("K24 seam/raw:", k24["CST_uniform_seam_entropy_nats"], k24["raw_flat_Z3_edge_entanglement_nats"])
    print("D(Z3)/D(Z3^2)/Fib residuals:", pointed["residual"], full["residual"], fibonacci["residual"])
    print("decision:", decision)
    print("all tests pass:", payload["all_tests_pass"])
    print("saved", JSON_PATH)

    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
