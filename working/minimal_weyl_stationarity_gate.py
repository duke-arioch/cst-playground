"""Minimal coherent Weyl-qutrit stationarity gate.

Attach the already-certified irreducible projective Z3^2 transport to each
decorated birth.  Test whether the unique fully covariant archive state/read
changes any event probability or the horizon-three decoration obstruction.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import global_event_completeness_gate as global_gate  # noqa: E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(value) for value in item)
                 for item in joint.ELEMENTS)
OMEGA = np.exp(2j * np.pi / 3)
TOL = 1.0e-10


def weyl_operators():
    shift = np.roll(np.eye(3, dtype=complex), 1, axis=0)
    clock = np.diag([1.0, OMEGA, OMEGA ** 2]).astype(complex)
    operators = []
    for f_value, p_value in ELEMENTS:
        operators.append(
            np.linalg.matrix_power(shift, f_value)
            @ np.linalg.matrix_power(clock, p_value)
        )
    return shift, clock, tuple(operators)


def commutant_dimension(generators):
    # vec(A U - U A)=0 for each generator.
    identity = np.eye(3, dtype=complex)
    constraints = []
    for generator in generators:
        constraints.append(
            np.kron(generator.T, identity)
            - np.kron(identity, generator)
        )
    matrix = np.vstack(constraints)
    singular_values = np.linalg.svd(matrix, compute_uv=False)
    rank = int(np.sum(singular_values > TOL))
    return 9 - rank, singular_values


def archive_label(decorations):
    total = 0
    for decoration in decorations:
        total = int(GROUP.add[total, decoration])
    return total


def event_probability_audit(operators):
    rho = np.eye(3, dtype=complex) / 3.0
    effect = np.eye(3, dtype=complex)
    states, _transfers, _events = growth.build_growth(GROUP, 4)
    worst = 0.0
    checks = 0
    for stage in (1, 2, 3):
        for state in states[stage]:
            for _ideal, _maxima, decorations, weight in global_gate.events(state):
                transport = operators[archive_label(decorations)]
                amplitude = weight * transport
                induced = np.trace(
                    effect @ amplitude @ rho @ amplitude.conj().T
                ).real
                worst = max(worst, abs(induced - abs(weight) ** 2))
                checks += 1
    return {
        "events_checked": checks,
        "maximum_induced_vs_raw_probability_residual": float(worst),
        "passes": bool(worst < TOL),
    }


def projective_audit(operators):
    worst_unitarity = 0.0
    worst_projective = 0.0
    identity = np.eye(3, dtype=complex)
    for left, right in itertools.product(range(GROUP.order), repeat=2):
        left_element = ELEMENTS[left]
        right_element = ELEMENTS[right]
        product = int(GROUP.add[left, right])
        phase = OMEGA ** (left_element[1] * right_element[0])
        worst_projective = max(worst_projective, np.max(np.abs(
            operators[left] @ operators[right]
            - phase * operators[product]
        )))
    for operator in operators:
        worst_unitarity = max(worst_unitarity, np.max(np.abs(
            operator.conj().T @ operator - identity
        )))
    return {
        "maximum_unitarity_residual": float(worst_unitarity),
        "maximum_projective_multiplication_residual": float(worst_projective),
    }


def boundary_read_control(operators):
    # A symmetry-breaking two-sided boundary can alter probabilities; this is
    # deliberately a control, not an allowed invariant dynamical read.
    ket0 = np.array([1.0, 0.0, 0.0], dtype=complex)
    projector = np.outer(ket0, ket0.conj())
    values = []
    for index, operator in enumerate(operators):
        value = np.trace(
            projector @ operator @ projector @ operator.conj().T
        ).real
        values.append({
            "archive_label": list(ELEMENTS[index]),
            "two_sided_boundary_weight": float(value),
        })
    return {
        "weights": values,
        "range": float(max(row["two_sided_boundary_weight"] for row in values)
                       - min(row["two_sided_boundary_weight"] for row in values)),
        "interpretation": (
            "nonconstant only because both initial density and final effect break full Weyl covariance"
        ),
    }


def main():
    shift, clock, operators = weyl_operators()
    projective = projective_audit(operators)
    commutant_dim, singular_values = commutant_dimension((shift, clock))
    probabilities = event_probability_audit(operators)
    boundary_control = boundary_read_control(operators)

    full_csg_path = HERE / "full_csg_stationarity_gate.json"
    full_csg = json.loads(full_csg_path.read_text(encoding="utf-8"))
    obstruction = full_csg["horizon3_decoration_ratio_obstruction"]
    scalar_obstruction_persists = bool(
        probabilities["passes"]
        and obstruction["all_nonzero_terms_have_one_sign"]
    )

    twisted_path = HERE / "support_twisted_qutrit_sector.json"
    twisted = json.loads(twisted_path.read_text(encoding="utf-8"))
    certified_minimum_dimension = min(
        row["minimal_irreducible_dimension"]
        for row in twisted["orientation_audits"]
    )

    decision = {
        "minimal_nontrivial_projective_dimension_is_three": (
            certified_minimum_dimension == 3
        ),
        "weyl_transport_is_projective_unitary": bool(
            max(projective.values()) < TOL
        ),
        "fully_covariant_archive_commutant_is_scalar": commutant_dim == 1,
        "invariant_archive_read_leaves_all_birth_probabilities_unchanged": (
            probabilities["passes"]
        ),
        "horizon3_stationarity_obstruction_persists": (
            scalar_obstruction_persists
        ),
        "symmetry_breaking_boundary_read_can_change_weights": (
            boundary_control["range"] > 0.5
        ),
        "parameter_free_coherent_weyl_stationarity_repair_exists": False,
    }
    output = {
        "experiment": "minimal coherent Weyl-qutrit stationarity gate",
        "archive_transport": "W_(f,p)=X^f Z^p on C^3",
        "projective_audit": projective,
        "commutant": {
            "complex_dimension": commutant_dim,
            "singular_values": singular_values.tolist(),
            "consequence": (
                "every fully Weyl-covariant density or effect is proportional to identity"
            ),
        },
        "invariant_probability_audit": probabilities,
        "inherited_horizon3_obstruction": obstruction,
        "symmetry_breaking_boundary_control": boundary_control,
        "decision": decision,
        "scope": {
            "closed": (
                "unitary projective qutrit transport with symmetry-selected invariant archive state/read"
            ),
            "not_closed": [
                "nonunitary quantum-measure-specific local tensors",
                "explicit cosmological archive state/effect selection",
                "the already-known nonunique global decorated decoherence-functional cone",
            ],
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "Schur commutant and Born-weight identities are tested before any fitting",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "fully resolved decorated birth probabilities are compared event by event",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "the transport is the previously certified support-cocycle qutrit, with no new continuous coupling",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "the conclusion is an exact representation-theoretic identity",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "the claimed bulk probability change is tested against exact zero",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "a symmetry-breaking two-sided boundary read is displayed as the alternative source of reweighting",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "a nonscalar covariant commutant or changed event probability would reopen the route",
            },
        },
    }
    path = HERE / "minimal_weyl_stationarity_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("projective", projective)
    print("commutant dimension", commutant_dim)
    print("probability audit", probabilities)
    print("boundary range", boundary_control["range"])
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
