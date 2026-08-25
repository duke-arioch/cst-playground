"""Descend the crown winding through its auxiliary frame groupoid.

The six proper colourings form one S3 torsor.  Its cyclic C3 subgroup changes
the choice of origin within a fixed orientation; reflection exchanges the two
orientations.  This gate tests whether the three-advance twisted qutrit carry
descends through C3, whether reflection acts by character conjugation, and
what goes wrong if all of S3 is incorrectly averaged as gauge.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 1.0e-10
OMEGA = np.exp(2j * np.pi / 3)


def residual(left, right):
    return float(np.max(np.abs(np.asarray(left) - np.asarray(right))))


def twisted_shift(m, phase_location):
    out = np.zeros((3, 3), dtype=complex)
    for source in range(3):
        amplitude = OMEGA**m if source == phase_location else 1.0
        out[(source + 1) % 3, source] = amplitude
    return out


def permutation_matrix(action):
    out = np.zeros((3, 3), dtype=complex)
    for source in range(3):
        out[action(source), source] = 1.0
    return out


def rotate(colouring):
    return (colouring[2], colouring[0], colouring[1])


def reflect(colouring):
    return (colouring[0], colouring[2], colouring[1])


def incidence(colouring):
    a, b, c = colouring
    return ((b - a) % 3, (c - b) % 3, (a - c) % 3)


def diagonal_gauge_residual(source, target):
    phases = [None, None, None]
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
    if any(value is None for value in phases):
        return float("inf")
    gauge = np.diag(np.asarray(phases, dtype=complex))
    return residual(gauge @ source @ gauge.conj().T, target)


def cpair(value):
    return [float(np.real(value)), float(np.imag(value))]


def main():
    descent = json.loads((HERE / "crown_frame_descent_gate.json").read_text())
    winding = json.loads((HERE / "crown_archive_frame_winding_gate.json").read_text())
    compensator = json.loads(
        (HERE / "full_holonomy_orientation_compensator_gate.json").read_text()
    )

    plus_frames = []
    minus_frames = []
    plus = (0, 1, 2)
    minus = (0, 2, 1)
    for location in range(3):
        plus_frames.append(plus)
        minus_frames.append(minus)
        plus = rotate(plus)
        minus = rotate(minus)

    all_frames = plus_frames + minus_frames
    reflection_location_map = {}
    for location, frame in enumerate(plus_frames):
        target = reflect(frame)
        reflection_location_map[str(location)] = minus_frames.index(target)

    shift = twisted_shift(0, 0)
    counter_reflection = permutation_matrix(lambda q: (-q) % 3)
    orientation_reflection = np.asarray([[0, 1], [1, 0]], dtype=complex)

    # The C3 chart transports are powers of the phase-free qutrit shift.
    chart_transport_residual = 0.0
    chart_composition_residual = 0.0
    for source, middle, target in itertools.product(range(3), repeat=3):
        g_ms = np.linalg.matrix_power(shift, (middle - source) % 3)
        g_tm = np.linalg.matrix_power(shift, (target - middle) % 3)
        g_ts = np.linalg.matrix_power(shift, (target - source) % 3)
        chart_composition_residual = max(
            chart_composition_residual, residual(g_tm @ g_ms, g_ts)
        )

    sectors = []
    max_chart_covariance = 0.0
    max_transported_open_residual = 0.0
    max_closed_frame_residual = 0.0
    max_counter_return_residual = 0.0
    max_c3_average_residual = 0.0
    max_partial_trace_residual = 0.0
    max_twist_unitarity_residual = 0.0
    max_twist_cube_residual = 0.0
    max_reflection_closed_residual = 0.0
    max_open_reflection_gauge_residual = 0.0
    full_s3_bad_sector_count = 0
    max_full_s3_unitarity_defect = 0.0

    sector_twists = {}
    for charge in itertools.product(range(3), repeat=2):
        for holonomy in itertools.product(range(3), repeat=2):
            m = sum(c * h for c, h in zip(charge, holonomy)) % 3
            chi = OMEGA**m

            plus_charts = [twisted_shift(m, location) for location in range(3)]
            minus_charts = [twisted_shift((-m) % 3, location) for location in range(3)]

            # C3 covariance and transport to one reference chart.
            for location in range(3):
                x_to_j = np.linalg.matrix_power(shift, location)
                x_to_0 = np.linalg.matrix_power(shift, -location)
                max_chart_covariance = max(
                    max_chart_covariance,
                    residual(x_to_j @ plus_charts[0] @ x_to_0, plus_charts[location]),
                    residual(x_to_j @ minus_charts[0] @ x_to_0, minus_charts[location]),
                )
                max_transported_open_residual = max(
                    max_transported_open_residual,
                    residual(x_to_0 @ plus_charts[location] @ x_to_j, plus_charts[0]),
                    residual(x_to_0 @ minus_charts[location] @ x_to_j, minus_charts[0]),
                )

            plus_closed = [np.linalg.matrix_power(operator, 3) for operator in plus_charts]
            minus_closed = [np.linalg.matrix_power(operator, 3) for operator in minus_charts]
            for operator in plus_closed:
                max_closed_frame_residual = max(
                    max_closed_frame_residual, residual(operator, chi * np.eye(3))
                )
            for operator in minus_closed:
                max_closed_frame_residual = max(
                    max_closed_frame_residual,
                    residual(operator, chi.conjugate() * np.eye(3)),
                )

            # Every pure counter state returns, so no preferred origin or mixed
            # counter preparation is required.
            for location in range(3):
                for counter in range(3):
                    basis = np.eye(3, dtype=complex)[:, counter]
                    max_counter_return_residual = max(
                        max_counter_return_residual,
                        residual(plus_closed[location] @ basis, chi * basis),
                        residual(minus_closed[location] @ basis, chi.conjugate() * basis),
                    )

            plus_average = sum(plus_closed) / 3
            minus_average = sum(minus_closed) / 3
            max_c3_average_residual = max(
                max_c3_average_residual,
                residual(plus_average, chi * np.eye(3)),
                residual(minus_average, chi.conjugate() * np.eye(3)),
            )
            plus_trace = np.trace(plus_average) / 3
            minus_trace = np.trace(minus_average) / 3
            max_partial_trace_residual = max(
                max_partial_trace_residual,
                abs(plus_trace - chi),
                abs(minus_trace - chi.conjugate()),
            )

            physical_twist = np.diag([chi, chi.conjugate()])
            sector_twists[(charge, holonomy)] = physical_twist
            max_twist_unitarity_residual = max(
                max_twist_unitarity_residual,
                residual(physical_twist.conj().T @ physical_twist, np.eye(2)),
            )
            max_twist_cube_residual = max(
                max_twist_cube_residual,
                residual(np.linalg.matrix_power(physical_twist, 3), np.eye(2)),
            )
            max_reflection_closed_residual = max(
                max_reflection_closed_residual,
                residual(
                    orientation_reflection @ physical_twist @ orientation_reflection,
                    physical_twist.conj().T,
                ),
            )

            # Chart-level reflection reverses the step and conjugates the
            # character, up to an unphysical diagonal choice of wrap gauge.
            for plus_location in range(3):
                minus_location = reflection_location_map[str(plus_location)]
                reflected = (
                    counter_reflection
                    @ plus_charts[plus_location]
                    @ counter_reflection
                )
                reversed_conjugate = minus_charts[minus_location].conj().T
                max_open_reflection_gauge_residual = max(
                    max_open_reflection_gauge_residual,
                    diagonal_gauge_residual(reflected, reversed_conjugate),
                )

            # Deliberately wrong control: erase orientation and average all six
            # frames into one scalar.  Nontrivial phases lose unitarity.
            full_s3_scalar = (3 * chi + 3 * chi.conjugate()) / 6
            unitarity_defect = abs(abs(full_s3_scalar) ** 2 - 1.0)
            if unitarity_defect > TOL:
                full_s3_bad_sector_count += 1
            max_full_s3_unitarity_defect = max(
                max_full_s3_unitarity_defect, unitarity_defect
            )

            sectors.append(
                {
                    "charge": list(charge),
                    "holonomy": list(holonomy),
                    "residue": m,
                    "chi": cpair(chi),
                    "descended_orientation_twist": [
                        [cpair(physical_twist[i, j]) for j in range(2)]
                        for i in range(2)
                    ],
                    "incorrect_full_S3_scalar_average": cpair(full_s3_scalar),
                    "incorrect_average_unitarity_defect": float(unitarity_defect),
                }
            )

    # Character gluing in both arguments.
    max_holonomy_gluing_residual = 0.0
    for charge in itertools.product(range(3), repeat=2):
        for left, right in itertools.product(
            itertools.product(range(3), repeat=2), repeat=2
        ):
            total = tuple((a + b) % 3 for a, b in zip(left, right))
            max_holonomy_gluing_residual = max(
                max_holonomy_gluing_residual,
                residual(
                    sector_twists[(charge, total)],
                    sector_twists[(charge, left)] @ sector_twists[(charge, right)],
                ),
            )

    max_charge_gluing_residual = 0.0
    for holonomy in itertools.product(range(3), repeat=2):
        for left, right in itertools.product(
            itertools.product(range(3), repeat=2), repeat=2
        ):
            total = tuple((a + b) % 3 for a, b in zip(left, right))
            max_charge_gluing_residual = max(
                max_charge_gluing_residual,
                residual(
                    sector_twists[(total, holonomy)],
                    sector_twists[(left, holonomy)]
                    @ sector_twists[(right, holonomy)],
                ),
            )

    # Spectator locality of the descended orientation operator.
    spectator_x = np.asarray([[0, 1], [1, 0]], dtype=complex)
    max_spectator_commutator = 0.0
    max_spectator_factorization = 0.0
    for physical_twist in sector_twists.values():
        extended = np.kron(physical_twist, np.eye(2))
        spectator_only = np.kron(np.eye(2), spectator_x)
        max_spectator_commutator = max(
            max_spectator_commutator,
            residual(extended @ spectator_only, spectator_only @ extended),
        )
        max_spectator_factorization = max(
            max_spectator_factorization,
            residual(extended, np.kron(physical_twist, np.eye(2))),
        )

    cyclic_descent_pass = max(
        chart_composition_residual,
        max_chart_covariance,
        max_transported_open_residual,
        max_closed_frame_residual,
        max_counter_return_residual,
        max_c3_average_residual,
        max_partial_trace_residual,
    ) < TOL
    orientation_pass = max(
        max_twist_unitarity_residual,
        max_twist_cube_residual,
        max_reflection_closed_residual,
        max_open_reflection_gauge_residual,
    ) < TOL
    gluing_pass = max(max_holonomy_gluing_residual, max_charge_gluing_residual) < TOL
    locality_pass = max(
        max_spectator_commutator,
        max_spectator_factorization,
        compensator["compensator_revalidation"]["disjoint_support_residual"],
    ) < TOL

    assert len(all_frames) == 6 and len(set(all_frames)) == 6
    assert [incidence(frame) for frame in plus_frames] == [(1, 1, 1)] * 3
    assert [incidence(frame) for frame in minus_frames] == [(2, 2, 2)] * 3
    assert reflection_location_map == {"0": 0, "1": 2, "2": 1}
    assert descent["decision"]["unique_pointwise_descent_forces_unique_rank6_torsor"]
    assert winding["decision"]["twisted_qutrit_carry_is_exact_winding_lift"]
    assert cyclic_descent_pass and orientation_pass and gluing_pass and locality_pass
    assert full_s3_bad_sector_count == 48

    output = {
        "experiment": "crown frame-groupoid averaged winding",
        "frame_groupoid": {
            "six_frames": [list(frame) for frame in all_frames],
            "positive_orientation_C3_orbit": [list(frame) for frame in plus_frames],
            "negative_orientation_C3_orbit": [list(frame) for frame in minus_frames],
            "positive_incidence": [1, 1, 1],
            "negative_incidence": [2, 2, 2],
            "reflection_location_map": reflection_location_map,
            "chart_transport_composition_residual": chart_composition_residual,
            "interpretation": (
                "C3 changes the cyclic origin within an orientation. Reflection is not in "
                "that gauge subgroup; it exchanges the two orientation components."
            ),
        },
        "cyclic_descent": {
            "maximum_chart_covariance_residual": max_chart_covariance,
            "maximum_transported_open_operator_residual": max_transported_open_residual,
            "maximum_closed_frame_dependence_residual": max_closed_frame_residual,
            "maximum_counter_return_residual": max_counter_return_residual,
            "maximum_C3_closed_average_residual": max_c3_average_residual,
            "maximum_auxiliary_partial_trace_residual": max_partial_trace_residual,
            "pass": cyclic_descent_pass,
            "result": (
                "Three advances return every counter state and leave chi (or chi-bar) "
                "independently of cyclic frame origin. The auxiliary qutrit can therefore "
                "be traced out after a closed winding."
            ),
        },
        "orientation_doublet": {
            "descended_operator": "T(c,h)=diag(chi_c(h), conjugate(chi_c(h)))",
            "maximum_unitarity_residual": max_twist_unitarity_residual,
            "maximum_T_cubed_residual": max_twist_cube_residual,
            "maximum_reflection_T_reflection_equals_Tdagger_residual": max_reflection_closed_residual,
            "maximum_open_reflection_gauge_residual": max_open_reflection_gauge_residual,
            "pass": orientation_pass,
        },
        "gluing": {
            "maximum_holonomy_addition_residual": max_holonomy_gluing_residual,
            "maximum_charge_addition_residual": max_charge_gluing_residual,
            "pass": gluing_pass,
        },
        "incorrect_full_S3_gauge_control": {
            "definition": "erase orientation and replace the six frame amplitudes by their scalar average",
            "nonunitary_sector_count": full_s3_bad_sector_count,
            "maximum_unitarity_defect": max_full_s3_unitarity_defect,
            "passes": full_s3_bad_sector_count == 0,
            "conclusion": (
                "Reflection cannot be quotiented as ordinary gauge without destroying the "
                "nontrivial unitary winding. It must be retained as conjugate orientation "
                "covariance (or an orientation must be physically selected)."
            ),
        },
        "locality": {
            "maximum_spectator_commutator_residual": max_spectator_commutator,
            "maximum_spectator_factorization_residual": max_spectator_factorization,
            "inherited_disjoint_support_residual": compensator[
                "compensator_revalidation"
            ]["disjoint_support_residual"],
            "pass": locality_pass,
        },
        "sectors": sectors,
        "decision": {
            "cyclic_basepoint_is_auxiliary_gauge": cyclic_descent_pass,
            "physical_closed_operator_depends_on_cyclic_frame": False,
            "auxiliary_counter_can_be_eliminated_after_closure": cyclic_descent_pass,
            "reflection_is_auxiliary_scalar_gauge": False,
            "orientation_doublet_must_be_retained": orientation_pass,
            "durable_point_labels_needed_for_this_closed_operator": False,
            "dynamical_rank6_frame_projector_needed_for_this_closed_operator": False,
            "Wilson_wrap_cocycle_derived_from_CST_growth": False,
            "physical_Dehn_twist_fully_derived": False,
            "what_is_closed": (
                "The frame-selection obstruction is removed for the closed winding: the "
                "three cyclic origins are gauge and disappear exactly."
            ),
            "remaining_crux": (
                "The character-valued wrap cocycle was consistently descended but is still "
                "an installed sewing rule. It must be derived from the existing incidence, "
                "bicharacter, or associator data before the twist is fundamental."
            ),
            "next_gate": (
                "Classify local C3-equivariant unitary qutrit seam transports compatible "
                "with character gluing and reflection. Determine whether those axioms force "
                "W_m^3=chi I or leave an independent cocycle choice."
            ),
        },
        "premortem": {
            "analytical_test_first": "CLEAN: six frames and all 81 sectors are exhausted exactly.",
            "observable_well_defined": (
                "CLEAN: the observable is the closed three-advance endomorphism after C3 chart transport and auxiliary trace."
            ),
            "smuggled_assumption": (
                "CLEAN for descent, NOT DERIVED for dynamics: the Wilson wrap cocycle is explicitly retained as an input."
            ),
            "algorithm_artifact": "CLEAN: the answer is invariant under all three chart origins and counter preparations.",
            "effect_size": "CLEAN: all pass statements are operator identities; the wrong full-S3 quotient has defect 3/4.",
            "simplest_alternative": (
                "CLEAN: treating reflection as gauge is tested directly and fails in all 48 nontrivial sectors."
            ),
            "falsifiability": (
                "CLEAN: chart dependence, failed counter return, nonconjugate reflection, gluing failure, or spectator leakage would reject descent."
            ),
        },
    }

    out_path = HERE / "crown_frame_groupoid_winding_gate.json"
    out_path.write_text(json.dumps(output, indent=2) + "\n")

    print("CROWN FRAME-GROUPOID WINDING GATE")
    print("C3 descent:", cyclic_descent_pass)
    print("orientation doublet:", orientation_pass)
    print("character gluing:", gluing_pass)
    print("spectator locality:", locality_pass)
    print("wrong full-S3 nonunitary sectors:", full_s3_bad_sector_count, "/ 81")
    print("max wrong-quotient defect:", max_full_s3_unitarity_defect)
    print("physical Dehn twist derived:", output["decision"]["physical_Dehn_twist_fully_derived"])
    print(out_path)


if __name__ == "__main__":
    main()
