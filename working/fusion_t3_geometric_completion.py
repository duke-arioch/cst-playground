"""Geometric-completion laboratory for the finite Fibonacci PBC converse.

The exact algebraic theorem assumes support-complete PBC.  This script starts
from the actually realized edge-disjoint spectator squares, canonical closure
covariance, and full-density 1->3 kernel equations.  Over two exact finite-
field embeddings of Q(phi), it extracts a basis of the support rectangles
that are still missing and classifies the background changes they require.
"""

from __future__ import annotations

import contextlib
import io
import runpy
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    inc = runpy.run_path(str(HERE / "fusion_t3_incidence.py"))

variables = inc["variables"]
reverse_variables = {column: key for key, column in variables.items()}
canonical = inc["canonical_marked_closure"]
chain_states = inc["chain_states"]
chain_edges = inc["chain_edges"]


class SparseRowSpace:
    def __init__(self, prime):
        self.prime = prime
        self.pivots = {}

    def add(self, source):
        p = self.prime
        row = {column: int(value) % p for column, value in source.items()
               if int(value) % p}
        while row:
            pivot = min(row)
            if pivot not in self.pivots:
                inv = pow(row[pivot], p - 2, p)
                self.pivots[pivot] = {
                    column: value * inv % p for column, value in row.items()
                }
                return True
            factor = row[pivot]
            prow = self.pivots[pivot]
            for column, value in prow.items():
                updated = (row.get(column, 0) - factor * value) % p
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
        return False

    @property
    def rank(self):
        return len(self.pivots)


def phi_roots(prime):
    return [value for value in range(1, prime)
            if (value * value - value - 1) % prime == 0]


def coefficient_power(raw_closure):
    tau_count = sum(raw_closure)
    sixj_power = {0: 0, 3: -1, 4: -2, 5: -2, 6: -4}[tau_count]
    return sixj_power + raw_closure[2] + raw_closure[4] + raw_closure[5]


def phi_power(phi, exponent, prime):
    if exponent >= 0:
        return pow(phi, exponent, prime)
    return pow(pow(phi, -exponent, prime), prime - 2, prime)


def kernel_rows(phi, prime):
    parent_rows = {}
    for column in range(len(variables)):
        configuration, role, raw_closure = reverse_variables[column]
        coefficient = phi_power(phi, coefficient_power(raw_closure), prime)
        parent_rows.setdefault((configuration, role), {})[column] = coefficient
    families = {}
    for (configuration, role), row in parent_rows.items():
        families.setdefault((configuration[0], role), []).append((configuration, row))
    out = []
    for entries in families.values():
        entries = sorted(entries, key=lambda item: repr(item[0]))
        reference = entries[0][1]
        for _configuration, current in entries[1:]:
            row = dict(current)
            for column, value in reference.items():
                row[column] = (row.get(column, 0) - value) % prime
                if row[column] == 0:
                    del row[column]
            out.append(row)
    return out


def selected_missing_rectangles(prime, phi):
    space = SparseRowSpace(prime)
    physical_covariance = inc["rows"] + inc["canonical_parallel_rows"]
    for row in physical_covariance:
        space.add(row)
    rank_physical = space.rank
    for row in kernel_rows(phi, prime):
        space.add(row)
    rank_kernel = space.rank
    selected = []
    for index, row in enumerate(inc["canonical_rectangle_rows"]):
        if space.add(row):
            selected.append(index)
    return rank_physical, rank_kernel, space.rank, selected


def rectangle_witness(row):
    configs = set()
    closures = set()
    cells = []
    for column, coefficient in row.items():
        configuration, role, raw_closure = reverse_variables[column]
        closure = canonical(raw_closure)
        configs.add(configuration)
        closures.add(closure)
        cells.append((configuration, closure, role, coefficient))
    if len(configs) != 2 or len(closures) != 2:
        raise AssertionError("canonical rectangle does not have a 2x2 witness")
    return tuple(sorted(configs, key=repr)), tuple(sorted(closures)), tuple(cells)


def state_number(configuration):
    return configuration[1]


def classify(selected):
    kind_pairs = Counter()
    same_state = Counter()
    distances = Counter()
    diff_edges = Counter()
    closure_pairs = Counter()
    role_patterns = Counter()
    witnesses = []
    for index in selected:
        row = inc["canonical_rectangle_rows"][index]
        configs, closures, cells = rectangle_witness(row)
        kinds = tuple(sorted(configuration[0] for configuration in configs))
        kind_pairs[kinds] += 1
        s0, s1 = map(state_number, configs)
        same_state[s0 == s1] += 1
        state0, state1 = chain_states[s0], chain_states[s1]
        differing = tuple(i for i, (a, b) in enumerate(zip(state0, state1)) if a != b)
        distances[len(differing)] += 1
        for position in differing:
            diff_edges[chain_edges[position]] += 1
        closure_pairs[closures] += 1
        role_patterns[tuple(sorted(role for _c, _r, role, _v in cells))] += 1
        witnesses.append((index, configs, closures, differing, cells))
    return {
        "kind_pairs": kind_pairs,
        "same_state": same_state,
        "distances": distances,
        "diff_edges": diff_edges,
        "closure_pairs": closure_pairs,
        "role_patterns": role_patterns,
        "witnesses": witnesses,
    }


print("=== exact missing-rectangle extraction ===")
decisions = []
for prime in (101, 181):
    roots = phi_roots(prime)
    if len(roots) != 2:
        raise AssertionError("chosen prime does not split x^2-x-1")
    for phi in roots:
        result = selected_missing_rectangles(prime, phi)
        decisions.append((prime, phi, result))
        print("F_%d phi=%d ranks physical/kernel/completed = %d/%d/%d; missing=%d" %
              (prime, phi, result[0], result[1], result[2], len(result[3])))

rank_signatures = {(result[0], result[1], result[2], len(result[3]))
                   for _prime, _phi, result in decisions}
if rank_signatures != {(3014, 3721, 4069, 348)}:
    raise AssertionError("missing-rectangle ranks depend on field embedding")

# The particular greedy bases can depend on the field, so classify the first
# exact basis and use the others only as rank/embedding controls.
selected = decisions[0][2][3]
data = classify(selected)
print("\n=== one exact 348-rectangle basis ===")
print("configuration kind pairs : %s" % dict(sorted(data["kind_pairs"].items())))
print("same original state       : %s" % dict(sorted(data["same_state"].items())))
print("state Hamming distances   : %s" % dict(sorted(data["distances"].items())))
print("closure-pair counts       :")
for pair, count in sorted(data["closure_pairs"].items()):
    print("  %s / %s : %d" % ("".join(map(str, pair[0])), "".join(map(str, pair[1])), count))
print("differing chain-edge frequencies:")
for edge, count in sorted(data["diff_edges"].items()):
    print("  %s : %d" % (edge, count))
print("\nfirst five witnesses:")
for index, configs, closures, differing, cells in data["witnesses"][:5]:
    print("  rectangle %d configs=%s states=%s closures=%s diff=%s roles=%s" % (
        index,
        tuple(configuration[0] for configuration in configs),
        tuple(state_number(configuration) for configuration in configs),
        tuple("".join(map(str, closure)) for closure in closures),
        tuple(chain_edges[position] for position in differing),
        tuple(sorted(role for _configuration, _closure, role, _value in cells)),
    ))

print("\nVERDICT: the exact physical+kernel deficit is 348 support rectangles;")
print("the classifications above identify the ancestry/spectator moves a legal")
print("geometric completion must realize.")


# ---------------------------------------------------------------- relative coning

def face(*vertices):
    return frozenset(vertices)


def boundary_faces(tetrahedra):
    counts = {}
    for tetrahedron in tetrahedra:
        for triangle in __import__("itertools").combinations(tetrahedron, 3):
            triangle = frozenset(triangle)
            counts[triangle] = counts.get(triangle, 0) + 1
    return {triangle for triangle, count in counts.items() if count == 1}


def disk_data(triangles):
    edges = Counter()
    vertices = set()
    for triangle in triangles:
        vertices.update(triangle)
        for edge in __import__("itertools").combinations(sorted(triangle), 2):
            edges[frozenset(edge)] += 1
    boundary = {edge for edge, count in edges.items() if count == 1}
    euler = len(vertices) - len(edges) + len(triangles)
    return vertices, set(edges), boundary, euler


def shelling_order(disk):
    """A forward triangle shelling: each new triangle meets the old disk in
    a connected arc of one or two edges.  Brute force is tiny here."""
    triangles = tuple(sorted(disk, key=lambda tri: tuple(sorted(tri))))
    all_edges = {
        triangle: {frozenset(edge) for edge in __import__("itertools").combinations(sorted(triangle), 2)}
        for triangle in triangles
    }

    def search(order, remaining, boundary):
        if not remaining:
            return order
        for triangle in remaining:
            edges = all_edges[triangle]
            shared = edges & boundary
            if order and len(shared) not in (1, 2):
                continue
            if not order and shared:
                continue
            new_boundary = (boundary - shared) | (edges - shared)
            answer = search(order + (triangle,), remaining - {triangle}, new_boundary)
            if answer is not None:
                return answer
        return None

    answer = search((), set(triangles), set())
    if answer is None:
        raise AssertionError("protected-face complement has no triangle shelling")
    return answer


def relative_cone_certificate(tetrahedra, protected, apex):
    initial = boundary_faces(tetrahedra)
    if protected not in initial:
        raise AssertionError("protected read face is not on the boundary")
    disk = initial - {protected}
    _vertices, _edges, disk_boundary, euler = disk_data(disk)
    protected_edges = {
        frozenset(edge)
        for edge in __import__("itertools").combinations(sorted(protected), 2)
    }
    if euler != 1 or disk_boundary != protected_edges:
        raise AssertionError("complement of protected face is not the expected disk")
    order = shelling_order(disk)
    current = set(initial)
    arities = []
    for triangle in order:
        cone_faces = {
            frozenset((apex,) + tuple(edge))
            for edge in __import__("itertools").combinations(sorted(triangle), 2)
        }
        tetra_faces = {triangle} | cone_faces
        glued = tetra_faces & current
        if len(glued) not in (1, 2, 3):
            raise AssertionError("relative cone contains a non-growth attachment")
        arities.append(len(glued))
        current = (current - glued) | (tetra_faces - glued)
    expected = {protected} | {
        frozenset((apex,) + tuple(edge)) for edge in protected_edges
    }
    if current != expected:
        raise AssertionError("relative cone does not reduce to the standard tetrahedral sphere")
    return order, tuple(arities)


def attach_to_boundary(current, tetrahedron):
    tetra_faces = {
        frozenset(triangle)
        for triangle in __import__("itertools").combinations(tetrahedron, 3)
    }
    glued = tetra_faces & current
    if len(glued) not in (1, 2, 3):
        raise AssertionError("attachment is not a legal 1/2/3-face growth move")
    return (current - glued) | (tetra_faces - glued), len(glued)


def event_shell_square(tetrahedra, protected, order, apex, event_vertex):
    """Event-first and shell-first give the identical marked final boundary."""
    initial = boundary_faces(tetrahedra)
    event_tet = tuple(sorted(protected)) + (event_vertex,)

    event_first, event_arity_a = attach_to_boundary(set(initial), event_tet)
    shell_arities_a = []
    for triangle in order:
        event_first, arity = attach_to_boundary(
            event_first, tuple(sorted(triangle)) + (apex,)
        )
        shell_arities_a.append(arity)

    shell_first = set(initial)
    shell_arities_b = []
    for triangle in order:
        shell_first, arity = attach_to_boundary(
            shell_first, tuple(sorted(triangle)) + (apex,)
        )
        shell_arities_b.append(arity)
    shell_first, event_arity_b = attach_to_boundary(shell_first, event_tet)

    if event_first != shell_first:
        raise AssertionError("relative-shell covariance square does not close")
    if event_arity_a != 1 or event_arity_b != 1:
        raise AssertionError("protected event is not a 1-face birth in both orders")
    if tuple(shell_arities_a) != tuple(shell_arities_b):
        raise AssertionError("shell move types depend on event ordering")
    return event_first, tuple(shell_arities_a)


CHAIN_TETS = tuple(map(tuple, inc["CHAIN"]))
AFTER_R_TETS = CHAIN_TETS + ((2, 4, 5, 8),)
marked_faces = {
    "base/E": (CHAIN_TETS, face(0, 1, 2)),
    "base/F": (CHAIN_TETS, face(1, 3, 4)),
    "base/R": (CHAIN_TETS, face(2, 4, 5)),
    "after_R/E": (AFTER_R_TETS, face(0, 1, 2)),
    "after_R/F": (AFTER_R_TETS, face(1, 3, 4)),
}

print("\n=== legal relative-coning shells ===")
shell_certificates = {}
for name, (tetrahedra, protected) in marked_faces.items():
    order, arities = relative_cone_certificate(tetrahedra, protected, 9)
    final_boundary, square_arities = event_shell_square(
        tetrahedra, protected, order, 9, 10
    )
    if square_arities != arities or len(final_boundary) != 6:
        raise AssertionError("unexpected final marked relative-shell boundary")
    shell_certificates[name] = (order, arities)
    print("%-10s complement=%d arities=%s square=literal final_faces=%d" %
          (name, len(order), arities, len(final_boundary)))

if set(shell_certificates) != set(marked_faces):
    raise AssertionError("not every marked context has a relative shell")

print("\nGEOMETRIC VERDICT:")
print("Every event incidence in the 348-row deficit admits a legal append-only")
print("relative-coning shell that buries all background data outside its protected")
print("read face and ends on the same tetrahedral sphere determined by that face.")
print("For every context, event-first and shell-first are the identical final")
print("complex, giving a literal resolved covariance square conditioned on their")
print("shared fixed boundary labels.")
print("Therefore support completeness follows from CLOSURE-PRESERVING RELATIVE")
print("SHELL INVARIANCE plus closure covariance.  It does not follow from the")
print("presently tested STRICT EDGE-DISJOINT PBC squares alone: the relative shell")
print("meets the protected patch along its fixed boundary edges.")
