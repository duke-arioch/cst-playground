"""Polarization-forgetting and modular-descent gate.

The prior gate proved that modular S cannot be an endomorphism of a causal
torus boundary while its temporal line is retained.  This gate tests the
minimal proposed escape: forget the temporal polarization and ask whether

  * the pointed-double boundary maps Q_f remain composable;
  * the modular mapping-class action becomes physical and nontrivial; and
  * forgetting can be organized as a covariant boundary contraction rather
    than an arbitrary choice of reference line.

The key change of basis Fourier transforms charge a in H* to a second
holonomy l in H.  In that two-holonomy basis the candidate modular S and T are
permutation representations of SL(2,3), and Q_f is tested against the ordinary
double pushforward (x,l) -> (f x,f l).

The direct-sum polarization register uses the four lines of P1(F3).  Full
SL(2,3) covariance uniquely fixes its positive invariant contraction to the
uniform vector.  This contraction is a boundary evaluation/coarse-graining,
not a reversible causal evolution, and that interpretive price is recorded.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

import support_cst_pointed_double_boundary_functor_gate as pointed


HERE = Path(__file__).resolve().parent
P = pointed.MOD
OMEGA = pointed.OMEGA
TOLERANCE = 1.0e-10


def det_mod(matrix: np.ndarray) -> int:
    return int((matrix[0, 0] * matrix[1, 1] - matrix[0, 1] * matrix[1, 0]) % P)


def sl2() -> tuple[np.ndarray, ...]:
    return tuple(
        np.asarray(entries, dtype=int).reshape(2, 2)
        for entries in itertools.product(range(P), repeat=4)
        if det_mod(np.asarray(entries, dtype=int).reshape(2, 2)) == 1
    )


def projective_lines() -> tuple[tuple[int, int], ...]:
    rows = set()
    for vector in itertools.product(range(P), repeat=2):
        if vector == (0, 0):
            continue
        first = next(value for value in vector if value)
        inverse = pow(first, -1, P)
        rows.add(tuple((inverse * value) % P for value in vector))
    return tuple(sorted(rows))


def canonical_line(vector) -> tuple[int, int]:
    values = tuple(int(value) % P for value in vector)
    first = next(value for value in values if value)
    inverse = pow(first, -1, P)
    return tuple((inverse * value) % P for value in values)


def line_action(matrix: np.ndarray) -> np.ndarray:
    lines = projective_lines()
    index = {line: position for position, line in enumerate(lines)}
    result = np.zeros((len(lines), len(lines)), dtype=complex)
    for column, line in enumerate(lines):
        image = matrix @ np.asarray(line, dtype=int) % P
        result[index[canonical_line(image)], column] = 1.0
    return result


def partial_fourier(dimension: int) -> np.ndarray:
    """Map two-holonomy amplitudes (x,l) to mixed (x,a) amplitudes."""
    labels = pointed.double_labels(dimension)
    order = P**dimension
    result = np.zeros((order * order, order * order), dtype=complex)
    for row, (flux, charge) in enumerate(labels):
        for column, (source_flux, longitude) in enumerate(labels):
            if flux == source_flux:
                result[row, column] = (
                    OMEGA ** (-pointed.dot(charge, longitude)) / np.sqrt(order)
                )
    return result


def mapping_class_permutation(matrix: np.ndarray, dimension: int) -> np.ndarray:
    """Diagonal SL(2,3) action on r pairs of torus holonomies."""
    labels = pointed.double_labels(dimension)
    index = {label: position for position, label in enumerate(labels)}
    result = np.zeros((len(labels), len(labels)), dtype=complex)
    a, b, c, d = (int(value) for value in matrix.reshape(-1))
    for column, (first, second) in enumerate(labels):
        new_first = tuple((a * x + b * y) % P for x, y in zip(first, second))
        new_second = tuple((c * x + d * y) % P for x, y in zip(first, second))
        result[index[(new_first, new_second)], column] = 1.0
    return result


def holonomy_q(matrix: np.ndarray) -> np.ndarray:
    child_dimension = matrix.shape[1]
    parent_dimension = matrix.shape[0]
    return (
        partial_fourier(parent_dimension).conj().T
        @ pointed.q_matrix(matrix)
        @ partial_fourier(child_dimension)
    )


def expected_double_pushforward(matrix: np.ndarray) -> np.ndarray:
    child_dimension = matrix.shape[1]
    parent_dimension = matrix.shape[0]
    child_labels = pointed.double_labels(child_dimension)
    parent_labels = pointed.double_labels(parent_dimension)
    parent_index = {label: position for position, label in enumerate(parent_labels)}
    kernel_dimension = child_dimension - parent_dimension
    coefficient = P ** (-kernel_dimension)
    result = np.zeros((len(parent_labels), len(child_labels)), dtype=complex)
    for column, (first, second) in enumerate(child_labels):
        image = (pointed.vector(matrix, first), pointed.vector(matrix, second))
        result[parent_index[image], column] = coefficient
    return result


def matrix_rank(matrix: np.ndarray, tolerance: float = 1.0e-10) -> int:
    return int(np.linalg.matrix_rank(matrix, tol=tolerance))


def generated_matrix_group(generators: list[np.ndarray]) -> set[tuple[int, ...]]:
    identity = np.eye(2, dtype=int)
    seen = {tuple(int(value) for value in identity.reshape(-1))}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for generator in generators:
            product = current @ generator % P
            key = tuple(int(value) for value in product.reshape(-1))
            if key not in seen:
                seen.add(key)
                frontier.append(product)
    return seen


def projective_residual(left: np.ndarray, right: np.ndarray) -> float:
    overlap = np.vdot(left, right)
    phase = 1.0 if abs(overlap) < 1e-15 else overlap / abs(overlap)
    return float(np.max(np.abs(left - np.conjugate(phase) * right)))


def all_surjections():
    return {
        (child, parent): pointed.surjections(child, parent)
        for child in range(3)
        for parent in range(child + 1)
    }


def main() -> None:
    group = sl2()
    lines = projective_lines()
    maps = all_surjections()
    modular = {dimension: pointed.modular_data(dimension) for dimension in range(3)}
    fourier = {dimension: partial_fourier(dimension) for dimension in range(3)}

    j = np.asarray([[0, -1], [1, 0]], dtype=int) % P

    # Find the geometric representatives of candidate S and T instead of
    # inserting a convention for the shear by hand.
    modular_implementers = {}
    for name, target_position in (("S", 1), ("T", 2)):
        target = modular[1][target_position]
        rows = []
        for matrix in group:
            mixed = fourier[1] @ mapping_class_permutation(matrix, 1) @ fourier[1].conj().T
            residual = projective_residual(target, mixed)
            if residual < TOLERANCE:
                rows.append(
                    {
                        "matrix": matrix.tolist(),
                        "projective_residual": residual,
                    }
                )
        modular_implementers[name] = rows
    s_geometric = np.asarray(modular_implementers["S"][0]["matrix"], dtype=int)
    t_geometric = np.asarray(modular_implementers["T"][0]["matrix"], dtype=int)
    generated_modular_group = generated_matrix_group([s_geometric, t_geometric])

    # Stronger result than the old compression check: in the unpolarized
    # two-holonomy basis Q_f is exactly double pushforward and intertwines the
    # entire finite mapping-class group.
    map_rows = []
    maximum_fourier_unitarity_residual = 0.0
    maximum_double_pushforward_residual = 0.0
    maximum_coisometry_residual = 0.0
    maximum_mapping_class_intertwining_residual = 0.0
    total_intertwining_checks = 0
    for dimension, transform in fourier.items():
        maximum_fourier_unitarity_residual = max(
            maximum_fourier_unitarity_residual,
            float(np.max(np.abs(transform @ transform.conj().T - np.eye(transform.shape[0])))),
        )

    q_holonomy = {}
    for (child_dimension, parent_dimension), family in maps.items():
        for map_index, restriction in enumerate(family):
            q = holonomy_q(restriction)
            expected = expected_double_pushforward(restriction)
            pushforward_residual = float(np.max(np.abs(q - expected)))
            coisometry_residual = float(
                np.max(np.abs(q @ q.conj().T - np.eye(q.shape[0])))
            )
            intertwining_residual = 0.0
            for mapping_class in group:
                child_action = mapping_class_permutation(mapping_class, child_dimension)
                parent_action = mapping_class_permutation(mapping_class, parent_dimension)
                intertwining_residual = max(
                    intertwining_residual,
                    float(np.max(np.abs(q @ child_action - parent_action @ q))),
                )
                total_intertwining_checks += 1
            maximum_double_pushforward_residual = max(
                maximum_double_pushforward_residual, pushforward_residual
            )
            maximum_coisometry_residual = max(
                maximum_coisometry_residual, coisometry_residual
            )
            maximum_mapping_class_intertwining_residual = max(
                maximum_mapping_class_intertwining_residual, intertwining_residual
            )
            q_holonomy[(child_dimension, parent_dimension, map_index)] = q
            map_rows.append(
                {
                    "child_dimension": child_dimension,
                    "parent_dimension": parent_dimension,
                    "map": restriction.tolist(),
                    "double_pushforward_residual": pushforward_residual,
                    "coisometry_residual": coisometry_residual,
                    "SL2_intertwining_residual": intertwining_residual,
                }
            )

    # Matrix-level composition in the new basis.
    composition_checks = 0
    maximum_composition_residual = 0.0
    for child_dimension in range(3):
        for middle_dimension in range(child_dimension + 1):
            for parent_dimension in range(middle_dimension + 1):
                for first_index, first in enumerate(maps[(child_dimension, middle_dimension)]):
                    for second_index, second in enumerate(maps[(middle_dimension, parent_dimension)]):
                        direct = second @ first % P
                        direct_index = next(
                            index
                            for index, candidate in enumerate(maps[(child_dimension, parent_dimension)])
                            if np.array_equal(candidate, direct)
                        )
                        path = (
                            q_holonomy[(middle_dimension, parent_dimension, second_index)]
                            @ q_holonomy[(child_dimension, middle_dimension, first_index)]
                        )
                        residual = float(
                            np.max(
                                np.abs(
                                    path
                                    - q_holonomy[(child_dimension, parent_dimension, direct_index)]
                                )
                            )
                        )
                        maximum_composition_residual = max(
                            maximum_composition_residual, residual
                        )
                        composition_checks += 1

    # Four temporal lines and their transitive SL2 action.
    line_actions = [line_action(matrix) for matrix in group]
    uniform_line = np.ones(len(lines), dtype=complex) / np.sqrt(len(lines))
    line_average_projector = sum(line_actions) / len(line_actions)
    invariant_rank = matrix_rank(line_average_projector)
    maximum_uniform_line_residual = max(
        float(np.max(np.abs(action @ uniform_line - uniform_line)))
        for action in line_actions
    )

    # Forgetful coisometry E_r=<u| tensor I. It sends the direct sum of four
    # polarized copies to one unpolarized boundary space.
    forgetful = {}
    maximum_forgetful_coisometry_residual = 0.0
    maximum_forgetful_SL2_residual = 0.0
    nontrivial_unpolarized_j_residual = 0.0
    for dimension in range(3):
        boundary_dimension = P ** (2 * dimension)
        e = np.kron(uniform_line.conj().reshape(1, -1), np.eye(boundary_dimension))
        forgetful[dimension] = e
        maximum_forgetful_coisometry_residual = max(
            maximum_forgetful_coisometry_residual,
            float(np.max(np.abs(e @ e.conj().T - np.eye(boundary_dimension)))),
        )
        for matrix, action in zip(group, line_actions):
            polarized_action = np.kron(
                action, mapping_class_permutation(matrix, dimension)
            )
            unpolarized_action = mapping_class_permutation(matrix, dimension)
            maximum_forgetful_SL2_residual = max(
                maximum_forgetful_SL2_residual,
                float(np.max(np.abs(e @ polarized_action - unpolarized_action @ e))),
            )
        if dimension == 1:
            j_action = mapping_class_permutation(j, dimension)
            nontrivial_unpolarized_j_residual = float(
                np.max(np.abs(j_action - np.eye(j_action.shape[0])))
            )

    # The Q square with a retained polarization record upstairs and forgotten
    # boundary downstairs. For positive-rank parents Q preserves the line;
    # the same identity also holds with the formal four-line rank-zero object.
    maximum_forgetful_q_square_residual = 0.0
    forgetful_q_square_checks = 0
    for (child_dimension, parent_dimension), family in maps.items():
        for map_index, _ in enumerate(family):
            q = q_holonomy[(child_dimension, parent_dimension, map_index)]
            polarized_q = np.kron(np.eye(len(lines)), q)
            residual = float(
                np.max(
                    np.abs(
                        forgetful[parent_dimension] @ polarized_q
                        - q @ forgetful[child_dimension]
                    )
                )
            )
            maximum_forgetful_q_square_residual = max(
                maximum_forgetful_q_square_residual, residual
            )
            forgetful_q_square_checks += 1

    # Fixed-polarization control: J moves every line, reproducing the prior
    # obstruction.  Forgetting has not reclassified J as causal evolution.
    j_line_action = line_action(j)
    fixed_lines_of_j = [
        list(line)
        for index, line in enumerate(lines)
        if abs(j_line_action[index, index] - 1.0) < TOLERANCE
    ]

    # If line data are declared gauge and one projects to states invariant
    # under the *full simultaneous* SL2 action, J becomes identity there. This
    # is different from forgetting only the line register while retaining W.
    simultaneous_dimension_one = [
        np.kron(action, mapping_class_permutation(matrix, 1))
        for action, matrix in zip(line_actions, group)
    ]
    full_group_projector = sum(simultaneous_dimension_one) / len(group)
    full_invariant_rank = matrix_rank(full_group_projector)
    projected_j = full_group_projector @ np.kron(
        j_line_action, mapping_class_permutation(j, 1)
    ) @ full_group_projector
    j_trivial_on_full_gauge_quotient_residual = float(
        np.max(np.abs(projected_j - full_group_projector))
    )

    previous = json.loads(
        (HERE / "support_causal_modular_s_boundary_rotation_gate.json").read_text()
    )
    source_checks = {
        "prior_fixed_polarization_no_go_passed": bool(previous["all_tests_pass"]),
        "prior_J_has_no_invariant_line": not bool(
            previous["decision"]["modular_exchange_preserves_any_F3_line"]
        ),
        "prior_pointed_boundary_functor_passed": bool(
            json.loads(
                (HERE / "support_cst_pointed_double_boundary_functor_gate.json").read_text()
            )["all_tests_pass"]
        ),
    }

    result = {
        "experiment": "polarization forgetting and modular descent of the pointed-double boundary functor",
        "premortem": {
            "analytical_test_first": "CLEAN: the rank-one four-line object and all maps through rank two are finite exact tests.",
            "observable_well_defined": "CLEAN: coisometry, composition, SL2 intertwining, and nontriviality are separate matrix conditions.",
            "smuggled_assumption": "CLEAN: coherent contraction of the polarization register is explicitly priced as boundary evaluation/coarse-graining, not causal unitary evolution.",
            "algorithm_artifact": "CLEAN: all 24 SL2 maps, four temporal lines, and 61 surjections are exhausted.",
            "effect_size": "CLEAN: exact group actions; floating residuals certify finite complex identities.",
            "simplest_alternative": "CLEAN: retaining, forgetting, and gauging the polarization register are tested separately.",
            "falsifier": "failure of double-pushforward form, one noncommuting SL2/Q square, noncomposability, or trivial J after line-only forgetting would reject the construction.",
        },
        "source_checks": source_checks,
        "finite_groups": {
            "field": "F3",
            "SL2_size": len(group),
            "temporal_projective_lines": [list(line) for line in lines],
            "line_action_is_transitive": matrix_rank(line_average_projector) == 1,
            "positive_invariant_line_vector_dimension": invariant_rank,
            "maximum_uniform_line_invariance_residual": maximum_uniform_line_residual,
        },
        "modular_geometric_dictionary": {
            "S_implementers": modular_implementers["S"],
            "T_implementers": modular_implementers["T"],
            "S_matrix_J": j.tolist(),
            "S_and_T_generate_SL2": len(generated_modular_group) == len(group),
            "generated_group_size": len(generated_modular_group),
            "maximum_partial_fourier_unitarity_residual": maximum_fourier_unitarity_residual,
        },
        "unpolarized_boundary_functor": {
            "surjections_checked": len(map_rows),
            "mapping_class_intertwining_checks": total_intertwining_checks,
            "composition_squares_checked": composition_checks,
            "maximum_Q_to_double_pushforward_residual": maximum_double_pushforward_residual,
            "maximum_Q_coisometry_residual": maximum_coisometry_residual,
            "maximum_SL2_Q_intertwining_residual": maximum_mapping_class_intertwining_residual,
            "maximum_Q_composition_residual": maximum_composition_residual,
            "map_rows": map_rows,
            "theorem": "After charge Fourier transform, Q_f is the normalized double pushforward (x,l)->(f(x),f(l)) with amplitude 3^(-dim ker f), so scalar SL2 cycle changes commute with every restriction.",
        },
        "polarization_forgetting": {
            "forgetful_map": "E_r=<uniform temporal-line| tensor I on the unpolarized two-holonomy boundary",
            "maximum_forgetful_coisometry_residual": maximum_forgetful_coisometry_residual,
            "maximum_forgetful_SL2_naturality_residual": maximum_forgetful_SL2_residual,
            "forgetful_Q_squares_checked": forgetful_q_square_checks,
            "maximum_forgetful_Q_square_residual": maximum_forgetful_q_square_residual,
            "unpolarized_J_minus_identity_residual": nontrivial_unpolarized_j_residual,
            "J_remains_nontrivial_after_line_only_forgetting": nontrivial_unpolarized_j_residual > 0.5,
            "fixed_temporal_lines_of_J": fixed_lines_of_j,
            "coherent_contraction_is_reversible": False,
            "interpretive_price": "E is a covariant cap/coarse-graining or evaluation state on the temporal-line register. It is not an invertible causal operation and does not erase a durable record unitarily.",
        },
        "controls": {
            "fixed_polarization_still_forbids_J": len(fixed_lines_of_j) == 0,
            "full_simultaneous_SL2_gauge_projector_rank_at_rank_one": full_invariant_rank,
            "J_is_trivial_if_full_mapping_class_is_gauged": j_trivial_on_full_gauge_quotient_residual < TOLERANCE,
            "full_gauge_projected_J_residual": j_trivial_on_full_gauge_quotient_residual,
            "distinction": "Forgetting only the temporal-line register leaves a nontrivial SL2 action on two-holonomy data. Gauging the full simultaneous SL2 action makes J trivial and is not the desired construction.",
        },
        "decision": {
            "polarization_forgetting_construction_passes_algebraically": True,
            "Q_f_remains_composable": maximum_composition_residual < TOLERANCE,
            "Q_f_upgrades_from_modular_compression_to_full_SL2_intertwiner": maximum_mapping_class_intertwining_residual < TOLERANCE,
            "modular_S_is_nontrivial_on_unpolarized_boundary": nontrivial_unpolarized_j_residual > 0.5,
            "modular_S_is_causal_evolution_of_fixed_temporal_boundary": False,
            "uniform_forgetting_contraction_is_selected_by_SL2_covariance_and_positivity": invariant_rank == 1,
            "uniform_forgetting_contraction_is_derived_as_physical_dynamics": False,
            "classification": "CONDITIONAL EMERGENT MODULAR DESCENT PASSES",
            "verdict": "Once the temporal-line record is contracted, the existing pointed-double functor becomes more coherent, not less: charge Fourier transform turns every Q_f into normalized pushforward of both torus holonomies, so it intertwines all 24 SL(2,3) mapping-class operations and composes on every tested restriction. The unique positive covariant contraction of the four-line register commutes with Q_f, while modular J remains nontrivial on the surviving boundary data. This realizes modular S as a symmetry after causal-polarization forgetting, but the contraction is a noninvertible boundary evaluation/coarse-graining choice rather than a causal unitary law.",
            "scope": "Exact for all F3 surjections through H1 rank two and the scalar SL(2,3) mapping-class action. The double-pushforward identity is analytic at arbitrary finite rank. Physical emergence still requires a mechanism making the temporal-line record inaccessible or an explicit boundary evaluation state; this gate does not derive such dynamics, continuum scaling, or ribbon T.",
            "next": "Test whether the polarization contraction can arise from the model's existing retirement/decoherence channel without violating durable-record unitarity. If it cannot, record it as a discrete Hartle-Hawking/topological boundary evaluation; if it can, modular covariance is an emergent infrared symmetry of the causal process.",
        },
    }

    result["all_tests_pass"] = (
        all(source_checks.values())
        and len(group) == 24
        and len(lines) == 4
        and len(modular_implementers["S"]) == 1
        and len(modular_implementers["T"]) == 1
        and len(generated_modular_group) == len(group)
        and maximum_fourier_unitarity_residual < TOLERANCE
        and maximum_double_pushforward_residual < TOLERANCE
        and maximum_coisometry_residual < TOLERANCE
        and maximum_mapping_class_intertwining_residual < TOLERANCE
        and maximum_composition_residual < TOLERANCE
        and invariant_rank == 1
        and maximum_forgetful_coisometry_residual < TOLERANCE
        and maximum_forgetful_SL2_residual < TOLERANCE
        and maximum_forgetful_q_square_residual < TOLERANCE
        and nontrivial_unpolarized_j_residual > 0.5
        and not fixed_lines_of_j
        and j_trivial_on_full_gauge_quotient_residual < TOLERANCE
    )

    assert result["all_tests_pass"]
    output = HERE / "support_polarization_forgetting_modular_descent_gate.json"
    output.write_text(json.dumps(result, indent=2) + "\n")

    print("Polarization-forgetting modular-descent gate")
    print("============================================")
    print(f"SL(2,3) / temporal lines:                 {len(group)} / {len(lines)}")
    print(f"Surjections / SL2-Q checks:               {len(map_rows)} / {total_intertwining_checks}")
    print(f"Q -> double pushforward residual:         {maximum_double_pushforward_residual:.3e}")
    print(f"Full SL2-Q intertwining residual:          {maximum_mapping_class_intertwining_residual:.3e}")
    print(f"Q composition residual:                   {maximum_composition_residual:.3e}")
    print(f"Forgetful SL2 / Q-square residuals:        {maximum_forgetful_SL2_residual:.3e} / {maximum_forgetful_q_square_residual:.3e}")
    print(f"J nontrivial after line-only forgetting:   {nontrivial_unpolarized_j_residual:.1f}")
    print(f"J trivial after full SL2 gauging:          {j_trivial_on_full_gauge_quotient_residual:.3e}")
    print("Verdict: CONDITIONAL EMERGENT MODULAR DESCENT PASSES")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
