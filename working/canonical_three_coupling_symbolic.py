"""Exact symbolic closure of the canonical three-coupling phase-frame ansatz."""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
MOD = 3
LABELS = tuple(itertools.product(range(MOD), repeat=2))
w = sp.symbols("w")


def phase(power):
    return (sp.Integer(1), w, -1 - w)[power % MOD]


def reduce_w(expression):
    return sp.factor(sp.rem(sp.expand(expression), w**2 + w + 1, w))


def reduce_matrix(matrix):
    return matrix.applyfunc(reduce_w)


def add(first, second):
    return tuple((first[index] + second[index]) % MOD for index in range(2))


def scale(multiplier, label):
    return tuple((multiplier * value) % MOD for value in label)


def flux(label):
    return (label[0] - label[1]) % MOD


def frame(label):
    x, y = label
    return sp.diag(phase(x + y), phase(y), sp.Integer(1))


def dagger_frame(label):
    x, y = label
    return sp.diag(phase(-x - y), phase(-y), sp.Integer(1))


def main():
    identity = sp.eye(3)
    all_ones = sp.ones(3)
    u0, v0, u1, v1 = sp.symbols("u0 v0 u1 v1", real=True)
    a0, b0, a1, b1 = sp.symbols("a0 b0 a1 b1", real=True)

    # The first instrument enters through its positive square root.  Functional
    # calculus preserves span{I,J}, so its two flux seeds have these forms.
    roots = {
        0: u0 * identity + v0 * all_ones,
        1: u1 * identity + v1 * all_ones,
        2: u1 * identity + v1 * all_ones,
    }
    second = {
        0: a0 * identity + b0 * all_ones,
        1: a1 * identity + b1 * all_ones,
        2: a1 * identity + b1 * all_ones,
    }

    kraus = {}
    effects = {}
    for label in LABELS:
        kraus[label] = reduce_matrix(
            frame(label) * roots[flux(label)] * dagger_frame(label)
        )
        effects[label] = reduce_matrix(
            frame(label) * second[flux(label)] * dagger_frame(label)
        )

    # Canonical RG: first add fine labels, then evaluate the coarse effect at
    # 2g=-g to undo the two-site label dilation in Z3.
    coarse = {}
    for coarse_label in LABELS:
        raw_label = scale(2, coarse_label)
        total = sp.zeros(3)
        for first_label in LABELS:
            second_label = add(raw_label, scale(-1, first_label))
            total += (kraus[first_label] * effects[second_label]
                      * kraus[first_label])
        coarse[coarse_label] = reduce_matrix(total)

    dephased = {
        label: reduce_matrix(
            dagger_frame(label) * coarse[label] * frame(label)
        )
        for label in LABELS
    }
    seeds = {d: dephased[(d, 0)] for d in range(3)}

    identities = []
    for label in LABELS:
        identities.extend(
            list(dephased[label] - seeds[flux(label)])
        )
    identities.extend(list(seeds[1] - seeds[2]))
    for seed in seeds.values():
        identities.extend((
            seed[0, 0] - seed[1, 1],
            seed[0, 0] - seed[2, 2],
            seed[0, 1] - seed[0, 2],
            seed[0, 1] - seed[1, 2],
            seed[1, 0] - seed[0, 1],
        ))
    reduced_identities = tuple(reduce_w(item) for item in identities)
    nonzero = tuple(item for item in reduced_identities if item != 0)

    output_coefficients = {}
    for d, seed in seeds.items():
        beta = reduce_w(seed[0, 1])
        alpha = reduce_w(seed[0, 0] - beta)
        output_coefficients[d] = {"alpha_I": alpha, "beta_J": beta}

    A, B, C, D = sp.symbols("A B C D", nonnegative=True, real=True)
    self_substitution = {
        a0: A**2,
        b0: (B**2 - A**2) / 3,
        a1: C**2,
        b1: (D**2 - C**2) / 3,
        u0: A,
        v0: (B - A) / 3,
        u1: C,
        v1: (D - C) / 3,
    }
    alpha0 = sp.factor(output_coefficients[0]["alpha_I"].subs(
        self_substitution
    ))
    beta0 = sp.factor(output_coefficients[0]["beta_J"].subs(
        self_substitution
    ))
    alpha1 = sp.factor(output_coefficients[1]["alpha_I"].subs(
        self_substitution
    ))
    beta1 = sp.factor(output_coefficients[1]["beta_J"].subs(
        self_substitution
    ))
    tetrahedral_map = {
        "p0_transverse": sp.factor(2 * alpha0),
        "p0_collective": sp.factor(alpha0 + 3 * beta0),
        "ppm_transverse": sp.factor(4 * alpha1),
        "ppm_collective": sp.factor(2 * (alpha1 + 3 * beta1)),
    }

    result = {
        "experiment": "exact canonical three-coupling symbolic closure",
        "input_first_root_seeds": {
            "flux_0": "u0 I + v0 J",
            "flux_pm1": "u1 I + v1 J",
        },
        "input_second_effect_seeds": {
            "flux_0": "a0 I + b0 J",
            "flux_pm1": "a1 I + b1 J",
        },
        "nonzero_closure_identities": [str(item) for item in nonzero],
        "output_seed_coefficients": {
            str(d): {key: str(value) for key, value in row.items()}
            for d, row in output_coefficients.items()
        },
        "self_block_tetrahedral_map_in_amplitudes": {
            key: str(value) for key, value in tetrahedral_map.items()
        },
        "verdict": (
            "All fibre, reflection and span{I,J} closure identities vanish "
            "exactly modulo w^2+w+1."
        ),
    }
    output = HERE / "canonical_three_coupling_symbolic.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== canonical three-coupling symbolic closure ===")
    print("nonzero closure identities:", len(nonzero))
    for d in range(3):
        print("flux", d, "alpha =", output_coefficients[d]["alpha_I"])
        print("flux", d, "beta  =", output_coefficients[d]["beta_J"])
    print("tetrahedral self-map (A,B,C,D amplitudes):")
    for key, value in tetrahedral_map.items():
        print(" ", key, "=", value)
    print("saved", output)
    if nonzero:
        raise AssertionError("symbolic phase-frame closure failed")
    if output_coefficients[1] != output_coefficients[2]:
        raise AssertionError("reflection-even output failed")
    print("EXACT THREE-COUPLING CLOSURE PASSES")


if __name__ == "__main__":
    main()
