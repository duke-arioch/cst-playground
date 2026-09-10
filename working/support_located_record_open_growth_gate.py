"""D53 benchmark laws on the open native future, with located fixed records.

All-child means every ideal in this declared future domain, not every child
of an arbitrary unrooted causet. No candidate law or publication trigger is
adopted. Geometry statistics have a classical persistent-sector explanation.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

import support_open_native_shape_family as shapes
import support_observer_geometry_effect_cone_gate as benchmark

HERE = Path(__file__).resolve().parent
a = shapes.a
PARAMS = (benchmark.P_ZERO, benchmark.P_NONZERO)
PRIOR = (F(1, 9), F(8, 9))
TOL = 3e-12


def serialize(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(f"Unsupported certificate value: {type(value).__name__}")


def K(parent, ideal, sector):
    return benchmark.kernel(parent, ideal, sector == 0)


def endpoint_weight(parent, sector):
    p = PARAMS[sector]
    edges = len(a.hasse_edges(parent))
    incomparable = len(parent) * (len(parent) - 1) // 2 - sum(v.bit_count() for v in parent)
    return p ** edges * (1 - p) ** incomparable


def posterior(parent):
    weights = [PRIOR[s] * endpoint_weight(parent, s) for s in range(2)]
    return tuple(w / sum(weights) for w in weights)


def marginal_kernel(parent, ideal):
    return sum(w * K(parent, ideal, s) for s, w in enumerate(posterior(parent)))


def restrict(parent, kept):
    members = [i for i in range(len(parent)) if kept & (1 << i)]
    def remask(mask):
        return sum(1 << j for j, old in enumerate(members) if mask & (1 << old))
    return tuple(remask(parent[i]) for i in members), remask


@lru_cache(None)
def canon(parent):
    return shapes.canonical(parent)


def explicit_native_record_map():
    """Non-Haar complex record/reference input; old archive is identity.

    Two incomparable future arms give four current ideals and a one- or
    two-edge native append. We build every output coefficient explicitly.
    """
    parent = (0, 0)
    codes = np.array(list(itertools.product(range(9), repeat=2)))
    sector = (codes[:, 0] != 0).astype(int)
    rng = np.random.default_rng(9132026)
    psi = rng.normal(size=(81, 3)) + 1j * rng.normal(size=(81, 3))
    psi /= np.linalg.norm(psi)
    U, _ = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))
    input_diagonal = np.sum(abs(psi) ** 2, axis=1)
    output_diagonal = np.zeros(81)
    gram_diagonal = np.zeros(81)
    reference_residual = 0.0
    feedback_residual = 0.0
    dimensions = []
    for J in a.downsets(parent):
        I = shapes.BASE_MASK | (J << 6)
        d = len(a.precursor_maxima(shapes.lift(parent), I))
        dim = 9 ** d
        dimensions.append(dim)
        coeff = np.sqrt(np.array([float(K(parent, J, int(s))) for s in sector]))
        output = psi[:, :, None] * coeff[:, None, None] * np.ones((1, 1, dim)) / 3 ** d
        output_diagonal += np.sum(abs(output) ** 2, axis=(1, 2))
        gram_diagonal += dim * (coeff / 3 ** d) ** 2
        before = (psi @ U.T)[:, :, None] * coeff[:, None, None] / 3 ** d
        after = np.einsum("ab,nbc->nac", U, output)
        reference_residual = max(reference_residual, float(np.max(abs(before - after))))
        expected = sum(float(K(parent, J, int(s))) * mass for s, mass in zip(sector, input_diagonal))
        feedback_residual = max(feedback_residual, abs(float(np.vdot(output, output).real) - expected))
    return {"new_archive_dimensions": dimensions,
            "completeness_residual": float(np.max(abs(gram_diagonal - 1))),
            "old_record_diagonal_residual": float(np.max(abs(output_diagonal - input_diagonal))),
            "reference_commutation_residual": reference_residual,
            "classical_feedback_residual": feedback_residual}


def main():
    levels = benchmark.causet_levels(5)
    normalization_failures = location_failures = native_failures = 0
    branches = parents = 0
    for n in range(5):
        for P in levels[n]:
            parents += 1
            ideals = a.downsets(P)
            normalization_failures += any(sum(K(P, J, s) for J in ideals) != 1 for s in range(2))
            for J in ideals:
                branches += 1
                C, I = shapes.lift(P), shapes.BASE_MASK | (J << 6)
                row = a.transition_row(C, I, C + (I,))
                location_failures += I & shapes.BASE_MASK != shapes.BASE_MASK
                native_failures += not (row["old_edges_persist"] and row["new_star_incidence_rank"] == row["new_edge_count"] and row["normalized_Haar_fiber_mass"] == 1)
    squares = square_failures = 0
    for n in range(4):
        for P in levels[n]:
            for I, J in itertools.product(a.downsets(P), repeat=2):
                squares += 1
                C = shapes.lift(P)
                X, Y = shapes.BASE_MASK | (I << 6), shapes.BASE_MASK | (J << 6)
                left, right = C + (X, Y), C + (Y, X)
                N = len(C)
                swap = tuple(range(N)) + (N + 1, N)
                square_failures += shapes.relations(left) != {(swap[u], swap[v]) for u, v in shapes.relations(right)}
                d_left = len(a.hasse_edges(left)) - len(a.hasse_edges(C))
                d_right = len(a.hasse_edges(right)) - len(a.hasse_edges(C))
                for s in range(2):
                    # Equality of positive amplitude squares on every named
                    # new-edge assignment entails actual amplitude equality.
                    l = K(P, I, s) * K(P + (I,), J, s) / 9 ** d_left
                    r = K(P, J, s) * K(P + (J,), I, s) / 9 ** d_right
                    square_failures += l != r
    bell_cases = bell_failures = 0
    for n in range(5):
        for P in levels[n]:
            for I, J in itertools.product(a.downsets(P), repeat=2):
                Q, remask = restrict(P, I | J)
                bell_cases += 1
                for s in range(2):
                    bell_failures += K(P, I, s) * K(Q, remask(J), s) != K(P, J, s) * K(Q, remask(I), s)

    distributions = [{(): F(1)}, {(): F(1)}]
    cylinder_failures = endpoint_failures = posterior_failures = 0
    moments = []
    for n in range(5):
        next_distributions = []
        for s in range(2):
            nxt, back = defaultdict(F), defaultdict(F)
            for P, mass in distributions[s].items():
                for J in a.downsets(P):
                    nxt[P + (J,)] += mass * K(P, J, s)
            for child, mass in nxt.items():
                back[child[:-1]] += mass
                endpoint_failures += mass != endpoint_weight(child, s)
            cylinder_failures += dict(back) != distributions[s] or sum(nxt.values()) != 1
            next_distributions.append(dict(nxt))
        distributions = next_distributions
        for P in levels[n + 1]:
            parent, J = P[:-1], P[-1]
            old_mix = sum(PRIOR[s] * endpoint_weight(parent, s) for s in range(2))
            new_mix = sum(PRIOR[s] * endpoint_weight(P, s) for s in range(2))
            posterior_failures += old_mix * marginal_kernel(parent, J) != new_mix
        moments.append({"future_events": n + 1,
                        "mean_new_cycle_rank_by_sector": [sum(mass * shapes.invariants(P)["new_cycle_rank"] for P, mass in dist.items()) for dist in distributions]})
    grouped = []
    for dist in distributions:
        g = defaultdict(F)
        for P, mass in dist.items():
            g[canon(P)] += mass
        grouped.append(g)
    tv = sum(abs(grouped[0][key] - grouped[1][key]) for key in grouped[0]) / 2

    old, outside = (0,), (0, 0)
    marginal_odds = [marginal_kernel(P, 1) / marginal_kernel(P, 0) for P in (old, outside)]
    conditioned_odds = [[K(P, 1, s) / K(P, 0, s) for P in (old, outside)] for s in range(2)]
    # Restricting and renormalizing the ORIGINAL law on B+P is not the same
    # operation as using its scalar family on the future order P.
    C = shapes.lift((0,))
    direct_weights = [benchmark.transitive_percolation_weight(C, I, PARAMS[0]) for I in (63, 127)]
    direct_conditioned_chain = direct_weights[1] / sum(direct_weights)
    explicit = explicit_native_record_map()
    sources = {}
    for name, pass_key in (("support_open_native_shape_family", "all_checks_pass"), ("support_observer_geometry_effect_cone_gate", "all_tests_pass")):
        path = HERE / (name + ".json")
        sources[name] = {"pass": json.loads(path.read_text(encoding="utf-8"))[pass_key], "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    checks = {
        "stored_source_certificates_pass": all(v["pass"] for v in sources.values()),
        "complete_on_every_tested_current_future_parent": normalization_failures == 0,
        "all_geometry_options_have_both_old_records_in_their_past": location_failures == 0,
        "actual_native_extensions_preserve_incidence_support": native_failures == 0,
        "full_named_native_positive_amplitude_squares_agree": square_failures == 0,
        "all_union_deletion_ratios_hold_conditioned_on_record": bell_failures == 0,
        "all_depth_five_cylinder_marginals_recover_previous_levels": cylinder_failures == 0,
        "history_weights_equal_intrinsic_endpoint_formula": endpoint_failures == 0,
        "Bayesian_record_averaging_recovers_persistent_sector_path_measure": posterior_failures == 0,
        "explicit_81_record_complex_native_map_is_complete": explicit["completeness_residual"] < TOL,
        "record_value_marginals_are_retained": explicit["old_record_diagonal_residual"] < TOL,
        "untouched_quantum_reference_commutes_with_full_map": explicit["reference_commutation_residual"] < TOL,
        "geometry_probabilities_are_classical_persistent_record_feedback": explicit["classical_feedback_residual"] < TOL,
        "all_63_five_event_shapes_remain_supported": len(grouped[0]) == len(grouped[1]) == 63 and all(w > 0 for g in grouped for w in g.values()),
        "five_event_shape_response_matches_existing_benchmark": tv == F(13133, 19683),
        "record_conditioned_odds_are_spectator_invariant": conditioned_odds == [[F(1, 2), F(1, 2)], [F(2), F(2)]],
        "correctly_record_forgotten_odds_need_not_be_Bell_invariant": marginal_odds == [F(17, 10), F(5, 4)],
        "benchmark_transport_not_silent_conditioning_of_full_causet_law": direct_conditioned_chain == F(3, 5) and K((0,), 1, 0) == F(1, 3),
    }
    payload = {"status": "conditional all-depth located-record future-domain assembly; no law adoption or new prediction ID",
               "parameters": PARAMS, "initial_sector_prior_for_examples": PRIOR,
               "sources": sources, "parents_checked": parents, "native_branches_checked": branches,
               "independent_native_squares": squares, "union_deletion_comparisons": bell_cases,
               "exact_failures": {"normalization": normalization_failures, "location": location_failures, "native": native_failures, "squares": square_failures, "conditional_Bell": bell_failures, "cylinders": cylinder_failures, "endpoint_formula": endpoint_failures, "Bayesian_marginal": posterior_failures},
               "complex_native_map": explicit, "shape_moments": moments, "five_event_unlabeled_TV": tv,
               "spectator_control": {"posterior_zero_before": posterior(old)[0], "posterior_zero_after": posterior(outside)[0], "conditioned_odds": conditioned_odds, "correct_marginal_odds": marginal_odds},
               "full_law_conditioning_control": {"conditioned_chain_probability": direct_conditioned_chain, "transported_chain_probability": K((0,), 1, 0)},
               "checks": checks, "all_checks_pass": all(checks.values())}
    (HERE / "support_located_record_open_growth_gate.json").write_text(json.dumps(payload, indent=2, default=serialize), encoding="utf-8")
    print(f"Located-record open growth: {sum(checks.values())}/{len(checks)} checks")
    print("Parents, branches, squares, Bell comparisons:", parents, branches, squares, bell_cases)
    print("Exact failures:", payload["exact_failures"])
    print("Complex residuals:", explicit)
    print("Shape TV:", tv, "Marginal odds:", marginal_odds)
    for name, passed in checks.items():
        if not passed:
            print("FAILED:", name)
    if not all(checks.values()):
        raise SystemExit("located record assembly failed")


if __name__ == "__main__":
    main()
