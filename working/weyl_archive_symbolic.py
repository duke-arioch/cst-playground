"""Cyclotomic symbolic certificate for the fixed Weyl M9 archive."""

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
    return (sp.Integer(1), w, -1-w)[power % MOD]


def reduce_w(expression):
    return sp.factor(sp.rem(sp.expand(expression), w**2+w+1, w))


def reduce_matrix(matrix):
    return matrix.applyfunc(reduce_w)


def conjugate(expression):
    return reduce_w(expression.subs(w, -1-w))


def dagger(matrix):
    return matrix.T.applyfunc(conjugate)


def add(first, second):
    return tuple((first[index]+second[index]) % MOD for index in range(2))


def flux(label):
    return (label[0]-label[1]) % MOD


def frame(label):
    x, y = label
    return sp.diag(phase(x+y), phase(y), 1)


def weyl_operators():
    shift = sp.zeros(3)
    for column in range(3):
        shift[(column+1) % 3, column] = 1
    clock = sp.diag(1, w, -1-w)
    return tuple(reduce_matrix((shift**first)*(clock**second))
                 for first, second in LABELS)


def main():
    identity = sp.eye(3)
    all_ones = sp.ones(3)
    u0, v0, u1, v1 = sp.symbols("u0 v0 u1 v1", real=True)
    roots = {
        0: u0*identity+v0*all_ones,
        1: u1*identity+v1*all_ones,
        2: u1*identity+v1*all_ones,
    }
    kraus = []
    for label in LABELS:
        diagonal = frame(label)
        kraus.append(reduce_matrix(
            diagonal*roots[flux(label)]*dagger(diagonal)
        ))

    weyl = weyl_operators()
    overlaps = sp.zeros(9, 9)
    for archive, operator in enumerate(weyl):
        for outcome, item in enumerate(kraus):
            overlaps[archive, outcome] = reduce_w(
                sp.trace(dagger(operator)*item)
            )

    choi_coordinates = sp.zeros(9, 9)
    for left in range(9):
        for right in range(9):
            choi_coordinates[left, right] = reduce_w(sum(
                overlaps[left, outcome]
                * conjugate(overlaps[right, outcome]) / 9
                for outcome in range(9)
            ))
    off_diagonal = [choi_coordinates[row, col]
                    for row in range(9) for col in range(9) if row != col]
    nonzero_off_diagonal = [item for item in off_diagonal if item != 0]
    probabilities = [sp.factor(choi_coordinates[index, index])
                     for index in range(9)]

    cocycle_defects = []
    for first in range(9):
        for second in range(9):
            for third in range(9):
                first_label = LABELS[first]
                second_label = LABELS[second]
                third_label = LABELS[third]

                def multiplication(left, right):
                    target = weyl[LABELS.index(add(left, right))]
                    return reduce_w(sp.trace(
                        dagger(target)
                        * weyl[LABELS.index(left)]
                        * weyl[LABELS.index(right)]
                    ) / 3)

                defect = reduce_w(
                    multiplication(second_label, first_label)
                    * multiplication(third_label, add(first_label,
                                                       second_label))
                    - multiplication(third_label, second_label)
                    * multiplication(add(second_label, third_label),
                                     first_label)
                )
                if defect != 0:
                    cocycle_defects.append(defect)

    result = {
        "experiment": "symbolic fixed Weyl archive certificate",
        "nonzero_Weyl_Choi_off_diagonal_entries": [
            str(item) for item in nonzero_off_diagonal
        ],
        "Weyl_probabilities": [str(item) for item in probabilities],
        "nonzero_Weyl_cocycle_defects": [str(item)
                                          for item in cocycle_defects],
        "verdict": (
            "The general reflection-even phase-frame Lueder channel is "
            "exactly diagonal in the fixed qutrit Weyl Choi basis, and the "
            "multiplication phases obey the 2-cocycle identity exactly."
        ),
    }
    output = HERE / "weyl_archive_symbolic.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== symbolic Weyl archive certificate ===")
    print("nonzero Choi off diagonals:", len(nonzero_off_diagonal))
    print("probabilities:")
    for label, probability in zip(LABELS, probabilities):
        print(" ", label, probability)
    print("nonzero cocycle defects:", len(cocycle_defects))
    print("saved", output)
    if nonzero_off_diagonal or cocycle_defects:
        raise AssertionError("symbolic Weyl archive certificate failed")
    print("SYMBOLIC WEYL ARCHIVE CERTIFICATE PASSES")


if __name__ == "__main__":
    main()
