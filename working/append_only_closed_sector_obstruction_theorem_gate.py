"""Finite audit for the closed-sector regional-operator obstruction.

The analytic statement is group independent.  This script exhausts representative
finite abelian groups and cover sizes, then checks positivity on the smallest full
matrices.  It deliberately includes a commuting translation-invariant control:
noncommutativity of symmetrically dressed Hesse effects is a strengthening of the
general obstruction, not part of the theorem.
"""

from __future__ import annotations

import itertools
import json
import math
from dataclasses import dataclass
from pathlib import Path

import numpy as np


TOL = 1.0e-10
HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "append_only_closed_sector_obstruction_theorem_gate.json"
RESULT_PATH = HERE / "append_only_closed_sector_obstruction_theorem_gate_result.md"


@dataclass(frozen=True)
class FiniteAbelianGroup:
    name: str
    moduli: tuple[int, ...]

    @property
    def elements(self) -> tuple[tuple[int, ...], ...]:
        return tuple(itertools.product(*(range(n) for n in self.moduli)))

    @property
    def order(self) -> int:
        return math.prod(self.moduli)

    @property
    def zero(self) -> tuple[int, ...]:
        return tuple(0 for _ in self.moduli)

    def add(self, a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple((x + y) % n for x, y, n in zip(a, b, self.moduli))

    def neg(self, a: tuple[int, ...]) -> tuple[int, ...]:
        return tuple((-x) % n for x, n in zip(a, self.moduli))

    def sub(self, a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return self.add(a, self.neg(b))

    def total(self, values: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
        out = self.zero
        for value in values:
            out = self.add(out, value)
        return out


GROUPS = (
    FiniteAbelianGroup("Z2", (2,)),
    FiniteAbelianGroup("Z3", (3,)),
    FiniteAbelianGroup("Z4", (4,)),
    FiniteAbelianGroup("Z2xZ2", (2, 2)),
    FiniteAbelianGroup("F3^2", (3, 3)),
)


def closed_states(group: FiniteAbelianGroup, m: int):
    """Generate W_m={s in K^m: sum s_i=0} without filtering K^m."""
    for prefix in itertools.product(group.elements, repeat=m - 1):
        last = group.neg(group.total(prefix))
        yield tuple(prefix) + (last,)


def local_output(state, target, i):
    out = list(state)
    out[i] = target
    return tuple(out)


def dressed_output(group, state, target, i, j):
    """Canonical lift: change i and compensate the same increment at j."""
    delta = group.sub(target, state[i])
    out = list(state)
    out[i] = target
    out[j] = group.sub(state[j], delta)
    return tuple(out)


def permute_state(state, permutation):
    """Active convention: old region r is sent to new region permutation[r]."""
    out = [None] * len(state)
    for old, new in enumerate(permutation):
        out[new] = state[old]
    return tuple(out)


def exhaustive_case(group: FiniteAbelianGroup, m: int) -> dict:
    states = tuple(closed_states(group, m))
    expected_states = group.order ** (m - 1)
    assert len(states) == expected_states
    i, j, k = 0, 1, 2

    local_preserving = 0
    dressed_preserving = 0
    partner_equal = 0
    partner_unequal = 0
    for state in states:
        assert group.total(state) == group.zero
        for target in group.elements:
            if group.total(local_output(state, target, i)) == group.zero:
                local_preserving += 1
            out_j = dressed_output(group, state, target, i, j)
            out_k = dressed_output(group, state, target, i, k)
            if group.total(out_j) == group.zero:
                dressed_preserving += 1
            if out_j == out_k:
                partner_equal += 1
            else:
                partner_unequal += 1

    # Naturality of the marked dressing under every region permutation.
    covariance_failures = 0
    covariance_checks = 0
    for permutation in itertools.permutations(range(m)):
        pi_i, pi_j = permutation[i], permutation[j]
        for state in states:
            pstate = permute_state(state, permutation)
            for target in group.elements:
                lhs = permute_state(
                    dressed_output(group, state, target, i, j), permutation
                )
                rhs = dressed_output(group, pstate, target, pi_i, pi_j)
                covariance_checks += 1
                covariance_failures += int(lhs != rhs)

    transitions = len(states) * group.order
    expected_diagonal = len(states)
    passed = (
        local_preserving == expected_diagonal
        and dressed_preserving == transitions
        and partner_equal == expected_diagonal
        and partner_unequal == len(states) * (group.order - 1)
        and covariance_failures == 0
    )
    return {
        "group": group.name,
        "order": group.order,
        "regions": m,
        "closed_states": len(states),
        "transitions": transitions,
        "undressed_closure_fraction": local_preserving / transitions,
        "dressed_closure_fraction": dressed_preserving / transitions,
        "partner_equal_fraction": partner_equal / transitions,
        "off_diagonal_partner_mismatches": partner_unequal,
        "covariance_checks": covariance_checks,
        "covariance_failures": covariance_failures,
        "pass": passed,
    }


def dressed_uniform_matrix(group: FiniteAbelianGroup, m: int, i: int, j: int):
    """Dressing of E=|+><+| on one public K register."""
    states = tuple(closed_states(group, m))
    index = {state: n for n, state in enumerate(states)}
    matrix = np.zeros((len(states), len(states)), dtype=float)
    amplitude = 1.0 / group.order
    for col, state in enumerate(states):
        for target in group.elements:
            row = index[dressed_output(group, state, target, i, j)]
            matrix[row, col] += amplitude
    return matrix


def matrix_case(group: FiniteAbelianGroup, m: int = 3) -> dict:
    dressings = {}
    for i in range(m):
        for j in range(m):
            if i != j:
                dressings[(i, j)] = dressed_uniform_matrix(group, m, i, j)

    averages = {}
    for i in range(m):
        averages[i] = sum(
            dressings[(i, j)] for j in range(m) if j != i
        ) / (m - 1)

    hermitian_residual = max(
        float(np.linalg.norm(d - d.T)) for d in dressings.values()
    )
    dressing_spectra = [np.linalg.eigvalsh(d) for d in dressings.values()]
    average_spectra = [np.linalg.eigvalsh(a) for a in averages.values()]
    commutators = [
        np.linalg.norm(averages[i] @ averages[j] - averages[j] @ averages[i], 2)
        for i in range(m)
        for j in range(i + 1, m)
    ]
    partner_gap = float(np.linalg.norm(dressings[(0, 1)] - dressings[(0, 2)], 2))

    min_dressing = min(float(v.min()) for v in dressing_spectra)
    max_dressing = max(float(v.max()) for v in dressing_spectra)
    min_average = min(float(v.min()) for v in average_spectra)
    max_average = max(float(v.max()) for v in average_spectra)
    max_commutator = max(float(v) for v in commutators)
    passed = (
        hermitian_residual < TOL
        and min_dressing > -TOL
        and max_dressing < 1.0 + TOL
        and min_average > -TOL
        and max_average < 1.0 + TOL
        and partner_gap > 1.0e-6
        and max_commutator < TOL
    )
    return {
        "group": group.name,
        "regions": m,
        "dimension": group.order ** (m - 1),
        "hermitian_residual": hermitian_residual,
        "dressing_spectrum_min": min_dressing,
        "dressing_spectrum_max": max_dressing,
        "average_spectrum_min": min_average,
        "average_spectrum_max": max_average,
        "partner_operator_norm_gap": partner_gap,
        "symmetric_average_max_commutator_norm": max_commutator,
        "pass": passed,
    }


def make_markdown(payload: dict) -> str:
    rows = []
    for case in payload["exhaustive_cases"]:
        rows.append(
            "| {group} | {regions} | {closed_states} | {undressed_closure_fraction:.6f} "
            "| {dressed_closure_fraction:.6f} | {partner_equal_fraction:.6f} "
            "| {covariance_failures}/{covariance_checks} | {pass} |".format(**case)
        )
    matrix_rows = []
    for case in payload["matrix_controls"]:
        matrix_rows.append(
            "| {group} | {dimension} | {partner_operator_norm_gap:.6g} "
            "| [{average_spectrum_min:.3g}, {average_spectrum_max:.3g}] "
            "| {symmetric_average_max_commutator_norm:.3g} | {pass} |".format(**case)
        )

    return "\n".join(
        [
            "# Finite audit: closed-sector regional-operator obstruction",
            "",
            "## Decision",
            "",
            "The exact finite audit passes every representative group and cover size. "
            "A one-region public-register transition preserves the closed sector only "
            "when it is diagonal.  Its canonical two-region dressing always preserves "
            "closure, but distinct compensator choices agree only on the diagonal "
            "part.  The complete marked family is exactly permutation covariant.",
            "",
            "| group | regions | closed states | undressed closure | dressed closure | partner agreement | covariance failures/checks | pass |",
            "|---|---:|---:|---:|---:|---:|---:|---:|",
            *rows,
            "",
            "For every row, the exact fractions are `1/|K|`, `1`, and `1/|K|`. "
            "Thus every off-diagonal public transition leaks when undressed and "
            "distinguishes the compensator when dressed.",
            "",
            "## Positive translation-invariant control",
            "",
            "The local effect `E=|+><+|` was dressed on each pair and represented as a "
            "full matrix on the closed three-region sector.  Every dressing and equal "
            "average is a positive contraction.  The dressings remain partner "
            "dependent, but the symmetric averages commute in this control.",
            "",
            "| group | dimension | partner norm gap | average spectral interval | max commutator | pass |",
            "|---|---:|---:|---:|---:|---:|",
            *matrix_rows,
            "",
            "This control prevents an overclaim: closure and compensator dependence are "
            "universal, while noncommutativity of averaged regional reads depends on the "
            "local effect.  The previously audited Hesse effect supplies a noncommuting "
            "example (`0.066396` probe commutator), not a universal corollary.",
            "",
            "## Scope",
            "",
            "The enumeration is evidence and regression protection; the theorem is "
            "analytic.  It applies to arbitrary finite abelian `K`, any `m>=3`, and an "
            "arbitrary finite private fiber.  It classifies undressed one-region "
            "operators and canonical one-compensator dressings.  It does not exclude "
            "general collective operators on the closed sector.",
            "",
            f"Overall gate: **{'PASS' if payload['pass'] else 'FAIL'}**.",
            "",
        ]
    )


def main() -> None:
    exhaustive = [
        exhaustive_case(group, m)
        for group in GROUPS
        for m in (3, 4, 5)
    ]
    matrix_controls = [matrix_case(group) for group in GROUPS]
    payload = {
        "experiment": "closed-sector regional-operator obstruction",
        "theorem_scope": "finite abelian K, m>=3, arbitrary finite private fiber",
        "exhaustive_cases": exhaustive,
        "matrix_controls": matrix_controls,
        "pass": all(case["pass"] for case in exhaustive + matrix_controls),
        "premortem": {
            "universal": [
                "undressed off-diagonal public transitions leave the closed sector",
                "canonical compensator dressings preserve closure",
                "distinct compensators agree iff the public transition is diagonal",
                "the marked dressing family is permutation covariant",
            ],
            "not_universal": [
                "symmetric dressing averages need not be noncommuting",
                "all collective physical effects reduce to one quotient",
            ],
        },
    }
    JSON_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(make_markdown(payload), encoding="utf-8")
    print(f"overall gate: {'PASS' if payload['pass'] else 'FAIL'}")
    print(f"exhaustive cases: {len(exhaustive)}")
    print(f"matrix controls: {len(matrix_controls)}")
    print(f"json: {JSON_PATH}")
    print(f"result: {RESULT_PATH}")


if __name__ == "__main__":
    main()
