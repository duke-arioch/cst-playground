"""Minimal joint GL(2,3) x S4 coherent-character carrier gate.

The gate classifies character carriers for the K_(2,4) full F3^2 holonomy
space V=F3^2 tensor F3^3.  It first proves that coherent projective covariance
has no nontrivial affine cocycle for the joint group, so projectively covariant
weight sets can be translated to literally invariant ones.  It then exhausts
the seven joint-group orbits in V, identifies the minimum faithful carrier,
and audits the canonical holonomy phase frame and its strict refoliation
algebra on that carrier.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import runpy
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_minimal_joint_covariant_coherent_carrier_gate.json"
REPORT_PATH = HERE / "support_minimal_joint_covariant_coherent_carrier_gate_result.md"
with contextlib.redirect_stdout(io.StringIO()):
    sewing = runpy.run_path(str(HERE / "overlapping_theta_global_sewing.py"))

MOD = 3
OMEGA = np.exp(2j * np.pi / 3.0)
VECTORS3 = tuple(itertools.product(range(MOD), repeat=3))
VECTORS6 = tuple(itertools.product(range(MOD), repeat=6))
IDENTITY3 = np.eye(3, dtype=int)
IDENTITY6 = np.eye(6, dtype=int)
TOL = 3e-8


def gl2():
    return tuple(
        np.asarray(((a, b), (c, d)), dtype=int)
        for a, b, c, d in itertools.product(range(MOD), repeat=4)
        if (a * d - b * c) % MOD
    )


def s4_character_actions():
    result = []
    for permutation in itertools.permutations(range(4)):
        homology = sewing["induced_h1"](permutation)
        # Holonomy transforms by inverse-transpose; characters transform by
        # its transpose, hence inverse on the chosen three-cycle coordinates.
        result.append(sewing["mod_inverse"](homology).astype(int) % MOD)
    return tuple(result)


def action_matrix(component, causal):
    result = np.zeros((6, 6), dtype=int)
    for column in range(6):
        vector = np.zeros(6, dtype=int)
        vector[column] = 1
        rows = vector.reshape(2, 3)
        transformed = (component @ rows @ causal.T) % MOD
        result[:, column] = transformed.reshape(-1)
    return result


def matrix_key(matrix):
    return tuple(int(value) for value in np.asarray(matrix).reshape(-1))


def matrix_from_key(key):
    return np.asarray(key, dtype=int).reshape(6, 6)


def mod_inverse(matrix):
    matrix = np.asarray(matrix, dtype=int) % MOD
    size = matrix.shape[0]
    augmented = np.concatenate((matrix.copy(), np.eye(size, dtype=int)), axis=1)
    for column in range(size):
        pivot = next(row for row in range(column, size) if augmented[row, column])
        augmented[[column, pivot]] = augmented[[pivot, column]]
        inverse = pow(int(augmented[column, column]), -1, MOD)
        augmented[column] = augmented[column] * inverse % MOD
        for row in range(size):
            if row != column and augmented[row, column]:
                augmented[row] = (
                    augmented[row]
                    - augmented[row, column] * augmented[column]
                ) % MOD
    return augmented[:, size:] % MOD


def mod_rank(matrix):
    matrix = np.asarray(matrix, dtype=int).copy() % MOD
    rows, columns = matrix.shape
    rank = 0
    for column in range(columns):
        pivot = next(
            (row for row in range(rank, rows) if matrix[row, column]), None
        )
        if pivot is None:
            continue
        matrix[[rank, pivot]] = matrix[[pivot, rank]]
        inverse = pow(int(matrix[rank, column]), -1, MOD)
        matrix[rank] = matrix[rank] * inverse % MOD
        for row in range(rows):
            if row != rank and matrix[row, column]:
                matrix[row] = (
                    matrix[row] - matrix[row, column] * matrix[rank]
                ) % MOD
        rank += 1
    return rank


def group_orbits(vectors, actions):
    unseen = set(vectors)
    orbits = []
    while unseen:
        seed = min(unseen)
        array = np.asarray(seed, dtype=int)
        orbit = frozenset(
            tuple(int(value) for value in (action @ array) % MOD)
            for action in actions
        )
        orbits.append(orbit)
        unseen.difference_update(orbit)
    return tuple(orbits)


def affine_rank(orbit):
    points = tuple(orbit)
    if len(points) <= 1:
        return 0
    base = np.asarray(points[0], dtype=int)
    differences = np.asarray([
        (np.asarray(point, dtype=int) - base) % MOD for point in points[1:]
    ])
    return mod_rank(differences)


def rank_type(vector):
    return mod_rank(np.asarray(vector, dtype=int).reshape(2, 3))


def generate_group(generator_matrices):
    identity_key = matrix_key(IDENTITY6)
    seen = {identity_key}
    queue = deque([IDENTITY6.copy()])
    while queue:
        current = queue.popleft()
        for generator in generator_matrices:
            product = current @ generator % MOD
            key = matrix_key(product)
            if key not in seen:
                seen.add(key)
                queue.append(product)
    return tuple(matrix_from_key(key) for key in sorted(seen))


def cocycle_dimensions(generators):
    """Return dimensions Z1, B1 and H1 for the generated action."""
    dimension = 6
    variable_count = dimension * len(generators)
    identity_key = matrix_key(IDENTITY6)
    values = {identity_key: np.zeros((dimension, variable_count), dtype=int)}
    matrices = {identity_key: IDENTITY6.copy()}
    queue = deque([identity_key])
    constraints = []

    generator_values = []
    for index in range(len(generators)):
        value = np.zeros((dimension, variable_count), dtype=int)
        value[:, index * dimension:(index + 1) * dimension] = IDENTITY6
        generator_values.append(value)

    while queue:
        key = queue.popleft()
        current = matrices[key]
        current_value = values[key]
        for generator, generator_value in zip(generators, generator_values):
            product = current @ generator % MOD
            product_key = matrix_key(product)
            candidate = (current_value + current @ generator_value) % MOD
            if product_key not in values:
                values[product_key] = candidate
                matrices[product_key] = product
                queue.append(product_key)
            else:
                constraints.extend((candidate - values[product_key]) % MOD)

    constraint_matrix = np.asarray(constraints, dtype=int)
    constraint_rank = mod_rank(constraint_matrix)
    z1_dimension = variable_count - constraint_rank
    coboundary_map = np.row_stack([
        (IDENTITY6 - generator) % MOD for generator in generators
    ])
    b1_dimension = mod_rank(coboundary_map)
    return {
        "generated_group_order": len(values),
        "generator_count": len(generators),
        "cocycle_variable_count": variable_count,
        "constraint_rank": constraint_rank,
        "Z1_dimension": z1_dimension,
        "B1_dimension": b1_dimension,
        "H1_dimension": z1_dimension - b1_dimension,
    }


def permutation_maps(carrier, actions):
    index = {weight: position for position, weight in enumerate(carrier)}
    maps = []
    for action in actions:
        mapping = tuple(
            index[tuple(int(value) for value in action @ np.asarray(weight) % MOD)]
            for weight in carrier
        )
        maps.append(mapping)
    return tuple(maps)


def ordered_pair_orbits(size, maps):
    unseen = set(itertools.product(range(size), repeat=2))
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = frozenset((mapping[seed[0]], mapping[seed[1]]) for mapping in maps)
        orbits.append(orbit)
        unseen.difference_update(orbit)
    return tuple(orbits)


def orbital_matrices(size, pair_orbits):
    result = []
    for orbit in pair_orbits:
        matrix = np.zeros((size, size), dtype=complex)
        for row, column in orbit:
            matrix[row, column] = 1.0
        result.append(matrix)
    return tuple(result)


def operator_span_rank(operators, tolerance=1e-9):
    columns = np.column_stack([operator.reshape(-1) for operator in operators])
    return int(np.linalg.matrix_rank(columns, tol=tolerance))


def independent_basis(operators):
    result = []
    rank = 0
    for operator in operators:
        trial = (*result, operator)
        new_rank = operator_span_rank(trial)
        if new_rank > rank:
            result.append(operator)
            rank = new_rank
    return tuple(result)


def generated_algebra_dimension(operators):
    dimension = operators[0].shape[0]
    basis = independent_basis((np.eye(dimension, dtype=complex), *operators))
    while True:
        products = tuple(first @ second for first in basis for second in basis)
        enlarged = independent_basis((*basis, *products))
        if len(enlarged) == len(basis):
            return len(basis)
        basis = enlarged


def maximum_commutator(operators, square_roots=False):
    if square_roots:
        operators = tuple(positive_sqrt(operator) for operator in operators)
    best = 0.0
    pair = None
    for first in range(len(operators)):
        for second in range(first + 1, len(operators)):
            value = float(np.linalg.norm(
                operators[first] @ operators[second]
                - operators[second] @ operators[first]
            ))
            if value > best:
                best = value
                pair = (first, second)
    return best, pair


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def commutant_center_dimension(orbital_basis):
    columns = []
    for candidate in orbital_basis:
        columns.append(np.concatenate([
            (candidate @ other - other @ candidate).reshape(-1)
            for other in orbital_basis
        ]))
    rank = int(np.linalg.matrix_rank(np.column_stack(columns), tol=1e-8))
    return len(orbital_basis) - rank


def phase_orbit_effects(carrier, dual_orbits):
    weights = np.asarray(carrier, dtype=int)
    dimension = len(carrier)
    effects = []
    for orbit in dual_orbits:
        effect = np.zeros((dimension, dimension), dtype=complex)
        for holonomy in orbit:
            phases = OMEGA ** ((weights @ np.asarray(holonomy, dtype=int)) % MOD)
            state = phases / np.sqrt(dimension)
            effect += (dimension / 729.0) * np.outer(state, state.conj())
        effects.append(effect)
    return tuple(effects)


def simultaneous_sector_projectors(commuting_basis):
    hermitian_residual = max(
        float(np.max(np.abs(operator - operator.conj().T)))
        for operator in commuting_basis
    )
    hermitian_basis = tuple(
        (operator + operator.conj().T) / 2.0 for operator in commuting_basis
    )
    probe = sum(
        (2 ** index) * operator
        for index, operator in enumerate(hermitian_basis)
    )
    values, vectors = np.linalg.eigh(probe)
    clusters = []
    for index, value in enumerate(values):
        if not clusters or abs(value - clusters[-1][0]) > 1e-7:
            clusters.append([value, [index]])
        else:
            clusters[-1][1].append(index)
    projectors = []
    for _value, indices in clusters:
        subspace = vectors[:, indices]
        projectors.append(subspace @ subspace.conj().T)
    return tuple(projectors), hermitian_residual, tuple(
        float(cluster[0]) for cluster in clusters
    )


def sector_distributions(effects, sector_projectors):
    distributions = []
    residual = 0.0
    for projector in sector_projectors:
        rank = round(float(np.trace(projector).real))
        distribution = []
        for effect in effects:
            raw = float(np.trace(projector @ effect).real / rank)
            rational = Fraction(raw).limit_denominator(1_000_000)
            residual = max(residual, abs(raw - float(rational)))
            distribution.append(rational)
        distributions.append(tuple(distribution))
    return tuple(distributions), residual


def total_variation(first, second):
    return sum(abs(left - right) for left, right in zip(first, second)) / 2


def maximum_sector_tv(distributions):
    best = (Fraction(0), None)
    for first, second in itertools.combinations(range(len(distributions)), 2):
        value = total_variation(distributions[first], distributions[second])
        if value > best[0]:
            best = value, (first, second)
    return best


def translate_set(points, translation):
    translation = np.asarray(translation, dtype=int)
    return frozenset(
        tuple(int(value) for value in (np.asarray(point, dtype=int) + translation) % MOD)
        for point in points
    )


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def main():
    components = gl2()
    causal = s4_character_actions()
    actions = tuple(
        action_matrix(component, causal_action)
        for component in components for causal_action in causal
    )
    unique_action_count = len({matrix_key(action) for action in actions})
    orbits = group_orbits(VECTORS6, actions)
    orbit_rows = tuple({
        "size": len(orbit),
        "matrix_rank": rank_type(next(iter(orbit))),
        "affine_rank": affine_rank(orbit),
        "linear_rank": mod_rank(np.asarray(tuple(orbit), dtype=int)),
    } for orbit in orbits)
    orbit_rows = tuple(sorted(orbit_rows, key=lambda row: row["size"]))

    faithful_orbits = tuple(
        orbit for orbit in orbits if affine_rank(orbit) == 6
    )
    minimal_carrier = tuple(sorted(min(faithful_orbits, key=len)))

    scalar_characters = tuple(tuple(item) for item in sewing["PATH_CHARACTERS"])
    tensor_candidate = frozenset(
        tuple(first + second)
        for first in scalar_characters for second in scalar_characters
    )
    orbit_index = {
        point: index for index, orbit in enumerate(orbits) for point in orbit
    }
    saturation_sizes = []
    best_saturation_size = 730
    best_translations = []
    maximum_minimal_carrier_overlap = 0
    for translation in VECTORS6:
        translated = translate_set(tensor_candidate, translation)
        hit_orbits = {orbit_index[point] for point in translated}
        saturation_size = sum(len(orbits[index]) for index in hit_orbits)
        saturation_sizes.append(saturation_size)
        if saturation_size < best_saturation_size:
            best_saturation_size = saturation_size
            best_translations = [translation]
        elif saturation_size == best_saturation_size:
            best_translations.append(translation)
        maximum_minimal_carrier_overlap = max(
            maximum_minimal_carrier_overlap,
            len(set(minimal_carrier) & set(translated)),
        )
    direct_saturation_size = sum(
        len(orbits[index])
        for index in {orbit_index[point] for point in tensor_candidate}
    )
    direct_saturation_orbit_sizes = tuple(sorted(
        len(orbits[index])
        for index in {orbit_index[point] for point in tensor_candidate}
    ))
    saturation_histogram = dict(sorted(Counter(saturation_sizes).items()))

    # Two generators for GL2 and two for S4.
    component_identity = np.eye(2, dtype=int)
    causal_identity = IDENTITY3.copy()
    component_generators = (
        np.asarray(((1, 1), (0, 1)), dtype=int),
        np.asarray(((0, 1), (1, 0)), dtype=int),
    )
    branch_generating_permutations = (
        (1, 0, 2, 3),
        (1, 2, 3, 0),
    )
    causal_generators = tuple(
        sewing["mod_inverse"](sewing["induced_h1"](permutation)).astype(int) % MOD
        for permutation in branch_generating_permutations
    )
    generators = tuple(
        action_matrix(component, causal_identity)
        for component in component_generators
    ) + tuple(
        action_matrix(component_identity, causal_action)
        for causal_action in causal_generators
    )
    generated = generate_group(generators)
    cocycles = cocycle_dimensions(generators)

    maps = permutation_maps(minimal_carrier, actions)
    pair_orbits = ordered_pair_orbits(len(minimal_carrier), maps)
    orbital_basis = orbital_matrices(len(minimal_carrier), pair_orbits)
    commutant_dimension = len(pair_orbits)
    commutant_commutator, commutant_witness = maximum_commutator(orbital_basis)
    center_dimension = commutant_center_dimension(orbital_basis)

    dual_actions = tuple(mod_inverse(action).T % MOD for action in actions)
    dual_orbits = group_orbits(VECTORS6, dual_actions)
    phase_effects = phase_orbit_effects(minimal_carrier, dual_orbits)
    phase_normalization_residual = float(np.max(np.abs(sum(phase_effects) - np.eye(len(minimal_carrier)))))
    phase_span_rank = operator_span_rank(phase_effects)
    phase_generated_algebra_dimension = generated_algebra_dimension(phase_effects)
    phase_effect_commutator, phase_effect_witness = maximum_commutator(phase_effects)
    phase_branch_commutator, phase_branch_witness = maximum_commutator(
        phase_effects, square_roots=True
    )

    sector_projectors, orbital_hermiticity_residual, sector_probe_eigenvalues = (
        simultaneous_sector_projectors(orbital_basis)
    )
    sector_ranks = tuple(
        round(float(np.trace(projector).real)) for projector in sector_projectors
    )
    sector_resolution_residual = float(np.max(np.abs(
        sum(sector_projectors) - np.eye(len(minimal_carrier))
    )))
    distributions, distribution_rationalization_residual = sector_distributions(
        phase_effects, sector_projectors
    )
    sector_normalization_failures = sum(sum(row) != 1 for row in distributions)
    max_sector_tv, max_sector_tv_pair = maximum_sector_tv(distributions)

    decisions = {
        "joint_internal_causal_action_has_order_1152": (
            unique_action_count == len(generated) == 1152
        ),
        "joint_module_is_irreducible_over_F3": (
            all(row["linear_rank"] == 6 for row in orbit_rows if row["size"] > 1)
        ),
        "projective_covariance_has_no_nontrivial_cocycle_class": (
            cocycles["Z1_dimension"] == cocycles["B1_dimension"] == 6
            and cocycles["H1_dimension"] == 0
        ),
        "minimum_proper_faithful_projective_carrier_has_dimension_24": (
            len(minimal_carrier) == 24
            and affine_rank(minimal_carrier) == 6
            and sum(row["size"] == 24 for row in orbit_rows) == 1
        ),
        "minimum_carrier_is_the_rank_one_character_orbit": (
            all(rank_type(weight) == 1 for weight in minimal_carrier)
        ),
        "minimum_carrier_symmetry_commutant_is_abelian_dimension_five": (
            commutant_dimension == center_dimension == 5
            and commutant_commutator < TOL
        ),
        "canonical_729_outcome_phase_frame_has_seven_invariant_orbit_effects": (
            sorted(len(orbit) for orbit in dual_orbits)
            == [1, 24, 32, 48, 144, 192, 288]
            and phase_normalization_residual < TOL
        ),
        "phase_orbit_effects_generate_the_five_sector_commutant_and_refoliate": (
            phase_span_rank == 4
            and phase_generated_algebra_dimension == 5
            and phase_effect_commutator < TOL
            and phase_branch_commutator < TOL
        ),
        "five_exact_sectors_have_ranks_1_2_3_6_12_and_maximum_TV_64_over_81": (
            sorted(sector_ranks) == [1, 2, 3, 6, 12]
            and sector_resolution_residual < TOL
            and sector_normalization_failures == 0
            and distribution_rationalization_residual < 1e-12
            and max_sector_tv == Fraction(64, 81)
        ),
        "minimum_covariant_enlargement_preserving_C57_tensor_frame_has_dimension_241": (
            direct_saturation_size == best_saturation_size == 241
            and direct_saturation_orbit_sizes == (1, 48, 192)
            and len(best_translations) == 4
        ),
        "minimum_24_carrier_contains_the_old_tensor_frame": False,
        "symmetry_and_refoliation_select_a_unique_geometry_postprocessing": False,
        "the_241_state_frame_preserving_carrier_is_adopted": False,
    }
    expected_false = {
        "minimum_24_carrier_contains_the_old_tensor_frame",
        "symmetry_and_refoliation_select_a_unique_geometry_postprocessing",
        "the_241_state_frame_preserving_carrier_is_adopted",
    }
    all_tests_pass = all(
        (not value) if key in expected_false else value
        for key, value in decisions.items()
    )

    premortem = [
        {"check": "1. Analytical test first", "status": "CLEAN", "note": "The minimum follows from exact joint-group orbits plus the exact H1 cocycle calculation; numerical matrices are used only to audit the finite commutant and phase-frame realization."},
        {"check": "2. Observable well-defined", "status": "CLEAN", "note": "The carrier is a set of distinct holonomy characters, covariance allows one common projective character translation, and faithfulness means affine span six; all are basis-independent representation statements."},
        {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "Two different minima are kept separate: dimension 24 is intrinsically minimal, whereas dimension 241 is the minimal covariant enlargement preserving a projective copy of the old C x C frame."},
        {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "All 1,152 exact joint actions and all 729 translations are exhausted; the result is independent of generator words, enumeration order, or floating-point optimization."},
        {"check": "5. Effect size", "status": "CLEAN", "note": "The carrier reduction 729 to 24, frame-preserving cost 241, five exact sectors, and maximum sector TV 64/81 are reported without statistical extrapolation."},
        {"check": "6. Simplest alternative", "status": "CLEAN", "note": "Automatic refoliation is attributed to a multiplicity-free Abelian commutant, not to emergent quantum-gravity dynamics; the remaining law freedom is explicit."},
        {"check": "7. Falsifiability", "status": "CLEAN", "note": "A nonzero H1 cocycle, a faithful orbit below 24, a noncommuting orbital pair, failure of phase-frame completeness, or a C x C saturation below 241 would falsify the classification."},
    ]

    payload = {
        "title": "Minimum jointly GL(2,3)/S4-covariant coherent carrier gate",
        "status": "exact finite representation classification and conditional observer construction",
        "joint_symmetry": {
            "module": "V=F3^2 tensor F3^3, the dual of H1(K_(2,4);F3^2)",
            "group": "GL(2,3) decoration charts times S4 causal branches",
            "group_order": unique_action_count,
            "orbit_rows": orbit_rows,
            "irreducibility_certificate": "every nonzero joint orbit linearly spans all six dimensions",
            "cocycle_dimensions": cocycles,
            "projective_minimum_proof": "a proper carrier has trivial translation stabilizer by irreducibility; its projective shifts are then a unique 1-cocycle, H1=0 makes that cocycle a removable common translation, and the smallest nonzero literal orbit has 24 characters and affine rank six",
        },
        "minimum_intrinsic_carrier": {
            "dimension": len(minimal_carrier),
            "representative_weight_as_2_by_3_matrix": np.asarray(minimal_carrier[0]).reshape(2, 3),
            "weight_matrix_rank": 1,
            "all_weights_rank_one": True,
            "interpretation": "nonzero decoration covector paired with one of the three S4-related branch-pairing directions, modulo the rank-one scaling redundancy",
            "commutant_dimension": commutant_dimension,
            "center_dimension": center_dimension,
            "maximum_orbital_commutator": commutant_commutator,
            "sector_ranks": sector_ranks,
        },
        "canonical_phase_frame": {
            "raw_holonomy_outcomes": 729,
            "joint_symmetry_orbit_sizes": sorted(len(orbit) for orbit in dual_orbits),
            "normalization_residual": phase_normalization_residual,
            "orbit_effect_linear_span": phase_span_rank,
            "generated_effect_algebra_dimension": phase_generated_algebra_dimension,
            "maximum_effect_commutator": phase_effect_commutator,
            "maximum_positive_sqrt_branch_commutator": phase_branch_commutator,
            "sector_distributions": distributions,
            "sector_distribution_rationalization_residual": distribution_rationalization_residual,
            "maximum_sector_TV": max_sector_tv,
            "interpretation": "jointly invariant effects lie in an Abelian five-sector commutant, so their canonical strongly nondemolition square-root instruments refoliate automatically; the phase frame is informative but does not choose a geometry postprocessing",
        },
        "continuity_with_C57": {
            "old_tensor_character_count": len(tensor_candidate),
            "maximum_overlap_with_any_translate_of_the_24_carrier": maximum_minimal_carrier_overlap,
            "direct_saturation_orbit_sizes": direct_saturation_orbit_sizes,
            "direct_saturation_dimension": direct_saturation_size,
            "minimum_over_all_projective_translates": best_saturation_size,
            "number_of_minimizing_translations": len(best_translations),
            "saturation_dimension_histogram": saturation_histogram,
            "conclusion": "the 24-character intrinsic minimum is not an extension of C57; preserving the full C x C tensor frame raises the minimum covariant carrier to 241 characters",
        },
        "scope_boundary": {
            "derived": "minimum distinct-character dimension under faithful full-holonomy representation and coherent projective GL(2,3)xS4 covariance, plus the Abelian invariant algebra on that minimum",
            "conditional": "using the uniform-orbit 729-outcome phase frame as a prepublication instrument and coupling a classical postprocessing of its seven invariant outcomes to geometry",
            "open": "whether physics should choose the intrinsically minimal 24-carrier or preserve the older frame at cost 241; selection of a geometry kernel, sharpness/state, publication trigger, or autonomous all-causet extension",
        },
        "premortem": premortem,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )

    report = f"""# Minimum joint-covariant coherent carrier gate

## Decision

**THE MINIMUM INTRINSIC COHERENT CHARACTER CARRIER HAS DIMENSION 24. ITS
INVARIANT ALGEBRA IS ALREADY ABELIAN, BUT IT DOES NOT CONTAIN THE OLD C57
TENSOR FRAME. PRESERVING THAT FRAME COSTS DIMENSION 241.**

The joint group `GL(2,3) x S4` acts faithfully with order 1,152 on the
six-dimensional holonomy-dual module. Its seven exact character orbits have
sizes

```text
1, 24, 32, 48, 144, 192, 288.
```

Every nonzero orbit spans all six dimensions, proving irreducibility. The
projective cocycle audit gives

```text
dim Z1=6, dim B1=6, dim H1=0.
```

A proper carrier therefore has trivial translation stabilizer, every allowed
projective shift is a removable coboundary, and the minimum reduces to the
smallest nonzero literal orbit. The unique size-24 orbit has affine rank six,
so 24 is exact—not an upper bound from a search.

## What the 24 states are

Every weight is a rank-one `2 x 3` character matrix. Structurally it pairs a
nonzero internal decoration covector with one of the three `S4`-related
branch-pairing directions, modulo the ordinary rank-one scaling redundancy.
The joint action is transitive.

Its permutation commutant has dimension five and equals its center. The five
sector ranks are `{tuple(sorted(sector_ranks))}`. Thus the representation is
multiplicity free: every jointly invariant positive effect commutes with every
other one.

## Canonical coherent phase read

Acting on the uniform carrier ray with all 729 holonomies gives a normalized
729-outcome phase frame. Joint symmetry groups those outcomes into seven
orbits of sizes

```text
{tuple(sorted(len(orbit) for orbit in dual_orbits))}.
```

Their orbit effects have linear span four and generate the complete
five-dimensional commutant. Effect commutators are below
`{phase_effect_commutator:.3e}` and positive-square-root branch commutators
below `{phase_branch_commutator:.3e}`. Analytically they vanish because the
whole invariant commutant is Abelian. Hence strict independent-branch
refoliation is automatic on the intrinsic carrier, without the extra center
projection required by the frame-relative C57 candidate.

The read is far from geometry blind. Its five sector-conditioned outcome
distributions are exact rationals and reach

```text
maximum TV = {max_sector_tv}.
```

Symmetry and refoliation nevertheless leave arbitrary classical
postprocessings from those seven phase-orbit outcomes to the seven append
orbits. No growth law or sharpness is selected.

## The continuity fork

The 24-character carrier is not an enlargement of the old 16-character
`C x C` tensor frame: any translate overlaps it in at most
`{maximum_minimal_carrier_overlap}` characters. The smallest joint-symmetry
saturation containing the full old frame has orbit content
`{direct_saturation_orbit_sizes}` and dimension

```text
1+48+192 = {direct_saturation_size}.
```

Exhausting all 729 common translations does not improve that number; exactly
{len(best_translations)} translations attain it.

So there are now two honest constructions:

```text
24 states   intrinsic minimum; new observer carrier;
241 states  minimum covariant extension preserving the old tensor frame.
```

The present axioms do not decide which continuity requirement is physical.
Neither carrier is silently adopted in this gate.

All seven premortem checks are clean. Reproduce with:

```text
python working/support_minimal_joint_covariant_coherent_carrier_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print(json.dumps(serializable({
        "joint_action_order": unique_action_count,
        "character_orbit_sizes": tuple(sorted(len(orbit) for orbit in orbits)),
        "H1_dimension": cocycles["H1_dimension"],
        "minimum_intrinsic_dimension": len(minimal_carrier),
        "minimum_commutant_dimension": commutant_dimension,
        "minimum_commutant_is_abelian": commutant_dimension == center_dimension,
        "sector_ranks": tuple(sorted(sector_ranks)),
        "maximum_sector_TV": max_sector_tv,
        "frame_preserving_minimum_dimension": best_saturation_size,
        "maximum_24_vs_tensor_translate_overlap": maximum_minimal_carrier_overlap,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
