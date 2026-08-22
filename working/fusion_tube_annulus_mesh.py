"""Explicit oriented-annulus/flag replication of Fibonacci tube products.

A rectangle with its two side edges identified is triangulated by one
diagonal.  It has two vertices, four edge classes

    bottom X, top Y, seam A, diagonal c,

and two faces with boundary words ``X c A^-1`` and ``Y^-1 c^-1 A``.
Admissible Fibonacci edge labelings are precisely the seven basis tubes in
Hom(A tensor X, Y tensor A).

Stacking two annuli gives a four-face annulus.  Three normalized tetrahedral
diagonal flips reduce it to the minimal mesh and reproduce the complete tube
multiplication derived in ``fusion_tube_geometric_reconstruction.py``.
"""

from __future__ import annotations

import contextlib
import io
import runpy
from dataclasses import dataclass
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    tube = runpy.run_path(str(HERE / "fusion_tube_geometric_reconstruction.py"))

VAC, TAU = tube["VAC"], tube["TAU"]
LABELS = tube["LABELS"]
TUBES = tube["TUBES"]
TUBE_NUMBER = tube["TUBE_NUMBER"]
STRUCTURE = tube["STRUCTURE"]
Tube = tube["Tube"]
outcomes = tube["outcomes"]
sixj = tube["sixj"]
PHI = tube["PHI"]


def max_abs(value):
    return float(np.max(np.abs(value)))


@dataclass(frozen=True)
class Edge:
    name: str
    start: int
    end: int


@dataclass(frozen=True)
class Face:
    name: str
    # Ordered (edge name, orientation +/-1) boundary word.
    word: tuple


class OrientedSurface:
    def __init__(self, vertices, edges, faces):
        self.vertices = tuple(vertices)
        self.edges = {edge.name: edge for edge in edges}
        self.faces = tuple(faces)

    def directed_endpoints(self, edge_name, orientation):
        edge = self.edges[edge_name]
        return ((edge.start, edge.end) if orientation == 1
                else (edge.end, edge.start))

    def edge_incidences(self):
        incidences = {name: [] for name in self.edges}
        for face_number, face in enumerate(self.faces):
            for side_number, (edge, orientation) in enumerate(face.word):
                incidences[edge].append((face_number, side_number, orientation))
        return incidences

    def flags(self):
        return tuple(
            (face_number, side_number, endpoint)
            for face_number, face in enumerate(self.faces)
            for side_number in range(len(face.word))
            for endpoint in (0, 1)
        )

    def flag_involutions(self):
        flags = self.flags()
        number = {flag: index for index, flag in enumerate(flags)}
        s0 = np.zeros(len(flags), dtype=int)
        s1 = np.zeros(len(flags), dtype=int)
        s2 = np.zeros(len(flags), dtype=int)
        incidences = self.edge_incidences()

        def flag_vertex(flag):
            face_number, side_number, endpoint = flag
            edge, orientation = self.faces[face_number].word[side_number]
            directed = self.directed_endpoints(edge, orientation)
            return directed[endpoint]

        for flag, index in number.items():
            face_number, side_number, endpoint = flag
            face = self.faces[face_number]
            s0[index] = number[(face_number, side_number, 1 - endpoint)]
            if endpoint == 1:
                s1[index] = number[(face_number, (side_number + 1) % 3, 0)]
            else:
                s1[index] = number[(face_number, (side_number - 1) % 3, 1)]

            edge_name, _orientation = face.word[side_number]
            other_sides = [
                item for item in incidences[edge_name]
                if item[:2] != (face_number, side_number)
            ]
            if not other_sides:  # boundary flag
                s2[index] = index
            else:
                if len(other_sides) != 1:
                    raise AssertionError("non-manifold edge incidence")
                other_face, other_side, other_orientation = other_sides[0]
                # Match intrinsic edge-end slots, not only vertex ids.  This
                # distinguishes the two half-edges of a loop, whose physical
                # endpoints coincide.
                intrinsic_endpoint = endpoint if _orientation == 1 else 1 - endpoint
                other_endpoint = (intrinsic_endpoint if other_orientation == 1
                                  else 1 - intrinsic_endpoint)
                candidate = (other_face, other_side, other_endpoint)
                if flag_vertex(candidate) != flag_vertex(flag):
                    raise AssertionError("half-edge gluing changes the endpoint vertex")
                s2[index] = number[candidate]
        return flags, (s0, s1, s2)

    def validate_annulus(self):
        for face in self.faces:
            if len(face.word) != 3:
                raise AssertionError("mesh is not triangulated")
            directed = [self.directed_endpoints(*item) for item in face.word]
            if any(directed[index][1] != directed[(index + 1) % 3][0]
                   for index in range(3)):
                raise AssertionError("face boundary word does not close")

        incidences = self.edge_incidences()
        boundary = []
        for edge, items in incidences.items():
            if len(items) == 1:
                boundary.append(edge)
            elif len(items) == 2:
                if items[0][2] + items[1][2] != 0:
                    raise AssertionError("internal edge orientations do not cancel")
            else:
                raise AssertionError("edge is not in one or two faces")
        chi = len(self.vertices) - len(self.edges) + len(self.faces)
        flags, involutions = self.flag_involutions()
        involution_residual = max(
            max_abs(involution[involution] - np.arange(len(flags)))
            for involution in involutions
        )
        if chi != 0 or len(boundary) != 2 or involution_residual:
            raise AssertionError("mesh is not a flagged annulus")
        return {
            "V": len(self.vertices),
            "E": len(self.edges),
            "F": len(self.faces),
            "chi": chi,
            "boundary": tuple(boundary),
            "flags": len(flags),
        }


def minimal_annulus(prefix=""):
    return OrientedSurface(
        vertices=(0, 1),
        edges=(
            Edge(prefix + "X", 0, 0),
            Edge(prefix + "Y", 1, 1),
            Edge(prefix + "A", 0, 1),
            Edge(prefix + "c", 0, 1),
        ),
        faces=(
            Face(prefix + "lower", (
                (prefix + "X", 1), (prefix + "c", 1), (prefix + "A", -1),
            )),
            Face(prefix + "upper", (
                (prefix + "Y", -1), (prefix + "c", -1), (prefix + "A", 1),
            )),
        ),
    )


def stacked_annulus():
    # Lower tube (X,Y,B,d), upper tube (Y,Z,A,c).
    return OrientedSurface(
        vertices=(0, 1, 2),
        edges=(
            Edge("X", 0, 0), Edge("Y", 1, 1), Edge("Z", 2, 2),
            Edge("B", 0, 1), Edge("d", 0, 1),
            Edge("A", 1, 2), Edge("c", 1, 2),
        ),
        faces=(
            Face("lower-0", (("X", 1), ("d", 1), ("B", -1))),
            Face("lower-1", (("Y", -1), ("d", -1), ("B", 1))),
            Face("upper-0", (("Y", 1), ("c", 1), ("A", -1))),
            Face("upper-1", (("Z", -1), ("c", -1), ("A", 1))),
        ),
    )


def admissible(a, b, c):
    return c in outcomes(a, b)


def annulus_labelings():
    labels = []
    for x in LABELS:
        for y in LABELS:
            for a in LABELS:
                for c in LABELS:
                    if admissible(a, x, c) and admissible(y, a, c):
                        labels.append(Tube(x, y, a, c))
    return tuple(labels)


def dimension(label):
    return PHI if label == TAU else 1.0


def flip_amplitude(a, b, c, total, old, new):
    closure = (old, a, total, b, c, new)
    return np.sqrt(dimension(old) * dimension(new)) * sixj(closure), closure


def mesh_product(upper, lower):
    result = np.zeros(7)
    if lower.target != upper.source:
        return result, ()
    x, y, z = lower.source, lower.target, upper.target
    a, b = upper.around, lower.around
    c, d = upper.channel, lower.channel
    records = []
    for output_number, output in enumerate(TUBES):
        if output.source != x or output.target != z:
            continue
        capital_c, total = output.around, output.channel
        if capital_c not in outcomes(a, b):
            continue
        first, closure1 = flip_amplitude(a, b, x, total, capital_c, d)
        second, closure2 = flip_amplitude(a, y, b, total, c, d)
        third, closure3 = flip_amplitude(z, a, b, total, c, capital_c)
        result[output_number] = first * second * third
        records.append((output_number, (closure1, closure2, closure3)))
    return result, tuple(records)


print("=== explicit flagged annuli ===")
minimal_pins = minimal_annulus().validate_annulus()
stack_pins = stacked_annulus().validate_annulus()
print("minimal V/E/F chi boundary flags    : %d/%d/%d %d %s %d" %
      (minimal_pins["V"], minimal_pins["E"], minimal_pins["F"],
       minimal_pins["chi"], minimal_pins["boundary"], minimal_pins["flags"]))
print("stacked V/E/F chi boundary flags    : %d/%d/%d %d %s %d" %
      (stack_pins["V"], stack_pins["E"], stack_pins["F"],
       stack_pins["chi"], stack_pins["boundary"], stack_pins["flags"]))
if set(annulus_labelings()) != set(TUBES):
    raise AssertionError("minimal annulus labelings are not exactly the seven tubes")
print("admissible minimal-mesh labelings    : %d" % len(annulus_labelings()))


print("\n=== stack-and-reduce multiplication ===")
MESH_STRUCTURE = np.zeros_like(STRUCTURE)
nonzero_paths = 0
for upper_number, upper in enumerate(TUBES):
    for lower_number, lower in enumerate(TUBES):
        product, records = mesh_product(upper, lower)
        MESH_STRUCTURE[:, upper_number, lower_number] = product
        nonzero_paths += sum(abs(value) > 1e-14 for value in product)
        for output_number, closures in records:
            if abs(product[output_number]) > 1e-14 and any(
                    abs(sixj(closure)) < 1e-14 for closure in closures):
                raise AssertionError("nonzero stack path contains inadmissible tetrahedron")
mesh_residual = max_abs(MESH_STRUCTURE - STRUCTURE)
print("nonzero reduced stack channels      : %d" % nonzero_paths)
print("mesh-stack vs tube-table residual   : %.3e" % mesh_residual)
if mesh_residual > 1e-12:
    raise AssertionError("explicit annulus stacking disagrees with tube multiplication")


print("\nVERDICT")
print("A two-triangle flagged annulus has exactly the seven Fibonacci tube")
print("labelings.  Gluing two annuli produces a four-triangle annulus, and three")
print("normalized tetrahedral flips reduce every stack to the minimal interface.")
print("All 49 products agree entrywise with the independently reconstructed tube")
print("algebra.  The annular operators are therefore explicit interface meshes,")
print("not only abstract fusion-Hom symbols.")
print("ALL CHECKS PASSED")
