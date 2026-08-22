"""Can unitality or simple detailed balance select the recoupling rate?"""

from __future__ import annotations

import contextlib
import io
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    network = runpy.run_path(str(HERE / "fusion_tube_causal_network.py"))

STATIC = network["STATIC_KRAUS"]
ADVANCE = network["KRAUS"]


def max_abs(value):
    return float(np.max(np.abs(value)))


def channel(operator, kraus):
    return sum(k @ operator @ k.conj().T for k in kraus)


def superoperator(kraus):
    # Column-vectorization: vec(K X K^dag)=(K^* tensor K)vec(X).
    return sum(np.kron(k.conj(), k) for k in kraus)


def scalar_least_squares(base, direction, target):
    numerator = np.vdot(direction, target - base).real
    denominator = np.vdot(direction, direction).real
    return float(numerator / denominator)


print("=== maximally-mixed/unital selector ===")
identity = np.eye(4, dtype=complex)
static_identity = channel(identity, STATIC)
advance_identity = channel(identity, ADVANCE)
unital_direction = advance_identity - static_identity
static_unital = max_abs(static_identity - identity)
advance_unital = max_abs(advance_identity - identity)
unital_direction_norm = max_abs(unital_direction)
all_mixtures_unital = max(static_unital, advance_unital) < 1e-10
print("static / advance unital residual     : %.6e / %.6e" %
      (static_unital, advance_unital))
print("mixture direction norm               : %.6e" % unital_direction_norm)
print("all convex mixtures unital           : %s" % all_mixtures_unital)


print("\n=== Hilbert-Schmidt detailed-balance selector ===")
static_super = superoperator(STATIC)
advance_super = superoperator(ADVANCE)
static_antisymmetric = static_super - static_super.conj().T
advance_antisymmetric = advance_super - advance_super.conj().T
balance_direction = advance_antisymmetric - static_antisymmetric
r_balance = scalar_least_squares(
    static_antisymmetric, balance_direction, np.zeros_like(static_antisymmetric)
)
best_balance = static_antisymmetric + r_balance * balance_direction
balance_residual = max_abs(best_balance)
endpoint_balance = min(max_abs(static_antisymmetric), max_abs(advance_antisymmetric))
print("least-squares r                       : %.12f" % r_balance)
print("best reversibility residual          : %.6e" % balance_residual)
print("best endpoint residual               : %.6e" % endpoint_balance)


print("\n=== admissible-interval decision ===")
balance_in_interval = 0.0 <= r_balance <= 1.0
print("unital condition rank                : 0 (all mixtures)")
print("balance minimizer in [0,1]           : %s" % balance_in_interval)
print("balance exact at tolerance           : %s" %
      (balance_residual < 1e-10))

# This is a rejection audit: neither attractive condition is allowed to pass
# approximately and then be promoted to a physical selection law.
if not all_mixtures_unital or balance_residual < 1e-6:
    raise AssertionError("equilibrium-condition audit changed character")


print("\nVERDICT")
print("Both endpoint channels are already unital, so unitality has rank zero as a")
print("rate selector: every convex mixture passes.  No mixture is Hilbert-Schmidt")
print("reversible, however.  Simple equilibrium conditions therefore cannot select")
print("the incidence rate; exact reversibility would require an additional")
print("inverse/thermal sector.  The growth arrow is real in this model.")
print("ALL CHECKS PASSED")
