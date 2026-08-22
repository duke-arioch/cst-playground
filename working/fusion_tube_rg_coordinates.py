"""Exact symmetry-reduced coupling coordinates for the tube-channel RG.

The spatial block Q(S) is quadratic in the two-site superoperator S.  Polarize
Q to a symmetric bilinear product b(S,T), close the microscopic fixed-tree and
F-recoupling channels under b, and compute exact numerical structure constants

    g'_k = sum_ij C[k,i,j] g_i g_j.

This gives a closed multi-coupling recursion without projecting a blocked
channel back to the microscopic scalar ansatz.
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
insert_middle = rg["insert_middle"]
partial_density = rg["partial_density"]
reference_block = rg["block_channel"]
reference_fixed = rg["channels"]

D = 4


def max_abs(value):
    return float(np.max(np.abs(value)))


def action_from_super(superoperator, operator):
    return (superoperator @ operator.reshape(-1)).reshape(D, D)


def super_from_action(action):
    out = np.zeros((D * D, D * D), dtype=complex)
    for row in range(D):
        for column in range(D):
            basis = np.zeros((D, D), dtype=complex)
            basis[row, column] = 1.0
            out[:, D * row + column] = action(basis).reshape(-1)
    return out


def apply_pair_super(operator, superoperator, sites):
    """Apply an arbitrary linear two-qubit map at ordered sites of A,B,C."""
    rest = tuple(site for site in range(3) if site not in sites)
    permutation = tuple(sites) + rest \
        + tuple(3 + site for site in sites) + tuple(3 + site for site in rest)
    inverse = np.argsort(permutation)
    work = operator.reshape((2,) * 6).transpose(permutation).reshape(4, 2, 4, 2)
    transformed = np.zeros_like(work)
    for spectator_out in range(2):
        for spectator_in in range(2):
            local = work[:, spectator_out, :, spectator_in]
            transformed[:, spectator_out, :, spectator_in] = action_from_super(
                superoperator, local
            )
    return transformed.reshape((2,) * 6).transpose(inverse).reshape(8, 8)


def bilinear_block(first, second):
    """Symmetric polarization b with b(S,S)=Q(S)."""
    def action(operator):
        lifted = insert_middle(operator)
        terms = (
            apply_pair_super(apply_pair_super(lifted, second, (0, 1)), first, (1, 2)),
            apply_pair_super(apply_pair_super(lifted, first, (0, 1)), second, (1, 2)),
            apply_pair_super(apply_pair_super(lifted, second, (1, 2)), first, (0, 1)),
            apply_pair_super(apply_pair_super(lifted, first, (1, 2)), second, (0, 1)),
        )
        return partial_density(sum(terms) / 4.0, (0, 2), 3)
    return super_from_action(action)


def direct_block(superoperator):
    return bilinear_block(superoperator, superoperator)


print("=== direct quadratic-map calibration ===")
calibration_residual = max(
    max_abs(direct_block(source) - reference_block(source))
    for source in (
        STATIC_SUPER,
        ADVANCE_SUPER,
        0.55 * STATIC_SUPER + 0.45 * ADVANCE_SUPER,
    )
)
symmetry_residual = max_abs(
    bilinear_block(STATIC_SUPER, ADVANCE_SUPER)
    - bilinear_block(ADVANCE_SUPER, STATIC_SUPER)
)
print("direct/reference block residual      : %.3e" % calibration_residual)
print("bilinear symmetry residual            : %.3e" % symmetry_residual)
if max(calibration_residual, symmetry_residual) > 1e-10:
    raise AssertionError("polarized RG map does not reproduce physical blocking")


print("\n=== invariant coupling-space closure ===")
BASIS = []


def add_direction(candidate, tolerance=1e-10):
    residual = candidate.astype(complex, copy=True)
    original_norm = np.linalg.norm(residual)
    for _pass in range(2):
        for basis in BASIS:
            residual -= np.vdot(basis, residual) * basis
    residual_norm = np.linalg.norm(residual)
    if residual_norm <= tolerance * max(original_norm, 1.0):
        return False
    BASIS.append(residual / residual_norm)
    return True


add_direction(STATIC_SUPER)
add_direction(ADVANCE_SUPER)
processed = set()
generations = [len(BASIS)]
MAX_DIMENSION = 64
while True:
    start_dimension = len(BASIS)
    pairs = [
        (first, second)
        for first in range(start_dimension)
        for second in range(first, start_dimension)
        if (first, second) not in processed
    ]
    for first, second in pairs:
        processed.add((first, second))
        add_direction(bilinear_block(BASIS[first], BASIS[second]))
        if len(BASIS) > MAX_DIMENSION:
            raise AssertionError("RG coupling closure exceeded safety dimension")
    generations.append(len(BASIS))
    if len(BASIS) == start_dimension:
        break
print("closure dimensions by generation     : %s" %
      " -> ".join(str(value) for value in generations))
print("closed coupling dimension             : %d" % len(BASIS))


def coordinates(superoperator):
    return np.array([np.vdot(basis, superoperator) for basis in BASIS])


def reconstruct(values):
    return sum(value * basis for value, basis in zip(values, BASIS))


DIMENSION = len(BASIS)
STRUCTURE = np.zeros((DIMENSION, DIMENSION, DIMENSION), dtype=complex)
closure_residual = 0.0
for first in range(DIMENSION):
    for second in range(first, DIMENSION):
        product = bilinear_block(BASIS[first], BASIS[second])
        product_coordinates = coordinates(product)
        rebuilt = reconstruct(product_coordinates)
        closure_residual = max(closure_residual, max_abs(product - rebuilt))
        STRUCTURE[:, first, second] = product_coordinates
        STRUCTURE[:, second, first] = product_coordinates
print("bilinear closure residual             : %.3e" % closure_residual)
if closure_residual > 1e-9:
    raise AssertionError("reported coupling space is not RG invariant")


def coordinate_flow(values):
    return np.einsum("kij,i,j->k", STRUCTURE, values, values)


rng = np.random.default_rng(260325506)
random_coordinates = rng.normal(size=DIMENSION)
random_channel = reconstruct(random_coordinates)
random_flow = coordinate_flow(random_coordinates)
random_recursion_residual = max_abs(
    reconstruct(random_flow) - direct_block(random_channel)
)

equal_r = 0.448333333333
equal_coordinates = coordinates(
    (1.0 - equal_r) * STATIC_SUPER + equal_r * ADVANCE_SUPER
)
for _level in range(2):
    equal_coordinates = coordinate_flow(equal_coordinates)
equal_fixed_residual = max_abs(
    reconstruct(equal_coordinates) - reference_fixed["equal"]
)
equal_flow_residual = max_abs(
    reconstruct(coordinate_flow(equal_coordinates)) - reconstruct(equal_coordinates)
)
print("random-coordinate recursion residual  : %.3e" % random_recursion_residual)
print("equal-law fixed-channel residual      : %.3e" % equal_fixed_residual)
print("equal-law coordinate fixed residual   : %.3e" % equal_flow_residual)
if max(random_recursion_residual, equal_fixed_residual,
       equal_flow_residual) > 1e-9:
    raise AssertionError("closed coordinate recursion failed")


print("\n=== explicit Pauli-transfer coupling coordinates ===")
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
PAULI_SINGLE = dict(zip("IXYZ", (I2, X, Y, Z)))
PAULI_LABELS = tuple(
    first + second for first in PAULI_SINGLE for second in PAULI_SINGLE
)
PAULIS = tuple(
    np.kron(PAULI_SINGLE[label[0]], PAULI_SINGLE[label[1]])
    for label in PAULI_LABELS
)


def pauli_transfer(superoperator):
    transfer = np.zeros((16, 16), dtype=float)
    for column, source in enumerate(PAULIS):
        output = action_from_super(superoperator, source)
        for row, target in enumerate(PAULIS):
            transfer[row, column] = np.trace(target @ output).real / D
    return transfer


# Select six PTM entries whose values form an invertible coordinate chart on
# the complete invariant coupling space.
basis_transfers = np.array([pauli_transfer(basis).reshape(-1) for basis in BASIS]).T
ptm_imaginary_residual = 0.0
row_residuals = basis_transfers.copy()
selected_coupling_features = []
for _index in range(DIMENSION):
    norms = np.linalg.norm(row_residuals, axis=1)
    feature = int(np.argmax(norms))
    direction = row_residuals[feature] / norms[feature]
    selected_coupling_features.append(feature)
    row_residuals -= np.outer(row_residuals @ direction, direction)
COUPLING_MAP = basis_transfers[selected_coupling_features]
COUPLING_INVERSE = np.linalg.inv(COUPLING_MAP)
coupling_condition = float(np.linalg.cond(COUPLING_MAP))
coupling_labels = []
for feature in selected_coupling_features:
    row, column = divmod(feature, 16)
    coupling_labels.append("%s<-%s" % (PAULI_LABELS[row], PAULI_LABELS[column]))

# Transform C[k,i,j] from orthonormal coordinates g to physical PTM
# coordinates x=A g.
PTM_STRUCTURE = np.einsum(
    "ak,kij,ib,jc->abc",
    COUPLING_MAP, STRUCTURE, COUPLING_INVERSE, COUPLING_INVERSE,
)
ptm_structure_imaginary = float(np.max(np.abs(PTM_STRUCTURE.imag)))
PTM_STRUCTURE = PTM_STRUCTURE.real


def ptm_couplings(superoperator):
    transfer = pauli_transfer(superoperator).reshape(-1)
    return transfer[selected_coupling_features]


def ptm_coordinate_flow(values):
    return np.einsum("abc,b,c->a", PTM_STRUCTURE, values, values)


random_ptm_values = ptm_couplings(random_channel)
ptm_recursion_residual = max_abs(
    ptm_coordinate_flow(random_ptm_values)
    - ptm_couplings(direct_block(random_channel))
)
print("six PTM coupling coordinates         : %s" % ", ".join(coupling_labels))
print("coordinate-map condition number      : %.6f" % coupling_condition)
print("structure imaginary / flow residual  : %.3e / %.3e" %
      (ptm_structure_imaginary, ptm_recursion_residual))

term_count = 0
for output in range(DIMENSION):
    terms = []
    for first in range(DIMENSION):
        for second in range(first, DIMENSION):
            coefficient = PTM_STRUCTURE[output, first, second]
            if first != second:
                coefficient += PTM_STRUCTURE[output, second, first]
            if abs(coefficient) > 1e-9:
                term_count += 1
                terms.append("%+.9f*x%d*x%d" %
                             (coefficient, first, second))
    print("x%d' [%s] = %s" %
          (output, coupling_labels[output], " ".join(terms) if terms else "0"))
print("nonzero quadratic recursion terms    : %d of %d" %
      (term_count, DIMENSION * DIMENSION * (DIMENSION + 1) // 2))
if ptm_structure_imaginary > 1e-9 or ptm_recursion_residual > 1e-9:
    raise AssertionError("PTM-coordinate beta function failed")

# Recognize all eleven nonzero coefficients in Q(sqrt(5)).
SQRT5 = np.sqrt(5.0)


def golden_flow(values):
    x0, x1, x2, x3, x4, x5 = values
    del x0, x2  # overwritten/irrelevant after one block
    return np.array([
        (65.0 - 29.0 * SQRT5) / 32.0 * x1 * x1
        + (-25.0 + 11.0 * SQRT5) / 32.0 * x1 * x3
        + (5.0 - SQRT5) / 4.0 * x4 * x5
        - (SQRT5 - 1.0) / 4.0 * x5 * x5,
        x1 * x1,
        (47.0 * SQRT5 - 105.0) / 32.0 * x1 * x1
        + (65.0 - 29.0 * SQRT5) / 32.0 * x1 * x3
        + (3.0 * SQRT5 - 5.0) / 4.0 * x4 * x4
        + (5.0 * SQRT5 - 13.0) / 4.0 * x4 * x5
        + (SQRT5 - 2.0) / 2.0 * x5 * x5,
        x1 * x3,
        0.0,
        0.0,
    ])


golden_recursion_residual = max_abs(
    golden_flow(random_ptm_values) - ptm_coordinate_flow(random_ptm_values)
)
physical_test = random_ptm_values.copy()
physical_test[1] = 1.0
physical_flow = golden_flow(physical_test)
normalization_marginal_residual = max(
    abs(physical_flow[1] - 1.0),
    abs(physical_flow[3] - physical_test[3]),
    abs(physical_flow[4]), abs(physical_flow[5]),
)
print("Q(sqrt(5)) recursion residual        : %.3e" % golden_recursion_residual)
print("physical normalization/marginal pin  : %.3e" %
      normalization_marginal_residual)
print("physical interpretation              : x1=1, x3=kappa invariant;")
print("                                       x4,x5 vanish; x0,x2 are slaved")
if max(golden_recursion_residual, normalization_marginal_residual) > 1e-8:
    raise AssertionError("golden-ratio closed recursion failed")


print("\n=== Pauli-transfer fixed-family chart ===")


GRID = np.linspace(0.0, 1.0, 17)
fixed_channels = []
for value in GRID:
    channel = (1.0 - value) * STATIC_SUPER + value * ADVANCE_SUPER
    channel = direct_block(direct_block(channel))
    fixed_channels.append(channel)
fixed_transfers = np.array([pauli_transfer(channel) for channel in fixed_channels])
flat = fixed_transfers.reshape(len(GRID), -1)
centered = flat - flat[0]
singular = np.linalg.svd(centered, compute_uv=False)
affine_rank = int(np.sum(singular > 1e-10 * singular[0]))

# Pivoted Gram--Schmidt on feature columns selects an explicit PTM chart.
residual_features = centered.copy()
selected_features = []
feature_vectors = []
for _index in range(affine_rank):
    norms = np.linalg.norm(residual_features, axis=0)
    feature = int(np.argmax(norms))
    vector = residual_features[:, feature] / norms[feature]
    selected_features.append(feature)
    feature_vectors.append(vector)
    residual_features -= np.outer(vector, vector @ residual_features)

chart = centered[:, selected_features]
chart_rank = int(np.linalg.matrix_rank(chart, tol=1e-10))
design = np.column_stack((np.ones(len(GRID)), chart))
coefficients, _residuals, _rank, _singular = np.linalg.lstsq(design, flat, rcond=None)
rebuilt_flat = design @ coefficients
chart_residual = max_abs(rebuilt_flat - flat)
chart_labels = []
for feature in selected_features:
    row, column = divmod(feature, 16)
    chart_labels.append("%s<-%s" % (PAULI_LABELS[row], PAULI_LABELS[column]))

equal_transfer = pauli_transfer(reference_fixed["equal"])
nonzero_equal = [
    (abs(equal_transfer[row, column]),
     "%s<-%s" % (PAULI_LABELS[row], PAULI_LABELS[column]),
     equal_transfer[row, column])
    for row in range(16) for column in range(16)
    if abs(equal_transfer[row, column]) > 1e-10
]
nonzero_equal.sort(reverse=True)
print("fixed-family affine dimension        : %d" % affine_rank)
print("selected PTM coordinates             : %s" % ", ".join(chart_labels))
print("PTM chart rank / residual            : %d / %.3e" %
      (chart_rank, chart_residual))
print("equal fixed-channel PTM support      : %d of 256" % len(nonzero_equal))
print("largest nontrivial equal PTM entries : %s" %
      ", ".join("%s=%+.6f" % (label, value)
                for _size, label, value in nonzero_equal
                if label not in ("II<-II", "ZI<-ZI"))[:180])
if chart_rank != affine_rank or chart_residual > 1e-9:
    raise AssertionError("selected Pauli coordinates do not chart the fixed family")

# Two spatial blocks make every entry a polynomial of degree at most four in
# the microscopic r.  Fit the sole infrared coordinate and verify that exact
# degree bound across the 17-point grid.
fixed_coordinate_values = flat[:, selected_features[0]]
quartic = np.polyfit(GRID, fixed_coordinate_values, 4)
quartic_values = np.polyval(quartic, GRID)
quartic_residual = max_abs(quartic_values - fixed_coordinate_values)
golden_kappa_values = 1.0 - (SQRT5 - 1.0) * GRID
golden_kappa_residual = max_abs(golden_kappa_values - fixed_coordinate_values)
equal_fixed_coordinate = float(
    equal_transfer.reshape(-1)[selected_features[0]]
)
print("infrared coordinate range            : %.6f .. %.6f" %
      (np.min(fixed_coordinate_values), np.max(fixed_coordinate_values)))
print("kappa(r) quartic coefficients        : %s" %
      " ".join("%+.12f" % value for value in quartic))
print("quartic / golden-linear residual     : %.3e / %.3e" %
      (quartic_residual, golden_kappa_residual))
print("equal-incidence kappa                : %.6f" % equal_fixed_coordinate)
print("exact map                            : kappa=1-(sqrt(5)-1)*r")
if max(quartic_residual, golden_kappa_residual) > 1e-9:
    raise AssertionError("microscopic-to-infrared map is not quartic")


print("\nVERDICT")
print("Polarizing the spatial block produces a finite invariant superoperator")
print("space and an exact quadratic six-coupling recursion in explicit PTM")
print("coordinates.  The microscopic scalar trajectory flows after two blocks to")
print("a one-dimensional fixed line charted by kappa=PTM(IZ<-IZ).  Kappa is exactly")
print("marginal and equals 1-(sqrt(5)-1)r_F; the other couplings are killed or")
print("slaved after two blocks.  This is the closed beta function the scalar")
print("projection could not supply, with all reconstruction checks pinned.")
print("ALL CHECKS PASSED")
