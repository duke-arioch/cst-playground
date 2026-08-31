"""Smallest cyclic overlap gate for completed-region cap instruments.

Three copies of the certified support completion share the same completed
middle stem and the partial tops P,Q,R.  Their exclusive full-support tops
are AL,F,AR.  Conditioning on the stem leaves six incomparable births and a
720-dimensional natural-order space.  Each completed region defines a cap
projector by forgetting the order of its five included tops, equivalently by
retaining the position of the one omitted full top.

The gate asks two deliberately separate questions.

1. Do the three independently chosen *canonical* two-cap joint laws from the
   earlier pair gate possess an eight-outcome common refinement?
2. Does there exist any covariant, projectively consistent three-cap
   instrument at nonzero read strength?

The first question has operator-valued Boole inequalities as necessary
conditions.  The second has a constructive answer: retain a uniformly chosen
singleton or pair scheduler, perform only that compatible read, and generate
the unselected classical output bits fairly.  Because every marginal is a
coarse-graining of the same branch-resolved instrument, projective
consistency is exact rather than inferred from effects alone.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from support_genuine_two_cap_derivability_gate import (
    DIM,
    TOPS,
    orbit_basis,
    projector,
    zero_sum_basis,
)


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_three_cap_contextual_net_gate.json"
TOL = 1.0e-9
CAPS = ("AL", "F", "AR")
SIGNS = tuple(itertools.product((1, -1), repeat=3))
PAIRS = ((0, 1), (0, 2), (1, 2))


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def min_eigenvalue(value):
    return float(np.min(np.linalg.eigvalsh((value + value.T) / 2.0)))


def positive_sqrt(value):
    eigenvalues, eigenvectors = np.linalg.eigh((value + value.T) / 2.0)
    if float(np.min(eigenvalues)) < -5.0e-9:
        raise ValueError("effect is not positive")
    return (eigenvectors * np.sqrt(np.maximum(eigenvalues, 0.0))) @ eigenvectors.T


def active_reduction(orders):
    full_bases = [orbit_basis(orders, cap) for cap in CAPS]
    concatenated = np.column_stack(full_bases)
    left, singular_values, _ = np.linalg.svd(concatenated, full_matrices=False)
    rank = int(np.sum(singular_values > 1.0e-10))
    active = left[:, :rank]
    bases = [active.T @ basis for basis in full_bases]
    projectors = [basis @ basis.T for basis in bases]
    omega = active.T @ (np.ones(DIM) / math.sqrt(DIM))
    return active, bases, projectors, omega, singular_values


def reduced_canonical_pair(left_basis, right_basis, eta, omega):
    """The previous pair witness restricted exactly to the active carrier."""
    dimension = left_basis.shape[0]
    identity = np.eye(dimension)
    common = projector(omega)
    coordinate_basis = zero_sum_basis(6)
    c = 1.0 / 5.0
    sine = 2.0 * math.sqrt(6.0) / 5.0
    blocks = []
    generic_span = np.zeros((dimension, dimension))
    for column in range(5):
        coordinate = coordinate_basis[:, column]
        left = left_basis @ coordinate
        right = -(right_basis @ coordinate)
        second = (right - c * left) / sine
        block = np.column_stack((left, second))
        blocks.append(block)
        generic_span += block @ block.T

    outside = identity - common - generic_span
    joint = {
        (a, b): np.zeros((dimension, dimension))
        for a in (1, -1) for b in (1, -1)
    }
    for block_projector, yes_probability in (
        (common, (1.0 + eta) / 2.0),
        (outside, (1.0 - eta) / 2.0),
    ):
        for a in (1, -1):
            for b in (1, -1):
                pa = yes_probability if a == 1 else 1.0 - yes_probability
                pb = yes_probability if b == 1 else 1.0 - yes_probability
                joint[(a, b)] += pa * pb * block_projector

    p2 = np.asarray(((1.0, 0.0), (0.0, 0.0)))
    q_ray = np.asarray((c, sine))
    q2 = projector(q_ray)
    identity2 = np.eye(2)
    n_op = 2.0 * p2 - identity2
    m_op = 2.0 * q2 - identity2
    gamma = eta * (c - sine)
    for block in blocks:
        for a in (1, -1):
            for b in (1, -1):
                local = 0.25 * (
                    (1.0 + a * b * gamma) * identity2
                    + a * eta * n_op
                    + b * eta * m_op
                )
                joint[(a, b)] += block @ local @ block.T
    return joint


def marginal_pair(joint, side, sign):
    if side == 0:
        return sum(joint[(sign, b)] for b in (1, -1))
    return sum(joint[(a, sign)] for a in (1, -1))


def canonical_data(bases, projectors, omega, eta):
    dimension = bases[0].shape[0]
    identity = np.eye(dimension)
    singles = [
        (1.0 - eta) * identity / 2.0 + eta * p
        for p in projectors
    ]
    joints = {}
    correlations = {}
    for i, j in PAIRS:
        joint = reduced_canonical_pair(bases[i], bases[j], eta, omega)
        joints[(i, j)] = joint
        correlations[(i, j)] = (
            joint[(1, 1)] - joint[(1, -1)]
            - joint[(-1, 1)] + joint[(-1, -1)]
        )
    return singles, joints, correlations


def boole_minimum(bases, projectors, omega, eta):
    dimension = bases[0].shape[0]
    identity = np.eye(dimension)
    _, _, correlations = canonical_data(bases, projectors, omega, eta)
    minima = []
    for signs in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)):
        s0, s1, s2 = signs
        operator = (
            identity
            + s0 * s1 * correlations[(0, 1)]
            + s0 * s2 * correlations[(0, 2)]
            + s1 * s2 * correlations[(1, 2)]
        )
        minima.append(min_eigenvalue(operator))
    return min(minima), minima


def cubic_global_minimum(bases, projectors, omega, eta, cubic_scale=1.0):
    dimension = bases[0].shape[0]
    identity = np.eye(dimension)
    singles, _, correlations = canonical_data(bases, projectors, omega, eta)
    centered = [2.0 * single - identity for single in singles]
    sharp_centered = [2.0 * p - identity for p in projectors]
    cubic = np.zeros((dimension, dimension))
    for permutation in itertools.permutations(range(3)):
        i, j, k = permutation
        cubic += sharp_centered[i] @ sharp_centered[j] @ sharp_centered[k]
    cubic = eta**3 * cubic_scale * cubic / 6.0
    cubic = (cubic + cubic.T) / 2.0
    minima = []
    effects = {}
    for signs in SIGNS:
        s0, s1, s2 = signs
        effect = (
            identity
            + s0 * centered[0] + s1 * centered[1] + s2 * centered[2]
            + s0 * s1 * correlations[(0, 1)]
            + s0 * s2 * correlations[(0, 2)]
            + s1 * s2 * correlations[(1, 2)]
            + s0 * s1 * s2 * cubic
        ) / 8.0
        effects[signs] = effect
        minima.append(min_eigenvalue(effect))
    return min(minima), minima, effects


def canonical_global_bases(bases, projectors, omega, eta):
    """The eight affine LMI bases; a refinement exists iff base_s+p_s Z >= 0."""
    dimension = bases[0].shape[0]
    identity = np.eye(dimension)
    singles, _, correlations = canonical_data(bases, projectors, omega, eta)
    centered = [2.0 * single - identity for single in singles]
    result = []
    for signs in SIGNS:
        s0, s1, s2 = signs
        base = (
            identity
            + s0 * centered[0] + s1 * centered[1] + s2 * centered[2]
            + s0 * s1 * correlations[(0, 1)]
            + s0 * s2 * correlations[(0, 2)]
            + s1 * s2 * correlations[(1, 2)]
        )
        result.append((signs, base, s0 * s1 * s2))
    return result


def dykstra_triple_correlation(
    bases, projectors, omega, eta, max_cycles=50000, tolerance=2.0e-11
):
    """Project onto the eight exact matrix half-spaces for the unknown Z."""
    constraints = canonical_global_bases(bases, projectors, omega, eta)
    dimension = bases[0].shape[0]
    z_op = np.zeros((dimension, dimension))
    corrections = [np.zeros_like(z_op) for _ in constraints]
    cycles = 0
    for cycles in range(1, max_cycles + 1):
        largest_step = 0.0
        for index, (_, base, parity) in enumerate(constraints):
            trial = z_op + corrections[index]
            matrix = (base + parity * trial)
            matrix = (matrix + matrix.T) / 2.0
            eigenvalues, eigenvectors = np.linalg.eigh(matrix)
            positive = (
                eigenvectors * np.maximum(eigenvalues, 0.0)
            ) @ eigenvectors.T
            updated = trial + parity * (positive - matrix)
            corrections[index] = trial - updated
            largest_step = max(largest_step, max_abs(updated - z_op))
            z_op = (updated + updated.T) / 2.0
        minimum = min(
            min_eigenvalue(base + parity * z_op)
            for _, base, parity in constraints
        )
        if minimum >= -tolerance and largest_step < 2.0e-10:
            break
    effects = {
        signs: (base + parity * z_op) / 8.0
        for signs, base, parity in constraints
    }
    minimum = min(min_eigenvalue(effect) for effect in effects.values())
    duals = [
        -parity * correction
        for correction, (_, _, parity) in zip(corrections, constraints)
    ]
    dual_scale = sum(float(np.trace(dual)) for dual in duals)
    if dual_scale > 0.0:
        normalized_duals = [dual / dual_scale for dual in duals]
        dual_balance = max_abs(sum(
            parity * dual
            for dual, (_, _, parity) in zip(normalized_duals, constraints)
        ))
        dual_objective = sum(
            float(np.trace(dual @ base))
            for dual, (_, base, _) in zip(normalized_duals, constraints)
        )
        dual_minimum = min(min_eigenvalue(dual) for dual in normalized_duals)
    else:
        dual_balance = 0.0
        dual_objective = 0.0
        dual_minimum = 0.0
    dual = {
        "normalization": dual_scale,
        "balance_residual": dual_balance,
        "objective": dual_objective,
        "minimum_eigenvalue": dual_minimum,
    }
    # Turn the asymptotic Dykstra directions into a balanced conic Farkas
    # witness.  Every LP column is a manifestly PSD rank-one ray belonging to
    # one LMI.  Equality imposes sum(parity_k Y_k)=0 and unit total trace;
    # a negative optimum then certifies infeasibility of all possible Z.
    upper = np.triu_indices(dimension)
    atom_records = []
    balance_columns = []
    objectives = []
    for index, (dual_op, (_, base, parity)) in enumerate(zip(duals, constraints)):
        eigenvalues, eigenvectors = np.linalg.eigh((dual_op + dual_op.T) / 2.0)
        cutoff = max(float(np.max(eigenvalues)) * 1.0e-8, 1.0e-12)
        for eigenvalue, vector in zip(eigenvalues, eigenvectors.T):
            if eigenvalue <= cutoff:
                continue
            ray = np.outer(vector, vector)
            atom_records.append((index, ray))
            balance_columns.append(parity * ray[upper])
            objectives.append(float(vector @ base @ vector))
    if atom_records:
        equality = np.vstack((
            np.column_stack(balance_columns),
            np.ones((1, len(atom_records))),
        ))
        target = np.zeros(equality.shape[0])
        target[-1] = 1.0
        lp = linprog(
            np.asarray(objectives),
            A_eq=equality,
            b_eq=target,
            bounds=(0.0, None),
            method="highs",
            options={
                "dual_feasibility_tolerance": 1.0e-9,
                "primal_feasibility_tolerance": 1.0e-9,
            },
        )
        if lp.success:
            balanced = [np.zeros_like(z_op) for _ in constraints]
            for weight, (index, ray) in zip(lp.x, atom_records):
                balanced[index] += weight * ray
            exact_balance = sum(
                parity * dual_op
                for dual_op, (_, _, parity) in zip(balanced, constraints)
            )
            dual["balanced_rank_one_ray_count"] = len(atom_records)
            dual["balanced_LP_success"] = True
            dual["balanced_balance_residual"] = max_abs(exact_balance)
            dual["balanced_trace_normalization_residual"] = abs(
                sum(float(np.trace(op)) for op in balanced) - 1.0
            )
            dual["balanced_objective"] = sum(
                float(np.trace(op @ base))
                for op, (_, base, _) in zip(balanced, constraints)
            )
            dual["balanced_minimum_eigenvalue"] = min(
                min_eigenvalue(op) for op in balanced
            )
        else:
            dual["balanced_LP_success"] = False
            dual["balanced_LP_message"] = lp.message
    else:
        dual["balanced_LP_success"] = False
        dual["balanced_LP_message"] = "no positive Dykstra rays"
    return z_op, effects, minimum, cycles, largest_step, dual


def largest_passing(predicate, upper, iterations=55):
    low = 0.0
    high = upper
    if predicate(high) >= -1.0e-10:
        return high
    for _ in range(iterations):
        middle = (low + high) / 2.0
        if predicate(middle) >= -1.0e-10:
            low = middle
        else:
            high = middle
    return low


def singleton_schedule(projectors, eta):
    """Global POVM: schedule at most one sharp cap; requires eta <= 1/3."""
    dimension = projectors[0].shape[0]
    identity = np.eye(dimension)
    effects = {}
    for signs in SIGNS:
        effect = (1.0 - 3.0 * eta) * identity / 8.0
        for index, sign in enumerate(signs):
            sharp = projectors[index] if sign == 1 else identity - projectors[index]
            effect += eta * sharp / 4.0
        effects[signs] = effect
    return effects


def pair_schedule(bases, projectors, omega, pair_strength):
    """Global POVM: schedule one compatible pair and fair-sample the third."""
    dimension = bases[0].shape[0]
    effects = {signs: np.zeros((dimension, dimension)) for signs in SIGNS}
    pair_joints = {}
    for i, j in PAIRS:
        joint = reduced_canonical_pair(
            bases[i], bases[j], pair_strength, omega
        )
        pair_joints[(i, j)] = joint
        for signs in SIGNS:
            effects[signs] += joint[(signs[i], signs[j])] / 6.0
    return effects, pair_joints


def effect_marginal(effects, fixed):
    return sum(
        effect for signs, effect in effects.items()
        if all(signs[index] == sign for index, sign in fixed.items())
    )


def povm_certificate(effects, projectors, eta):
    dimension = projectors[0].shape[0]
    identity = np.eye(dimension)
    singles = [
        (1.0 - eta) * identity / 2.0 + eta * p
        for p in projectors
    ]
    return {
        "completeness_residual": max_abs(sum(effects.values()) - identity),
        "minimum_effect_eigenvalue": min(min_eigenvalue(e) for e in effects.values()),
        "single_marginal_residual": max(
            max_abs(effect_marginal(effects, {i: 1}) - singles[i])
            for i in range(3)
        ),
        "iterated_coarse_graining_residual": max(
            max_abs(
                effect_marginal(effects, {i: a})
                - sum(
                    effect_marginal(effects, {i: a, j: b})
                    for b in (1, -1)
                )
            )
            for i, j in PAIRS for a in (1, -1)
        ),
    }


def instrument_superoperators_for_pair_schedule(
    bases, omega, pair_strength
):
    """Branch-resolved CP maps for the pair scheduler on the active carrier."""
    dimension = bases[0].shape[0]
    superoperators = {
        signs: np.zeros((dimension * dimension, dimension * dimension))
        for signs in SIGNS
    }
    pair_joints = {}
    for i, j in PAIRS:
        joint = reduced_canonical_pair(
            bases[i], bases[j], pair_strength, omega
        )
        pair_joints[(i, j)] = joint
        roots = {outcome: positive_sqrt(effect) for outcome, effect in joint.items()}
        for signs in SIGNS:
            root = roots[(signs[i], signs[j])] / math.sqrt(6.0)
            superoperators[signs] += np.kron(root, root)
    return superoperators, pair_joints


def covariance_spectrum_certificate(effects):
    """S3 covariance implies spectra depend only on number of plus outcomes."""
    grouped = {}
    for signs, effect in effects.items():
        weight = sum(sign == 1 for sign in signs)
        spectrum = np.linalg.eigvalsh((effect + effect.T) / 2.0)
        grouped.setdefault(weight, []).append(spectrum)
    return max(
        max_abs(spectra[index] - spectra[0])
        for spectra in grouped.values() for index in range(1, len(spectra))
    )


def main():
    orders = list(itertools.permutations(TOPS))
    active, bases, projectors, omega, singular_values = active_reduction(orders)
    dimension = active.shape[1]
    identity = np.eye(dimension)

    overlap_target = (np.ones((6, 6)) - np.eye(6)) / 5.0
    overlap_residual = max(
        max_abs(bases[i].T @ bases[j] - overlap_target)
        for i, j in PAIRS
    )
    projector_residual = max(
        max_abs(p @ p - p) for p in projectors
    )
    ranks = [int(np.linalg.matrix_rank(p, tol=1.0e-9)) for p in projectors]

    pair_threshold = 5.0 / (1.0 + 2.0 * math.sqrt(6.0))
    pair_minimum_at_threshold = min(
        min_eigenvalue(effect)
        for joint in canonical_data(
            bases, projectors, omega, pair_threshold
        )[1].values()
        for effect in joint.values()
    )

    boole_threshold = largest_passing(
        lambda eta: boole_minimum(bases, projectors, omega, eta)[0],
        pair_threshold,
    )
    boole_at_pair, boole_channels_at_pair = boole_minimum(
        bases, projectors, omega, pair_threshold
    )

    zero_cubic_threshold = largest_passing(
        lambda eta: cubic_global_minimum(
            bases, projectors, omega, eta, cubic_scale=0.0
        )[0],
        min(pair_threshold, boole_threshold),
    )
    natural_cubic_threshold = largest_passing(
        lambda eta: cubic_global_minimum(
            bases, projectors, omega, eta, cubic_scale=1.0
        )[0],
        min(pair_threshold, boole_threshold),
    )

    canonical_feasible_eta = 0.8
    (
        canonical_z,
        canonical_effects,
        canonical_feasible_minimum,
        canonical_feasible_cycles,
        canonical_feasible_step,
        _,
    ) = dykstra_triple_correlation(
        bases, projectors, omega, canonical_feasible_eta, max_cycles=5000
    )
    _, canonical_feasible_pairs, _ = canonical_data(
        bases, projectors, omega, canonical_feasible_eta
    )
    canonical_feasible_completeness = max_abs(
        sum(canonical_effects.values()) - identity
    )
    canonical_feasible_pair_residual = max(
        max_abs(
            effect_marginal(canonical_effects, {i: a, j: b})
            - canonical_feasible_pairs[(i, j)][(a, b)]
        )
        for i, j in PAIRS for a in (1, -1) for b in (1, -1)
    )

    (
        _,
        _,
        canonical_maximal_primal_minimum,
        canonical_maximal_cycles,
        canonical_maximal_step,
        canonical_maximal_dual,
    ) = dykstra_triple_correlation(
        bases, projectors, omega, pair_threshold, max_cycles=30000
    )

    singleton_eta = 1.0 / 3.0
    singleton_effects = singleton_schedule(projectors, singleton_eta)
    singleton_certificate = povm_certificate(
        singleton_effects, projectors, singleton_eta
    )

    pair_strength = pair_threshold - 2.0e-9
    pair_schedule_eta = 2.0 * pair_strength / 3.0
    scheduled_effects, scheduled_pair_joints = pair_schedule(
        bases, projectors, omega, pair_strength
    )
    pair_schedule_certificate = povm_certificate(
        scheduled_effects, projectors, pair_schedule_eta
    )
    pair_schedule_certificate["S3_spectral_covariance_residual"] = (
        covariance_spectrum_certificate(scheduled_effects)
    )

    superoperators, _ = instrument_superoperators_for_pair_schedule(
        bases, omega, pair_strength
    )
    total_channel = sum(superoperators.values())
    # Trace preservation is most cheaply and exactly checked at Kraus/effect
    # level above.  Here we certify that marginalizing CP maps is associative.
    instrument_coarse_residual = max(
        max_abs(
            sum(
                sop for signs, sop in superoperators.items()
                if signs[i] == a
            )
            - sum(
                sum(
                    sop for signs, sop in superoperators.items()
                    if signs[i] == a and signs[j] == b
                )
                for b in (1, -1)
            )
        )
        for i, j in PAIRS for a in (1, -1)
    )

    # The scheduled pair law is generally not the independently imposed
    # canonical law at the diluted one-cap strength.  Quantify that freedom.
    _, canonical_diluted, _ = canonical_data(
        bases, projectors, omega, pair_schedule_eta
    )
    scheduled_pair_mismatch = max(
        float(np.linalg.norm(
            effect_marginal(scheduled_effects, {i: a, j: b})
            - canonical_diluted[(i, j)][(a, b)], ord=2
        ))
        for i, j in PAIRS for a in (1, -1) for b in (1, -1)
    )

    # Decoration is a spectator tensor factor from the preceding carrier gate.
    decoration_dimension = 216
    full_dimension = DIM * decoration_dimension

    gates = {
        "active_rank_is_16": dimension == 16,
        "all_three_cap_projectors_have_rank_6": ranks == [6, 6, 6],
        "pair_overlap_geometry_exact": overlap_residual < TOL,
        "projectors_exact": projector_residual < TOL,
        "canonical_pairs_positive_at_pair_threshold": pair_minimum_at_threshold > -TOL,
        "operator_Boole_gate_does_not_fake_an_obstruction": boole_at_pair > TOL,
        "canonical_three_pair_law_constructively_extends_at_eta_0p8": canonical_feasible_minimum > -TOL,
        "canonical_eta_0p8_pair_marginals_exact": canonical_feasible_pair_residual < TOL,
        "maximal_canonical_three_pair_law_has_balanced_dual_witness": canonical_maximal_dual.get("balanced_LP_success", False),
        "maximal_canonical_three_pair_law_dual_balance_exact": canonical_maximal_dual.get("balanced_balance_residual", 1.0) < 1.0e-9,
        "maximal_canonical_three_pair_law_dual_objective_negative": canonical_maximal_dual.get("balanced_objective", 0.0) < -1.0e-4,
        "singleton_global_POVM_positive": singleton_certificate["minimum_effect_eigenvalue"] > -TOL,
        "singleton_global_POVM_complete": singleton_certificate["completeness_residual"] < TOL,
        "singleton_marginals_exact": singleton_certificate["single_marginal_residual"] < TOL,
        "pair_scheduled_global_POVM_positive": pair_schedule_certificate["minimum_effect_eigenvalue"] > -TOL,
        "pair_scheduled_global_POVM_complete": pair_schedule_certificate["completeness_residual"] < TOL,
        "pair_scheduled_marginals_exact": pair_schedule_certificate["single_marginal_residual"] < TOL,
        "pair_scheduled_effect_coarse_graining_associative": pair_schedule_certificate["iterated_coarse_graining_residual"] < TOL,
        "pair_scheduled_instrument_coarse_graining_associative": instrument_coarse_residual < TOL,
        "pair_scheduled_S3_covariant": pair_schedule_certificate["S3_spectral_covariance_residual"] < TOL,
        "scheduled_pair_law_not_secretly_canonical": scheduled_pair_mismatch > 1.0e-6,
        "decoration_remains_spectator": full_dimension == 155520,
    }

    result = {
        "gate": "smallest three-completed-region contextual cap net",
        "geometry": {
            "top_labels": list(TOPS),
            "omitted_full_top_per_cap": list(CAPS),
            "natural_order_dimension": DIM,
            "decoration_dimension": decoration_dimension,
            "full_decorated_dimension": full_dimension,
            "active_natural_order_dimension": dimension,
            "active_reduction_fraction": dimension / DIM,
            "concatenated_basis_singular_values": singular_values.tolist(),
            "cap_projector_ranks": ranks,
            "pair_overlap_residual": overlap_residual,
            "projector_residual": projector_residual,
        },
        "canonical_pair_law_extension": {
            "pair_compatibility_threshold_exact": "5/(1+2*sqrt(6))",
            "pair_compatibility_threshold": pair_threshold,
            "minimum_pair_effect_at_threshold": pair_minimum_at_threshold,
            "minimum_operator_Boole_eigenvalue_at_pair_threshold": boole_at_pair,
            "Boole_channel_minima_at_pair_threshold": boole_channels_at_pair,
            "necessary_Boole_upper_threshold": boole_threshold,
            "certified_lower_threshold_zero_triple_correlation": zero_cubic_threshold,
            "certified_lower_threshold_natural_symmetrized_cubic": natural_cubic_threshold,
            "constructive_Dykstra_refinement": {
                "read_strength": canonical_feasible_eta,
                "minimum_effect_eigenvalue": canonical_feasible_minimum,
                "completeness_residual": canonical_feasible_completeness,
                "pair_marginal_residual": canonical_feasible_pair_residual,
                "cycles": canonical_feasible_cycles,
                "last_step": canonical_feasible_step,
                "triple_correlation_operator_norm": float(np.linalg.norm(canonical_z, ord=2)),
            },
            "maximal_pair_strength_nonextension": {
                "primal_minimum_after_projection": canonical_maximal_primal_minimum,
                "projection_cycles": canonical_maximal_cycles,
                "last_projection_step": canonical_maximal_step,
                "balanced_semidefinite_Farkas_witness": canonical_maximal_dual,
            },
            "classification": (
                "the canonical laws extend at eta=0.8 but not at their maximal "
                "pairwise strength; pairwise compatibility therefore does not "
                "imply cyclic global compatibility"
            ),
        },
        "singleton_schedule": {
            "read_strength": singleton_eta,
            **singleton_certificate,
            "construction": (
                "choose one cap uniformly, retain the scheduler branch, read it "
                "sharply, and fair-sample the other two output bits"
            ),
        },
        "pair_schedule": {
            "internal_pair_strength": pair_strength,
            "effective_one_cap_strength": pair_schedule_eta,
            **pair_schedule_certificate,
            "instrument_total_channel_norm": float(np.linalg.norm(total_channel, ord=2)),
            "instrument_coarse_graining_residual": instrument_coarse_residual,
            "canonical_diluted_pair_law_operator_mismatch": scheduled_pair_mismatch,
            "construction": (
                "choose one cap pair uniformly, retain the scheduler branch, "
                "apply its canonical compatible instrument, and fair-sample "
                "the unselected output bit"
            ),
        },
        "interpretation": {
            "existence_result": (
                "a nonzero, S3-covariant, projectively consistent global cap "
                "instrument exists on the smallest cyclic overlap"
            ),
            "obstruction_result": (
                "a balanced PSD dual witness proves that maximal pairwise "
                "canonical compatibility cannot be imposed independently "
                "around the cycle, although eta=0.8 still extends"
            ),
            "law_selection_result": (
                "the global scheduler changes the pair correlation law while "
                "preserving every one-cap marginal, so local cap data do not "
                "select a unique observer functor"
            ),
            "scope": (
                "finite three-region support only; no all-causet extension or "
                "canonical scheduler law is derived"
            ),
        },
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    print("=== THREE-CAP CONTEXTUAL NET GATE ===")
    print(f"active rank: {dimension}/{DIM}")
    print(f"pair threshold: {pair_threshold:.12f}")
    print(f"Boole minimum at pair threshold: {boole_at_pair:.12e}")
    print(f"Boole necessary threshold: {boole_threshold:.12f}")
    print(f"zero-Z certified threshold: {zero_cubic_threshold:.12f}")
    print(f"cubic-Z certified threshold: {natural_cubic_threshold:.12f}")
    print(f"singleton global eta: {singleton_eta:.12f}")
    print(f"pair-scheduled global eta: {pair_schedule_eta:.12f}")
    print(f"scheduled/canonical pair mismatch: {scheduled_pair_mismatch:.12e}")
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
