"""Outcome-resolved public-record x M9 archive functor for qutrit growth."""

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


weyl = load_module("resolved_weyl", "weyl_archive_functor.py")
retained = weyl.retained
WEYL = weyl.WEYL


def max_abs(value):
    return float(np.max(np.abs(value)))


def add(first, second):
    return tuple((first[index]+second[index]) % MOD for index in range(2))


def scale(multiplier, label):
    return tuple((multiplier*value) % MOD for value in label)


def coefficient_matrix(kraus):
    return np.asarray([
        [np.trace(operator.conj().T @ item) / 3.0 for item in kraus]
        for operator in WEYL
    ])


def positive_sqrt(matrix):
    values, vectors = np.linalg.eigh((matrix+matrix.conj().T)/2.0)
    return ((vectors*np.sqrt(np.maximum(values, 0.0)))
            @ vectors.conj().T)


def canonicalize_kraus(kraus):
    """Unique positive Choi factor and its explicit polar archive isometry."""
    coefficients = coefficient_matrix(kraus)
    gram = coefficients @ coefficients.conj().T
    # If C = U S V^dagger, then sqrt(C C^dagger) = U S U^dagger and
    # A = V U^dagger is an isometry satisfying C A = sqrt(C C^dagger).
    # This evaluates the polar construction directly instead of applying an
    # ill-conditioned pseudoinverse to very small occupied singular values.
    left, singular, right_dagger = np.linalg.svd(
        coefficients, full_matrices=False
    )
    factor = (left*singular) @ left.conj().T
    canonical = tuple(
        sum(factor[row, column]*WEYL[row] for row in range(9))
        for column in range(9)
    )
    reconstructed = coefficient_matrix(canonical)
    archive_map = right_dagger.conj().T @ left.conj().T
    mixed = coefficients @ archive_map
    # Complete-map control: use a fixed entangled system--spectator input,
    # with the spectator explicitly left unread and untouched.
    rng = np.random.default_rng(314159)
    seed = (rng.normal(size=(6, 6))+1j*rng.normal(size=(6, 6)))
    entangled = seed @ seed.conj().T
    entangled /= np.trace(entangled)
    spectator_identity = np.eye(2)
    raw_output = sum(
        np.kron(item, spectator_identity) @ entangled
        @ np.kron(item, spectator_identity).conj().T
        for item in kraus
    )
    canonical_output = sum(
        np.kron(item, spectator_identity) @ entangled
        @ np.kron(item, spectator_identity).conj().T
        for item in canonical
    )
    return canonical, {
        "Choi_factor_residual": max_abs(
            gram - reconstructed @ reconstructed.conj().T
        ),
        "raw_to_archive_Kraus_residual": max_abs(mixed-factor),
        "archive_isometry_residual": max_abs(
            archive_map.conj().T @ archive_map-np.eye(9)
        ),
        "entangled_spectator_CP_residual": max_abs(
            raw_output-canonical_output
        ),
        "Choi_rank": int(np.linalg.matrix_rank(gram, tol=1e-10)),
        "archive_dimension": 9,
    }


def leaf_instrument(point):
    kraus = retained.kraus_from_point(point)
    return {label: (item,) for label, item in zip(LABELS, kraus)}


def block_instruments(first, second):
    """Unrescaled public sum; returns a canonical M9 archive per outcome."""
    raw = {label: [] for label in LABELS}
    for first_label, first_kraus in first.items():
        for second_label, second_kraus in second.items():
            target = add(first_label, second_label)
            raw[target].extend(
                right @ left
                for left in first_kraus for right in second_kraus
            )
    output = {}
    diagnostics = []
    for label in LABELS:
        canonical, row = canonicalize_kraus(tuple(raw[label]))
        output[label] = canonical
        diagnostics.append({"outcome": label, **row})
    return output, diagnostics


def relabel_instrument(instrument, multiplier):
    output = {}
    for old_label, kraus in instrument.items():
        output[scale(multiplier, old_label)] = kraus
    return output


def dual_label(label, dual):
    return tuple(int(value) for value in
                 (dual @ np.asarray(label, dtype=int) % MOD))


def transform_instrument(instrument, dual, unitary):
    """Physical S3 action on both the public outcome and system map."""
    return {
        dual_label(label, dual): tuple(
            unitary @ item @ unitary.conj().T for item in kraus
        )
        for label, kraus in instrument.items()
    }


def weyl_coefficient_action(unitary):
    """Unitary induced on the fixed Weyl coefficient/archive basis."""
    action = np.zeros((9, 9), dtype=complex)
    residual = 0.0
    for source, operator in enumerate(WEYL):
        transformed = unitary @ operator @ unitary.conj().T
        overlaps = np.asarray([
            np.trace(target.conj().T @ transformed) / 3.0
            for target in WEYL
        ])
        target = int(np.argmax(np.abs(overlaps)))
        action[target, source] = overlaps[target]
        residual = max(
            residual,
            max_abs(transformed-overlaps[target]*WEYL[target]),
        )
    return action, residual


def transform_canonical_archive(instrument, dual, unitary, action):
    """S3 action including the forced right action on canonical Kraus legs."""
    archive_right = action.conj().T
    output = {}
    for label, kraus in instrument.items():
        physical = tuple(unitary @ item @ unitary.conj().T for item in kraus)
        output[dual_label(label, dual)] = tuple(
            sum(physical[row]*archive_right[row, column]
                for row in range(9))
            for column in range(9)
        )
    return output


def instrument_choi(instrument, label):
    stacked = np.column_stack([
        item.reshape(-1, order="F") for item in instrument[label]
    ])
    return stacked @ stacked.conj().T


def instrument_residual(first, second):
    return max(
        max_abs(instrument_choi(first, label)
                - instrument_choi(second, label))
        for label in LABELS
    )


def canonical_kraus_residual(first, second):
    return max(
        max(max_abs(left-right)
            for left, right in zip(first[label], second[label]))
        for label in LABELS
    )


def completeness_residual(instrument):
    total = sum(
        item.conj().T @ item
        for kraus in instrument.values() for item in kraus
    )
    return max_abs(total-np.eye(3))


def tree_instrument(tree, leaves):
    if isinstance(tree, int):
        return leaves[tree], []
    left, left_rows = tree_instrument(tree[0], leaves)
    right, right_rows = tree_instrument(tree[1], leaves)
    output, rows = block_instruments(left, right)
    return output, left_rows+right_rows+rows


def effect_family(instrument):
    return tuple(sum(item.conj().T @ item for item in instrument[label])
                 for label in LABELS)


def main():
    points = (
        retained.point_from_scale_lambda(0.23, 0.31),
        retained.point_from_scale_lambda(0.57, 0.52),
        retained.point_from_scale_lambda(1.11, 0.73),
        retained.point_from_scale_lambda(2.03, 0.44),
    )
    leaves = tuple(leaf_instrument(point) for point in points)

    # Binary archive capacity and exact CP-instrument reconstruction.
    binary, binary_rows = block_instruments(leaves[0], leaves[1])
    maximum_binary_rank = max(row["Choi_rank"] for row in binary_rows)
    binary_factor = max(row["Choi_factor_residual"] for row in binary_rows)
    binary_archive = max(row["raw_to_archive_Kraus_residual"]
                         for row in binary_rows)
    binary_isometry = max(row["archive_isometry_residual"]
                          for row in binary_rows)
    binary_spectator = max(row["entangled_spectator_CP_residual"]
                           for row in binary_rows)

    # All five bracketings of four unequal instruments.  Public labels are
    # unrescaled sums, so the comparison is meaningful even through 3-leaf
    # intermediate blocks where division by three is impossible in Z3.
    trees = (
        (((0, 1), 2), 3),
        ((0, (1, 2)), 3),
        ((0, 1), (2, 3)),
        (0, ((1, 2), 3)),
        (0, (1, (2, 3))),
    )
    tree_rows = [tree_instrument(tree, leaves) for tree in trees]
    instrument_pentagon = max(
        instrument_residual(row[0], tree_rows[0][0]) for row in tree_rows[1:]
    )
    canonical_pentagon = max(
        canonical_kraus_residual(row[0], tree_rows[0][0])
        for row in tree_rows[1:]
    )
    maximum_tree_factor = max(
        diagnostic["Choi_factor_residual"]
        for _instrument, rows in tree_rows for diagnostic in rows
    )
    maximum_tree_rank = max(
        diagnostic["Choi_rank"]
        for _instrument, rows in tree_rows for diagnostic in rows
    )
    maximum_tree_spectator = max(
        diagnostic["entangled_spectator_CP_residual"]
        for _instrument, rows in tree_rows for diagnostic in rows
    )

    # Equal-size recursive blocking may canonicalize at each node.  Compare
    # it with unrescaled four-leaf addition followed by the inverse of four.
    left_pair, _ = block_instruments(leaves[0], leaves[1])
    right_pair, _ = block_instruments(leaves[2], leaves[3])
    left_average = relabel_instrument(left_pair, 2)
    right_average = relabel_instrument(right_pair, 2)
    recursive_average, _ = block_instruments(left_average, right_average)
    recursive_average = relabel_instrument(recursive_average, 2)
    unscaled_four = tree_rows[2][0]
    # Four is one modulo three, so its inverse is one.
    global_average = relabel_instrument(unscaled_four, 1)
    equal_block_residual = instrument_residual(
        recursive_average, global_average
    )

    # At two leaves, canonical public rescaling reproduces the effect-level
    # canonical block used in the tetrahedral RG.
    same_leaf, _ = block_instruments(leaves[1], leaves[1])
    same_leaf_average = relabel_instrument(same_leaf, 2)
    point_after = retained.fixed.tetrahedral_map(points[1])
    target_effects = retained.family_from_point(point_after)
    canonical_effect_residual = max(
        max_abs(left-right)
        for left, right in zip(effect_family(same_leaf_average), target_effects)
    )

    # Full outcome-resolved S3 covariance.  In addition to the CP maps, test
    # the canonical positive Choi gauge with its induced Weyl archive action.
    _permutations, duals, unitaries = weyl.closure.rg.group_data()
    covariance_rows = []
    for dual, unitary in zip(duals, unitaries):
        transformed_first = transform_instrument(leaves[0], dual, unitary)
        transformed_second = transform_instrument(leaves[1], dual, unitary)
        block_after_transform, _ = block_instruments(
            transformed_first, transformed_second
        )
        transformed_block = transform_instrument(binary, dual, unitary)
        action, weyl_residual = weyl_coefficient_action(unitary)
        transformed_canonical = transform_canonical_archive(
            binary, dual, unitary, action
        )
        covariance_rows.append({
            "CP_instrument_residual": instrument_residual(
                block_after_transform, transformed_block
            ),
            "canonical_archive_residual": canonical_kraus_residual(
                block_after_transform, transformed_canonical
            ),
            "Weyl_action_residual": weyl_residual,
            "archive_action_unitarity_residual": max_abs(
                action.conj().T @ action-np.eye(9)
            ),
        })
    covariance_cp = max(row["CP_instrument_residual"]
                        for row in covariance_rows)
    covariance_archive = max(row["canonical_archive_residual"]
                             for row in covariance_rows)
    covariance_weyl = max(row["Weyl_action_residual"]
                          for row in covariance_rows)
    covariance_unitarity = max(row["archive_action_unitarity_residual"]
                               for row in covariance_rows)

    worst_completeness = max(
        completeness_residual(instrument)
        for instrument, _rows in tree_rows
    )
    spectator = max(binary_spectator, maximum_tree_spectator)

    result = {
        "experiment": "outcome-resolved public-record x M9 archive functor",
        "archive_basis": "fixed qutrit Weyl coefficient basis",
        "canonical_factorization": "positive square root of each outcome Choi matrix",
        "binary": {
            "maximum_outcome_Choi_rank": maximum_binary_rank,
            "Choi_factor_residual": binary_factor,
            "raw_to_M9_archive_residual": binary_archive,
            "archive_isometry_residual": binary_isometry,
            "entangled_spectator_CP_residual": binary_spectator,
        },
        "four_leaf_all_bracketings": {
            "CP_instrument_pentagon_residual": instrument_pentagon,
            "canonical_Kraus_pentagon_residual": canonical_pentagon,
            "maximum_intermediate_Choi_factor_residual": maximum_tree_factor,
            "maximum_intermediate_outcome_Choi_rank": maximum_tree_rank,
            "maximum_entangled_spectator_CP_residual": (
                maximum_tree_spectator
            ),
        },
        "canonical_label_ledger": {
            "unrescaled_public_law": "(H,n)+(K,m)=(H+K,n+m mod 3)",
            "canonical_average_when_defined": "h=n^{-1}H for n mod 3 nonzero",
            "three_leaf_obstruction": "n=0 mod 3 has no inverse; retain unscaled H",
            "equal_binary_vs_global_four_leaf_residual": equal_block_residual,
            "two_leaf_effect_RG_residual": canonical_effect_residual,
        },
        "S3_covariance": {
            "per_symmetry": covariance_rows,
            "maximum_CP_instrument_residual": covariance_cp,
            "maximum_canonical_archive_residual": covariance_archive,
            "maximum_Weyl_action_residual": covariance_weyl,
            "maximum_archive_action_unitarity_residual": (
                covariance_unitarity
            ),
        },
        "worst_completeness_residual": worst_completeness,
        "Bell_spectator_intertwiner_residual": spectator,
    }
    maximum = max(
        binary_factor, binary_archive, binary_isometry, binary_spectator,
        instrument_pentagon,
        canonical_pentagon, maximum_tree_factor, equal_block_residual,
        canonical_effect_residual, worst_completeness, spectator,
        covariance_cp, covariance_archive, covariance_weyl,
        covariance_unitarity,
        maximum_tree_spectator,
    )
    result["maximum_gate_residual"] = maximum
    result["pass"] = maximum < TOL and maximum_tree_rank <= 9
    result["verdict"] = (
        "A public Z3^2 growth record and a hidden fixed M9 quantum archive "
        "form a local associative instrument functor. Strict associativity "
        "requires carrying the unrescaled outcome sum and block grade; "
        "canonical averaging is a derived read available only when the block "
        "size is invertible modulo three."
    )
    output = HERE / "outcome_resolved_archive_functor.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== outcome-resolved M9 archive functor ===")
    print("binary rank/factor/archive/isometry: %d / %.3e / %.3e / %.3e" %
          (maximum_binary_rank, binary_factor, binary_archive,
           binary_isometry))
    print("instrument/canonical pentagon : %.3e / %.3e" %
          (instrument_pentagon, canonical_pentagon))
    print("tree max rank/factor          : %d / %.3e" %
          (maximum_tree_rank, maximum_tree_factor))
    print("equal/global label residual   : %.3e" % equal_block_residual)
    print("two-leaf effect RG residual   : %.3e" % canonical_effect_residual)
    print("S3 CP/archive covariance      : %.3e / %.3e" %
          (covariance_cp, covariance_archive))
    print("completeness/spectator        : %.3e / %.3e" %
          (worst_completeness, spectator))
    print("pass:", result["pass"])
    print("saved", output)
    if not result["pass"]:
        raise AssertionError("outcome-resolved archive functor failed")
    print("OUTCOME-RESOLVED M9 ARCHIVE FUNCTOR PASSES")


if __name__ == "__main__":
    main()
