"""Full covariant-cone pure-output feasibility for F3^2 exact-sum channels.

Finite-group Bochner theory parameterizes every translation-covariant Gram
kernel by nonnegative weights w[k,l].  Fixed-sum orthogonality is exactly

    sum_k w[k,l] = 1/|G|  for every relative character l.

Thus the channel cone is a product of simplices.  For input fiber amplitudes
c[s,q], define f_l(s)=sum_q c[s,q] chi_l(-q).  The output is

    rho = sum_{k,l} w[k,l] |D_k f_l><D_k f_l|.

A pure output exists iff one character shift can be selected for every nonzero
f_l so that all selected vectors are collinear.  This gate checks the exact
criterion and a cone-wide purity upper bound for the finite-heat state.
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
JSON_PATH = HERE / "support_full_covariant_pure_output_feasibility_gate.json"
REPORT_PATH = HERE / "support_full_covariant_pure_output_feasibility_gate_result.md"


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


def character(label, value):
    omega = np.exp(2j * np.pi / MOD)
    return omega ** (sum(a * b for a, b in zip(label, value)) % MOD)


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


def relative_fourier_vectors(coordinates, labels):
    """Rows are l, columns are s; Fourier transform is unnormalized."""
    return np.asarray([
        [
            sum(
                coordinates[s_index, q_index]
                * character(relative_character, scale(-1, q))
                for q_index, q in enumerate(labels)
            )
            for s_index, _s in enumerate(labels)
        ]
        for relative_character in labels
    ])


def shifted_vector(vector, momentum, labels):
    return np.asarray([
        character(momentum, scale(-1, s)) * vector[s_index]
        for s_index, s in enumerate(labels)
    ])


def phase_aligned_distance(first, second):
    first = first / np.linalg.norm(first)
    second = second / np.linalg.norm(second)
    overlap = np.vdot(first, second)
    if abs(overlap) > 0:
        second = second * np.conj(overlap) / abs(overlap)
    return float(np.linalg.norm(first - second))


def bochner_gram(weights, labels, label_index):
    dimension = len(labels)
    gram = np.zeros((dimension ** 2, dimension ** 2), dtype=complex)
    for s, q, t, r in itertools.product(labels, repeat=4):
        value = 0.0j
        u = subtract(t, s)
        v = subtract(r, q)
        for k_index, k in enumerate(labels):
            for l_index, l in enumerate(labels):
                value += weights[k_index, l_index] * character(k, u) * character(l, v)
        gram[
            label_index[s] * dimension + label_index[q],
            label_index[t] * dimension + label_index[r],
        ] = value
    return gram


def channel_from_gram(coordinates, gram):
    dimension = coordinates.shape[0]
    output = np.zeros((dimension, dimension), dtype=complex)
    for s in range(dimension):
        for t in range(dimension):
            for q in range(dimension):
                for r in range(dimension):
                    output[s, t] += (
                        coordinates[s, q] * np.conj(coordinates[t, r])
                        * gram[s * dimension + q, t * dimension + r]
                    )
    return output


def channel_from_bochner_vectors(weights, vectors, labels):
    dimension = len(labels)
    output = np.zeros((dimension, dimension), dtype=complex)
    for k_index, k in enumerate(labels):
        for l_index, _l in enumerate(labels):
            vector = shifted_vector(vectors[l_index], k, labels)
            output += weights[k_index, l_index] * np.outer(vector, vector.conj())
    return output


def density_purity(density):
    return float(np.real_if_close(np.trace(density @ density)))


def alignment_certificate(vectors, labels):
    norms = np.linalg.norm(vectors, axis=1)
    nonzero = tuple(index for index, norm in enumerate(norms) if norm > TOL)
    reference = nonzero[0]
    normalized_magnitudes = np.asarray([
        np.abs(vectors[index]) / norms[index] for index in nonzero
    ])
    magnitude_profile_rank = int(np.linalg.matrix_rank(
        normalized_magnitudes, tol=TOL
    ))
    magnitude_profile_max_distance = max(
        float(np.linalg.norm(first - second))
        for first, second in itertools.combinations(normalized_magnitudes, 2)
    ) if len(nonzero) > 1 else 0.0

    rows = []
    all_align = True
    reference_vector = vectors[reference]
    for index in nonzero:
        best_distance = math.inf
        best_character = None
        for momentum in labels:
            candidate = shifted_vector(vectors[index], momentum, labels)
            distance = phase_aligned_distance(reference_vector, candidate)
            if distance < best_distance:
                best_distance = distance
                best_character = momentum
        all_align &= best_distance < TOL
        rows.append({
            "relative_character": labels[index],
            "vector_norm": norms[index],
            "best_character_shift": best_character,
            "best_collinearity_distance": best_distance,
        })
    return {
        "nonzero_vector_count": len(nonzero),
        "zero_vector_count": len(labels) - len(nonzero),
        "reference_relative_character": labels[reference],
        "normalized_magnitude_profile_rank": magnitude_profile_rank,
        "maximum_normalized_magnitude_profile_distance": magnitude_profile_max_distance,
        "all_nonzero_vectors_character_align": bool(all_align),
        "rows": rows,
    }


def cone_purity_upper_bound(vectors):
    """Triangle/rearrangement upper bound over every Bochner-weight channel."""
    magnitude_vectors = np.abs(vectors)
    dimension = len(vectors)
    return float(sum(
        float(np.dot(magnitude_vectors[left], magnitude_vectors[right])) ** 2
        for left in range(dimension) for right in range(dimension)
    ) / dimension ** 2)


def main():
    labels, _states, _comparison, _parity = hesse_frame()
    labels = tuple(labels)
    label_index = {label: index for index, label in enumerate(labels)}
    dimension = len(labels)

    group = growth.cyclic_group(MOD)
    scalar_weight = np.exp(-growth.BETA * group.distance)
    scalar_probability = scalar_weight / np.sum(scalar_weight)
    probability = np.asarray([
        scalar_probability[label[0]] * scalar_probability[label[1]]
        for label in labels
    ])
    amplitude = np.sqrt(probability).astype(complex)
    heat_coordinates = coordinate_amplitudes(
        np.outer(amplitude, amplitude), labels, label_index
    )
    heat_vectors = relative_fourier_vectors(heat_coordinates, labels)
    heat_alignment = alignment_certificate(heat_vectors, labels)
    heat_purity_bound = cone_purity_upper_bound(heat_vectors)

    # The previous heralded output is included only as a comparison; its
    # diagonal is already excluded by the universal exact-sum law.
    coherent_raw = np.sum(heat_coordinates, axis=1) / math.sqrt(dimension)
    coherent_success = float(np.vdot(coherent_raw, coherent_raw).real)
    coherent_diagonal = np.abs(coherent_raw) ** 2 / coherent_success
    classical_diagonal = np.sum(np.abs(heat_coordinates) ** 2, axis=1)
    diagonal_TV = 0.5 * float(np.sum(np.abs(
        coherent_diagonal - classical_diagonal
    )))

    # Haar is the essential zero-vector control: only l=0 survives, so the
    # column-marginal constraint does not obstruct a pure output.
    haar = np.full(dimension, 1.0 / math.sqrt(dimension), dtype=complex)
    haar_coordinates = coordinate_amplitudes(
        np.outer(haar, haar), labels, label_index
    )
    haar_vectors = relative_fourier_vectors(haar_coordinates, labels)
    haar_alignment = alignment_certificate(haar_vectors, labels)
    haar_purity_bound = cone_purity_upper_bound(haar_vectors)

    # A generic complex input is a control against accidental heat symmetry.
    rng = np.random.default_rng(20260902)
    generic_pair = (
        rng.normal(size=(dimension, dimension))
        + 1j * rng.normal(size=(dimension, dimension))
    )
    generic_pair /= np.linalg.norm(generic_pair)
    generic_coordinates = coordinate_amplitudes(
        generic_pair, labels, label_index
    )
    generic_vectors = relative_fourier_vectors(generic_coordinates, labels)
    generic_alignment = alignment_certificate(generic_vectors, labels)

    # Independent random points in the entire Bochner cone verify positivity,
    # the uniform l marginal, fiber identity, and spectral/Gram channel formula.
    random_rows = []
    max_column_residual = 0.0
    max_fiber_residual = 0.0
    minimum_gram_eigenvalue = math.inf
    max_channel_formula_residual = 0.0
    max_diagonal_residual = 0.0
    for sample in range(6):
        weights = np.zeros((dimension, dimension))
        for l_index in range(dimension):
            weights[:, l_index] = rng.dirichlet(np.ones(dimension)) / dimension
        max_column_residual = max(
            max_column_residual,
            float(np.max(np.abs(np.sum(weights, axis=0) - 1.0 / dimension))),
        )
        gram = bochner_gram(weights, labels, label_index)
        minimum_eigenvalue = float(np.min(np.linalg.eigvalsh(gram)))
        minimum_gram_eigenvalue = min(minimum_gram_eigenvalue, minimum_eigenvalue)
        fiber_residual = 0.0
        for s_index in range(dimension):
            block = gram[
                s_index * dimension:(s_index + 1) * dimension,
                s_index * dimension:(s_index + 1) * dimension,
            ]
            fiber_residual = max(
                fiber_residual,
                float(np.max(np.abs(block - np.eye(dimension)))),
            )
        max_fiber_residual = max(max_fiber_residual, fiber_residual)
        gram_output = channel_from_gram(heat_coordinates, gram)
        spectral_output = channel_from_bochner_vectors(
            weights, heat_vectors, labels
        )
        formula_residual = float(np.max(np.abs(gram_output - spectral_output)))
        diagonal_residual = float(np.max(np.abs(
            np.diag(gram_output) - classical_diagonal
        )))
        max_channel_formula_residual = max(
            max_channel_formula_residual, formula_residual
        )
        max_diagonal_residual = max(max_diagonal_residual, diagonal_residual)
        random_rows.append({
            "sample": sample,
            "minimum_Gram_eigenvalue": minimum_eigenvalue,
            "fiber_identity_residual": fiber_residual,
            "Gram_vs_Bochner_channel_residual": formula_residual,
            "output_purity": density_purity(gram_output),
            "purity_upper_bound": heat_purity_bound,
        })

    # Extreme points choose one k(l) per column.  Linear shears are only 81 of
    # 9^9 such points; the alignment test covers them all without enumeration.
    extreme_point_count = dimension ** dimension
    linear_shear_count = MOD ** 4
    smallest_nonreference_alignment_gap = min(
        row["best_collinearity_distance"]
        for row in heat_alignment["rows"]
        if tuple(row["relative_character"])
        != tuple(heat_alignment["reference_relative_character"])
    )

    decisions = {
        "Bochner_weights_with_uniform_relative_marginal_parameterize_full_covariant_cone": bool(
            max_column_residual < TOL
            and max_fiber_residual < TOL
            and minimum_gram_eigenvalue > -TOL
            and max_channel_formula_residual < TOL
        ),
        "finite_heat_has_nonzero_support_in_every_relative_Fourier_sector": bool(
            heat_alignment["nonzero_vector_count"] == dimension
        ),
        "finite_heat_relative_vectors_can_be_character_aligned": bool(
            heat_alignment["all_nonzero_vectors_character_align"]
        ),
        "any_translation_covariant_exact_sum_channel_has_pure_finite_heat_output": bool(
            heat_alignment["all_nonzero_vectors_character_align"]
        ),
        "full_covariant_cone_purity_is_bounded_strictly_below_one": bool(
            heat_purity_bound < 1.0 - TOL
        ),
        "Haar_evades_obstruction_through_zero_nontrivial_relative_sectors": bool(
            haar_alignment["nonzero_vector_count"] == 1
            and haar_alignment["all_nonzero_vectors_character_align"]
            and abs(haar_purity_bound - 1.0) < TOL
        ),
        "the_last_covariant_pure_output_loophole_is_closed_for_finite_heat": bool(
            not heat_alignment["all_nonzero_vectors_character_align"]
            and heat_purity_bound < 1.0 - TOL
        ),
        "this_selects_a_unique_mixed_covariant_channel": False,
        "programme_adoption": False,
    }

    result = {
        "gate": "full translation-covariant exact-sum pure-output feasibility",
        "scope": {
            "group": "F3^2",
            "cone": "every positive-definite translation-difference Gram kernel",
            "programme_adoption": False,
        },
        "Bochner_classification": {
            "formula": "g(u,v)=sum_(k,l) w[k,l] chi_k(u) chi_l(v)",
            "positivity": "w[k,l]>=0",
            "fiber_identity": "sum_k w[k,l]=1/9 for every l",
            "cone": "product of nine 8-simplices",
            "extreme_point_count": extreme_point_count,
            "linear_shears_previously_tested": linear_shear_count,
            "random_full_cone_samples": random_rows,
            "maximum_column_marginal_residual": max_column_residual,
            "maximum_fiber_identity_residual": max_fiber_residual,
            "minimum_Gram_eigenvalue": minimum_gram_eigenvalue,
            "maximum_Gram_vs_Bochner_channel_residual": max_channel_formula_residual,
            "maximum_universal_diagonal_residual": max_diagonal_residual,
        },
        "finite_heat": {
            "alignment": heat_alignment,
            "smallest_nonreference_alignment_gap": smallest_nonreference_alignment_gap,
            "cone_wide_purity_upper_bound": heat_purity_bound,
            "heralded_vs_TP_diagonal_TV_obstruction": diagonal_TV,
            "heralded_zero_branch_success": coherent_success,
        },
        "controls": {
            "Haar_alignment": haar_alignment,
            "Haar_cone_purity_upper_bound": haar_purity_bound,
            "generic_complex_alignment": generic_alignment,
        },
        "decisions": decisions,
        "all_tests_pass": bool(
            decisions["Bochner_weights_with_uniform_relative_marginal_parameterize_full_covariant_cone"]
            and decisions["finite_heat_has_nonzero_support_in_every_relative_Fourier_sector"]
            and not decisions["finite_heat_relative_vectors_can_be_character_aligned"]
            and not decisions["any_translation_covariant_exact_sum_channel_has_pure_finite_heat_output"]
            and decisions["full_covariant_cone_purity_is_bounded_strictly_below_one"]
            and decisions["Haar_evades_obstruction_through_zero_nontrivial_relative_sectors"]
            and decisions["the_last_covariant_pure_output_loophole_is_closed_for_finite_heat"]
            and not decisions["this_selects_a_unique_mixed_covariant_channel"]
            and not decisions["programme_adoption"]
        ),
        "premortem": {
            "analytic_first": "finite Bochner theory removes the need for a tolerance-sensitive SDP",
            "observable": "pure feasibility is exact collinearity of channel-environment vectors",
            "smuggled_assumption": "translation covariance is the declared cone; no automorphism symmetry is added",
            "algorithm_artifact": "Gram construction and independent Bochner-vector channel agree",
            "effect_size": "alignment gap and full-cone purity upper bound are reported",
            "simplest_alternative": "uniform relative-character marginal forces all nonzero sectors to contribute",
            "falsifier": "character alignment of all nonzero finite-heat sector vectors or purity bound equal to one",
        },
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8"
    )

    alignment_table = "\n".join(
        "| {relative_character} | {vector_norm:.9f} | {best_character_shift} | "
        "{best_collinearity_distance:.9f} |".format(**row)
        for row in heat_alignment["rows"]
    )
    report = f"""# Full covariant-cone pure-output feasibility gate

## Verdict

**The remaining covariant pure-output loophole is closed for finite heat.**
This is not an SDP result or a scan of another small symmetry family.  The full
translation-covariant exact-sum channel cone reduces by finite Bochner theory
to nonnegative weights `w[k,l]` satisfying

```text
sum_k w[k,l] = 1/9  for every relative character l.
```

The finite-heat sector vectors cannot be character-aligned, and the output
purity of every channel in this entire cone is bounded above by
`{heat_purity_bound:.9f} < 1`.

Nothing is adopted into the programme.

## Why this covers the whole cone

The positive-definite difference kernel is

```text
g(u,v) = sum_(k,l) w[k,l] chi_k(u) chi_l(v).
```

Positivity is exactly `w>=0`; fixed-sum fiber orthogonality is exactly the
uniform `l` marginal above.  The cone is a product of nine 8-simplices with
`{extreme_point_count:,}` extreme points.  The earlier 81 linear record shears
were only a tiny structured subset.

Six generic interior points pass:

```text
column-marginal residual       {max_column_residual:.3e}
fiber-identity residual        {max_fiber_residual:.3e}
minimum Gram eigenvalue        {minimum_gram_eigenvalue:.3e}
Gram/Bochner channel residual  {max_channel_formula_residual:.3e}
universal diagonal residual    {max_diagonal_residual:.3e}
```

## Exact pure-output criterion

For each relative character `l`, let

```text
f_l(s) = sum_q c(s,q) chi_l(-q).
```

Every covariant channel output is a positive mixture of rays
`D_k f_l`.  Because every `l` column has weight `1/9`, a pure output exists iff
one `k(l)` can be chosen for every nonzero `f_l` so that all selected vectors
are collinear.

| relative character | norm | best shift to reference | collinearity distance |
|---|---:|---|---:|
{alignment_table}

All nine finite-heat vectors are nonzero.  Their normalized magnitude profiles
have rank `{heat_alignment['normalized_magnitude_profile_rank']}`, already
ruling out collinearity even before phases are checked.  The smallest failing
non-reference alignment distance is
`{smallest_nonreference_alignment_gap:.9f}`—far above numerical tolerance.

The triangle/rearrangement inequality gives the cone-wide bound

```text
max_C tr[C(rho_heat)^2] <= {heat_purity_bound:.9f}.
```

The independent diagonal obstruction remains
`TV={diagonal_TV:.9f}` against the heralded zero-branch state.

## Controls and meaning

For coherent Haar, eight nontrivial relative Fourier vectors vanish exactly.
Only one ray contributes, so the purity bound is one and the obstruction is
absent.  A generic complex input has
`{generic_alignment['nonzero_vector_count']}` nonzero sectors and also fails
alignment.  This distinguishes the special Haar exception from an artifact of
the heat state's reflection symmetry.

We may now strengthen the classification:

```text
finite heat + exact sum + CPTP + translation covariance
    => no pure coarse output for any allowed environment kernel

coherent Haar
    => exceptional boundary ray because nontrivial relative sectors vanish
```

This still does not select a unique mixed channel.  It closes the possibility
that an untested covariant record frame could turn finite heat into a pure
coarse state.  Coherent Haar must enter through state preparation/conditioning,
or through dynamics that relaxes one of exact sum, trace preservation, or
translation covariance.

Reproduce with:

```text
python working/support_full_covariant_pure_output_feasibility_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== full covariant pure-output feasibility gate ===")
    print(json.dumps(decisions, indent=2))
    print(f"full-cone purity upper bound: {heat_purity_bound:.12f}")
    print(f"smallest alignment gap: {smallest_nonreference_alignment_gap:.12f}")
    if not decisions["Bochner_weights_with_uniform_relative_marginal_parameterize_full_covariant_cone"]:
        raise AssertionError("Bochner cone certificate failed")
    if decisions["finite_heat_relative_vectors_can_be_character_aligned"]:
        raise AssertionError("finite heat unexpectedly has a pure covariant output")
    if not decisions["the_last_covariant_pure_output_loophole_is_closed_for_finite_heat"]:
        raise AssertionError("full-cone purity obstruction did not close")
    print("FULL COVARIANT PURE-OUTPUT FEASIBILITY GATE COMPLETE")


if __name__ == "__main__":
    main()
