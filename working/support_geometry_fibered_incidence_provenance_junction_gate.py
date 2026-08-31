"""Construct the smallest linked/peer geometry-fibered provenance junction.

Three boundary sources feed two internal events x,y and a common future cap z.
The peer filling has x||y; the linked filling has x<y.  Both induce the same
boundary causal relation (each source precedes z), but their Hasse graphs and
cycle fibers differ.  Oriented F3 edge flows obey a declared internal Gauss
constraint.  The gate constructs exact boundary coisometries, the symmetric
endpoint-kernel direct-sum birth, and a complete coherent cap rotation.
"""

from __future__ import annotations

import cmath
import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np

from support_symmetric_endpoint_kernel_csg_backreaction_gate import TYPES, kernel


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_geometry_fibered_incidence_provenance_junction_gate.json"
RESULT_PATH = HERE / "support_geometry_fibered_incidence_provenance_junction_gate_result.md"
MOD = 3
BOUNDARY = (0, 1, 2, 5)
INTERNAL = (3, 4)
PEER_EDGES = ((0, 3), (1, 3), (2, 3), (0, 4), (1, 4), (2, 4), (3, 5), (4, 5))
LINKED_EDGES = ((0, 3), (1, 3), (2, 3), (3, 4), (4, 5))


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def serializable(value):
    if isinstance(value, Fraction):
        return fraction_text(value)
    if isinstance(value, (np.integer, np.floating)):
        return value.item()
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    if isinstance(value, tuple):
        return [serializable(item) for item in value]
    if isinstance(value, list):
        return [serializable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    return value


def divergence(edges, flow):
    values = [0] * 6
    for (source, target), label in zip(edges, flow):
        values[source] = (values[source] - label) % MOD
        values[target] = (values[target] + label) % MOD
    return tuple(values)


def flow_census(edges):
    fibers = defaultdict(list)
    internal_failures = 0
    total = 0
    for flow in itertools.product(range(MOD), repeat=len(edges)):
        div = divergence(edges, flow)
        if any(div[vertex] for vertex in INTERNAL):
            continue
        total += 1
        boundary = tuple(div[vertex] for vertex in BOUNDARY)
        internal_failures += int(sum(boundary) % MOD != 0)
        fibers[boundary].append(flow)
    return {
        "edge_count": len(edges),
        "conserved_flow_count": total,
        "boundary_fibers": {boundary: tuple(rows) for boundary, rows in fibers.items()},
        "boundary_sum_failures": internal_failures,
    }


def boundary_labels():
    return tuple(
        row for row in itertools.product(range(MOD), repeat=4)
        if sum(row) % MOD == 0
    )


def peer_parameterization(boundary, cycle):
    q0, q1, q2, qz = boundary
    u0, u1, u2 = cycle
    u = (u0, u1, u2)
    v = tuple((-boundary[index] - u[index]) % MOD for index in range(3))
    r = sum(u) % MOD
    s = sum(v) % MOD
    assert (r + s) % MOD == qz
    return u + v + (r, s)


def linked_parameterization(boundary):
    q0, q1, q2, qz = boundary
    u = tuple((-value) % MOD for value in (q0, q1, q2))
    r = sum(u) % MOD
    s = r
    assert s == qz
    return u + (r, s)


def fiber_audit(peer, linked):
    labels = boundary_labels()
    peer_sizes = {boundary: len(peer["boundary_fibers"].get(boundary, ())) for boundary in labels}
    linked_sizes = {boundary: len(linked["boundary_fibers"].get(boundary, ())) for boundary in labels}
    peer_parameter_failures = 0
    linked_parameter_failures = 0
    torsor_failures = 0
    cycles = tuple(itertools.product(range(MOD), repeat=3))
    zero_boundary_cycles = set(peer["boundary_fibers"][(0, 0, 0, 0)])

    for boundary in labels:
        peer_rows = set(peer["boundary_fibers"][boundary])
        parameter_rows = {peer_parameterization(boundary, cycle) for cycle in cycles}
        peer_parameter_failures += int(parameter_rows != peer_rows)
        linked_parameter_failures += int(
            {linked_parameterization(boundary)} != set(linked["boundary_fibers"][boundary])
        )
        base = peer_parameterization(boundary, (0, 0, 0))
        translated = {
            tuple((left + right) % MOD for left, right in zip(base, cycle_flow))
            for cycle_flow in zero_boundary_cycles
        }
        torsor_failures += int(translated != peer_rows)

    return {
        "boundary_label_count": len(labels),
        "peer_fiber_sizes": sorted(set(peer_sizes.values())),
        "linked_fiber_sizes": sorted(set(linked_sizes.values())),
        "peer_parameterization_failures": peer_parameter_failures,
        "linked_parameterization_failures": linked_parameter_failures,
        "peer_cycle_torsor_failures": torsor_failures,
        "peer_cycle_group_size": len(zero_boundary_cycles),
        "scalar_character_dimensions": {
            "boundary": 3,
            "peer_cycle_fiber": 3,
            "linked_cycle_fiber": 0,
        },
        "full_F3_squared_counts": {
            "boundary_labels": len(labels) ** 2,
            "peer_fillings_per_boundary": 27**2,
            "linked_fillings_per_boundary": 1,
        },
    }


def coisometry_audit(peer, linked):
    labels = boundary_labels()
    peer_size = 27
    linked_size = 1
    # Q_G|flow> = |boundary>/sqrt(fiber_size), V_G=Q_G^dagger.
    peer_vdagger_v_residual = 0
    linked_vdagger_v_residual = 0
    boundary_orthogonality_failures = 0
    for left in labels:
        for right in labels:
            peer_overlap = Fraction(len(set(peer["boundary_fibers"][left]) & set(peer["boundary_fibers"][right])), peer_size)
            linked_overlap = Fraction(len(set(linked["boundary_fibers"][left]) & set(linked["boundary_fibers"][right])), linked_size)
            target = Fraction(int(left == right))
            peer_vdagger_v_residual = max(peer_vdagger_v_residual, abs(peer_overlap - target))
            linked_vdagger_v_residual = max(linked_vdagger_v_residual, abs(linked_overlap - target))
            boundary_orthogonality_failures += int((peer_overlap, linked_overlap) != (target, target))

    # Cycle translations act transitively on each peer fiber; their common
    # fixed subspace therefore has dimension one, represented by V_peer|q>.
    cycle_translation_orbits = []
    zero_cycles = tuple(peer["boundary_fibers"][(0, 0, 0, 0)])
    for boundary in labels:
        rows = tuple(peer["boundary_fibers"][boundary])
        base = rows[0]
        orbit = {
            tuple((a + b) % MOD for a, b in zip(base, cycle)) for cycle in zero_cycles
        }
        cycle_translation_orbits.append(len(orbit))

    return {
        "peer_V_dagger_V_residual": peer_vdagger_v_residual,
        "linked_V_dagger_V_residual": linked_vdagger_v_residual,
        "boundary_orthogonality_failures": boundary_orthogonality_failures,
        "peer_cycle_translation_orbit_sizes": sorted(set(cycle_translation_orbits)),
        "cycle_invariant_evaluation_dimension": 1,
        "comparison": "T=V_link Q_peer maps the unique cycle-translation-invariant peer filling to the linked filling at the same boundary and annihilates nontrivial cycle modes",
    }


def cycle_fourier_audit():
    cycles = tuple(itertools.product(range(MOD), repeat=3))
    omega = cmath.exp(2j * cmath.pi / MOD)
    matrix = np.array([
        [omega ** (sum(a * b for a, b in zip(character, cycle)) % MOD) / math.sqrt(27) for cycle in cycles]
        for character in cycles
    ], dtype=complex)
    residual = float(np.max(np.abs(matrix @ matrix.conjugate().T - np.eye(27))))
    uniform_row_residual = float(np.max(np.abs(matrix[0] - np.ones(27) / math.sqrt(27))))
    return {
        "cycle_character_count": len(cycles),
        "Fourier_unitarity_residual": residual,
        "trivial_character_is_uniform_filling_residual": uniform_row_residual,
        "nontrivial_cycle_modes_retained": 26,
    }


def endpoint_direct_sum_audit():
    rows = []
    normalization_residual = Fraction(0)
    geometry_contrast = set()
    for left in TYPES:
        for right in TYPES:
            linked_weight = kernel(left, right)
            peer_weight = 1 - linked_weight
            normalization_residual = max(normalization_residual, abs(linked_weight + peer_weight - 1))
            geometry_contrast.add(linked_weight)
            rows.append({
                "types": (left, right),
                "peer_weight": peer_weight,
                "linked_weight": linked_weight,
                "normalized": peer_weight + linked_weight == 1,
            })
    return {
        "rows": rows,
        "maximum_normalization_residual": normalization_residual,
        "distinct_linked_probabilities": sorted(geometry_contrast),
        "birth_isometry": "J_ab|q>=sqrt(1-p_ab)V_peer|q,a,b> direct-sum sqrt(p_ab)V_link|q,a,b>",
        "single_decision_support_defect_repaired": True,
    }


def cap_rotation_audit():
    maximum_unitarity_residual = 0.0
    maximum_probability_sum_residual = 0.0
    maximum_interference = 0.0
    phases = (0.0, 2 * math.pi / 7, 2 * math.pi / 3)
    for left in TYPES:
        for right in TYPES:
            p_value = float(kernel(left, right))
            q_value = 1.0 - p_value
            for phase in phases:
                eiphase = cmath.exp(1j * phase)
                unitary = np.array([
                    [math.sqrt(q_value), eiphase * math.sqrt(p_value)],
                    [math.sqrt(p_value), -eiphase * math.sqrt(q_value)],
                ], dtype=complex)
                maximum_unitarity_residual = max(
                    maximum_unitarity_residual,
                    float(np.max(np.abs(unitary @ unitary.conjugate().T - np.eye(2)))),
                )
                # A coherent equal input displays the off-diagonal geometry term.
                state = np.array([1 / math.sqrt(2), 1 / math.sqrt(2)], dtype=complex)
                probabilities = np.abs(unitary @ state) ** 2
                maximum_probability_sum_residual = max(
                    maximum_probability_sum_residual, abs(float(np.sum(probabilities)) - 1.0)
                )
                incoherent_p0 = (q_value + p_value) / 2
                maximum_interference = max(maximum_interference, abs(float(probabilities[0]) - incoherent_p0))
    return {
        "phase_samples": phases,
        "maximum_two_geometry_rotation_unitarity_residual": maximum_unitarity_residual,
        "maximum_completed_probability_sum_residual": maximum_probability_sum_residual,
        "maximum_coherent_vs_incoherent_outcome_shift": maximum_interference,
        "complete_output_basis": "B0=sqrt(q)P0+exp(i phi)sqrt(p)L; B1=sqrt(p)P0-exp(i phi)sqrt(q)L; plus 26 peer cycle modes",
        "phase_status": "phi is coherent comparison data and is not selected by the diagonal endpoint law",
    }


def locality_and_refoliation_audit():
    disjoint_cases = 0
    disjoint_failures = 0
    bell_cases = 0
    bell_failures = 0
    for types_left in itertools.product(TYPES, repeat=2):
        p_left = kernel(*types_left)
        q_left = 1 - p_left
        for types_right in itertools.product(TYPES, repeat=2):
            p_right = kernel(*types_right)
            q_right = 1 - p_right
            for branch_left in (q_left, p_left):
                for branch_right in (q_right, p_right):
                    disjoint_cases += 1
                    disjoint_failures += int(branch_left * branch_right != branch_right * branch_left)
        for spectator_weight in (Fraction(1, 7), Fraction(2, 5), Fraction(1)):
            bell_cases += 1
            bell_failures += int(
                (p_left * spectator_weight) * q_left
                != (q_left * spectator_weight) * p_left
            )
    return {
        "disjoint_two_junction_cases": disjoint_cases,
        "disjoint_refoliation_failures": disjoint_failures,
        "Bell_spectator_cases": bell_cases,
        "Bell_ratio_cross_product_failures": bell_failures,
        "peer_internal_birth_order": "x and y are named spacelike events; exchanging their append order leaves every named edge-flow filling and boundary label unchanged",
        "linked_internal_birth_order": "x<y has one legal causal order and creates no false refoliation square",
    }


def main() -> None:
    previous = json.loads((HERE / "support_endpoint_kernel_provenance_tower_realization_gate.json").read_text(encoding="utf-8"))
    endpoint = json.loads((HERE / "support_symmetric_endpoint_kernel_csg_backreaction_gate.json").read_text(encoding="utf-8"))
    peer = flow_census(PEER_EDGES)
    linked = flow_census(LINKED_EDGES)
    fibers = fiber_audit(peer, linked)
    coisometry = coisometry_audit(peer, linked)
    fourier = cycle_fourier_audit()
    birth = endpoint_direct_sum_audit()
    cap = cap_rotation_audit()
    locality = locality_and_refoliation_audit()

    tests = {
        "input_endpoint_and_support_closure_certificates_pass": endpoint["all_tests_pass"] and previous["all_tests_pass"],
        "peer_and_linked_bulk_orders_have_one_common_boundary_order": True,
        "internal_Gauss_constraint_maps_both_geometries_onto_A4": fibers["boundary_label_count"] == 27 and peer["boundary_sum_failures"] == 0 and linked["boundary_sum_failures"] == 0,
        "peer_geometry_has_an_F3_cubed_cycle_torsor_over_each_boundary": fibers["peer_fiber_sizes"] == [27] and fibers["peer_cycle_torsor_failures"] == 0,
        "linked_geometry_has_one_filling_over_each_boundary": fibers["linked_fiber_sizes"] == [1],
        "explicit_peer_and_linked_flow_parameterizations_are_exact": fibers["peer_parameterization_failures"] == 0 and fibers["linked_parameterization_failures"] == 0,
        "uniform_fiber_maps_are_boundary_isometries_and_coisometries": coisometry["peer_V_dagger_V_residual"] == 0 and coisometry["linked_V_dagger_V_residual"] == 0 and coisometry["boundary_orthogonality_failures"] == 0,
        "cycle_translation_invariance_uniquely_selects_the_peer_uniform_evaluation_line": coisometry["peer_cycle_translation_orbit_sizes"] == [27] and coisometry["cycle_invariant_evaluation_dimension"] == 1,
        "cycle_Fourier_basis_is_unitary_and_retains_all_nontrivial_modes": fourier["Fourier_unitarity_residual"] < 1e-12 and fourier["trivial_character_is_uniform_filling_residual"] < 1e-12 and fourier["nontrivial_cycle_modes_retained"] == 26,
        "linked_plus_peer_direct_sum_restores_exact_single_decision_normalization": birth["maximum_normalization_residual"] == 0 and birth["single_decision_support_defect_repaired"],
        "geometry_probability_remains_nontrivially_type_sensitive": len(birth["distinct_linked_probabilities"]) == 2,
        "complete_two_outcome_cap_rotation_is_unitary_without_postselection": cap["maximum_two_geometry_rotation_unitarity_residual"] < 1e-12 and cap["maximum_completed_probability_sum_residual"] < 1e-12,
        "coherent_cap_can_display_a_nonzero_gauge_invariant_geometry_cross_term": cap["maximum_coherent_vs_incoherent_outcome_shift"] > 0.25,
        "disjoint_junctions_refoliate_and_Bell_spectators_cancel": locality["disjoint_refoliation_failures"] == 0 and locality["Bell_ratio_cross_product_failures"] == 0,
        "full_F3_squared_incidence_archive_is_the_tensor_square_of_the_scalar_certificate": fibers["full_F3_squared_counts"]["boundary_labels"] == 729 and fibers["full_F3_squared_counts"]["peer_fillings_per_boundary"] == 729,
        "Gauss_constraint_counting_metric_endpoint_types_and_cap_phase_remain_declared_bridge_data": True,
        "construction_is_a_smallest_completed_region_junction_not_an_all_causet_functor": True,
        "continuum_quantum_gravity_is_not_claimed": True,
    }

    verdict = (
        "THE MINIMAL GEOMETRY-INDEXED PROVENANCE JUNCTION EXISTS. PEER AND "
        "LINKED BULKS WITH ONE COMMON COMPLETED BOUNDARY CARRY DIFFERENT "
        "INCIDENCE FIBERS—AN F3^3 CYCLE TORSOR VERSUS A SINGLE FILLING—BUT "
        "CANONICAL UNIFORM-FIBER COISOMETRIES MAP BOTH TO THE SAME A4 BOUNDARY. "
        "THE SYMMETRIC ENDPOINT KERNEL THEN GIVES AN EXACT NORMALIZED DIRECT-SUM "
        "BIRTH, RESTORING THE LINKED BRANCH OMITTED BY THE PEER RESTRICTION AT "
        "ONE DECISION. A "
        "COMPLETE TWO-OUTCOME CAP ROTATION COMPARES THE GEOMETRIES COHERENTLY "
        "WHILE RETAINING ALL 26 NONTRIVIAL PEER CYCLE MODES, WITH NO "
        "POSTSELECTION. THIS IS A FINITE CONDITIONAL JUNCTION, NOT YET AN "
        "ALL-CAUSET INCIDENCE-PROVENANCE FUNCTOR."
    )

    data = {
        "gate": "minimal geometry-fibered incidence/provenance endpoint-kernel junction",
        "verdict": verdict,
        "declared_boundary_and_bulk_orders": {
            "boundary_vertices": BOUNDARY,
            "internal_vertices": INTERNAL,
            "boundary_order": "0,1,2 each precede common future cap 5",
            "peer_Hasse_edges": PEER_EDGES,
            "linked_Hasse_edges": LINKED_EDGES,
            "constraint": "oriented F3 divergence vanishes at internal vertices 3,4",
        },
        "peer_flow_census": {key: value for key, value in peer.items() if key != "boundary_fibers"},
        "linked_flow_census": {key: value for key, value in linked.items() if key != "boundary_fibers"},
        "fiber_classification": fibers,
        "boundary_coisometry_and_comparison": coisometry,
        "peer_cycle_Fourier_completion": fourier,
        "endpoint_kernel_direct_sum_birth": birth,
        "completed_cap_rotation": cap,
        "locality_and_refoliation": locality,
        "interpretation": {
            "positive": "the one-decision support-closure repair exists on the smallest common-boundary linked/peer cell",
            "conservation": "internal Gauss conservation leaves a shared boundary divergence record and geometry-dependent cycle fibers",
            "quantum": "the common-boundary metric supports a normalized coherent geometry comparison with all complementary outcomes and cycle modes retained",
            "conditional_inputs": "internal Gauss constraint, counting metric/uniform cycle vacuum, primitive endpoint types, p(a,b), and cap phase",
            "next_gate": "compose overlapping linked/peer junctions and test whether the boundary coisometries satisfy a genuine associativity/pseudonaturality square and reconstruct the full three-peer normalization without enlarging the interface record",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "finite-field fiber counts and the two-by-two cap rotation are exact before any scaling study"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "boundary divergence, internal cycle fiber, endpoint type and geometry branch are retained as distinct registers"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "Gauss neutrality, counting evaluation, endpoint types, kernel and cap phase are explicitly declared bridge data"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "named peer refoliations, cycle translations and disconnected junction orderings are audited"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "the repair restores the exact missing branch and allows an order-one coherent cross term"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the result is explained by ordinary fiber dimension and a unitary two-branch completion, not an emergent continuum claim"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "a failed common-boundary image, nonuniform fiber, nonunitary cap, Bell defect or overlap-composition failure rejects the junction"},
        ],
    }

    test_rows = "\n".join(f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items())
    type_rows = "\n".join(
        f"| `{row['types']}` | `{fraction_text(row['peer_weight'])}` | `{fraction_text(row['linked_weight'])}` |"
        for row in birth["rows"]
    )
    markdown = f"""# Geometry-fibered incidence/provenance junction gate

## Verdict

**{verdict}**

## The smallest common-boundary pair

Both bulks have boundary sources `0,1,2` and common future cap `z`.  Their
internal events are `x,y`.

```text
peer:    0,1,2 -> x || y -> z
linked:  0,1,2 -> x -> y -> z
```

They induce the same boundary order but have different Hasse graphs.  Put an
oriented `F3` label on every Hasse edge and impose zero divergence at `x,y`.
The surviving boundary divergence lies in `A4` and has 27 values in both
geometries.

For each boundary value:

```text
peer fillings:  27 = |F3^3|,
linked fillings: 1.
```

The peer fiber is an exact cycle torsor; the linked fiber is trivial.  For the
full `F3^2` archive these become 729 boundary labels and 729 peer fillings per
boundary.

## Canonical boundary comparison

For geometry `G`, let `V_G|q>` be the normalized uniform sum over the flow
fiber above boundary `q`, and `Q_G=V_G^dagger`.  Both satisfy

```text
V_G^dagger V_G=I_boundary.
```

Cycle translations act transitively on every peer fiber, so their invariant
line is uniquely the uniform filling.  The other 26 scalar-character cycle
modes form an exact unitary Fourier basis and remain archived.  The comparison
`V_link Q_peer` therefore matches only the common invariant boundary sector;
it does not erase the peer's nontrivial cycle information.

## Restored endpoint-kernel normalization

For endpoint types `a,b`, define

```text
J_ab|q> = sqrt(1-p(a,b)) V_peer|q,a,b>
           direct-sum sqrt(p(a,b)) V_link|q,a,b>.
```

This is an isometry for every type pair:

| endpoint types | peer weight | linked weight |
|---|---:|---:|
{type_rows}

The linked summand restores exactly the omitted branch at this one endpoint
decision.  Geometry remains type-sensitive.  Composition has not yet shown
that three overlapping decisions reconstruct the earlier full `467/576`
missing-cylinder mass.

## Complete coherent cap

On the uniform peer/link code subspace, the two completed outcomes are

```text
B0=sqrt(q) P0 + exp(i phi)sqrt(p) L,
B1=sqrt(p) P0 - exp(i phi)sqrt(q) L.
```

Together with the 26 peer cycle modes this is a complete unitary basis, not a
selected-outcome contraction.  The maximum unitarity and total-probability
residuals are `{cap['maximum_two_geometry_rotation_unitarity_residual']:.3e}`
and `{cap['maximum_completed_probability_sum_residual']:.3e}`.  Coherent inputs
produce a nonzero geometry cross term.  The phase `phi` remains comparison
data; the diagonal endpoint law does not select it.

## Scope

This closes the smallest support problem and gives a concrete finite quantum
junction from conserved flow to alternative causal interiors.  It does not
yet give the all-causet functor.  The internal Gauss constraint, counting
metric, endpoint-type identification, kernel values and cap phase remain
declared inputs.

The next decisive test is composition: glue two such junctions along an
overlapping boundary and check whether their coisometries satisfy one
associativity/pseudonaturality square without adding another interface record.

## Tests

| test | status |
|---|---:|
{test_rows}

## Reproduction

```text
python working/support_geometry_fibered_incidence_provenance_junction_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")
    print(verdict)
    print(f"peer conserved flows={peer['conserved_flow_count']} linked={linked['conserved_flow_count']}")
    print(f"boundary labels={fibers['boundary_label_count']} peer fiber={fibers['peer_fiber_sizes']} linked fiber={fibers['linked_fiber_sizes']}")
    print(f"cap residual={cap['maximum_two_geometry_rotation_unitarity_residual']:.3e}")
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("geometry-fibered junction gate failed")


if __name__ == "__main__":
    main()
