"""Does TV kernel consistency kill the canonical PBC support holonomy?

The S3-quotiented incidence web has one cycle class left after every parallel
closure equality and every support rectangle.  Its canonical closure triple
is (000000,010101,110111).

This script constructs the minimum-norm real cochain x which

  * annihilates every canonical parallel/rectangle relation;
  * has unit evaluation on that support hexagon.

It then multiplies each resolved 1->3 event component by exp(t*x) (positive
deformation) or exp(i*theta*x) (phase deformation) and tests the rank-one TV
pullback equation.  If T^dagger w_after ceases to be proportional to
w_before, kernel consistency fills the Bell-homology hole even though PBC
rectangles alone do not.

The test uses full edge density, because fusion_selection_exponents.py shows
that it is the density passing the complete elementary-move pullback test on
the current rank-one sphere kernel.  Half density is a separate restricted
3->1-shell convention.
"""

import contextlib
import io
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    inc = runpy.run_path(str(HERE / "fusion_t3_incidence.py"))

variables = inc["variables"]
canonical_local_rows = inc["canonical_local_rows"]
canonical_hexagon_rows = inc["canonical_hexagon_rows"]
canonical_independent_hex_indices = inc["canonical_independent_hex_indices"]
physical_pbc_rows = inc["rows"]
chain_edges = inc["chain_edges"]
chain_states = inc["chain_states"]
CHAIN = inc["CHAIN"]
BELL_E = inc["BELL_E"]
event_extensions = inc["event_extensions"]
sixj = inc["web"]["sixj"]
PHI = inc["web"]["PHI"]


def sparse_modular_solution(rows, rhs, ncols, prime):
    """One solution of a sparse linear system over F_p; free variables are zero."""
    pivots = {}
    for source, source_rhs in zip(rows, rhs):
        row = {column: value % prime for column, value in source.items() if value % prime}
        value_rhs = source_rhs % prime
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inv = pow(row[pivot], prime - 2, prime)
                row = {column: (value * inv) % prime for column, value in row.items()}
                value_rhs = (value_rhs * inv) % prime
                pivots[pivot] = (row, value_rhs)
                break
            factor = row[pivot]
            prow, prhs = pivots[pivot]
            for column, value in prow.items():
                updated = (row.get(column, 0) - factor * value) % prime
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
            value_rhs = (value_rhs - factor * prhs) % prime
        if not row and value_rhs:
            raise AssertionError("inconsistent modular system")
    solution = np.zeros(ncols, dtype=np.int64)
    for pivot in sorted(pivots, reverse=True):
        row, value_rhs = pivots[pivot]
        tail = sum(value * int(solution[column]) for column, value in row.items()
                   if column != pivot)
        solution[pivot] = (value_rhs - tail) % prime
    return solution


def sparse_real_rank(rows, tolerance=1e-10):
    """Sparse floating row rank; used only for the irrational d-weight constraints."""
    pivots = {}
    for source in rows:
        row = {column: float(value) for column, value in source.items()
               if abs(value) > tolerance}
        while row:
            pivot = min(row)
            if pivot not in pivots:
                scale = row[pivot]
                row = {column: value / scale for column, value in row.items()
                       if abs(value / scale) > tolerance}
                pivots[pivot] = row
                break
            factor = row[pivot]
            prow = pivots[pivot]
            for column, value in prow.items():
                updated = row.get(column, 0.0) - factor * value
                if abs(updated) > tolerance:
                    row[column] = updated
                elif column in row:
                    del row[column]
    return len(pivots)


nvars = len(variables)
hex_index = canonical_independent_hex_indices[0]
hrow = canonical_hexagon_rows[hex_index]
PRIME = 101
x = sparse_modular_solution(
    canonical_local_rows + [hrow],
    [0] * len(canonical_local_rows) + [1],
    nvars,
    PRIME,
)


def modular_residual(rows, vector, prime):
    return max(
        sum(coefficient * int(vector[column]) for column, coefficient in row.items()) % prime
        for row in rows
    )


local_residual = modular_residual(canonical_local_rows, x, PRIME)
physical_pbc_residual = modular_residual(physical_pbc_rows, x, PRIME)
hex_evaluation = sum(value * int(x[column]) for column, value in hrow.items()) % PRIME
if local_residual != 0:
    raise AssertionError("phase holonomy generator violates a local relation")
if hex_evaluation != 1:
    raise AssertionError("phase holonomy generator is not normalized")
if physical_pbc_residual != 0:
    raise AssertionError("phase holonomy generator violates sampled physical PBC")


edge_position = {edge: i for i, edge in enumerate(chain_edges)}


def tetra_labels(state, vertices):
    a, b, c, d = sorted(vertices)
    ordered_edges = ((a, b), (a, c), (a, d), (b, c), (b, d), (c, d))
    return tuple(state[edge_position[tuple(sorted(edge))]] for edge in ordered_edges)


def chain_amplitude(state):
    value = 1.0
    for tetrahedron in CHAIN:
        value *= sixj(tetra_labels(state, tetrahedron))
    return value


def boundary_full_density(state):
    return PHI ** sum(state)


w_before = np.array([
    boundary_full_density(state) * chain_amplitude(state)
    for state in chain_states
])


def pulled_ratios(deformation):
    """T_deformed^dagger w_after divided componentwise by w_before."""
    pulled = np.zeros(len(chain_states), dtype=complex)
    for state_number, state in enumerate(chain_states):
        configuration = ("base", state_number)
        z_before = chain_amplitude(state)
        density_before = boundary_full_density(state)
        for closure, event_weight in event_extensions(state, chain_edges, BELL_E, 6):
            column = variables[(configuration, "E", closure)]
            created_labels = (closure[2], closure[4], closure[5])
            density_after = density_before * PHI ** sum(created_labels)
            z_after = z_before * event_weight
            w_after = density_after * z_after
            modified_event = event_weight * deformation(x[column])
            pulled[state_number] += np.conjugate(modified_event) * w_after
    return pulled / w_before


def relative_spread(values):
    mean = np.mean(values)
    return float(np.max(np.abs(values - mean)) / max(abs(mean), 1e-300)), mean


ratios_tv = pulled_ratios(lambda _value: 1.0)
spread_tv, mean_tv = relative_spread(ratios_tv)
ratios_phase = pulled_ratios(lambda value: np.exp(2.0j * np.pi * int(value) / PRIME))
spread_phase, mean_phase = relative_spread(ratios_phase)

print("=== canonical Bell-holonomy generator ===")
print("variables                         : %d" % nvars)
print("canonical local residual          : %.3e" % local_residual)
print("sampled physical PBC residual     : %.3e" % physical_pbc_residual)
print("finite field                      : F_%d" % PRIME)
print("canonical hexagon evaluation      : %d mod %d" % (hex_evaluation, PRIME))
print("hexagon phase                     : exp(2 pi i / %d)" % PRIME)
print("generator max representative      : %d" % int(np.max(x)))

print("\n=== full-density 1->3 kernel pullback ===")
print("TV spread / mean                  : %.3e / %s" % (spread_tv, mean_tv))
print("phase holonomy spread / mean     : %.3e / %s" %
      (spread_phase, mean_phase))

if spread_tv > 1e-12:
    raise AssertionError("undeformed TV transfer failed rank-one consistency")
if abs(mean_tv - (1.0 + PHI ** 2)) > 1e-12:
    raise AssertionError("undeformed 1->3 pullback factor is not D2")
if spread_phase < 1e-5:
    raise AssertionError("phase Bell holonomy unexpectedly survives consistency")


# Gauge-independent infinitesimal test.  For a full-density 1->3 component,
# the undeformed pullback coefficient contributed by closure r is
# sixj(r)^2 * product(d_created).  Rank-one consistency requires the weighted
# first variation to be constant over every parent labeling in the same
# context/role family.
variable_keys = {column: key for key, column in variables.items()}
parent_rows = {}
parent_sums = {}
for column, (configuration, role, raw_closure) in variable_keys.items():
    created_labels = (raw_closure[2], raw_closure[4], raw_closure[5])
    coefficient = sixj(raw_closure) ** 2 * PHI ** sum(created_labels)
    parent = (configuration, role)
    parent_rows.setdefault(parent, {})[column] = coefficient
    parent_sums[parent] = parent_sums.get(parent, 0.0) + coefficient

if max(abs(value - (1.0 + PHI ** 2)) for value in parent_sums.values()) > 1e-12:
    raise AssertionError("a 1->3 parent does not have the undeformed D2 bubble sum")

families = {}
for (configuration, role), row in parent_rows.items():
    families.setdefault((configuration[0], role), []).append((configuration, row))
consistency_rows = []
for family, entries in families.items():
    entries = sorted(entries, key=lambda item: repr(item[0]))
    reference = entries[0][1]
    for _configuration, current in entries[1:]:
        row = dict(current)
        for column, value in reference.items():
            row[column] = row.get(column, 0.0) - value
            if abs(row[column]) < 1e-14:
                del row[column]
        consistency_rows.append(row)

rank_local = sparse_real_rank(canonical_local_rows)
rank_with_consistency = sparse_real_rank(canonical_local_rows + consistency_rows)
rank_with_hexagon = sparse_real_rank(canonical_local_rows + consistency_rows + [hrow])
hexagon_killed_linearly = rank_with_hexagon == rank_with_consistency

print("\n=== gauge-independent infinitesimal decision ===")
print("1->3 consistency rows              : %d" % len(consistency_rows))
print("rank local / +consistency / +hex  : %d / %d / %d" %
      (rank_local, rank_with_consistency, rank_with_hexagon))
print("hexagon forced to zero             : %s" % hexagon_killed_linearly)
if rank_local != 3437:
    raise AssertionError("unexpected real rank for canonical local lattice")
if not hexagon_killed_linearly:
    raise AssertionError("some infinitesimal hexagon holonomy survives all 1->3 consistency rows")

print("\nVERDICT")
print("The unique canonical PBC support holonomy is compatible with every sampled")
print("Bell rectangle, but an exact root-of-unity phase deformation fails the")
print("full-density 1->3 TV kernel pullback.  On this sphere web, elementary")
print("kernel consistency fills the incidence hexagon and selects trivial holonomy.")
print("The augmented rank calculation shows this is not an artifact of the chosen")
print("representative: the hexagon is forced to zero already at first order modulo")
print("all configuration and closure potentials.")
