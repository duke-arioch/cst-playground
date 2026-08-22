"""Exact integral and nonlinear audit of the support-complete Fibonacci PBC converse.

Stage I replaces modular-rank evidence by an integral certificate.  A
spanning tree of the S3-quotiented configuration--closure incidence graph
gives a canonical integral basis of its cycle lattice: the coefficients of a
cycle on the non-tree edges.  Unit-pivot elimination then decides whether the
parallel/rectangle lattice is primitive and whether the canonical hexagon is
a primitive generator of the quotient.

Stage II (below the integral certificate) will use the resulting primitive
dual holonomy coordinate in the exact full-density pullback equations.
"""

from __future__ import annotations

import contextlib
import heapq
import io
import runpy
from pathlib import Path


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    inc = runpy.run_path(str(HERE / "fusion_t3_incidence.py"))

variables = inc["variables"]
canonical = inc["canonical_marked_closure"]
local_rows_edge = inc["canonical_local_rows"]
hex_rows_edge = inc["canonical_hexagon_rows"]
hex_index = inc["canonical_independent_hex_indices"][0]
hex_edge = hex_rows_edge[hex_index]


class UnionFind:
    def __init__(self):
        self.parent = {}
        self.size = {}

    def add(self, item):
        if item not in self.parent:
            self.parent[item] = item
            self.size[item] = 1

    def find(self, item):
        self.add(item)
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[item] != item:
            parent = self.parent[item]
            self.parent[item] = root
            item = parent
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


reverse_variables = {column: key for key, column in variables.items()}
endpoints = {}
uf = UnionFind()
tree_edges = set()
chord_edges = []
for column in range(len(variables)):
    configuration, _role, raw_closure = reverse_variables[column]
    ends = (("C", configuration), ("R", canonical(raw_closure)))
    endpoints[column] = ends
    if uf.union(*ends):
        tree_edges.add(column)
    else:
        chord_edges.append(column)

vertices = {vertex for ends in endpoints.values() for vertex in ends}
if len(tree_edges) != len(vertices) - 1:
    raise AssertionError("canonical incidence graph is not connected")
if len(chord_edges) != inc["canonical_cycle_rank"]:
    raise AssertionError("non-tree edges do not have the expected cycle rank")

chord_position = {edge: position for position, edge in enumerate(chord_edges)}


def boundary(row):
    """Oriented incidence boundary; every relation row must give zero."""
    out = {}
    for edge, coefficient in row.items():
        left, right = endpoints[edge]
        out[left] = out.get(left, 0) - coefficient
        out[right] = out.get(right, 0) + coefficient
    return {vertex: value for vertex, value in out.items() if value}


def cycle_coordinates(row):
    """Coordinates in the fundamental-cycle basis are the chord entries."""
    if boundary(row):
        raise AssertionError("a claimed relation is not an incidence cycle")
    return {
        chord_position[edge]: coefficient
        for edge, coefficient in row.items()
        if edge in chord_position and coefficient
    }


local_rows = [cycle_coordinates(row) for row in local_rows_edge]
hex_row = cycle_coordinates(hex_edge)
ncycles = len(chord_edges)


def unit_echelon(source_rows, ncols):
    """Integral row echelon using only unimodular unit-pivot operations.

    Returns normalized pivot equations in elimination order and the residual
    nonzero rows.  If the residual is empty, the pivot rows extend to a basis
    of Z^n and the represented row lattice is primitive.
    """
    rows = {}
    versions = {}
    column_rows = {column: set() for column in range(ncols)}
    heap = []

    def install(row_id, row):
        clean = {column: int(value) for column, value in row.items() if value}
        rows[row_id] = clean
        versions[row_id] = versions.get(row_id, 0) + 1
        for column in clean:
            column_rows[column].add(row_id)
        units = [column for column, value in clean.items() if abs(value) == 1]
        if units:
            pivot = min(units, key=lambda column: (len(column_rows[column]), column))
            score = len(clean) * max(1, len(column_rows[pivot]))
            heapq.heappush(heap, (score, len(clean), row_id, versions[row_id], pivot))

    def uninstall(row_id):
        old = rows.pop(row_id)
        for column in old:
            column_rows[column].discard(row_id)
        return old

    for row_id, row in enumerate(source_rows):
        if row:
            install(row_id, row)

    pivots = []
    while rows:
        choice = None
        while heap:
            _score, _length, row_id, version, suggested = heapq.heappop(heap)
            if row_id not in rows or versions[row_id] != version:
                continue
            units = [column for column, value in rows[row_id].items() if abs(value) == 1]
            if not units:
                continue
            pivot = min(units, key=lambda column: (len(column_rows[column]), column))
            choice = (row_id, pivot if pivot is not None else suggested)
            break
        if choice is None:
            break

        row_id, pivot_column = choice
        pivot_row = uninstall(row_id)
        if pivot_row[pivot_column] == -1:
            pivot_row = {column: -value for column, value in pivot_row.items()}

        affected = list(column_rows[pivot_column])
        for other_id in affected:
            other = uninstall(other_id)
            factor = other.get(pivot_column, 0)
            for column, value in pivot_row.items():
                updated = other.get(column, 0) - factor * value
                if updated:
                    other[column] = updated
                elif column in other:
                    del other[column]
            if other:
                install(other_id, other)

        if column_rows[pivot_column]:
            raise AssertionError("unit pivot column was not cleared")
        pivots.append((pivot_column, pivot_row))

    return pivots, list(rows.values())


print("=== exact integral Bell-homology certificate ===")
print("incidence vertices / edges          : %d / %d" % (len(vertices), len(variables)))
print("tree / chord edges                  : %d / %d" % (len(tree_edges), len(chord_edges)))
print("local relation rows                 : %d" % len(local_rows))

local_pivots, local_residual = unit_echelon(local_rows, ncycles)
print("local unit pivots / residual rows   : %d / %d" %
      (len(local_pivots), len(local_residual)))
if local_residual:
    print("first residual coefficient gcd data : %s" %
          sorted({abs(value) for value in local_residual[0].values()})[:12])

full_pivots, full_residual = unit_echelon(local_rows + [hex_row], ncycles)
print("+hex unit pivots / residual rows    : %d / %d" %
      (len(full_pivots), len(full_residual)))

if len(local_pivots) != ncycles - 1 or local_residual:
    raise AssertionError("local relation lattice lacks a primitive rank-(r-1) certificate")
if len(full_pivots) != ncycles or full_residual:
    raise AssertionError("canonical hexagon does not integrally saturate the cycle lattice")


def primitive_dual(pivots, ncols):
    """Primitive integer covector annihilating a corank-one unit echelon."""
    pivot_columns = {column for column, _row in pivots}
    free_columns = sorted(set(range(ncols)) - pivot_columns)
    if len(free_columns) != 1:
        raise AssertionError("expected exactly one free holonomy coordinate")
    values = {free_columns[0]: 1}
    for pivot, row in reversed(pivots):
        values[pivot] = -sum(
            coefficient * values.get(column, 0)
            for column, coefficient in row.items()
            if column != pivot
        )
    return values


dual_chord = primitive_dual(local_pivots, ncycles)
if any(sum(value * dual_chord.get(column, 0) for column, value in row.items())
       for row in local_rows):
    raise AssertionError("primitive dual does not annihilate the local lattice")
hex_evaluation = sum(value * dual_chord.get(column, 0) for column, value in hex_row.items())
if abs(hex_evaluation) != 1:
    raise AssertionError("hexagon does not evaluate primitively on the dual generator")
if hex_evaluation == -1:
    dual_chord = {column: -value for column, value in dual_chord.items()}
    hex_evaluation = 1

edge_exponent = {edge: dual_chord[position] for position, edge in enumerate(chord_edges)}
edge_exponent.update({edge: 0 for edge in tree_edges})
nonzero_exponents = [value for value in edge_exponent.values() if value]
print("primitive hexagon evaluation       : %d" % hex_evaluation)
print("dual support / max absolute value   : %d / %d" %
      (len(nonzero_exponents), max(abs(value) for value in nonzero_exponents)))
print("INTEGRAL VERDICT: H_1^local is Z, generated primitively by the canonical hexagon;")
print("                  adjoining that hexagon saturates the full integral cycle lattice.")


# Build the exact nonlinear quotient data.  Parallel relations guarantee that
# the holonomy exponent is constant on every (configuration, canonical
# closure) incidence cell, including its E/F and raw-slot realizations.
sixj = inc["web"]["sixj"]
PHI = inc["web"]["PHI"]
canonical_closures = sorted(inc["canonical_closure_orbits"])
closure_number = {closure: number for number, closure in enumerate(canonical_closures)}
cell_exponents = {}
for edge, exponent in edge_exponent.items():
    configuration, _role, raw_closure = reverse_variables[edge]
    cell = (configuration, canonical(raw_closure))
    previous = cell_exponents.setdefault(cell, exponent)
    if previous != exponent:
        raise AssertionError("primitive dual violates a parallel-cell equality")


def coefficient_power(raw_closure):
    """c = 6j^2 times full density on the three created edges = phi^power."""
    tau_count = sum(raw_closure)
    sixj_power = {0: 0, 3: -1, 4: -2, 5: -2, 6: -4}[tau_count]
    return sixj_power + raw_closure[2] + raw_closure[4] + raw_closure[5]


# Check the floating implementation against the exact monomial description,
# and aggregate multiplicities by canonical closure for every parent/role.
parent_terms = {}
for edge in range(len(variables)):
    configuration, role, raw_closure = reverse_variables[edge]
    power = coefficient_power(raw_closure)
    coefficient = sixj(raw_closure) ** 2 * PHI ** (
        raw_closure[2] + raw_closure[4] + raw_closure[5]
    )
    if abs(coefficient - PHI ** power) > 1e-12:
        raise AssertionError("pullback coefficient is not the expected phi monomial")
    closure = canonical(raw_closure)
    key = (closure_number[closure], cell_exponents[(configuration, closure)], power)
    terms = parent_terms.setdefault((configuration, role), {})
    terms[key] = terms.get(key, 0) + 1


def normalized_term_signature(terms):
    return tuple(sorted((closure, exponent, power, multiplicity)
                        for (closure, exponent, power), multiplicity in terms.items()))


family_patterns = {}
for (configuration, role), terms in parent_terms.items():
    family = (configuration[0], role)
    family_patterns.setdefault(family, set()).add(normalized_term_signature(terms))

print("\n=== exact nonlinear quotient data ===")
print("canonical closures                  : %d" % len(canonical_closures))
for family in sorted(family_patterns):
    entries = [key for key in parent_terms if (key[0][0], key[1]) == family]
    print("family %-14s parents / patterns : %d / %d" %
          ((family[0] + "/" + family[1]), len(entries), len(family_patterns[family])))
print("cell holonomy exponent values      : %s" % sorted(set(cell_exponents.values())))

closure_powers = {number: set() for number in range(len(canonical_closures))}
for terms in parent_terms.values():
    for closure, _exponent, power in terms:
        closure_powers[closure].add(power)
print("canonical closure labels/powers:")
for number, closure in enumerate(canonical_closures):
    print("  r%d=%s  phi^%s" %
          (number, "".join(map(str, closure)), sorted(closure_powers[number])))

pair_patterns = {}
for configuration, _role in parent_terms:
    if (configuration, "E") not in parent_terms or (configuration, "F") not in parent_terms:
        continue
    pair = (
        normalized_term_signature(parent_terms[(configuration, "E")]),
        normalized_term_signature(parent_terms[(configuration, "F")]),
    )
    pair_patterns.setdefault(configuration[0], set()).add(pair)
for kind, patterns in sorted(pair_patterns.items()):
    print("%s E/F paired patterns             : %d" % (kind, len(patterns)))
    for number, (left, right) in enumerate(sorted(patterns)):
        print("  %s%d E=%s F=%s" % (kind[0], number, left, right))


# The printed signatures reduce exactly to three closure sums.  Quantum
# dimensions have been absorbed into the nonzero closure potentials:
#
#   A = y0 + phi^2 y1,
#   B = y2 + y3 + phi y4,
#   C = 3 y5 + phi^-1 y6.
#
# A local multiplicative PBC deformation has the form
# g_configuration * f_closure * zeta^edge_exponent.  In a fixed context the
# same g_configuration multiplies the E and F pullbacks.  If their nonzero
# rates have ratio k, every paired pattern therefore obeys E = k F.
block_templates = {
    "A": ((0, 0, 1), (1, 2, 1)),
    "B": ((2, 0, 1), (3, 0, 1), (4, 1, 1)),
    "C": ((5, 0, 3), (6, -1, 1)),
}


def identify_block(signature):
    exponents = {entry[1] for entry in signature}
    if len(exponents) != 1:
        raise AssertionError("a reduced pullback block mixes holonomy powers")
    exponent = next(iter(exponents))
    stripped = tuple((closure, power, multiplicity)
                     for closure, _exponent, power, multiplicity in signature)
    matches = [name for name, template in block_templates.items() if stripped == template]
    if len(matches) != 1:
        raise AssertionError("unrecognized exact closure-sum block: %r" % (signature,))
    return matches[0], exponent


reduced_pair_patterns = {
    kind: {(identify_block(left), identify_block(right)) for left, right in patterns}
    for kind, patterns in pair_patterns.items()
}
expected_pairs = {
    (("A", 0), ("A", 0)),
    (("A", 0), ("B", 0)),
    (("A", 0), ("C", 0)),
    (("B", 0), ("A", 0)),
    (("B", 0), ("B", 0)),
    (("B", 0), ("C", -1)),
    (("C", 0), ("A", 0)),
    (("C", 0), ("B", 1)),
    (("C", 0), ("C", 0)),
}
if set(reduced_pair_patterns) != {"base", "after_R"}:
    raise AssertionError("unexpected pullback context families")
if any(patterns != expected_pairs for patterns in reduced_pair_patterns.values()):
    raise AssertionError("the exact nine-pattern nonlinear reduction changed")

print("\n=== exact nonlinear holonomy decision ===")
print("closure sums                         : A, B, C")
print("exact paired patterns per context   : 9")
print("untwisted implications              : A=kA => k=1; A=kB and A=kC => A=B=C")
print("twisted implication                 : B=k*zeta^-1*C => zeta=1")
print("hypothesis                           : A,B,C and the consistency rates are nonzero")
print("NONLINEAR VERDICT: every nowhere-zero local-completion law satisfying")
print("                   nonzero-rate full-density 1->3 consistency has zeta=1.")
print("                   The multiplicative finite-web holonomy is exactly trivial.")


# Scope diagnostic: decide at first order whether the *sampled physical* PBC
# rows plus canonical parallel covariance and the kernel rows already imply
# the maximal support-rectangle completion used above.
def sparse_real_rank(source_rows, tolerance=1e-10):
    pivots = {}
    for source in source_rows:
        row = {column: float(value) for column, value in source.items()
               if abs(value) > tolerance}
        while row:
            pivot = min(row)
            if pivot not in pivots:
                scale = row[pivot]
                pivots[pivot] = {
                    column: value / scale for column, value in row.items()
                    if abs(value / scale) > tolerance
                }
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


raw_parent_rows = {}
for edge in range(len(variables)):
    configuration, role, raw_closure = reverse_variables[edge]
    coefficient = PHI ** coefficient_power(raw_closure)
    raw_parent_rows.setdefault((configuration, role), {})[edge] = coefficient
kernel_families = {}
for (configuration, role), row in raw_parent_rows.items():
    kernel_families.setdefault((configuration[0], role), []).append((configuration, row))
kernel_rows = []
for entries in kernel_families.values():
    entries = sorted(entries, key=lambda item: repr(item[0]))
    reference = entries[0][1]
    for _configuration, current in entries[1:]:
        row = dict(current)
        for column, value in reference.items():
            row[column] = row.get(column, 0.0) - value
            if abs(row[column]) < 1e-14:
                del row[column]
        kernel_rows.append(row)

physical_covariant_rows = inc["rows"] + inc["canonical_parallel_rows"]
rank_physical_covariant = sparse_real_rank(physical_covariant_rows)
rank_physical_kernel = sparse_real_rank(physical_covariant_rows + kernel_rows)
rank_physical_kernel_local = sparse_real_rank(
    physical_covariant_rows + kernel_rows + local_rows_edge
)
print("\n=== premise scope diagnostic (tangent space) ===")
print("physical PBC + parallel rank         : %d" % rank_physical_covariant)
print("+ full-density kernel rank           : %d" % rank_physical_kernel)
print("+ maximal support rectangles rank    : %d" % rank_physical_kernel_local)
print("maximal rectangles already implied  : %s" %
      (rank_physical_kernel_local == rank_physical_kernel))
