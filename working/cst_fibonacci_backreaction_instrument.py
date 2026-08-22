"""Quantum-to-growth backreaction on a completed CST Hasse cycle.

The four-element diamond has three Z3 cycle-flux completions inside every
fixed vertex-charge fibre.  This script lets the protected Fibonacci
tube-right qubit control their relative weights through the extremal
S3-covariant trine instrument

    E_k = (I + n_k . sigma)/3,   k in Z3,
    K_k = sqrt(E_k).

The clock rotation sends k->k+1 and charge conjugation sends k->-k.  The
instrument is embedded in the seven-dimensional tube regular space, acts
uniformly on its three scalar sectors, and acts only on M2-right in the matrix
block.  Every flux-resolved complete diamond is audited under both orders of
the incomparable middle births; checking only the summed channel would be too
weak.

Scope: this is a local CP backreaction instrument for one completed diamond,
not yet a proof of a full Rideout--Sorkin/S&S-compatible sequential law.
"""

from __future__ import annotations

import contextlib
import io
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    cycle = runpy.run_path(str(HERE / "cst_fibonacci_cycle_holonomy.py"))

F = cycle["F"]
R = cycle["R"]
I2 = cycle["I2"]
X2 = cycle["X2"]
Z2 = cycle["Z2"]
Y2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
ROTATION = cycle["ROTATION"]
REFLECTION = cycle["REFLECTION"]
TUBE_DIM = cycle["TUBE_DIM"]
MATRIX_OFFSET = cycle["MATRIX_OFFSET"]
SCALAR_SPINS = cycle["SCALAR_SPINS"]
CYCLE = cycle["CYCLE"]
vertex_charges = cycle["vertex_charges"]
cycle_flux = cycle["cycle_flux"]
coupled_tube_event = cycle["coupled_tube_event"]
tube_expectation = cycle["tube_expectation"]
matrix_units = cycle["matrix_units"]
max_abs = cycle["max_abs"]

TOL = 4e-11


def positive_sqrt(matrix):
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    if eigenvalues[0] < -1e-12:
        raise ValueError("matrix is not positive")
    return ((eigenvectors * np.sqrt(np.maximum(eigenvalues, 0.0)))
            @ eigenvectors.conj().T)


def trine_effects(sharpness=1.0):
    seed = (I2 + sharpness * X2) / 3.0
    return tuple(
        np.linalg.matrix_power(ROTATION, k)
        @ seed
        @ np.linalg.matrix_power(ROTATION.conj().T, k)
        for k in range(3)
    )


def right_instrument_kraus():
    # At the extremal point E_k=(2/3)P_k with P_k rank one, hence
    # sqrt(E_k)=sqrt(2/3)P_k=sqrt(3/2)E_k exactly.  This avoids arbitrary
    # eigenvectors in the numerically zero eigenspace spoiling covariance.
    return tuple(np.sqrt(3.0 / 2.0) * effect
                 for effect in trine_effects(1.0))


def right_kraus_at_sharpness(sharpness):
    """Stable positive square roots for the full covariant trine family."""
    if not 0.0 <= sharpness <= 1.0:
        raise ValueError("sharpness must lie in [0,1]")
    kraus = []
    extremal = trine_effects(1.0)
    for effect_one in extremal:
        projector = 1.5 * effect_one
        kraus.append(
            np.sqrt((1.0 + sharpness) / 3.0) * projector
            + np.sqrt((1.0 - sharpness) / 3.0) * (I2 - projector)
        )
    return tuple(kraus)


def tube_instrument_kraus(right_kraus):
    out = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
    for block in range(3):
        out[block, block] = 1.0 / np.sqrt(3.0)
    out[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(I2, right_kraus)
    return out


def tube_right_symmetry(right_operator):
    out = np.eye(TUBE_DIM, dtype=complex)
    out[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(I2, right_operator)
    return out


def left_only_paths():
    # The flux is now selected by the instrument.  The completed geometric
    # histories therefore carry only the marked Fibonacci transport; their
    # right action is the identity before the flux-resolved Kraus map.
    middle_a = coupled_tube_event(R, 0)
    middle_b = coupled_tube_event(F @ R @ F, 0)
    close = coupled_tube_event(F, 0)
    return close @ middle_b @ middle_a, close @ middle_a @ middle_b


def projector_from_effect(effect):
    # At sharpness one, E_k=(2/3)P_k.
    return 1.5 * effect


def probabilities(effects, density):
    return np.array([np.trace(effect @ density).real for effect in effects])


def mutual_information(channel):
    joint = np.asarray(channel, dtype=float) / channel.shape[0]
    input_marginal = np.sum(joint, axis=1)
    output_marginal = np.sum(joint, axis=0)
    value = 0.0
    for row in range(joint.shape[0]):
        for col in range(joint.shape[1]):
            p = joint[row, col]
            if p > 0:
                value += p * np.log2(
                    p / (input_marginal[row] * output_marginal[col])
                )
    return float(value)


def bell_negativity(kraus):
    bell = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / np.sqrt(2.0)
    density = np.outer(bell, bell.conj())
    output = np.zeros((4, 4), dtype=complex)
    for operator in kraus:
        full = np.kron(operator, I2)
        output += full @ density @ full.conj().T
    partial_transpose = output.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    eigenvalues = np.linalg.eigvalsh(partial_transpose)
    return float(-np.sum(eigenvalues[eigenvalues < 0.0]))


def main():
    print("=== extremal S3-covariant trine POVM ===")
    effects = trine_effects(1.0)
    right_kraus = right_instrument_kraus()
    completeness = max_abs(sum(effects) - I2)
    effect_min = min(float(np.linalg.eigvalsh(effect)[0]) for effect in effects)
    effect_max = max(float(np.linalg.eigvalsh(effect)[-1]) for effect in effects)
    square_root_residual = max(
        max_abs(kraus.conj().T @ kraus - effect)
        for kraus, effect in zip(right_kraus, effects)
    )
    effect_span_rank = int(np.linalg.matrix_rank(
        np.column_stack([effect.reshape(-1) for effect in effects]), tol=1e-10
    ))
    rotation_covariance = max(
        max_abs(ROTATION @ effects[k] @ ROTATION.conj().T
                - effects[(k + 1) % 3])
        for k in range(3)
    )
    reflection_covariance = max(
        max_abs(REFLECTION @ effects[k] @ REFLECTION
                - effects[(-k) % 3])
        for k in range(3)
    )
    kraus_rotation_covariance = max(
        max_abs(ROTATION @ right_kraus[k] @ ROTATION.conj().T
                - right_kraus[(k + 1) % 3])
        for k in range(3)
    )
    kraus_reflection_covariance = max(
        max_abs(REFLECTION @ right_kraus[k] @ REFLECTION
                - right_kraus[(-k) % 3])
        for k in range(3)
    )
    print("effect spectrum min/max                   : %+.3e / %.6f" %
          (effect_min, effect_max))
    print("POVM completeness / sqrt residual         : %.3e / %.3e" %
          (completeness, square_root_residual))
    print("effect span rank                          : %d" % effect_span_rank)
    print("effect rotation/reflection covariance     : %.3e / %.3e" %
          (rotation_covariance, reflection_covariance))
    print("Kraus rotation/reflection covariance      : %.3e / %.3e" %
          (kraus_rotation_covariance, kraus_reflection_covariance))
    if max(completeness, max(0.0, -effect_min), square_root_residual,
           rotation_covariance, reflection_covariance,
           kraus_rotation_covariance, kraus_reflection_covariance) > TOL:
        raise AssertionError("trine instrument is not positive and S3 covariant")
    if abs(effect_max - 2.0 / 3.0) > TOL or effect_span_rank != 3:
        raise AssertionError("POVM is not the extremal rank-one trine")

    print("\n=== tube-algebra CP instrument ===")
    tube_kraus = tuple(tube_instrument_kraus(k) for k in right_kraus)
    tp_residual = max_abs(
        sum(k.conj().T @ k for k in tube_kraus) - np.eye(TUBE_DIM)
    )
    unital_residual = max_abs(
        sum(k @ k.conj().T for k in tube_kraus) - np.eye(TUBE_DIM)
    )
    min_choi = min(
        float(np.linalg.eigvalsh(
            np.outer(k.reshape(-1), k.reshape(-1).conj())
        )[0])
        for k in tube_kraus
    )
    range_intertwining = 0.0
    for kraus in tube_kraus:
        for unit in matrix_units(TUBE_DIM):
            range_intertwining = max(
                range_intertwining,
                max_abs(
                    tube_expectation(kraus @ unit @ kraus.conj().T)
                    - kraus @ tube_expectation(unit) @ kraus.conj().T
                ),
            )
    group_rotation = tube_right_symmetry(ROTATION)
    group_reflection = tube_right_symmetry(REFLECTION)
    tube_rotation_covariance = max(
        max_abs(group_rotation @ tube_kraus[k] @ group_rotation.conj().T
                - tube_kraus[(k + 1) % 3])
        for k in range(3)
    )
    tube_reflection_covariance = max(
        max_abs(group_reflection @ tube_kraus[k] @ group_reflection
                - tube_kraus[(-k) % 3])
        for k in range(3)
    )
    print("TP / unital residual                      : %.3e / %.3e" %
          (tp_residual, unital_residual))
    print("minimum single-outcome Choi eigenvalue    : %+.3e" % min_choi)
    print("expectation-instrument intertwiner         : %.3e" %
          range_intertwining)
    print("tube rotation/reflection covariance       : %.3e / %.3e" %
          (tube_rotation_covariance, tube_reflection_covariance))
    if max(tp_residual, unital_residual, max(0.0, -min_choi),
           range_intertwining, tube_rotation_covariance,
           tube_reflection_covariance) > TOL:
        raise AssertionError("tube instrument is not CPTP/covariant")

    print("\n=== flux-resolved complete-diamond covariance ===")
    path_ab, path_ba = left_only_paths()
    raw_path_defect = max_abs(path_ab - path_ba)
    outcome_residuals = []
    outcome_effect_residual = 0.0
    formula_residual = 0.0
    summed_residual = 0.0
    for outcome, kraus in enumerate(tube_kraus):
        a = kraus @ path_ab
        b = kraus @ path_ba
        outcome_effect_residual = max(
            outcome_effect_residual,
            max_abs(a.conj().T @ a - b.conj().T @ b),
        )
        worst = 0.0
        for unit in matrix_units(TUBE_DIM):
            upper = tube_expectation(a.conj().T @ unit @ a)
            lower = tube_expectation(b.conj().T @ unit @ b)
            predicted = kraus.conj().T @ tube_expectation(unit) @ kraus
            worst = max(worst, max_abs(upper - lower))
            formula_residual = max(
                formula_residual,
                max_abs(upper - predicted),
                max_abs(lower - predicted),
            )
        outcome_residuals.append(worst)
    for unit in matrix_units(TUBE_DIM):
        upper = sum(
            tube_expectation((k @ path_ab).conj().T @ unit @ (k @ path_ab))
            for k in tube_kraus
        )
        lower = sum(
            tube_expectation((k @ path_ba).conj().T @ unit @ (k @ path_ba))
            for k in tube_kraus
        )
        summed_residual = max(summed_residual, max_abs(upper - lower))
    complete_tp_ab = max_abs(
        sum((k @ path_ab).conj().T @ (k @ path_ab) for k in tube_kraus)
        - np.eye(TUBE_DIM)
    )
    complete_tp_ba = max_abs(
        sum((k @ path_ba).conj().T @ (k @ path_ba) for k in tube_kraus)
        - np.eye(TUBE_DIM)
    )
    print("raw microscopic path defect               : %.6f" % raw_path_defect)
    print("outcome-resolved residuals                : %s" %
          ["%.2e" % value for value in outcome_residuals])
    print("outcome effect / formula residual          : %.3e / %.3e" %
          (outcome_effect_residual, formula_residual))
    print("summed-channel path residual               : %.3e" % summed_residual)
    print("complete-diamond TP residuals              : %.3e / %.3e" %
          (complete_tp_ab, complete_tp_ba))
    if raw_path_defect < 0.1:
        raise AssertionError("backreaction diamond is accidentally path-flat")
    if max(*outcome_residuals, outcome_effect_residual, formula_residual,
           summed_residual, complete_tp_ab, complete_tp_ba) > TOL:
        raise AssertionError("flux-resolved instrument depends on growth order")

    print("\n=== quantum state -> fixed-charge growth weights ===")
    projectors = tuple(projector_from_effect(effect) for effect in effects)
    response = np.array([
        probabilities(effects, state) for state in projectors
    ])
    uniform = probabilities(effects, I2 / 2.0)
    expected_response = np.full((3, 3), 1.0 / 6.0)
    np.fill_diagonal(expected_response, 2.0 / 3.0)
    response_residual = max_abs(response - expected_response)
    total_variation = max(
        0.5 * float(np.sum(np.abs(row - uniform))) for row in response
    )
    information_bits = mutual_information(response)
    fixed_charge_configs = tuple(
        tuple(int(x) % 3 for x in k * CYCLE) for k in range(3)
    )
    same_charge = len({vertex_charges(edges)
                       for edges in fixed_charge_configs}) == 1
    flux_labels = tuple(cycle_flux(edges) for edges in fixed_charge_configs)

    post_state_fidelity = 1.0
    for outcome, kraus in enumerate(right_kraus):
        target = projectors[outcome]
        for input_state in projectors:
            unnormalized = kraus @ input_state @ kraus.conj().T
            probability = float(np.trace(unnormalized).real)
            state = unnormalized / probability
            post_state_fidelity = min(
                post_state_fidelity,
                float(np.trace(target @ state).real),
            )
    print("aligned-state response matrix:\n%s" % np.round(response, 6))
    print("maximally mixed growth weights             : %s" %
          np.round(uniform, 6))
    print("response residual / total variation        : %.3e / %.6f" %
          (response_residual, total_variation))
    print("state-to-flux mutual information           : %.6f bits" %
          information_bits)
    print("same charge / flux labels                  : %s / %s" %
          (same_charge, flux_labels))
    print("post-outcome flux-state fidelity           : %.6f" %
          post_state_fidelity)
    if response_residual > TOL or not same_charge or flux_labels != (0, 1, 2):
        raise AssertionError("instrument does not weight fixed-charge fluxes")
    if total_variation < 0.2 or information_bits < 0.2:
        raise AssertionError("quantum backreaction signal is negligible")
    if abs(post_state_fidelity - 1.0) > TOL:
        raise AssertionError("instrument outcome does not encode its flux")

    print("\n=== backreaction--quantum-memory tradeoff ===")
    sharpness_grid = np.linspace(0.0, 1.0, 101)
    tradeoff = []
    family_residual = 0.0
    for sharpness in sharpness_grid:
        family_effects = trine_effects(float(sharpness))
        family_kraus = right_kraus_at_sharpness(float(sharpness))
        family_residual = max(
            family_residual,
            max_abs(sum(family_effects) - I2),
            max_abs(sum(k.conj().T @ k for k in family_kraus) - I2),
            max(
                max_abs(ROTATION @ family_effects[k] @ ROTATION.conj().T
                        - family_effects[(k + 1) % 3])
                for k in range(3)
            ),
        )
        signal = sharpness / 3.0
        negativity = bell_negativity(family_kraus)
        analytic_negativity = 0.5 * np.sqrt(max(0.0, 1.0 - sharpness ** 2))
        family_residual = max(
            family_residual, abs(negativity - analytic_negativity)
        )
        tradeoff.append((float(sharpness), signal, negativity))
    extremal_negativity = tradeoff[-1][2]
    identity_signal, identity_negativity = tradeoff[0][1], tradeoff[0][2]
    balanced_eta = 1.0 / np.sqrt(2.0)
    balanced_signal = balanced_eta / 3.0
    balanced_negativity = 0.5 * np.sqrt(1.0 - balanced_eta ** 2)
    quantum_backreaction_points = sum(
        signal > 1e-12 and negativity > 1e-12
        for _eta, signal, negativity in tradeoff
    )
    print("family analytic/covariance residual        : %.3e" % family_residual)
    print("eta=0 signal / Bell negativity            : %.6f / %.6f" %
          (identity_signal, identity_negativity))
    print("eta=1 signal / Bell negativity            : %.6f / %.6f" %
          (1.0 / 3.0, extremal_negativity))
    print("0<eta<1 quantum-backreaction grid points  : %d / 99" %
          quantum_backreaction_points)
    print("eta=1/sqrt(2) signal / negativity         : %.6f / %.6f" %
          (balanced_signal, balanced_negativity))
    if family_residual > TOL:
        raise AssertionError("unsharp covariant family failed certification")
    if identity_signal > TOL or abs(identity_negativity - 0.5) > TOL:
        raise AssertionError("zero-backreaction endpoint is not the identity")
    if extremal_negativity > TOL or quantum_backreaction_points != 99:
        raise AssertionError("quantum-memory tradeoff was misclassified")

    print("\n=== falsifying controls ===")
    uniform_effects = trine_effects(0.0)
    uniform_signal = max(
        0.5 * float(np.sum(np.abs(probabilities(uniform_effects, state)
                                     - np.ones(3) / 3.0)))
        for state in projectors
    )
    over_sharp_min = min(
        float(np.linalg.eigvalsh(effect)[0])
        for effect in trine_effects(1.1)
    )

    # A trine read placed on tube-left instead of tube-right makes the outcome
    # weights depend on which microscopic Fibonacci word was used.
    left_kraus = []
    for rk in right_kraus:
        lk = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
        for block in range(3):
            lk[block, block] = 1.0 / np.sqrt(3.0)
        lk[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(rk, I2)
        left_kraus.append(lk)
    left_path_effect_defect = 0.0
    for lk in left_kraus:
        effect_ab = path_ab.conj().T @ lk.conj().T @ lk @ path_ab
        effect_ba = path_ba.conj().T @ lk.conj().T @ lk @ path_ba
        left_path_effect_defect = max(
            left_path_effect_defect, max_abs(effect_ab - effect_ba)
        )

    # A coordinate-fixed Z seed is not a normalized Z3 orbit POVM because it
    # commutes with the clock rotation instead of producing three outcomes.
    bad_seed = (I2 + Z2) / 3.0
    bad_orbit = tuple(
        np.linalg.matrix_power(ROTATION, k) @ bad_seed
        @ np.linalg.matrix_power(ROTATION.conj().T, k)
        for k in range(3)
    )
    bad_orbit_normalization = max_abs(sum(bad_orbit) - I2)
    print("uniform-instrument growth signal           : %.6f" % uniform_signal)
    print("over-sharp minimum effect eigenvalue       : %+.6f" % over_sharp_min)
    print("tube-left outcome path defect              : %.6f" %
          left_path_effect_defect)
    print("coordinate-fixed orbit normalization defect: %.6f" %
          bad_orbit_normalization)
    if uniform_signal > TOL or over_sharp_min > -0.01:
        raise AssertionError("sharpness controls did not separate signal/positivity")
    if min(left_path_effect_defect, bad_orbit_normalization) < 0.1:
        raise AssertionError("location/covariance control did not fail")

    result = {
        "experiment": "S3-covariant CP backreaction on fixed-charge cycle flux",
        "povm": {
            "effect_spectrum": [effect_min, effect_max],
            "completeness_residual": completeness,
            "effect_span_rank": effect_span_rank,
            "rotation_covariance": rotation_covariance,
            "reflection_covariance": reflection_covariance,
        },
        "tube_instrument": {
            "tp_residual": tp_residual,
            "unital_residual": unital_residual,
            "min_choi_eigenvalue": min_choi,
            "expectation_intertwining": range_intertwining,
        },
        "complete_diamond": {
            "raw_path_defect": raw_path_defect,
            "outcome_resolved_residuals": outcome_residuals,
            "outcome_effect_residual": outcome_effect_residual,
            "formula_residual": formula_residual,
            "summed_path_residual": summed_residual,
            "tp_residuals": [complete_tp_ab, complete_tp_ba],
        },
        "backreaction": {
            "aligned_response": response.tolist(),
            "maximally_mixed_response": uniform.tolist(),
            "total_variation_from_uniform": total_variation,
            "mutual_information_bits": information_bits,
            "post_outcome_fidelity": post_state_fidelity,
            "fixed_charge_flux_labels": flux_labels,
        },
        "memory_tradeoff": {
            "family_residual": family_residual,
            "formula": {
                "total_variation": "eta/3",
                "bell_negativity": "sqrt(1-eta^2)/2",
            },
            "extremal_eta_1_negativity": extremal_negativity,
            "identity_eta_0_negativity": identity_negativity,
            "strict_quantum_backreaction_interval": "0 < eta < 1",
            "balanced_benchmark": {
                "eta": balanced_eta,
                "total_variation": balanced_signal,
                "bell_negativity": balanced_negativity,
            },
        },
        "controls": {
            "uniform_signal": uniform_signal,
            "over_sharp_min_eigenvalue": over_sharp_min,
            "tube_left_path_defect": left_path_effect_defect,
            "bad_orbit_normalization": bad_orbit_normalization,
        },
        "scope": (
            "This proves a local positive normalized S3-covariant instrument "
            "whose tube-right state changes the relative weights of complete "
            "fixed-charge cycle-flux histories, outcome by outcome independently "
            "of linear extension. The extremal eta=1 instrument is entanglement "
            "breaking; persistent quantum backreaction requires 0<eta<1, and "
            "the theory has not yet fixed eta. It also does not yet prove "
            "extension to an arbitrary causet or all Rideout--Sorkin/S&S axioms."
        ),
    }
    output = HERE / "cst_fibonacci_backreaction_instrument.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("\nVERDICT")
    print("The covariant trine family supplies the missing local backreaction arrow:")
    print("tube-right changes the relative probabilities of the three fixed-charge")
    print("cycle completions, while every outcome-resolved complete diamond is CP,")
    print("normalised, S3/orientation covariant and independent of linear extension.")
    print("The extremal eta=1 member is entanglement breaking.  Genuine persistent")
    print("quantum backreaction occupies 0<eta<1, leaving one coupling strength to")
    print("derive.  Arbitrary-causet sewing and full S&S/Rideout--Sorkin consistency")
    print("also remain open gates.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
