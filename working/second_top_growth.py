"""Legal second-top growth from a theta causet to the K3,3 Hasse graph.

Before: bottom < three middles < old top, with H1(Z3)=Z3^2 and M3 memory.
After: add a new maximal top above the same middles.  The undirected Hasse
graph is K3,3, H1(Z3)=Z3^4, and the causal automorphism group is S3 x S2.

The audit distinguishes static minimal character memory from dynamical
inheritance of the old theta POVM under the rectangular growth transfer.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import differential_evolution, least_squares


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    qutrit = runpy.run_path(str(HERE / "collective_qutrit_backreaction.py"))
    theta4 = runpy.run_path(str(HERE / "overlapping_theta_global_sewing.py"))

MOD = 3
OMEGA = np.exp(2j * np.pi / 3.0)
TOL = 1e-9

# Edges l0,l1,l2 (bottom-middle), u0,u1,u2 (middle-oldtop),
# v0,v1,v2 (middle-newtop).
INCIDENCE_AFTER = np.array([
    [1, 1, 1, 0, 0, 0, 0, 0, 0],
    [1, 0, 0, 1, 0, 0, 1, 0, 0],
    [0, 1, 0, 0, 1, 0, 0, 1, 0],
    [0, 0, 1, 0, 0, 1, 0, 0, 1],
    [0, 0, 0, 1, 1, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 1, 1],
], dtype=int)


def cycle(top_offset, first, second):
    result = np.zeros(9, dtype=int)
    result[first] = 1
    result[top_offset + first] = -1
    result[second] = -1
    result[top_offset + second] = 1
    return result % MOD


CYCLES = np.column_stack((
    cycle(3, 0, 1), cycle(3, 1, 2),
    cycle(6, 0, 1), cycle(6, 1, 2),
))
TRIANGLE = ((1, 1), (0, 1), (0, 0))


def max_abs(value):
    return float(np.max(np.abs(value)))


def mod_rank(matrix, modulus=MOD):
    a = np.asarray(matrix, dtype=int).copy() % modulus
    rows, cols = a.shape
    rank = 0
    for col in range(cols):
        pivot = next((row for row in range(rank, rows) if a[row, col]), None)
        if pivot is None:
            continue
        a[[rank, pivot]] = a[[pivot, rank]]
        a[rank] = a[rank] * pow(int(a[rank, col]), -1, modulus) % modulus
        for row in range(rows):
            if row != rank and a[row, col]:
                a[row] = (a[row] - a[row, col] * a[rank]) % modulus
        rank += 1
    return rank


def mod_inverse(matrix, modulus=MOD):
    matrix = np.asarray(matrix, dtype=int) % modulus
    n = matrix.shape[0]
    augmented = np.concatenate((matrix.copy(), np.eye(n, dtype=int)), axis=1)
    for col in range(n):
        pivot = next(row for row in range(col, n) if augmented[row, col])
        augmented[[col, pivot]] = augmented[[pivot, col]]
        augmented[col] = (augmented[col]
                          * pow(int(augmented[col, col]), -1, modulus)) % modulus
        for row in range(n):
            if row != col and augmented[row, col]:
                augmented[row] = (augmented[row]
                                  - augmented[row, col] * augmented[col]) % modulus
    return augmented[:, n:] % modulus


def cycle_coordinates(vector):
    for coordinates in itertools.product(range(MOD), repeat=4):
        if np.array_equal((CYCLES @ np.asarray(coordinates)) % MOD,
                          np.asarray(vector) % MOD):
            return np.asarray(coordinates, dtype=int)
    raise ValueError("not in cycle space")


def edge_automorphism(middle_permutation, swap_tops):
    operator = np.zeros((9, 9), dtype=int)
    for old, new in enumerate(middle_permutation):
        operator[new, old] = 1
        if not swap_tops:
            operator[3 + new, 3 + old] = 1
            operator[6 + new, 6 + old] = 1
        else:
            operator[6 + new, 3 + old] = 1
            operator[3 + new, 6 + old] = 1
    return operator


def induced_h1(middle_permutation, swap_tops):
    action = edge_automorphism(middle_permutation, swap_tops)
    return np.column_stack([
        cycle_coordinates(action @ CYCLES[:, column])
        for column in range(4)
    ]) % MOD


def affine_span_rank(characters):
    base = np.asarray(characters[0], dtype=int)
    differences = np.asarray([
        (np.asarray(char, dtype=int) - base) % MOD
        for char in characters[1:]
    ])
    return mod_rank(differences)


def covariance_witness(characters, linear):
    transformed = [tuple((linear @ np.asarray(char)) % MOD)
                   for char in characters]
    original = [tuple(char) for char in characters]
    for shift in itertools.product(range(MOD), repeat=4):
        shifted = [tuple((np.asarray(char) + np.asarray(shift)) % MOD)
                   for char in original]
        if sorted(transformed) == sorted(shifted):
            permutation = []
            unused = list(range(len(original)))
            for char in transformed:
                target = tuple((np.asarray(char) - np.asarray(shift)) % MOD)
                index = next(i for i in unused if original[i] == target)
                permutation.append(index)
                unused.remove(index)
            return shift, tuple(permutation)
    return None, None


def permutation_operator(permutation):
    dimension = len(permutation)
    operator = np.zeros((dimension, dimension), dtype=complex)
    for old, new in enumerate(permutation):
        operator[new, old] = 1.0
    return operator


def equivariant_intertwiner_basis(pairs):
    """Basis of Hom_S3(C^3, C^{ordered unequal pairs})."""
    generators = ((1, 2, 0), (1, 0, 2))
    columns = []
    units = []
    for row in range(6):
        for col in range(3):
            unit = np.zeros((6, 3), dtype=complex)
            unit[row, col] = 1.0
            units.append(unit)
            constraints = []
            for permutation in generators:
                output_permutation = tuple(
                    pairs.index((permutation[first], permutation[second]))
                    for first, second in pairs
                )
                p6 = permutation_operator(output_permutation)
                p3 = permutation_operator(permutation)
                constraints.append((p6 @ unit - unit @ p3).reshape(-1))
            columns.append(np.concatenate(constraints))
    operator = np.column_stack(columns)
    _u, singular, vh = np.linalg.svd(operator)
    null_vectors = vh.conj().T[:, np.sum(singular > 1e-10):]
    return tuple(
        sum((coefficient * unit for coefficient, unit in zip(vector, units)),
            np.zeros((6, 3), dtype=complex))
        for vector in null_vectors.T
    )


def commutant_dimension(generators, dimension):
    columns = []
    for row in range(dimension):
        for col in range(dimension):
            unit = np.zeros((dimension, dimension), dtype=complex)
            unit[row, col] = 1.0
            columns.append(np.concatenate([
                (unit @ generator - generator @ unit).reshape(-1)
                for generator in generators
            ]))
    rank = int(np.linalg.matrix_rank(np.column_stack(columns), tol=1e-10))
    return dimension * dimension - rank


def affine_matrix(linear, translation):
    result = np.eye(5, dtype=int)
    result[:4, :4] = np.asarray(linear, dtype=int) % MOD
    result[:4, 4] = np.asarray(translation, dtype=int) % MOD
    return result % MOD


def matrix_power_mod(matrix, power):
    result = np.eye(matrix.shape[0], dtype=int)
    base = matrix.copy() % MOD
    while power:
        if power & 1:
            result = result @ base % MOD
        base = base @ base % MOD
        power //= 2
    return result


def point_orbits(affine_generators):
    points = tuple(itertools.product(range(MOD), repeat=4))
    unseen = set(points)
    orbits = []
    while unseen:
        seed = next(iter(unseen))
        orbit = {seed}
        frontier = [seed]
        while frontier:
            point = frontier.pop()
            homogeneous = np.asarray(point + (1,), dtype=int)
            for generator in affine_generators:
                image = tuple((generator @ homogeneous % MOD)[:4])
                if image not in orbit:
                    orbit.add(image)
                    frontier.append(image)
        unseen -= orbit
        orbits.append(tuple(sorted(orbit)))
    return tuple(orbits)


def has_spanning_five_point_union(orbits):
    indexed = list(enumerate(orbits))
    for count in range(1, len(indexed) + 1):
        for choice in itertools.combinations(indexed, count):
            if sum(len(orbit) for _index, orbit in choice) != 5:
                continue
            points = tuple(point for _index, orbit in choice for point in orbit)
            if affine_span_rank(points) == 4:
                return True, points
    return False, None


def classify_five_point_obstruction(linear_generators):
    lr, ls, lu = linear_generators
    translations = tuple(itertools.product(range(MOD), repeat=4))
    identity = np.eye(5, dtype=int)
    r_options = [affine_matrix(lr, t) for t in translations
                 if np.array_equal(matrix_power_mod(affine_matrix(lr, t), 3), identity)]
    s_options = [affine_matrix(ls, t) for t in translations
                 if np.array_equal(matrix_power_mod(affine_matrix(ls, t), 2), identity)]
    u_options = [affine_matrix(lu, t) for t in translations
                 if np.array_equal(matrix_power_mod(affine_matrix(lu, t), 2), identity)]
    valid_lifts = 0
    partitions = set()
    for ar in r_options:
        ar_inverse = matrix_power_mod(ar, 2)
        for ass in s_options:
            if not np.array_equal(ass @ ar @ ass % MOD, ar_inverse):
                continue
            for au in u_options:
                if not np.array_equal(au @ ar % MOD, ar @ au % MOD):
                    continue
                if not np.array_equal(au @ ass % MOD, ass @ au % MOD):
                    continue
                valid_lifts += 1
                orbits = point_orbits((ar, ass, au))
                key = tuple(sorted(tuple(orbit) for orbit in orbits))
                if key in partitions:
                    continue
                partitions.add(key)
                found, points = has_spanning_five_point_union(orbits)
                if found:
                    return valid_lifts, len(partitions), points
    return valid_lifts, len(partitions), None


def phase_frame(characters):
    dimension = len(characters)
    labels = tuple(itertools.product(range(MOD), repeat=4))
    fiducial = np.ones(dimension, dtype=complex) / np.sqrt(dimension)
    projectors = []
    for h in labels:
        diagonal = np.diag([
            OMEGA ** (int(np.asarray(char) @ np.asarray(h)) % MOD)
            for char in characters
        ])
        state = diagonal @ fiducial
        projectors.append(np.outer(state, state.conj()))
    effects = tuple(dimension / 81.0 * projector for projector in projectors)
    return labels, tuple(projectors), effects


def unsharp_family(lam, endpoint, dimension):
    identity = np.eye(dimension, dtype=complex)
    return tuple((1.0 - lam) * identity / 81.0 + lam * effect
                 for effect in endpoint)


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    return ((vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T)


def set_distance(first, second):
    return max(min(max_abs(item - target) for target in second) for item in first)


def main():
    print("=== legal second-top geometry ===")
    before_incidence = INCIDENCE_AFTER[:-1, :6]
    before_h1 = before_incidence.shape[1] - mod_rank(before_incidence)
    after_h1 = INCIDENCE_AFTER.shape[1] - mod_rank(INCIDENCE_AFTER)
    kernel_residual = max_abs((INCIDENCE_AFTER @ CYCLES) % MOD)
    new_top_is_maximal = True  # its past is {bottom,middles}; no old event is above it.
    print("new top is legal maximal event       : %s" % new_top_is_maximal)
    print("H1 dimension before / after          : %d / %d" %
          (before_h1, after_h1))
    print("cycle-basis residual                 : %.3e" % kernel_residual)
    if not new_top_is_maximal or (before_h1, after_h1) != (2, 4):
        raise AssertionError("second-top move is not the intended legal rank jump")
    if kernel_residual > TOL:
        raise AssertionError("displayed K3,3 cycles are inconsistent")

    print("\n=== causal automorphisms on H1 ===")
    automorphisms = tuple(
        (permutation, swap)
        for permutation in itertools.permutations(range(3))
        for swap in (False, True)
    )
    homology = tuple(induced_h1(*item) for item in automorphisms)
    character_linear = tuple(mod_inverse(matrix) for matrix in homology)
    unique = len({tuple(matrix.reshape(-1)) for matrix in homology})
    print("S3 x S2 automorphisms / matrices     : %d / %d" %
          (len(automorphisms), unique))
    if unique != 12:
        raise AssertionError("causal automorphisms do not act faithfully on H1")

    print("\n=== static character-memory classification ===")
    product9 = tuple(tuple(first + second)
                     for first in TRIANGLE for second in TRIANGLE)
    offdiag6 = tuple(tuple(TRIANGLE[i] + TRIANGLE[j])
                     for i in range(3) for j in range(3) if i != j)
    covariance6 = []
    intertwiners6 = []
    covariance_residual = 0.0
    for linear in character_linear:
        shift, permutation = covariance_witness(offdiag6, linear)
        if shift is None:
            raise AssertionError("six-state candidate is not covariant")
        covariance6.append(shift)
        intertwiners6.append(permutation_operator(permutation))
    phase_generators = []
    for coordinate in range(4):
        h = np.zeros(4, dtype=int)
        h[coordinate] = 1
        phase_generators.append(np.diag([
            OMEGA ** (int(np.asarray(char) @ h) % MOD)
            for char in offdiag6
        ]))
    commutant6 = commutant_dimension(phase_generators + intertwiners6, 6)
    rank6 = affine_span_rank(offdiag6)

    # Exhaust all affine lifts of generators r=(012), s=(01), and top swap.
    generator_items = (((1, 2, 0), False), ((1, 0, 2), False),
                       ((0, 1, 2), True))
    linear_generators = tuple(
        mod_inverse(induced_h1(*item)) for item in generator_items
    )
    valid_lifts, orbit_partitions, five_point_example = \
        classify_five_point_obstruction(linear_generators)
    print("off-diagonal M6 affine rank / commutant: %d / %d" %
          (rank6, commutant6))
    print("valid affine lifts / orbit partitions: %d / %d" %
          (valid_lifts, orbit_partitions))
    print("faithful covariant five-point set     : %s" %
          (five_point_example is not None))
    if rank6 != 4 or commutant6 != 1 or five_point_example is not None:
        raise AssertionError("M6 is not the minimal static character memory")

    print("\n=== M6 inheritance test ===")
    labels6, _states6, endpoint6 = phase_frame(offdiag6)
    local_labels, local_endpoint = theta4["local_canonical_endpoint"]()
    # Hom_S3(M3,M6) has dimension three: one trivial channel and two copies of
    # the standard channel.  Parameterize every equivariant isometry, rather
    # than imposing top-swap evenness on a single growth history.
    pairs6 = tuple((i, j) for i in range(3) for j in range(3) if i != j)
    j0 = np.zeros((6, 3), dtype=complex)
    for missing in range(3):
        other = [i for i in range(3) if i != missing]
        j0[pairs6.index((other[0], other[1])), missing] = 1.0 / np.sqrt(2.0)
        j0[pairs6.index((other[1], other[0])), missing] = 1.0 / np.sqrt(2.0)
    uniform = np.ones(3, dtype=complex) / np.sqrt(3.0)
    p_trivial = np.outer(uniform, uniform.conj())
    p_standard = np.eye(3) - p_trivial
    t0 = j0 @ p_trivial
    t1 = j0 @ p_standard
    intertwiner_basis = equivariant_intertwiner_basis(pairs6)
    complement = []
    for item in intertwiner_basis:
        residual = item.copy()
        for known in (t0, t1):
            residual -= np.vdot(known, residual) / np.vdot(known, known) * known
        if np.linalg.norm(residual) > 1e-8:
            complement.append(residual)
    t2 = complement[0]
    t2 *= np.sqrt(2.0 / np.vdot(t2, t2).real)
    intertwiner_residual = max(
        max_abs(t2.conj().T @ t2 - p_standard),
        max_abs(t1.conj().T @ t2),
    )
    if len(intertwiner_basis) != 3 or intertwiner_residual > TOL:
        raise AssertionError("S3-equivariant embedding family is malformed")

    marginals6 = tuple(
        sum(endpoint6[labels6.index((a, b, c, d))]
            for c, d in itertools.product(range(MOD), repeat=2))
        for a, b in local_labels
    )

    def embedding6(parameters):
        theta, phase1, phase2 = parameters
        return (t0 + np.exp(1j * phase1) * np.cos(theta) * t1
                + np.exp(1j * phase2) * np.sin(theta) * t2)

    def differences6(parameters):
        embedding = embedding6(parameters)
        return tuple(
            embedding.conj().T @ marginal @ embedding - target
            for marginal, target in zip(marginals6, local_endpoint)
        )

    def vector_residual6(parameters):
        flat = np.concatenate([item.reshape(-1) for item in differences6(parameters)])
        return np.concatenate((flat.real, flat.imag))

    def maximum_residual6(parameters):
        return max(max_abs(item) for item in differences6(parameters))

    bounds6 = ((0.0, np.pi / 2.0), (0.0, 2.0 * np.pi),
               (0.0, 2.0 * np.pi))
    global_fit6 = differential_evolution(
        maximum_residual6, bounds6, seed=1729, tol=1e-9,
        popsize=10, maxiter=400, polish=True, workers=1,
    )
    least_fit6 = least_squares(
        vector_residual6, global_fit6.x, xtol=1e-14, ftol=1e-14,
        gtol=1e-14, max_nfev=20000,
    )
    best_m6_residual = maximum_residual6(global_fit6.x)
    least_m6_norm = np.linalg.norm(least_fit6.fun)
    isometry6 = max_abs(
        embedding6(global_fit6.x).conj().T @ embedding6(global_fit6.x)
        - np.eye(3)
    )
    print("equivariant intertwiner dimension     : %d" % len(intertwiner_basis))
    print("global M3->M6 max marginal residual  : %.12f" % best_m6_residual)
    print("least-squares residual norm          : %.12f" % least_m6_norm)
    print("best embedding isometry residual     : %.3e" % isometry6)

    print("\n=== full two-qutrit M9 growth control ===")
    labels9, _states9, endpoint9 = phase_frame(product9)
    # Old top memory is the first qutrit; the newborn top factor starts in the
    # uniform branch state.  Swapping tops gives the conjugate growth labeling.
    newborn = np.ones(3, dtype=complex) / np.sqrt(3.0)
    embedding9 = np.kron(np.eye(3), newborn.reshape(3, 1))
    swap9 = np.zeros((9, 9), dtype=complex)
    for i, j in itertools.product(range(3), repeat=2):
        swap9[3 * j + i, 3 * i + j] = 1.0
    conjugate_embedding = swap9 @ embedding9
    top_swap_residual = max_abs(swap9 @ embedding9 - conjugate_embedding)
    print(" lambda  V isometry  old-theta marginal")
    rows9 = []
    for lam in (0.0, 0.25, 0.5, 0.75, 1.0):
        effects9 = unsharp_family(lam, endpoint9, 9)
        local_effects = theta4["local_family"](lam, local_endpoint)
        kraus_rectangular = tuple(positive_sqrt(effect) @ embedding9
                                  for effect in effects9)
        isometry = max_abs(
            sum(k.conj().T @ k for k in kraus_rectangular) - np.eye(3)
        )
        marginal_residual = 0.0
        for a, b in local_labels:
            marginal = sum(
                k.conj().T @ k
                for (h0, h1, _h2, _h3), k in zip(labels9, kraus_rectangular)
                if (h0, h1) == (a, b)
            )
            marginal_residual = max(
                marginal_residual,
                max_abs(marginal - local_effects[local_labels.index((a, b))]),
            )
        rows9.append({
            "lambda": lam,
            "isometry_residual": isometry,
            "old_theta_marginal_residual": marginal_residual,
        })
        print("  %.2f     %.3e       %.3e" %
              (lam, isometry, marginal_residual))
        if max(isometry, marginal_residual) > TOL:
            raise AssertionError("M9 rectangular growth does not inherit M3")
    if top_swap_residual > TOL:
        raise AssertionError("old/new top histories are not related by swap")
    if best_m6_residual < 1e-4 or least_m6_norm < 1e-4:
        raise AssertionError("minimal M6 unexpectedly inherits the old POVM")

    result = {
        "experiment": "legal second-top growth to K3,3",
        "geometry": {
            "legal_maximal_event": new_top_is_maximal,
            "h1_before": before_h1,
            "h1_after": after_h1,
            "automorphism_group": "S3 x S2",
            "automorphism_matrices": unique,
        },
        "static_memory": {
            "minimal_character_dimension": 6,
            "offdiagonal_character_set": offdiag6,
            "affine_rank": rank6,
            "commutant_dimension": commutant6,
            "valid_affine_lifts_checked": valid_lifts,
            "distinct_orbit_partitions_checked": orbit_partitions,
            "five_state_solution_exists": five_point_example is not None,
        },
        "inheritance": {
            "m6_equivariant_family_real_parameters": 3,
            "m6_global_max_marginal_residual": best_m6_residual,
            "m6_global_parameters": global_fit6.x.tolist(),
            "m6_least_squares_residual_norm": least_m6_norm,
            "m6_least_squares_parameters": least_fit6.x.tolist(),
            "m6_embedding_isometry_residual": isometry6,
            "m9_rows": rows9,
            "top_swap_residual": top_swap_residual,
            "smallest_passing_candidate_dimension": 9,
        },
        "verdict": (
            "Adding the second top is a legal maximal event and raises H1 from "
            "Z3^2 to Z3^4.  Static covariance alone permits a minimal full M6 "
            "off-diagonal sector and excludes M5 within the character-permutation "
            "class.  A global numerical search over the full three-parameter "
            "S3-equivariant M3-to-M6 isometry family fails to recover the old "
            "theta POVM.  The full two-qutrit M9 carrier admits "
            "a rectangular isometry whose marginals reproduce the old M3 family "
            "for every lambda, with the two top labelings related by swap.  Thus "
            "growth inheritance rejects M6 and accepts M9 among the tested "
            "carriers; M7/M8 and non-character carriers remain open, and lambda "
            "remains unfixed."
        ),
    }
    output = HERE / "second_top_growth.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("\nVERDICT")
    print("The legal second-top event raises cycle rank 2->4.  Static symmetry would")
    print("compress the memory to M6, but its full equivariant isometry family cannot")
    print("inherit the physical theta POVM.  The full two-qutrit M9 does: its growth")
    print("map is isometric and has the old M3 family as an exact marginal for every")
    print("lambda.  Growth rejects M6 and accepts M9; M7/M8 remain unclassified.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
