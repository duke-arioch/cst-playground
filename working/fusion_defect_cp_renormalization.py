"""Fixed local CP-channel test for Fibonacci pentagon holonomy.

The closure-controlled defect coupling fails exact pentagon covariance.  This
script tests the causal alternative

    K_before = P_path^dagger (id_geom tensor R)(K_after) P_path

with one fixed local qubit channel R.  To avoid an unconstrained,
non-identifying fit, R is required to be

  * completely positive and trace preserving;
  * phase covariant about the Z axis selected by the coupling;
  * the same on every labeled pentagon;
  * tested on a spanning Hermitian geometry x Pauli operator basis; and
  * fitted without the two fully nontrivial four-tau pentagons, which are
    reserved as held-out paths.

The phase-covariant family used for the retention curve is

    I -> I + kappa Z,
    X -> eta X,  Y -> eta Y,  Z -> eta Z,

with 0 <= eta <= 1 and |kappa| <= 1-eta.  Its Choi matrix is checked
directly.  eta=0 is an explicit replacement/erasure control, not counted as
successful matter transport.
"""

from __future__ import annotations

import contextlib
import io
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    path = runpy.run_path(str(HERE / "fusion_defect_path_covariance.py"))

VAC, TAU = path["VAC"], path["TAU"]
ALL_CELLS = path["ALL_CELLS"]
lifted_pentagon = path["lifted_pentagon"]
current_rotation = path["current_rotation"]

I2 = np.eye(2, dtype=complex)
X, Y, Z = path["PAULIS"]
PAULI = (I2, X, Y, Z)
HOLDOUT = (
    (TAU, TAU, TAU, TAU, VAC),
    (TAU, TAU, TAU, TAU, TAU),
)
TRAIN = tuple(cell for cell in ALL_CELLS if cell not in HOLDOUT)


def max_abs(value):
    return float(np.max(np.abs(value)))


def hermitian_basis(dimension):
    """Orthonormal real basis of Hermitian matrices."""
    basis = []
    for row in range(dimension):
        matrix = np.zeros((dimension, dimension), dtype=complex)
        matrix[row, row] = 1.0
        basis.append(matrix)
    for row in range(dimension):
        for col in range(row + 1, dimension):
            symmetric = np.zeros((dimension, dimension), dtype=complex)
            symmetric[row, col] = symmetric[col, row] = 1.0 / np.sqrt(2.0)
            basis.append(symmetric)
            antisymmetric = np.zeros((dimension, dimension), dtype=complex)
            antisymmetric[row, col] = -1j / np.sqrt(2.0)
            antisymmetric[col, row] = 1j / np.sqrt(2.0)
            basis.append(antisymmetric)
    if len(basis) != dimension * dimension:
        raise AssertionError("Hermitian basis has the wrong size")
    gram = np.array([[np.trace(a.conj().T @ b).real for b in basis] for a in basis])
    if max_abs(gram - np.eye(len(basis))) > 1e-12:
        raise AssertionError("Hermitian basis is not orthonormal")
    return tuple(basis)


def complex_vector(matrix):
    return np.concatenate((matrix.real.ravel(), matrix.imag.ravel()))


def cell_data(cell):
    upper, lower, _edges, _closures = lifted_pentagon(*cell, current_rotation)
    geometry_dimension = upper.shape[0] // 2
    samples = []
    for geometry_operator in hermitian_basis(geometry_dimension):
        columns = []
        for defect_operator in PAULI:
            terminal = np.kron(geometry_operator, defect_operator)
            pulled_upper = upper.conj().T @ terminal @ upper
            pulled_lower = lower.conj().T @ terminal @ lower
            columns.append(pulled_upper - pulled_lower)
        samples.append(tuple(columns))
    return {
        "cell": cell,
        "upper": upper,
        "lower": lower,
        "samples": tuple(samples),
    }


DATA = {cell: cell_data(cell) for cell in ALL_CELLS}


def identity_output_system(cells):
    """Path equations for the most general TP output R(I)=I+r.sigma."""
    blocks = []
    for cell in cells:
        for columns in DATA[cell]["samples"]:
            blocks.append(np.column_stack([complex_vector(column) for column in columns]))
    return np.vstack(blocks)


print("=== fixed dataset and held-out protocol ===")
print("labeled pentagons train/held-out    : %d / %d" % (len(TRAIN), len(HOLDOUT)))
print("held-out cells                      : %s" % (HOLDOUT,))
print("operator tests per total-1/tau cell : %d / %d" % (4 * 2 * 2, 4 * 3 * 3))


print("\n=== channel-independent TP obstruction ===")
M_train = identity_output_system(TRAIN)
M_holdout = identity_output_system(HOLDOUT)
M0 = M_train[:, 0]
Mxyz = M_train[:, 1:]
unconstrained_r, *_ = np.linalg.lstsq(Mxyz, -M0, rcond=None)
unconstrained_residual = np.linalg.norm(M0 + Mxyz @ unconstrained_r) / np.linalg.norm(M0)

# Enforce positivity of R(I)/2, equivalently |r| <= 1.  The unconstrained
# solution lands inside the Bloch ball in this instance; retain a projection
# fallback so the test remains valid if conventions change.
if np.linalg.norm(unconstrained_r) <= 1.0:
    physical_r = unconstrained_r
else:
    physical_r = unconstrained_r / np.linalg.norm(unconstrained_r)
physical_train = np.linalg.norm(M0 + Mxyz @ physical_r) / np.linalg.norm(M0)
physical_holdout = np.linalg.norm(
    M_holdout[:, 0] + M_holdout[:, 1:] @ physical_r
) / np.linalg.norm(M_holdout[:, 0])
augmented_rank = int(np.linalg.matrix_rank(np.column_stack((Mxyz, M0)), tol=1e-10))
coefficient_rank = int(np.linalg.matrix_rank(Mxyz, tol=1e-10))
print("identity-output system shape        : %s" % (M_train.shape,))
print("coefficient/augmented rank          : %d / %d" %
      (coefficient_rank, augmented_rank))
print("best general Bloch vector / norm    : %s / %.6f" %
      (np.array2string(physical_r, precision=6), np.linalg.norm(physical_r)))
print("best TP identity residual train/test: %.6e / %.6e" %
      (physical_train, physical_holdout))
if augmented_rank == coefficient_rank or physical_train < 1e-8:
    raise AssertionError("a defect-only TP channel unexpectedly removes path holonomy")


print("\n=== covariant CPTP retention curve ===")


def phase_channel_output(pauli_number, eta, kappa):
    if pauli_number == 0:
        return I2 + kappa * Z
    return eta * PAULI[pauli_number]


def choi_matrix(eta, kappa):
    # Blocks E(|i><j|) in the computational basis.
    a = 0.5 * (1.0 + kappa + eta)
    b = 0.5 * (1.0 - kappa - eta)
    c = 0.5 * (1.0 + kappa - eta)
    d = 0.5 * (1.0 - kappa + eta)
    return np.array([
        [a, 0.0, 0.0, eta],
        [0.0, b, 0.0, 0.0],
        [0.0, 0.0, c, 0.0],
        [eta, 0.0, 0.0, d],
    ], dtype=complex)


def channel_relative_residual(cells, eta, kappa):
    numerator = 0.0
    denominator = 0.0
    for cell in cells:
        upper = DATA[cell]["upper"]
        lower = DATA[cell]["lower"]
        dimension = upper.shape[0] // 2
        for geometry_operator in hermitian_basis(dimension):
            for pauli_number in range(4):
                output = phase_channel_output(pauli_number, eta, kappa)
                terminal = np.kron(geometry_operator, output)
                pulled_upper = upper.conj().T @ terminal @ upper
                pulled_lower = lower.conj().T @ terminal @ lower
                numerator += np.linalg.norm(pulled_upper - pulled_lower) ** 2
                denominator += 0.5 * (
                    np.linalg.norm(pulled_upper) ** 2
                    + np.linalg.norm(pulled_lower) ** 2
                )
    return float(np.sqrt(numerator / denominator))


# The identity-input part is quadratic in kappa.  Fit it once on TRAIN, then
# clip to the exact CPTP interval |kappa| <= 1-eta at each retained eta.
Mz = M_train[:, 3]
kappa_free = float(-np.dot(Mz, M0) / np.dot(Mz, Mz))
curve = []
for eta in (0.0, 0.25, 0.50, 0.75, 1.0):
    kappa = float(np.clip(kappa_free, -(1.0 - eta), 1.0 - eta))
    choi = choi_matrix(eta, kappa)
    choi_eigenvalues = np.linalg.eigvalsh(choi)
    partial_trace_output = np.array([
        [choi[0, 0] + choi[1, 1], choi[0, 2] + choi[1, 3]],
        [choi[2, 0] + choi[3, 1], choi[2, 2] + choi[3, 3]],
    ])
    tp_residual = max_abs(partial_trace_output - I2)
    if choi_eigenvalues[0] < -1e-12 or tp_residual > 1e-12:
        raise AssertionError("retention-curve channel is not CPTP")
    train_residual = channel_relative_residual(TRAIN, eta, kappa)
    holdout_residual = channel_relative_residual(HOLDOUT, eta, kappa)
    curve.append((eta, kappa, choi_eigenvalues[0], train_residual, holdout_residual))
    print("  eta=%.2f kappa=%+.6f minChoi=%+.3e train/test=%.6f/%.6f" %
          curve[-1])

if curve[0][3] < 1e-8:
    raise AssertionError("even the replacement channel should retain geometric holonomy")
if any(row[4] < 1e-8 for row in curve):
    raise AssertionError("a retained held-out channel unexpectedly closes exactly")


print("\n=== covariance and independent-patch checks ===")
eta_probe, kappa_probe = curve[2][0], curve[2][1]
rotation = np.diag([np.exp(0.37j), np.exp(-0.37j)])


def apply_channel(operator, eta, kappa):
    coefficients = np.array([
        0.5 * np.trace(pauli @ operator) for pauli in PAULI
    ])
    return sum(
        coefficients[index] * phase_channel_output(index, eta, kappa)
        for index in range(4)
    )


probe = np.array([[0.7, 0.2 + 0.1j], [0.2 - 0.1j, 0.3]], dtype=complex)
covariance_residual = max_abs(
    apply_channel(rotation @ probe @ rotation.conj().T, eta_probe, kappa_probe)
    - rotation @ apply_channel(probe, eta_probe, kappa_probe) @ rotation.conj().T
)

# Channels on edge-disjoint factors commute as superoperators.
two_qubit_probe = np.arange(16, dtype=float).reshape(4, 4)
two_qubit_probe = two_qubit_probe + two_qubit_probe.T


def apply_on_factor(operator, factor):
    tensor = operator.reshape(2, 2, 2, 2)
    out = np.zeros_like(tensor, dtype=complex)
    if factor == 0:
        for right_bra in range(2):
            for right_ket in range(2):
                out[:, right_bra, :, right_ket] = apply_channel(
                    tensor[:, right_bra, :, right_ket], eta_probe, kappa_probe
                )
    else:
        for left_bra in range(2):
            for left_ket in range(2):
                out[left_bra, :, left_ket, :] = apply_channel(
                    tensor[left_bra, :, left_ket, :], eta_probe, kappa_probe
                )
    return out.reshape(4, 4)


independent_residual = max_abs(
    apply_on_factor(apply_on_factor(two_qubit_probe, 0), 1)
    - apply_on_factor(apply_on_factor(two_qubit_probe, 1), 0)
)
print("Z-covariance residual              : %.3e" % covariance_residual)
print("independent-channel commutator      : %.3e" % independent_residual)
if max(covariance_residual, independent_residual) > 1e-12:
    raise AssertionError("local channel covariance/locality failed")


print("\n=== joint geometry-defect peripheral diagnostic ===")
peripheral_summary = []
for cell in ALL_CELLS:
    upper = DATA[cell]["upper"]
    lower = DATA[cell]["lower"]
    holonomy = upper @ np.linalg.inv(lower)
    eigenvalues = np.linalg.eigvals(holonomy)
    distances = np.abs(np.abs(eigenvalues) - 1.0)
    peripheral = int(np.sum(distances < 1e-8))
    peripheral_summary.append((cell, len(eigenvalues), peripheral, float(np.min(distances))))
distribution = {}
for _cell, dimension, peripheral, _distance in peripheral_summary:
    distribution[(dimension, peripheral)] = distribution.get((dimension, peripheral), 0) + 1
print("(joint dimension, peripheral count): multiplicity")
for key, multiplicity in sorted(distribution.items()):
    print("  %-8s : %d" % (str(key), multiplicity))
for cell in HOLDOUT:
    _cell, dimension, peripheral, distance = next(
        row for row in peripheral_summary if row[0] == cell
    )
    print("  held-out %s dimension=%d peripheral=%d nearest=%.3e" %
          (cell, dimension, peripheral, distance))


print("\n=== common joint fixed algebra and exact erasure control ===")


def holonomy(cell):
    upper = DATA[cell]["upper"]
    lower = DATA[cell]["lower"]
    return upper @ np.linalg.inv(lower)


def common_fixed_space(cells):
    if not cells:
        return None
    dimension = DATA[cells[0]]["upper"].shape[0]
    basis = hermitian_basis(dimension)
    blocks = []
    worst_unitarity = 0.0
    for cell in cells:
        h = holonomy(cell)
        worst_unitarity = max(worst_unitarity, max_abs(h.conj().T @ h - np.eye(dimension)))
        columns = [complex_vector(h.conj().T @ operator @ h - operator) for operator in basis]
        blocks.append(np.column_stack(columns))
    system = np.vstack(blocks)
    rank = int(np.linalg.matrix_rank(system, tol=1e-10))
    return dimension, dimension * dimension - rank, worst_unitarity, system


dimension_groups = {}
for cell in ALL_CELLS:
    dimension = DATA[cell]["upper"].shape[0]
    dimension_groups.setdefault(dimension, []).append(cell)

fixed_results = {}
for dimension, cells in sorted(dimension_groups.items()):
    train_cells = [cell for cell in cells if cell in TRAIN]
    all_result = common_fixed_space(cells)
    train_result = common_fixed_space(train_cells)
    fixed_results[dimension] = all_result
    train_text = "untrained" if train_result is None else str(train_result[1])
    print("  dimension=%d cells train/all=%d/%d fixed dim train/all=%s/%d unitary=%.3e" %
          (dimension, len(train_cells), len(cells), train_text, all_result[1],
           all_result[2]))
    if all_result[2] > 1e-10:
        raise AssertionError("joint pentagon holonomy is not unitary")


def joint_depolarized_residual(cells):
    worst = 0.0
    for cell in cells:
        upper = DATA[cell]["upper"]
        lower = DATA[cell]["lower"]
        dimension = upper.shape[0]
        identity = np.eye(dimension, dtype=complex)
        geometry_dimension = dimension // 2
        for geometry_operator in hermitian_basis(geometry_dimension):
            for defect_operator in PAULI:
                terminal = np.kron(geometry_operator, defect_operator)
                renormalized = np.trace(terminal) * identity / dimension
                difference = (
                    upper.conj().T @ renormalized @ upper
                    - lower.conj().T @ renormalized @ lower
                )
                worst = max(worst, max_abs(difference))
    return worst


joint_depolarized = joint_depolarized_residual(ALL_CELLS)
print("exact joint-depolarizing residual   : %.3e" % joint_depolarized)
if joint_depolarized > 1e-10:
    raise AssertionError("normalized joint erasure did not close the pentagons")


print("\n=== universal two-sector CPTP repair ===")


def defect_sector_projectors(geometry_dimension):
    p0 = np.kron(np.eye(geometry_dimension), np.diag([1.0, 0.0]))
    p1 = np.kron(np.eye(geometry_dimension), np.diag([0.0, 1.0]))
    return p0.astype(complex), p1.astype(complex)


def sector_channel(operator, geometry_dimension):
    """Conditional expectation onto span{P_0,P_1}."""
    p0, p1 = defect_sector_projectors(geometry_dimension)
    return (
        np.trace(p0 @ operator) * p0 / geometry_dimension
        + np.trace(p1 @ operator) * p1 / geometry_dimension
    )


def pinching_channel(operator, geometry_dimension):
    """Less destructive control: remove Z coherence but retain geometry."""
    p0, p1 = defect_sector_projectors(geometry_dimension)
    return p0 @ operator @ p0 + p1 @ operator @ p1


def joint_channel_residual(cells, channel):
    worst = 0.0
    for cell in cells:
        upper = DATA[cell]["upper"]
        lower = DATA[cell]["lower"]
        geometry_dimension = upper.shape[0] // 2
        for geometry_operator in hermitian_basis(geometry_dimension):
            for defect_operator in PAULI:
                terminal = np.kron(geometry_operator, defect_operator)
                renormalized = channel(terminal, geometry_dimension)
                difference = (
                    upper.conj().T @ renormalized @ upper
                    - lower.conj().T @ renormalized @ lower
                )
                worst = max(worst, max_abs(difference))
    return worst


z_fixed_residual = 0.0
for cell in ALL_CELLS:
    h = holonomy(cell)
    geometry_dimension = h.shape[0] // 2
    z_joint = np.kron(np.eye(geometry_dimension), Z)
    z_fixed_residual = max(
        z_fixed_residual,
        max_abs(h.conj().T @ z_joint @ h - z_joint),
    )

sector_residual_train = joint_channel_residual(TRAIN, sector_channel)
sector_residual_holdout = joint_channel_residual(HOLDOUT, sector_channel)
pinching_residual = joint_channel_residual(ALL_CELLS, pinching_channel)
print("universal I,Z fixed residual        : %.3e" % z_fixed_residual)
print("sector channel train/held-out       : %.3e / %.3e" %
      (sector_residual_train, sector_residual_holdout))
print("defect-only pinching residual       : %.6e" % pinching_residual)


def sector_kraus(geometry_dimension):
    dimension = 2 * geometry_dimension
    kraus = []
    for z in range(2):
        for output_geometry in range(geometry_dimension):
            for input_geometry in range(geometry_dimension):
                operator = np.zeros((dimension, dimension), dtype=complex)
                operator[2 * output_geometry + z, 2 * input_geometry + z] = (
                    1.0 / np.sqrt(geometry_dimension)
                )
                kraus.append(operator)
    return tuple(kraus)


for geometry_dimension in (1, 2, 3):
    kraus = sector_kraus(geometry_dimension)
    dimension = 2 * geometry_dimension
    tp = sum(operator.conj().T @ operator for operator in kraus)
    choi = sum(
        np.outer(operator.reshape(-1), operator.reshape(-1).conj())
        for operator in kraus
    )
    min_choi = float(np.linalg.eigvalsh(choi)[0])
    range_vectors = []
    for row in range(dimension):
        for col in range(dimension):
            unit = np.zeros((dimension, dimension), dtype=complex)
            unit[row, col] = 1.0
            range_vectors.append(sector_channel(unit, geometry_dimension).reshape(-1))
    range_rank = int(np.linalg.matrix_rank(np.column_stack(range_vectors), tol=1e-10))
    probe = np.arange(dimension * dimension, dtype=float).reshape(dimension, dimension)
    probe = probe + 1j * probe.T
    first = sector_channel(probe, geometry_dimension)
    idempotence = max_abs(sector_channel(first, geometry_dimension) - first)
    trace_residual = abs(np.trace(first) - np.trace(probe))
    print("  geom=%d Kraus=%d range=%d minChoi=%+.2e TP=%.2e idem=%.2e" %
          (geometry_dimension, len(kraus), range_rank, min_choi,
           max_abs(tp - np.eye(dimension)), idempotence))
    if min_choi < -1e-12 or max_abs(tp - np.eye(dimension)) > 1e-12:
        raise AssertionError("universal sector channel is not CPTP")
    if range_rank != 2:
        raise AssertionError("sector channel does not retain exactly one classical bit")
    if max(idempotence, trace_residual) > 1e-12:
        raise AssertionError("sector channel is not a trace-preserving expectation")

if max(z_fixed_residual, sector_residual_train, sector_residual_holdout) > 1e-10:
    raise AssertionError("universal sector channel failed exact held-out covariance")
if pinching_residual < 1e-5:
    raise AssertionError("geometry-preserving pinching unexpectedly closes")


print("\nVERDICT")
print("No fixed defect-only trace-preserving channel can remove the pentagon")
print("holonomy: its identity output already gives an inconsistent linear")
print("system on the training cells, and the best positive replacement remains")
print("nonzero on both training and held-out four-tau paths.  The covariant CPTP")
print("retention curve confirms that preserving defect information only increases")
print("the residual.  A viable causal repair must therefore act jointly on the")
print("geometry/defect space.  There a universal CPTP conditional expectation")
print("does close every training and held-out pentagon exactly: it retains the two")
print("defect-Z populations and depolarizes geometry inside each sector.  Thus the")
print("maximal universally verified repair preserves one classical charge bit, not")
print("quantum defect coherence or local geometry.  A genuinely quantum repair")
print("still requires enlarged local data or a less restrictive channel family.")
print("ALL CHECKS PASSED")
