"""E0: pointed categorical anchor for the fusion-growth programme.

The same four symbols support two distinct models:

  label-weight mode
      Every V4 edge labeling is allowed.  A triangle's fused label is read
      by a tunable face weight.  This is exactly the current QSG Flavor
      simplicial model.

  fusion-admissible mode
      A triangle contributes only when Hom(1, a tensor b tensor c) is
      nonzero.  For Vec_V4 this is the flatness constraint a^b^c=0.

The second is the local admissibility rule used by a Vec_G state sum; it is
not licensed merely by calling the first model categorical.  For V4 it is
also the beta=0 corner of the existing weighted family.  This script proves
both statements matrix-by-matrix and then reproduces the published
clock-times-qubit spectral ratio through the fusion-rule code path.

Only fusion-ring data are used here.  F-symbols and Pachner coherence are E1.
"""

import itertools

import numpy as np

from fusion_rules import FusionRing, fibonacci_ring, klein_four_ring
from z4core import Checks


chk = Checks("fusion_growth_anchor: pointed label/fusion semantics")


def states_and_index(ring: FusionRing, lmax: int):
    states = []
    for length in range(3, lmax + 1):
        states.extend(itertools.product(ring.labels, repeat=length))
    return states, {state: i for i, state in enumerate(states)}


def face_factor(ring: FusionRing, word, beta: float, mode: str) -> float:
    if mode == "label_weight":
        total = ring.deterministic_product(word)
        return 1.0 if total == ring.unit else beta
    if mode == "fusion_admissible":
        return float(ring.word_multiplicity(word, ring.unit))
    raise ValueError(f"unknown face mode {mode!r}")


def build_transfer(
    ring: FusionRing,
    lmax: int,
    bp: float,
    bc: float,
    mp: float,
    mc: float,
    tc: float,
    mode: str,
):
    states, idx = states_and_index(ring, lmax)
    matrix = np.zeros((len(states), len(states)))
    pitch_link = lambda value: 1.0 if value == ring.unit else mp
    cap_link = lambda value: 1.0 if value == ring.unit else mc
    for state in states:
        length = len(state)
        col = idx[state]
        if length < lmax:
            for i in range(length):
                old = state[i]
                for p1 in ring.labels:
                    for p2 in ring.labels:
                        target = state[:i] + (p1, p2) + state[i + 1 :]
                        matrix[idx[target], col] += (
                            face_factor(ring, (old, p1, p2), bp, mode)
                            * pitch_link(p1)
                            * pitch_link(p2)
                        )
        if length > 3:
            for i in range(length):
                e1, e2 = state[i], state[(i + 1) % length]
                for p in ring.labels:
                    if i + 1 < length:
                        target = state[:i] + (p,) + state[i + 2 :]
                    else:
                        target = (p,) + state[1 : length - 1]
                    matrix[idx[target], col] += (
                        tc
                        * face_factor(ring, (e1, e2, p), bc, mode)
                        * cap_link(p)
                    )
    return matrix, states


def legacy_v4_transfer(lmax, bp, bc, mp, mc, tc):
    """Independent copy of the pre-categorical XOR definition."""
    labels = range(4)
    states = []
    for length in range(3, lmax + 1):
        states.extend(itertools.product(labels, repeat=length))
    idx = {state: i for i, state in enumerate(states)}
    matrix = np.zeros((len(states), len(states)))
    fp = lambda h: 1.0 if h == 0 else bp
    fc = lambda h: 1.0 if h == 0 else bc
    lp = lambda value: 1.0 if value == 0 else mp
    lc = lambda value: 1.0 if value == 0 else mc
    for state in states:
        length = len(state)
        col = idx[state]
        if length < lmax:
            for i in range(length):
                e = state[i]
                for p1 in labels:
                    for p2 in labels:
                        target = state[:i] + (p1, p2) + state[i + 1 :]
                        matrix[idx[target], col] += fp(e ^ p1 ^ p2) * lp(p1) * lp(p2)
        if length > 3:
            for i in range(length):
                e1, e2 = state[i], state[(i + 1) % length]
                for p in labels:
                    if i + 1 < length:
                        target = state[:i] + (p,) + state[i + 2 :]
                    else:
                        target = (p,) + state[1 : length - 1]
                    matrix[idx[target], col] += tc * fc(e1 ^ e2 ^ p) * lc(p)
    return matrix, states


def necklace_canon(state):
    candidates = []
    for r in range(len(state)):
        rotated = state[r:] + state[:r]
        candidates.extend((rotated, rotated[::-1]))
    return min(candidates)


def build_orbit_transfer(ring, lmax, bp, bc, mp, mc, tc, mode):
    reps = []
    for length in range(3, lmax + 1):
        reps.extend(sorted({
            necklace_canon(state)
            for state in itertools.product(ring.labels, repeat=length)
        }))
    idx = {state: i for i, state in enumerate(reps)}
    matrix = np.zeros((len(reps), len(reps)))
    lp = lambda value: 1.0 if value == ring.unit else mp
    lc = lambda value: 1.0 if value == ring.unit else mc
    for state in reps:
        length = len(state)
        col = idx[state]
        if length < lmax:
            for i in range(length):
                old = state[i]
                for p1 in ring.labels:
                    for p2 in ring.labels:
                        target = necklace_canon(state[:i] + (p1, p2) + state[i + 1 :])
                        matrix[idx[target], col] += (
                            face_factor(ring, (old, p1, p2), bp, mode) * lp(p1) * lp(p2)
                        )
        if length > 3:
            for i in range(length):
                e1, e2 = state[i], state[(i + 1) % length]
                for p in ring.labels:
                    if i + 1 < length:
                        target = state[:i] + (p,) + state[i + 2 :]
                    else:
                        target = (p,) + state[1 : length - 1]
                    matrix[idx[necklace_canon(target)], col] += (
                        tc
                        * face_factor(ring, (e1, e2, p), bc, mode)
                        * lc(p)
                    )
    return matrix, reps


def s3_radii(matrix, reps):
    permutations = list(itertools.permutations((1, 2, 3)))
    sign = {
        (1, 2, 3): 1,
        (2, 3, 1): 1,
        (3, 1, 2): 1,
        (2, 1, 3): -1,
        (1, 3, 2): -1,
        (3, 2, 1): -1,
    }
    idx = {state: i for i, state in enumerate(reps)}

    def action(q):
        relabel = {0: 0, 1: q[0], 2: q[1], 3: q[2]}
        result = np.zeros_like(matrix)
        for state in reps:
            target = necklace_canon(tuple(relabel[x] for x in state))
            result[idx[target], idx[state]] = 1.0
        return result

    actions = {q: action(q) for q in permutations}
    ptriv = sum(actions.values()) / 6.0
    psign = sum(sign[q] * actions[q] for q in permutations) / 6.0
    pstd = np.eye(len(reps)) - ptriv - psign

    def radius(projector):
        values, vectors = np.linalg.eigh((projector + projector.T) / 2.0)
        basis = vectors[:, values > 0.5]
        return float(np.max(np.abs(np.linalg.eigvals(basis.T @ matrix @ basis))))

    return radius(ptriv), radius(psign), radius(pstd)


print("\n=== A. validate the pointed and first non-pointed fusion rings ===")
v4 = klein_four_ring()
fib = fibonacci_ring()
v4.validate()
fib.validate()
chk.is_true("V4 fusion is deterministic", v4.deterministic_product((1, 2, 3)) == 0)
chk.is_true(
    "Fibonacci fusion branches",
    fib.word_distribution(("tau", "tau")) == {"1": 1, "tau": 1},
)


print("\n=== B. the fusion-rule code path exactly recovers the existing model ===")
knobs = (-0.294, -1.678, -1.612, -0.275, 0.425)
legacy, legacy_states = legacy_v4_transfer(4, *knobs)
anchored, anchored_states = build_transfer(v4, 4, *knobs, mode="label_weight")
chk.is_true("state ordering is unchanged", legacy_states == anchored_states)
chk.zero("categorical label mode equals the XOR transfer entrywise", np.max(np.abs(legacy - anchored)))


print("\n=== C. Vec_V4 fusion admissibility is the delta-weight corner, not a synonym ===")
delta_weighted, _ = build_transfer(v4, 4, 0.0, 0.0, knobs[2], knobs[3], knobs[4], "label_weight")
admissible, _ = build_transfer(v4, 4, *knobs, mode="fusion_admissible")
chk.zero("fusion admissibility equals bp=bc=0 in the weighted V4 family", np.max(np.abs(delta_weighted - admissible)))
relative_change = np.linalg.norm(anchored - admissible) / np.linalg.norm(anchored)
survival = np.count_nonzero(admissible) / np.count_nonzero(anchored)
print(f"  generic weighted -> fusion-admissible: relative change {relative_change:.6f}")
print(f"  nonzero transition entries retained: {survival:.6f}")
chk.greater("generic weighted dynamics is genuinely changed by fusion admissibility", relative_change, 0.1)
chk.less("fusion admissibility removes transitions", survival, 0.9)


print("\n=== D. recover the published dominant clock-times-qubit ratio ===")
weighted_orbit, reps = build_orbit_transfer(v4, 5, *knobs, mode="label_weight")
rw_triv, rw_sign, rw_std = s3_radii(weighted_orbit, reps)
weighted_ratio = rw_std / rw_triv
print(
    f"  weighted: r_std/r_triv={weighted_ratio:.6f}, "
    f"r_sign/r_triv={rw_sign / rw_triv:.6f}"
)
chk.near("fusion-rule path reproduces qsgc_pachner_flavor ratio", weighted_ratio, 1.2102, tol=1e-3)

admissible_orbit, reps2 = build_orbit_transfer(v4, 5, *knobs, mode="fusion_admissible")
ra_triv, ra_sign, ra_std = s3_radii(admissible_orbit, reps2)
admissible_ratio = ra_std / ra_triv
print(
    f"  fusion-admissible: r_std/r_triv={admissible_ratio:.6f}, "
    f"r_sign/r_triv={ra_sign / ra_triv:.6f}"
)
chk.is_true("orbit bases agree between the two semantics", reps == reps2)
chk.is_true(
    "the published spectral claim is not silently transferred to the admissible model",
    abs(admissible_ratio - weighted_ratio) > 1e-3,
    f"weighted={weighted_ratio:.6f}, admissible={admissible_ratio:.6f}",
)


chk.finish()
