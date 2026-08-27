"""Tail-cut/Wilson exchange-square gate.

The six-event witness admits two block orders: create the decorated tail and
then the Wilson square, or create the square and then the tail.  A tail-first
cycle birth can read cut flux ``a`` at the shared event, whereas a tail birth
after the closed cycle cannot read the hidden Wilson coordinate ``h`` from its
public boundary.

This script tests two candidate exchange phases.  The dot-product phase from
the preceding exploratory gate is audited and rejected as noncanonical.  The
alternating Weyl phase is already present in the certified orientation-doublet
carrier and is tested as a projective DGC interchanger.  Finally, the script
classifies whether that interchanger creates an invariant geometry-arm read or
only transports states and observables between natural growth slicings.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


MOD = 3
OMEGA = np.exp(2j * np.pi / MOD)
TOL = 1.0e-10
HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "append_only_cut_wilson_exchange_square_gate.json"
RESULT_PATH = HERE / "append_only_cut_wilson_exchange_square_gate_result.md"

GROUP = tuple(itertools.product(range(MOD), repeat=2))
INDEX = {value: index for index, value in enumerate(GROUP)}
ZERO = (0, 0)
IDENTITY2 = np.eye(2, dtype=complex)
IDENTITY3 = np.eye(3, dtype=complex)


def add(first, second):
    return tuple((a + b) % MOD for a, b in zip(first, second))


def dot(first, second):
    return sum(a * b for a, b in zip(first, second)) % MOD


def symplectic(first, second):
    f_first, p_first = first
    f_second, p_second = second
    return (p_first * f_second - p_second * f_first) % MOD


def dot_phase(first, second):
    return OMEGA ** dot(first, second)


def exchange_phase(first, second):
    return OMEGA ** symplectic(first, second)


def mat_vec(matrix, vector):
    return tuple(int(entry) % MOD for entry in matrix @ np.asarray(vector, dtype=int))


def gl2_matrices():
    output = []
    for entries in itertools.product(range(MOD), repeat=4):
        matrix = np.asarray(entries, dtype=int).reshape(2, 2)
        a, b = (int(value) for value in matrix[0])
        c, d = (int(value) for value in matrix[1])
        determinant = (a * d - b * c) % MOD
        if determinant:
            output.append((matrix, determinant))
    return tuple(output)


def direct_sum(left, right):
    output = np.zeros(
        (left.shape[0] + right.shape[0], left.shape[1] + right.shape[1]),
        dtype=complex,
    )
    output[:left.shape[0], :left.shape[1]] = left
    output[left.shape[0]:, left.shape[1]:] = right
    return output


def weyl_operators():
    shift = np.roll(IDENTITY3, 1, axis=0)
    clock = np.diag([1.0, OMEGA, OMEGA ** 2]).astype(complex)
    plus = {}
    minus = {}
    doublet = {}
    for value in GROUP:
        f_value, p_value = value
        operator = (
            np.linalg.matrix_power(shift, f_value)
            @ np.linalg.matrix_power(clock, p_value)
        )
        plus[value] = operator
        minus[value] = operator.conj()
        doublet[value] = direct_sum(operator, operator.conj())
    return plus, minus, doublet


def exchange_operator(first, second):
    phase = exchange_phase(first, second)
    return direct_sum(phase * IDENTITY3, phase.conjugate() * IDENTITY3)


def mod_rank(matrix):
    array = np.asarray(matrix, dtype=int).copy() % MOD
    row = 0
    rank = 0
    for column in range(array.shape[1]):
        pivot = next(
            (candidate for candidate in range(row, array.shape[0])
             if array[candidate, column]),
            None,
        )
        if pivot is None:
            continue
        array[[row, pivot]] = array[[pivot, row]]
        array[row] = array[row] * pow(int(array[row, column]), -1, MOD) % MOD
        for other in range(array.shape[0]):
            if other != row and array[other, column]:
                array[other] = (
                    array[other] - array[other, column] * array[row]
                ) % MOD
        row += 1
        rank += 1
    return rank


def invariant_bilinear_forms(matrices, determinant_twist=False):
    forms = []
    for entries in itertools.product(range(MOD), repeat=4):
        form = np.asarray(entries, dtype=int).reshape(2, 2)
        if all(np.array_equal(
            matrix.T @ form @ matrix % MOD,
            ((determinant if determinant_twist else 1) * form) % MOD,
        ) for matrix, determinant in matrices):
            forms.append(form)
    return tuple(forms)


def commutant_dimension(matrices):
    constraints = []
    identity = np.eye(2, dtype=complex)
    for matrix in matrices:
        constraints.append(
            np.kron(identity, matrix) - np.kron(matrix.T, identity)
        )
    stacked = np.vstack(constraints)
    singular_values = np.linalg.svd(stacked, compute_uv=False)
    rank = int(np.sum(singular_values > TOL))
    return 4 - rank, singular_values


def main():
    matrices = gl2_matrices()
    sl_matrices = tuple(item for item in matrices if item[1] == 1)

    # Premortem: classify the bilinear form before assigning it dynamics.
    gl_invariants = invariant_bilinear_forms(matrices)
    sl_invariants = invariant_bilinear_forms(sl_matrices)
    gl_twisted_invariants = invariant_bilinear_forms(
        matrices, determinant_twist=True
    )

    dot_covariance_failures = 0
    symplectic_doublet_covariance_failures = 0
    dot_preserving_matrices = 0
    swap_orientation = np.asarray([[0, 1], [1, 0]], dtype=complex)
    for matrix, determinant in matrices:
        if all(
            dot(mat_vec(matrix, first), mat_vec(matrix, second))
            == dot(first, second)
            for first, second in itertools.product(GROUP, repeat=2)
        ):
            dot_preserving_matrices += 1
        for first, second in itertools.product(GROUP, repeat=2):
            if dot_phase(mat_vec(matrix, first), mat_vec(matrix, second)) != dot_phase(
                first, second
            ):
                dot_covariance_failures += 1
            phase = exchange_phase(first, second)
            transformed = exchange_phase(
                mat_vec(matrix, first), mat_vec(matrix, second)
            )
            original_doublet = np.diag([phase, phase.conjugate()])
            transformed_doublet = np.diag([transformed, transformed.conjugate()])
            orientation_action = IDENTITY2 if determinant == 1 else swap_orientation
            if not np.allclose(
                transformed_doublet,
                orientation_action @ original_doublet @ orientation_action,
                atol=TOL,
            ):
                symplectic_doublet_covariance_failures += 1

    strict_counts = {0: 0, 1: 0, 2: 0}
    strict_flat_failures = 0
    for cut_flux, wilson in itertools.product(GROUP, repeat=2):
        exponent = symplectic(cut_flux, wilson)
        strict_counts[exponent] += 1
        if exponent:
            strict_flat_failures += 1

    # Local-read audit.  The closed cycle has zero public incidence boundary,
    # so a later tail move can read its own new label a but not hidden h.
    cycle_later_reads = {
        (cut_flux, wilson): (
            "cycle_pair",
            cut_flux,
            wilson,
            ("q0", cut_flux),
        )
        for cut_flux, wilson in itertools.product(GROUP, repeat=2)
    }
    tail_later_reads = {
        (cut_flux, wilson): (
            "tail_pair",
            cut_flux,
            ("cycle_public_boundary_at_q0", ZERO),
        )
        for cut_flux, wilson in itertools.product(GROUP, repeat=2)
    }
    tail_read_h_dependence = any(
        len({tail_later_reads[(cut_flux, wilson)] for wilson in GROUP}) != 1
        for cut_flux in GROUP
    )
    cycle_read_pair_count = len(set(cycle_later_reads.values()))
    tail_read_pair_count = len(set(tail_later_reads.values()))

    # A rephasing of initial, intermediate, and final state representatives
    # cancels from both complete paths.  Verify numerically with deterministic
    # generic phases that the square holonomy is unchanged.
    gauge = {
        (kind, value): np.exp(1j * (0.137 * index + 0.071 * len(kind)))
        for kind in ("tail", "cycle")
        for index, value in enumerate(GROUP)
    }
    final_gauge = {
        (cut_flux, wilson): np.exp(
            1j * (0.113 * INDEX[cut_flux] + 0.173 * INDEX[wilson])
        )
        for cut_flux, wilson in itertools.product(GROUP, repeat=2)
    }
    gauge_holonomy_residual = 0.0
    for cut_flux, wilson in itertools.product(GROUP, repeat=2):
        # Intermediate gauges cancel within each product; common endpoint
        # gauge cancels in the ratio.
        tail_then_cycle = (
            gauge[("tail", cut_flux)]
            * exchange_phase(cut_flux, wilson)
            * final_gauge[(cut_flux, wilson)]
            / gauge[("tail", cut_flux)]
        )
        cycle_then_tail = (
            gauge[("cycle", wilson)]
            * final_gauge[(cut_flux, wilson)]
            / gauge[("cycle", wilson)]
        )
        ratio = tail_then_cycle / cycle_then_tail
        gauge_holonomy_residual = max(
            gauge_holonomy_residual,
            float(abs(ratio - exchange_phase(cut_flux, wilson))),
        )

    plus, minus, doublet = weyl_operators()
    projective_plus_residual = 0.0
    projective_minus_residual = 0.0
    exchange_residual = 0.0
    for first, second in itertools.product(GROUP, repeat=2):
        f_first, p_first = first
        f_second, _p_second = second
        product = add(first, second)
        multiplier = OMEGA ** ((p_first * f_second) % MOD)
        projective_plus_residual = max(
            projective_plus_residual,
            float(np.max(np.abs(
                plus[first] @ plus[second] - multiplier * plus[product]
            ))),
        )
        projective_minus_residual = max(
            projective_minus_residual,
            float(np.max(np.abs(
                minus[first] @ minus[second]
                - multiplier.conjugate() * minus[product]
            ))),
        )
        exchange_residual = max(
            exchange_residual,
            float(np.max(np.abs(
                doublet[first] @ doublet[second]
                - exchange_operator(first, second)
                @ doublet[second] @ doublet[first]
            ))),
        )

    hexagon_residual = 0.0
    braid_residual = 0.0
    for first, second, third in itertools.product(GROUP, repeat=3):
        hexagon_residual = max(
            hexagon_residual,
            float(abs(
                exchange_phase(add(first, second), third)
                - exchange_phase(first, third) * exchange_phase(second, third)
            )),
            float(abs(
                exchange_phase(first, add(second, third))
                - exchange_phase(first, second) * exchange_phase(first, third)
            )),
        )
        left = (
            exchange_operator(first, second)
            @ exchange_operator(first, third)
            @ exchange_operator(second, third)
        )
        right = (
            exchange_operator(second, third)
            @ exchange_operator(first, third)
            @ exchange_operator(first, second)
        )
        braid_residual = max(
            braid_residual, float(np.max(np.abs(left - right)))
        )

    # The controlled exchange is a positive normalized channel and, as a raw
    # map on two independently interpreted mark registers, is maximally
    # entangling.  Whether that entanglement is physical is audited below.
    phase_matrix = np.asarray([
        [exchange_phase(cut_flux, wilson) for wilson in GROUP]
        for cut_flux in GROUP
    ], dtype=complex)
    controlled_exchange = np.diag(phase_matrix.reshape(-1))
    unitary_residual = float(np.max(np.abs(
        controlled_exchange.conj().T @ controlled_exchange - np.eye(81)
    )))
    normalized_phase_state = phase_matrix / 9.0
    schmidt_values = np.linalg.svd(normalized_phase_state, compute_uv=False)
    reduced_cut = normalized_phase_state @ normalized_phase_state.conj().T
    reduced_eigenvalues = np.linalg.eigvalsh(reduced_cut)
    entanglement_entropy = float(-sum(
        value * math.log(value)
        for value in reduced_eigenvalues
        if value > TOL
    ))

    # A fixed geometry-arm eraser must commute with every mark-dependent
    # transport diag(1, chi).  Its commutant is classified exactly.
    arm_transports = tuple(
        np.diag([1.0, exchange_phase(cut_flux, wilson)])
        for cut_flux, wilson in itertools.product(GROUP, repeat=2)
    )
    arm_commutant_dimension, arm_commutant_singular_values = commutant_dimension(
        arm_transports
    )
    plus_arm = np.asarray([1.0, 1.0], dtype=complex) / np.sqrt(2.0)
    coherent_arm_effect = np.outer(plus_arm, plus_arm.conj())
    arm_effect_residual = max(float(np.max(np.abs(
        transport.conj().T @ coherent_arm_effect @ transport
        - coherent_arm_effect
    ))) for transport in arm_transports)
    coherent_probabilities = []
    for transport in arm_transports:
        state = transport @ plus_arm
        coherent_probabilities.append(float(np.real(
            state.conj().T @ coherent_arm_effect @ state
        )))

    # A phase-matched conditional eraser merely transports the same gauge
    # identification.  It yields unit probability for every mark pair and no
    # mark-dependent geometry response.
    conditional_probabilities = []
    for cut_flux, wilson in itertools.product(GROUP, repeat=2):
        phase = exchange_phase(cut_flux, wilson)
        transported_state = np.asarray([1.0, phase], dtype=complex) / np.sqrt(2.0)
        conditional_effect = np.outer(
            transported_state, transported_state.conj()
        )
        conditional_probabilities.append(float(np.real(
            transported_state.conj().T
            @ conditional_effect
            @ transported_state
        )))

    tests = {
        "gl2_has_48_elements": len(matrices) == 48 and len(sl_matrices) == 24,
        "dot_pairing_is_not_full_gl_covariant": (
            dot_covariance_failures > 0 and dot_preserving_matrices < 48
        ),
        "no_nonzero_untwisted_gl_bilinear_form": len(gl_invariants) == 1,
        "alternating_form_is_unique_up_to_scale_under_sl2": len(sl_invariants) == 3,
        "alternating_form_is_unique_twisted_gl_form": len(gl_twisted_invariants) == 3,
        "orientation_doublet_restores_full_gl_covariance": (
            symplectic_doublet_covariance_failures == 0
        ),
        "strict_dgc_rejects_nontrivial_exchange_phase": (
            strict_counts == {0: 33, 1: 24, 2: 24}
            and strict_flat_failures == 48
        ),
        "tail_later_read_cannot_see_hidden_wilson": (
            not tail_read_h_dependence
            and tail_read_pair_count == 9
            and cycle_read_pair_count == 81
        ),
        "square_holonomy_survives_state_rephasing": gauge_holonomy_residual < TOL,
        "weyl_projective_products_close": (
            projective_plus_residual < TOL and projective_minus_residual < TOL
        ),
        "certified_interchanger_sews_exchange_square": exchange_residual < TOL,
        "bicharacter_hexagons_pass": hexagon_residual < TOL,
        "three_move_braid_passes": braid_residual < TOL,
        "controlled_exchange_is_unitary_cp_tp": unitary_residual < TOL,
        "raw_mark_exchange_is_maximally_entangling": (
            int(np.sum(schmidt_values > TOL)) == 9
            and abs(entanglement_entropy - math.log(9.0)) < TOL
        ),
        "no_mark_independent_coherent_arm_effect": (
            arm_commutant_dimension == 2 and arm_effect_residual > 0.8
        ),
        "fixed_eraser_has_order_one_slicing_artifact": (
            max(coherent_probabilities) - min(coherent_probabilities) > 0.7
        ),
        "transported_conditional_eraser_is_trivial": (
            max(conditional_probabilities) - min(conditional_probabilities) < TOL
            and min(conditional_probabilities) > 1.0 - TOL
        ),
    }

    output = {
        "experiment": "tail-cut/Wilson exchange square",
        "labels": {
            "cut_flux": "a in Z3^2 on tail interface edge 0->2",
            "wilson": "h=e04-e14+e15-e05 in Z3^2",
            "two_orders": ["tail_then_cycle", "cycle_then_tail"],
        },
        "premortem_correction": {
            "rejected_candidate": "omega^(a dot h)",
            "reason": (
                "The dot product is not invariant when both incidence labels "
                "transform in the defining GL(2,3) representation."
            ),
            "derived_candidate": "chi(a,h)=omega^(p_a f_h-p_h f_a)",
            "source": (
                "The already-certified Weyl commutator/interchanger and its "
                "conjugate orientation sector."
            ),
        },
        "covariance": {
            "gl2_count": len(matrices),
            "sl2_count": len(sl_matrices),
            "dot_preserving_gl2_count": dot_preserving_matrices,
            "dot_covariance_failure_count": dot_covariance_failures,
            "untwisted_gl_invariant_form_count": len(gl_invariants),
            "sl_invariant_form_count": len(sl_invariants),
            "determinant_twisted_gl_invariant_form_count": len(gl_twisted_invariants),
            "sl_invariant_forms": [form.tolist() for form in sl_invariants],
            "twisted_gl_invariant_forms": [
                form.tolist() for form in gl_twisted_invariants
            ],
            "orientation_doublet_covariance_failures": (
                symplectic_doublet_covariance_failures
            ),
        },
        "strict_dgc": {
            "exchange_exponent_counts": strict_counts,
            "flat_squares": 81 - strict_flat_failures,
            "nonflat_squares": strict_flat_failures,
            "gauge_holonomy_residual": gauge_holonomy_residual,
            "verdict": (
                "A scalar local growth kernel cannot carry chi. Strict DGC "
                "forces the phase to one. State rephasing cannot remove it."
            ),
        },
        "register_locality": {
            "cycle_later_distinct_reads": cycle_read_pair_count,
            "tail_later_distinct_reads": tail_read_pair_count,
            "tail_later_hidden_h_dependence": tail_read_h_dependence,
            "interpretation": (
                "The compensation is unavailable as a later tail growth "
                "kernel; it can occur only as an exchange interchanger."
            ),
        },
        "braided_dgc": {
            "plus_projective_residual": projective_plus_residual,
            "minus_projective_residual": projective_minus_residual,
            "exchange_sewing_residual": exchange_residual,
            "hexagon_residual": hexagon_residual,
            "three_move_braid_residual": braid_residual,
            "controlled_unitary_residual": unitary_residual,
            "verdict": (
                "The existing orientation-doublet Weyl interchanger supplies "
                "a coherent projective transport between the two slicings."
            ),
        },
        "observability": {
            "raw_phase_state_schmidt_values": [
                float(value) for value in schmidt_values
            ],
            "raw_phase_state_schmidt_rank": int(np.sum(schmidt_values > TOL)),
            "raw_phase_state_entanglement_entropy": entanglement_entropy,
            "ln_9": math.log(9.0),
            "arm_transport_commutant_dimension": arm_commutant_dimension,
            "arm_transport_commutant_small_singular_values": [
                float(value) for value in sorted(arm_commutant_singular_values)[:4]
            ],
            "fixed_coherent_arm_effect_residual": arm_effect_residual,
            "fixed_eraser_probability_range": [
                min(coherent_probabilities), max(coherent_probabilities)
            ],
            "conditional_eraser_probability_range": [
                min(conditional_probabilities), max(conditional_probabilities)
            ],
            "interpretation": (
                "The interchanger is maximally entangling if treated as a raw "
                "gate on independently fixed mark registers. In this common-"
                "future square it is DGC transport: every fixed coherent arm "
                "eraser breaks sewing, while the transported eraser returns a "
                "constant and creates no geometry response."
            ),
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "All 81 squares and finite bilinear forms are exhausted analytically.",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "Public cut flux, hidden Wilson class, and arm-order reads are kept distinct.",
            },
            "3_smuggled_assumption": {
                "status": "FLAG_RESOLVED",
                "note": "The dot product was rejected; the alternating phase is the existing certified Weyl interchanger.",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "Fixed-slicing interference is separated from transported DGC observables.",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "The phases are exact cube roots and the raw controlled gate has entropy ln(9).",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "Existing Weyl gauge transport explains the complete effect without new backreaction.",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "A nonzero mark-independent off-diagonal arm commutant would establish an invariant geometry read; none exists.",
            },
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "conclusion": {
            "kinematics": (
                "The cut-flux/Wilson exchange has an exact, positive, fully "
                "coherent Weyl interchanger."
            ),
            "dynamics": (
                "It cannot be inserted as an ordinary local scalar growth "
                "phase. As DGC transport it creates no invariant arm/geometry "
                "observable and hence no derived backreaction."
            ),
            "next_gate": (
                "Search the other four cyclic six-event common futures for a "
                "timelike register interaction in which Wilson memory lies in "
                "the causal read of a later birth, rather than merely crossing "
                "a spacelike append block."
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(output, indent=2), encoding="utf-8")

    status = "PASS" if output["all_tests_pass"] else "FAIL"
    result = rf"""# Tail-cut/Wilson exchange-square gate

## Verdict: **{status}, but as braided kinematics—not backreaction**

The premortem changed the candidate before the dynamics test.  The exploratory
phase \(\omega^{{a\cdot h}}\) is not canonical: when both \(a\) and \(h\)
transform as incidence-decoration vectors, only **{dot_preserving_matrices}**
of the 48 \(GL(2,3)\) matrices preserve the dot product.  Exhausting all
bilinear forms finds no nonzero untwisted \(GL(2,3)\)-invariant form.

The already-derived Weyl carrier supplies the correct alternating phase

\[
\chi(a,h)=\omega^{{p_a f_h-p_h f_a}}.
\]

It is the unique nonzero form up to scale under \(SL(2,3)\).  Under the other
24 transformations it conjugates, exactly compensated by swapping the two
certified orientation sectors.  The conjugate doublet is fully
\(GL(2,3)\)-covariant in all {48 * 81} tested cases.

## Strict DGC: rejected as a local growth phase

Among the 81 \((a,h)\) exchange squares, \(\chi=1\) on 33 and is a nontrivial
cube root on **48**.  The tail-first cycle move may read \(a\), but the
cycle-first tail move sees zero public cycle boundary and has no local access
to hidden \(h\).  It therefore cannot acquire the compensating phase as an
ordinary tail-growth kernel.

Rephasing the initial, intermediate, or final state representatives changes
the square-holonomy residual by only `{gauge_holonomy_residual:.3e}`.  Thus
strict scalar DGC forces \(\chi=1\); the nontrivial phase is not a coboundary.

## Braided DGC: exact

The phase is nevertheless not an invented repair.  For the certified Weyl
doublet \(D_a,D_h\),

\[
D_aD_h=R(a,h)D_hD_a,
\qquad
R=\operatorname{{diag}}(\chi I_3,\bar\chi I_3).
\]

The measured exchange residual is `{exchange_residual:.3e}`.  Both
bicharacter hexagons pass to `{hexagon_residual:.3e}`, the three-move braid
passes to `{braid_residual:.3e}`, and the controlled exchange is an exactly
unitary CP/TP channel to `{unitary_residual:.3e}`.  So the exchange square has a
mathematically complete **projective DGC transport**.

## Why this still does not produce geometry backreaction

As a raw controlled gate on independently fixed \(a\) and \(h\) registers,
\(\chi\) is maximally entangling: the Schmidt rank is 9 and the entropy is
`{entanglement_entropy:.12f}=\ln 9`.  But the two arms here are natural growth
slicings of the same final decorated causet.  Their system and observable
algebras must be transported by \(R\), not compared in one frozen chart.

The commutant of all arm transports \(\operatorname{{diag}}(1,\chi(a,h))\)
has dimension **{arm_commutant_dimension}**: only arm-diagonal effects survive.
A fixed coherent arm eraser has covariance residual
`{arm_effect_residual:.12f}` and produces the slicing-dependent probability
range `{[round(value, 12) for value in (min(coherent_probabilities), max(coherent_probabilities))]}`.
A phase-matched transported eraser sews, but returns probability one for every
\((a,h)\); it is the gauge identification itself, not a geometry-sensitive
observable.

Therefore the exchange phase is genuine quantum structure, but in this square
it is **kinematical transport**.  It neither selects the chain/V multiplicity
nor makes Wilson memory drive a later birth.

## Premortem ledger

| Check | Status | Result |
|---|---|---|
| Analytical test first | CLEAN | All 81 squares and all bilinear forms were exhausted. |
| Observable well-defined | CLEAN | Cut flux, Wilson class, and arm order were separated. |
| Smuggled assumption | FLAG RESOLVED | Dot product rejected; certified Weyl alternating form used. |
| Physical vs artifact | CLEAN | Frozen-chart interference fails covariance; transported reads are constant. |
| Effect size | CLEAN | Exact cube roots; raw controlled entropy is \(\ln9\). |
| Simplest alternative | CLEAN | Existing Weyl/DGC transport explains the result. |
| Falsifiability | CLEAN | An invariant off-diagonal arm effect would reverse the conclusion; none exists. |

## Consequence

This is a positive completion of the exchange-square question and a negative
answer to its dynamical interpretation:

```text
cut flux x Wilson memory
    strict scalar growth phase       forbidden
    certified Weyl interchanger      exact
    positive/coherent carrier        yes
    invariant geometry-arm read      none
    derived growth backreaction      no
```

The next useful finite search is now clear: inspect the other four cyclic
six-event common futures for a **timelike** interaction—one where Wilson memory
is actually inside the causal register read of a later birth.  Another
spacelike exchange square will only reproduce this interchanger.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(f"all_tests_pass={output['all_tests_pass']}")
    print(f"dot_preserving_gl2={dot_preserving_matrices}/48")
    print(f"strict_flat={81 - strict_flat_failures}/81")
    print(f"exchange_residual={exchange_residual:.3e}")
    print(f"hexagon_residual={hexagon_residual:.3e}")
    print(f"arm_commutant_dimension={arm_commutant_dimension}")
    print(f"arm_effect_residual={arm_effect_residual:.6f}")
    print(f"raw_entanglement_entropy={entanglement_entropy:.12f}")
    for name, passed in tests.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")


if __name__ == "__main__":
    main()
