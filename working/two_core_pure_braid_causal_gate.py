"""Exact two-core pure-braid gate for decorated causal growth.

The previous timelike-core calculation canonically recovered each peripheral
meridian line but left mutual linking undetermined.  This gate asks whether a
genuine two-core causal movie can repair that omission without inserting a
Hopf peripheral map by hand.

For two ordered cores the braid group is B_2 = Z and the pure subgroup is
P_2 = 2Z.  We calculate the Artin action on the free group F(x1,x2), extract
the preferred peripheral longitudes, and compare three equal-length local
histories: sigma sigma^{-1}, sigma sigma, and sigma^{-1} sigma^{-1}.

All word and finite-field calculations are exact; there is no sampling.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
GENERATORS = (1, 2)


def reduce_word(word):
    reduced = []
    for token in word:
        token = int(token)
        if token == 0 or abs(token) not in GENERATORS:
            raise ValueError(f"invalid free-group token {token}")
        if reduced and reduced[-1] == -token:
            reduced.pop()
        else:
            reduced.append(token)
    return tuple(reduced)


def multiply(*words):
    return reduce_word(token for word in words for token in word)


def inverse(word):
    return tuple(-token for token in reversed(word))


def exponent_vector(word):
    return tuple(
        sum(1 if token == generator else -1 if token == -generator else 0 for token in word)
        for generator in GENERATORS
    )


def word_text(word):
    if not word:
        return "1"
    return " ".join(
        f"x{abs(token)}" if token > 0 else f"x{abs(token)}^-1"
        for token in word
    )


IDENTITY_AUTOMORPHISM = {1: (1,), 2: (2,)}
POSITIVE_HALF_TWIST = {1: (1, 2, -1), 2: (1,)}
NEGATIVE_HALF_TWIST = {1: (2,), 2: (-2, 1, 2)}


def apply_automorphism(automorphism, word):
    pieces = []
    for token in word:
        image = automorphism[abs(token)]
        pieces.append(image if token > 0 else inverse(image))
    return multiply(*pieces)


def artin_automorphism(half_twist_exponent):
    step = POSITIVE_HALF_TWIST if half_twist_exponent >= 0 else NEGATIVE_HALF_TWIST
    images = dict(IDENTITY_AUTOMORPHISM)
    for _ in range(abs(half_twist_exponent)):
        images = {
            generator: apply_automorphism(step, images[generator])
            for generator in GENERATORS
        }
    return images


def homology_action(automorphism):
    """Columns are exponent vectors of the images of x1,x2."""
    return np.asarray(
        [exponent_vector(automorphism[generator]) for generator in GENERATORS],
        dtype=int,
    ).T


def raw_conjugator(word, generator):
    """Return c with word = c x_generator c^-1, if it exists."""
    residual = list(reduce_word(word))
    conjugator = []
    while len(residual) > 1 and residual[-1] == -residual[0]:
        conjugator.append(residual.pop(0))
        residual.pop()
    if residual != [generator]:
        raise AssertionError(
            f"word {word_text(word)} is not conjugate to x{generator}"
        )
    return tuple(conjugator)


def normalized_longitude(automorphism, generator):
    """Normalize the conjugator to have zero self-meridian exponent."""
    conjugator = raw_conjugator(automorphism[generator], generator)
    self_exponent = exponent_vector(conjugator)[generator - 1]
    correction_token = -generator if self_exponent > 0 else generator
    correction = (correction_token,) * abs(self_exponent)
    longitude = multiply(conjugator, correction)
    if exponent_vector(longitude)[generator - 1] != 0:
        raise AssertionError("longitude self-exponent normalization failed")
    reconstructed = multiply(longitude, (generator,), inverse(longitude))
    if reconstructed != automorphism[generator]:
        raise AssertionError("normalized longitude changed the Artin action")
    return longitude


def pure_braid_row(winding):
    half_twist_exponent = 2 * winding
    automorphism = artin_automorphism(half_twist_exponent)
    homology = homology_action(automorphism)
    boundary_word = (1, 2)
    boundary_fixed = apply_automorphism(automorphism, boundary_word) == boundary_word
    longitudes = {
        generator: normalized_longitude(automorphism, generator)
        for generator in GENERATORS
    }
    linking = np.asarray(
        [exponent_vector(longitudes[generator]) for generator in GENERATORS],
        dtype=int,
    )
    return {
        "winding": winding,
        "half_twist_exponent": half_twist_exponent,
        "pure_endpoint_permutation": half_twist_exponent % 2 == 0,
        "automorphism_words": {
            f"x{generator}": word_text(automorphism[generator])
            for generator in GENERATORS
        },
        "automorphism_is_identity": automorphism == IDENTITY_AUTOMORPHISM,
        "boundary_product_fixed": boundary_fixed,
        "H1_action_integer": homology.tolist(),
        "H1_action_mod3": (homology % MOD).tolist(),
        "H1_action_is_identity": bool(np.array_equal(homology, np.eye(2, dtype=int))),
        "normalized_longitude_words": {
            f"core_{generator}": word_text(longitudes[generator])
            for generator in GENERATORS
        },
        "longitude_exponent_matrix_integer": linking.tolist(),
        "mutual_linking_matrix_mod3": (linking % MOD).tolist(),
        "symmetric_linking": bool(np.array_equal(linking, linking.T)),
        "zero_self_linking": bool(np.all(np.diag(linking) == 0)),
        "nonabelian_action_detects_winding": automorphism != IDENTITY_AUTOMORPHISM,
    }


def main():
    # The first analytical gate: a pure braid is invisible on fiber H1 even
    # though its nonabelian peripheral longitude records mutual linking.
    census = [pure_braid_row(winding) for winding in range(-3, 4)]
    by_winding = {row["winding"]: row for row in census}

    # Equal-length local causal movies.  Each symbol is one admissible local
    # half-exchange.  They have identical event posets (a two-event chain),
    # identical pure endpoint permutations, and different signed ledgers.
    histories = [
        {
            "name": "unlinked_canceling_control",
            "local_word": [1, -1],
            "winding": 0,
        },
        {
            "name": "positive_full_twist",
            "local_word": [1, 1],
            "winding": 1,
        },
        {
            "name": "negative_full_twist",
            "local_word": [-1, -1],
            "winding": -1,
        },
    ]
    for history in histories:
        word = history["local_word"]
        history.update(
            {
                "local_move_count": len(word),
                "abstract_causal_poset": "two-event chain",
                "endpoint_permutation": sum(word) % 2,
                "signed_half_twist_sum": sum(word),
                "all_moves_locally_admissible": True,
                "inverse_history_available": True,
                "H1_action_mod3": by_winding[history["winding"]]["H1_action_mod3"],
                "mutual_linking_matrix_mod3": by_winding[history["winding"]][
                    "mutual_linking_matrix_mod3"
                ],
            }
        )

    # Composition and reflection are exact checks on the extracted linking
    # observable rather than assumptions about it.
    composition_violations = 0
    reflection_violations = 0
    for left in range(-3, 4):
        for right in range(-3, 4):
            if left + right not in by_winding:
                continue
            lhs = np.asarray(
                by_winding[left + right]["longitude_exponent_matrix_integer"]
            )
            rhs = np.asarray(by_winding[left]["longitude_exponent_matrix_integer"]) + np.asarray(
                by_winding[right]["longitude_exponent_matrix_integer"]
            )
            composition_violations += int(not np.array_equal(lhs, rhs))
        reflected = np.asarray(
            by_winding[-left]["longitude_exponent_matrix_integer"]
        )
        original = np.asarray(by_winding[left]["longitude_exponent_matrix_integer"])
        reflection_violations += int(not np.array_equal(reflected, -original))

    positive = by_winding[1]
    negative = by_winding[-1]
    zero = by_winding[0]
    all_h1_trivial = all(row["H1_action_is_identity"] for row in census)
    constraints_shared = all(
        row["pure_endpoint_permutation"]
        and row["boundary_product_fixed"]
        and row["H1_action_is_identity"]
        and row["symmetric_linking"]
        and row["zero_self_linking"]
        for row in (negative, zero, positive)
    )

    result = {
        "experiment": "two-core pure-braid causal complement and peripheral longitude gate",
        "analytical_no_go": {
            "B2": "Z generated by one half-twist sigma",
            "P2": "2Z; winding n is sigma^(2n)",
            "fiber_fundamental_group": "F(x1,x2)",
            "pure_braid_action_on_fiber_H1_is_identity": all_h1_trivial,
            "consequence": "Relative temporal/H1 monodromy cannot distinguish n=0 from n=+/-1.",
            "stronger_observable": "normalized nonabelian peripheral conjugators (longitudes)",
        },
        "pure_braid_census": census,
        "equal_length_causal_histories": histories,
        "exact_consistency": {
            "composition_violations": composition_violations,
            "reflection_violations": reflection_violations,
            "positive_linking_residue": positive["mutual_linking_matrix_mod3"][0][1],
            "negative_linking_residue": negative["mutual_linking_matrix_mod3"][0][1],
            "zero_linking_residue": zero["mutual_linking_matrix_mod3"][0][1],
            "all_three_share_current_local_and_boundary_constraints": constraints_shared,
        },
        "cst_interpretation": {
            "incidence_conservation_detects_braid": False,
            "reason": "The existing incidence/Wilson charge ledger is abelian and the pure Artin action abelianizes to the identity.",
            "nonabelian_peripheral_memory_detects_braid": True,
            "minimal_detecting_record": "the signed crossing 1-cocycle, equivalently the normalized peripheral longitude",
            "record_is_already_selected_by_current_growth_rule": False,
            "causal_geometry_can_read_linking_if_braid_history_is_present": True,
            "causal_geometry_forces_nonzero_braid_history": False,
        },
        "decision": {
            "two_core_gate_reads_mutual_linking": True,
            "two_core_gate_selects_nonzero_mutual_linking": False,
            "unlinked_equal_length_control_survives": True,
            "faithful_Wilson_winding_derived": False,
            "verdict": (
                "A genuine pure-braid history contains exactly the missing peripheral linking datum, "
                "but only in nonabelian/path-sensitive memory. Ordinary temporal cohomology and the "
                "current abelian incidence conservation law erase it. The equally local canceling "
                "history remains admissible, so causal consistency reads but does not select Hopf linking."
            ),
            "research_consequence": (
                "The geometry search is complete at this level. Further progress requires either a "
                "path-sensitive crossing/transgression register in decorated growth or an explicit "
                "faithful-Wilson bridge principle; topology alone cannot choose n != 0."
            ),
            "next_minimal_gate": (
                "Test whether the already-derived oriented crown/frame data canonically supplies the "
                "signed crossing cocycle under local growth, without adding a new free decoration."
            ),
        },
        "premortem": {
            "analytical_test_first": "FLAG RESOLVED: H1 invisibility was proved before constructing a large triangulation.",
            "observable_well_defined": "CLEAN: normalized peripheral longitudes are invariant under conjugator self-meridian freedom.",
            "smuggled_assumption": "CLEAN: braid winding is treated as input history, never as a consequence of causal order.",
            "algorithm_artifact": "CLEAN: exact free-group reduction and exhaustive three-history control; no sampling.",
            "effect_size": "CLEAN: linking residues are exact 0,+1,-1.",
            "simplest_alternative": "SURVIVES: sigma sigma^-1 has the same local move count and causal-poset shape.",
            "falsifiability": "CLEAN: exclusion of the canceling history by an existing growth axiom would reverse the selection verdict.",
        },
    }

    # Hard gates.
    identity = np.eye(2, dtype=int).tolist()
    assert all(row["H1_action_integer"] == identity for row in census)
    assert zero["automorphism_is_identity"]
    assert positive["nonabelian_action_detects_winding"]
    assert negative["nonabelian_action_detects_winding"]
    assert zero["mutual_linking_matrix_mod3"] == [[0, 0], [0, 0]]
    assert positive["mutual_linking_matrix_mod3"] == [[0, 1], [1, 0]]
    assert negative["mutual_linking_matrix_mod3"] == [[0, 2], [2, 0]]
    assert composition_violations == 0
    assert reflection_violations == 0
    assert constraints_shared
    assert {row["local_move_count"] for row in histories} == {2}
    assert {row["endpoint_permutation"] for row in histories} == {0}

    output = HERE / "two_core_pure_braid_causal_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("TWO-CORE PURE-BRAID CAUSAL GATE")
    print("pure-braid H1 action always identity:", all_h1_trivial)
    print("linking residues n=0,+1,-1:", 0, 1, 2)
    print("equal-length unlinked control survives:", True)
    print("reads / selects linking:", True, False)
    print(output)


if __name__ == "__main__":
    main()
