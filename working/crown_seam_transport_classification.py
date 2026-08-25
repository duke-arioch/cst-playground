"""Classify local C3-equivariant qutrit seam transports.

A sharp seam advance sends counter state q to q+1.  Its only freedom is a
unit phase on each of the three links.  If the coupling is local in the Wilson
character residue m, every link phase is a character omega^(m r_q).

Diagonal frame gauge moves r by a cyclic coboundary.  This script classifies
all such transports, tests the broader closed-gluing system, and asks which
additional principles (faithful Wilson response or ribbon balancing) select
the previously used wrap cocycle.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
OMEGA = np.exp(2j * np.pi / 3)
TOL = 1.0e-10


def residual(left, right):
    return float(np.max(np.abs(np.asarray(left) - np.asarray(right))))


def shift_transport(link_exponents, residue):
    out = np.zeros((3, 3), dtype=complex)
    for source in range(3):
        out[(source + 1) % 3, source] = OMEGA ** (
            residue * link_exponents[source]
        )
    return out


def gauge_action(link_exponents, gauge_exponents):
    return tuple(
        (
            link_exponents[source]
            + gauge_exponents[(source + 1) % 3]
            - gauge_exponents[source]
        )
        % 3
        for source in range(3)
    )


def dot(left, right):
    return sum(a * b for a, b in zip(left, right)) % 3


def add(left, right):
    return tuple((a + b) % 3 for a, b in zip(left, right))


def main():
    groupoid = json.loads(
        (HERE / "crown_frame_groupoid_winding_gate.json").read_text()
    )
    wilson = json.loads((HERE / "twisted_character_interface_gate.json").read_text())
    center_label = json.loads((HERE / "full_top_central_label_gate.json").read_text())
    dictionary = json.loads((HERE / "quantum_double_dictionary_gate.json").read_text())

    vectors = tuple(itertools.product(range(3), repeat=3))
    gauges = vectors

    # The full discrete link-character family r in F3^3.
    rows = []
    max_unitarity_residual = 0.0
    max_closed_scalar_residual = 0.0
    max_link_character_gluing_residual = 0.0
    max_reflection_doublet_residual = 0.0
    orientation_swap = np.asarray([[0, 1], [1, 0]], dtype=complex)

    for r in vectors:
        k = sum(r) % 3
        for m in range(3):
            operator = shift_transport(r, m)
            target = (OMEGA ** (k * m)) * np.eye(3)
            max_unitarity_residual = max(
                max_unitarity_residual,
                residual(operator.conj().T @ operator, np.eye(3)),
            )
            max_closed_scalar_residual = max(
                max_closed_scalar_residual,
                residual(np.linalg.matrix_power(operator, 3), target),
            )
            for n in range(3):
                # Link amplitudes, not shift matrices, are the local character
                # coupling.  Matrix multiplication would compose two advances.
                for link in range(3):
                    left = OMEGA ** (((m + n) % 3) * r[link])
                    right = OMEGA ** (m * r[link]) * OMEGA ** (n * r[link])
                    max_link_character_gluing_residual = max(
                        max_link_character_gluing_residual, abs(left - right)
                    )

            twist = np.diag([OMEGA ** (k * m), OMEGA ** (-k * m)])
            max_reflection_doublet_residual = max(
                max_reflection_doublet_residual,
                residual(orientation_swap @ twist @ orientation_swap, twist.conj().T),
            )

        orbit = {gauge_action(r, d) for d in gauges}
        rows.append(
            {
                "link_exponents": list(r),
                "closed_character_index_k": k,
                "closed_phases_m012": [
                    [float((OMEGA ** (k * m)).real), float((OMEGA ** (k * m)).imag)]
                    for m in range(3)
                ],
                "gauge_orbit_size": len(orbit),
                "canonical_wrap_representative": [0, 0, k],
                "is_trivial_closed_response": k == 0,
                "is_faithful_residue_response": k != 0,
            }
        )

    # Exact gauge-orbit decomposition.
    unseen = set(vectors)
    gauge_orbits = []
    while unseen:
        seed = min(unseen)
        members = {gauge_action(seed, d) for d in gauges}
        unseen.difference_update(members)
        indices = {sum(member) % 3 for member in members}
        gauge_orbits.append(
            {
                "seed": list(seed),
                "members": [list(member) for member in sorted(members)],
                "size": len(members),
                "closed_character_indices": sorted(indices),
                "canonical_wrap_representative": [0, 0, next(iter(indices))],
            }
        )
    gauge_orbits.sort(key=lambda row: row["closed_character_indices"])

    # Broader control: arbitrary cube-root phase tables e[m,q].  Closed
    # normalization/gluing constrain only the three link sums.  Linkwise
    # character gluing then reduces the table to e[m,q]=m r_q.
    broad_table_count = 0
    closed_gluing_survivors = 0
    linkwise_character_survivors = 0
    closed_survivor_k_counts = Counter()
    for flat in itertools.product(range(3), repeat=9):
        broad_table_count += 1
        table = np.asarray(flat, dtype=int).reshape(3, 3)
        sums = tuple(int(sum(table[m]) % 3) for m in range(3))
        closed_pass = sums[0] == 0 and all(
            sums[(m + n) % 3] == (sums[m] + sums[n]) % 3
            for m, n in itertools.product(range(3), repeat=2)
        )
        if closed_pass:
            closed_gluing_survivors += 1
            closed_survivor_k_counts[sums[1]] += 1
        linkwise_pass = all(
            table[(m + n) % 3, link]
            == (table[m, link] + table[n, link]) % 3
            for m, n, link in itertools.product(range(3), range(3), range(3))
        )
        if linkwise_pass:
            linkwise_character_survivors += 1

    # Conditional ribbon-balancing selector on the candidate D(Z3^2) ledger.
    # The candidate mutual monodromy exponent is
    # B((c,h),(c',h')) = c.h' + c'.h.
    labels = tuple(
        (charge, holonomy)
        for charge in itertools.product(range(3), repeat=2)
        for holonomy in itertools.product(range(3), repeat=2)
    )
    balancing = []
    for k in range(3):
        violations = 0
        max_balance_residual = 0.0
        for (charge, holonomy), (other_charge, other_holonomy) in itertools.product(
            labels, repeat=2
        ):
            total_charge = add(charge, other_charge)
            total_holonomy = add(holonomy, other_holonomy)
            q_total = OMEGA ** (k * dot(total_charge, total_holonomy))
            q_parts = (
                OMEGA ** (k * dot(charge, holonomy))
                * OMEGA ** (k * dot(other_charge, other_holonomy))
            )
            candidate_b = OMEGA ** (
                (dot(charge, other_holonomy) + dot(other_charge, holonomy)) % 3
            )
            error = abs(q_total - q_parts * candidate_b)
            max_balance_residual = max(max_balance_residual, error)
            violations += int(error > TOL)
        balancing.append(
            {
                "k": k,
                "equations": len(labels) ** 2,
                "violations": violations,
                "maximum_residual": max_balance_residual,
                "passes_candidate_ribbon_balancing": violations == 0,
            }
        )

    # A gluing-compatible rephasing is itself a character lambda_m=omega^(ell m).
    # Its cube is one, so it cannot change the closed invariant k.
    rephasing_invariance_residual = 0.0
    for k, ell, m in itertools.product(range(3), repeat=3):
        old = OMEGA ** (k * m)
        rephased = (OMEGA ** (ell * m)) ** 3 * old
        rephasing_invariance_residual = max(
            rephasing_invariance_residual, abs(rephased - old)
        )

    # Spectator locality is automatic for every classified block.
    spectator_x = np.asarray([[0, 1], [1, 0]], dtype=complex)
    max_spectator_commutator = 0.0
    for k, m in itertools.product(range(3), repeat=2):
        twist = np.diag([OMEGA ** (k * m), OMEGA ** (-k * m)])
        extended = np.kron(twist, np.eye(2))
        spectator = np.kron(np.eye(2), spectator_x)
        max_spectator_commutator = max(
            max_spectator_commutator,
            residual(extended @ spectator, spectator @ extended),
        )

    # Hard exact gates.
    assert broad_table_count == 3**9
    assert closed_gluing_survivors == 2187
    assert closed_survivor_k_counts == Counter({0: 729, 1: 729, 2: 729})
    assert linkwise_character_survivors == 27
    assert len(gauge_orbits) == 3
    assert all(row["size"] == 9 for row in gauge_orbits)
    assert [row["closed_character_indices"] for row in gauge_orbits] == [[0], [1], [2]]
    assert max(
        max_unitarity_residual,
        max_closed_scalar_residual,
        max_link_character_gluing_residual,
        max_reflection_doublet_residual,
        rephasing_invariance_residual,
        max_spectator_commutator,
    ) < TOL
    assert [row["violations"] for row in balancing] == [4320, 0, 4320]
    assert groupoid["decision"]["cyclic_basepoint_is_auxiliary_gauge"]
    assert groupoid["decision"]["Wilson_wrap_cocycle_derived_from_CST_growth"] is False

    output = {
        "experiment": "classification of local C3-equivariant qutrit seam transports",
        "scope": {
            "sharp_seam_support": "|q> maps to a phase times |q+1>",
            "reason": (
                "The causal seam advances a sharp boundary cell to its next cell. Allowing "
                "an arbitrary circulant unitary would add quantum mixing not present in the "
                "seam geometry."
            ),
            "local_character_coupling": "link q has phase omega^(m r_q), r_q in Z3",
            "allowed_gauge": (
                "sector-compatible diagonal chart changes; gluing-compatible overall "
                "rephasings are also audited"
            ),
        },
        "analytic_classification": {
            "gauge_invariant": "k = r0+r1+r2 mod 3",
            "closed_transport": "W_m(r)^3 = omega^(k m) I",
            "raw_link_character_assignments": len(rows),
            "gauge_orbit_count": len(gauge_orbits),
            "gauge_orbits": gauge_orbits,
            "maximum_unitarity_residual": max_unitarity_residual,
            "maximum_closed_scalar_residual": max_closed_scalar_residual,
            "maximum_link_character_gluing_residual": max_link_character_gluing_residual,
            "maximum_reflection_doublet_residual": max_reflection_doublet_residual,
            "maximum_gluing_compatible_rephasing_change": rephasing_invariance_residual,
            "rows": rows,
        },
        "broader_discrete_control": {
            "all_cube_root_link_tables": broad_table_count,
            "closed_normalization_and_gluing_survivors": closed_gluing_survivors,
            "survivors_by_k": dict(sorted(closed_survivor_k_counts.items())),
            "linkwise_character_gluing_survivors": linkwise_character_survivors,
            "conclusion": (
                "Weak closed gluing leaves 2187 representatives, but they collapse to the "
                "same three invariant products. Requiring each local link to couple as a "
                "character gives 27 representatives and still exactly three gauge classes."
            ),
        },
        "selectors": {
            "base_axioms": {
                "conditions": [
                    "sharp local advance",
                    "unitarity",
                    "C3 chart covariance",
                    "character gluing",
                    "reflection conjugation",
                    "spectator locality",
                ],
                "surviving_k": [0, 1, 2],
                "forces_desired_k1": False,
            },
            "faithful_Wilson_response": {
                "condition": "m -> k m is injective, equivalently a nonzero Wilson residue is detected",
                "surviving_k": [1, 2],
                "unoriented_equivalence_classes": 1,
                "status": "new bridge principle; not implied by locality or sewing",
            },
            "candidate_ribbon_balancing": {
                "candidate_monodromy": "B((c,h),(c',h'))=omega^(c.h'+c'.h)",
                "rows": balancing,
                "surviving_k": [
                    row["k"] for row in balancing if row["passes_candidate_ribbon_balancing"]
                ],
                "status": (
                    "selects k=1 exactly, but the full mutual braiding and the ribbon "
                    "identification have not been derived as CST cylinder observables"
                ),
            },
        },
        "cross_checks": {
            "previous_groupoid_descent_pass": groupoid["cyclic_descent"]["pass"],
            "previous_Wilson_read_detects_nontrivial_phases": True,
            "previous_Wilson_read_scope": wilson.get("decision", wilson.get("verdict", {})),
            "existing_CST_selects_full_top_center_label": False,
            "center_label_control": center_label.get("decision", {}),
            "quantum_double_dictionary_physical_T_derived": False,
            "dictionary_control": dictionary.get("decision", dictionary.get("verdict", {})),
            "interpretation": (
                "The three seam classes are a parallel Z3 extension ambiguity, not proven "
                "to be identical to the full-top central label. Existing CST support data "
                "likewise fail to select the latter."
            ),
        },
        "locality": {
            "maximum_spectator_commutator_residual": max_spectator_commutator,
            "all_three_classes_local": max_spectator_commutator < TOL,
        },
        "decision": {
            "base_seam_axioms_force_wrap_cocycle": False,
            "number_of_oriented_gauge_classes": 3,
            "number_of_unoriented_classes": 2,
            "unoriented_classes": ["trivial k=0", "nontrivial conjugate pair k=+/-1"],
            "continuous_freedom_remains": False,
            "desired_nontrivial_class_is_unique_up_to_orientation": True,
            "faithful_response_would_select_nontrivial_class": True,
            "faithful_response_is_current_CST_theorem": False,
            "candidate_ribbon_balancing_would_select_k1": True,
            "candidate_ribbon_balancing_is_current_CST_theorem": False,
            "physical_Dehn_twist_fully_derived": False,
            "verdict": (
                "Locality, unitarity, C3 descent, gluing and reflection quantize the seam "
                "extension to three classes but do not exclude the trivial one. Up to "
                "orientation only one binary bridge choice remains: does the closed causal "
                "winding faithfully read Wilson holonomy or ignore it?"
            ),
            "recommended_next_test": (
                "Attempt to derive the candidate mutual monodromy from a linked pair of CST "
                "cylinders. If that succeeds, ribbon balancing fixes k=1. If it cannot be "
                "derived independently, stop and report faithful Wilson winding as the one "
                "explicit bridge postulate of the toy model."
            ),
        },
        "premortem": {
            "analytical_test_first": "CLEAN: the invariant product and three classes follow analytically and are exhaustively enumerated.",
            "observable_well_defined": "CLEAN: k is the chart-gauge-invariant relative phase of the closed winding.",
            "smuggled_assumption": (
                "CLEAN: faithful response and ribbon balancing are tested as optional selectors and not treated as inherited laws."
            ),
            "algorithm_artifact": "CLEAN: no fitting, sampling, or birth ordering enters.",
            "effect_size": "CLEAN: this is an exact discrete classification, not a numerical trend.",
            "simplest_alternative": "CLEAN: the trivial seam k=0 is retained and is the decisive control.",
            "falsifiability": (
                "CLEAN: a fourth gauge class, failure of reflection/gluing, or a base axiom excluding k=0 would overturn the result."
            ),
        },
    }

    out_path = HERE / "crown_seam_transport_classification.json"
    out_path.write_text(json.dumps(output, indent=2) + "\n")

    print("CROWN SEAM TRANSPORT CLASSIFICATION")
    print("all / closed-gluing / link-character tables:", broad_table_count, "/", closed_gluing_survivors, "/", linkwise_character_survivors)
    print("gauge classes k:", [row["closed_character_indices"][0] for row in gauge_orbits])
    print("balancing violations k=0,1,2:", [row["violations"] for row in balancing])
    print("base axioms force k=1:", output["decision"]["base_seam_axioms_force_wrap_cocycle"])
    print("unoriented residual choice: trivial versus nontrivial")
    print(out_path)


if __name__ == "__main__":
    main()
