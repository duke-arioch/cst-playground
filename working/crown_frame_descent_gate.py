"""Incidence-faithfulness and overlap-descent gate for the crown frame.

The certified product representative M27 has classical basis Z3^3.  This
script distinguishes four predicates that are easy to conflate:

* faithfulness of the full S3 action;
* faithfulness of the incidence derivative modulo global colour translation;
* existence of coherent overlap transitions;
* freeness, equivalently unique pointwise overlap descent.

Only the last predicate selects the six proper colourings.  The census also
tests the equivalent nowhere-zero boundary-incidence condition and records
whether either condition was already a dynamical postulate.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
MOD = 3


def act(permutation, colouring):
    """Act by a permutation mapping old positions to new positions."""
    out = [None] * 3
    for old, new in enumerate(permutation):
        out[new] = colouring[old]
    return tuple(out)


def compose(after, before):
    """Composition whose action is after(before(x))."""
    return tuple(after[before[i]] for i in range(3))


def stabilizer(group, colouring):
    return tuple(g for g in group if act(g, colouring) == colouring)


def orbit(group, colouring):
    return tuple(sorted({act(g, colouring) for g in group}))


def transitions(group, source, target):
    return tuple(g for g in group if act(g, source) == target)


def incidence(colouring):
    a, b, c = colouring
    return ((b - a) % MOD, (c - b) % MOD, (a - c) % MOD)


def translate(colouring, amount):
    return tuple((x + amount) % MOD for x in colouring)


def discriminant(colouring):
    value = 1
    for i in range(3):
        for j in range(i + 1, 3):
            value = (value * (colouring[i] - colouring[j]) ** 2) % MOD
    return value


def main():
    prior = json.loads((HERE / "crown_archive_frame_winding_gate.json").read_text())
    compensator = json.loads(
        (HERE / "full_holonomy_orientation_compensator_gate.json").read_text()
    )

    group = tuple(itertools.permutations(range(3)))
    identity = (0, 1, 2)
    colourings = tuple(itertools.product(range(3), repeat=3))
    proper = tuple(x for x in colourings if len(set(x)) == 3)
    zero_sum = tuple(x for x in colourings if sum(x) % MOD == 0)
    nowhere_zero = tuple(x for x in colourings if all(d != 0 for d in incidence(x)))
    injective = tuple(x for x in colourings if len(set(x)) == 3)

    unseen = set(colourings)
    orbits = []
    while unseen:
        seed = min(unseen)
        members = orbit(group, seed)
        unseen.difference_update(members)
        stab = stabilizer(group, seed)
        kernel = tuple(
            g for g in group if all(act(g, member) == member for member in members)
        )

        transition_counts = []
        coherent_triple_counts = []
        for source in members:
            for target in members:
                transition_counts.append(len(transitions(group, source, target)))
            for middle in members:
                for target in members:
                    count = 0
                    for g_sm in transitions(group, source, middle):
                        for g_mt in transitions(group, middle, target):
                            g_st = compose(g_mt, g_sm)
                            if g_st in transitions(group, source, target):
                                count += 1
                    coherent_triple_counts.append(count)

        row = {
            "seed": list(seed),
            "members": [list(x) for x in members],
            "orbit_size": len(members),
            "stabilizer_size": len(stab),
            "action_kernel_size": len(kernel),
            "action_is_faithful": len(kernel) == 1,
            "action_is_free": len(stab) == 1,
            "transition_count_range": [min(transition_counts), max(transition_counts)],
            "coherent_transition_triple_count_range": [
                min(coherent_triple_counts),
                max(coherent_triple_counts),
            ],
            "ordinary_coherent_descent_exists": min(coherent_triple_counts) > 0,
            "unique_pointwise_descent": max(coherent_triple_counts) == 1,
            "colour_multiplicity_type": sorted(Counter(seed).values(), reverse=True),
        }
        orbits.append(row)

    orbits.sort(key=lambda row: (row["orbit_size"], row["seed"]))
    free_orbits = [row for row in orbits if row["action_is_free"]]
    faithful_orbits = [row for row in orbits if row["action_is_faithful"]]
    coherent_orbits = [row for row in orbits if row["ordinary_coherent_descent_exists"]]
    unique_descent_orbits = [row for row in orbits if row["unique_pointwise_descent"]]

    # The cyclic boundary derivative is invariant under global colour shift.
    translation_orbits = []
    translation_unseen = set(colourings)
    while translation_unseen:
        seed = min(translation_unseen)
        members = tuple(sorted({translate(seed, t) for t in range(3)}))
        translation_unseen.difference_update(members)
        signatures = {incidence(x) for x in members}
        translation_orbits.append(
            {
                "members": [list(x) for x in members],
                "incidence_signature": list(next(iter(signatures))),
                "signature_constant": len(signatures) == 1,
            }
        )
    signature_counts = Counter(tuple(row["incidence_signature"]) for row in translation_orbits)
    derivative_faithful_mod_translation = (
        len(translation_orbits) == 9
        and len(signature_counts) == 9
        and all(count == 1 for count in signature_counts.values())
    )

    proper_signatures = Counter(incidence(x) for x in proper)
    disc_values = {x: discriminant(x) for x in colourings}
    discriminant_support = tuple(x for x, value in disc_values.items() if value == 1)

    prior_frames = {
        tuple(x) for x in prior["archive_frame_census"]["proper_frames"]
    }
    frame_agreement = prior_frames == set(proper)
    orientation_pair = {
        tuple(x)
        for x in compensator["causal_symmetry"]["selected_nonzero_character_pair"]
    }

    # Hard exact gates.
    assert len(group) == 6 and identity in group
    assert len(orbits) == 10
    assert Counter(row["orbit_size"] for row in orbits) == Counter({1: 3, 3: 6, 6: 1})
    assert len(free_orbits) == 1 and free_orbits[0]["orbit_size"] == 6
    assert set(tuple(x) for x in free_orbits[0]["members"]) == set(proper)
    assert len(faithful_orbits) == 7  # six size-three orbits plus the free orbit
    assert len(coherent_orbits) == 10
    assert len(unique_descent_orbits) == 1
    assert derivative_faithful_mod_translation
    assert set(nowhere_zero) == set(proper) == set(injective)
    assert set(discriminant_support) == set(proper)
    assert proper_signatures == Counter({(1, 1, 1): 3, (2, 2, 2): 3})
    assert len(zero_sum) == 9
    assert frame_agreement

    output = {
        "experiment": "crown incidence faithfulness and overlap descent gate",
        "setup": {
            "product_record_spectrum": "Z3^3",
            "record_count": len(colourings),
            "boundary_automorphism_group": "D3 = S3",
            "group_order": len(group),
            "scope": (
                "The product M27 representative is tested as a classical record spectrum. "
                "This does not assert that its tensor factorization is uniquely physical."
            ),
        },
        "S3_orbit_census": {
            "orbit_count": len(orbits),
            "orbit_size_multiplicities": dict(
                sorted(Counter(row["orbit_size"] for row in orbits).items())
            ),
            "orbits": orbits,
            "faithful_action_orbit_count": len(faithful_orbits),
            "free_action_orbit_count": len(free_orbits),
            "ordinary_coherent_descent_orbit_count": len(coherent_orbits),
            "unique_pointwise_descent_orbit_count": len(unique_descent_orbits),
            "unique_free_orbit": free_orbits[0],
        },
        "incidence_audit": {
            "derivative": "d(a,b,c)=(b-a,c-b,a-c)",
            "global_translation_kernel_size": 3,
            "translation_quotient_size": len(translation_orbits),
            "distinct_incidence_signatures": len(signature_counts),
            "derivative_is_faithful_mod_global_translation": derivative_faithful_mod_translation,
            "derivative_faithfulness_selects_frame": False,
            "nowhere_zero_incidence_state_count": len(nowhere_zero),
            "nowhere_zero_incidence_equals_proper_frame": set(nowhere_zero) == set(proper),
            "proper_frame_incidence_signatures": [
                {"signature": list(signature), "multiplicity": count}
                for signature, count in sorted(proper_signatures.items())
            ],
            "interpretation": (
                "The derivative already distinguishes all nine colourings modulo global "
                "translation, including the zero-incidence diagonal class. Faithfulness "
                "therefore does not select. Adding the inequality that every boundary "
                "incidence is nonzero selects the frame, but that is a new condition."
            ),
        },
        "coherence_audit": {
            "ordinary_overlap_coherence_selects_frame": False,
            "reason": (
                "Every S3 orbit admits coherent transition triples. Stabilizer sizes 6, 2, "
                "and 1 give respectively 36, 4, and 1 coherent choices for each ordered "
                "triple. Coherence is existence; it does not imply uniqueness."
            ),
            "unique_pointwise_descent_selects_frame": True,
            "unique_descent_is_equivalent_to_free_action": all(
                row["unique_pointwise_descent"] == row["action_is_free"] for row in orbits
            ),
            "unique_free_orbit_is_proper_frame": set(
                tuple(x) for x in unique_descent_orbits[0]["members"]
            )
            == set(proper),
            "status_of_uniqueness": (
                "Unique transition data are required if the boundary object is declared to "
                "be pointwise marked. They are not implied by the existing unmarked growth "
                "or ordinary sewing equations."
            ),
        },
        "projector_audit": {
            "proper_frame_rank": len(proper),
            "zero_sum_rank": len(zero_sum),
            "discriminant_formula": "Delta=prod_(i<j)(a_i-a_j)^2 over F3",
            "discriminant_support_equals_frame": set(discriminant_support) == set(proper),
            "linear_equalities_can_select_rank_6": False,
            "linear_cardinality_obstruction": (
                "A consistent affine-linear system over F3 has 3^k solutions; six is not a power of three."
            ),
            "nonlinearity_status": (
                "Delta is a canonical covariant three-body observable on the chosen product "
                "spectrum, but imposing Delta=1 as a hard growth constraint is new dynamics."
            ),
        },
        "cross_checks": {
            "agrees_with_previous_six_frames": frame_agreement,
            "frame_mod_global_translation_has_two_orientations": len(proper_signatures) == 2,
            "orientation_signatures": [list(x) for x in sorted(proper_signatures)],
            "existing_compensator_nonzero_character_pair": [
                list(x) for x in sorted(orientation_pair)
            ],
            "previous_twisted_carry_pass": prior["decision"][
                "twisted_qutrit_carry_is_exact_winding_lift"
            ],
        },
        "decision": {
            "incidence_faithfulness_forces_frame": False,
            "ordinary_overlap_coherence_forces_frame": False,
            "representation_faithfulness_forces_frame": False,
            "unique_pointwise_descent_forces_unique_rank6_torsor": True,
            "nowhere_zero_incidence_forces_same_rank6_torsor": True,
            "either_successful_condition_is_existing_dynamics": False,
            "dynamical_proper_colouring_projector_derived": False,
            "structural_boundary_frame_torsor_derived_conditionally": True,
            "recommended_reinterpretation": (
                "Treat the six frames as the canonical auxiliary S3 torsor of pointwise "
                "boundary identifications, not as a decoration state that growth must choose. "
                "Then quotient or sum over its basepoint. Only the orientation doublet remains "
                "physical; the prior twisted-carry phase is already independent of wrap location."
            ),
            "next_gate": (
                "Construct the frame-groupoid-averaged three-advance operator and test that "
                "all six auxiliary frames give the same physical Wilson winding, while "
                "reflection exchanges the conjugate orientation sectors."
            ),
        },
        "premortem": {
            "analytical_test_first": "CLEAN: the full problem is a 27-state exact census.",
            "observable_well_defined": (
                "CLEAN: stabilizers, transition multiplicities, incidence signatures, and freeness are intrinsic."
            ),
            "smuggled_assumption": (
                "CLEAN only because unique descent and nowhere-zero incidence are reported as conditional new requirements, not inherited laws."
            ),
            "algorithm_artifact": "CLEAN: no sampling, ordering, or optimization is used.",
            "effect_size": "CLEAN: orbit ranks and transition counts are exact integers.",
            "simplest_alternative": (
                "CLEAN: ordinary coherence and mere faithful actions are explicit controls and both fail to select."
            ),
            "falsifiability": (
                "CLEAN: a second free orbit, a nonproper free state, or exclusion by ordinary coherence would overturn the conclusion."
            ),
        },
    }

    out_path = HERE / "crown_frame_descent_gate.json"
    out_path.write_text(json.dumps(output, indent=2) + "\n")

    print("CROWN FRAME DESCENT GATE")
    print("S3 orbit sizes:", Counter(row["orbit_size"] for row in orbits))
    print("faithful / free orbits:", len(faithful_orbits), "/", len(free_orbits))
    print("coherent / unique-descent orbits:", len(coherent_orbits), "/", len(unique_descent_orbits))
    print("incidence quotient signatures:", len(signature_counts), "/", len(translation_orbits))
    print("nowhere-zero = proper:", set(nowhere_zero) == set(proper))
    print("dynamical projector derived:", output["decision"]["dynamical_proper_colouring_projector_derived"])
    print("auxiliary torsor conditional:", output["decision"]["structural_boundary_frame_torsor_derived_conditionally"])
    print(out_path)


if __name__ == "__main__":
    main()
