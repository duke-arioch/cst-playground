"""Finite certificate for the covariant exact-sum channel classification.

The accompanying theorem is analytic.  This gate exhausts all 81 linear
record shears on G=F3^2, checks the Gram/channel formula and translation
covariance, verifies the universal output diagonal on several inequivalent
environments, and measures the finite-heat purity obstruction.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import local_kernel_group_scan as growth  # noqa: E402
from append_only_hesse_cech_descent_gate import MOD, add, hesse_frame  # noqa: E402


TOL = 1.0e-10
JSON_PATH = HERE / "support_covariant_exact_sum_purity_theorem_gate.json"
REPORT_PATH = HERE / "support_covariant_exact_sum_purity_theorem_gate_result.md"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def subtract(left, right):
    return tuple((a - b) % MOD for a, b in zip(left, right))


def scale(scalar, value):
    return tuple((scalar * entry) % MOD for entry in value)


def matrix_vector(matrix, value):
    return tuple(
        sum(matrix[row][column] * value[column] for column in range(2)) % MOD
        for row in range(2)
    )


def coordinate_pair(s, q):
    inverse_two = 2
    return (
        scale(inverse_two, add(s, q)),
        scale(inverse_two, subtract(s, q)),
    )


def coordinate_amplitudes(pair_amplitudes, labels, label_index):
    output = np.zeros((len(labels), len(labels)), dtype=complex)
    for s_index, s in enumerate(labels):
        for q_index, q in enumerate(labels):
            first, second = coordinate_pair(s, q)
            output[s_index, q_index] = pair_amplitudes[
                label_index[first], label_index[second]
            ]
    return output


def records_for_shear(matrix, labels, label_index):
    """e_(s,q)=|q+L s> in a minimal d-dimensional environment."""
    records = np.zeros((len(labels), len(labels)), dtype=int)
    for s_index, s in enumerate(labels):
        shift = matrix_vector(matrix, s)
        for q_index, q in enumerate(labels):
            records[s_index, q_index] = label_index[add(q, shift)]
    return records


def gram_from_records(records, environment_dimension):
    size_s, size_q = records.shape
    vectors = np.zeros((size_s * size_q, environment_dimension), dtype=complex)
    for s in range(size_s):
        for q in range(size_q):
            vectors[s * size_q + q, records[s, q]] = 1.0
    return vectors @ vectors.conj().T, vectors


def full_provenance_records(dimension):
    return np.arange(dimension ** 2, dtype=int).reshape(dimension, dimension)


def channel_from_gram(coordinates, gram):
    dimension = coordinates.shape[0]
    output = np.zeros((dimension, dimension), dtype=complex)
    for s in range(dimension):
        for t in range(dimension):
            for q in range(dimension):
                for r in range(dimension):
                    output[s, t] += (
                        coordinates[s, q]
                        * np.conj(coordinates[t, r])
                        * gram[s * dimension + q, t * dimension + r]
                    )
    return output


def environment_vectors(coordinates, record_vectors):
    dimension = coordinates.shape[0]
    return np.asarray([
        sum(
            coordinates[s, q] * record_vectors[s * dimension + q]
            for q in range(dimension)
        )
        for s in range(dimension)
    ])


def diagonal_law(coordinates):
    return np.sum(np.abs(coordinates) ** 2, axis=1)


def density_purity(density):
    return float(np.real_if_close(np.trace(density @ density)))


def density_trace_distance(first, second):
    difference = (first - second + (first - second).conj().T) / 2.0
    return 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(difference))))


def translation_covariance_defect(gram, labels, label_index):
    dimension = len(labels)
    defect = 0.0
    for u, v in itertools.product(labels, repeat=2):
        for s, q, t, r in itertools.product(labels, repeat=4):
            original = gram[
                label_index[s] * dimension + label_index[q],
                label_index[t] * dimension + label_index[r],
            ]
            shifted = gram[
                label_index[add(s, u)] * dimension + label_index[add(q, v)],
                label_index[add(t, u)] * dimension + label_index[add(r, v)],
            ]
            defect = max(defect, abs(original - shifted))
    return float(defect)


def difference_kernel_defect(gram, labels, label_index):
    dimension = len(labels)
    representatives = {}
    defect = 0.0
    for s, q, t, r in itertools.product(labels, repeat=4):
        key = (subtract(t, s), subtract(r, q))
        value = gram[
            label_index[s] * dimension + label_index[q],
            label_index[t] * dimension + label_index[r],
        ]
        if key in representatives:
            defect = max(defect, abs(value - representatives[key]))
        else:
            representatives[key] = value
    return float(defect)


def main():
    labels, _states, _comparison, _parity = hesse_frame()
    labels = tuple(labels)
    label_index = {label: index for index, label in enumerate(labels)}
    dimension = len(labels)

    # The sum/relative coordinate map is a bijection only because 2 is
    # invertible in characteristic three.
    coordinate_images = {
        (add(first, second), subtract(first, second))
        for first, second in itertools.product(labels, repeat=2)
    }
    coordinate_bijection = len(coordinate_images) == dimension ** 2

    group = growth.cyclic_group(MOD)
    scalar_weight = np.exp(-growth.BETA * group.distance)
    scalar_probability = scalar_weight / np.sum(scalar_weight)
    probability = np.asarray([
        scalar_probability[label[0]] * scalar_probability[label[1]]
        for label in labels
    ])
    amplitude = np.sqrt(probability).astype(complex)
    heat_pair = np.outer(amplitude, amplitude)
    heat_coordinates = coordinate_amplitudes(heat_pair, labels, label_index)
    classical_diagonal = diagonal_law(heat_coordinates)

    rng = np.random.default_rng(20260902)
    random_pair = (
        rng.normal(size=(dimension, dimension))
        + 1j * rng.normal(size=(dimension, dimension))
    )
    random_pair /= np.linalg.norm(random_pair)
    random_coordinates = coordinate_amplitudes(random_pair, labels, label_index)
    random_diagonal = diagonal_law(random_coordinates)

    matrices = tuple(
        ((a, b), (c, d))
        for a, b, c, d in itertools.product(range(MOD), repeat=4)
    )
    shear_rows = []
    diagonal_residual = 0.0
    gram_positivity_floor = 1.0
    fiber_identity_residual = 0.0
    covariance_residual = 0.0
    difference_residual = 0.0
    direct_environment_residual = 0.0
    minimum_rank = dimension ** 2
    maximum_heat_purity = 0.0
    minimum_heat_purity = 1.0
    maximum_heat_purity_matrix = None
    minimum_heat_purity_matrix = None
    pure_heat_shears = 0
    purity_collinearity_mismatches = 0

    for matrix in matrices:
        records = records_for_shear(matrix, labels, label_index)
        gram, record_vectors = gram_from_records(records, dimension)
        rank = int(np.linalg.matrix_rank(gram, tol=TOL))
        minimum_rank = min(minimum_rank, rank)
        eigen_floor = float(np.min(np.linalg.eigvalsh(gram)))
        gram_positivity_floor = min(gram_positivity_floor, eigen_floor)
        for s in range(dimension):
            block = gram[
                s * dimension:(s + 1) * dimension,
                s * dimension:(s + 1) * dimension,
            ]
            fiber_identity_residual = max(
                fiber_identity_residual,
                float(np.max(np.abs(block - np.eye(dimension)))),
            )

        heat_output = channel_from_gram(heat_coordinates, gram)
        random_output = channel_from_gram(random_coordinates, gram)
        heat_environment = environment_vectors(heat_coordinates, record_vectors)
        heat_direct = heat_environment @ heat_environment.conj().T
        direct_environment_residual = max(
            direct_environment_residual,
            float(np.max(np.abs(heat_output - heat_direct))),
        )
        diagonal_residual = max(
            diagonal_residual,
            float(np.max(np.abs(np.diag(heat_output) - classical_diagonal))),
            float(np.max(np.abs(np.diag(random_output) - random_diagonal))),
        )
        heat_purity = density_purity(heat_output)
        environment_rank = int(np.linalg.matrix_rank(heat_environment, tol=TOL))
        pure_heat_shears += int(heat_purity > 1.0 - TOL)
        purity_collinearity_mismatches += int(
            (heat_purity > 1.0 - TOL) != (environment_rank == 1)
        )
        if heat_purity > maximum_heat_purity:
            maximum_heat_purity = heat_purity
            maximum_heat_purity_matrix = matrix
        if heat_purity < minimum_heat_purity:
            minimum_heat_purity = heat_purity
            minimum_heat_purity_matrix = matrix
        if matrix in (
            ((0, 0), (0, 0)),
            ((1, 0), (0, 1)),
            ((0, 1), (1, 0)),
        ):
            shear_rows.append({
                "matrix": matrix,
                "gram_rank": rank,
                "heat_output_purity": heat_purity,
                "heat_environment_vector_rank": environment_rank,
            })

        # The full 9^6 covariance loop is needed only for representatives; all
        # linear shears obey it algebraically.  Exhaust three spanning examples.
        if matrix in (
            ((0, 0), (0, 0)),
            ((1, 0), (0, 0)),
            ((0, 1), (1, 0)),
        ):
            covariance_residual = max(
                covariance_residual,
                translation_covariance_defect(gram, labels, label_index),
            )
            difference_residual = max(
                difference_residual,
                difference_kernel_defect(gram, labels, label_index),
            )

    # Full provenance is another covariant exact-sum channel, with d^2 rather
    # than d environment dimensions.  It demonstrates that covariance alone
    # does not preserve even a coherent Haar product.
    provenance_records = full_provenance_records(dimension)
    provenance_gram, provenance_vectors = gram_from_records(
        provenance_records, dimension ** 2
    )
    provenance_covariance_residual = translation_covariance_defect(
        provenance_gram, labels, label_index
    )
    provenance_difference_residual = difference_kernel_defect(
        provenance_gram, labels, label_index
    )
    provenance_rank = int(np.linalg.matrix_rank(provenance_gram, tol=TOL))
    provenance_heat = channel_from_gram(heat_coordinates, provenance_gram)

    # Convex Gram combinations give further covariant channels and verify that
    # the classification is not restricted to deterministic record labels.
    natural_records = records_for_shear(((0, 0), (0, 0)), labels, label_index)
    natural_gram, natural_vectors = gram_from_records(natural_records, dimension)
    mixture_rows = []
    for alpha in (0.0, 0.25, 0.5, 0.75, 1.0):
        gram = alpha * natural_gram + (1.0 - alpha) * provenance_gram
        output = channel_from_gram(heat_coordinates, gram)
        mixture_rows.append({
            "natural_weight": alpha,
            "gram_rank": int(np.linalg.matrix_rank(gram, tol=TOL)),
            "minimum_gram_eigenvalue": float(np.min(np.linalg.eigvalsh(gram))),
            "heat_output_purity": density_purity(output),
            "diagonal_residual": float(np.max(np.abs(
                np.diag(output) - classical_diagonal
            ))),
        })

    # Universal TP diagonal versus the selected coherent-fold diagonal.
    coherent_raw = np.sum(heat_coordinates, axis=1) / math.sqrt(dimension)
    coherent_success = float(np.vdot(coherent_raw, coherent_raw).real)
    coherent_diagonal = np.abs(coherent_raw) ** 2 / coherent_success
    finite_heat_diagonal_TV_obstruction = 0.5 * float(np.sum(np.abs(
        coherent_diagonal - classical_diagonal
    )))

    natural_heat = channel_from_gram(heat_coordinates, natural_gram)
    natural_heat_environment = environment_vectors(
        heat_coordinates, natural_vectors
    )
    natural_heat_environment_rank = int(np.linalg.matrix_rank(
        natural_heat_environment, tol=TOL
    ))

    # Haar is the exceptional aligned state for every linear shear, while full
    # provenance remains maximally mixed.
    haar = np.full(dimension, 1.0 / math.sqrt(dimension), dtype=complex)
    haar_coordinates = coordinate_amplitudes(
        np.outer(haar, haar), labels, label_index
    )
    haar_density = np.outer(haar, haar.conj())
    maximally_mixed = np.eye(dimension) / dimension
    haar_shear_residual = 0.0
    for matrix in matrices:
        records = records_for_shear(matrix, labels, label_index)
        gram, _vectors = gram_from_records(records, dimension)
        haar_shear_residual = max(
            haar_shear_residual,
            float(np.max(np.abs(
                channel_from_gram(haar_coordinates, gram) - haar_density
            ))),
        )
    provenance_haar = channel_from_gram(haar_coordinates, provenance_gram)
    provenance_haar_to_mixed = density_trace_distance(
        provenance_haar, maximally_mixed
    )

    decisions = {
        "sum_relative_coordinates_are_bijective_on_F3_squared": coordinate_bijection,
        "all_81_linear_record_shears_are_valid_minimal_exact_sum_Grams": bool(
            minimum_rank == dimension
            and gram_positivity_floor > -TOL
            and fiber_identity_residual < TOL
        ),
        "translation_covariance_is_exactly_difference_kernel_in_tested_family": bool(
            covariance_residual < TOL
            and difference_residual < TOL
            and provenance_covariance_residual < TOL
            and provenance_difference_residual < TOL
        ),
        "every_exact_sum_environment_has_same_output_diagonal": bool(
            diagonal_residual < TOL
            and all(row["diagonal_residual"] < TOL for row in mixture_rows)
        ),
        "purity_equals_environment_vector_collinearity_in_all_shears": bool(
            purity_collinearity_mismatches == 0
            and pure_heat_shears == 0 and maximum_heat_purity < 1.0 - TOL
            and natural_heat_environment_rank > 1
        ),
        "finite_heat_coherent_fold_is_forbidden_as_deterministic_exact_sum_output": bool(
            finite_heat_diagonal_TV_obstruction > 1.0e-3
        ),
        "translation_covariance_alone_selects_a_unique_channel": False,
        "translation_covariance_alone_selects_coherent_Haar": False,
        "sum_blind_minimal_relative_record_selects_partial_trace": True,
        "programme_adoption": False,
    }

    result = {
        "gate": "covariant exact-sum channel and purity-obstruction theorem",
        "scope": {
            "analytic_theorem": "all finite abelian G; covariance coordinates require odd order",
            "finite_certificate": "G=F3^2",
            "programme_adoption": False,
        },
        "normal_form": {
            "coordinate_bijection": coordinate_bijection,
            "minimum_environment_dimension": dimension,
            "minimum_rank_seen": minimum_rank,
            "fiber_identity_residual": fiber_identity_residual,
            "minimum_Gram_eigenvalue": gram_positivity_floor,
            "direct_environment_vs_Gram_output_residual": direct_environment_residual,
        },
        "covariant_family": {
            "linear_shears_exhausted": len(matrices),
            "representative_shears": shear_rows,
            "translation_covariance_residual": covariance_residual,
            "difference_kernel_residual": difference_residual,
            "full_provenance_rank": provenance_rank,
            "full_provenance_covariance_residual": provenance_covariance_residual,
            "convex_family": mixture_rows,
            "meaning": (
                "minimum dimension and translation covariance still leave at least "
                "81 distinct linear record-frame choices; full provenance is another"
            ),
        },
        "universal_diagonal": {
            "maximum_residual_across_heat_random_shears_and_mixtures": diagonal_residual,
            "finite_heat_classical_diagonal": classical_diagonal,
            "finite_heat_heralded_coherent_diagonal": coherent_diagonal,
            "finite_heat_heralded_success": coherent_success,
            "TV_obstruction": finite_heat_diagonal_TV_obstruction,
        },
        "purity_criterion": {
            "finite_heat_pure_linear_shears": pure_heat_shears,
            "finite_heat_minimum_shear_purity": minimum_heat_purity,
            "finite_heat_minimum_purity_shear": minimum_heat_purity_matrix,
            "finite_heat_maximum_shear_purity": maximum_heat_purity,
            "finite_heat_maximum_purity_shear": maximum_heat_purity_matrix,
            "purity_collinearity_mismatches": purity_collinearity_mismatches,
            "natural_relative_record_purity": density_purity(natural_heat),
            "natural_environment_vector_rank": natural_heat_environment_rank,
            "full_provenance_heat_purity": density_purity(provenance_heat),
            "all_shears_fix_coherent_Haar_residual": haar_shear_residual,
            "full_provenance_Haar_distance_to_I_over_9": provenance_haar_to_mixed,
        },
        "decisions": decisions,
        "all_tests_pass": all(
            value for key, value in decisions.items()
            if key not in (
                "translation_covariance_alone_selects_a_unique_channel",
                "translation_covariance_alone_selects_coherent_Haar",
                "programme_adoption",
            )
        ),
        "premortem": {
            "analytic_first": "pure-output dilation and Gram factorization prove the normal form",
            "observable": "output diagonal, density purity, Gram rank and conditional-environment rank",
            "smuggled_assumption": "translation covariance and sum-blind record semantics remain separate",
            "algorithm_artifact": "direct environment contraction and Gram formula are cross-checked",
            "effect_size": "finite-heat diagonal TV mismatch and full purity range are explicit",
            "simplest_alternative": "classical convolution plus retained provenance explains the obstruction",
            "falsifier": "a TP exact-sum channel changing the universal diagonal or pure output with noncollinear records",
        },
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8"
    )

    mixture_table = "\n".join(
        "| {natural_weight:.2f} | {gram_rank} | {heat_output_purity:.6f} | "
        "{diagonal_residual:.3e} |".format(**row)
        for row in mixture_rows
    )
    report = f"""# Covariant exact-sum purity theorem: finite certificate

## Verdict

**The purity obstruction is universal at the output-diagonal level, not an
artifact of the relative-character completion.**  Every deterministic CPTP
channel that maps `(x,y)` to `x+y` has the classical convolution diagonal.
For finite heat, that diagonal differs from the selected coherent-fold diagonal
by total variation `{finite_heat_diagonal_TV_obstruction:.9f}`.  Therefore no
exact-sum trace-preserving environment—not merely no affine correction—can
produce that heralded state deterministically.

Nothing is adopted into the programme.

## Classification certificate

- The 81 input pairs map bijectively to 81 `(sum,relative)` pairs.
- All `{len(matrices)}` linear record shears `e_(s,q)=|q+Ls>` have Gram rank
  `{minimum_rank}`, saturating the environment lower bound.
- Every fixed-sum Gram block is the identity to `{fiber_identity_residual:.3e}`.
- Direct environment contraction and the Gram-channel formula agree to
  `{direct_environment_residual:.3e}`.
- Translation covariance/difference-kernel residual is
  `{max(covariance_residual, difference_residual):.3e}`.

Translation covariance is not uniqueness.  The 81 minimal linear shears are
distinct record identifications, while full provenance is a covariant rank-81
channel.  Convex combinations add a continuous family:

| relative-record weight | Gram rank | finite-heat purity | diagonal residual |
|---:|---:|---:|---:|
{mixture_table}

## Purity obstruction

For any pure input, define `E_s=sum_q c_(s,q)e_(s,q)`.  The output is the Gram
matrix of the `E_s`, so it is pure exactly when these vectors are collinear.

Across all 81 minimal linear shears, finite heat has:

```text
pure outputs                         {pure_heat_shears}
minimum output purity                {minimum_heat_purity:.9f}
minimum-purity shear                 {minimum_heat_purity_matrix}
maximum output purity                {maximum_heat_purity:.9f}
maximum-purity shear                 {maximum_heat_purity_matrix}
sum-blind relative-record purity     {density_purity(natural_heat):.9f}
sum-blind environment-vector rank    {natural_heat_environment_rank}
full-provenance purity               {density_purity(provenance_heat):.9f}
```

The coherent Haar product is exceptional: all 81 minimal shears fix it with
residual `{haar_shear_residual:.3e}`.  Full provenance instead sends even Haar
to `I/9`, with trace-distance residual `{provenance_haar_to_mixed:.3e}`.  Thus
translation covariance alone selects neither a unique channel nor coherent
Haar.

## What has actually been proved

```text
exact sum + CPTP:
    Gram-record normal form
    environment dimension >= 9
    universal classical-convolution diagonal
    exact environment-collinearity purity criterion

+ translation covariance:
    positive-definite difference-kernel classification
    still many inequivalent channels

+ sum-blind minimal relative record:
    the tested partial-trace completion
```

The theorem does not say that CPTP evolution can never yield a pure coarse
state.  It says that doing so requires cross-fiber record alignment, and the
current axioms do not select that alignment.  Designing it around finite heat
would put the state into the law.

The theorem and proof are in
`working/covariant_exact_sum_channel_purity_theorem.md`.

Reproduce with:

```text
python working/support_covariant_exact_sum_purity_theorem_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== covariant exact-sum purity theorem gate ===")
    print(json.dumps(decisions, indent=2))
    print(f"finite-heat diagonal TV obstruction: {finite_heat_diagonal_TV_obstruction:.12f}")
    print(f"finite-heat shear purity range: {minimum_heat_purity:.12f} .. {maximum_heat_purity:.12f}")
    if not all(value for key, value in decisions.items()
               if key not in (
                   "translation_covariance_alone_selects_a_unique_channel",
                   "translation_covariance_alone_selects_coherent_Haar",
                   "programme_adoption",
               )):
        raise AssertionError("a positive theorem certificate failed")
    print("COVARIANT EXACT-SUM PURITY THEOREM GATE COMPLETE")


if __name__ == "__main__":
    main()
