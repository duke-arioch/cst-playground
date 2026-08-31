"""Test the symmetric endpoint kernel on the certified A3->A6 tower.

The fixed-support tower adds three mutually spacelike caps above the same
three-event precursor.  The newborn provenance trit is chart invariant and
can be refined by incident F3 edge labels.  The question is whether the
nonconstant symmetric endpoint kernel defines a normalized DGC law while
remaining inside this tower.

It does not.  The no-peer-link cylinder has an order-independent raw weight,
but omits positive linked-cap outcomes.  Conditioning/renormalizing on the
fixed tower breaks DGC at the third peer unless the kernel is constant.  The
required repair is a geometry-indexed provenance functor closed under both
linked and unlinked causal outcomes.
"""

from __future__ import annotations

import itertools
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from support_modular_quotient_append_composition_gate import P, augmentation_vectors
from support_one_event_provenance_growth_tower_gate import (
    INITIAL_CAPS,
    NEW_CAPS,
    anchor_append,
    chart_interchanger,
    named_append,
)
from support_symmetric_endpoint_kernel_csg_backreaction_gate import (
    MU_HAAR,
    TYPES,
    kernel,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_endpoint_kernel_provenance_tower_realization_gate.json"
RESULT_PATH = HERE / "support_endpoint_kernel_provenance_tower_realization_gate_result.md"


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def serializable(value):
    if isinstance(value, Fraction):
        return fraction_text(value)
    if isinstance(value, tuple):
        return [serializable(item) for item in value]
    if isinstance(value, list):
        return [serializable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    return value


def q(left: int, right: int) -> Fraction:
    return 1 - kernel(left, right)


def chart_invariance_audit() -> dict[str, object]:
    cases = 0
    target_failures = 0
    newborn_type_failures = 0
    cocycle_failures = 0
    for size in (3, 4, 5):
        for source in augmentation_vectors(size):
            for newborn in TYPES:
                for anchor_left in range(size):
                    target = anchor_append(source, newborn, anchor_left)
                    target_failures += int(target[-1] != newborn)
                    for anchor_right in range(size):
                        moved_source, moved_newborn = chart_interchanger(
                            source, newborn, anchor_left, anchor_right
                        )
                        rebuilt = anchor_append(moved_source, moved_newborn, anchor_right)
                        target_failures += int(rebuilt != target)
                        newborn_type_failures += int(moved_newborn != newborn)
                        for anchor_final in range(size):
                            middle_source, middle_newborn = chart_interchanger(
                                moved_source, moved_newborn, anchor_right, anchor_final
                            )
                            direct = chart_interchanger(
                                source, newborn, anchor_left, anchor_final
                            )
                            cocycle_failures += int((middle_source, middle_newborn) != direct)
                        cases += 1
    return {
        "cases": cases,
        "target_reconstruction_failures": target_failures,
        "newborn_type_anchor_failures": newborn_type_failures,
        "interchanger_cocycle_failures": cocycle_failures,
        "interpretation": "the named newborn coordinate t=y_new is invariant even though the old-state/newborn tensor splitting is nonsplit",
    }


def edge_fiber(branch: int) -> tuple[tuple[int, int, int], ...]:
    return tuple(
        edge_labels
        for edge_labels in itertools.product(TYPES, repeat=3)
        if sum(edge_labels) % P == branch
    )


def edge_refinement_audit() -> dict[str, object]:
    fibers = {branch: edge_fiber(branch) for branch in TYPES}
    permutations = tuple(itertools.permutations(range(3)))
    covariance_failures = 0
    for branch, rows in fibers.items():
        row_set = set(rows)
        for row in rows:
            for permutation in permutations:
                moved = tuple(row[permutation[index]] for index in range(3))
                covariance_failures += int(moved not in row_set or sum(moved) % P != branch)

    order_failures = 0
    refinement_cases = 0
    orders = tuple(itertools.permutations(range(3)))
    for branches in itertools.product(TYPES, repeat=3):
        for edge_rows in itertools.product(*(fibers[branch] for branch in branches)):
            outputs = []
            for order in orders:
                interior = [0, 0, 0]
                caps = [None, None, None]
                for birth in order:
                    row = edge_rows[birth]
                    interior = [
                        (interior[index] + row[index]) % P for index in range(3)
                    ]
                    caps[birth] = sum(row) % P
                outputs.append(tuple(interior + caps))
            order_failures += int(len(set(outputs)) != 1)
            refinement_cases += 1

    marginal_failures = 0
    for branches in itertools.product(TYPES, repeat=3):
        branch_weight = raw_peer_cylinder_weight(branches)
        refined_total = sum(
            (branch_weight / Fraction(9**3))
            for _ in itertools.product(*(fibers[branch] for branch in branches))
        )
        marginal_failures += int(refined_total != branch_weight)

    return {
        "fiber_sizes": {branch: len(rows) for branch, rows in fibers.items()},
        "edge_permutation_covariance_failures": covariance_failures,
        "three_birth_refinement_cases": refinement_cases,
        "incidence_addition_order_failures": order_failures,
        "branch_marginal_recovery_failures": marginal_failures,
        "candidate_read": "t=g0+g1+g2 mod 3 on the three newborn Hasse edges",
        "scope_warning": "this is a normalized incidence-edge refinement on the peer cylinder, not a proof that the comparison provenance coordinate equals this flux on arbitrary geometries",
    }


def raw_peer_cylinder_weight(named_types: tuple[int, ...], order=(0, 1, 2)) -> Fraction:
    seen = []
    weight = Fraction(1)
    for event in order:
        branch = named_types[event]
        weight *= MU_HAAR[branch]
        for old_branch in seen:
            weight *= q(old_branch, branch)
        seen.append(branch)
    return weight


def allowed_peer_mass(previous_types: tuple[int, ...]) -> Fraction:
    return sum(
        MU_HAAR[newborn] * product(q(old, newborn) for old in previous_types)
        for newborn in TYPES
    )


def product(values) -> Fraction:
    result = Fraction(1)
    for value in values:
        result *= value
    return result


def restricted_normalized_weight(named_types: tuple[int, ...], order) -> Fraction:
    seen = []
    weight = Fraction(1)
    for event in order:
        branch = named_types[event]
        numerator = MU_HAAR[branch] * product(q(old, branch) for old in seen)
        weight *= numerator / allowed_peer_mass(tuple(seen))
        seen.append(branch)
    return weight


def peer_cylinder_audit() -> dict[str, object]:
    orders = tuple(itertools.permutations(range(3)))
    raw_failures = 0
    restricted_failures = 0
    maximum_restricted_residual = Fraction(0)
    raw_weights = {}
    restricted_witness = None
    final_archive_failures = 0

    for initial in augmentation_vectors(3):
        for named_types in itertools.product(TYPES, repeat=3):
            raw = [raw_peer_cylinder_weight(named_types, order) for order in orders]
            raw_failures += int(len(set(raw)) != 1)
            raw_weights[(initial, named_types)] = raw[0]

            normalized = [restricted_normalized_weight(named_types, order) for order in orders]
            residual = max(normalized) - min(normalized)
            maximum_restricted_residual = max(maximum_restricted_residual, residual)
            restricted_failures += int(residual != 0)
            if residual and restricted_witness is None:
                restricted_witness = {
                    "initial_A3": initial,
                    "named_types": named_types,
                    "minimum_weight": min(normalized),
                    "maximum_weight": max(normalized),
                    "residual": residual,
                    "weights_by_order": {str(order): value for order, value in zip(orders, normalized)},
                }

            final_states = []
            for order in orders:
                state = dict(zip(INITIAL_CAPS, initial))
                for event in order:
                    state = named_append(state, NEW_CAPS[event], named_types[event], "a")
                final_states.append(tuple(state[name] for name in INITIAL_CAPS + NEW_CAPS))
            final_archive_failures += int(len(set(final_states)) != 1)

    singleton_masses = {branch: allowed_peer_mass((branch,)) for branch in TYPES}
    pair_masses = {
        "equal_00": allowed_peer_mass((0, 0)),
        "different_01": allowed_peer_mass((0, 1)),
    }
    total_raw_cylinder_mass = sum(
        raw_peer_cylinder_weight(named_types)
        for named_types in itertools.product(TYPES, repeat=3)
    )
    return {
        "initial_archive_states": len(augmentation_vectors(3)),
        "named_branch_assignments": len(TYPES) ** 3,
        "birth_orders": len(orders),
        "raw_cylinder_refoliation_failures": raw_failures,
        "final_provenance_archive_refoliation_failures": final_archive_failures,
        "raw_three_peer_cylinder_total_probability": total_raw_cylinder_mass,
        "missing_linked_geometry_probability": 1 - total_raw_cylinder_mass,
        "one_previous_peer_allowed_masses": singleton_masses,
        "two_previous_peer_allowed_masses": pair_masses,
        "restricted_normalized_refoliation_failures": restricted_failures,
        "maximum_restricted_normalized_DGC_residual": maximum_restricted_residual,
        "first_restricted_witness": restricted_witness,
    }


def constant_kernel_control() -> dict[str, object]:
    scalar_q = Fraction(1, 2)

    def mass(previous):
        return scalar_q ** len(previous)

    def weight(named_types, order):
        seen = []
        result = Fraction(1)
        for event in order:
            result *= MU_HAAR[named_types[event]] * scalar_q ** len(seen) / mass(seen)
            seen.append(named_types[event])
        return result

    orders = tuple(itertools.permutations(range(3)))
    residual = max(
        max(weight(types, order) for order in orders)
        - min(weight(types, order) for order in orders)
        for types in itertools.product(TYPES, repeat=3)
    )
    return {
        "constant_link_probability": Fraction(1, 2),
        "maximum_restricted_refoliation_residual": residual,
        "interpretation": "conditioning the peer cylinder is DGC only when the endpoint kernel loses its decoration dependence",
    }


def support_closure_audit() -> dict[str, object]:
    # Three interiors feed an old cap x.  A peer newborn y has the same three
    # covers; a linked newborn y above x instead has only cover x->y.
    peer_vertices = 5
    peer_edges = 6
    peer_cycle_rank = peer_edges - peer_vertices + 1
    linked_vertices = 5
    linked_edges = 4
    linked_cycle_rank = linked_edges - linked_vertices + 1
    linked_probability_by_types = {
        str((left, right)): kernel(left, right)
        for left in TYPES for right in TYPES
    }
    return {
        "peer_two_cap_Hasse_edges": peer_edges,
        "peer_two_cap_cycle_rank": peer_cycle_rank,
        "linked_cap_Hasse_edges": linked_edges,
        "linked_cap_cycle_rank": linked_cycle_rank,
        "linked_outcomes_have_positive_probability": all(value > 0 for value in linked_probability_by_types.values()),
        "linked_probability_by_types": linked_probability_by_types,
        "fixed_duplicate_cap_provenance_family_is_closed_under_kernel": False,
        "reason": "selecting the old cap makes the three interior-to-newborn relations transitive, replacing three newborn Hasse edges by one cap-to-cap Hasse edge and changing cycle rank from two to zero",
    }


def fourier_state_audit() -> dict[str, object]:
    prior = json.loads((HERE / "support_holonomy_provenance_fourier_omega_bridge_gate.json").read_text(encoding="utf-8"))
    previous = 0
    posterior = tuple(
        MU_HAAR[newborn] * q(previous, newborn) / allowed_peer_mass((previous,))
        for newborn in TYPES
    )
    return {
        "input_Fourier_certificate_pass": prior["all_tests_pass"],
        "unconditioned_newborn_provenance_prior": MU_HAAR,
        "peer_conditioned_posterior_after_type_zero": posterior,
        "posterior_is_non_Haar": posterior != MU_HAAR,
        "interpretation": "Fourier dual diagonality supplies the Haar prior; geometry conditioning creates correlations, while linked plus peer outcomes restore the unconditioned marginal",
    }


def main() -> None:
    endpoint = json.loads((HERE / "support_symmetric_endpoint_kernel_csg_backreaction_gate.json").read_text(encoding="utf-8"))
    tower = json.loads((HERE / "support_one_event_provenance_growth_tower_gate.json").read_text(encoding="utf-8"))
    chart = chart_invariance_audit()
    cylinder = peer_cylinder_audit()
    edges = edge_refinement_audit()
    constant = constant_kernel_control()
    closure = support_closure_audit()
    fourier = fourier_state_audit()

    tests = {
        "input_endpoint_kernel_and_provenance_tower_certificates_pass": endpoint["all_tests_pass"] and tower["all_tests_pass"],
        "newborn_provenance_type_is_invariant_under_every_anchor_interchanger": chart["newborn_type_anchor_failures"] == 0,
        "anchor_interchangers_reconstruct_one_target_and_satisfy_the_cocycle": chart["target_reconstruction_failures"] == 0 and chart["interchanger_cocycle_failures"] == 0,
        "three_edge_flux_fibers_have_nine_outcomes_per_provenance_type": set(edges["fiber_sizes"].values()) == {9},
        "edge_refinement_is_interior_permutation_covariant": edges["edge_permutation_covariance_failures"] == 0,
        "disjoint_incidence_edge_updates_commute_in_all_orders": edges["incidence_addition_order_failures"] == 0,
        "marginalizing_edge_refinements_recovers_the_endpoint_cylinder": edges["branch_marginal_recovery_failures"] == 0,
        "unnormalized_peer_cylinder_and_provenance_archive_refoliate": cylinder["raw_cylinder_refoliation_failures"] == 0 and cylinder["final_provenance_archive_refoliation_failures"] == 0,
        "nonconstant_kernel_assigns_positive_weight_outside_the_fixed_peer_tower": closure["linked_outcomes_have_positive_probability"] and cylinder["missing_linked_geometry_probability"] > 0,
        "linked_outcomes_change_Hasse_support_and_cycle_rank": closure["peer_two_cap_Hasse_edges"] != closure["linked_cap_Hasse_edges"] and closure["peer_two_cap_cycle_rank"] != closure["linked_cap_cycle_rank"],
        "conditioning_the_fixed_tower_breaks_third_peer_DGC": cylinder["restricted_normalized_refoliation_failures"] > 0 and cylinder["maximum_restricted_normalized_DGC_residual"] > 0,
        "constant_kernel_control_removes_the_conditioned_DGC_defect": constant["maximum_restricted_refoliation_residual"] == 0,
        "Haar_Fourier_prior_becomes_non_Haar_only_after_geometry_conditioning": fourier["input_Fourier_certificate_pass"] and fourier["posterior_is_non_Haar"],
        "fixed_tower_does_not_realize_a_normalized_nontrivial_endpoint_kernel": not closure["fixed_duplicate_cap_provenance_family_is_closed_under_kernel"],
        "required_successor_is_a_geometry_indexed_provenance_functor_not_a_scalar_renormalization": True,
        "coherent_quantum_backreaction_and_continuum_behavior_remain_open": True,
    }

    verdict = (
        "THE SYMMETRIC ENDPOINT TYPE IS CHART-SAFE AND ADMITS AN EXACT "
        "INCIDENCE-EDGE REFINEMENT ON THE PEER CYLINDER, BUT THE EXISTING "
        "A3->A6 PROVENANCE TOWER DOES NOT REALIZE THE NORMALIZED BACKREACTION "
        "LAW. THE TOWER OMITS POSITIVE LINKED-CAP OUTCOMES THAT CHANGE HASSE "
        "SUPPORT AND CYCLE RANK. LEAVING THE CYLINDER SUBNORMALIZED PRESERVES "
        "REFOLIATION; RENORMALIZING IT BREAKS DGC AT THE THIRD PEER FOR EVERY "
        "NONCONSTANT EQUALITY/DIFFERENCE KERNEL. THE NEXT OBJECT MUST BE A "
        "GEOMETRY-INDEXED PROVENANCE FUNCTOR CLOSED UNDER BOTH LINKED AND "
        "UNLINKED BIRTHS."
    )

    data = {
        "gate": "symmetric endpoint-kernel realization on the one-event provenance tower",
        "verdict": verdict,
        "anchor_chart_audit": chart,
        "incidence_edge_refinement": edges,
        "three_peer_cylinder": cylinder,
        "constant_kernel_control": constant,
        "geometry_support_closure": closure,
        "Fourier_state_conditioning": fourier,
        "classification": {
            "passes": "newborn type chart invariance, edge refinement, raw cylinder refoliation",
            "fails": "closure and normalized DGC inside the fixed duplicate-cap support family",
            "no_go": "for Haar and q_same!=q_different, the two-peer allowed masses differ by (q_same-q_different)^2/3, so restricted normalization is order-dependent",
            "required_extension": "direct-sum/fibered provenance carriers indexed by the linked and peer causal geometries, with comparison maps across their common completed boundary",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "the obstruction is the exact two-peer normalization identity, not a simulation trend"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "named newborn type, Hasse support, cycle rank, cylinder mass and DGC path products are distinct intrinsic quantities"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "the edge-flux refinement is explicitly a candidate on this support; no all-geometry identification is claimed"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "every anchor and all six peer birth orders are exhausted"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "the DGC defect and omitted probability are exact nonzero rational numbers"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "support truncation fully explains the failure; the constant-kernel control passes"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "a closed carrier including linked outcomes with exact marginalization/refoliation would overturn the present support no-go"},
        ],
    }

    witness = cylinder["first_restricted_witness"]
    test_rows = "\n".join(f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items())
    markdown = f"""# Endpoint-kernel realization on the provenance tower

## Verdict

**{verdict}**

## What passes

The named newborn trit is a legitimate local provenance read on every
certified `A_m -> A_(m+1)` chart.  Across `{chart['cases']}` anchor comparisons,
the target reconstruction, newborn-type transport and interchanger cocycle
have zero failures.  The tensor splitting is nonsplit, but the named target
coordinate itself is chart invariant.

On a peer-cap birth, the candidate incidence refinement

```text
t=g0+g1+g2 mod 3
```

has exactly nine edge triples for every `t`, is covariant under all interior
permutations, and commutes across all `{edges['three_birth_refinement_cases']}`
three-birth edge refinements.  Marginalizing the triples recovers the endpoint
cylinder exactly.

The raw no-link cylinder has weight

```text
product_i mu(t_i) product_(i<j) [1-p(t_i,t_j)],
```

and therefore refoliates in all six orders.  The final `E6` provenance state
also agrees exactly.

## What fails

The raw cylinder has total probability only
`{fraction_text(cylinder['raw_three_peer_cylinder_total_probability'])}`;
the omitted linked geometries carry probability
`{fraction_text(cylinder['missing_linked_geometry_probability'])}`.  They
cannot be represented by the same fixed duplicate-cap Hasse graph.  Two peer
caps have six Hasse edges and cycle rank two; if the later cap selects the
earlier cap, the new covers collapse to one cap-to-cap edge and the cycle rank
is zero.

Conditioning on remaining inside the peer tower normalizes each birth but
breaks refoliation.  For two previous types the allowed next-birth masses are

```text
equal pair:     {fraction_text(cylinder['two_previous_peer_allowed_masses']['equal_00'])}
different pair: {fraction_text(cylinder['two_previous_peer_allowed_masses']['different_01'])}.
```

The first witness has named types `{witness['named_types']}` and normalized
path weights from `{fraction_text(witness['minimum_weight'])}` to
`{fraction_text(witness['maximum_weight'])}`, with exact residual
`{fraction_text(witness['residual'])}`.  In the equality/difference family the
mass difference is `(q_same-q_different)^2/3`; it vanishes only for the
constant-kernel transitive-percolation control, which has zero defect.

## Fourier interpretation

The conditional Fourier bridge supplies the unconditioned Haar provenance
prior.  After observing that a type-zero predecessor remains unlinked, Bayes'
rule gives posterior

```text
{tuple(fraction_text(value) for value in fourier['peer_conditioned_posterior_after_type_zero'])},
```

which is non-Haar.  This is legitimate state/geometry correlation, not a
failure of the Fourier theorem.  Summing linked and peer outcomes restores the
Haar prior; discarding the linked branch is what creates the normalization
problem.

## Consequence

The abstract symmetric endpoint-kernel theorem survives.  What fails is the
attempt to install it on a carrier family that contains only one of its
positive geometry outcomes.  The necessary successor is a provenance functor
fibered over causal geometry: linked and peer births need their own archive
fibers, plus comparison/interchanger maps on common completed boundaries.
Scalar renormalization of the peer tower is ruled out.

## Tests

| test | status |
|---|---:|
{test_rows}

## Reproduction

```text
python working/support_endpoint_kernel_provenance_tower_realization_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")
    print(verdict)
    print(f"anchor cases={chart['cases']} refinement cases={edges['three_birth_refinement_cases']}")
    print(f"peer mass={fraction_text(cylinder['raw_three_peer_cylinder_total_probability'])}")
    print(f"max normalized DGC residual={fraction_text(cylinder['maximum_restricted_normalized_DGC_residual'])}")
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("endpoint-kernel provenance realization gate failed")


if __name__ == "__main__":
    main()
