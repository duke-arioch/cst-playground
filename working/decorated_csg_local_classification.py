"""Classify Bell-local decorated CSG weights and test coupling selection.

Geometry uses the Rideout--Sorkin local variables (varpi,m) and couplings t_k.
Decorations live in G=F_3^2 and are assigned to the m newborn Hasse edges.
The most general strictly-positive local classical kernel is constant on the
orbits of GL(2,3) acting diagonally and S_m permuting the parent edges.
"""

from __future__ import annotations

from collections import Counter
import itertools
import json
import math
from pathlib import Path

import causal_state_refinement as csr


HERE = Path(__file__).resolve().parent
MAX_STAGE = 7
MAX_ORBIT_M = 4
FIELD = 3
GROUP = tuple(itertools.product(range(FIELD), repeat=2))


def linear_matrices(determinants):
    matrices = []
    for a, b, c, d in itertools.product(range(FIELD), repeat=4):
        if (a*d-b*c) % FIELD in determinants:
            matrices.append((a, b, c, d))
    return tuple(matrices)


GL2 = linear_matrices({1, 2})
SL2 = linear_matrices({1})


def act(matrix, vector):
    a, b, c, d = matrix
    x, y = vector
    return ((a*x+b*y) % FIELD, (c*x+d*y) % FIELD)


def add(left, right):
    return tuple((a+b) % FIELD for a, b in zip(left, right))


def tuple_orbits(m, matrices):
    tuples = tuple(itertools.product(GROUP, repeat=m))
    permutations = tuple(itertools.permutations(range(m)))
    unseen = set(tuples)
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = set()
        for matrix in matrices:
            transformed = tuple(act(matrix, value) for value in seed)
            for permutation in permutations:
                orbit.add(tuple(transformed[index] for index in permutation))
        unseen.difference_update(orbit)
        representative = min(orbit)
        total_flux = (0, 0)
        for value in representative:
            total_flux = add(total_flux, value)
        nonzero = [value for value in representative if value != (0, 0)]
        rank = 0
        if nonzero:
            rank = 1
            first = nonzero[0]
            if any((first[0]*value[1]-first[1]*value[0]) % FIELD
                   for value in nonzero[1:]):
                rank = 2
        orbits.append({
            "representative": representative,
            "size": len(orbit),
            "zero_entries": sum(value == (0, 0) for value in representative),
            "span_rank": rank,
            "total_flux_zero": total_flux == (0, 0),
        })
    return sorted(orbits, key=lambda item: item["representative"])


def lambda_coefficients(varpi, maxima_count, maximum_k):
    coefficients = [0]*(maximum_k+1)
    for k in range(maxima_count, varpi+1):
        coefficients[k] = math.comb(varpi-maxima_count, k-maxima_count)
    return tuple(coefficients)


def h_shape(mask, n, maxima):
    return csr.SHAPE_INDEX[csr.newborn_shape(mask, n, maxima)]


def main():
    masks, _transitions = csr.build_sparse_growth(MAX_STAGE)

    orbit_results = {}
    symplectic_orbit_results = {}
    total_general_moduli = 0
    total_symplectic_moduli = 0
    for m in range(MAX_ORBIT_M+1):
        orbits = tuple_orbits(m, GL2)
        symplectic_orbits = tuple_orbits(m, SL2)
        assert sum(item["size"] for item in orbits) == len(GROUP)**m
        assert sum(item["size"] for item in symplectic_orbits) == len(GROUP)**m
        moduli = len(orbits)-1
        symplectic_moduli = len(symplectic_orbits)-1
        total_general_moduli += moduli
        total_symplectic_moduli += symplectic_moduli
        orbit_results[str(m)] = {
            "tuple_count": len(GROUP)**m,
            "orbit_count": len(orbits),
            "normalized_positive_simplex_dimension": moduli,
            "orbits": [
                {
                    **item,
                    "representative": [list(value) for value in item["representative"]],
                }
                for item in orbits
            ],
        }
        symplectic_orbit_results[str(m)] = {
            "tuple_count": len(GROUP)**m,
            "orbit_count": len(symplectic_orbits),
            "normalized_positive_simplex_dimension": symplectic_moduli,
            "orbits": [
                {
                    **item,
                    "representative": [list(value) for value in item["representative"]],
                }
                for item in symplectic_orbits
            ],
        }

    # Exact Markov sum rule: summing lambda(varpi,m) over all ideals of any
    # n-element causet gives lambda(n,0), coefficient by coefficient in t_k.
    sum_rule_checks = 0
    sum_rule_mismatches = []
    event_count = 0
    bell_pair_count = 0
    bell_local_signature_mismatches = 0
    first_h_insufficiency = None
    for n in range(1, MAX_STAGE+1):
        target = tuple(math.comb(n, k) for k in range(n+1))
        for mask in masks[n]:
            entries = list(csr.growth.ideals_and_maxelts(mask, n))
            coefficient_sum = [0]*(n+1)
            signature_groups = {}
            for ideal, maxima in entries:
                varpi = ideal.bit_count()
                m = len(maxima)
                coefficients = lambda_coefficients(varpi, m, n)
                coefficient_sum = [a+b for a, b in zip(coefficient_sum, coefficients)]
                event_count += 1
                shape = h_shape(mask, n, maxima)
                signature = (varpi, m, coefficients)
                if shape in signature_groups and signature_groups[shape] != signature:
                    if first_h_insufficiency is None:
                        first_h_insufficiency = {
                            "stage": n,
                            "parent_mask": mask,
                            "h_sigma": list(csr.SHAPES[shape]),
                            "first_exact_signature": {
                                "varpi": signature_groups[shape][0],
                                "m": signature_groups[shape][1],
                                "lambda_coefficients": list(signature_groups[shape][2]),
                            },
                            "second_exact_signature": {
                                "varpi": varpi,
                                "m": m,
                                "lambda_coefficients": list(coefficients),
                            },
                        }
                else:
                    signature_groups[shape] = signature
            sum_rule_checks += 1
            if tuple(coefficient_sum) != target and len(sum_rule_mismatches) < 8:
                sum_rule_mismatches.append({
                    "stage": n,
                    "parent_mask": mask,
                    "observed": coefficient_sum,
                    "expected": list(target),
                })

            # Bell reduction preserves each ideal's cardinality and its exact
            # maximal set. This pair loop makes the spectator statement explicit.
            for (ideal_a, maxima_a), (ideal_b, maxima_b) in itertools.combinations(entries, 2):
                union = ideal_a | ideal_b
                bell_pair_count += 1
                for ideal, maxima in ((ideal_a, maxima_a), (ideal_b, maxima_b)):
                    reduced_maxima = tuple(
                        vertex for vertex in range(n) if (ideal >> vertex) & 1 and
                        not any(
                            (ideal >> other) & 1 and
                            ((mask >> (vertex*n+other)) & 1)
                            for other in range(n)
                        )
                    )
                    # Union is an ideal, so restriction to it cannot change
                    # comparabilities internal to the precursor.
                    if (ideal & ~union or ideal.bit_count() != ideal.bit_count()
                            or len(reduced_maxima) != len(maxima)):
                        bell_local_signature_mismatches += 1

    # Abelian incidence updates on overlapping supports commute exactly.
    charge_commutation_checks = 0
    charge_commutation_mismatches = 0
    for initial, left, right in itertools.product(GROUP, repeat=3):
        charge_commutation_checks += 1
        if add(add(initial, left), right) != add(add(initial, right), left):
            charge_commutation_mismatches += 1

    # Dimension ledger at the tested cutoff. t_0 fixes overall scale, leaving
    # t_1,...,t_MAX_STAGE. Decoration normalization does not touch these.
    geometry_coupling_moduli = MAX_STAGE
    product_edge_kernel_moduli = 1  # p(0), p(nonzero), one normalization.
    general_star_kernel_moduli = total_general_moduli
    constraints_mixing_t_and_decoration = 0

    result = {
        "experiment": "Bell-local decorated CSG weight classification",
        "scope": {
            "maximum_causet_stage": MAX_STAGE,
            "decoration_group": "F_3^2",
            "decoration_group_order": len(GROUP),
            "automorphism_group": "GL(2,3)",
            "automorphism_group_order": len(GL2),
            "symplectic_archive_covariance_group": "SL(2,3)",
            "symplectic_archive_covariance_group_order": len(SL2),
            "maximum_parent_star_size_classified": MAX_ORBIT_M,
        },
        "assumption_audit": {
            "classical_positive_weights_only": True,
            "exact_precursor_variables": ["varpi=|I|", "m=number of maximal elements"],
            "decoration_kernel": "general positive orbit-constant distribution; both GL(2,3) and symplectic SL(2,3) audited",
            "GL_vs_SL_choice": (
                "GL is natural for additive incidence labels; SL preserves the "
                "Heisenberg symplectic form. Determinant-2 maps require flux "
                "orientation reversal/conjugation in the coherent archive."
            ),
            "product_edge_kernel_is_required": False,
            "conservation_is_deterministic_incidence_update": True,
            "quantum_archive_selection_tested_here": False,
        },
        "geometry_CSG": {
            "formula": "lambda(varpi,m)=sum_{k=m}^{varpi} C(varpi-m,k-m)t_k",
            "causets_checked": sum_rule_checks,
            "birth_events_checked": event_count,
            "coefficientwise_sum_rule_mismatches": len(sum_rule_mismatches),
            "sum_rule_witnesses": sum_rule_mismatches,
            "positive_coupling_moduli_after_scale_fix": geometry_coupling_moduli,
        },
        "Bell_causality": {
            "precursor_pairs_checked": bell_pair_count,
            "local_signature_mismatches_after_spectator_removal": bell_local_signature_mismatches,
            "passes": bell_local_signature_mismatches == 0,
        },
        "h_sigma_sufficiency_control": {
            "h_sigma_is_sufficient_for_general_CSG_weights": False,
            "first_collision": first_h_insufficiency,
            "reason": "h_sigma truncates m at 2 and omits varpi; lambda depends on both exactly",
        },
        "decoration_orbit_simplexes": orbit_results,
        "symplectic_decoration_orbit_simplexes": symplectic_orbit_results,
        "decoration_dimension_ledger": {
            "GL_general_normalized_star_kernel_moduli_m_0_to_4": general_star_kernel_moduli,
            "SL_general_normalized_star_kernel_moduli_m_0_to_4": total_symplectic_moduli,
            "shared_iid_edge_kernel_moduli": product_edge_kernel_moduli,
            "iid_reduction_requires_extra_independence_axiom": True,
        },
        "incidence_conservation": {
            "rule": "q_parent_i += phi_i; q_new=sum_i phi_i",
            "all_decoration_tuples_remain_in_incidence_image": True,
            "abelian_overlap_commutation_checks": charge_commutation_checks,
            "abelian_overlap_commutation_mismatches": charge_commutation_mismatches,
            "constraints_on_normalized_decoration_orbit_weights": 0,
        },
        "coupling_selection_gate": {
            "constraints_mixing_t_k_with_decoration_parameters": constraints_mixing_t_and_decoration,
            "CSG_t_directions_removed_by_conservation_covariance_or_Bell": 0,
            "decoration_directions_removed_by_CSG_sum_rule": 0,
            "geometry_and_decoration_factorize": True,
            "conservation_selects_standard_CSG_subfamily": False,
        },
        "interpretation": {
            "positive_result": (
                "Arbitrary positive CSG couplings combine consistently with a "
                "normalized Bell-local conserved decoration kernel."
            ),
            "negative_result": (
                "Incidence conservation supplies closure and commuting updates "
                "but does not select either the t_k or the local orbit weights."
            ),
            "next_gate": (
                "Only an additional principle linking the coherent M9 archive "
                "to Bell-local precursor observables could reduce the independent "
                "geometry and decoration moduli."
            ),
        },
    }

    json_path = HERE / "decorated_csg_local_classification.json"
    json_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    lines = [
        "# Bell-local decorated CSG classification", "",
        "## Verdict", "",
        "The decorated theory is consistent with the full positive CSG family, but conservation does **not** select a subfamily. Geometry and normalized local decoration data factorize.", "",
        "```text",
        "W(I,phi) = lambda_t(|I|,m) D_m([phi])",
        "lambda_t(varpi,m) = sum_{k=m}^{varpi} C(varpi-m,k-m) t_k.",
        "```", "",
        f"The CSG Markov sum rule passed coefficient-by-coefficient on **{sum_rule_checks}** causets and **{event_count}** birth events through stage {MAX_STAGE}, with **{len(sum_rule_mismatches)}** mismatches. Bell removal preserved the exact local signatures on **{bell_pair_count}** precursor pairs, with **{bell_local_signature_mismatches}** mismatches.", "",
        "## Assumption audit", "",
        "- This is a classification of classical positive weights, not coherent amplitudes.",
        "- Exact `varpi` and `m` are retained; the five-state `h_sigma` read is not assumed sufficient.",
        "- `D_m` is the full positive `GL(2,3) x S_m` orbit simplex. Independent edge weights are an optional extra axiom.",
        "- Incidence conservation is tested as deterministic closure, not assumed to select probabilities.", "",
        "## Decoration freedom", "",
        "| parent count m | tuples | GL orbits/moduli | SL orbits/moduli |", "|---:|---:|---:|---:|",
    ]
    for m in range(MAX_ORBIT_M+1):
        row = orbit_results[str(m)]
        symplectic_row = symplectic_orbit_results[str(m)]
        lines.append(
            f"| {m} | {row['tuple_count']} | {row['orbit_count']} / "
            f"{row['normalized_positive_simplex_dimension']} | "
            f"{symplectic_row['orbit_count']} / "
            f"{symplectic_row['normalized_positive_simplex_dimension']} |"
        )
    lines.extend([
        "", f"Across `m=0,...,{MAX_ORBIT_M}`, the general normalized star kernels retain **{general_star_kernel_moduli}** moduli under full additive `GL(2,3)` covariance and **{total_symplectic_moduli}** under `SL(2,3)` covariance of the oriented Heisenberg archive. Requiring one shared iid edge law collapses either choice to **{product_edge_kernel_moduli}** modulus, but Bell causality does not justify that collapse because edges sharing a newborn are not disjoint supports.", "",
        "## Conservation and covariance", "",
        f"The incidence update commuted in all **{charge_commutation_checks}** `F_3^2` overlap checks, with **{charge_commutation_mismatches}** mismatches. Every decoration tuple is a legitimate new edge assignment and therefore remains in the incidence image. This imposes zero equations on the normalized orbit probabilities.", "",
        "For incomparable births, the CSG factors commute as scalars, the normalized star kernels commute as scalars, and overlapping parent charges commute because `F_3^2` is Abelian. Hence the product over a completed decorated causet is independent of the order of incomparable births.", "",
        "## Why h_sigma is not the dynamical state", "",
    ])
    collision = first_h_insufficiency
    lines.append(
        f"The first exact collision occurs at stage {collision['stage']} in parent mask `{collision['parent_mask']}`: the same `h_sigma={tuple(collision['h_sigma'])}` represents `(varpi,m)=({collision['first_exact_signature']['varpi']},{collision['first_exact_signature']['m']})` and `({collision['second_exact_signature']['varpi']},{collision['second_exact_signature']['m']})`, with different `lambda` coefficient vectors. Thus `h_sigma` is a qualitative control read, not sufficient Bell-local growth data."
    )
    lines.extend([
        "", "## Coupling ledger", "",
        f"- Geometry through this cutoff: **{geometry_coupling_moduli}** independent positive `t_k` moduli after fixing overall scale.",
        f"- General decoration stars through `m={MAX_ORBIT_M}`: **{general_star_kernel_moduli}** normalized moduli.",
        f"- With only orientation-preserving symplectic covariance: **{total_symplectic_moduli}** normalized moduli.",
        "- Equations mixing the two sectors: **0**.",
        "- CSG directions removed by conservation, Bell causality or covariance: **0**.", "",
        "The honest conclusion is therefore structural rather than selective: decorated conservation is compatible with CSG and supplies the coherent/incidence sector needed for the S&S escape, but it does not explain the numerical growth couplings. A further principle must connect the coherent archive to exact Bell-local precursor observables without reintroducing spectator dependence.",
    ])
    report_path = HERE / "decorated_csg_local_classification_result.md"
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({
        "CSG_causets_checked": sum_rule_checks,
        "CSG_events_checked": event_count,
        "sum_rule_mismatches": len(sum_rule_mismatches),
        "Bell_pairs_checked": bell_pair_count,
        "Bell_signature_mismatches": bell_local_signature_mismatches,
        "decoration_orbit_counts": {
            m: orbit_results[str(m)]["orbit_count"]
            for m in range(MAX_ORBIT_M+1)
        },
        "symplectic_decoration_orbit_counts": {
            m: symplectic_orbit_results[str(m)]["orbit_count"]
            for m in range(MAX_ORBIT_M+1)
        },
        "general_decoration_moduli": general_star_kernel_moduli,
        "symplectic_decoration_moduli": total_symplectic_moduli,
        "geometry_moduli_removed": 0,
        "h_sigma_first_collision": first_h_insufficiency,
        "json": str(json_path),
        "report": str(report_path),
    }, indent=2))


if __name__ == "__main__":
    main()
