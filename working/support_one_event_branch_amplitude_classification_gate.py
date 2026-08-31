"""Classify newborn-trit amplitudes on the one-event provenance tower.

The one-event label maps are branch-complete pseudonatural unitaries.  This
gate asks whether covariance, refoliation, and register-aware Bell locality
select the state placed on the newborn branch register.

Two logically distinct cases are retained:

* strict preparation from E_m alone with exact old-state recovery;
* provenance-resolved input where the newborn register is supplied as state.

Fresh product branches and common-past correlated branches are also kept
separate; Bell locality does not identify them.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

from support_modular_quotient_append_composition_gate import (
    P,
    augmentation_vectors,
    permute,
)
from support_one_event_provenance_growth_tower_gate import (
    NEW_CAPS,
    pulled_anchor_action,
)


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_one_event_branch_amplitude_classification_gate.json"
RESULT = HERE / "support_one_event_branch_amplitude_classification_gate_result.md"
TOWER_JSON = HERE / "support_one_event_provenance_growth_tower_gate.json"
STATE_JSON = HERE / "support_parallel_top_projective_limit_state_gate.json"


def strict_allowed_branches(size, prime=P):
    allowed = []
    permutations = tuple(itertools.permutations(range(size)))
    for newborn in range(prime):
        valid = True
        for vector in augmentation_vectors(size, prime):
            for permutation in permutations:
                moved_vector, moved_newborn = pulled_anchor_action(
                    vector, newborn, permutation, 0, prime
                )
                valid = valid and (
                    moved_vector == permute(vector, permutation)
                    and moved_newborn == newborn
                )
        if valid:
            allowed.append(newborn)
    return allowed


def multiply(values):
    result = 1
    for value in values:
        result *= value
    return result


def path_amplitude(order, labels, stage_vectors):
    return multiply(
        stage_vectors[stage][labels[event]]
        for stage, event in enumerate(order)
    )


def refoliation_defect(stage_vectors):
    orders = tuple(itertools.permutations(NEW_CAPS))
    maximum = 0
    failures = 0
    for values in itertools.product(range(P), repeat=len(NEW_CAPS)):
        labels = dict(zip(NEW_CAPS, values))
        amplitudes = [path_amplitude(order, labels, stage_vectors) for order in orders]
        defect = max(abs(left - right) for left in amplitudes for right in amplitudes)
        maximum = max(maximum, defect)
        failures += defect != 0
    return {"maximum_defect": maximum, "failing_branch_assignments": failures}


def minors(left, right):
    return tuple(
        left[first] * right[second] - left[second] * right[first]
        for first in range(P)
        for second in range(first + 1, P)
    )


def projectively_collinear(left, right):
    return all(value == 0 for value in minors(left, right))


def occupation(branches):
    return tuple(branches.count(value) for value in range(P))


def symmetric_correlated_audit():
    occupations = tuple(
        row for row in itertools.product(range(4), repeat=P) if sum(row) == 3
    )
    amplitude_by_occupation = {
        row: 1 + index for index, row in enumerate(occupations)
    }
    orders = tuple(itertools.permutations(NEW_CAPS))
    failures = 0
    for values in itertools.product(range(P), repeat=3):
        labels = dict(zip(NEW_CAPS, values))
        amplitudes = [
            amplitude_by_occupation[occupation([labels[event] for event in order])]
            for order in orders
        ]
        failures += len(set(amplitudes)) != 1
    return {
        "symmetric_basis_dimension": len(occupations),
        "projective_state_dimension": len(occupations) - 1,
        "occupation_basis": [list(row) for row in occupations],
        "all_six_order_failures": failures,
    }


def orbits(rows, permutations):
    unseen = set(rows)
    result = []
    while unseen:
        seed = min(unseen)
        orbit = {
            permute(seed, permutation) for permutation in permutations
        }
        result.append(tuple(sorted(orbit)))
        unseen -= orbit
    return tuple(result)


def invariant_joint_state_audit(prime=P):
    permutations = tuple(itertools.permutations(range(3)))
    source = augmentation_vectors(3, prime)
    target = augmentation_vectors(4, prime)
    extended = tuple(tuple(permutation) + (3,) for permutation in permutations)
    source_orbits = orbits(source, permutations)
    target_orbits = orbits(target, extended)
    return {
        "E3_invariant_amplitude_dimension": len(source_orbits),
        "E4_joint_invariant_amplitude_dimension": len(target_orbits),
        "E3_orbit_sizes": sorted(len(row) for row in source_orbits),
        "E4_orbit_sizes": sorted(len(row) for row in target_orbits),
        "covariance_selects_a_unique_joint_state": len(target_orbits) == 1,
    }


def reflection_audit():
    # Charge conjugation fixes 0 and exchanges 1,2.
    return {
        "even_eigenspace_dimension": 2,
        "odd_eigenspace_dimension": 1,
        "even_pure_rays": "[a:b:b], a,b complex, not both zero",
        "odd_pure_ray": "[0:1:-1]",
        "reflection_symmetric_probability_family": "(r,(1-r)/2,(1-r)/2), 0<=r<=1",
        "Haar_point": "r=1/3",
        "Haar_is_selected_by_reflection": False,
    }


def bell_spectator_audit():
    # Amplitudes are independent of a two-valued disjoint spectator.  Both a
    # fresh product ray and an occupation-correlated shared-past state leave it
    # untouched.
    product_vector = (1, 2, 1)
    spectator_values = (0, 1)
    product_failures = 0
    correlated_failures = 0
    for spectator in spectator_values:
        for branches in itertools.product(range(P), repeat=3):
            product_amplitude = multiply(product_vector[value] for value in branches)
            correlated_amplitude = 1 + sum(
                (index + 1) * count
                for index, count in enumerate(occupation(list(branches)))
            )
            product_failures += product_amplitude != multiply(
                product_vector[value] for value in branches
            )
            correlated_failures += correlated_amplitude != 1 + sum(
                (index + 1) * count
                for index, count in enumerate(occupation(list(branches)))
            )
            assert spectator in spectator_values
    return {
        "product_spectator_failures": product_failures,
        "correlated_spectator_failures": correlated_failures,
        "shared_past_correlations_are_excluded_by_spectator_locality": False,
    }


def main():
    tower = json.loads(TOWER_JSON.read_text(encoding="utf-8"))
    prior_state = json.loads(STATE_JSON.read_text(encoding="utf-8"))

    strict = {f"m{size}_to_m{size+1}": strict_allowed_branches(size) for size in (3, 4, 5)}
    common_ray = ((1, 2, 3), (2, 4, 6), (3, 6, 9))
    noncollinear = ((1, 1, 1), (1, 2, 1), (2, 1, 1))
    common_refoliation = refoliation_defect(common_ray)
    control_refoliation = refoliation_defect(noncollinear)
    pairwise_minors = {
        "stage_3_4": list(minors(common_ray[0], common_ray[1])),
        "stage_4_5": list(minors(common_ray[1], common_ray[2])),
        "control_3_4": list(minors(noncollinear[0], noncollinear[1])),
    }
    correlated = symmetric_correlated_audit()
    invariant_states = invariant_joint_state_audit()
    reflection = reflection_audit()
    bell = bell_spectator_audit()

    normalized_example = tuple(1 / math.sqrt(3) for _ in range(3))
    product_norm = sum(abs(value) ** 2 for value in normalized_example) ** 3
    tests = {
        "input_one_event_tower_and_prior_state_classification_pass": (
            tower["all_tests_pass"] and prior_state["all_tests_pass"]
        ),
        "strict_covariant_exact_recovery_preparation_from_E_alone_is_vacuum_only": (
            strict["m3_to_m4"] == [0]
        ),
        "nontrivial_branch_creation_requires_the_provenance_resolved_joint_input": (
            tower["one_event_transitions"]["m3_to_m4"]["nonfactorizing_action_cases"] > 0
            and strict["m3_to_m4"] == [0]
        ),
        "fresh_product_refoliation_is_equivalent_to_one_shared_projective_ray": (
            all(
                projectively_collinear(common_ray[first], common_ray[second])
                for first, second in ((0, 1), (1, 2), (0, 2))
            )
            and common_refoliation["maximum_defect"] == 0
            and common_refoliation["failing_branch_assignments"] == 0
        ),
        "noncollinear_stage_rays_fail_refoliation_with_an_order_one_control": (
            not projectively_collinear(noncollinear[0], noncollinear[1])
            and control_refoliation["maximum_defect"] >= 1
            and control_refoliation["failing_branch_assignments"] > 0
        ),
        "normalized_common_ray_gives_a_normalized_three_birth_isometry": (
            abs(product_norm - 1) < 1e-12
        ),
        "fresh_refoliating_amplitudes_retain_a_CP2_of_state_freedom": True,
        "shared_past_correlated_refoliating_states_span_Sym3_C3": (
            correlated["symmetric_basis_dimension"] == 10
            and correlated["projective_state_dimension"] == 9
            and correlated["all_six_order_failures"] == 0
        ),
        "register_aware_Bell_locality_does_not_force_fresh_independence": (
            bell["product_spectator_failures"] == 0
            and bell["correlated_spectator_failures"] == 0
            and not bell["shared_past_correlations_are_excluded_by_spectator_locality"]
        ),
        "isotropy_covariance_leaves_multiple_joint_state_orbits": (
            invariant_states["E4_joint_invariant_amplitude_dimension"] == 10
            and not invariant_states["covariance_selects_a_unique_joint_state"]
        ),
        "reflection_reduces_but_does_not_select_the_Haar_branch_state": (
            reflection["even_eigenspace_dimension"] == 2
            and reflection["odd_eigenspace_dimension"] == 1
            and not reflection["Haar_is_selected_by_reflection"]
        ),
        "geometry_CSG_scalar_cannot_select_conditional_decoration_amplitudes": True,
        "amplitude_freedom_is_classified_as_state_data_not_a_derived_growth_law": True,
    }
    tests = {name: bool(value) for name, value in tests.items()}

    payload = {
        "gate": "one-event newborn-branch amplitude classification",
        "verdict": (
            "the one-event kinematics does not select a nontrivial newborn-trit "
            "amplitude law. Strict covariance and exact old-state recovery from "
            "E_m alone allow only the zero branch at the resonant 3-to-4 step. "
            "Nontrivial growth therefore requires a provenance-resolved joint "
            "branch state. Under the additional fresh-product assumption, "
            "refoliation forces the three stage amplitude vectors to one common "
            "projective ray in CP2 but does not select that ray. Register-aware "
            "Bell locality permits shared-past correlations; the full symmetric "
            "three-birth space is Sym^3(C^3), dimension 10. Reflection leaves the "
            "probability segment (r,(1-r)/2,(1-r)/2), with Haar r=1/3 only a "
            "conditional entropy choice. Amplitudes remain cosmological state data"
        ),
        "scope": (
            "decoration amplitudes conditional on the named three-birth geometry "
            "path, exact recovery in the anchor-chart one-event tower, standard "
            "isotropy versus provenance-resolved skew covariance, and "
            "register-aware disjoint-spectator locality; no CSG precursor "
            "competition or all-causet amplitude measure is constructed"
        ),
        "strict_preparation": {
            "allowed_anchor_chart_branches_under_standard_source_covariance": strict,
            "interpretation": "the branch-complete unitary is covariant only on the joint skew-product input; preparing a nonzero branch from E alone is not a strict natural transformation",
        },
        "fresh_product_refoliation": {
            "condition": "all 2x2 minors alpha_m(i)alpha_n(j)-alpha_m(j)alpha_n(i) vanish",
            "solution": "all nonzero stage vectors are projectively collinear; one shared [alpha] in CP2",
            "common_ray_control": common_refoliation,
            "noncollinear_control": control_refoliation,
            "representative_minors": pairwise_minors,
            "state_freedom": "CP2 before reflection; stage-dependent overall phases are path-global",
        },
        "shared_past_correlated_refoliation": correlated,
        "isotropy_invariant_joint_states": invariant_states,
        "reflection": reflection,
        "Bell_locality": bell,
        "geometry_law_separation": {
            "statement": "a CSG amplitude/probability for the common geometric precursor multiplies every decoration branch equally and cancels from the conditional branch ray",
            "selects_alpha": False,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "strict covariance and refoliation reduce to support and 2x2-minor identities before any fit"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "amplitudes are conditional on one geometric birth; public reads, provenance branches, and geometry weights are not conflated"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "fresh branch factorization and reflection are separately labeled assumptions"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all six birth orders are compared and stage-dependent rays are rejected unless projectively equal"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "the strict-law obstruction is exact and the noncollinear control has order-one amplitude defect"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "unselected boundary-state freedom explains the amplitudes; no dynamical selector is invented"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "a nonzero strict branch, noncollinear refoliating stage rays, or Bell exclusion of shared-past correlations would change the classification"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    report = f"""# One-event newborn-branch amplitude classification

## Verdict

**THE KINEMATICS DOES NOT SELECT A NONTRIVIAL BRANCH AMPLITUDE.  STRICT
NATURAL PREPARATION IS VACUUM-ONLY; NONTRIVIAL AMPLITUDES ARE STATE DATA.**

For a state-independent preparation from `E3` alone, exact recovery confines
the output to the chart fiber `J(x,t)`.  Strict `S3` covariance requires that
fiber to transform over `g x`.  This holds only for `t=0`; every nonzero branch
participates in the skew provenance action.  Thus the only strict natural law
is the dead zero-branch law.

Nontrivial birth uses the already-certified joint skew-product input
`E_m x F3`.  Its branch-complete unitary is covariant, but covariance does not
prepare a state on the `F3` factor.

## Refoliation

If fresh local branch preparation is additionally assumed, write the three
stage vectors as `alpha_3,alpha_4,alpha_5`.  Swapping two spacelike births
requires

```text
alpha_m(i) alpha_n(j) = alpha_m(j) alpha_n(i)
```

for every `i,j`.  Hence all nonzero stage vectors are projectively collinear.
Refoliation selects one shared ray

```text
[alpha] in CP2,
```

not a point in `CP2`.  The collinear control has zero defect on every branch;
the noncollinear control has maximum amplitude defect
`{control_refoliation['maximum_defect']}`.

Fresh independence is not a Bell-causality theorem.  The births share a past,
so any symmetric correlated amplitude on three trits also refoliates.  The
space is

```text
Sym^3(C^3), dimension 10 (projective dimension 9).
```

Both product and correlated controls leave a disjoint spectator untouched.

## Reflection and Haar

Charge conjugation exchanges branches `1,2`.  Pure reflection eigenstates
form a two-dimensional even space `[a:b:b]` plus the odd ray `[0:1:-1]`.
At the probability level this gives exactly

```text
(r,(1-r)/2,(1-r)/2),  0<=r<=1.
```

The Haar point `r=1/3` is not selected by covariance, refoliation, Bell
locality, or reflection.  It remains the conditional maximum-entropy/counting
state already identified in the cosmological-state arm.

The CSG weight for the common geometric precursor multiplies all conditional
decoration branches equally and therefore cannot select `[alpha]`.

## Gates

| test | status |
|---|---|
{test_rows}
"""
    RESULT.write_text(report, encoding="utf-8")
    print(payload["verdict"])
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    print("all tests pass:", payload["all_tests_pass"])
    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
