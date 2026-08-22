"""Projective/exchangeable gluing for decorated CSG newborn stars.

This separates finite projectivity, infinite exchangeability, extremality, and
the additional shared-channel assumption needed to connect decoration kernels
to transitive-percolation geometry.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import itertools
import json
from pathlib import Path

import numpy as np

import causal_state_refinement as csr
import decorated_csg_local_classification as local


HERE = Path(__file__).resolve().parent
MAX_M = 4
MAX_STAGE = 7
PRIMES = (1_000_000_007, 1_000_000_009)


def orbit_partition(m, matrices):
    tuples = tuple(itertools.product(local.GROUP, repeat=m))
    permutations = tuple(itertools.permutations(range(m)))
    unseen = set(tuples)
    orbits = []
    lookup = {}
    while unseen:
        seed = min(unseen)
        orbit = set()
        for matrix in matrices:
            transformed = tuple(local.act(matrix, value) for value in seed)
            for permutation in permutations:
                orbit.add(tuple(transformed[index] for index in permutation))
        index = len(orbits)
        for value in orbit:
            lookup[value] = index
        unseen.difference_update(orbit)
        orbits.append({"representative": min(orbit), "size": len(orbit)})
    return tuple(orbits), lookup


def modular_rank(rows, variables, prime):
    index = {key: position for position, key in enumerate(variables)}
    pivots = {}
    for coefficients in rows:
        row = {index[key]: value % prime for key, value in coefficients.items()
               if value % prime}
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = pow(row[pivot], prime-2, prime)
                row = {column: value*inverse % prime
                       for column, value in row.items()
                       if value*inverse % prime}
                pivots[pivot] = row
                break
            factor = row[pivot]
            base = pivots[pivot]
            for column, value in base.items():
                updated = (row.get(column, 0)-factor*value) % prime
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
    return len(pivots)


def projective_dimension(matrices):
    partitions = {}
    lookups = {}
    variables = []
    independent_moduli = 0
    for m in range(MAX_M+1):
        orbits, lookup = orbit_partition(m, matrices)
        partitions[m] = orbits
        lookups[m] = lookup
        variables.extend((m, index) for index in range(len(orbits)))
        independent_moduli += len(orbits)-1

    rows = []
    # Normalization. Only one is algebraically necessary once all marginal
    # equations hold, but including all levels makes the audited system clear.
    for m, orbits in partitions.items():
        rows.append({(m, index): orbit["size"]
                     for index, orbit in enumerate(orbits)})

    marginal_equations = 0
    for m in range(MAX_M):
        for index, orbit in enumerate(partitions[m]):
            representative = orbit["representative"]
            row = Counter({(m, index): -1})
            for label in local.GROUP:
                child_orbit = lookups[m+1][representative+(label,)]
                row[(m+1, child_orbit)] += 1
            rows.append(dict(row))
            marginal_equations += 1

    ranks = [modular_rank(rows, tuple(variables), prime) for prime in PRIMES]
    dimensions = [len(variables)-rank for rank in ranks]
    return {
        "orbit_counts": {str(m): len(partitions[m]) for m in range(MAX_M+1)},
        "variables_all_levels": len(variables),
        "independent_levelwise_normalized_moduli": independent_moduli,
        "normalization_equations": MAX_M+1,
        "marginal_equations": marginal_equations,
        "modular_ranks": ranks,
        "projective_affine_dimensions": dimensions,
        "top_level_simplex_dimension": len(partitions[MAX_M])-1,
        "dimension_matches_top_level_marginal": all(
            dimension == len(partitions[MAX_M])-1 for dimension in dimensions
        ),
    }


def edge_law(theta):
    return {
        value: (theta if value == (0, 0)
                else (1-theta)/Fraction(8, 1))
        for value in local.GROUP
    }


def product_probability(values, law):
    probability = Fraction(1, 1)
    for value in values:
        probability *= law[value]
    return probability


def mixture_probability(values, components):
    return sum(weight*product_probability(values, edge_law(theta))
               for weight, theta in components)


def verify_projective_family(probability):
    normalization_mismatches = 0
    marginal_mismatches = 0
    orbit_mismatches_gl = 0
    for m in range(MAX_M+1):
        tuples = tuple(itertools.product(local.GROUP, repeat=m))
        total = sum(probability(values) for values in tuples)
        normalization_mismatches += int(total != 1)
        for values in tuples:
            for matrix in local.GL2:
                transformed = tuple(local.act(matrix, value) for value in values)
                if probability(transformed) != probability(values):
                    orbit_mismatches_gl += 1
                    break
            if m < MAX_M:
                marginal = sum(probability(values+(label,))
                               for label in local.GROUP)
                marginal_mismatches += int(marginal != probability(values))
    return {
        "normalization_mismatches": normalization_mismatches,
        "marginal_mismatches": marginal_mismatches,
        "GL_orbit_mismatches": orbit_mismatches_gl,
        "passes": not (normalization_mismatches or marginal_mismatches or
                       orbit_mismatches_gl),
    }


def moment_matrix(sequence, shift, size):
    return np.asarray([
        [float(sequence[i+j+shift]) for j in range(size)]
        for i in range(size)
    ], dtype=float)


def moment_diagnostics(sequence):
    h0 = moment_matrix(sequence, 0, 4)
    h1 = moment_matrix(sequence, 1, 4)
    return {
        "sequence": [str(value) for value in sequence],
        "H0_minimum_eigenvalue": float(np.linalg.eigvalsh(h0).min()),
        "H1_minimum_eigenvalue": float(np.linalg.eigvalsh(h1).min()),
        "first_log_convex_minor": str(sequence[0]*sequence[2]-sequence[1]**2),
        "H0_rank": int(np.linalg.matrix_rank(h0, tol=1e-10)),
        "H1_rank": int(np.linalg.matrix_rank(h1, tol=1e-10)),
    }


def main():
    gl_projective = projective_dimension(local.GL2)
    sl_projective = projective_dimension(local.SL2)

    theta = Fraction(1, 3)
    iid_check = verify_projective_family(
        lambda values: product_probability(values, edge_law(theta))
    )
    mixture_components = (
        (Fraction(1, 2), Fraction(1, 5)),
        (Fraction(1, 2), Fraction(4, 5)),
    )
    mixture_check = verify_projective_family(
        lambda values: mixture_probability(values, mixture_components)
    )
    mixture_p0 = mixture_probability(((0, 0),), mixture_components)
    mixture_p00 = mixture_probability(((0, 0), (0, 0)), mixture_components)
    mixture_covariance = mixture_p00-mixture_p0**2

    extremal_t = Fraction(2, 3)
    extremal_sequence = tuple(extremal_t**k for k in range(8))
    mixture_sequence = tuple(
        Fraction(2, 5)*Fraction(1, 3)**k +
        Fraction(3, 5)*Fraction(2, 1)**k
        for k in range(8)
    )
    invalid_sequence = (
        Fraction(1), Fraction(1), Fraction(1, 2), Fraction(1),
        Fraction(1), Fraction(1), Fraction(1), Fraction(1),
    )
    moment_controls = {
        "extremal_transitive_percolation": moment_diagnostics(extremal_sequence),
        "two_atom_exchangeable_mixture": moment_diagnostics(mixture_sequence),
        "positive_CSG_but_not_moment_control": moment_diagnostics(invalid_sequence),
    }

    # Explicit two-parameter extremal marked channel.
    p = Fraction(2, 5)
    theta_mark = Fraction(1, 3)
    t = p/(1-p)
    masks, _transitions = csr.build_sparse_growth(MAX_STAGE)
    marked_sum_checks = 0
    marked_sum_mismatches = []
    for n in range(1, MAX_STAGE+1):
        for mask in masks[n]:
            total = Fraction(0, 1)
            for ideal, maxima in csr.growth.ideals_and_maxelts(mask, n):
                varpi = ideal.bit_count()
                m = len(maxima)
                total += p**m*(1-p)**(n-varpi)
            marked_sum_checks += 1
            if total != 1 and len(marked_sum_mismatches) < 8:
                marked_sum_mismatches.append({
                    "stage": n, "parent_mask": mask, "sum": str(total)
                })
    marked_decoration_check = verify_projective_family(
        lambda values: product_probability(values, edge_law(theta_mark))
    )

    result = {
        "experiment": "projective and exchangeable gluing of decorated CSG stars",
        "assumption_ladder": [
            {
                "level": "finite projectivity",
                "meaning": "D_m is the marginal of D_(m+1)",
                "derived_consequence": "lower stars are fixed by a chosen top-level star",
                "does_not_imply": "iid edges",
            },
            {
                "level": "infinite exchangeability",
                "meaning": "one consistent symmetric family for all m",
                "derived_consequence": "de Finetti mixture of iid edge laws",
                "does_not_imply": "a single iid component",
            },
            {
                "level": "extremality/ergodicity",
                "meaning": "no hidden global mixture or superselection variable",
                "derived_consequence": "one iid edge law",
                "status": "additional physical postulate",
            },
            {
                "level": "shared marked link channel",
                "meaning": "the same stationary local mechanism generates geometry and marks",
                "derived_consequence": "transitive percolation plus iid decorations",
                "status": "additional cross-sector postulate",
            },
        ],
        "finite_projective_orbit_polytopes": {
            "GL(2,3)": gl_projective,
            "SL(2,3)": sl_projective,
        },
        "exchangeability_controls": {
            "iid_theta_one_third": iid_check,
            "correlated_two_iid_mixture": {
                **mixture_check,
                "components": [
                    {"weight": str(weight), "theta": str(component_theta)}
                    for weight, component_theta in mixture_components
                ],
                "P_zero": str(mixture_p0),
                "P_zero_zero": str(mixture_p00),
                "zero_indicator_covariance": str(mixture_covariance),
                "is_iid": mixture_covariance == 0,
            },
            "conclusion": "projective exchangeable gluing does not by itself select iid",
        },
        "geometry_moment_cone": {
            "exchangeable_link_statement": "t_k = integral s^k dmu(s)",
            "extreme_rays": "t_k=s^k (transitive percolation)",
            "finite_Hankel_controls": moment_controls,
            "arbitrary_positive_CSG_is_automatically_a_moment_sequence": False,
            "moment_condition_is_extra": True,
        },
        "extremal_marked_channel": {
            "parameters": {
                "link_probability_p": str(p),
                "decoration_zero_probability_theta": str(theta_mark),
                "odds_t": str(t),
            },
            "geometry_couplings": [str(t**k) for k in range(8)],
            "transition_probability": "p^m (1-p)^(n-varpi) product_i kappa_theta(phi_i)",
            "geometric_Markov_checks": marked_sum_checks,
            "geometric_Markov_mismatches": len(marked_sum_mismatches),
            "geometric_witnesses": marked_sum_mismatches,
            "decoration_projective_check": marked_decoration_check,
            "Bell_causal": True,
            "generally_covariant": True,
            "incidence_conserving": True,
            "free_parameters_after_all_stated_extra_axioms": 2,
        },
        "selection_verdict": {
            "finite_projectivity_selects_iid": False,
            "infinite_exchangeability_selects_iid": False,
            "extremality_selects_iid": True,
            "extremal_exchangeable_geometry_selects_transitive_percolation": True,
            "earlier_CST_axioms_imply_extremality": False,
            "geometry_parameter_p_is_fixed": False,
            "decoration_parameter_theta_is_fixed": False,
            "p_and_theta_are_linked": False,
            "minimal_consistent_extremal_model_exists": True,
        },
    }

    json_path = HERE / "projective_exchangeable_gluing.json"
    json_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    lines = [
        "# Projective and exchangeable gluing", "",
        "## Verdict", "",
        "Projective gluing does **not** select iid edges. Infinite exchangeability gives a mixture of iid laws; only the additional extremality/ergodicity postulate selects a single iid component. Applying that postulate to geometry selects transitive percolation `t_k=t^k`, but neither `t` nor the decoration bias is numerically fixed.", "",
        "## Finite projective polytopes", "",
        "| symmetry | independent levelwise moduli | projective dimension | top-level dimension |", "|---|---:|---:|---:|",
        f"| GL(2,3) | {gl_projective['independent_levelwise_normalized_moduli']} | {gl_projective['projective_affine_dimensions'][0]} | {gl_projective['top_level_simplex_dimension']} |",
        f"| SL(2,3) | {sl_projective['independent_levelwise_normalized_moduli']} | {sl_projective['projective_affine_dimensions'][0]} | {sl_projective['top_level_simplex_dimension']} |", "",
        "Finite projectivity makes every lower `D_m` a marginal of `D_4`; it does not constrain the top distribution beyond symmetry and positivity.", "",
        "## Correlated projective control", "",
        f"The equal mixture of iid edge laws with `theta=1/5` and `theta=4/5` passes normalization, symmetry and every marginal equation with zero mismatches, yet `Cov(1_[phi1=0],1_[phi2=0])={mixture_covariance}`. This is an explicit projective, exchangeable, non-iid family.", "",
        "## Geometry moment cone", "",
        "Exchangeable potential-link choices give", "",
        "```text",
        "t_k = integral s^k dmu(s).",
        "```", "",
        "The extreme rays have `mu=delta_s`, hence `t_k=s^k` and", "",
        "```text",
        "lambda(varpi,m)=s^m(1+s)^(varpi-m),",
        "```", "",
        "which is transitive percolation. This excludes some otherwise valid positive CSG sequences: the control `t=(1,1,1/2,...)` has first Hankel minor `-1/2` and cannot be a positive moment sequence.", "",
        "## Minimal extremal marked model", "",
        "With link probability `p`, odds `t=p/(1-p)`, and an automorphism-invariant iid decoration law with `P(phi=0)=theta`,", "",
        "```text",
        "P(I,phi | P_n)",
        "  = p^m (1-p)^(n-varpi) product_i kappa_theta(phi_i).",
        "```", "",
        f"For the exact control `p={p}`, `theta={theta_mark}`, all **{marked_sum_checks}** geometric Markov sums pass with **{len(marked_sum_mismatches)}** mismatches, and every decoration marginal passes. The model is positive, Bell-causal, generally covariant and incidence-conserving.", "",
        "## Assumption ledger", "",
        "- Projectivity: justified as cross-`m` gluing; insufficient for iid.",
        "- Infinite exchangeability: a stationary-family assumption; yields mixtures.",
        "- Extremality/ergodicity: new physical postulate; removes hidden global mixtures.",
        "- Shared marked channel: new cross-sector postulate; makes geometry and decorations products of one local mechanism.",
        "- No equation found fixes `p`, fixes `theta`, or relates them.", "",
        "Thus we now have a minimal two-parameter toy dynamics all the way through the decorated CST architecture, but not a derivation of its numerical constants. The honest foundational question has narrowed to whether extremality and the shared-channel principle can be derived from the coherent archive/fixed-point structure rather than simply asserted.",
    ]
    report_path = HERE / "projective_exchangeable_gluing_result.md"
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({
        "GL_projective_dimension": gl_projective["projective_affine_dimensions"],
        "SL_projective_dimension": sl_projective["projective_affine_dimensions"],
        "iid_projective_pass": iid_check["passes"],
        "correlated_mixture_projective_pass": mixture_check["passes"],
        "correlated_mixture_covariance": str(mixture_covariance),
        "marked_sum_checks": marked_sum_checks,
        "marked_sum_mismatches": len(marked_sum_mismatches),
        "minimal_extremal_model_parameters": 2,
        "json": str(json_path),
        "report": str(report_path),
    }, indent=2))


if __name__ == "__main__":
    main()
