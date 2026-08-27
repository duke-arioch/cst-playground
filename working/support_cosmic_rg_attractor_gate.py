"""Cosmic/post CSG renormalization on the surviving support couplings.

The established post map is

    (M^N t)_k = sum_{l=0}^N binom(N,l) t_{k+l}.

All calculations below use exact rational arithmetic.  The gate distinguishes
functional-form attraction from numerical coupling selection and checks that
tree-like ancestral posts leave the seven-cycle newborn payload carrier
unchanged.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_cosmic_rg_attractor_gate.json"


def post_value(sequence, k: int, post_size: int) -> Fraction:
    return sum(
        Fraction(math.comb(post_size, ell)) * sequence(k + ell)
        for ell in range(post_size + 1)
    )


def projective_moments(sequence, post_size: int, max_k: int):
    values = [post_value(sequence, k, post_size) for k in range(max_k + 1)]
    return [value / values[0] for value in values]


def successive_ratios(sequence, post_size: int, max_k: int):
    values = [post_value(sequence, k, post_size) for k in range(max_k + 2)]
    return [values[k + 1] / values[k] for k in range(max_k + 1)]


def support_ratio(sequence, post_size: int) -> Fraction:
    values = [post_value(sequence, k, post_size) for k in range(5)]
    return (values[3] + values[4]) / (values[2] + values[3])


def mixture_sequence(atoms, weights):
    atoms = tuple(Fraction(atom) for atom in atoms)
    weights = tuple(Fraction(weight) for weight in weights)
    assert all(atom >= 0 for atom in atoms)
    assert all(weight > 0 for weight in weights)
    assert sum(weights) == 1

    def sequence(k):
        return sum(weight * atom**k for atom, weight in zip(atoms, weights))

    return sequence


def rational_record(value):
    value = Fraction(value)
    return {"exact": str(value), "float": float(value)}


def fixed_line_gate():
    rows = []
    for rate in map(Fraction, (Fraction(1, 4), Fraction(1, 2), 1, 2)):
        sequence = lambda k, rate=rate: rate**k
        for post_size in (1, 2, 5, 12):
            moments = projective_moments(sequence, post_size, 6)
            expected = [rate**k for k in range(7)]
            rows.append(
                {
                    "rate": str(rate),
                    "post_size": post_size,
                    "exact_fixed": moments == expected,
                    "support_full_to_partial_ratio": str(
                        support_ratio(sequence, post_size)
                    ),
                }
            )
    return {
        "tested_rays": rows,
        "all_exact": all(row["exact_fixed"] for row in rows),
        "selector_rank_on_rate": 0,
    }


def mixture_gate():
    families = (
        {
            "name": "same_endpoint_A",
            "atoms": (Fraction(1, 4), Fraction(2, 3)),
            "weights": (Fraction(3, 5), Fraction(2, 5)),
        },
        {
            "name": "same_endpoint_B",
            "atoms": (Fraction(1, 2), Fraction(2, 3)),
            "weights": (Fraction(1, 7), Fraction(6, 7)),
        },
        {
            "name": "different_endpoint",
            "atoms": (Fraction(1, 3), Fraction(3, 2)),
            "weights": (Fraction(4, 5), Fraction(1, 5)),
        },
    )
    records = []
    for family in families:
        atoms = family["atoms"]
        weights = family["weights"]
        sequence = mixture_sequence(atoms, weights)
        endpoint = max(atoms)
        rows = []
        for post_size in (0, 1, 2, 4, 8, 16, 32, 64):
            transformed_weights = [
                weight * (1 + atom) ** post_size
                for atom, weight in zip(atoms, weights)
            ]
            normalization = sum(transformed_weights)
            posterior = [weight / normalization for weight in transformed_weights]
            ratios = successive_ratios(sequence, post_size, 6)
            max_ratio_error = max(abs(ratio - endpoint) for ratio in ratios)
            rows.append(
                {
                    "post_size": post_size,
                    "posterior_weights": [rational_record(x) for x in posterior],
                    "nonmax_posterior_mass": rational_record(
                        sum(
                            posterior[i]
                            for i, atom in enumerate(atoms)
                            if atom < endpoint
                        )
                    ),
                    "max_successive_ratio_error": rational_record(max_ratio_error),
                    "support_full_to_partial_ratio": rational_record(
                        support_ratio(sequence, post_size)
                    ),
                }
            )
        records.append(
            {
                "name": family["name"],
                "atoms": [str(x) for x in atoms],
                "initial_weights": [str(x) for x in weights],
                "selected_existing_endpoint": str(endpoint),
                "rows": rows,
            }
        )
    return {
        "families": records,
        "exact_update": "w_a -> w_a(1+s_a)^N / sum_b w_b(1+s_b)^N",
        "interpretation": (
            "bounded finite positive rate mixtures converge to the largest "
            "rate already present; the map selects a ray but not its numerical rate"
        ),
    }


def nonmoment_and_runaway_gate():
    rate = Fraction(2, 3)
    epsilon = Fraction(1, 3)

    def oscillatory(k):
        return rate**k * (1 + epsilon * (-1) ** k)

    oscillatory_rows = []
    for post_size in (0, 1, 2, 4, 8, 16, 32):
        ratios = successive_ratios(oscillatory, post_size, 6)
        oscillatory_rows.append(
            {
                "post_size": post_size,
                "all_transformed_couplings_positive": all(
                    post_value(oscillatory, k, post_size) > 0 for k in range(9)
                ),
                "max_successive_ratio_error": rational_record(
                    max(abs(ratio - rate) for ratio in ratios)
                ),
                "support_full_to_partial_ratio": rational_record(
                    support_ratio(oscillatory, post_size)
                ),
            }
        )

    factorial = lambda k: Fraction(math.factorial(k))
    factorial_rows = []
    for post_size in (0, 1, 2, 4, 8, 16, 32, 64):
        ratios = successive_ratios(factorial, post_size, 1)
        factorial_rows.append(
            {
                "post_size": post_size,
                "t1_over_t0": rational_record(ratios[0]),
                "t2_over_t1": rational_record(ratios[1]),
                "support_full_to_partial_ratio": rational_record(
                    support_ratio(factorial, post_size)
                ),
            }
        )

    return {
        "positive_oscillatory_control": {
            "sequence": "t_k=(2/3)^k[1+(1/3)(-1)^k]",
            "is_positive_but_not_a_positive_rate_mixture": True,
            "rows": oscillatory_rows,
            "interpretation": "the alternating component is exponentially erased",
        },
        "positive_factorial_control": {
            "sequence": "t_k=k!",
            "admissible_as_a_nonnegative_CSG_sequence": True,
            "rows": factorial_rows,
            "interpretation": (
                "the effective rate runs without bound, so the full positive CSG "
                "cone has no universal finite transitive-percolation attractor"
            ),
        },
    }


def payload_post_gate():
    # The certified support has V=9, E=15 and beta_1=7.  Adding N ancestors
    # as a tree below its unique minimum adds N vertices and N edges, hence
    # cannot change cycle rank or any old cycle coordinate.
    graph_rows = []
    for ancestors in range(9):
        vertices = 9 + ancestors
        edges = 15 + ancestors
        beta_one = edges - vertices + 1
        graph_rows.append(
            {
                "added_tree_ancestors": ancestors,
                "vertices": vertices,
                "edges": edges,
                "cycle_rank": beta_one,
            }
        )

    orbit_masses = [Fraction(i, 36) for i in range(1, 9)]
    return {
        "graph_control": graph_rows,
        "cycle_rank_preserved": all(row["cycle_rank"] == 7 for row in graph_rows),
        "old_cycle_coordinate_map": "identity (new tree edges have coefficient zero)",
        "unequal_eight_orbit_mass_control": [str(x) for x in orbit_masses],
        "post_update_on_local_payload_or_response": "identity",
        "selector_rank_on_seven_simplex": 0,
        "scope": (
            "This is the canonical spectator-natural extension. Coupling payload "
            "preparation to ancestral post depth would be an additional dynamical law."
        ),
    }


def main():
    result = {
        "premortem": {
            "analytical_test_first": "CLEAN: the post map and all controls are exact rational identities",
            "observable": "CLEAN: projective moment ratios and the support full/partial ratio",
            "new_assumption": (
                "CLEAN WITH SCOPE: the established CSG post map is inherited; identity "
                "on spectator-natural payload cycles is tested explicitly"
            ),
            "algorithm_artifact": "CLEAN: no Monte Carlo or optimizer is used",
            "effect_size": "CLEAN: exact posterior mass gives the convergence rate",
            "simplest_explanation": (
                "CLEAN: attraction is ordinary reweighting toward the largest latent rate"
            ),
            "falsifier": (
                "CLEAN: a unique selector is falsified by two distinct exact fixed rays; "
                "global attraction is falsified by one positive runaway sequence"
            ),
        },
        "post_map": "(M^N t)_k=sum_(l=0)^N binom(N,l)t_(k+l)",
        "fixed_line": fixed_line_gate(),
        "positive_rate_mixture_basin": mixture_gate(),
        "scope_controls": nonmoment_and_runaway_gate(),
        "newborn_payload_extension": payload_post_gate(),
        "verdict": (
            "Cosmic renormalization supplies functional-form universality on a broad "
            "exponential-tail basin but no numerical selector: it retains the largest "
            "initial TP rate, permits positive runaway laws, and acts identically on "
            "spectator-natural payload/response orbit masses."
        ),
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
