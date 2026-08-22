"""Graded diagnosis and analytic closure of canonical subdivision.

The selected covector ell=(1,2) has kernel K={(t,t)} in Z3^2.  This script
tests the previously generated rank-seven plane against the space of normalized
S3-covariant qutrit POVM families satisfying

    M_{h+k} = U_k M_h U_k^*,  k in K,

and verifies the corresponding composition identity before and after the
inverse-of-two coarse-label rescaling.  The result corrects the physical rank
from seven to three: the extra four directions came from pooling three label
grades before rescaling.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
LABELS = tuple(itertools.product(range(MOD), repeat=2))
TOL = 1e-9


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


rg = load_module("analytic_rg", "subdivision_rg_closure.py")
sewing = rg.sewing


def max_abs(value):
    return float(np.max(np.abs(value)))


def add(first, second):
    return tuple((first[index] + second[index]) % MOD for index in range(2))


def unitary(label):
    """The canonical collective-qutrit character representation U_h."""
    omega = np.exp(2j * np.pi / 3.0)
    x, y = label
    return np.diag((omega ** ((x + y) % MOD), omega ** y, 1.0))


def scale_label(multiplier, label):
    return tuple((multiplier * value) % MOD for value in label)


def translate_family(family, shift, grade=1):
    """Return T_k^q M with (T_k^q M)_{h+qk}=U_k M_h U_k^*."""
    operator = unitary(shift)
    output = [None] * len(LABELS)
    for label, effect in zip(LABELS, family):
        target = add(label, scale_label(grade, shift))
        output[LABELS.index(target)] = operator @ effect @ operator.conj().T
    return tuple(output)


def translation_residual(family, grade=1, shift=(1, 1)):
    translated = translate_family(family, shift, grade)
    return max(max_abs(left - right)
               for left, right in zip(family, translated))


def phase_frame_ansatz_residual(family):
    """Residual from D_h^* M_h D_h = a_d I + b_d J, A_1=A_2."""
    dephased = []
    for label, effect in zip(LABELS, family):
        frame = unitary(label)
        dephased.append(frame.conj().T @ effect @ frame)
    seeds = []
    fibre_spread = 0.0
    for flux in range(3):
        indices = [index for index, label in enumerate(LABELS)
                   if rg.dot(label) == flux]
        seed = dephased[indices[0]]
        seeds.append(seed)
        fibre_spread = max(
            fibre_spread,
            max(max_abs(dephased[index] - seed) for index in indices),
        )
    algebra = 0.0
    for seed in seeds:
        diagonal = np.diag(seed)
        off_diagonal = (seed[0, 1], seed[0, 2], seed[1, 2])
        algebra = max(
            algebra,
            max_abs(diagonal - diagonal[0]),
            max(abs(value - off_diagonal[0]) for value in off_diagonal),
            abs(off_diagonal[0].imag),
        )
    reflection = max_abs(seeds[1] - seeds[2])
    return {
        "fibre_spread": fibre_spread,
        "span_I_J_residual": algebra,
        "flux_reflection_residual": reflection,
    }


def orthonormalize(vectors):
    basis = []
    for vector in vectors:
        residual = vector.copy()
        for known in basis:
            residual -= known * float(known @ residual)
        norm = float(np.linalg.norm(residual))
        if norm > 1e-10:
            basis.append(residual / norm)
    return np.column_stack(basis)


def linear_action_on_coordinates(action):
    columns = []
    for index in range(81):
        vector = np.zeros(81)
        vector[index] = 1.0
        family = rg.family_from_coordinates(vector)
        columns.append(rg.family_coordinates(action(family)))
    return np.column_stack(columns)


def selected_covariant_tangent():
    permutations, duals, unitaries = rg.group_data()
    invariant_dimension, tangent = rg.invariant_tangent_space(duals, unitaries)
    return invariant_dimension, tangent


def inverse_two_rescale(family):
    """(S C)_h=C_{2h}=C_{-h}, since 2^{-1}=2 in Z3."""
    return tuple(
        family[LABELS.index(tuple((-value) % MOD for value in label))]
        for label in LABELS
    )


def canonical_compose(first, second):
    return inverse_two_rescale(rg.compose(first, second))


def generated_plane(endpoint):
    scales = (0.2, 0.6, 1.1, 2.0)
    lambdas = (0.0, 0.2, 0.5, 0.8)
    depth0 = tuple(rg.weighted_effects(scale, lam, endpoint)
                   for scale in scales for lam in lambdas)
    depth1 = tuple(canonical_compose(first, second)
                   for first in depth0 for second in depth0)
    depth2 = tuple(canonical_compose(first, second)
                   for first in depth1 for second in depth0)
    reference, basis, singular = rg.affine_span(depth0 + depth1 + depth2)
    return depth0, depth1, depth2, reference, basis, singular


def mixed_compose(first, second):
    return rg.compose(first, second)


def main():
    labels, endpoint = sewing.local_canonical_endpoint()
    if labels != LABELS:
        raise AssertionError("unexpected labels")

    invariant_dimension, covariant_tangent = selected_covariant_tangent()
    grade_rows = {}
    grade_bases = {}
    for grade in range(3):
        translation = linear_action_on_coordinates(
            lambda family, q=grade: translate_family(
                family, (1, 1), q
            )
        )
        restricted = (translation - np.eye(81)) @ covariant_tangent
        _u, singular, vh = np.linalg.svd(restricted, full_matrices=True)
        constraint_rank = int(np.sum(singular > TOL))
        null_coefficients = vh[constraint_rank:].T
        grade_bases[grade] = covariant_tangent @ null_coefficients
        grade_rows[grade] = {
            "constraint_rank": constraint_rank,
            "fixed_dimension": grade_bases[grade].shape[1],
            "constraint_singular_values": singular.tolist(),
        }
    analytic_basis = grade_bases[1]

    (depth0, depth1, depth2, generated_reference,
     generated_basis, generated_singular) = generated_plane(endpoint)
    identity = np.eye(3, dtype=complex)
    curvature = tuple(
        (2.0 if rg.dot(label) == 0 else -1.0) * identity / 9.0
        for label in LABELS
    )
    quantum = tuple(effect - identity / 9.0 for effect in endpoint)
    mixed = tuple(
        (2.0 if rg.dot(label) == 0 else -1.0) * effect
        for label, effect in zip(LABELS, quantum)
    )
    microscopic_basis = orthonormalize([
        rg.family_coordinates(curvature),
        rg.family_coordinates(quantum),
        rg.family_coordinates(mixed),
    ])
    analytic_projection = analytic_basis @ analytic_basis.T
    generated_outside = max(
        float(np.linalg.norm((np.eye(81) - analytic_projection)
                             @ generated_basis[:, index]))
        for index in range(generated_basis.shape[1])
    )
    analytic_outside = max(
        float(np.linalg.norm((np.eye(81)
                             - generated_basis @ generated_basis.T)
                             @ analytic_basis[:, index]))
        for index in range(analytic_basis.shape[1])
    )
    generated_outside_microscopic = max(
        float(np.linalg.norm((np.eye(81)
                             - microscopic_basis @ microscopic_basis.T)
                             @ generated_basis[:, index]))
        for index in range(generated_basis.shape[1])
    )
    microscopic_outside_generated = max(
        float(np.linalg.norm((np.eye(81)
                             - generated_basis @ generated_basis.T)
                             @ microscopic_basis[:, index]))
        for index in range(microscopic_basis.shape[1])
    )

    generated_families = depth0 + depth1 + depth2
    generated_translation = max(
        translation_residual(family, 1) for family in generated_families
    )
    ansatz_rows = [phase_frame_ansatz_residual(family)
                   for family in generated_families]
    generated_ansatz = {
        key: max(row[key] for row in ansatz_rows)
        for key in ansatz_rows[0]
    }

    # Diagnose the former rank-seven plateau.  Without rescaling, successive
    # leaf counts occupy grades 1, 2, and 0 respectively.
    raw_depth1_sample = tuple(
        rg.compose(first, second)
        for first in depth0[:4] for second in depth0[:4]
    )
    raw_depth2_sample = tuple(
        rg.compose(first, second)
        for first in raw_depth1_sample for second in depth0[:4]
    )
    raw_grade_residuals = {
        "one_leaf_grade_1": max(translation_residual(item, 1)
                                for item in depth0),
        "two_leaf_grade_2": max(translation_residual(item, 2)
                                for item in raw_depth1_sample),
        "three_leaf_grade_0": max(translation_residual(item, 0)
                                  for item in raw_depth2_sample),
    }
    canonical_rank_rows = []
    for depth, families in enumerate((depth0, depth0 + depth1,
                                      depth0 + depth1 + depth2)):
        _reference, basis, _singular = rg.affine_span(families)
        canonical_rank_rows.append({
            "depth": depth,
            "affine_rank": basis.shape[1],
            "families": len(families),
        })

    # Direct composition doubles a common K shift.  Canonical inverse-of-two
    # rescaling restores the original K action.
    def random_povm(seed):
        rng = np.random.default_rng(seed)
        raw = []
        for _index in LABELS:
            matrix = (rng.normal(size=(3, 3))
                      + 1j * rng.normal(size=(3, 3)))
            raw.append(matrix @ matrix.conj().T)
        total = sum(raw)
        values, vectors = np.linalg.eigh(total)
        inverse_root = ((vectors * (1.0 / np.sqrt(values)))
                        @ vectors.conj().T)
        return tuple(inverse_root @ item @ inverse_root for item in raw)

    first = random_povm(1729)
    second = random_povm(2718)
    shift = (1, 1)
    direct = mixed_compose(first, second)
    shifted_direct = mixed_compose(
        translate_family(first, shift, 1),
        translate_family(second, shift, 1),
    )
    doubled_shift_identity = max(
        max_abs(left - right) for left, right in zip(
            shifted_direct,
            translate_family(direct, shift, 2),
        )
    )
    canonical = inverse_two_rescale(direct)
    canonical_shifted = inverse_two_rescale(shifted_direct)
    rescaled_shift_identity = max(
        max_abs(left - right) for left, right in zip(
            canonical_shifted,
            translate_family(canonical, shift, 1),
        )
    )

    # Falsification control: a generic normalized S3-covariant direction
    # outside the K-fixed kernel must violate K covariance.
    outside_column = None
    outside_residual = 0.0
    for index in range(covariant_tangent.shape[1]):
        candidate = covariant_tangent[:, index]
        residual = float(np.linalg.norm(
            candidate - analytic_projection @ candidate
        ))
        if residual > outside_residual:
            outside_residual = residual
            outside_column = candidate
    control_family = rg.family_from_coordinates(outside_column)
    negative_control = translation_residual(control_family, 1)

    result = {
        "experiment": "graded analytic subdivision closure correction",
        "full_S3_invariant_family_dimension": invariant_dimension,
        "normalized_S3_covariant_tangent_dimension": (
            covariant_tangent.shape[1]
        ),
        "K_translation_grade_spaces": grade_rows,
        "physical_grade_1_dimension": analytic_basis.shape[1],
        "canonical_rescaled_rank_rows": canonical_rank_rows,
        "generated_affine_rank": generated_basis.shape[1],
        "generated_plane_outside_K_fixed_space": generated_outside,
        "K_fixed_space_outside_generated_plane": analytic_outside,
        "generated_plane_outside_microscopic_three_plane": (
            generated_outside_microscopic
        ),
        "microscopic_three_plane_outside_generated_plane": (
            microscopic_outside_generated
        ),
        "all_generated_K_covariance_residual": generated_translation,
        "all_generated_phase_frame_ansatz_residuals": generated_ansatz,
        "unrescaled_layer_grade_residuals": raw_grade_residuals,
        "composition_equivariance": {
            "common_shift_becomes_doubled_shift": doubled_shift_identity,
            "inverse_two_rescaling_restores_original_shift": (
                rescaled_shift_identity
            ),
        },
        "generic_covariant_outside_control": {
            "distance_outside_K_fixed_space": outside_residual,
            "K_covariance_violation": negative_control,
        },
        "interpretation": (
            "The former rank-seven plateau pooled three different coarse-label "
            "grades. Applying inverse-of-two outcome rescaling at every RG "
            "step keeps the dynamics in grade one. The generated theory space "
            "then closes already on the original three-dimensional affine "
            "span C,Q,CQ, a special subspace of the five-dimensional grade-one "
            "sector. The common-shift identity proves the grading statement; "
            "the phase-frame ansatz supplies the smaller closure candidate."
        ),
    }
    output = HERE / "seven_plane_analytic_closure.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== graded analytic subdivision closure ===")
    print("S3 invariant / normalized tangent    :", invariant_dimension,
          covariant_tangent.shape[1])
    print("K-grade fixed dimensions q=0,1,2    :", [
        grade_rows[q]["fixed_dimension"] for q in range(3)
    ])
    print("canonical ranks depth 0/1/2          :", [
        row["affine_rank"] for row in canonical_rank_rows
    ])
    print("generated <-> K-fixed distances      : %.3e / %.3e" %
          (generated_outside, analytic_outside))
    print("generated <-> microscopic distances  : %.3e / %.3e" %
          (generated_outside_microscopic, microscopic_outside_generated))
    print("generated K-covariance residual      : %.3e" %
          generated_translation)
    print("raw layer grade residuals            :", raw_grade_residuals)
    print("phase-frame ansatz residuals         :", generated_ansatz)
    print("double-shift / rescaled identities   : %.3e / %.3e" %
          (doubled_shift_identity, rescaled_shift_identity))
    print("negative-control K violation         : %.3e" % negative_control)
    print("saved", output)

    if analytic_basis.shape[1] != 5 or generated_basis.shape[1] != 3:
        raise AssertionError("dimension mismatch")
    if max(generated_outside,
           generated_outside_microscopic, microscopic_outside_generated,
           generated_translation, doubled_shift_identity,
           rescaled_shift_identity) > TOL:
        raise AssertionError("analytic closure identification failed")
    if negative_control < 1e-3:
        raise AssertionError("negative control failed to leave K-fixed space")
    if [row["affine_rank"] for row in canonical_rank_rows] != [3, 3, 3]:
        raise AssertionError("canonical RG ranks did not close at three")
    if max(raw_grade_residuals.values()) > TOL:
        raise AssertionError("unrescaled grade diagnosis failed")
    if max(generated_ansatz.values()) > TOL:
        raise AssertionError("phase-frame ansatz failed")
    print("CANONICAL THREE-COUPLING CLOSURE PASSES")


if __name__ == "__main__":
    main()
