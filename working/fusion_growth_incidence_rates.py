"""Incidence selection for append-only tetrahedral growth.

The boundary is a simplicial triangulated 2-sphere.  Attaching one fresh
tetrahedron along one, two, or three connected boundary faces induces the
1->3, 2->2, or 3->1 boundary Pachner move.  Only the 2->2 closure changes the
resolved diagonal and therefore requires an F recoupling.

The script asks whether raw incidence counts select the relative frequency of
fixed-tree (1->3,3->1) and recoupling (2->2) events.  It proves the finite
selection gap constructively: every positive triple of per-incidence hazards
is local and relabeling covariant, but gives a different event mixture.  The
equal-hazard law is then measured as an explicitly labelled benchmark.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import random

import numpy as np


def face(*vertices):
    return frozenset(vertices)


@dataclass
class SphereBoundary:
    faces: set[frozenset[int]]
    next_vertex: int

    @classmethod
    def tetrahedron(cls):
        return cls({
            face(0, 1, 2), face(0, 1, 3),
            face(0, 2, 3), face(1, 2, 3),
        }, 4)

    def copy(self):
        return SphereBoundary(set(self.faces), self.next_vertex)

    def vertices(self):
        return set().union(*self.faces)

    def edge_faces(self):
        out = defaultdict(list)
        for triangle in self.faces:
            a, b, c = sorted(triangle)
            for edge in ((a, b), (a, c), (b, c)):
                out[edge].append(triangle)
        return out

    def validate(self):
        vertices = self.vertices()
        incidences = self.edge_faces()
        if any(len(items) != 2 for items in incidences.values()):
            raise AssertionError("boundary is not a closed two-manifold")
        if len(vertices) - len(incidences) + len(self.faces) != 2:
            raise AssertionError("boundary Euler characteristic is not two")
        adjacency = defaultdict(set)
        for a, b in incidences:
            adjacency[a].add(b)
            adjacency[b].add(a)
        reached = {next(iter(vertices))}
        frontier = list(reached)
        while frontier:
            vertex = frontier.pop()
            for neighbor in adjacency[vertex] - reached:
                reached.add(neighbor)
                frontier.append(neighbor)
        if reached != vertices:
            raise AssertionError("boundary is disconnected")

    def moves_13(self):
        return tuple(sorted((tuple(sorted(item)) for item in self.faces)))

    def moves_22(self):
        moves = []
        incidences = self.edge_faces()
        edges = set(incidences)
        for edge, triangles in incidences.items():
            a, b = edge
            c = next(iter(triangles[0] - set(edge)))
            d = next(iter(triangles[1] - set(edge)))
            if c == d or tuple(sorted((c, d))) in edges:
                continue
            moves.append((a, b))
        return tuple(sorted(moves))

    def moves_31(self):
        incident = defaultdict(list)
        for triangle in self.faces:
            for vertex in triangle:
                incident[vertex].append(triangle)
        moves = []
        for vertex, triangles in incident.items():
            if len(triangles) != 3:
                continue
            neighbors = set().union(*triangles) - {vertex}
            if len(neighbors) != 3:
                continue
            cap = frozenset(neighbors)
            if cap in self.faces:
                continue
            expected = {
                frozenset({vertex, a, b})
                for a in neighbors for b in neighbors if a < b
            }
            if set(triangles) == expected:
                moves.append(vertex)
        return tuple(sorted(moves))

    def move_counts(self):
        return (len(self.moves_13()), len(self.moves_22()), len(self.moves_31()))

    def apply(self, kind, item):
        if kind == 0:  # 1->3
            a, b, c = item
            triangle = frozenset(item)
            if triangle not in self.faces:
                raise AssertionError("stale 1->3 move")
            n = self.next_vertex
            self.next_vertex += 1
            self.faces.remove(triangle)
            self.faces.update({face(a, b, n), face(a, c, n), face(b, c, n)})
        elif kind == 1:  # 2->2
            a, b = item
            triangles = self.edge_faces()[tuple(sorted((a, b)))]
            c = next(iter(triangles[0] - {a, b}))
            d = next(iter(triangles[1] - {a, b}))
            self.faces.difference_update(triangles)
            self.faces.update({face(a, c, d), face(b, c, d)})
        else:  # 3->1
            vertex = item
            triangles = [item for item in self.faces if vertex in item]
            neighbors = set().union(*triangles) - {vertex}
            self.faces.difference_update(triangles)
            self.faces.add(frozenset(neighbors))
        self.validate()

    def relabel(self, permutation):
        return SphereBoundary({
            frozenset(permutation[vertex] for vertex in triangle)
            for triangle in self.faces
        }, max(permutation.values()) + 1)


def opportunities(boundary):
    return (boundary.moves_13(), boundary.moves_22(), boundary.moves_31())


def choose_move(boundary, hazards, rng):
    choices = opportunities(boundary)
    weighted = []
    for kind, items in enumerate(choices):
        weighted.extend((hazards[kind], kind, item) for item in items)
    total = sum(weight for weight, _kind, _item in weighted)
    target = rng.random() * total
    running = 0.0
    for weight, kind, item in weighted:
        running += weight
        if target <= running:
            return kind, item
    return weighted[-1][1:]


def simulate(hazards, seed, steps, burnin):
    boundary = SphereBoundary.tetrahedron()
    rng = random.Random(seed)
    selected = np.zeros(3, dtype=int)
    opportunity_fractions = []
    flip_fractions = []
    for step in range(steps):
        counts = np.array(boundary.move_counts(), dtype=float)
        weighted = counts * np.asarray(hazards)
        if step >= burnin:
            opportunity_fractions.append(counts / np.sum(counts))
            flip_fractions.append(weighted[1] / np.sum(weighted))
        kind, item = choose_move(boundary, hazards, rng)
        if step >= burnin:
            selected[kind] += 1
        boundary.apply(kind, item)
    return {
        "vertices": len(boundary.vertices()),
        "selected": selected / np.sum(selected),
        "opportunities": np.mean(opportunity_fractions, axis=0),
        "weighted_flip": float(np.mean(flip_fractions)),
        "final_counts": boundary.move_counts(),
        "boundary": boundary,
    }


print("=== elementary append-only incidence ===")
sample = SphereBoundary.tetrahedron()
sample.validate()
sample.apply(0, sample.moves_13()[0])
sample.apply(1, sample.moves_22()[0])
counts = sample.move_counts()
vertices = sorted(sample.vertices())
permuted_vertices = list(reversed(vertices))
permutation = dict(zip(vertices, permuted_vertices))
relabelled_counts = sample.relabel(permutation).move_counts()
print("sample V/F and 1-3/2-2/3-1 counts  : %d/%d and %s" %
      (len(sample.vertices()), len(sample.faces), counts))
print("relabeling count residual             : %s" %
      (tuple(np.subtract(counts, relabelled_counts)),))
if counts != relabelled_counts or min(counts) == 0:
    raise AssertionError("move incidence is not relabeling invariant or complete")


print("\n=== finite selection gap ===")
# Every hazard vector below is positive, depends only on the local closure
# type, and is therefore label-covariant.  Incidence cannot distinguish them.
LAWS = {
    "equal": (1.0, 1.0, 1.0),
    "flip-slow": (1.0, 0.5, 1.0),
    "flip-fast": (1.0, 2.0, 1.0),
}
sample_counts = np.asarray(counts, dtype=float)
sample_mixtures = {}
for name, hazards in LAWS.items():
    weights = sample_counts * np.asarray(hazards)
    mixture = weights / np.sum(weights)
    sample_mixtures[name] = mixture
    print("%-9s closure mixture                 : %.6f %.6f %.6f" %
          (name, *mixture))
selection_gap = max(value[1] for value in sample_mixtures.values()) - min(
    value[1] for value in sample_mixtures.values()
)
print("covariant recoupling-frequency gap   : %.6f" % selection_gap)
if selection_gap < 0.1:
    raise AssertionError("inequivalent covariant hazard laws were not separated")


print("\n=== incidence-only stochastic benchmark ===")
STEPS = 500
BURNIN = 100
TRAJECTORIES = 6
summaries = {}
for law_number, (name, hazards) in enumerate(LAWS.items()):
    runs = [
        simulate(hazards, 2603000 + 100 * law_number + run, STEPS, BURNIN)
        for run in range(TRAJECTORIES)
    ]
    vertices_mean = np.mean([run["vertices"] for run in runs])
    selected_mean = np.mean([run["selected"] for run in runs], axis=0)
    selected_error = np.std([run["selected"] for run in runs], axis=0, ddof=1)
    opportunities_mean = np.mean([run["opportunities"] for run in runs], axis=0)
    weighted_flip = np.mean([run["weighted_flip"] for run in runs])
    summaries[name] = {
        "vertices": vertices_mean,
        "selected": selected_mean,
        "selected_error": selected_error,
        "opportunities": opportunities_mean,
        "weighted_flip": weighted_flip,
    }
    print("%-9s final <V> / opportunity mix     : %7.2f / %.4f %.4f %.4f" %
          (name, vertices_mean, *opportunities_mean))
    print("%-9s selected mix (run std)          : %.4f %.4f %.4f  (%s)" %
          ("", *selected_mean,
           " ".join("%.4f" % value for value in selected_error)))
    print("%-9s predicted/observed flip fraction: %.4f / %.4f" %
          ("", weighted_flip, selected_mean[1]))

benchmark_flip = summaries["equal"]["selected"][1]
prediction_error = abs(
    summaries["equal"]["weighted_flip"] - benchmark_flip
)
print("equal-hazard recoupling benchmark    : %.6f" % benchmark_flip)
print("prediction/observation residual      : %.3e" % prediction_error)
if prediction_error > 0.02:
    raise AssertionError("incidence prediction did not match selected events")


print("\nVERDICT")
print("Actual append-only triangulation incidence determines the number of each")
print("available closure but does not determine their relative per-incidence")
print("hazards: at least two physical rate ratios remain.  Equal hazards give a")
print("well-defined reproducible benchmark, not a theorem-selected law.  The 2->2")
print("fraction measured below is therefore an input for network scaling, with")
print("flip-slow/flip-fast laws retained as mandatory sensitivity controls.")
print("ALL CHECKS PASSED")
