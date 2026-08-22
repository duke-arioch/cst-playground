"""Spatial channel RG for the unresolved recoupling coupling r_F.

Block A--B--C to A--C by putting the eliminated memory B in I/2, applying the
same two-site channel on AB and BC, averaging the two causal orders, and tracing
B.  This prescription is CPTP and reflection symmetric.  I/2 is not fitted:
all microscopic mixtures are unital, so it is their common stationary state.

The script tests closure of the microscopic one-parameter channel family,
identifies generated couplings, and iterates the exact full-channel RG map for
the incidence slow/equal/fast controls.
"""

from __future__ import annotations

import contextlib
import io
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    network = runpy.run_path(str(HERE / "fusion_tube_causal_network.py"))
    incidence = runpy.run_path(str(HERE / "fusion_growth_incidence_rates.py"))

STATIC = network["STATIC_KRAUS"]
ADVANCE = network["KRAUS"]
embed_operator = network["embed_operator"]
partial_density = network["partial_density"]
summaries = incidence["summaries"]

D = 4
I4 = np.eye(D, dtype=complex)


def max_abs(value):
    return float(np.max(np.abs(value)))


def apply_kraus(operator, kraus):
    return sum(k @ operator @ k.conj().T for k in kraus)


def super_from_action(action, dimension=D):
    out = np.zeros((dimension ** 2, dimension ** 2), dtype=complex)
    for row in range(dimension):
        for column in range(dimension):
            basis = np.zeros((dimension, dimension), dtype=complex)
            basis[row, column] = 1.0
            out[:, row * dimension + column] = action(basis).reshape(-1)
    return out


def action_from_super(superoperator, operator):
    return (superoperator @ operator.reshape(-1)).reshape(D, D)


def choi_from_super(superoperator):
    choi = np.zeros((D * D, D * D), dtype=complex)
    for row in range(D):
        for column in range(D):
            basis = np.zeros((D, D), dtype=complex)
            basis[row, column] = 1.0
            output = action_from_super(superoperator, basis)
            choi[row * D:(row + 1) * D,
                 column * D:(column + 1) * D] = output
    return (choi + choi.conj().T) / 2.0


def kraus_from_super(superoperator, tolerance=1e-11):
    choi = choi_from_super(superoperator)
    eigenvalues, eigenvectors = np.linalg.eigh(choi)
    if np.min(eigenvalues) < -1e-9:
        raise AssertionError("coarse channel Choi matrix is not positive")
    kraus = []
    for value, vector in zip(eigenvalues, eigenvectors.T):
        if value > tolerance:
            # Choi index is (input,output), hence transpose to K[output,input].
            kraus.append(np.sqrt(value) * vector.reshape(D, D).T)
    return kraus, eigenvalues


STATIC_SUPER = super_from_action(lambda x: apply_kraus(x, STATIC))
ADVANCE_SUPER = super_from_action(lambda x: apply_kraus(x, ADVANCE))
IDENTITY_SUPER = np.eye(D * D, dtype=complex)


def mixture_super(recoupling):
    return (1.0 - recoupling) * STATIC_SUPER + recoupling * ADVANCE_SUPER


def insert_middle(operator):
    """Embed X_AC tensor I_B/2 in A,B,C ordering."""
    out = np.zeros((8, 8), dtype=complex)
    for a in range(2):
        for c in range(2):
            for ap in range(2):
                for cp in range(2):
                    value = operator[2 * a + c, 2 * ap + cp] / 2.0
                    for b in range(2):
                        row = 4 * a + 2 * b + c
                        column = 4 * ap + 2 * b + cp
                        out[row, column] = value
    return out


def block_channel(superoperator):
    kraus, _eigenvalues = kraus_from_super(superoperator)
    kraus_ab = [embed_operator(k, (0, 1), 3) for k in kraus]
    kraus_bc = [embed_operator(k, (1, 2), 3) for k in kraus]

    def pair_channel(operator, full_kraus):
        return sum(k @ operator @ k.conj().T for k in full_kraus)

    def blocked_action(operator):
        lifted = insert_middle(operator)
        forward = pair_channel(pair_channel(lifted, kraus_ab), kraus_bc)
        backward = pair_channel(pair_channel(lifted, kraus_bc), kraus_ab)
        return partial_density(0.5 * (forward + backward), (0, 2), 3)

    return super_from_action(blocked_action)


def channel_diagnostics(superoperator):
    kraus, eigenvalues = kraus_from_super(superoperator)
    tp = max_abs(sum(k.conj().T @ k for k in kraus) - I4)
    unital = max_abs(sum(k @ k.conj().T for k in kraus) - I4)
    rank = int(np.sum(eigenvalues > 1e-10))
    return tp, unital, rank


def real_least_squares(columns, target):
    matrix = np.column_stack([column.reshape(-1) for column in columns])
    real_matrix = np.vstack((matrix.real, matrix.imag))
    real_target = np.concatenate((target.reshape(-1).real, target.reshape(-1).imag))
    coefficients, _residuals, _rank, _singular = np.linalg.lstsq(
        real_matrix, real_target, rcond=None
    )
    fitted = sum(value * column for value, column in zip(coefficients, columns))
    residual = np.linalg.norm(target - fitted) / max(np.linalg.norm(target), 1e-300)
    return coefficients, residual


def microscopic_fit(superoperator):
    # Allow a separate event strength/clock g:
    # S = I + g(S_static-I) + h(S_advance-S_static), r_eff=h/g.
    columns = (STATIC_SUPER - IDENTITY_SUPER, ADVANCE_SUPER - STATIC_SUPER)
    coefficients, residual = real_least_squares(
        columns, superoperator - IDENTITY_SUPER
    )
    g, h = coefficients
    r_effective = h / g if abs(g) > 1e-14 else np.nan
    return float(g), float(r_effective), float(residual)


def depolarizing_super():
    return super_from_action(lambda x: np.trace(x) * I4 / D)


DEPOLARIZING = depolarizing_super()


print("=== RG prescription sanity ===")
reconstruction_residual = 0.0
for source in (STATIC_SUPER, ADVANCE_SUPER, mixture_super(0.448333)):
    kraus, _eigenvalues = kraus_from_super(source)
    rebuilt = super_from_action(lambda x, ks=kraus: apply_kraus(x, ks))
    reconstruction_residual = max(reconstruction_residual, max_abs(rebuilt - source))
identity_block_residual = max_abs(block_channel(IDENTITY_SUPER) - IDENTITY_SUPER)
print("superoperator/Kraus reconstruction   : %.3e" % reconstruction_residual)
print("identity fixed-point residual         : %.3e" % identity_block_residual)
if max(reconstruction_residual, identity_block_residual) > 1e-10:
    raise AssertionError("RG channel conventions are inconsistent")

# Positive control: the RG map is not generically idempotent after two blocks.
rng = np.random.default_rng(260325505)
random_matrix = rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D))
random_unitary, triangular = np.linalg.qr(random_matrix)
random_unitary @= np.diag(np.exp(-1j * np.angle(np.diag(triangular))))
random_super = super_from_action(
    lambda x: random_unitary @ x @ random_unitary.conj().T
)
random_first = block_channel(random_super)
random_second = block_channel(random_first)
random_third = block_channel(random_second)
random_two_to_three = float(
    np.linalg.norm(random_third - random_second) / np.linalg.norm(IDENTITY_SUPER)
)
print("random-unitary block-2 -> block-3    : %.6e" % random_two_to_three)
if random_two_to_three < 1e-5:
    raise AssertionError("RG fixed-family result is a generic blocking artifact")


print("\n=== one-step closure test ===")
GRID = np.linspace(0.0, 1.0, 9)
blocked_grid = [block_channel(mixture_super(value)) for value in GRID]
fit_residuals = []
for value, blocked in zip(GRID, blocked_grid):
    tp, unital, rank = channel_diagnostics(blocked)
    strength, effective, residual = microscopic_fit(blocked)
    fit_residuals.append(residual)
    print("r=%.3f -> g=%+.6f r_eff=%+.6f residual=%.4f rank=%d TP/U=%.1e/%.1e" %
          (value, strength, effective, residual, rank, tp, unital))

centered = np.array([(item - blocked_grid[0]).reshape(-1) for item in blocked_grid])
centered_real = np.hstack((centered.real, centered.imag))
singular = np.linalg.svd(centered_real, compute_uv=False)
affine_rank = int(np.sum(singular > 1e-10 * singular[0]))

# The blocking map uses the channel twice, so an exact quadratic dependence is
# expected.  Recover its coefficients from r=0,1/2,1 and verify the whole grid.
B0 = blocked_grid[0]
B2 = 2.0 * (blocked_grid[-1] - 2.0 * blocked_grid[4] + blocked_grid[0])
B1 = blocked_grid[-1] - B0 - B2
quadratic_residual = max(
    max_abs(blocked - (B0 + value * B1 + value * value * B2))
    for value, blocked in zip(GRID, blocked_grid)
)
print("blocked-family affine rank           : %d" % affine_rank)
print("exact quadratic reconstruction       : %.3e" % quadratic_residual)
print("microscopic-family residual range    : %.4f .. %.4f" %
      (min(fit_residuals), max(fit_residuals)))
if affine_rank != 2 or quadratic_residual > 1e-10:
    raise AssertionError("one-step RG did not generate the expected two couplings")
if min(fit_residuals) < 1e-3:
    raise AssertionError("microscopic one-coupling family unexpectedly closed")


print("\n=== exact full-channel RG iteration ===")
MIXTURES = {
    name: float(summaries[name]["selected"][1])
    for name in ("flip-slow", "equal", "flip-fast")
}
channels = {name: mixture_super(value) for name, value in MIXTURES.items()}
LEVELS = 5
level_spreads = []
level_changes = []
for level in range(LEVELS + 1):
    names = tuple(channels)
    spread = max(
        np.linalg.norm(channels[first] - channels[second])
        / np.linalg.norm(IDENTITY_SUPER)
        for i, first in enumerate(names) for second in names[i + 1:]
    )
    level_spreads.append(float(spread))
    print("level %d inter-law spread %.6f" % (level, spread))
    for name in names:
        channel_now = channels[name]
        tp, unital, rank = channel_diagnostics(channel_now)
        strength, effective, residual = microscopic_fit(channel_now)
        depol_distance = np.linalg.norm(channel_now - DEPOLARIZING) \
            / np.linalg.norm(IDENTITY_SUPER)
        print("  %-9s rank=%2d depol=%.6f fit(g,r,res)=%.4f %.4f %.4f TP/U=%.1e/%.1e" %
              (name, rank, depol_distance, strength, effective, residual, tp, unital))
    if level < LEVELS:
        next_channels = {name: block_channel(value) for name, value in channels.items()}
        changes = {
            name: float(np.linalg.norm(next_channels[name] - channels[name])
                        / np.linalg.norm(IDENTITY_SUPER))
            for name in channels
        }
        level_changes.append(changes)
        print("  block change: %s" % " ".join(
            "%s=%.3e" % (name, changes[name]) for name in names
        ))
        channels = next_channels

spread_ratio = level_spreads[-1] / level_spreads[0]
print("spread level-5 / level-0             : %.6f" % spread_ratio)
if max(level_spreads) > 10.0:
    raise AssertionError("RG iteration became numerically unstable")


print("\n=== infrared fixed-channel decision ===")
fixed_residuals = {}
for name, channel_now in channels.items():
    blocked = block_channel(channel_now)
    fixed_residual = float(np.linalg.norm(blocked - channel_now)
                           / np.linalg.norm(IDENTITY_SUPER))
    temporal_idempotence = float(np.linalg.norm(channel_now @ channel_now - channel_now)
                                 / np.linalg.norm(IDENTITY_SUPER))
    eigenvalues = np.linalg.eigvals(channel_now)
    fixed_multiplicity = int(np.sum(np.abs(eigenvalues - 1.0) < 1e-9))
    subleading = max(
        (abs(value) for value in eigenvalues if abs(value - 1.0) >= 1e-9),
        default=0.0,
    )
    normalized_choi = choi_from_super(channel_now) / D
    choi_partial = normalized_choi.reshape(D, D, D, D) \
        .transpose(0, 3, 2, 1).reshape(D * D, D * D)
    partial_eigenvalues = np.linalg.eigvalsh(
        (choi_partial + choi_partial.conj().T) / 2.0
    )
    choi_negativity = float(np.sum(np.maximum(0.0, -partial_eigenvalues)))
    fixed_residuals[name] = fixed_residual
    print("%-9s RG-fixed=%.3e temporal-idem=%.3e fixed-mult=%d sublead=%.6f" %
          (name, fixed_residual, temporal_idempotence,
           fixed_multiplicity, subleading))
    print("%-9s normalized-Choi negativity      : %.6f" %
          ("", choi_negativity))

final_spread = level_spreads[-1]
if max(fixed_residuals.values()) > 1e-10:
    raise AssertionError("full-channel flow did not reach an RG fixed channel")
if final_spread < 1e-3:
    raise AssertionError("distinct microscopic laws unexpectedly became universal")


print("\n=== infrared retained algebra ===")
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
PAULIS = {name: matrix for name, matrix in zip("IXYZ", (I2, X, Y, Z))}
PAULI_PRODUCTS = {
    first + second: np.kron(PAULIS[first], PAULIS[second])
    for first in PAULIS for second in PAULIS
}


def retained_bit(superoperator, dual=False):
    operator = superoperator.conj().T if dual else superoperator
    _u, singular, vh = np.linalg.svd(operator - IDENTITY_SUPER)
    nullity = int(np.sum(singular < 1e-9))
    basis = vh[-nullity:].conj().T
    projector = basis @ basis.conj().T
    best = None
    best_norm = 0.0
    for label, pauli in PAULI_PRODUCTS.items():
        if label == "II":
            continue
        candidate = (projector @ pauli.reshape(-1)).reshape(D, D)
        candidate = (candidate + candidate.conj().T) / 2.0
        candidate -= np.trace(candidate) * I4 / D
        norm = float(np.sqrt(np.trace(candidate.conj().T @ candidate).real / D))
        if norm > best_norm:
            best = candidate / norm
            best_norm = norm
    residual = max_abs(action_from_super(operator, best) - best)
    coefficients = {
        label: np.trace(pauli.conj().T @ best) / D
        for label, pauli in PAULI_PRODUCTS.items()
    }
    return best, residual, coefficients


state_bits = {}
observable_bits = {}
for name, channel_now in channels.items():
    state_bit, state_residual, state_coefficients = retained_bit(channel_now)
    observable_bit, observable_residual, observable_coefficients = retained_bit(
        channel_now, dual=True
    )
    state_bits[name] = state_bit
    observable_bits[name] = observable_bit
    square_residual = min(
        max_abs(state_bit @ state_bit - I4),
        max_abs(state_bit @ state_bit + I4),
    )
    leading_state = sorted(
        ((abs(value), label, value) for label, value in state_coefficients.items()
         if label != "II"), reverse=True
    )[:3]
    leading_observable = sorted(
        ((abs(value), label, value) for label, value in observable_coefficients.items()
         if label != "II"), reverse=True
    )[:3]
    print("%-9s fixed state/observable residual : %.3e / %.3e" %
          (name, state_residual, observable_residual))
    print("%-9s state Pauli support             : %s" %
          ("", " ".join("%s=%+.6f" % (label, value.real)
                         for _size, label, value in leading_state)))
    print("%-9s observable Pauli support        : %s" %
          ("", " ".join("%s=%+.6f" % (label, value.real)
                         for _size, label, value in leading_observable)))
    print("%-9s involution residual             : %.3e" % ("", square_residual))

state_overlaps = []
observable_overlaps = []
names = tuple(channels)
for index, first in enumerate(names):
    for second in names[index + 1:]:
        state_overlaps.append(abs(np.trace(
            state_bits[first].conj().T @ state_bits[second]
        ) / D))
        observable_overlaps.append(abs(np.trace(
            observable_bits[first].conj().T @ observable_bits[second]
        ) / D))
print("cross-law state-bit overlap range    : %.6f .. %.6f" %
      (min(state_overlaps), max(state_overlaps)))
print("cross-law observable overlap range   : %.6f .. %.6f" %
      (min(observable_overlaps), max(observable_overlaps)))
if min(state_overlaps + observable_overlaps) < 0.999999:
    raise AssertionError("infrared laws do not retain a common classical bit")


print("\nVERDICT")
print("The one-parameter microscopic family is not RG closed, even after allowing")
print("an independent clock strength.  One spatial block generates an exact")
print("quadratic two-direction family and higher Choi rank.  Therefore r_F cannot")
print("have a meaningful scalar beta function by itself: coarse graining generates")
print("additional channel couplings.  The full-channel flow reaches a nontrivial")
print("RG-fixed family after two blocks, not one universal point: slow/equal/fast")
print("laws remain separated, but share the same two-dimensional retained algebra")
print("(identity plus one classical bit).  Any reduced RG must therefore retain at")
print("least the generated second coupling rather than fitting or selecting r alone.")
print("ALL CHECKS PASSED")
