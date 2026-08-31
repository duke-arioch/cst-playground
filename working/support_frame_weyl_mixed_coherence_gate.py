"""Mixed-coherence typing/classification gate for frame and Weyl archives.

The frame archive interchangers and the Weyl/associator package currently act
on different certified factors.  Tensoring them makes every mixed square close
for a trivial reason.  This gate asks whether the existing permutation
naturality forces any nontrivial shared action on the frame carrier/outcomes.

For n>=3, a frame-carrier operator commuting with S_n has two isotypic scalar
parameters, but requiring it also to preserve every cap effect reduces the
commutant to scalars.  Likewise the centralizer of the full S_n action on cap
outcomes is trivial.  A Z3 rotation exists after choosing three named caps,
but it fails reflection/full-permutation naturality and has no canonical
all-n extension.  Hence a genuinely overlapping mixed hexagon requires new
bridge data; the present mixed coherence is the external tensor product only.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

from support_frame_povm_projective_tower_gate import frame_parent
from support_frame_povm_provenance_archive_lift_gate import (
    archived_path_dilation,
    path_pair_residual,
)
from support_postprocessed_projective_descent_gate import (
    permutation_representation,
)
from support_two_cycle_shared_pair_descent_gate import max_abs


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_frame_weyl_mixed_coherence_gate.json"
TOL = 1.0e-9
OMEGA = np.exp(2.0j * np.pi / 3.0)


def adjacent_generators(n):
    generators = []
    for left in range(n - 1):
        permutation = list(range(n))
        permutation[left], permutation[left + 1] = (
            permutation[left + 1], permutation[left]
        )
        generators.append(permutation)
    return generators


def linear_nullity(matrices, dimension):
    if not matrices:
        return dimension * dimension
    system = np.vstack(matrices)
    singular_values = np.linalg.svd(system, compute_uv=False)
    rank = int(np.sum(singular_values > 1.0e-9))
    return dimension * dimension - rank


def carrier_commutants(n):
    frame = frame_parent(n, 0.9)
    identity = np.eye(n)
    group_constraints = []
    representations = []
    for permutation in adjacent_generators(n):
        representation = permutation_representation(
            frame["rays"], permutation
        )
        representations.append(representation)
        group_constraints.append(
            np.kron(representation.T, identity)
            - np.kron(identity, representation)
        )
    effect_constraints = list(group_constraints)
    for effect in frame["effects"][1:]:
        effect_constraints.append(
            np.kron(effect.T, identity) - np.kron(identity, effect)
        )
    return {
        "n": n,
        "S_n_carrier_commutant_dimension": linear_nullity(
            group_constraints, n
        ),
        "S_n_and_all_cap_effects_commutant_dimension": linear_nullity(
            effect_constraints, n
        ),
        "representations": representations,
        "rays": frame["rays"],
    }


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def outcome_centralizer_size(n):
    generators = [tuple(row) for row in adjacent_generators(n)]
    central = []
    for candidate in itertools.permutations(range(n)):
        if all(
            compose(candidate, generator) == compose(generator, candidate)
            for generator in generators
        ):
            central.append(candidate)
    return len(central), central


def chosen_Z3_control():
    n = 3
    frame = frame_parent(n, 0.9)
    rotation = (1, 2, 0)
    reflection = (1, 0, 2)
    rotation_representation = permutation_representation(
        frame["rays"], rotation
    )
    reflection_representation = permutation_representation(
        frame["rays"], reflection
    )
    return {
        "rotation_order_three_residual": max_abs(
            np.linalg.matrix_power(rotation_representation, 3) - np.eye(n)
        ),
        "rotation_reflection_commutator_norm": float(np.linalg.norm(
            rotation_representation @ reflection_representation
            - reflection_representation @ rotation_representation,
            ord=2,
        )),
        "rotation_moves_cap_effect_residual": max_abs(
            rotation_representation @ frame["effects"][1]
            @ rotation_representation.T - frame["effects"][2]
        ),
        "interpretation": (
            "a Z3 rotation becomes available only after choosing an oriented "
            "three-cap frame; it is not central under the full S3 symmetry"
        ),
    }


def actual_tensor_mixed_control():
    first = archived_path_dilation(5, (3, 4), 0.9)
    second = archived_path_dilation(5, (4, 3), 0.9)
    archive_maps, path_residual, archive_orthogonality = path_pair_residual(
        first, second
    )
    archive = archive_maps[0]

    weyl_phases = np.asarray([
        OMEGA ** ((full * partial) % 3)
        for full in range(3) for partial in range(2)
    ])
    weyl = np.diag(weyl_phases)
    # One nontrivial three-character slice of the certified associator phase.
    associator = np.diag(np.asarray([OMEGA ** exponent for exponent in range(3)]))

    archive_on_product = np.kron(
        archive, np.eye(weyl.shape[0] * associator.shape[0])
    )
    weyl_on_product = np.kron(
        np.eye(archive.shape[0]),
        np.kron(weyl, np.eye(associator.shape[0])),
    )
    associator_on_product = np.kron(
        np.eye(archive.shape[0] * weyl.shape[0]), associator
    )
    mixed_square = max_abs(
        archive_on_product @ weyl_on_product
        - weyl_on_product @ archive_on_product
    )
    mixed_associator_square = max_abs(
        archive_on_product @ associator_on_product
        - associator_on_product @ archive_on_product
    )
    mixed_word = max_abs(
        archive_on_product @ weyl_on_product @ associator_on_product
        - associator_on_product @ weyl_on_product @ archive_on_product
    )
    return {
        "archive_dimension": archive.shape[0],
        "Weyl_dimension": weyl.shape[0],
        "associator_test_dimension": associator.shape[0],
        "archive_path_intertwining_residual": path_residual,
        "archive_orthogonality_residual": archive_orthogonality,
        "archive_Weyl_mixed_square_residual": mixed_square,
        "archive_associator_mixed_square_residual": mixed_associator_square,
        "three_operator_word_residual": mixed_word,
        "classification": (
            "external tensor-product coherence: exact but noninteracting"
        ),
    }


def main():
    carrier_rows = [carrier_commutants(n) for n in range(3, 7)]
    serialized_carriers = [{
        key: value for key, value in row.items()
        if key not in ("representations", "rays")
    } for row in carrier_rows]
    outcome_rows = []
    for n in range(3, 7):
        size, elements = outcome_centralizer_size(n)
        outcome_rows.append({
            "n": n,
            "centralizer_size": size,
            "centralizer_elements": [list(element) for element in elements],
        })
    z3_control = chosen_Z3_control()
    tensor_control = actual_tensor_mixed_control()

    gates = {
        "frame_carrier_Sn_commutant_is_trivial_plus_standard": all(
            row["S_n_carrier_commutant_dimension"] == 2
            for row in carrier_rows
        ),
        "preserving_every_cap_effect_reduces_carrier_action_to_scalars": all(
            row["S_n_and_all_cap_effects_commutant_dimension"] == 1
            for row in carrier_rows
        ),
        "full_Sn_outcome_centralizer_is_trivial": all(
            row["centralizer_size"] == 1 for row in outcome_rows
        ),
        "chosen_three_cap_Z3_rotation_exists": (
            z3_control["rotation_order_three_residual"] < TOL
            and z3_control["rotation_moves_cap_effect_residual"] < TOL
        ),
        "chosen_Z3_rotation_breaks_full_reflection_naturality": (
            z3_control["rotation_reflection_commutator_norm"] > 1.0
        ),
        "archive_and_Weyl_tensor_square_closes": (
            tensor_control["archive_Weyl_mixed_square_residual"] < TOL
        ),
        "archive_and_associator_tensor_square_closes": (
            tensor_control["archive_associator_mixed_square_residual"] < TOL
        ),
        "three_factor_tensor_word_closes_only_separably": (
            tensor_control["three_operator_word_residual"] < TOL
            and tensor_control["classification"].endswith("noninteracting")
        ),
    }
    gates = {key: bool(value) for key, value in gates.items()}
    payload = {
        "gate": "mixed frame-archive / Weyl / associator coherence typing",
        "scope": (
            "classification of actions already supplied by the certified "
            "frame and decorated-history packages; no cap-decoration bridge "
            "is added"
        ),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "finite commutant and outcome-centralizer classifications decide whether a mixed action is already typed"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "tensor-factor commutation is separated from a genuinely shared carrier action"},
            {"check": "3. Smuggled assumptions", "status": "FLAG RESOLVED BY SCOPE", "note": "no map from Z3 history labels to cap outcomes is declared, so none is invented"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "full S_n naturality, rather than a named three-cap coordinate, defines the invariant question"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "centralizer dimensions and exact commutators replace fit-sized claims"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the boring tensor-product closure is explicitly identified as noninteracting"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "a nonscalar cap-effect-preserving natural action would falsify the bridge requirement"},
        ],
        "carrier_commutant_rows": serialized_carriers,
        "outcome_centralizer_rows": outcome_rows,
        "chosen_three_cap_Z3_control": z3_control,
        "tensor_mixed_control": tensor_control,
        "interpretation": (
            "the existing archive and Weyl/associator structures form a valid "
            "external product, so all mixed equations close trivially.  They "
            "do not yet define one interacting growth 2-functor.  Full S_n "
            "naturality forces every action preserving the individual frame "
            "effects and outcomes to be trivial.  A nontrivial overlap needs "
            "new bridge data, minimally an oriented/colored cap structure or "
            "a decoration-dependent observer law, and its coherence must then "
            "be tested rather than inherited from tensor commutation"
        ),
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("=== MIXED FRAME / WEYL COHERENCE TYPING GATE ===")
    print(
        "carrier commutants S_n / with effects: "
        + ", ".join(
            f"{row['S_n_carrier_commutant_dimension']}/"
            f"{row['S_n_and_all_cap_effects_commutant_dimension']}"
            for row in carrier_rows
        )
    )
    print(
        "outcome centralizers: "
        + ", ".join(str(row["centralizer_size"]) for row in outcome_rows)
    )
    print(
        "tensor mixed residuals: "
        f"{tensor_control['archive_Weyl_mixed_square_residual']:.3e} / "
        f"{tensor_control['archive_associator_mixed_square_residual']:.3e} / "
        f"{tensor_control['three_operator_word_residual']:.3e}"
    )
    print(
        "chosen Z3 reflection commutator: "
        f"{z3_control['rotation_reflection_commutator_norm']:.6f}"
    )
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
