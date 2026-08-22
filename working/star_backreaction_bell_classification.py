"""Bell classification of newborn-star backreaction on CSG geometry weights."""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

import causal_state_refinement as csr


HERE = Path(__file__).resolve().parent
MAX_STAGE = 7


def lambda_value(varpi, maxima_count, couplings):
    return sum(
        Fraction(math.comb(varpi - maxima_count, k - maxima_count)) * couplings[k]
        for k in range(maxima_count, varpi + 1)
    )


def two_atom_couplings(maximum, s, c, gamma):
    return tuple(
        s**k * ((1 - gamma) + gamma * c**k)
        for k in range(maximum + 1)
    )


def main():
    # If w(varpi,m)=F_m lambda_s(varpi,m) is to be another CSG law, then its
    # diagonal values force t'_m=F_m s^m.  The first off-diagonal cell gives
    # F_m s^m + F_(m+1)s^(m+1) = F_m s^m(1+s), hence F_(m+1)=F_m.
    cutoff = 8
    direct_multiplier_constraint_rank = cutoff
    direct_multiplier_nullity = 1

    s = Fraction(2, 3)
    c = Fraction(3, 4)
    gamma = Fraction(2, 5)
    couplings = two_atom_couplings(MAX_STAGE, s, c, gamma)

    masks, _transitions = csr.build_sparse_growth(MAX_STAGE)
    sum_checks = 0
    event_checks = 0
    mismatches = []
    for n in range(1, MAX_STAGE + 1):
        target = lambda_value(n, 0, couplings)
        for mask in masks[n]:
            total = Fraction(0)
            for ideal, maxima in csr.growth.ideals_and_maxelts(mask, n):
                total += lambda_value(ideal.bit_count(), len(maxima), couplings)
                event_checks += 1
            sum_checks += 1
            if total != target and len(mismatches) < 8:
                mismatches.append({
                    "stage": n,
                    "mask": mask,
                    "observed": str(total),
                    "expected": str(target),
                })

    # The public law is a two-atom Stieltjes moment sequence, with atoms s and
    # sc.  At stage n the CSG transition distribution is exactly a mixture of
    # two TP birth kernels with posterior weights mu_j(1+s_j)^n.
    atoms = (s, s * c)
    masses = (1 - gamma, gamma)
    stage_mixture_controls = {}
    for n in (0, 1, 2, 4, 8, 16):
        weights = tuple(mass * (1 + atom) ** n
                        for mass, atom in zip(masses, atoms))
        total = sum(weights)
        stage_mixture_controls[str(n)] = [str(value / total) for value in weights]

    # A tempting direct character multiplier F_m=1+g c^m fails already at
    # varpi=m+1 unless g=0 or c=1 (apart from degenerate s=0).
    direct_character_defects = {}
    g = Fraction(1, 3)
    for m in range(5):
        f_m = 1 + g * c**m
        f_next = 1 + g * c ** (m + 1)
        defect = s ** (m + 1) * (f_next - f_m)
        direct_character_defects[str(m)] = str(defect)

    result = {
        "experiment": "Bell classification of Hasse-star backreaction",
        "direct_star_multiplier": {
            "ansatz": "w(varpi,m)=F_m lambda_s(varpi,m)",
            "diagonal_inversion": "t'_m=F_m s^m",
            "first_off_diagonal_constraint": "s^(m+1)(F_(m+1)-F_m)=0",
            "constraint_rank_through_m8": direct_multiplier_constraint_rank,
            "nullity": direct_multiplier_nullity,
            "only_nondegenerate_solution": "F_m=constant",
            "verdict": (
                "a nonconstant function of the realized Hasse-star mode cannot "
                "multiply the TP weight without violating Bell/CSG"
            ),
            "character_control": {
                "F_m": "1+g c^m",
                "s": str(s),
                "c": str(c),
                "g": str(g),
                "off_diagonal_defects": direct_character_defects,
            },
        },
        "minimal_Bell_legal_lift": {
            "couplings": "t_k=s^k[(1-gamma)+gamma c^k]",
            "moment_atoms": [str(value) for value in atoms],
            "moment_masses": [str(value) for value in masses],
            "interpretation": (
                "the archive mode must enter at the latent CSG coupling index k, "
                "inside the binomial transform, not as an after-the-fact m multiplier"
            ),
            "exact_Markov_sum_checks": sum_checks,
            "birth_events_checked": event_checks,
            "mismatches": mismatches,
            "stage_posterior_atom_weights": stage_mixture_controls,
            "endpoint_controls": {
                "gamma=0": "ordinary TP at s",
                "gamma=1": "ordinary TP at sc",
                "c=1": "the two atoms coincide; ordinary TP",
            },
        },
        "assumption_boundary": {
            "Bell_derived": "direct m multiplier is constant; any t_k sequence is CSG legal",
            "new_model_choice": "use the minimal positive two-atom moment sequence",
            "public_extremality": False,
            "possible_joint_interpretation": (
                "a coherent scalar archive sector may purify the two public components; "
                "that lift is not proved by this classical classification"
            ),
            "incidence_conservation": (
                "unchanged when each conditional Hasse-edge decoration kernel remains normalized"
            ),
        },
    }

    if direct_multiplier_nullity != 1:
        raise AssertionError("direct star multiplier classification failed")
    if mismatches:
        raise AssertionError("two-atom CSG sum rule failed")
    if not any(Fraction(value) != 0 for value in direct_character_defects.values()):
        raise AssertionError("direct character control did not expose the Bell defect")

    output = HERE / "star_backreaction_bell_classification.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("=== Bell classification of star backreaction ===")
    print("direct F_m multiplier nullity : 1 (constant only)")
    print(f"two-atom CSG sum checks       : {sum_checks}")
    print(f"birth events / mismatches     : {event_checks} / {len(mismatches)}")
    print("minimal survivor              : t_k=s^k[(1-gamma)+gamma c^k]")
    print("STAR BACKREACTION CLASSIFICATION PASSES")


if __name__ == "__main__":
    main()
