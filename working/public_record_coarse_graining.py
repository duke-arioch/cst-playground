"""Public-record-aware coarse-graining gate for the minimal marked CST model.

Three logically different operations are kept separate:

1. lossless composition, which retains the present-link count r and total
   F_3^2 mark H;
2. the established post-induced CSG renormalization t_k -> t_k+t_(k+1);
3. lossy series/parallel quotients back to a single effective link.

Only the first two are used as canonical consistency tests.  The last pair are
controls showing how a chosen public read can manufacture endpoint fixed
points.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
LABELS = tuple(product(range(MOD), repeat=2))
ZERO = (0, 0)


def add(left, right):
    return tuple((left[i] + right[i]) % MOD for i in range(2))


def convolve(first, second):
    result = {label: Fraction(0) for label in LABELS}
    for left, p_left in first.items():
        for right, p_right in second.items():
            result[add(left, right)] += p_left * p_right
    return result


def convolution_power(distribution, exponent):
    result = {label: Fraction(label == ZERO) for label in LABELS}
    for _ in range(exponent):
        result = convolve(result, distribution)
    return result


def mark_law(theta):
    return {
        label: theta if label == ZERO else (1 - theta) / 8
        for label in LABELS
    }


def one_slot_outcomes(p, theta):
    outcomes = [(0, ZERO, 1 - p)]
    outcomes.extend((1, label, p * probability)
                    for label, probability in mark_law(theta).items())
    return tuple(outcomes)


def lossless_block_by_paths(n, p, theta):
    """Dynamic-programming composition of (present count, total mark)."""
    distribution = {(0, ZERO): Fraction(1)}
    for _ in range(n):
        updated = {}
        for (count, total), old_probability in distribution.items():
            for present, label, probability in one_slot_outcomes(p, theta):
                key = (count + present, add(total, label))
                updated[key] = updated.get(key, Fraction(0)) + old_probability * probability
        distribution = updated
    return distribution


def lossless_block_formula(n, p, theta):
    law = mark_law(theta)
    result = {(0, ZERO): (1 - p) ** n}
    for count in range(1, n + 1):
        mark_sum = convolution_power(law, count)
        count_probability = Fraction(comb(n, count)) * p**count * (1 - p)**(n - count)
        for label, probability in mark_sum.items():
            result[(count, label)] = count_probability * probability
    return result


def compose_blocks(first, second):
    result = {}
    for (r, h), p_first in first.items():
        for (s, k), p_second in second.items():
            key = (r + s, add(h, k))
            result[key] = result.get(key, Fraction(0)) + p_first * p_second
    return result


def maximum_exact_difference(first, second):
    keys = set(first) | set(second)
    return max((abs(first.get(key, 0) - second.get(key, 0)) for key in keys),
               default=Fraction(0))


def marginal_total_mark(distribution):
    result = {label: Fraction(0) for label in LABELS}
    for (_count, label), probability in distribution.items():
        result[label] += probability
    return result


def compressed_one_slot(p, theta):
    q = p * (1 - theta)
    return {
        label: 1 - q if label == ZERO else q / 8
        for label in LABELS
    }


def sl_2_3():
    return tuple(
        ((a, b), (c, d))
        for a, b, c, d in product(range(MOD), repeat=4)
        if (a * d - b * c) % MOD == 1
    )


def act(matrix, label):
    return (
        (matrix[0][0] * label[0] + matrix[0][1] * label[1]) % MOD,
        (matrix[1][0] * label[0] + matrix[1][1] * label[1]) % MOD,
    )


def covariance_mismatches(distribution):
    mismatches = 0
    for matrix in sl_2_3():
        for (count, label), probability in distribution.items():
            if distribution[(count, act(matrix, label))] != probability:
                mismatches += 1
    return mismatches


def recover_parameters(distribution, n):
    expected_count = sum(Fraction(count) * probability
                         for (count, _label), probability in distribution.items())
    p = expected_count / n
    count_one_mass = sum(probability
                         for (count, _label), probability in distribution.items()
                         if count == 1)
    zero_one_mass = distribution[(1, ZERO)]
    theta = zero_one_mass / count_one_mass
    return p, theta


def cosmic_transform(sequence, post_size):
    """M^N t_k = sum_l binom(N,l)t_(k+l)."""
    usable = len(sequence) - post_size
    return tuple(
        sum(Fraction(comb(post_size, ell)) * sequence[k + ell]
            for ell in range(post_size + 1))
        for k in range(usable)
    )


def transitive_percolation_cosmic_audit(odds, max_k=8, max_post=6):
    sequence = tuple(odds**k for k in range(max_k + max_post + 1))
    maximum = Fraction(0)
    scale_checks = []
    for post_size in range(1, max_post + 1):
        transformed = cosmic_transform(sequence, post_size)
        normalized = tuple(value / transformed[0] for value in transformed[:max_k + 1])
        target = tuple(odds**k for k in range(max_k + 1))
        maximum = max(maximum, max(abs(left - right)
                                   for left, right in zip(normalized, target)))
        scale_checks.append(transformed[0])
    return maximum, tuple(scale_checks)


def mark_convolution_zero(theta):
    return theta**2 + (1 - theta)**2 / 8


def series_map(p, theta):
    """A coarse path exists only when both fine links exist."""
    return p**2, mark_convolution_zero(theta)


def parallel_map(p, theta):
    """A coarse relation exists when either fine relation exists."""
    new_p = 2 * p - p**2
    if new_p == 0:
        return new_p, theta
    zero_mass = 2 * p * (1 - p) * theta + p**2 * mark_convolution_zero(theta)
    return new_p, zero_mass / new_p


def self_dual_mixture_map(p, theta):
    """Equal stochastic mixture of the series and parallel public reads."""
    series_p, series_theta = series_map(p, theta)
    parallel_p, parallel_theta = parallel_map(p, theta)
    new_p = (series_p + parallel_p) / 2
    if new_p == 0:
        return new_p, theta
    zero_mass = (series_p * series_theta + parallel_p * parallel_theta) / 2
    return new_p, zero_mass / new_p


def fraction_string(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def main():
    p = Fraction(2, 5)
    theta = Fraction(1, 3)

    exact_formula_residual = Fraction(0)
    associativity_residual = Fraction(0)
    archive_compression_residual = Fraction(0)
    covariance_errors = 0
    outcome_counts = {}
    recovery = {}
    for n in range(1, 7):
        by_paths = lossless_block_by_paths(n, p, theta)
        by_formula = lossless_block_formula(n, p, theta)
        exact_formula_residual = max(
            exact_formula_residual,
            maximum_exact_difference(by_paths, by_formula),
        )
        covariance_errors += covariance_mismatches(by_paths)
        outcome_counts[n] = len(by_paths)
        recovered_p, recovered_theta = recover_parameters(by_paths, n)
        recovery[n] = (recovered_p, recovered_theta)
        archive_compression_residual = max(
            archive_compression_residual,
            maximum_exact_difference(
                marginal_total_mark(by_paths),
                convolution_power(compressed_one_slot(p, theta), n),
            ),
        )

    for left_size in range(1, 4):
        for right_size in range(1, 4):
            combined = compose_blocks(
                lossless_block_formula(left_size, p, theta),
                lossless_block_formula(right_size, p, theta),
            )
            target = lossless_block_formula(left_size + right_size, p, theta)
            associativity_residual = max(
                associativity_residual,
                maximum_exact_difference(combined, target),
            )

    odds = p / (1 - p)
    cosmic_residual, cosmic_scales = transitive_percolation_cosmic_audit(odds)

    # A non-extremal moment mixture is changed by the same cosmic map.
    s1, s2 = Fraction(1, 3), Fraction(3, 2)
    mixture = tuple((s1**k + s2**k) / 2 for k in range(11))
    mixture_after = cosmic_transform(mixture, 1)
    mixture_normalized = tuple(value / mixture_after[0] for value in mixture_after)
    mixture_change = max(abs(mixture_normalized[k] - mixture[k]) for k in range(9))

    uniform_theta = Fraction(1, 9)
    zero_theta = Fraction(1)
    primitive_fixed = (Fraction(1), uniform_theta)
    series_primitive = series_map(*primitive_fixed)
    parallel_primitive = parallel_map(*primitive_fixed)
    archive_q_at_primitive = primitive_fixed[0] * (1 - primitive_fixed[1])

    self_dual_controls = {}
    for control_p in (Fraction(1, 5), Fraction(2, 5), Fraction(4, 5)):
        self_dual_controls[fraction_string(control_p)] = self_dual_mixture_map(
            control_p, uniform_theta
        )

    result = {
        "experiment": "canonical public-record-aware coarse-graining gate",
        "microscopic_control": {
            "p": fraction_string(p),
            "theta": fraction_string(theta),
            "odds_t": fraction_string(odds),
        },
        "lossless_outcome_resolved_composition": {
            "coarse_record": "(r,H): present-link count and total F_3^2 mark",
            "probability_formula": (
                "binom(n,r)(1-p)^(n-r)p^r kappa_theta^(*r)(H)"
            ),
            "exact_path_formula_residual": fraction_string(exact_formula_residual),
            "associativity_residual": fraction_string(associativity_residual),
            "SL_2_3_covariance_mismatches": covariance_errors,
            "public_outcome_counts_by_block_size": outcome_counts,
            "expected_count_formula": "E[r]/n=p",
            "one_link_zero_formula": "P(H=0|r=1)=theta",
            "recovered_parameters": {
                str(n): [fraction_string(values[0]), fraction_string(values[1])]
                for n, values in recovery.items()
            },
            "hidden_M9_compression_residual": fraction_string(archive_compression_residual),
            "hidden_total_mark_support": 9,
            "selector_rank_on_p_theta": 0,
            "parameter_identifiability_rank": 2,
            "closure_verdict": (
                "exactly associative, but the public alphabet grows as 1+9n; "
                "there is no canonical return to one effective link"
            ),
        },
        "post_induced_CSG_cosmic_RG": {
            "map": "M^N t_k = sum_(l=0)^N binom(N,l)t_(k+l)",
            "transitive_percolation": "t_k=t^k",
            "projective_scale_factors_N_1_to_6": [fraction_string(x) for x in cosmic_scales],
            "normalized_fixed_line_residual": fraction_string(cosmic_residual),
            "p_after": "p",
            "theta_after": "theta",
            "selector_rank_on_p_theta": 0,
            "nonextremal_moment_mixture_change": fraction_string(mixture_change),
            "interpretation": (
                "the canonical CST map selects the transitive-percolation form "
                "but leaves its p coordinate, and the iid mark law, unchanged"
            ),
        },
        "lossy_single_link_quotient_controls": {
            "mark_zero_convolution": "F(theta)=theta^2+(1-theta)^2/8",
            "mark_fixed_polynomial": "F(theta)-theta=(theta-1)(9theta-1)/8",
            "series": {
                "map": "p'=p^2, theta'=F(theta)",
                "presence_fixed_polynomial": "p(p-1)",
            },
            "parallel": {
                "map": (
                    "p'=2p-p^2; theta'=[2p(1-p)theta+p^2F(theta)]/p'"
                ),
                "presence_fixed_polynomial": "p(1-p)",
            },
            "common_primitive_fixed_point": ["1", "1/9"],
            "common_primitive_series_residual": [
                fraction_string(series_primitive[0] - primitive_fixed[0]),
                fraction_string(series_primitive[1] - primitive_fixed[1]),
            ],
            "common_primitive_parallel_residual": [
                fraction_string(parallel_primitive[0] - primitive_fixed[0]),
                fraction_string(parallel_primitive[1] - primitive_fixed[1]),
            ],
            "archive_q_at_common_primitive": fraction_string(archive_q_at_primitive),
            "physical_warning": (
                "series drives p to 0 and parallel drives p to 1; their shared "
                "nonmixing/dense endpoints are quotient artifacts, not an interior CST selector"
            ),
            "equal_series_parallel_mixture": {
                "map": "p'=p; theta'=(1-p)theta+pF(theta)",
                "uniform_mark_fixed_controls": {
                    key: [fraction_string(value[0]), fraction_string(value[1])]
                    for key, value in self_dual_controls.items()
                },
                "selector_result": "theta=1/9 on the primitive branch; p remains free",
                "assumption_cost": "equal stochastic weighting of two inequivalent causal quotients",
            },
        },
        "decision": {
            "second_selector_found": False,
            "canonical_fixed_family_dimension": 2,
            "reason": (
                "lossless public composition preserves both parameters but grows "
                "the record; the established CST cosmic RG fixes the functional "
                "form and leaves p and theta; single-link closure requires an "
                "extra quotient choice"
            ),
            "next_target": (
                "a physical criticality or continuum observable that supplies a "
                "scale condition, not another kinematic blocking identity"
            ),
        },
    }

    if len(sl_2_3()) != 24:
        raise AssertionError("SL(2,3) enumeration failed")
    if exact_formula_residual or associativity_residual or archive_compression_residual:
        raise AssertionError("lossless public composition failed")
    if covariance_errors:
        raise AssertionError("public composition lost SL(2,3) covariance")
    if any(values != (p, theta) for values in recovery.values()):
        raise AssertionError("lossless public record did not retain both parameters")
    if cosmic_residual:
        raise AssertionError("transitive percolation is not fixed under cosmic RG")
    if mixture_change == 0:
        raise AssertionError("nonextremal geometric control unexpectedly fixed")
    if series_primitive != primitive_fixed or parallel_primitive != primitive_fixed:
        raise AssertionError("common primitive quotient fixed point failed")
    if archive_q_at_primitive != Fraction(8, 9):
        raise AssertionError("public quotient fixed point did not match M9 idempotence")
    if any(value != (Fraction(key), uniform_theta)
           for key, value in self_dual_controls.items()):
        raise AssertionError("self-dual quotient control failed")

    output = HERE / "public_record_coarse_graining.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("=== public-record-aware coarse-graining ===")
    print("lossless formula/associativity : 0 / 0")
    print("public outcomes n=1..6        :", list(outcome_counts.values()))
    print("parameter rank public/M9      : 2 / 1")
    print("cosmic RG fixed-line residual : 0")
    print("canonical selector rank       : 0")
    print("lossy common primitive point  : (p,theta)=(1,1/9)")
    print("equal series/parallel control : theta=1/9, p free")
    print("NO CANONICAL SECOND SELECTOR")


if __name__ == "__main__":
    main()
