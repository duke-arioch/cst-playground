"""Fibonacci tube-regular lift with a retained noncommutative algebra.

The fixed qubit channel retained only span{I,Z}.  The next minimal extension
uses the Artin--Wedderburn form of the seven-dimensional Fibonacci tube
algebra

    Tube(Fib) ~= C + C + C + M_2(C).

We work on its seven-dimensional regular Hilbert space.  Framed F/R transport
acts by LEFT multiplication in the M_2 block.  RIGHT multiplication then
commutes with every local path holonomy and supplies a candidate noiseless
M_2 subsystem.

The Wedderburn coordinates are certified independently by
``fusion_tube_geometric_reconstruction.py``, which enumerates the seven tubes
from fusion-Hom incidence and derives every multiplication coefficient from
three normalized tetrahedral F moves.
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
    embedded = runpy.run_path(str(HERE / "fusion_defect_embedded.py"))
    reconstruction = runpy.run_path(
        str(HERE / "fusion_tube_geometric_reconstruction.py")
    )

VAC, TAU = path["VAC"], path["TAU"]
ALL_CELLS = path["ALL_CELLS"]
pentagon_data = path["pentagon_data"]
geometry_charge = path["geometry_charge"]
F = embedded["F_embedded"]
R = embedded["R_embedded"]

TUBE_DIM = len(reconstruction["TUBES"])
if reconstruction["block_dimensions"] != [1, 1, 1, 4]:
    raise AssertionError("geometric tube reconstruction did not derive 1,1,1,2")
SCALAR_BLOCKS = (0, 1, 2)
MATRIX_OFFSET = 3
I2 = np.eye(2, dtype=complex)
X2 = np.array([[0, 1], [1, 0]], dtype=complex)
Y2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z2 = np.array([[1, 0], [0, -1]], dtype=complex)
HOLDOUT = (
    (TAU, TAU, TAU, TAU, VAC),
    (TAU, TAU, TAU, TAU, TAU),
)
TRAIN = tuple(cell for cell in ALL_CELLS if cell not in HOLDOUT)
THETA = 0.35


def max_abs(value):
    return float(np.max(np.abs(value)))


def matrix_tube_index(left, right):
    return MATRIX_OFFSET + 2 * left + right


def tube_unitary(closure):
    """Closure-controlled framed unitary in the tube regular representation."""
    q = geometry_charge(closure)
    out = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)

    # The three one-dimensional central blocks carry the vacuum and the two
    # chiral doubled-Fibonacci spin phases.
    scalar_spins = (
        1.0 + 0.0j,
        np.exp(-4j * np.pi / 5.0),
        np.exp(4j * np.pi / 5.0),
    )
    for block, spin in zip(SCALAR_BLOCKS, scalar_spins):
        out[block, block] = spin ** q

    # The two-dimensional simple block appears with multiplicity two in the
    # regular representation.  F/R act on the left index; the right index is
    # the prospective retained matrix algebra.
    framed_left = np.linalg.matrix_power(R, q) @ F
    out[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(framed_left, I2)
    if max_abs(out.conj().T @ out - np.eye(TUBE_DIM)) > 1e-12:
        raise AssertionError("tube closure transport is not unitary")
    return out


def tube_edge(geometry_edge, closure_table):
    target_dimension, source_dimension = geometry_edge.shape
    out = np.zeros(
        (TUBE_DIM * target_dimension, TUBE_DIM * source_dimension),
        dtype=complex,
    )
    for target in range(target_dimension):
        for source in range(source_dimension):
            amplitude = geometry_edge[target, source]
            if abs(amplitude) < 1e-14:
                continue
            closure = closure_table[target, source]
            block = amplitude * tube_unitary(closure)
            out[
                TUBE_DIM * target:TUBE_DIM * (target + 1),
                TUBE_DIM * source:TUBE_DIM * (source + 1),
            ] = block
    return out


def tube_pentagon(cell):
    _bases, edges, closures = pentagon_data(*cell)
    lifted = {
        edge: tube_edge(operator, closures[edge])
        for edge, operator in edges.items()
    }
    upper = lifted[(1, 2)] @ lifted[(0, 1)]
    lower = lifted[(4, 2)] @ lifted[(3, 4)] @ lifted[(0, 3)]
    worst_edge_unitarity = max(
        max_abs(operator.conj().T @ operator - np.eye(operator.shape[1]))
        for operator in lifted.values()
    )
    return upper, lower, worst_edge_unitarity


DATA = {cell: tube_pentagon(cell) for cell in ALL_CELLS}


print("=== tube-regular framed pentagons ===")
worst_edge_unitarity = max(data[2] for data in DATA.values())
path_residuals = {
    cell: max_abs(upper - lower)
    for cell, (upper, lower, _unitarity) in DATA.items()
}
print("tube algebra block sizes            : 1,1,1,2 (regular dim 7)")
print("labeled pentagons train/held-out    : %d / %d" % (len(TRAIN), len(HOLDOUT)))
print("worst lifted-edge unitarity         : %.3e" % worst_edge_unitarity)
print("worst raw path discrepancy          : %.6e" % max(path_residuals.values()))
if worst_edge_unitarity > 1e-10 or max(path_residuals.values()) < 1e-5:
    raise AssertionError("tube lift is nonunitary or accidentally path-flat")


def hermitian_basis(dimension):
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
    return tuple(basis)


def complex_vector(matrix):
    return np.concatenate((matrix.real.ravel(), matrix.imag.ravel()))


def holonomy(cell):
    upper, lower, _unitarity = DATA[cell]
    return upper @ np.linalg.inv(lower)


def right_tube_operator(geometry_dimension, right_operator):
    """I_geometry tensor (0+0+0+I_left tensor right_operator)."""
    tube = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
    tube[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(I2, right_operator)
    return np.kron(np.eye(geometry_dimension), tube)


def scalar_tube_projector(geometry_dimension, block):
    tube = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
    tube[block, block] = 1.0
    return np.kron(np.eye(geometry_dimension), tube)


def retained_basis(geometry_dimension):
    return (
        *(scalar_tube_projector(geometry_dimension, block)
          for block in SCALAR_BLOCKS),
        *(right_tube_operator(geometry_dimension, operator)
          for operator in (I2, X2, Y2, Z2)),
    )


print("\n=== common fixed algebra ===")
fixed_residual = 0.0
unitarity_residual = 0.0
for cell in ALL_CELLS:
    h = holonomy(cell)
    geometry_dimension = h.shape[0] // TUBE_DIM
    unitarity_residual = max(
        unitarity_residual,
        max_abs(h.conj().T @ h - np.eye(h.shape[0])),
    )
    for operator in retained_basis(geometry_dimension):
        fixed_residual = max(
            fixed_residual,
            max_abs(h.conj().T @ operator @ h - operator),
        )


def common_fixed_dimension(cells):
    dimension = DATA[cells[0]][0].shape[0]
    blocks = []
    for cell in cells:
        h = holonomy(cell)
        columns = [
            complex_vector(h.conj().T @ operator @ h - operator)
            for operator in hermitian_basis(dimension)
        ]
        blocks.append(np.column_stack(columns))
    system = np.vstack(blocks)
    rank = int(np.linalg.matrix_rank(system, tol=1e-9))
    return dimension * dimension - rank


dimension_groups = {}
for cell in ALL_CELLS:
    dimension = DATA[cell][0].shape[0]
    dimension_groups.setdefault(dimension, []).append(cell)
fixed_dimensions = {}
for dimension, cells in sorted(dimension_groups.items()):
    all_fixed = common_fixed_dimension(cells)
    train_cells = [cell for cell in cells if cell in TRAIN]
    train_fixed = None if not train_cells else common_fixed_dimension(train_cells)
    fixed_dimensions[dimension] = all_fixed
    print("  joint dim=%d cells train/all=%d/%d fixed train/all=%s/%d" %
          (dimension, len(train_cells), len(cells),
           "untrained" if train_fixed is None else str(train_fixed), all_fixed))
print("holonomy unitarity / retained fixed : %.3e / %.3e" %
      (unitarity_residual, fixed_residual))

probe_dimension = 2
right_x = right_tube_operator(probe_dimension, X2)
right_z = right_tube_operator(probe_dimension, Z2)
noncommutativity = max_abs(right_x @ right_z - right_z @ right_x)
print("retained right-M2 commutator        : %.6f" % noncommutativity)
if max(unitarity_residual, fixed_residual) > 1e-10 or noncommutativity < 1.0:
    raise AssertionError("tube right action is not a fixed noncommutative algebra")


print("\n=== universal tube conditional expectation ===")


def tube_expectation(operator, geometry_dimension):
    """Trace out geometry and tube-left data, retain Tube(Fib)^op."""
    dimension = geometry_dimension * TUBE_DIM
    if operator.shape != (dimension, dimension):
        raise ValueError("operator has the wrong tube-interface dimension")
    out = np.zeros_like(operator, dtype=complex)

    # Three scalar simple blocks.
    for block in SCALAR_BLOCKS:
        trace = sum(
            operator[TUBE_DIM * geom + block, TUBE_DIM * geom + block]
            for geom in range(geometry_dimension)
        )
        for geom in range(geometry_dimension):
            index = TUBE_DIM * geom + block
            out[index, index] = trace / geometry_dimension

    # M2 block: depolarize geometry and the left matrix index, retain right.
    reduced_right = np.zeros((2, 2), dtype=complex)
    for right_bra in range(2):
        for right_ket in range(2):
            reduced_right[right_bra, right_ket] = sum(
                operator[
                    TUBE_DIM * geom + matrix_tube_index(left, right_bra),
                    TUBE_DIM * geom + matrix_tube_index(left, right_ket),
                ]
                for geom in range(geometry_dimension)
                for left in range(2)
            )
    normalization = 2 * geometry_dimension
    for geom in range(geometry_dimension):
        for left in range(2):
            for right_bra in range(2):
                for right_ket in range(2):
                    out[
                        TUBE_DIM * geom + matrix_tube_index(left, right_bra),
                        TUBE_DIM * geom + matrix_tube_index(left, right_ket),
                    ] = reduced_right[right_bra, right_ket] / normalization
    return out


def expectation_kraus(geometry_dimension):
    dimension = geometry_dimension * TUBE_DIM
    kraus = []
    # Scalar blocks: depolarize geometry separately in each block.
    for block in SCALAR_BLOCKS:
        for output_geom in range(geometry_dimension):
            for input_geom in range(geometry_dimension):
                operator = np.zeros((dimension, dimension), dtype=complex)
                operator[
                    TUBE_DIM * output_geom + block,
                    TUBE_DIM * input_geom + block,
                ] = 1.0 / np.sqrt(geometry_dimension)
                kraus.append(operator)
    # M2 block: depolarize (geometry,left) and preserve right.
    environment_dimension = 2 * geometry_dimension
    for output_geom in range(geometry_dimension):
        for output_left in range(2):
            for input_geom in range(geometry_dimension):
                for input_left in range(2):
                    operator = np.zeros((dimension, dimension), dtype=complex)
                    for right in range(2):
                        operator[
                            TUBE_DIM * output_geom
                            + matrix_tube_index(output_left, right),
                            TUBE_DIM * input_geom
                            + matrix_tube_index(input_left, right),
                        ] = 1.0 / np.sqrt(environment_dimension)
                    kraus.append(operator)
    return tuple(kraus)


def spanning_path_residual(cells):
    worst = 0.0
    for cell in cells:
        upper, lower, _unitarity = DATA[cell]
        dimension = upper.shape[0]
        geometry_dimension = dimension // TUBE_DIM
        for row in range(dimension):
            for col in range(dimension):
                unit = np.zeros((dimension, dimension), dtype=complex)
                unit[row, col] = 1.0
                renormalized = tube_expectation(unit, geometry_dimension)
                difference = (
                    upper.conj().T @ renormalized @ upper
                    - lower.conj().T @ renormalized @ lower
                )
                worst = max(worst, max_abs(difference))
    return worst


train_residual = spanning_path_residual(TRAIN)
holdout_residual = spanning_path_residual(HOLDOUT)
print("spanning train/held-out residual    : %.3e / %.3e" %
      (train_residual, holdout_residual))

for geometry_dimension in (1, 2, 3):
    kraus = expectation_kraus(geometry_dimension)
    dimension = geometry_dimension * TUBE_DIM
    tp = sum(operator.conj().T @ operator for operator in kraus)
    choi = sum(
        np.outer(operator.reshape(-1), operator.reshape(-1).conj())
        for operator in kraus
    )
    min_choi = float(np.linalg.eigvalsh(choi)[0])
    probe = np.arange(dimension * dimension, dtype=float).reshape(dimension, dimension)
    probe = probe + 1j * probe.T
    direct = tube_expectation(probe, geometry_dimension)
    kraus_value = sum(operator @ probe @ operator.conj().T for operator in kraus)
    idempotence = max_abs(tube_expectation(direct, geometry_dimension) - direct)
    trace_residual = abs(np.trace(direct) - np.trace(probe))
    formula_residual = max_abs(direct - kraus_value)

    outputs = []
    for row in range(dimension):
        for col in range(dimension):
            unit = np.zeros((dimension, dimension), dtype=complex)
            unit[row, col] = 1.0
            outputs.append(tube_expectation(unit, geometry_dimension).reshape(-1))
    range_rank = int(np.linalg.matrix_rank(np.column_stack(outputs), tol=1e-9))
    print("  geom=%d dim=%d Kraus=%d range=%d minChoi=%+.2e TP=%.2e" %
          (geometry_dimension, dimension, len(kraus), range_rank, min_choi,
           max_abs(tp - np.eye(dimension))))
    if max(
        max_abs(tp - np.eye(dimension)),
        idempotence,
        trace_residual,
        formula_residual,
        max(0.0, -min_choi),
    ) > 1e-10:
        raise AssertionError("tube conditional expectation is not CPTP/idempotent")
    if range_rank != 7:
        raise AssertionError("tube expectation did not retain C^3 + M2")

if max(train_residual, holdout_residual) > 1e-10:
    raise AssertionError("tube expectation failed path covariance")


print("\n=== independent-patch composition ===")
kraus_local = expectation_kraus(1)
dimension_local = TUBE_DIM
probe = np.arange(dimension_local ** 4, dtype=float).reshape(
    dimension_local ** 2, dimension_local ** 2
)
probe = probe + 1j * probe.T


def apply_patch_channel(operator, patch_number):
    identity = np.eye(dimension_local)
    out = np.zeros_like(operator, dtype=complex)
    for local in kraus_local:
        full = np.kron(local, identity) if patch_number == 0 else np.kron(identity, local)
        out += full @ operator @ full.conj().T
    return out


composition_residual = max_abs(
    apply_patch_channel(apply_patch_channel(probe, 0), 1)
    - apply_patch_channel(apply_patch_channel(probe, 1), 0)
)
print("independent expectation commutator  : %.3e" % composition_residual)
if composition_residual > 1e-10:
    raise AssertionError("tube expectations fail independent-patch locality")


print("\nVERDICT")
print("The Fibonacci tube-regular lift retains a genuine noncommutative algebra.")
print("Framed F/R holonomy acts on the left M2 index; the commuting right action")
print("survives as C^3 + M2 under one universal CPTP conditional expectation.")
print("Its range has dimension seven, contains noncommuting X/Z observables, and")
print("closes every training and held-out pentagon on a full operator basis while")
print("composing locally on independent patches.  This is the first quantum, not")
print("merely classical, retained algebra in the renormalized causal branch.")
print("The seven-tube multiplication and this Wedderburn basis are independently")
print("derived from fusion-Hom incidence and normalized tetrahedral F-gluing.")
print("ALL CHECKS PASSED")
