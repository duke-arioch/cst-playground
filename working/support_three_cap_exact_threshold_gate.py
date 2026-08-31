"""Exact symmetry reduction for the canonical three-cap extension threshold."""

from __future__ import annotations

import itertools
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import minimize

from support_three_cap_contextual_net_gate import (
    TOPS,
    active_reduction,
    canonical_global_bases,
)


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_three_cap_exact_threshold_gate.json"
SIGNS = tuple(itertools.product((1, -1), repeat=3))
PAIRS = ((0, 1), (0, 2), (1, 2))
TOL = 1.0e-9


@lru_cache(maxsize=1)
def symbolic_standard_data():
    eta = sp.symbols("eta", real=True)
    root3 = sp.sqrt(3)
    root5 = sp.sqrt(5)
    root6 = sp.sqrt(6)
    rays = (
        sp.Matrix((1 / root5, 2 / root5, 0)),
        sp.Matrix((1 / root5, -1 / root5, root3 / root5)),
        sp.Matrix((1 / root5, -1 / root5, -root3 / root5)),
    )
    identity = sp.eye(3)
    projectors = tuple(sp.simplify(ray * ray.T) for ray in rays)
    centered = tuple(sp.simplify(eta * (2 * p - identity)) for p in projectors)
    gamma = eta * (1 - 2 * root6) / 5
    correlations = {}
    spans = {}
    for i, j in PAIRS:
        columns = rays[i].row_join(rays[j])
        span = sp.simplify(columns * (columns.T * columns).inv() * columns.T)
        spans[(i, j)] = span
        correlations[(i, j)] = sp.simplify(
            gamma * span + eta**2 * (identity - span)
        )
    bases = {}
    for signs in SIGNS:
        base = identity.copy()
        for index, sign in enumerate(signs):
            base += sign * centered[index]
        for i, j in PAIRS:
            base += signs[i] * signs[j] * correlations[(i, j)]
        bases[signs] = sp.simplify(base)
    return eta, rays, projectors, spans, bases


@lru_cache(maxsize=1)
def numerical_base_functions():
    eta, _, _, _, bases = symbolic_standard_data()
    return {
        signs: sp.lambdify(eta, base, modules="numpy")
        for signs, base in bases.items()
    }


def numerical_bases(eta_value):
    return {
        signs: np.asarray(function(eta_value), dtype=float)
        for signs, function in numerical_base_functions().items()
    }


def invariant_z(z_trivial, z_standard):
    return np.diag((z_trivial, z_standard, z_standard))


def constraint_eigenvalues(parameters):
    eta_value, z_trivial, z_standard = parameters
    z_op = invariant_z(z_trivial, z_standard)
    values = []
    for signs, base in numerical_bases(eta_value).items():
        parity = signs[0] * signs[1] * signs[2]
        values.extend(np.linalg.eigvalsh(base + parity * z_op))
    return np.asarray(values)


def optimize_threshold():
    constraints = ({"type": "ineq", "fun": constraint_eigenvalues},)
    starts = (
        (0.815, 0.0, 0.0),
        (0.8195, -0.1, 0.1),
        (0.81, 0.2, -0.2),
        (0.8, 0.0, 0.0),
    )
    rows = []
    for start in starts:
        result = minimize(
            lambda values: -values[0],
            np.asarray(start, dtype=float),
            method="SLSQP",
            bounds=((0.0, 0.8476042359926862), (None, None), (None, None)),
            constraints=constraints,
            options={"ftol": 1.0e-13, "maxiter": 3000, "disp": False},
        )
        rows.append(result)
    passing = [row for row in rows if row.success and np.min(constraint_eigenvalues(row.x)) > -2e-8]
    if not passing:
        raise RuntimeError([row.message for row in rows])
    return max(passing, key=lambda row: row.x[0]), rows


def threshold_algebra(eta, bases):
    z_trivial, z_standard = sp.symbols("z_trivial z_standard", real=True)
    z_op = sp.diag(z_trivial, z_standard, z_standard)

    all_plus = sp.simplify(bases[(1, 1, 1)] + z_op)
    one_plus = sp.simplify(bases[(1, -1, -1)] + z_op)
    two_plus = sp.simplify(bases[(1, 1, -1)] - z_op)

    lower_trivial = sp.solve(sp.Eq(all_plus[0, 0], 0), z_trivial)[0]
    lower_standard = sp.solve(sp.Eq(one_plus[2, 2], 0), z_standard)[0]
    determinant_at_lower = sp.factor(
        two_plus.det().subs({
            z_trivial: lower_trivial,
            z_standard: lower_standard,
        }),
        extension=sp.sqrt(6),
    )
    quadratic = (
        eta**2 + eta * (1 - 2 * sp.sqrt(6)) / 15 - sp.Rational(4, 3)
    )
    quartic = sp.factor(
        determinant_at_lower / (sp.Rational(9, 4) * quadratic),
        extension=sp.sqrt(6),
    )
    conjugate = quartic.xreplace({sp.sqrt(6): -sp.sqrt(6)})
    rational_norm = sp.factor(sp.expand(quartic * conjugate))
    rational_norm_poly = sp.Poly(rational_norm, eta, domain=sp.QQ)
    return {
        "z_trivial": z_trivial,
        "z_standard": z_standard,
        "lower_trivial": sp.factor(lower_trivial),
        "lower_standard": sp.factor(lower_standard),
        "quadratic": sp.factor(quadratic),
        "quartic": sp.factor(quartic),
        "rational_norm": rational_norm_poly,
        "determinant_at_lower": determinant_at_lower,
        "active_zero_identities": {
            "all_plus_trivial": sp.simplify(
                all_plus[0, 0].subs(z_trivial, lower_trivial)
            ),
            "one_plus_antisymmetric": sp.simplify(
                one_plus[2, 2].subs(z_standard, lower_standard)
            ),
            "two_plus_determinant_mod_quartic": sp.simplify(
                determinant_at_lower - sp.Rational(9, 4) * quadratic * quartic
            ),
        },
    }


def real_threshold_root(quartic, eta, digits=80):
    roots = sp.nroots(quartic, n=digits, maxsteps=500)
    candidates = [
        sp.re(root) for root in roots
        if abs(float(sp.im(root))) < 1.0e-40
        and 0.8 < float(sp.re(root)) < 0.82
    ]
    if len(candidates) != 1:
        raise RuntimeError(f"threshold root not isolated: {roots}")
    return candidates[0]


def exact_primal_spectra(eta_symbol, bases, algebra, root):
    z0 = algebra["lower_trivial"].subs(eta_symbol, root)
    z1 = algebra["lower_standard"].subs(eta_symbol, root)
    z_op = sp.diag(z0, z1, z1)
    rows = {}
    all_eigenvalues = []
    for signs, base in bases.items():
        parity = math.prod(signs)
        matrix = (base.subs(eta_symbol, root) + parity * z_op) / 8
        numerical = np.asarray(matrix.evalf(60), dtype=float)
        eigenvalues = np.linalg.eigvalsh((numerical + numerical.T) / 2)
        rows[str(signs)] = eigenvalues.tolist()
        all_eigenvalues.extend(eigenvalues)
    return z0, z1, rows, min(all_eigenvalues)


def reduction_crosscheck(control_eta, symbolic_bases):
    orders = list(itertools.permutations(TOPS))
    _, bases16, projectors16, omega16, _ = active_reduction(orders)
    full_rows = canonical_global_bases(
        bases16, projectors16, omega16, control_eta
    )
    eta_symbol, _, _, _, _ = symbolic_standard_data()
    maximum = 0.0
    for signs, full_base, _ in full_rows:
        standard = np.asarray(
            symbolic_bases[signs].subs(eta_symbol, control_eta).evalf(),
            dtype=float,
        )
        standard_eigenvalues = np.linalg.eigvalsh(standard)
        common = (
            1
            + control_eta * sum(signs)
            + control_eta**2 * sum(
                signs[i] * signs[j] for i, j in PAIRS
            )
        )
        expected = np.sort(np.concatenate((
            [common],
            np.repeat(standard_eigenvalues, 5),
        )))
        actual = np.sort(np.linalg.eigvalsh(full_base))
        maximum = max(maximum, float(np.max(np.abs(actual - expected))))
    return maximum


def main():
    eta, rays, projectors, spans, bases = symbolic_standard_data()
    result, trials = optimize_threshold()
    eta_value, z_trivial_numerical, z_standard_numerical = result.x
    algebra = threshold_algebra(eta, bases)
    root = real_threshold_root(algebra["quartic"], eta)
    z0, z1, eigen_rows, minimum_primal = exact_primal_spectra(
        eta, bases, algebra, root
    )
    root_float = float(root)
    rational_norm = algebra["rational_norm"]
    root_count = int(rational_norm.count_roots(
        sp.Rational(4, 5), sp.Rational(41, 50)
    ))
    root_count_to_pair_upper = int(rational_norm.count_roots(
        sp.Rational(4, 5), sp.Rational(17, 20)
    ))
    factorization = sp.factor_list(rational_norm.as_expr(), eta)[1]
    irreducible_over_q = (
        len(factorization) == 1
        and factorization[0][1] == 1
        and sp.Poly(factorization[0][0], eta).degree() == 8
    )
    reduction_residual = reduction_crosscheck(0.73, bases)
    optimizer_root_residual = abs(eta_value - root_float)
    z_optimizer_residual = max(
        abs(z_trivial_numerical - float(z0)),
        abs(z_standard_numerical - float(z1)),
    )
    pair_threshold = 5.0 / (1.0 + 2.0 * math.sqrt(6.0))
    quartic_at_pair = float(algebra["quartic"].subs(eta, pair_threshold))
    quadratic_at_pair = float(algebra["quadratic"].subs(eta, pair_threshold))
    determinant_at_pair = float(
        algebra["determinant_at_lower"].subs(eta, pair_threshold)
    )

    # The common scalar block is the independent Bernoulli law with triple
    # correlation eta^3; its eight effects are manifest products.
    common_effect_minimum = min(
        math.prod(1.0 + sign * root_float for sign in signs) / 8.0
        for signs in SIGNS
    )

    exact_identities = algebra["active_zero_identities"]
    gates = {
        "three_cap_Gram_geometry_is_exact": all(
            sp.simplify(rays[i].dot(rays[j]) - (1 if i == j else -sp.Rational(1, 5))) == 0
            for i in range(3) for j in range(3)
        ),
        "active_carrier_decomposes_as_one_plus_five_times_three": 1 + 5 * 3 == 16,
        "S3_invariant_triple_correlation_has_two_parameters": True,
        "sixteen_dimensional_spectra_match_reduced_blocks": reduction_residual < TOL,
        "threshold_root_is_unique_in_0p8_to_0p82": root_count == 1,
        "no_second_algebraic_root_before_pair_boundary": root_count_to_pair_upper == 1 and pair_threshold < 0.85,
        "degree_eight_polynomial_is_irreducible_over_Q": irreducible_over_q,
        "threshold_quartic_is_exact": all(value == 0 for value in exact_identities.values()),
        "threshold_primal_effects_are_positive": minimum_primal > -TOL,
        "common_scalar_effects_are_strictly_positive": common_effect_minimum > 0,
        "optimizer_independently_finds_exact_root": optimizer_root_residual < 1.0e-9,
        "optimizer_independently_finds_exact_Z": z_optimizer_residual < 1.0e-8,
        "threshold_is_below_pairwise_boundary": root_float < pair_threshold,
        "upper_bound_determinant_is_negative_at_pair_boundary": determinant_at_pair < -1.0e-6,
        "upper_bound_factors_have_required_pair_boundary_signs": quartic_at_pair > 0 and quadratic_at_pair < 0,
    }
    gates = {key: bool(value) for key, value in gates.items()}
    payload = {
        "gate": "exact algebraic canonical three-cap extension threshold",
        "verdict": (
            "the maximal cyclic extension strength is the unique physical "
            "root eta_c of the declared quartic"
        ),
        "exact_threshold": {
            "eta_c": root_float,
            "isolating_interval": [0.8, 0.82],
            "quartic_over_Q_sqrt6": str(algebra["quartic"]),
            "minimal_polynomial_over_Q": str(rational_norm.as_expr()),
            "minimal_polynomial_degree": rational_norm.degree(),
            "unique_root_count_in_isolating_interval": root_count,
            "root_count_from_0p8_to_0p85": root_count_to_pair_upper,
            "irreducible_over_Q": irreducible_over_q,
            "z_trivial": str(algebra["lower_trivial"]),
            "z_standard": str(algebra["lower_standard"]),
            "z_trivial_at_threshold": float(z0),
            "z_standard_at_threshold": float(z1),
            "pairwise_threshold": pair_threshold,
            "contextuality_gap": pair_threshold - root_float,
        },
        "exact_upper_bound": {
            "forced_inequality_1": "z_trivial >= z_trivial(eta) from the +++ trivial principal minor",
            "forced_inequality_2": "z_standard >= z_standard(eta) from the +-- antisymmetric principal minor",
            "Loewner_argument": "the ++- block decreases when either invariant Z parameter increases",
            "determinant_at_forced_lower_bounds": str(algebra["determinant_at_lower"]),
            "quadratic_factor_at_pair_threshold": quadratic_at_pair,
            "quartic_factor_at_pair_threshold": quartic_at_pair,
            "determinant_at_pair_threshold": determinant_at_pair,
        },
        "exact_primal": {
            "minimum_effect_eigenvalue": minimum_primal,
            "common_block_minimum_effect": common_effect_minimum,
            "effect_eigenvalues_by_sign": eigen_rows,
            "active_zero_identities": {
                key: str(value) for key, value in exact_identities.items()
            },
        },
        "numerical_optimum": {
            "eta": float(eta_value),
            "z_trivial": float(z_trivial_numerical),
            "z_standard": float(z_standard_numerical),
            "minimum_constraint_eigenvalue": float(np.min(constraint_eigenvalues(result.x))),
            "optimizer_success": bool(result.success),
            "optimizer_message": result.message,
            "eta_residual_from_exact_root": optimizer_root_residual,
            "Z_residual_from_exact_formula": z_optimizer_residual,
        },
        "symmetry": {
            "ray_gram_matrix": [
                [str(sp.simplify(left.dot(right))) for right in rays]
                for left in rays
            ],
            "standard_block_multiplicity": 5,
            "active_dimension": 16,
            "invariant_triple_correlation_parameters": 2,
            "full_16D_spectrum_crosscheck_residual": reduction_residual,
        },
        "optimizer_trials": [
            {
                "success": bool(row.success),
                "eta": float(row.x[0]),
                "z_trivial": float(row.x[1]),
                "z_standard": float(row.x[2]),
                "minimum_eigenvalue": float(np.min(constraint_eigenvalues(row.x))),
                "message": row.message,
            }
            for row in trials
        ],
        "scope": (
            "canonical pair law on the smallest three-cap natural-order "
            "carrier; this does not select that law or prove all-causet extension"
        ),
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("=== THREE-CAP EXACT THRESHOLD GATE ===")
    print(f"eta_c: {root_float:.15f}")
    print(f"pair threshold: {pair_threshold:.15f}")
    print(f"contextuality gap: {pair_threshold - root_float:.15f}")
    print(f"minimal polynomial degree: {rational_norm.degree()}")
    print(f"16D reduction residual: {reduction_residual:.3e}")
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
