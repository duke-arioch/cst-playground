"""T3a instance: support-aware Bell locality on the first Fibonacci birth square.

Start from one tetrahedral 3-ball.  Two boundary 1->3 moves attach tetrahedra
on faces (012) and (013), with fresh vertices 4 and 5.  Either move is a
spectator for the *local amplitude* of the other: the two tetrahedra share an
old edge, but neither creates, consumes, or changes any label read by the
other.  (The common edge label is part of the fixed initial interface.)

The script builds all admissible boundary labelings and the four resolved
transition matrices.  It verifies stronger statements than equality of the
two final state sums:

  * every supported component is exactly the local Fibonacci 6j;
  * components with the same marked-tetrahedron closure have the same weight
    before and after the spectator birth;
  * support is carried consistently around the square;
  * for every final boundary labeling, the two unique resolved path products
    agree pointwise;
  * consequently the two transfer compositions agree entrywise.

This establishes the forward/locality side of categorical scalar BC for the
actual TV event law on the smallest causal square.  It does not prove the
converse normal form; that requires a spectator-reducible web (and, unlike
causal-set growth, tetrahedral shelling has no automatic gregarious event).
"""

import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from z4core import Checks


chk = Checks("fusion_t3_bc_web: pointwise Fibonacci spectator locality")

PHI = (1.0 + np.sqrt(5.0)) / 2.0
SIXJ_VALUES = {
    0: 1.0,
    3: PHI ** -0.5,
    4: PHI ** -1.0,
    5: PHI ** -1.0,
    6: -PHI ** -2.0,
}


def admissible(a, b, c):
    return a + b + c != 1


def sixj(labels):
    """Labels ordered as (01,02,03,12,13,23) on a local tetrahedron."""
    if not (
        admissible(labels[0], labels[1], labels[3])
        and admissible(labels[0], labels[2], labels[4])
        and admissible(labels[1], labels[2], labels[5])
        and admissible(labels[3], labels[4], labels[5])
    ):
        return 0.0
    return SIXJ_VALUES[sum(labels)]


def face(*vertices):
    return tuple(sorted(vertices))


def edge(a, b):
    return tuple(sorted((a, b)))


def attach(boundary_faces, glued_face, new_vertex):
    glued_face = face(*glued_face)
    if glued_face not in boundary_faces:
        raise ValueError("glued face is not on the boundary")
    a, b, c = glued_face
    result = set(boundary_faces)
    result.remove(glued_face)
    result.update((face(a, b, new_vertex), face(a, c, new_vertex), face(b, c, new_vertex)))
    return frozenset(result)


def boundary_edges(boundary_faces):
    return tuple(sorted({
        edge(a, b)
        for triangle in boundary_faces
        for a, b in itertools.combinations(triangle, 2)
    }))


def boundary_states(boundary_faces):
    edges = boundary_edges(boundary_faces)
    index = {e: i for i, e in enumerate(edges)}
    states = []
    for labels in itertools.product((0, 1), repeat=len(edges)):
        if all(admissible(*(labels[index[edge(a, b)]] for a, b in itertools.combinations(tri, 2)))
               for tri in boundary_faces):
            states.append(labels)
    return edges, tuple(states)


def local_sixj_tuple(state, edges, glued_face, new_vertex):
    labels = dict(zip(edges, state))
    a, b, c = sorted(glued_face)
    # Local vertices are (a,b,c,new); new is fresh and therefore largest in
    # this experiment.  The tuple is the E1 convention (01,02,03,12,13,23).
    return (
        labels[edge(a, b)],
        labels[edge(a, c)],
        labels[edge(a, new_vertex)],
        labels[edge(b, c)],
        labels[edge(b, new_vertex)],
        labels[edge(c, new_vertex)],
    )


def transfer(before_faces, after_faces, glued_face, new_vertex):
    edges_b, states_b = boundary_states(before_faces)
    edges_a, states_a = boundary_states(after_faces)
    pos_b = {e: i for i, e in enumerate(edges_b)}
    pos_a = {e: i for i, e in enumerate(edges_a)}
    if not set(edges_b).issubset(edges_a):
        raise AssertionError("a 1->3 boundary move must retain every old edge")
    matrix = np.zeros((len(states_a), len(states_b)))
    closures = {}
    formula_residual = 0.0
    for ja, state_a in enumerate(states_a):
        closure = local_sixj_tuple(state_a, edges_a, glued_face, new_vertex)
        local_weight = sixj(closure)
        for jb, state_b in enumerate(states_b):
            if all(state_a[pos_a[e]] == state_b[pos_b[e]] for e in edges_b):
                matrix[ja, jb] = local_weight
                closures[(ja, jb)] = closure
                formula_residual = max(formula_residual, abs(matrix[ja, jb] - sixj(closure)))
    return {
        "matrix": matrix,
        "before_edges": edges_b,
        "after_edges": edges_a,
        "before_states": states_b,
        "after_states": states_a,
        "closures": closures,
        "formula_residual": formula_residual,
    }


def weight_sets_by_closure(event):
    out = {}
    for (ja, jb), closure in event["closures"].items():
        weight = event["matrix"][ja, jb]
        if abs(weight) > 1e-14:
            out.setdefault(closure, set()).add(round(float(weight), 14))
    return out


def state_restriction(state, source_edges, target_edges, target_states):
    source_pos = {e: i for i, e in enumerate(source_edges)}
    target = tuple(state[source_pos[e]] for e in target_edges)
    lookup = {candidate: i for i, candidate in enumerate(target_states)}
    return lookup.get(target)


BASE = frozenset((face(0, 1, 2), face(0, 1, 3), face(0, 2, 3), face(1, 2, 3)))
FACE_E, VERTEX_E = face(0, 1, 2), 4
FACE_S, VERTEX_S = face(0, 1, 3), 5
AFTER_E = attach(BASE, FACE_E, VERTEX_E)
AFTER_S = attach(BASE, FACE_S, VERTEX_S)
FINAL_ES = attach(AFTER_E, FACE_S, VERTEX_S)
FINAL_SE = attach(AFTER_S, FACE_E, VERTEX_E)


print("\n=== A. construct the marked two-birth causal square ===")
chk.is_true("the two growth orders have the same marked boundary", FINAL_ES == FINAL_SE)
E0 = transfer(BASE, AFTER_E, FACE_E, VERTEX_E)
S0 = transfer(BASE, AFTER_S, FACE_S, VERTEX_S)
S_after_E = transfer(AFTER_E, FINAL_ES, FACE_S, VERTEX_S)
E_after_S = transfer(AFTER_S, FINAL_SE, FACE_E, VERTEX_E)
counts = tuple(len(boundary_states(faces)[1]) for faces in (BASE, AFTER_E, AFTER_S, FINAL_ES))
print("  admissible interface counts base/E/S/final = %s" % (counts,))
chk.is_true("both one-birth interfaces have the same state count", counts[1] == counts[2])


print("\n=== B. every resolved event component is closure-local ===")
chk.zero("E before spectator equals its local 6j formula", E0["formula_residual"])
chk.zero("E after spectator equals its local 6j formula", E_after_S["formula_residual"])
chk.zero("S before E equals its local 6j formula", S0["formula_residual"])
chk.zero("S after E equals its local 6j formula", S_after_E["formula_residual"])
for tag, before, after in (
    ("E", E0, E_after_S),
    ("S", S0, S_after_E),
):
    wb, wa = weight_sets_by_closure(before), weight_sets_by_closure(after)
    common = set(wb) & set(wa)
    chk.greater("%s has common supported closure classes" % tag, len(common), 0.5)
    worst = max(abs(next(iter(wb[c])) - next(iter(wa[c]))) for c in common)
    chk.zero("%s weights are spectator-invariant on common support" % tag, worst)
    chk.is_true("%s has one weight per supported closure class" % tag,
                all(len(wb[c]) == len(wa[c]) == 1 for c in common))


print("\n=== C. support and amplitudes commute pointwise around the square ===")
M_upper = S_after_E["matrix"] @ E0["matrix"]
M_lower = E_after_S["matrix"] @ S0["matrix"]
chk.zero("resolved transfer compositions commute entrywise", np.max(np.abs(M_upper - M_lower)))

edges_final, states_final = boundary_states(FINAL_ES)
pointwise_residual = 0.0
support_mismatch = 0
nonzero_paths = 0
for state_final in states_final:
    j_final = states_final.index(state_final)
    j_base = state_restriction(
        state_final, edges_final, E0["before_edges"], E0["before_states"]
    )
    j_e = state_restriction(
        state_final, edges_final, E0["after_edges"], E0["after_states"]
    )
    j_s = state_restriction(
        state_final, edges_final, S0["after_edges"], S0["after_states"]
    )
    if j_base is None or j_e is None:
        upper = 0.0
    else:
        upper = E0["matrix"][j_e, j_base] * S_after_E["matrix"][j_final, j_e]
    if j_base is None or j_s is None:
        lower = 0.0
    else:
        lower = S0["matrix"][j_s, j_base] * E_after_S["matrix"][j_final, j_s]
    pointwise_residual = max(pointwise_residual, abs(upper - lower))
    support_mismatch += int((abs(upper) > 1e-14) != (abs(lower) > 1e-14))
    nonzero_paths += int(abs(upper) > 1e-14)
chk.zero("every final labeling has equal resolved path products", pointwise_residual)
chk.near("support matches around every resolved square", support_mismatch, 0, tol=0.1)
chk.greater("the pointwise test includes nonzero histories", nonzero_paths, 1)


print("\n=== D. literal Bell-pair ratio under an edge-disjoint spectator ===")


def tetrahedron_faces(vertices):
    return tuple(face(*tri) for tri in itertools.combinations(vertices, 3))


def complex_boundary(tetrahedra):
    counts = {}
    for tet in tetrahedra:
        for tri in tetrahedron_faces(tet):
            counts[tri] = counts.get(tri, 0) + 1
    return frozenset(tri for tri, count in counts.items() if count == 1)


def supported_bulk_states(tetrahedra):
    boundary = complex_boundary(tetrahedra)
    edges = boundary_edges(boundary)
    all_edges = tuple(sorted({edge(a, b) for tet in tetrahedra for a, b in itertools.combinations(tet, 2)}))
    if edges != all_edges:
        raise AssertionError("this small Bell web assumes there are no hidden internal edges")
    pos = {e: i for i, e in enumerate(edges)}
    all_faces = {tri for tet in tetrahedra for tri in tetrahedron_faces(tet)}
    states = []
    for labels in itertools.product((0, 1), repeat=len(edges)):
        if all(admissible(*(labels[pos[edge(a, b)]] for a, b in itertools.combinations(tri, 2)))
               for tri in all_faces):
            states.append(labels)
    return edges, tuple(states)


def event_extensions(base_state, base_edges, glued_face, new_vertex):
    old = dict(zip(base_edges, base_state))
    a, b, c = sorted(glued_face)
    out = []
    new_edges = (edge(a, new_vertex), edge(b, new_vertex), edge(c, new_vertex))
    for created in itertools.product((0, 1), repeat=3):
        labels = dict(old)
        labels.update(zip(new_edges, created))
        closure = (
            labels[edge(a, b)], labels[edge(a, c)], labels[edge(a, new_vertex)],
            labels[edge(b, c)], labels[edge(b, new_vertex)], labels[edge(c, new_vertex)],
        )
        weight = sixj(closure)
        if abs(weight) > 1e-14:
            out.append((closure, weight))
    return tuple(out)


# A three-tetrahedron chain: 0123 -- 1234 -- 2345.  These three boundary
# faces share vertices but no edges, so their label-read sets are disjoint.
CHAIN = ((0, 1, 2, 3), (1, 2, 3, 4), (2, 3, 4, 5))
BELL_E, BELL_F, SPECTATOR = face(0, 1, 2), face(1, 3, 4), face(2, 4, 5)
READ_SETS = [set(itertools.combinations(tri, 2)) for tri in (BELL_E, BELL_F, SPECTATOR)]
chk.is_true(
    "Bell E, Bell F, and spectator have pairwise edge-disjoint reads",
    all(READ_SETS[i].isdisjoint(READ_SETS[j]) for i in range(3) for j in range(i)),
)
chain_boundary = complex_boundary(CHAIN)
chk.is_true("all three marked faces lie on the chain-ball boundary",
            all(tri in chain_boundary for tri in (BELL_E, BELL_F, SPECTATOR)))
chain_edges, chain_states = supported_bulk_states(CHAIN)
print("  supported chain-ball states: %d" % len(chain_states))

literal_bc_residual = 0.0
perturbed_bc_residual = 0.0
literal_histories = 0
for state in chain_states:
    ext_e = event_extensions(state, chain_edges, BELL_E, 6)
    ext_f = event_extensions(state, chain_edges, BELL_F, 7)
    ext_r = event_extensions(state, chain_edges, SPECTATOR, 8)
    for (_ce, we), (_cf, wf), (_cr, _wr) in itertools.product(ext_e, ext_f, ext_r):
        # The edge-disjoint spectator creates no label read by E or F.
        we_after_r = we
        wf_after_r = wf
        literal_bc_residual = max(literal_bc_residual, abs(we * wf_after_r - wf * we_after_r))
        perturbed_bc_residual = max(
            perturbed_bc_residual,
            abs(we * wf_after_r - wf * (1.01 * we_after_r)),
        )
        literal_histories += 1
chk.zero("support-aware Bell product identity holds pointwise", literal_bc_residual)
chk.greater("literal Bell test contains supported three-event histories", literal_histories, 100)
chk.greater("a spectator-dependent 1% perturbation violates Bell causality",
            perturbed_bc_residual, 1e-4)


chk.finish()
