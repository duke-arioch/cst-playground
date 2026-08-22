"""Exact uniform-thinning closure equations for finite positive CSG.

The first nontrivial gate grows a four-element naturally labelled CSG causet,
deletes one uniformly random vertex, takes the induced order, and asks whether
the resulting three-element law is itself a CSG law with couplings (1,x,y).
"""

from __future__ import annotations

import importlib.util
import json
import itertools
import math
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent


def load_finite():
    spec = importlib.util.spec_from_file_location(
        "finite_region", HERE / "finite_csg_interval_region.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def symbolic_distribution(maximum, states, events, couplings):
    probabilities = {1: [sp.Integer(1)]}
    for n in range(1, maximum):
        denominator = sum(
            sp.binomial(n, k) * couplings[k] for k in range(n + 1)
        )
        child = []
        event = events[n]
        for parent, varpi, maxima in zip(
            event["parent"], event["varpi"], event["maxima"]
        ):
            varpi = int(varpi)
            maxima = int(maxima)
            weight = sum(
                sp.binomial(varpi - maxima, k - maxima) * couplings[k]
                for k in range(maxima, varpi + 1)
            )
            child.append(sp.cancel(probabilities[n][int(parent)] * weight / denominator))
        probabilities[n + 1] = child
    return probabilities


def delete_vertex(ancestors, deleted):
    retained = [old for old in range(len(ancestors)) if old != deleted]
    new_index = {old: new for new, old in enumerate(retained)}
    result = []
    for old_child in retained:
        mask = 0
        for old_parent in retained:
            if old_parent < old_child and ancestors[old_child] & (1 << old_parent):
                mask |= 1 << new_index[old_parent]
        result.append(mask)
    return tuple(result)


def thinned_distribution(parent_states, parent_probabilities, child_states):
    index = {state: position for position, state in enumerate(child_states)}
    output = [sp.Integer(0)] * len(child_states)
    parent_size = len(parent_states[0])
    for state, probability in zip(parent_states, parent_probabilities):
        for deleted in range(parent_size):
            child = delete_vertex(state, deleted)
            output[index[child]] += probability / parent_size
    return [sp.cancel(value) for value in output]


def relation_link_counts(ancestors):
    relations = sum(mask.bit_count() for mask in ancestors)
    links = 0
    for child, past in enumerate(ancestors):
        for parent in range(child):
            if not (past & (1 << parent)):
                continue
            if not any(
                past & (1 << middle)
                and ancestors[middle] & (1 << parent)
                for middle in range(parent + 1, child)
            ):
                links += 1
    return relations, links


def canonical_code(ancestors):
    n = len(ancestors)
    relation = [[False] * n for _ in range(n)]
    for child, past in enumerate(ancestors):
        for parent in range(child):
            relation[parent][child] = bool(past & (1 << parent))
    codes = []
    for permutation in itertools.permutations(range(n)):
        code = 0
        bit = 0
        for left in range(n):
            for right in range(n):
                if left != right:
                    code |= int(relation[permutation[left]][permutation[right]]) << bit
                    bit += 1
        codes.append(code)
    return min(codes)


def extremal_counts(ancestors):
    n = len(ancestors)
    minima = sum(ancestors[element] == 0 for element in range(n))
    maxima = 0
    for element in range(n):
        if not any(
            ancestors[other] & (1 << element) for other in range(element + 1, n)
        ):
            maxima += 1
    return minima, maxima


def normalized_factor(expression):
    numerator = sp.factor(sp.together(expression).as_numer_denom()[0])
    _content, primitive = sp.Poly(numerator).primitive()
    if primitive.LC() < 0:
        primitive = -primitive
    return sp.factor(primitive.as_expr())


def main():
    finite = load_finite()
    states4, _relations4, _links4, events4 = finite.build_natural_growth(4)
    states3, _relations3, _links3, events3 = finite.build_natural_growth(3)

    a, b, c = sp.symbols("a b c", nonnegative=True)
    x, y = sp.symbols("x y", nonnegative=True)
    source_probabilities = symbolic_distribution(
        4, states4, events4, (sp.Integer(1), a, b, c)
    )[4]
    print("source distribution built", flush=True)
    thinned = thinned_distribution(
        states4[4], source_probabilities, states4[3]
    )
    print("thinned distribution built", flush=True)
    target = symbolic_distribution(
        3, states3, events3, (sp.Integer(1), x, y)
    )[3]

    if sp.simplify(sum(source_probabilities) - 1) != 0:
        raise AssertionError("source CSG probabilities do not normalize")
    if sp.simplify(sum(thinned) - 1) != 0:
        raise AssertionError("thinned probabilities do not normalize")
    if sp.simplify(sum(target) - 1) != 0:
        raise AssertionError("target CSG probabilities do not normalize")

    # Reconstruct the only possible target x,y from the thinned diagonal
    # probabilities, then substitute them into all residuals.  This eliminates
    # target parameters without a nonlinear solve.
    grouped_observed = {}
    grouped_target = {}
    for state, observed, expected in zip(states4[3], thinned, target):
        key = relation_link_counts(state)
        grouped_observed[key] = grouped_observed.get(key, 0) + observed
        grouped_target[key] = grouped_target.get(key, 0) + expected
    grouped_observed = {
        key: sp.cancel(value) for key, value in grouped_observed.items()
    }
    grouped_target = {
        key: sp.cancel(value) for key, value in grouped_target.items()
    }
    print("observable orbits grouped", flush=True)
    q0 = grouped_observed[(0, 0)]
    q1 = grouped_observed[(1, 1)]
    q2 = grouped_observed[(2, 2)]
    reconstructed_x = sp.cancel(q1 / (3 * q0))
    target_diagonal_ratio = sp.cancel(
        grouped_target[(2, 2)] / grouped_target[(0, 0)]
    )
    reconstructed_y = sp.cancel(sp.solve(
        sp.Eq(target_diagonal_ratio, q2 / q0), y
    )[0].subs(x, reconstructed_x))

    unlabeled_observed = {}
    unlabeled_target = {}
    for state, observed, expected in zip(states4[3], thinned, target):
        code = canonical_code(state)
        unlabeled_observed[code] = unlabeled_observed.get(code, 0) + observed
        unlabeled_target[code] = unlabeled_target.get(code, 0) + expected
    unlabeled_observed = {
        code: sp.cancel(value) for code, value in unlabeled_observed.items()
    }
    unlabeled_target = {
        code: sp.cancel(value) for code, value in unlabeled_target.items()
    }
    eliminated = []
    for key in sorted(unlabeled_observed):
        observed = unlabeled_observed[key]
        expected = unlabeled_target[key]
        residual = expected.subs({x: reconstructed_x, y: reconstructed_y}) - observed
        eliminated.append({
            "canonical_code": key,
            "factor": str(normalized_factor(residual)),
        })
    eliminated_unique = sorted({row["factor"] for row in eliminated})

    # General covariance alone requires equal path probabilities for all
    # naturally labelled representatives of one unlabeled causet.
    covariance_groups = {}
    for state, observed, expected in zip(states4[3], thinned, target):
        code = canonical_code(state)
        covariance_groups.setdefault(code, []).append((state, observed, expected))
    covariance_rows = []
    for code, members in sorted(covariance_groups.items()):
        reference_state, reference_observed, reference_expected = members[0]
        for state, observed, expected in members[1:]:
            if sp.simplify(expected - reference_expected) != 0:
                raise AssertionError("target CSG violates general covariance")
            covariance_rows.append({
                "canonical_code": code,
                "reference_state": list(reference_state),
                "state": list(state),
                "residual_factor": str(normalized_factor(observed - reference_observed)),
            })
    covariance_factors = sorted({row["residual_factor"] for row in covariance_rows})

    representatives = {
        code: members[0][0] for code, members in covariance_groups.items()
    }
    antichain_code = next(
        code for code, state in representatives.items()
        if relation_link_counts(state) == (0, 0)
    )
    one_relation_code = next(
        code for code, state in representatives.items()
        if relation_link_counts(state) == (1, 1)
    )
    lambda_code = next(
        code for code, state in representatives.items()
        if relation_link_counts(state) == (2, 2)
        and extremal_counts(state) == (1, 2)
    )
    q_antichain = unlabeled_observed[antichain_code]
    q_one = unlabeled_observed[one_relation_code]
    q_lambda = unlabeled_observed[lambda_code]
    # Every three-element CSG law obeys Q1/Q0=3x and Q_Lambda/Q0=x^2.
    invariant = sp.cancel(9 * q_lambda * q_antichain - q_one**2)
    invariant_factor = normalized_factor(invariant)

    boundary_substitution = {a: 0, b: 0}
    boundary_x = sp.factor(reconstructed_x.subs(boundary_substitution))
    boundary_y = sp.factor(reconstructed_y.subs(boundary_substitution))
    boundary_residuals = [
        sp.simplify(
            (unlabeled_target[key].subs({x: reconstructed_x, y: reconstructed_y})
             - unlabeled_observed[key]).subs(boundary_substitution)
        )
        for key in unlabeled_observed
    ]
    fixed_point_rows = []
    for key in sorted(unlabeled_observed):
        residual = unlabeled_observed[key] - unlabeled_target[key].subs({x: a, y: b})
        fixed_point_rows.append({
            "canonical_code": key,
            "residual_factor": str(normalized_factor(residual)),
        })
    fixed_point_factors = sorted({row["residual_factor"] for row in fixed_point_rows})
    fixed_core = []
    common_positive_factor = (a + 1) * (2 * a + b + 1)
    for factor in fixed_point_factors:
        expression = sp.sympify(factor, locals={"a": a, "b": b, "c": c})
        quotient, remainder = sp.div(expression, common_positive_factor, a, b, c)
        fixed_core.append(quotient if remainder == 0 else expression)
    fixed_groebner = sp.groebner(fixed_core, a, b, c, order="lex")
    fixed_groebner_basis = [sp.factor(poly.as_expr()) for poly in fixed_groebner.polys]
    expected_fixed_basis = {
        str(a**2 - 2*b), str(a*b), str(b**2), str(c)
    }
    fixed_origin_only = {str(value) for value in fixed_groebner_basis} == expected_fixed_basis

    # Exact controls on the geometric TP source b=a^2,c=a^3 and on the
    # antichain boundary a=b=c=0.
    tp_residual_factors = sorted({
        str(sp.factor(sp.together(
            (unlabeled_target[key].subs({x: reconstructed_x, y: reconstructed_y})
             - unlabeled_observed[key])
            .subs({b: a**2, c: a**3})
        )))
        for key in unlabeled_observed
    })
    antichain_residual = max(
        int(sp.simplify(
            (unlabeled_target[key].subs({x: reconstructed_x, y: reconstructed_y})
             - unlabeled_observed[key])
            .subs({a: 0, b: 0, c: 0})
        ) != 0)
        for key in unlabeled_observed
    )

    result = {
        "experiment": "exact 4-to-3 uniform-thinning CSG closure",
        "source_couplings": ["1", "a", "b", "c"],
        "target_couplings": ["1", "x", "y"],
        "source_states": len(states4[4]),
        "target_states": len(states4[3]),
        "observable_orbits": [list(key) for key in sorted(grouped_observed)],
        "unlabeled_isomorphism_classes": len(unlabeled_observed),
        "diagonal_reconstruction": {
            "x": str(sp.factor(reconstructed_x)),
            "y": str(sp.factor(reconstructed_y)),
            "eliminated_rows": eliminated,
            "unique_eliminated_factors": eliminated_unique,
        },
        "general_covariance_after_thinning": {
            "rows": covariance_rows,
            "unique_residual_factors": covariance_factors,
            "scope": (
                "diagnostic for inherited birth labels only; not an unlabeled closure condition"
            ),
        },
        "unlabeled_quadratic_invariant": {
            "identity": "9*P(Lambda)*P(antichain)-P(one_relation)^2=0",
            "thinned_residual_factor": str(invariant_factor),
        },
        "exact_boundary_closure": {
            "source": "(1,0,0,c)",
            "target_x": str(boundary_x),
            "target_y": str(boundary_y),
            "maximum_unlabeled_residual": str(max(
                boundary_residuals, key=lambda value: len(str(value))
            )),
            "all_residuals_zero": all(value == 0 for value in boundary_residuals),
        },
        "fixed_point_equations": {
            "target_substitution": "x=a,y=b",
            "rows": fixed_point_rows,
            "unique_residual_factors": fixed_point_factors,
            "core_Groebner_basis_lex_a_b_c": [
                str(value) for value in fixed_groebner_basis
            ],
            "only_solution_in_t0_positive_patch": "a=b=c=0",
            "origin_only_certified_by_basis": fixed_origin_only,
        },
        "decision": {
            "strictly_positive_4_to_3_fixed_point_exists": not fixed_origin_only,
            "only_t0_positive_fixed_point": "antichain",
            "TP_fixed_for_positive_a": False,
            "nontrivial_boundary_closure_exists": all(
                value == 0 for value in boundary_residuals
            ),
            "all_one_step_closure_trajectories_classified": False,
            "continuum_approximate_fixed_point_excluded": False,
        },
        "controls": {
            "TP_substitution_residuals": tp_residual_factors,
            "antichain_residual": antichain_residual,
        },
    }
    (HERE / "thinning_csg_symbolic.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== exact 4->3 uniform-thinning CSG closure ===")
    print("reconstructed x =", sp.factor(reconstructed_x))
    print("reconstructed y =", sp.factor(reconstructed_y))
    print("eliminated orbit factor count:", len(eliminated_unique))
    print("general-covariance factors:")
    for factor in covariance_factors:
        print(" ", factor)
    print("TP has nonzero residual for a>0:", any(
        "a**2" in factor or "a**3" in factor for factor in tp_residual_factors
    ))
    print("unlabeled quadratic residual factor:", invariant_factor)
    print("boundary closure x/y/all-zero:", boundary_x, boundary_y,
          all(value == 0 for value in boundary_residuals))
    print("fixed-point factors:")
    for factor in fixed_point_factors:
        print(" ", factor)
    print("fixed-point Groebner basis:", fixed_groebner_basis)
    print("origin-only fixed point:", fixed_origin_only)
    print("antichain residual:", antichain_residual)
    print("THINNING CSG SYMBOLIC GATE COMPLETE")


if __name__ == "__main__":
    main()
