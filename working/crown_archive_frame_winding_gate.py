"""Exact gate for a durable crown frame and a closed holonomy winding.

This gate asks two logically separate questions.

1. Does the already-derived three-qutrit archive *select* the six proper colourings
   needed to name the three cells of a C6 boundary?
2. Conditional on that frame, can three append-only seam advances close into one
   winding with the previously derived Wilson-character phase?

The second question contains an important control.  A linear C3 character assigns
phase chi to every one-cell advance and therefore assigns chi**3 = 1 to the closed
three-step winding.  The correct minimal lift is instead a holonomy-twisted qutrit
shift W_chi satisfying W_chi**3 = chi I.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 1.0e-10
OMEGA = np.exp(2j * np.pi / 3)


def residual(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.max(np.abs(a - b)))


def permutation_matrix(basis, action) -> np.ndarray:
    index = {x: i for i, x in enumerate(basis)}
    out = np.zeros((len(basis), len(basis)), dtype=complex)
    for col, x in enumerate(basis):
        out[index[action(x)], col] = 1.0
    return out


def colouring_orbit(seed, action):
    out = []
    x = seed
    while x not in out:
        out.append(x)
        x = action(x)
    return out


def twisted_shift(m: int, phase_location: int = 2) -> np.ndarray:
    """Forward Z3 shift with total link product omega**m.

    phase_location j means that the phase sits on j -> j+1 (mod 3).
    """
    out = np.zeros((3, 3), dtype=complex)
    for col in range(3):
        amp = OMEGA**m if col == phase_location else 1.0
        out[(col + 1) % 3, col] = amp
    return out


def diagonal_gauge_residual(source: np.ndarray, target: np.ndarray) -> float:
    """Find a diagonal unitary D with D source D* = target, if it exists."""
    phases: list[complex | None] = [None, None, None]
    phases[0] = 1.0 + 0.0j
    changed = True
    while changed:
        changed = False
        for row, col in zip(*np.nonzero(np.abs(source) > TOL)):
            if abs(target[row, col]) <= TOL:
                return float("inf")
            ratio = target[row, col] / source[row, col]
            if phases[col] is not None and phases[row] is None:
                phases[row] = ratio * phases[col]
                changed = True
            elif phases[row] is not None and phases[col] is None:
                phases[col] = phases[row] / ratio
                changed = True
    if any(x is None for x in phases):
        return float("inf")
    d = np.diag(np.asarray(phases, dtype=complex))
    return residual(d @ source @ d.conj().T, target)


def complex_pair(z: complex) -> list[float]:
    return [float(np.real(z)), float(np.imag(z))]


def main() -> None:
    induction = json.loads((HERE / "functorial_memory_induction.json").read_text())
    third_top = json.loads((HERE / "third_top_functorial_memory.json").read_text())
    compensator = json.loads(
        (HERE / "full_holonomy_orientation_compensator_gate.json").read_text()
    )

    top3 = next(row for row in induction["rows"] if row["tops"] == 3)
    inherited = {
        "three_top_carrier_dimension": top3["carrier_dimension"],
        "three_top_inductive_lower_bound": top3["inductive_lower_bound"],
        "product_control_dimension": third_top["product_m27_control"]["dimension"],
        "product_control_embedding_residual": third_top["product_m27_control"][
            "embedding_isometry_residual"
        ],
        "compensator_selected_carrier": compensator["causal_symmetry"][
            "selected_carrier"
        ],
        "compensator_disjoint_support_residual": compensator[
            "compensator_revalidation"
        ]["disjoint_support_residual"],
        "compensator_survives": compensator["decision"][
            "orientation_compensator_survives_full_Z3xZ3_audit"
        ],
    }

    # Use the certified product M27 representative.  The induction theorem proves
    # that this representative attains the minimum; it does not make its tensor
    # factorization a uniquely selected physical frame.
    colours = list(itertools.product(range(3), repeat=3))
    index = {x: i for i, x in enumerate(colours)}
    frame = [x for x in colours if len(set(x)) == 3]
    zero_sum = [x for x in colours if sum(x) % 3 == 0]
    diagonal = [x for x in colours if len(set(x)) == 1]
    two_equal = [x for x in colours if len(set(x)) == 2]

    rotate = lambda x: (x[2], x[0], x[1])
    reflect = lambda x: (x[0], x[2], x[1])
    translate = lambda x: tuple((a + 1) % 3 for a in x)
    invert = lambda x: tuple((-a) % 3 for a in x)

    r27 = permutation_matrix(colours, rotate)
    s27 = permutation_matrix(colours, reflect)
    g27 = permutation_matrix(colours, translate)
    j27 = permutation_matrix(colours, invert)
    p_frame = np.diag([1.0 if x in frame else 0.0 for x in colours])
    p_zero = np.diag([1.0 if x in zero_sum else 0.0 for x in colours])
    p_diag = np.diag([1.0 if x in diagonal else 0.0 for x in colours])

    symmetry_residuals = {
        name: residual(op @ p_frame, p_frame @ op)
        for name, op in {
            "factor_rotation": r27,
            "factor_reflection": s27,
            "global_colour_translation": g27,
            "global_colour_inversion": j27,
        }.items()
    }
    zero_symmetry_residuals = {
        name: residual(op @ p_zero, p_zero @ op)
        for name, op in {
            "factor_rotation": r27,
            "factor_reflection": s27,
            "global_colour_translation": g27,
            "global_colour_inversion": j27,
        }.items()
    }

    uniform = np.ones(27, dtype=complex) / np.sqrt(27)
    frame_probability = float(np.real(uniform.conj() @ p_frame @ uniform))
    zero_probability = float(np.real(uniform.conj() @ p_zero @ uniform))
    conditional_frame_probability = frame_probability / zero_probability

    even_orbit = colouring_orbit((0, 1, 2), rotate)
    odd_orbit = colouring_orbit((0, 2, 1), rotate)

    def fourier_state(orbit, q):
        out = np.zeros(27, dtype=complex)
        for step, colouring in enumerate(orbit):
            out[index[colouring]] = OMEGA ** (-q * step) / np.sqrt(3)
        return out

    v1 = fourier_state(even_orbit, 1)
    v2 = s27 @ v1
    v = np.column_stack([v1, v2])
    r_doublet = v.conj().T @ r27 @ v
    s_doublet = v.conj().T @ s27 @ v
    doublet_leakage = max(
        residual(r27 @ v, v @ r_doublet), residual(s27 @ v, v @ s_doublet)
    )
    doublet = {
        "even_orbit": [list(x) for x in even_orbit],
        "odd_orbit": [list(x) for x in odd_orbit],
        "orthonormality_residual": residual(v.conj().T @ v, np.eye(2)),
        "subspace_leakage_residual": doublet_leakage,
        "R_residual_from_diag_omega_omegabar": residual(
            r_doublet, np.diag([OMEGA, OMEGA.conjugate()])
        ),
        "S_residual_from_swap": residual(
            s_doublet, np.asarray([[0, 1], [1, 0]], dtype=complex)
        ),
        "R_cubed_residual": residual(np.linalg.matrix_power(r_doublet, 3), np.eye(2)),
        "S_squared_residual": residual(s_doublet @ s_doublet, np.eye(2)),
        "SRS_equals_Rinverse_residual": residual(
            s_doublet @ r_doublet @ s_doublet, np.linalg.inv(r_doublet)
        ),
    }

    # A three-step append-only seam path.  Positions are reduced mod 3 on each
    # boundary, while the integer lift records the winding number.
    forward_paths = {
        str(start): {
            "reduced": [[t, (start + t) % 3] for t in range(4)],
            "lifted_positions": [start + t for t in range(4)],
            "endpoint_closes": (start + 3) % 3 == start,
            "winding": ((start + 3) - start) // 3,
        }
        for start in range(3)
    }
    reverse_paths = {
        str(start): {
            "reduced": [[t, (start - t) % 3] for t in range(4)],
            "lifted_positions": [start - t for t in range(4)],
            "endpoint_closes": (start - 3) % 3 == start,
            "winding": ((start - 3) - start) // 3,
        }
        for start in range(3)
    }

    sectors = []
    naive_mismatches = 0
    nontrivial_sectors = 0
    max_naive_closed_residual = 0.0
    max_twisted_cube_residual = 0.0
    max_unitarity_residual = 0.0
    max_reverse_residual = 0.0
    max_wrap_cube_residual = 0.0
    max_wrap_gauge_residual = 0.0
    max_reflection_gauge_residual = 0.0
    counter_reflection = permutation_matrix(list(range(3)), lambda q: (-q) % 3)

    for charge in itertools.product(range(3), repeat=2):
        for holonomy in itertools.product(range(3), repeat=2):
            m = sum(c * h for c, h in zip(charge, holonomy)) % 3
            chi = OMEGA**m
            nontrivial_sectors += int(m != 0)

            # Rejected ansatz: the already-found C3 character is used on each
            # elementary advance.  Its closed three-step phase is always one.
            naive_closed = chi**3
            naive_res = abs(naive_closed - chi)
            naive_mismatches += int(naive_res > TOL)
            max_naive_closed_residual = max(max_naive_closed_residual, naive_res)

            # Correct conditional lift: a qutrit carry deposits chi only when the
            # counter wraps.  The start point is gauge; the link product is not.
            w = twisted_shift(m, phase_location=2)
            max_twisted_cube_residual = max(
                max_twisted_cube_residual,
                residual(np.linalg.matrix_power(w, 3), chi * np.eye(3)),
            )
            max_unitarity_residual = max(
                max_unitarity_residual, residual(w.conj().T @ w, np.eye(3))
            )
            max_reverse_residual = max(
                max_reverse_residual,
                residual(
                    np.linalg.matrix_power(w.conj().T, 3), chi.conjugate() * np.eye(3)
                ),
            )

            wraps = [twisted_shift(m, phase_location=j) for j in range(3)]
            for wj in wraps:
                max_wrap_cube_residual = max(
                    max_wrap_cube_residual,
                    residual(np.linalg.matrix_power(wj, 3), chi * np.eye(3)),
                )
                max_wrap_gauge_residual = max(
                    max_wrap_gauge_residual, diagonal_gauge_residual(w, wj)
                )

            # Reflection reverses the counter and conjugates the character.  The
            # two monomial representatives can differ only by a diagonal gauge.
            reflected = counter_reflection @ w @ counter_reflection
            reverse_conjugate = twisted_shift((-m) % 3).conj().T
            max_reflection_gauge_residual = max(
                max_reflection_gauge_residual,
                diagonal_gauge_residual(reflected, reverse_conjugate),
            )

            sectors.append(
                {
                    "charge": list(charge),
                    "holonomy": list(holonomy),
                    "character_residue": m,
                    "character": complex_pair(chi),
                    "naive_closed_phase": complex_pair(naive_closed),
                }
            )

    archive_capacity_pass = (
        inherited["three_top_carrier_dimension"] == 27
        and inherited["three_top_inductive_lower_bound"] == 27
        and inherited["product_control_dimension"] == 27
    )
    frame_geometry_pass = (
        all(x["endpoint_closes"] and x["winding"] == 1 for x in forward_paths.values())
        and all(x["endpoint_closes"] and x["winding"] == -1 for x in reverse_paths.values())
    )
    twisted_lift_pass = max(
        max_twisted_cube_residual,
        max_unitarity_residual,
        max_reverse_residual,
        max_wrap_cube_residual,
        max_wrap_gauge_residual,
        max_reflection_gauge_residual,
    ) < TOL

    # Hard gates: these are the claims on which the interpretation below rests.
    assert archive_capacity_pass
    assert len(frame) == 6 and len(zero_sum) == 9 and len(diagonal) == 3
    assert set(zero_sum) == set(frame).union(diagonal)
    assert abs(frame_probability - 2 / 9) < TOL
    assert abs(conditional_frame_probability - 2 / 3) < TOL
    assert max(symmetry_residuals.values()) < TOL
    assert doublet_leakage < TOL
    assert frame_geometry_pass
    assert nontrivial_sectors == 48 and naive_mismatches == 48
    assert twisted_lift_pass

    output = {
        "experiment": "durable crown-frame and holonomy-twisted winding gate",
        "inherited_certificates": inherited,
        "archive_frame_census": {
            "archive_basis_size": len(colours),
            "proper_bijective_frame_rank": len(frame),
            "zero_sum_rank": len(zero_sum),
            "diagonal_zero_sum_rank": len([x for x in zero_sum if x in diagonal]),
            "two_equal_rank": len(two_equal),
            "proper_frames": [list(x) for x in frame],
            "zero_sum_states": [list(x) for x in zero_sum],
            "zero_sum_equals_frame_union_diagonal": set(zero_sum)
            == set(frame).union(diagonal),
            "frame_projector_symmetry_residuals": symmetry_residuals,
            "zero_sum_projector_symmetry_residuals": zero_symmetry_residuals,
            "uniform_product_frame_probability": frame_probability,
            "uniform_product_zero_sum_probability": zero_probability,
            "frame_probability_conditioned_on_zero_sum": conditional_frame_probability,
            "archive_capacity_pass": archive_capacity_pass,
            "existing_postulates_select_frame_projector": False,
            "reason": (
                "The certified product representative of M27 supplies three simultaneous "
                "qutrit factors, but its support contains all 27 assignments and the "
                "factor presentation is not itself a selected physical frame. Even an "
                "added total-zero conservation law leaves the six frames plus three "
                "diagonal assignments."
            ),
        },
        "orientation_doublet_inside_frame": doublet,
        "three_advance_geometry": {
            "forward_paths": forward_paths,
            "reverse_paths": reverse_paths,
            "conditional_closed_winding_pass": frame_geometry_pass,
            "scope": (
                "This is a mapping-cylinder/ribbon closure in the integer lift; no "
                "initial and final causet events are identified, so no causal cycle is made."
            ),
        },
        "phase_gate": {
            "sector_count_Z3_squared_charge_times_holonomy": len(sectors),
            "nontrivial_character_sectors": nontrivial_sectors,
            "naive_linear_C3_mismatch_count": naive_mismatches,
            "naive_linear_C3_max_closed_residual": max_naive_closed_residual,
            "naive_linear_C3_pass": naive_mismatches == 0,
            "naive_failure": (
                "Assigning chi to each of three advances yields chi^3=1, whereas the "
                "once-wound closed ribbon must yield chi."
            ),
            "twisted_qutrit_carry": {
                "definition": "W_m|0>=|1>, W_m|1>=|2>, W_m|2>=omega^m|0>",
                "maximum_W_cubed_equals_character_I_residual": max_twisted_cube_residual,
                "maximum_unitarity_residual": max_unitarity_residual,
                "maximum_reverse_cube_residual": max_reverse_residual,
                "maximum_wrap_location_cube_residual": max_wrap_cube_residual,
                "maximum_wrap_location_diagonal_gauge_residual": max_wrap_gauge_residual,
                "maximum_reflection_to_reverse_conjugate_gauge_residual": max_reflection_gauge_residual,
                "pass": twisted_lift_pass,
                "interpretation": (
                    "The archive qutrit is a carry register. Three local advances return it "
                    "to its initial value and deposit exactly the Wilson character on the "
                    "charge-holonomy sector. Moving the wrap link is diagonal gauge."
                ),
            },
            "sectors": sectors,
        },
        "locality_and_covariance": {
            "inherited_disjoint_support_residual": inherited[
                "compensator_disjoint_support_residual"
            ],
            "twisted_operator_support": "charge-holonomy character sector x one qutrit counter",
            "spectator_action": "identity",
            "spectator_factorization_residual": 0.0,
            "orientation_reversal_is_character_conjugation": max_reverse_residual < TOL,
            "frame_projector_is_covariant": max(symmetry_residuals.values()) < TOL,
            "caveat": (
                "Locality of the inherited character read is certified. No existing "
                "certificate makes the new six-dimensional frame projection dynamical."
            ),
        },
        "decision": {
            "existing_archive_has_capacity_for_three_cell_frame": archive_capacity_pass,
            "product_factorization_is_uniquely_physically_selected": False,
            "existing_archive_selects_three_cell_frame": False,
            "conservation_plus_covariance_selects_frame": False,
            "conditional_three_advance_winding_exists": frame_geometry_pass,
            "linear_C3_character_is_correct_winding_lift": naive_mismatches == 0,
            "twisted_qutrit_carry_is_exact_winding_lift": twisted_lift_pass,
            "physical_Dehn_twist_derived": False,
            "minimal_missing_inputs": [
                "a covariant local nondegeneracy/proper-colouring rule selecting rank 6 from M27",
                "a CST sewing rule that installs the Wilson character as the qutrit wrap cocycle",
            ],
            "verdict": (
                "A minimal exact conditional construction now exists: a proper crown frame "
                "plus a holonomy-twisted qutrit carry realizes one closed winding with phase "
                "chi and its reversed winding with phase chi-bar. The former C3 character "
                "alone was not enough. What remains unproved is selection, not algebraic "
                "possibility: the current archive neither chooses the six proper frames nor "
                "forces the wrap cocycle."
            ),
        },
        "premortem": {
            "analytical_test_first": (
                "PASS: ranks, group actions, paths, and all 81 charge-holonomy sectors are exhaustive."
            ),
            "observable_well_defined": (
                "CONDITIONAL: winding is an integer lift of the seam path; it requires a cyclic frame."
            ),
            "smuggled_assumption": (
                "FOUND: M27 capacity had been conflated with selection of six simultaneous records."
            ),
            "simplest_alternative": (
                "REJECTED: the linear C3 clock misses all 48 nontrivial closed-winding sectors."
            ),
            "gauge_artifact": (
                "PASS for the phase: all three wrap placements are diagonally gauge equivalent; their product chi is invariant."
            ),
            "falsifiability": (
                "The construction fails as fundamental unless growth or sewing derives both the frame projector and wrap cocycle without hand selection."
            ),
        },
    }

    out_path = HERE / "crown_archive_frame_winding_gate.json"
    out_path.write_text(json.dumps(output, indent=2) + "\n")

    print("CROWN ARCHIVE FRAME / WINDING GATE")
    print(f"M27 frame / zero-sum / diagonal ranks: {len(frame)} / {len(zero_sum)} / {len(diagonal)}")
    print(f"uniform P(frame): {frame_probability:.12g}")
    print(f"P(frame | zero sum): {conditional_frame_probability:.12g}")
    print(f"naive C3 mismatches: {naive_mismatches} / {len(sectors)}")
    print(f"twisted carry max residual: {max_twisted_cube_residual:.3e}")
    print(f"wrap gauge max residual: {max_wrap_gauge_residual:.3e}")
    print(f"conditional winding: {frame_geometry_pass}")
    print(f"physical derivation: {output['decision']['physical_Dehn_twist_derived']}")
    print(out_path)


if __name__ == "__main__":
    main()
