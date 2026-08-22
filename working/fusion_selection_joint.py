"""Joint local deformation of the TV interface kernel and event law.

The fixed-kernel classifier eliminates every closure-local event multiplier
except scale.  Here the rank-one boundary state is allowed to move as well.
At first order, its multiplier is the most general product of:

  * one factor for each boundary edge label (1 or tau);
  * one factor for each admissible boundary-triangle type (0, 2, or 3 taus).

The event retains 15 arbitrary resolved closure multipliers.  Linearizing
T(m)^T w_after(s) = alpha_move w_before(s) at the TV point gives an exact
finite-dimensional tangent problem.  We identify its nullspace and compare it
with explicit scale/normalization gauges.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    sel = runpy.run_path(str(HERE / "fusion_selection_general.py"))

e1 = sel["e1"]
FIB = sel["FIB"]
ALL_MOVE_TYPES = sel["ALL_MOVE_TYPES"]
RAW_CLOSURES = sel["RAW_CLOSURES"]
RAW_NUMBER = sel["RAW_NUMBER"]
boundary_interface = sel["boundary_interface"]
adm_labelings = sel["adm_labelings"]
boundary_state = sel["boundary_state"]
transfer_basis = sel["transfer_basis"]
svd_decision = sel["svd_decision"]
SparseRowSpace = sel["SparseRowSpace"]
z_vector_mod = sel["z_vector_mod"]
sixj_mod = sel["sixj_mod"]
mod_power = sel["mod_power"]

FEATURE_NAMES = ("edge_1", "edge_tau", "face_0", "face_2", "face_3")
N_EVENT = len(RAW_CLOSURES)
N_FEATURE = len(FEATURE_NAMES)
N_RATE = len(ALL_MOVE_TYPES)


def boundary_features(cx, states):
    roots = boundary_interface(cx)
    root_number = {root: number for number, root in enumerate(roots)}
    face_positions = []
    for ti, triangle in cx.boundary_faces():
        face_positions.append(tuple(
            root_number[cx.efind((ti, frozenset(edge)))]
            for edge in itertools.combinations(sorted(triangle), 2)
        ))
    out = np.zeros((len(states), N_FEATURE))
    for row, state in enumerate(states):
        out[row, 0] = state.count(0)
        out[row, 1] = state.count(1)
        counts = {0: 0, 2: 0, 3: 0}
        for positions in face_positions:
            tau_count = sum(state[position] for position in positions)
            if tau_count not in counts:
                raise AssertionError("inadmissible boundary face entered feature map")
            counts[tau_count] += 1
        out[row, 2:] = (counts[0], counts[2], counts[3])
    return out


def joint_constraint_matrix():
    ncols = N_EVENT + N_FEATURE + N_RATE
    blocks = []
    move_data = []
    for move_number, (name, build_before, build_after) in enumerate(ALL_MOVE_TYPES):
        before, after = build_before(), build_after()
        matrices, states_before, states_after = transfer_basis(
            before, after, lambda closure: RAW_NUMBER[closure], N_EVENT
        )
        check_before, w_before = boundary_state(before)
        check_after, w_after = boundary_state(after)
        if states_before != check_before or states_after != check_after:
            raise AssertionError("state ordering mismatch")
        T = sum(matrices)
        pulled_event = [matrix.T @ w_after for matrix in matrices]
        pulled_tv = T.T @ w_after
        alpha = float((w_before @ pulled_tv) / (w_before @ w_before))
        if np.max(np.abs(pulled_tv - alpha * w_before)) > 1e-11:
            raise AssertionError("baseline TV pullback failed")
        features_before = boundary_features(before, states_before)
        features_after = boundary_features(after, states_after)
        block = np.zeros((len(states_before), ncols))
        for event_number, column in enumerate(pulled_event):
            block[:, event_number] = column
        for feature in range(N_FEATURE):
            block[:, N_EVENT + feature] = (
                T.T @ (w_after * features_after[:, feature])
                - alpha * w_before * features_before[:, feature]
            )
        block[:, N_EVENT + N_FEATURE + move_number] = -w_before
        blocks.append(block)
        move_data.append({
            "name": name,
            "alpha": alpha,
            "edges_before": len(boundary_interface(before)),
            "edges_after": len(boundary_interface(after)),
            "faces_before": len(before.boundary_faces()),
            "faces_after": len(after.boundary_faces()),
        })
    return np.vstack(blocks), move_data


matrix, move_data = joint_constraint_matrix()
rank, nullity, singular, null_basis = svd_decision(matrix)


def exact_joint_rank(t, prime):
    phi = t * t % prime
    space = SparseRowSpace(prime)
    for move_number, (_name, build_before, build_after) in enumerate(ALL_MOVE_TYPES):
        before, after = build_before(), build_after()
        b_before = boundary_interface(before)
        b_after = boundary_interface(after)
        after_set = set(b_after)
        after_root = {root: after.efind(root) for root in b_before}
        retained = {root: after_root[root] for root in b_before
                    if after_root[root] in after_set}
        consumed = [root for root in b_before if after_root[root] not in after_set]
        shell_roots = after.tet_edge_roots(len(before.tets))
        states_before = adm_labelings(before, FIB)
        states_after = adm_labelings(after, FIB)
        z_before = z_vector_mod(before, t, prime)
        z_after = z_vector_mod(after, t, prime)
        w_before = {
            state: z_before[state] * mod_power(phi, sum(state), prime) % prime
            for state in states_before
        }
        w_after = {
            state: z_after[state] * mod_power(phi, sum(state), prime) % prime
            for state in states_after
        }
        features_before = boundary_features(before, states_before).astype(int)
        features_after = boundary_features(after, states_after).astype(int)
        pulled = [[0 for _state in states_before] for _class in range(N_EVENT)]
        pulled_features = [[0 for _state in states_before] for _feature in range(N_FEATURE)]
        for jb, state_before in enumerate(states_before):
            labels_before = dict(zip(b_before, state_before))
            internal_labels = {after_root[root]: labels_before[root] for root in consumed}
            density = mod_power(phi, sum(labels_before[root] for root in consumed), prime)
            for ja, state_after in enumerate(states_after):
                labels_after = dict(zip(b_after, state_after))
                if not all(labels_after[target] == labels_before[source]
                           for source, target in retained.items()):
                    continue
                labels = dict(labels_after)
                labels.update(internal_labels)
                closure = tuple(labels[root] for root in shell_roots)
                value = density * sixj_mod(closure, t, prime) % prime
                if not value:
                    continue
                weighted = value * w_after[state_after] % prime
                pulled[RAW_NUMBER[closure]][jb] = (
                    pulled[RAW_NUMBER[closure]][jb] + weighted
                ) % prime
                for feature in range(N_FEATURE):
                    pulled_features[feature][jb] = (
                        pulled_features[feature][jb]
                        + weighted * int(features_after[ja, feature])
                    ) % prime
        pulled_tv = [sum(pulled[c][jb] for c in range(N_EVENT)) % prime
                     for jb in range(len(states_before))]
        ratios = {
            pulled_tv[jb] * pow(w_before[state], prime - 2, prime) % prime
            for jb, state in enumerate(states_before) if w_before[state]
        }
        if len(ratios) != 1:
            raise AssertionError("exact joint baseline is not proportional")
        alpha = next(iter(ratios))
        for jb, state in enumerate(states_before):
            row = {event: pulled[event][jb]
                   for event in range(N_EVENT) if pulled[event][jb]}
            for feature in range(N_FEATURE):
                value = (
                    pulled_features[feature][jb]
                    - alpha * w_before[state] * int(features_before[jb, feature])
                ) % prime
                if value:
                    row[N_EVENT + feature] = value
            row[N_EVENT + N_FEATURE + move_number] = -w_before[state] % prime
            space.add(row)
    return space.rank, matrix.shape[1] - space.rank


def gauge_vectors():
    ncols = matrix.shape[1]
    gauges = []
    names = []

    # Overall event scale, accompanied by the same rate scaling.
    event_scale = np.zeros(ncols)
    event_scale[:N_EVENT] = 1.0
    for move_number, data in enumerate(move_data):
        event_scale[N_EVENT + N_FEATURE + move_number] = data["alpha"]
    gauges.append(event_scale)
    names.append("event scale")

    # Uniform factor per boundary edge; only stage normalization/rates change.
    edge_norm = np.zeros(ncols)
    edge_norm[N_EVENT + 0:N_EVENT + 2] = 1.0
    for move_number, data in enumerate(move_data):
        edge_norm[N_EVENT + N_FEATURE + move_number] = (
            data["alpha"] * (data["edges_after"] - data["edges_before"])
        )
    gauges.append(edge_norm)
    names.append("uniform edge normalization")

    # Uniform factor per boundary face.  On a closed triangulated sphere this
    # is proportional to edge normalization, leaving one parameter redundancy.
    face_norm = np.zeros(ncols)
    face_norm[N_EVENT + 2:N_EVENT + 5] = 1.0
    for move_number, data in enumerate(move_data):
        face_norm[N_EVENT + N_FEATURE + move_number] = (
            data["alpha"] * (data["faces_after"] - data["faces_before"])
        )
    gauges.append(face_norm)
    names.append("uniform face normalization")

    # Exact incidence redundancy on every closed triangulated interface:
    # each tau edge belongs to two faces, while a type-2/type-3 face contains
    # two/three tau edges.  Hence 2*N_tau - 2*F_2 - 3*F_3 == 0 statewise.
    incidence_zero = np.zeros(ncols)
    incidence_zero[N_EVENT + 1] = 2.0
    incidence_zero[N_EVENT + 3] = -2.0
    incidence_zero[N_EVENT + 4] = -3.0
    gauges.append(incidence_zero)
    names.append("edge/face incidence identity")

    return names, np.column_stack(gauges)


gauge_names, gauges = gauge_vectors()
gauge_residual = float(np.max(np.abs(matrix @ gauges)))
gauge_rank = int(np.linalg.matrix_rank(gauges, tol=1e-10))
projector = null_basis @ null_basis.T
gauge_projection_residual = float(np.max(np.abs(projector @ gauges - gauges)))

print("=== joint event/interface tangent selection ===")
print("variables event/features/rates       : %d / %d / %d" %
      (N_EVENT, N_FEATURE, N_RATE))
print("constraint shape / rank / nullity    : %s / %d / %d" %
      (matrix.shape, rank, nullity))
print("smallest nonzero singular values     : %s" %
      ", ".join("%.3e" % value for value in singular[max(0, rank - 5):rank]))
print("explicit gauge vectors / rank        : %d / %d" %
      (gauges.shape[1], gauge_rank))
print("gauge equation/projection residuals  : %.3e / %.3e" %
      (gauge_residual, gauge_projection_residual))
for name, vector in zip(gauge_names, gauges.T):
    print("  %-30s norm %.6f" % (name, np.linalg.norm(vector)))

physical_nullity = nullity - gauge_rank
if gauge_residual > 1e-10 or gauge_projection_residual > 1e-8:
    raise AssertionError("an expected normalization gauge is not in the nullspace")
if physical_nullity < 0:
    raise AssertionError("gauge rank exceeds joint nullity")

print("physical tangent nullity after gauges: %d" % physical_nullity)

print("\nexact finite-field joint certificates:")
exact_decisions = []
for prime in (101, 181):
    roots = [value for value in range(1, prime)
             if (value ** 4 - value ** 2 - 1) % prime == 0]
    for t in roots:
        decision = exact_joint_rank(t, prime)
        exact_decisions.append((prime, t, decision))
        print("  F_%d t=%-3d rank/nullity %d/%d" %
              (prime, t, decision[0], decision[1]))
if any(decision != (20, 4) for _prime, _t, decision in exact_decisions):
    raise AssertionError("joint selection rank depends on finite-field embedding")


def physical_basis(nullspace, gauge_matrix, tolerance=1e-9):
    qg, _r = np.linalg.qr(gauge_matrix)
    projected = nullspace - qg @ (qg.T @ nullspace)
    u, singular_values, _vh = np.linalg.svd(projected, full_matrices=False)
    keep = singular_values > tolerance
    return u[:, keep], singular_values[keep]


physical_vectors, physical_singular = physical_basis(null_basis, gauges)
if physical_vectors.shape[1] != physical_nullity:
    raise AssertionError("failed to isolate the physical tangent complement")
if physical_nullity:
    candidate = physical_vectors[:, 0]
    scale = max(
        np.max(np.abs(candidate[:N_EVENT])),
        np.max(np.abs(candidate[N_EVENT:N_EVENT + N_FEATURE])),
        1e-300,
    )
    candidate = candidate / scale
    print("\nnormalized surviving tangent:")
    by_count = {}
    for closure, number in RAW_NUMBER.items():
        value = candidate[number]
        by_count.setdefault(sum(closure), []).append(value)
        print("  event %s tau=%d : %+.8f" %
              ("".join(map(str, closure)), sum(closure), value))
    print("  feature coefficients:")
    for feature, name in enumerate(FEATURE_NAMES):
        print("    %-10s : %+.8f" % (name, candidate[N_EVENT + feature]))
    print("  rate coefficients:")
    for move_number, data in enumerate(move_data):
        print("    %-14s : %+.8f" %
              (data["name"], candidate[N_EVENT + N_FEATURE + move_number]))
    print("  event spread within tau-count classes:")
    for count, values in sorted(by_count.items()):
        print("    tau=%d mean=%+.8f spread=%.3e" %
              (count, np.mean(values), np.max(values) - np.min(values)))

print("\nVERDICT")
if physical_nullity == 0:
    print("The smallest joint edge/face-local kernel deformation is rigid:")
    print("only event scale and boundary normalization conventions survive.")
else:
    print("%d non-gauge joint local directions survive; inspect as matter candidates." %
          physical_nullity)
print("ALL CHECKS PASSED")
