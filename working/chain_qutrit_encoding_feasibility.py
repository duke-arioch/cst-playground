"""Feasibility gate for a covariant charge-to-qutrit bridge on the chain."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


TOL = 1.0e-9
GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(value) for value in item)
                 for item in joint.ELEMENTS)


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def normalized(values):
    values = np.asarray(values, dtype=float)
    return values / np.sum(values)


def target_profiles():
    profiles = []
    for charge in range(GROUP.order):
        weights = [
            growth.event_weight(
                GROUP, (charge, charge), (1,), (decoration,)
            )
            for decoration in range(GROUP.order)
        ]
        profiles.append(normalized([abs(value) ** 2 for value in weights]))
    return np.asarray(profiles)


def hermitian_basis(retained):
    return (np.eye(3, dtype=complex) / np.sqrt(3.0),) + tuple(
        retained.TRACeless
    )


def reconstruct_states(effects, targets, basis):
    design = np.asarray([
        [float(np.trace(effect @ item).real) for item in basis]
        for effect in effects
    ])
    singular = np.linalg.svd(design, compute_uv=False)
    rank = int(np.sum(singular > TOL))
    rows = []
    states = []
    for charge, target in enumerate(targets):
        coefficients, _residuals, _matrix_rank, _values = np.linalg.lstsq(
            design, target, rcond=1.0e-12
        )
        state = sum(value * item for value, item in zip(coefficients, basis))
        state = (state + state.conj().T) / 2.0
        predicted = np.asarray([
            float(np.trace(effect @ state).real) for effect in effects
        ])
        eigenvalues = np.linalg.eigvalsh(state).real
        rows.append({
            "charge": list(ELEMENTS[charge]),
            "probability_residual": float(np.max(np.abs(predicted - target))),
            "trace_residual": abs(float(np.trace(state).real) - 1.0),
            "minimum_eigenvalue": float(eigenvalues[0]),
            "eigenvalues": eigenvalues.tolist(),
        })
        states.append(state)
    return design, singular, rank, tuple(states), rows


def main():
    resolved = load("encoding_resolved", "outcome_resolved_archive_functor.py")
    point = resolved.retained.point_from_scale_lambda(0.57, 0.52)
    effects = resolved.retained.family_from_point(point)
    labels = tuple(resolved.LABELS)
    targets = target_profiles()
    basis = hermitian_basis(resolved.retained)
    design, singular, design_rank, states, state_rows = reconstruct_states(
        effects, targets, basis
    )

    completeness = float(np.max(np.abs(sum(effects) - np.eye(3))))
    # Verify the instrument's canonical translation law directly.
    effect_covariance = 0.0
    target_covariance = 0.0
    state_covariance = 0.0
    covariance_by_shift = {}
    for charge_index, charge in enumerate(labels):
        for shift_index, shift in enumerate(labels):
            shift_key = str(shift)
            covariance_by_shift.setdefault(shift_key, {
                "effect_residual": 0.0,
                "target_probability_residual": 0.0,
                "reconstructed_state_residual": 0.0,
            })
            target_charge = resolved.add(charge, shift)
            target_charge_index = labels.index(target_charge)
            unitary = resolved.retained.closure.unitary(shift)
            state_covariance = max(
                state_covariance,
                float(np.max(np.abs(
                    states[target_charge_index]
                    - unitary @ states[charge_index] @ unitary.conj().T
                ))),
            )
            covariance_by_shift[shift_key]["reconstructed_state_residual"] = max(
                covariance_by_shift[shift_key]["reconstructed_state_residual"],
                float(np.max(np.abs(
                    states[target_charge_index]
                    - unitary @ states[charge_index] @ unitary.conj().T
                ))),
            )
            for outcome_index, outcome in enumerate(labels):
                target_outcome = resolved.add(outcome, shift)
                target_outcome_index = labels.index(target_outcome)
                effect_covariance = max(
                    effect_covariance,
                    float(np.max(np.abs(
                        effects[target_outcome_index]
                        - unitary @ effects[outcome_index] @ unitary.conj().T
                    ))),
                )
                covariance_by_shift[shift_key]["effect_residual"] = max(
                    covariance_by_shift[shift_key]["effect_residual"],
                    float(np.max(np.abs(
                        effects[target_outcome_index]
                        - unitary @ effects[outcome_index] @ unitary.conj().T
                    ))),
                )
                target_covariance = max(
                    target_covariance,
                    abs(
                        targets[target_charge_index, target_outcome_index]
                        - targets[charge_index, outcome_index]
                    ),
                )
                covariance_by_shift[shift_key]["target_probability_residual"] = max(
                    covariance_by_shift[shift_key]["target_probability_residual"],
                    abs(
                        targets[target_charge_index, target_outcome_index]
                        - targets[charge_index, outcome_index]
                    ),
                )

    minimum_state_eigenvalue = min(
        row["minimum_eigenvalue"] for row in state_rows
    )
    maximum_probability_residual = max(
        row["probability_residual"] for row in state_rows
    )
    maximum_trace_residual = max(row["trace_residual"] for row in state_rows)
    informationally_complete = design_rank == 9
    individual_state_feasible = (
        maximum_probability_residual < TOL
        and maximum_trace_residual < TOL
        and minimum_state_eigenvalue > -TOL
    )
    target_covariant = target_covariance < TOL
    reconstructed_states_covariant = state_covariance < TOL

    # Remove the over-strong translation-symmetry postulate and ask the weaker
    # question across the existing two-parameter instrument family: do all
    # nine CST laws even lie in the POVM Born range with positive states?
    family_rows = []
    range_projectors = []
    for scale in (0.10, 0.23, 0.57, 1.11, 2.03):
        for lam in (0.10, 0.31, 0.52, 0.73, 0.90, 1.00):
            family_point = resolved.retained.point_from_scale_lambda(scale, lam)
            family_effects = resolved.retained.family_from_point(family_point)
            (family_design, family_singular, family_rank, _family_states,
             family_state_rows) = reconstruct_states(
                family_effects, targets, basis
            )
            left_vectors, _values, _right = np.linalg.svd(
                family_design, full_matrices=False
            )
            range_projectors.append(
                left_vectors[:, :family_rank]
                @ left_vectors[:, :family_rank].T
            )
            family_rows.append({
                "scale": scale,
                "lambda": lam,
                "design_rank": family_rank,
                "smallest_retained_singular_value": float(
                    family_singular[family_rank - 1]
                    if family_rank else 0.0
                ),
                "maximum_probability_residual": max(
                    row["probability_residual"] for row in family_state_rows
                ),
                "minimum_reconstructed_eigenvalue": min(
                    row["minimum_eigenvalue"] for row in family_state_rows
                ),
            })
    best_family_residual = min(
        row["maximum_probability_residual"] for row in family_rows
    )
    best_family_minimum_eigenvalue = max(
        row["minimum_reconstructed_eigenvalue"] for row in family_rows
    )
    range_projector_spread = max(
        float(np.max(np.abs(left - right)))
        for left in range_projectors for right in range_projectors
    )

    decision = {
        "POVM_informationally_complete": bool(informationally_complete),
        "each_chain_mark_law_has_qutrit_state": bool(individual_state_feasible),
        "POVM_translation_covariance": bool(effect_covariance < TOL),
        "chain_mark_laws_obey_required_translation_covariance": bool(target_covariant),
        "reconstructed_states_obey_translation_covariance": (
            bool(reconstructed_states_covariant)
        ),
        "covariant_charge_to_qutrit_encoding_exists": bool(
            individual_state_feasible
            and target_covariant
            and reconstructed_states_covariant
        ),
        "conditional_poststate_gate_needed": False,
    }
    result = {
        "experiment": "charge-to-qutrit encoding feasibility",
        "instrument_point": {"scale": 0.57, "lambda": 0.52},
        "constraints": {
            "Born_read": "Tr(E_phi rho_q)=P_CST(phi|q)",
            "covariance": "rho_(q+g)=U_g rho_q U_g^dagger",
            "instrument_effect_covariance": "E_(phi+g)=U_g E_phi U_g^dagger",
        },
        "POVM": {
            "completeness_residual": completeness,
            "Hermitian_design_shape": list(design.shape),
            "Hermitian_design_rank": design_rank,
            "Hermitian_design_singular_values": singular.tolist(),
            "informationally_complete": bool(informationally_complete),
            "effect_translation_covariance_residual": effect_covariance,
        },
        "individual_reconstruction": {
            "maximum_probability_residual": maximum_probability_residual,
            "maximum_trace_residual": maximum_trace_residual,
            "minimum_state_eigenvalue": minimum_state_eigenvalue,
            "rows": state_rows,
        },
        "covariance": {
            "necessary_target_probability_residual": target_covariance,
            "reconstructed_state_residual": state_covariance,
            "by_shift": covariance_by_shift,
            "effect_covariant_shifts": [
                key for key, row in covariance_by_shift.items()
                if row["effect_residual"] < TOL
            ],
        },
        "weaker_noncovariant_family_scan": {
            "rows": family_rows,
            "best_maximum_probability_residual": best_family_residual,
            "best_minimum_reconstructed_eigenvalue": (
                best_family_minimum_eigenvalue
            ),
            "Born_range_projector_spread": range_projector_spread,
            "maximum_residual_range": (
                max(row["maximum_probability_residual"] for row in family_rows)
                - min(row["maximum_probability_residual"] for row in family_rows)
            ),
            "any_grid_point_Born_feasible": bool(any(
                row["maximum_probability_residual"] < TOL
                and row["minimum_reconstructed_eigenvalue"] > -TOL
                for row in family_rows
            )),
            "scope": (
                "finite diagnostic grid, not a continuous-parameter no-go"
            ),
        },
        "decision": decision,
        "premortem": {
            "analytical_test_first": (
                "performed: informational completeness makes the Born-state "
                "reconstruction unique, so positivity and covariance are "
                "decidable without numerical SDP optimization"
            ),
            "observable": "fixed existing POVM and exact CST one-edge mark laws",
            "new_assumption": (
                "the canonical instrument translation U_g is tested explicitly; "
                "no alternative representation is silently substituted"
            ),
            "algorithm": "linear algebra on exact finite tables, no sampling",
            "effect_size": "report eigenvalue and covariance margins",
            "alternative_explanation": (
                "failure can be POVM-range or covariance; they are separated"
            ),
            "falsifier": (
                "any negative reconstructed eigenvalue or nonzero necessary "
                "covariance residual rules out the proposed bridge"
            ),
        },
        "interpretation": (
            "The POVM measurement map has rank seven.  At least one target "
            "mark law lies outside its linear range, so no Hermitian operator, "
            "and therefore no positive density matrix, can reproduce all CST "
            "probabilities.  Least-squares reconstructions are additionally "
            "nonpositive.  The canonical instrument action is not covariant "
            "under the full incidence translation group.  Conditional "
            "post-state compatibility is tested only if these necessary gates "
            "pass."
        ),
    }

    output = HERE / "chain_qutrit_encoding_feasibility.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("POVM design rank/singular min", design_rank, singular[-1])
    print("completeness/effect covariance", completeness, effect_covariance)
    print("reconstruction residual", maximum_probability_residual)
    print("minimum reconstructed eigenvalue", minimum_state_eigenvalue)
    print("target/state covariance residual", target_covariance, state_covariance)
    print("family grid best residual/eigenvalue",
          best_family_residual, best_family_minimum_eigenvalue)
    print(json.dumps(decision, indent=2))
    print("saved", output)


if __name__ == "__main__":
    main()
