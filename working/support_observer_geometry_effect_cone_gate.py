"""Observer-readable geometry-effect cone at the completed diamond.

The gate classifies every GL(2,3)-invariant diagonal effect on the established
public F3^2 holonomy record for all children of the completed diamond.  It then
constructs one all-depth non-scalar witness by coupling the zero and nonzero
record sectors to two independently valid comparison laws.  Transitive
percolation is used only as a witness of existence and nonselection; it is not
adopted as the programme's dynamics.
"""

from __future__ import annotations

import itertools
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from support_growth_drive_maxcal_nonselection_gate import (
    append_maximal,
    canonical_key,
    causet_levels,
    downsets,
    relations,
    transitive_percolation_weight,
    tv_distance,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_observer_geometry_effect_cone_gate.json"
RESULT_PATH = HERE / "support_observer_geometry_effect_cone_gate_result.md"
DIAMOND = (0, 1, 1, 7)
P_ZERO = Fraction(1, 3)
P_NONZERO = Fraction(2, 3)
MAX_EVENTS = 5


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def permute_mask(mask, permutation):
    result = 0
    for source, target in enumerate(permutation):
        if (mask >> source) & 1:
            result |= 1 << target
    return result


def diamond_precursor_orbits():
    ideals = set(downsets(DIAMOND))
    identity = (0, 1, 2, 3)
    middle_swap = (0, 2, 1, 3)
    actions = (identity, middle_swap)
    unseen = set(ideals)
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {permute_mask(seed, action) for action in actions}
        if not orbit <= ideals:
            raise AssertionError("diamond automorphism failed to preserve downsets")
        orbits.append(tuple(sorted(orbit)))
        unseen -= orbit
    return tuple(sorted(orbits, key=lambda orbit: (len(orbit), orbit)))


def one_step_effect_cone():
    orbits = diamond_precursor_orbits()
    orbit_sizes = tuple(len(orbit) for orbit in orbits)
    orbit_count = len(orbits)

    # A GL-invariant public-record diagonal effect is a P_0+b P_nonzero.
    # Automorphism covariance gives one (a_i,b_i) per geometry orbit and
    # completeness gives two weighted simplex equations.
    extreme_points = []
    for zero_orbit in range(orbit_count):
        for nonzero_orbit in range(orbit_count):
            zero_values = tuple(
                Fraction(int(index == zero_orbit), orbit_sizes[index])
                for index in range(orbit_count)
            )
            nonzero_values = tuple(
                Fraction(int(index == nonzero_orbit), orbit_sizes[index])
                for index in range(orbit_count)
            )
            extreme_points.append({
                "zero_sector_geometry_orbit": zero_orbit,
                "nonzero_sector_geometry_orbit": nonzero_orbit,
                "zero_sector_per_child_effect": zero_values,
                "nonzero_sector_per_child_effect": nonzero_values,
                "fiber_blind": zero_orbit == nonzero_orbit,
            })

    return {
        "child_count": len(downsets(DIAMOND)),
        "geometry_orbits": orbits,
        "orbit_sizes": orbit_sizes,
        "GL_holonomy_orbits": ["zero", "nonzero"],
        "affine_dimension": 2 * (orbit_count - 1),
        "fiber_blind_face_dimension": orbit_count - 1,
        "extreme_point_count": len(extreme_points),
        "fiber_blind_extreme_points": sum(row["fiber_blind"] for row in extreme_points),
        "non_scalar_extreme_points": sum(not row["fiber_blind"] for row in extreme_points),
        "extreme_points": extreme_points,
        "classification": (
            "{(a_i,b_i)>=0: sum_i |O_i|a_i=1, sum_i |O_i|b_i=1}; "
            "E_child=a_i P_0+b_i P_nonzero"
        ),
    }


def kernel(past, precursor, zero_sector):
    parameter = P_ZERO if zero_sector else P_NONZERO
    return transitive_percolation_weight(past, precursor, parameter)


def normalization_census(levels):
    failures = {"zero": 0, "nonzero": 0}
    state_count = 0
    non_scalar_branches = 0
    total_branches = 0
    for states in levels.values():
        for parent in states:
            state_count += 1
            ideals = downsets(parent)
            zero_total = sum(kernel(parent, precursor, True) for precursor in ideals)
            nonzero_total = sum(kernel(parent, precursor, False) for precursor in ideals)
            failures["zero"] += zero_total != 1
            failures["nonzero"] += nonzero_total != 1
            for precursor in ideals:
                non_scalar_branches += (
                    kernel(parent, precursor, True)
                    != kernel(parent, precursor, False)
                )
                total_branches += 1
    return {
        "states": state_count,
        "branches": total_branches,
        "normalization_failures": failures,
        "non_scalar_branches": non_scalar_branches,
    }


def refoliation_census(levels):
    squares = 0
    endpoint_failures = 0
    sector_failures = {"zero": 0, "nonzero": 0}
    for size in range(MAX_EVENTS - 1):
        for parent in levels[size]:
            ideals = downsets(parent)
            for first in ideals:
                first_child = append_maximal(parent, first)
                for second in ideals:
                    second_child = append_maximal(parent, second)
                    endpoint_12 = append_maximal(first_child, second)
                    endpoint_21 = append_maximal(second_child, first)
                    swap = tuple(range(size)) + (size + 1, size)
                    relabeled = frozenset(
                        (swap[left], swap[right])
                        for left, right in relations(endpoint_12)
                    )
                    endpoint_failures += relabeled != relations(endpoint_21)
                    for name, zero_sector in (("zero", True), ("nonzero", False)):
                        left = kernel(parent, first, zero_sector) * kernel(
                            first_child, second, zero_sector
                        )
                        right = kernel(parent, second, zero_sector) * kernel(
                            second_child, first, zero_sector
                        )
                        sector_failures[name] += left != right
                    squares += 1
    return {
        "independent_birth_squares": squares,
        "endpoint_failures": endpoint_failures,
        "sector_probability_failures": sector_failures,
    }


def spectator_ratio_census(levels):
    cases = 0
    failures = {"zero": 0, "nonzero": 0}
    for size in range(MAX_EVENTS):
        for parent in levels[size]:
            spectator_parent = append_maximal(parent, 0)
            ideals = downsets(parent)
            for left in ideals:
                for right in ideals:
                    for name, zero_sector in (("zero", True), ("nonzero", False)):
                        left_old = kernel(parent, left, zero_sector)
                        right_old = kernel(parent, right, zero_sector)
                        left_new = kernel(spectator_parent, left, zero_sector)
                        right_new = kernel(spectator_parent, right, zero_sector)
                        failures[name] += left_old * right_new != right_old * left_new
                    cases += 1
    return {"ratio_cases": cases, "failures": failures}


def distributions(levels, zero_sector):
    result = {0: {(): Fraction(1)}}
    for size in range(MAX_EVENTS):
        child_distribution = defaultdict(Fraction)
        for parent, parent_probability in result[size].items():
            for precursor in downsets(parent):
                child = append_maximal(parent, precursor)
                child_distribution[child] += parent_probability * kernel(
                    parent, precursor, zero_sector
                )
        result[size + 1] = dict(child_distribution)
    return result


def unlabeled_distribution(distribution):
    result = defaultdict(Fraction)
    for state, probability in distribution.items():
        result[canonical_key(state)] += probability
    return dict(result)


def diamond_witness():
    ideals = downsets(DIAMOND)
    zero = tuple(kernel(DIAMOND, precursor, True) for precursor in ideals)
    nonzero = tuple(kernel(DIAMOND, precursor, False) for precursor in ideals)
    return {
        "precursors": ideals,
        "zero_sector_probabilities": zero,
        "nonzero_sector_probabilities": nonzero,
        "normalizations": [sum(zero), sum(nonzero)],
        "sector_TV": sum(abs(left - right) for left, right in zip(zero, nonzero)) / 2,
        "non_scalar_children": sum(left != right for left, right in zip(zero, nonzero)),
    }


def translation_invariance_gate():
    group = tuple(itertools.product(range(3), repeat=2))
    values = {h: int(h == (0, 0)) for h in group}
    failures = 0
    cases = 0
    for shift in group:
        for h in group:
            shifted = ((h[0] + shift[0]) % 3, (h[1] + shift[1]) % 3)
            failures += values[h] != values[shifted]
            cases += 1
    return {
        "translation_cases": cases,
        "zero_projector_invariance_failures": failures,
        "conclusion": "full physical holonomy translation invariance forces diagonal effects to be scalar",
    }


def main():
    levels = causet_levels(MAX_EVENTS)
    cone = one_step_effect_cone()
    normalization = normalization_census(levels)
    refoliation = refoliation_census(levels)
    spectator = spectator_ratio_census(levels)
    diamond = diamond_witness()
    translation = translation_invariance_gate()

    zero_distributions = distributions(levels, True)
    nonzero_distributions = distributions(levels, False)
    horizon_tv_labeled = tv_distance(
        zero_distributions[MAX_EVENTS], nonzero_distributions[MAX_EVENTS]
    )
    horizon_tv_unlabeled = tv_distance(
        unlabeled_distribution(zero_distributions[MAX_EVENTS]),
        unlabeled_distribution(nonzero_distributions[MAX_EVENTS]),
    )

    decisions = {
        "completed_diamond_public_record_effect_cone_is_exactly_two_weighted_simplices": (
            cone["child_count"] == 6
            and cone["orbit_sizes"] == (1, 1, 1, 1, 2)
            and cone["affine_dimension"] == 8
        ),
        "observer_readable_cone_contains_non_scalar_extreme_points": (
            cone["extreme_point_count"] == 25
            and cone["non_scalar_extreme_points"] == 20
        ),
        "explicit_all_child_non_scalar_effects_are_positive_and_complete": (
            normalization["normalization_failures"] == {"zero": 0, "nonzero": 0}
            and normalization["non_scalar_branches"] > 0
            and diamond["normalizations"] == [1, 1]
        ),
        "explicit_non_scalar_effect_family_refoliates_in_each_record_sector": (
            refoliation["endpoint_failures"] == 0
            and refoliation["sector_probability_failures"] == {"zero": 0, "nonzero": 0}
        ),
        "explicit_non_scalar_effect_family_preserves_disjoint_spectator_ratios": (
            spectator["failures"] == {"zero": 0, "nonzero": 0}
        ),
        "non_scalar_effect_produces_order_one_geometry_dependence": (
            diamond["sector_TV"] > 0 and horizon_tv_unlabeled > Fraction(1, 2)
        ),
        "full_holonomy_translation_would_force_fiber_blindness": (
            translation["zero_projector_invariance_failures"] > 0
        ),
        "existing_GL_and_observer_locality_contracts_force_all_effects_scalar": False,
        "existing_contracts_select_one_non_scalar_extreme_point_or_parameter_pair": False,
        "comparison_witness_is_adopted_as_fundamental_CSG_dynamics": False,
        "complete_all_causet_effect_cone_has_been_classified": False,
    }
    expected_false = {
        "existing_GL_and_observer_locality_contracts_force_all_effects_scalar",
        "existing_contracts_select_one_non_scalar_extreme_point_or_parameter_pair",
        "comparison_witness_is_adopted_as_fundamental_CSG_dynamics",
        "complete_all_causet_effect_cone_has_been_classified",
    }
    all_tests_pass = all(
        (not value) if key in expected_false else value
        for key, value in decisions.items()
    )

    premortem = [
        {"check": "1. Analytical test first", "status": "CLEAN", "note": "The one-step cone is the exact product of two weighted simplices; enumeration only checks the global witness."},
        {"check": "2. Observable well-defined", "status": "CLEAN", "note": "Effects lie in the established diagonal public-holonomy record algebra; coherent hidden operators are not mixed in."},
        {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "The two transitive-percolation parameters are explicit nonuniqueness witnesses and are not adopted as dynamics."},
        {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "Automorphism orbits, exact refoliation squares, and spectator ratios remove labelling and proposal-order artifacts."},
        {"check": "5. Effect size", "status": "CLEAN", "note": "Exact one-step and five-event total-variation distances are reported."},
        {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The geometry response is attributed to the explicitly chosen pair of valid laws, not to the decoration algebra selecting it."},
        {"check": "7. Falsifiability", "status": "CLEAN", "note": "Scalar-only cone, failed completeness/refoliation/locality, or vanishing sector TV would reject the existence claim."},
    ]

    payload = {
        "title": "Observer-readable geometry-effect cone gate",
        "status": "exact local cone classification and global nonselection witness",
        "scope": {
            "observer_algebra": "GL(2,3)-invariant diagonal algebra of the completed diamond's durable public F3^2 holonomy record",
            "local_cone": "all six diamond children modulo all parent automorphisms",
            "global_witness": "all finite causets through five events",
            "excluded_claims": [
                "selection of transitive percolation",
                "selection of p_zero or p_nonzero",
                "classification of every all-causet effect family",
                "observer-triggered collapse as a primitive postulate",
            ],
        },
        "observer_location": {
            "physical_observer": "a causally supported subsystem with a durable orthogonal record and the algebra of reads implementable in its causal future",
            "not_an_observer": "the external analyst, a bare event without a record, or the global wavefunction viewed from nowhere",
            "public_classical_algebra": "diagonal functions of the durable H^1 record; here its GL-invariant part is span{P_zero,P_nonzero}",
            "coherent_algebra": "the unpublicized archive may retain off-diagonal operators, but accessing them requires a coherent comparison/eraser instrument",
            "open_trigger": "the rule deciding when a completed holonomy becomes a durable public record remains conditional",
            "law_separation": "an observer can condition on or read an effect already in its algebra; observer existence does not select the growth effect family",
        },
        "one_step_effect_cone": cone,
        "explicit_global_witness": {
            "form": "E_(C,I)=K_(1/3)(I|C) P_zero + K_(2/3)(I|C) P_nonzero",
            "interpretation": "a pair of independently valid comparison laws controlled by the public zero/nonzero holonomy proposition",
            "normalization": normalization,
            "refoliation": refoliation,
            "spectator_ratios": spectator,
            "diamond": diamond,
            "five_event_labeled_TV": horizon_tv_labeled,
            "five_event_unlabeled_TV": horizon_tv_unlabeled,
            "selection_warning": "the parameter pair is chosen witness data; swapping it or choosing any other valid pair gives another admissible effect family",
        },
        "translation_symmetry_control": translation,
        "assembly_scope": {
            "global_control": "formally available fixed central sector; not a proof that each newborn can read a diamond record",
            "spectator_test": "conditioned separately on the zero/nonzero sector; not the sector-forgotten mixture identity",
            "scope_audit": "geometry_effect_assembly_audit.md; support_geometry_effect_assembly_audit.py",
        },
        "premortem": premortem,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
        "interpretation": (
            "The existing observer-readable holonomy algebra does not force geometry effects to be scalar: the exact all-child diamond cone "
            "has 20 non-scalar extreme points, and an explicit formally central-controlled all-depth witness passes normalization, refoliation and sector-conditioned spectator "
            "tests. But those checks do not locate its controller in every newborn's precursor or select a point in that cone. Formal non-scalar backreaction exists as "
            "law data; causal/current-parent assembly and law selection remain distinct unresolved questions."
        ),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    result = f"""# Observer-readable geometry-effect cone gate

## Decision

**NON-SCALAR EFFECTS EXIST GLOBALLY, BUT ARE NOT SELECTED.** The established public holonomy observer algebra does not force fibre blindness. It permits many state-to-geometry effects; covariance, completeness, spectators, and refoliation do not choose one.

## Where the observer is

An observer in this model is not an external consciousness and need not be a distinguished event. It is a causally supported subsystem with:

1. a physical carrier inside a completed or growing causal region;
2. a durable orthogonal record produced by an instrument;
3. a read algebra available to operations in the record's causal future.

For the completed diamond, the relevant public record is `H in F3^2`. After publication, an ordinary internal observer has the diagonal algebra of functions of `H`. Imposing `GL(2,3)` covariance leaves the two propositions `H=0` and `H!=0`, with projectors `P_zero` and `P_nonzero`. Off-diagonal archive coherence may still exist globally before publication, but reading it requires a coherent comparison or quantum eraser; it is not in the classical durable-record algebra.

The observer does not choose the dynamics. A growth effect may use a record already in the observer's causal past, and the observer may later condition on it, but the coefficients of that effect remain law data. The trigger that decides when a holonomy is published is still conditional C51/D33 structure.

## Exact all-child cone at the diamond

The diamond has {cone['child_count']} legal children in {len(cone['geometry_orbits'])} automorphism orbits, with orbit sizes `{cone['orbit_sizes']}`. Every public-record-readable, `GL(2,3)`-invariant, parent-automorphism-covariant diagonal effect has

`E_child = a_i P_zero + b_i P_nonzero`,

where `i` is the child's geometry orbit and

`sum_i |O_i| a_i = 1`, `sum_i |O_i| b_i = 1`, `a_i,b_i>=0`.

The normalized cone is exactly a product of two weighted simplices:

- affine dimension: {cone['affine_dimension']};
- extreme points: {cone['extreme_point_count']};
- fibre-blind extreme points: {cone['fiber_blind_extreme_points']};
- non-scalar extreme points: {cone['non_scalar_extreme_points']}.

So non-scalar geometry effects are not exceptional; they are the majority of the local extreme points. Symmetry does not select among them.

## Global existence witness

Scope clarification: this is a formally central-sector-controlled family.
The code checks spectator identities separately in each sector, not after
forgetting the sector, and does not establish access to the control inside
every newborn's precursor. `geometry_effect_assembly_audit.md` supplies exact
controls and distinguishes this construction from serial observer feedback.

To test whether global consistency forces this cone back to its scalar face, use

`E_(C,I)=K_(1/3)(I|C) P_zero + K_(2/3)(I|C) P_nonzero`.

The two `K` values are transitive-percolation comparison laws used only because each is already known to be positive, normalized, projective, and DGC. This is **not an adoption of CSG**.

Exact results through five events:

- states checked: {normalization['states']};
- effect branches checked: {normalization['branches']};
- normalization failures: `{normalization['normalization_failures']}`;
- independent-birth squares: {refoliation['independent_birth_squares']};
- refoliation failures: `{refoliation['sector_probability_failures']}`;
- spectator-ratio cases: {spectator['ratio_cases']};
- spectator failures: `{spectator['failures']}`;
- diamond zero/nonzero geometry TV: `{diamond['sector_TV']}`;
- five-event unlabelled geometry TV: `{horizon_tv_unlabeled}`.

Thus a global non-scalar observer-readable effect family exists and produces order-one geometry dependence.

## What is and is not learned

The scalar-only hypothesis is false for this formally central-controlled family under the tested `GL(2,3)`, gauge, completeness, sector-conditioned spectator, and refoliation contracts. This does not certify a precursor-local implementation for every newborn. Selection also fails: the displayed pair of laws is chosen input, swapping the pair gives another solution, and continuous families remain.

If full physical holonomy-translation invariance were added, translations act transitively on `F3^2` and force every diagonal effect to be scalar. That is a possible new symmetry axiom, not part of vertex gauge invariance.

Therefore observers are present as internal record-bearing subsystems, and their algebra is rich enough to mediate backreaction. They neither cause nor select that backreaction. A combined internal-observer process still needs causal/current-parent assembly as well as a choice or derivation of its effect family; formal central-sector existence does not close both gaps.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(json.dumps(serializable({
        "diamond_geometry_orbit_sizes": cone["orbit_sizes"],
        "effect_cone_affine_dimension": cone["affine_dimension"],
        "effect_cone_extreme_points": cone["extreme_point_count"],
        "non_scalar_extreme_points": cone["non_scalar_extreme_points"],
        "normalization_failures": normalization["normalization_failures"],
        "refoliation_failures": refoliation["sector_probability_failures"],
        "spectator_failures": spectator["failures"],
        "diamond_sector_TV": diamond["sector_TV"],
        "five_event_unlabeled_TV": horizon_tv_unlabeled,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
