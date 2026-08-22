"""Audit the tempting identification of kernel rates with event hazards.

Incidence leaves one positive hazard per inequivalent local closure.  A natural
attempt is to extract those hazards from the full-density Turaev--Viro kernel
recursion.  This script tests that attempt and refutes it: the exact identity
is a backward pullback T^dag w_after = alpha w_before, not a forward isometry.
Euclidean branch norms, pullback amplitudes, and kernel rates |alpha|^2 give
different closure mixtures, and the buried-vertex exponent changes a kernel
rate without changing its shape.  A separate instrument/recording principle
is therefore required before any of them can be called an event frequency.
"""

from __future__ import annotations

import contextlib
import io
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    exponents = runpy.run_path(str(HERE / "fusion_selection_exponents.py"))
    incidence = runpy.run_path(str(HERE / "fusion_growth_incidence_rates.py"))

FIB = exponents["FIB"]
ALL_MOVE_TYPES = exponents["ALL_MOVE_TYPES"]
transfer_with_exponents = exponents["transfer_with_exponents"]
boundary_density_state = exponents["boundary_density_state"]


def max_abs(value):
    return float(np.max(np.abs(value)))


print("=== full-density pullback versus forward branches ===")
gains = {}
alphas = {}
orthogonal_fractions = {}
pullback_residual = 0.0
for name, build_before, build_after in ALL_MOVE_TYPES:
    before, after = build_before(), build_after()
    transfer, states_before, states_after = transfer_with_exponents(
        before, after, FIB, 1.0, 1.0
    )
    w_before = boundary_density_state(before, FIB, 1.0)
    w_after = boundary_density_state(after, FIB, 1.0)
    if len(w_before) != len(states_before) or len(w_after) != len(states_after):
        raise AssertionError("boundary state/transfer ordering mismatch")
    forward = transfer @ w_before
    gain = float(np.vdot(forward, forward).real / np.vdot(w_before, w_before).real)
    alpha = float(np.vdot(w_before, transfer.T @ w_after).real
                  / np.vdot(w_before, w_before).real)
    projection = w_after * (np.vdot(w_after, forward) / np.vdot(w_after, w_after))
    orthogonal_fraction = float(
        np.linalg.norm(forward - projection) / np.linalg.norm(forward)
    )
    local_pullback = max_abs(transfer.T @ w_after - alpha * w_before) \
        / max(max_abs(alpha * w_before), 1e-300)
    pullback_residual = max(pullback_residual, local_pullback)
    gains[name] = gain
    alphas[name] = alpha
    orthogonal_fractions[name] = orthogonal_fraction
    print("%-14s gain / alpha / orthogonal     : %.12f / %.12f / %.6f" %
          (name, gain, alpha, orthogonal_fraction))

representative_residual = abs(gains["vertex swap"] - gains["pillow return"])
alpha_representative_residual = abs(
    alphas["vertex swap"] - alphas["pillow return"]
)
forward_obstruction = max(orthogonal_fractions.values())
print("pullback residual                    : %.3e" % pullback_residual)
print("3->1 representative residual         : %.3e" % representative_residual)
print("largest forward orthogonal fraction  : %.6f" % forward_obstruction)
if max(pullback_residual, representative_residual,
       alpha_representative_residual) > 1e-10:
    raise AssertionError("TV pullback identity or closure equivalence failed")
if forward_obstruction < 0.1:
    raise AssertionError("forward-isometry positive control is inactive")


print("\n=== inequivalent probability prescriptions ===")
sample = incidence["SphereBoundary"].tetrahedron()
sample.apply(0, sample.moves_13()[0])
sample.apply(1, sample.moves_22()[0])
counts = np.asarray(sample.move_counts(), dtype=float)
closure_vectors = {
    "Euclidean gain": np.array([
        gains["1->3"], gains["2->2"],
        0.5 * (gains["vertex swap"] + gains["pillow return"]),
    ]),
    "pull amplitude": np.abs(np.array([
        alphas["1->3"], alphas["2->2"],
        0.5 * (alphas["vertex swap"] + alphas["pillow return"]),
    ])),
}
closure_vectors["kernel rate"] = closure_vectors["pull amplitude"] ** 2
recoupling_fractions = {}
for name, vector in closure_vectors.items():
    probabilities = counts * vector
    probabilities /= np.sum(probabilities)
    recoupling_fractions[name] = probabilities[1]
    print("%-15s hazards                         : %.6f %.6f %.6f" %
          (name, *vector))
    print("%-15s sample closure probabilities    : %.6f %.6f %.6f" %
          ("", *probabilities))
prescription_gap = max(recoupling_fractions.values()) - min(
    recoupling_fractions.values()
)
print("recoupling-prescription gap          : %.6f" % prescription_gap)
if prescription_gap < 0.1:
    raise AssertionError("probability prescriptions were accidentally equivalent")


print("\n=== buried-vertex rate dial ===")
q_rates = {}
for q in (0.5, 1.0, 1.5):
    q_alpha = {}
    q_residual = 0.0
    for name, build_before, build_after in ALL_MOVE_TYPES:
        before, after = build_before(), build_after()
        transfer, _states_before, _states_after = transfer_with_exponents(
            before, after, FIB, 1.0, q
        )
        w_before = boundary_density_state(before, FIB, 1.0)
        w_after = boundary_density_state(after, FIB, 1.0)
        alpha = float(np.vdot(w_before, transfer.T @ w_after).real
                      / np.vdot(w_before, w_before).real)
        q_residual = max(
            q_residual,
            max_abs(transfer.T @ w_after - alpha * w_before)
            / max(max_abs(alpha * w_before), 1e-300),
        )
        q_alpha[name] = alpha
    vector = np.abs(np.array([
        q_alpha["1->3"], q_alpha["2->2"],
        0.5 * (q_alpha["vertex swap"] + q_alpha["pillow return"]),
    ])) ** 2
    probabilities = counts * vector
    probabilities /= np.sum(probabilities)
    q_rates[q] = probabilities[1]
    print("q=%.1f alphas / kernel recoupling    : %.6f %.6f %.6f / %.6f" %
          (q, q_alpha["1->3"], q_alpha["2->2"],
           0.5 * (q_alpha["vertex swap"] + q_alpha["pillow return"]),
           probabilities[1]))
    if q_residual > 1e-10:
        raise AssertionError("buried-vertex dial broke kernel shape consistency")
q_gap = max(q_rates.values()) - min(q_rates.values())
print("q-dial recoupling gap                : %.6e" % q_gap)
if q_gap < 1e-5:
    raise AssertionError("buried-vertex rate dial is inactive")


print("\nVERDICT")
print("The kernel recursion does not select classical closure hazards.  It fixes")
print("a backward pullback and its normalization rate, but the transfer is not a")
print("forward isometry.  Euclidean norm, pull amplitude, and kernel-rate readings")
print("give inequivalent mixtures, and a consistency-preserving vertex exponent")
print("moves one of those rates.  A physical record instrument, coherent control")
print("law, or an additional detailed-balance principle is still required.")
print("ALL CHECKS PASSED")
