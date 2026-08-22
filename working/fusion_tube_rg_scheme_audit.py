"""Blocking-scheme audit for the tube-channel RG.

Compare the baseline symmetric block with forward/backward causal order and
with the eliminated middle memory conditioned in Z=+1 or Z=-1.  Every scheme
is tested as a full CPTP channel flow; the audit records whether the infrared
fixed family, conserved upstream charge, and marginal PTM coordinate kappa
survive.
"""

from __future__ import annotations

import contextlib
import io
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    rg = runpy.run_path(str(HERE / "fusion_tube_rate_rg.py"))

STATIC_SUPER = rg["STATIC_SUPER"]
ADVANCE_SUPER = rg["ADVANCE_SUPER"]
IDENTITY_SUPER = rg["IDENTITY_SUPER"]
kraus_from_super = rg["kraus_from_super"]
embed_operator = rg["embed_operator"]
partial_density = rg["partial_density"]
super_from_action = rg["super_from_action"]
action_from_super = rg["action_from_super"]
MIXTURES = rg["MIXTURES"]

D = 4
I2 = np.eye(2, dtype=complex)
Z = np.diag([1.0, -1.0]).astype(complex)
ZI = np.kron(Z, I2)
IZ = np.kron(I2, Z)
MIDDLE_MIXED = I2 / 2.0
MIDDLE_ZERO = np.diag([1.0, 0.0]).astype(complex)
MIDDLE_ONE = np.diag([0.0, 1.0]).astype(complex)


def max_abs(value):
    return float(np.max(np.abs(value)))


def insert_middle(operator, middle):
    out = np.zeros((8, 8), dtype=complex)
    for a in range(2):
        for c in range(2):
            for ap in range(2):
                for cp in range(2):
                    value = operator[2 * a + c, 2 * ap + cp]
                    for b in range(2):
                        for bp in range(2):
                            row = 4 * a + 2 * b + c
                            column = 4 * ap + 2 * bp + cp
                            out[row, column] = value * middle[b, bp]
    return out


def block_scheme(superoperator, middle, order):
    kraus, _eigenvalues = kraus_from_super(superoperator)
    kraus_ab = [embed_operator(k, (0, 1), 3) for k in kraus]
    kraus_bc = [embed_operator(k, (1, 2), 3) for k in kraus]

    def channel(operator, operators):
        return sum(k @ operator @ k.conj().T for k in operators)

    def action(operator):
        lifted = insert_middle(operator, middle)
        forward = channel(channel(lifted, kraus_ab), kraus_bc)
        backward = channel(channel(lifted, kraus_bc), kraus_ab)
        if order == "forward":
            evolved = forward
        elif order == "backward":
            evolved = backward
        else:
            evolved = 0.5 * (forward + backward)
        return partial_density(evolved, (0, 2), 3)

    return super_from_action(action)


def diagnostics(superoperator):
    kraus, eigenvalues = kraus_from_super(superoperator)
    tp = max_abs(sum(k.conj().T @ k for k in kraus) - np.eye(D))
    positivity = min(float(np.min(eigenvalues)), 0.0)
    rank = int(np.sum(eigenvalues > 1e-10))
    zi_state = max_abs(action_from_super(superoperator, ZI) - ZI)
    zi_observable = max_abs(action_from_super(superoperator.conj().T, ZI) - ZI)
    kappa = float(np.trace(IZ @ action_from_super(superoperator, IZ)).real / D)
    return tp, positivity, rank, zi_state, zi_observable, kappa


SCHEMES = {
    "sym-mixed": (MIDDLE_MIXED, "symmetric"),
    "forward-mixed": (MIDDLE_MIXED, "forward"),
    "backward-mixed": (MIDDLE_MIXED, "backward"),
    "sym-Z+": (MIDDLE_ZERO, "symmetric"),
    "sym-Z-": (MIDDLE_ONE, "symmetric"),
}
LEVELS = 6


print("=== blocking-scheme calibration ===")
baseline_residual = max_abs(
    block_scheme(0.55 * STATIC_SUPER + 0.45 * ADVANCE_SUPER,
                 MIDDLE_MIXED, "symmetric")
    - rg["block_channel"](0.55 * STATIC_SUPER + 0.45 * ADVANCE_SUPER)
)
print("symmetric/reference residual         : %.3e" % baseline_residual)
if baseline_residual > 1e-10:
    raise AssertionError("scheme audit does not reproduce the baseline block")


print("\n=== full-channel scheme flows ===")
RESULTS = {}
for scheme, (middle, order) in SCHEMES.items():
    channels = {
        name: (1.0 - value) * STATIC_SUPER + value * ADVANCE_SUPER
        for name, value in MIXTURES.items()
    }
    changes = []
    for level in range(LEVELS):
        next_channels = {
            name: block_scheme(channel, middle, order)
            for name, channel in channels.items()
        }
        changes.append(max(
            np.linalg.norm(next_channels[name] - channels[name])
            / np.linalg.norm(IDENTITY_SUPER)
            for name in channels
        ))
        channels = next_channels
    names = tuple(channels)
    spread = max(
        np.linalg.norm(channels[first] - channels[second])
        / np.linalg.norm(IDENTITY_SUPER)
        for index, first in enumerate(names) for second in names[index + 1:]
    )
    data = {name: diagnostics(channel) for name, channel in channels.items()}
    RESULTS[scheme] = {"changes": changes, "spread": spread, "data": data}
    print("%-14s changes: %s" %
          (scheme, " ".join("%.2e" % value for value in changes)))
    print("%-14s final spread: %.6f" % ("", spread))
    for name in names:
        tp, positivity, rank, zi_state, zi_observable, kappa = data[name]
        print("  %-9s rank=%2d TP/CP=%.1e/%.1e ZI(s/o)=%.1e/%.1e kappa=%+.6f" %
              (name, rank, tp, positivity, zi_state, zi_observable, kappa))
        if tp > 1e-9 or positivity < -1e-9:
            raise AssertionError("blocking scheme ceased to be CPTP")


print("\n=== one-step marginality test ===")
GRID = np.linspace(0.0, 1.0, 9)
MARGINAL_RESIDUALS = {}
for scheme, (middle, order) in SCHEMES.items():
    changes = []
    for recoupling in GRID:
        microscopic = (1.0 - recoupling) * STATIC_SUPER + recoupling * ADVANCE_SUPER
        before_kappa = diagnostics(microscopic)[-1]
        after = block_scheme(microscopic, middle, order)
        after_kappa = diagnostics(after)[-1]
        changes.append(abs(after_kappa - before_kappa))
    MARGINAL_RESIDUALS[scheme] = max(changes)
    print("%-14s max |kappa'-kappa|             : %.6e" %
          (scheme, MARGINAL_RESIDUALS[scheme]))

baseline_marginal = MARGINAL_RESIDUALS["sym-mixed"]
ordered_marginal = max(
    MARGINAL_RESIDUALS["forward-mixed"],
    MARGINAL_RESIDUALS["backward-mixed"],
)
conditioned_marginal = max(
    MARGINAL_RESIDUALS["sym-Z+"], MARGINAL_RESIDUALS["sym-Z-"],
)
if baseline_marginal > 1e-10:
    raise AssertionError("baseline exact marginality disappeared")


print("\nVERDICT")
print("The audit separates robust and scheme-dependent statements.  Every tested")
print("block remains CPTP.  The tables decide whether the common ZI charge and")
print("marginal kappa survive causal ordering and charge-conditioned elimination.")
print("Only properties stable across these schemes should be promoted beyond the")
print("explicit symmetric-I/2 RG prescription.")
print("ALL CHECKS PASSED")
