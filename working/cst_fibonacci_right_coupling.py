"""Minimal interacting CST x Fibonacci model: Z3 acts on tube-right M2.

The preceding diamond audit proved that charge dependence on the erased tube
left index must be central if coherent incidence memory is to survive.  The
next available location is the retained right M2 itself.  The complex
incidence character selects, up to unitary equivalence and conjugation, the
unique faithful J-closed two-dimensional representation

    D(y) = diag(omega**y, omega**(-y)).

Together with charge conjugation X this is exactly the standard irrep of S3.
We attach D(y) to the right index of each marked Fibonacci event and audit the
two-event diamond on diagonal and off-diagonal charge sectors.  The result is
an effective controlled unitary inside the protected algebra, rather than a
fixed observable: path covariance is required, not pointwise invariance.
"""

from __future__ import annotations

import contextlib
import io
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    base = runpy.run_path(str(HERE / "cst_fibonacci_diamond.py"))

F = base["F"]
R = base["R"]
I2 = base["I2"]
X2 = base["X2"]
Y2 = base["Y2"]
Z2 = base["Z2"]
OMEGA = base["OMEGA"]
THETA = base["THETA"]
TUBE_DIM = base["TUBE_DIM"]
MATRIX_OFFSET = base["MATRIX_OFFSET"]
SCALAR_SPINS = base["SCALAR_SPINS"]
tube_expectation = base["tube_expectation"]
matrix_units = base["matrix_units"]
matrix_tube_index = base["matrix_tube_index"]
right_tube_operator = base["right_tube_operator"]
max_abs = base["max_abs"]

ROTATION = np.diag([OMEGA, OMEGA.conjugate()])
REFLECTION = X2
TOL = 3e-11


def right_clock(y):
    return np.linalg.matrix_power(ROTATION, y % 3)


def coupled_tube_event(left_operator, y):
    """Marked tube event with Z3 control acting only on retained M2-right."""
    out = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
    for block, spin in enumerate(SCALAR_SPINS):
        out[block, block] = spin
    out[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(left_operator, right_clock(y))
    return out


def path_ab(sector):
    gy, hy = sector
    b1 = R
    b2 = F @ R @ F
    return coupled_tube_event(b2, hy) @ coupled_tube_event(b1, gy)


def path_ba(sector):
    gy, hy = sector
    b1 = R
    b2 = F @ R @ F
    return coupled_tube_event(b1, gy) @ coupled_tube_event(b2, hy)


def total_y(sector):
    return (sector[0] + sector[1]) % 3


def effective_cross(operator, source_sector, target_sector):
    """Exact retained-algebra map for a charge matrix block |s><t|."""
    out = np.zeros_like(operator, dtype=complex)
    for block in range(3):
        out[block, block] = operator[block, block]
    reduced = operator[MATRIX_OFFSET:MATRIX_OFFSET + 2,
                       MATRIX_OFFSET:MATRIX_OFFSET + 2]
    # In the expectation range both left diagonal blocks are the same right
    # matrix.  Read it from left=0, apply the controlled right dynamics, and
    # replicate it on both left values.
    evolved = (right_clock(total_y(source_sector)).conj().T
               @ reduced
               @ right_clock(total_y(target_sector)))
    out[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(I2, evolved)
    return out


def complete_cross_sector_audit():
    # The x coordinates of Z3 x Z3 are spectators for the selected character.
    # These nine (g_y,h_y) sectors therefore represent all 81 physical edge
    # sectors, including all 6561 charge-coherence blocks.
    sectors = tuple((gy, hy) for gy in range(3) for hy in range(3))
    path_residual = 0.0
    formula_residual = 0.0
    for source in sectors:
        wab_s = path_ab(source)
        wba_s = path_ba(source)
        for target in sectors:
            wab_t = path_ab(target)
            wba_t = path_ba(target)
            for unit in matrix_units(TUBE_DIM):
                upper = tube_expectation(wab_s.conj().T @ unit @ wab_t)
                lower = tube_expectation(wba_s.conj().T @ unit @ wba_t)
                path_residual = max(path_residual, max_abs(upper - lower))
                predicted = effective_cross(
                    tube_expectation(unit), source, target
                )
                formula_residual = max(
                    formula_residual,
                    max_abs(upper - predicted),
                    max_abs(lower - predicted),
                )
    return sectors, path_residual, formula_residual


def algebra_span_rank(matrices):
    return int(np.linalg.matrix_rank(
        np.column_stack([matrix.reshape(-1) for matrix in matrices]),
        tol=1e-10,
    ))


def partial_trace_right_state(state, charge_dimension, right_dimension):
    amplitudes = state.reshape(charge_dimension, right_dimension)
    return amplitudes @ amplitudes.conj().T


def entropy_bits(density):
    eigenvalues = np.linalg.eigvalsh(density)
    eigenvalues = eigenvalues[eigenvalues > 1e-14]
    return float(-np.sum(eigenvalues * np.log2(eigenvalues)))


def two_label_entanglement(right_a, right_b):
    """Entanglement from a coherent pair of microscopic charge labels."""
    controlled = np.zeros((4, 4), dtype=complex)
    controlled[:2, :2] = right_a
    controlled[2:, 2:] = right_b
    label_plus = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)
    right_plus = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)
    output = controlled @ np.kron(label_plus, right_plus)
    reduced = partial_trace_right_state(output, 2, 2)
    purity = float(np.trace(reduced @ reduced).real)
    return 1.0 - purity, entropy_bits(reduced)


def main():
    print("=== canonical clock action on the retained M2 ===")
    z3_residual = max_abs(np.linalg.matrix_power(ROTATION, 3) - I2)
    reflection_residual = max_abs(REFLECTION @ REFLECTION - I2)
    dihedral_residual = max_abs(
        REFLECTION @ ROTATION @ REFLECTION - ROTATION.conj().T
    )
    characters = {
        "identity": np.trace(I2),
        "three_cycle": np.trace(ROTATION),
        "reflection": np.trace(REFLECTION),
    }
    generated_rank = algebra_span_rank(
        (I2, ROTATION, REFLECTION, ROTATION @ REFLECTION)
    )
    # A J-closed two-character representation has exponents (a,-a).  Apart
    # from the trivial a=0 choice, a=1 and a=2 are exchanged by the reflection.
    faithful_pairs = [(a, (-a) % 3) for a in (1, 2)]
    equivalence_classes = 1 if faithful_pairs[0] == faithful_pairs[1][::-1] else 2
    print("Z3 / reflection / dihedral residual       : %.3e / %.3e / %.3e" %
          (z3_residual, reflection_residual, dihedral_residual))
    print("S3 standard characters (e,3-cycle,refl)   : %.0f / %.0f / %.0f" %
          (characters["identity"].real,
           characters["three_cycle"].real,
           characters["reflection"].real))
    print("generated algebra rank / faithful classes : %d / %d" %
          (generated_rank, equivalence_classes))
    if max(z3_residual, reflection_residual, dihedral_residual) > TOL:
        raise AssertionError("right clock does not form S3")
    if generated_rank != 4 or equivalence_classes != 1:
        raise AssertionError("right action is not the unique faithful M2 doublet")
    if max(abs(characters["identity"] - 2),
           abs(characters["three_cycle"] + 1),
           abs(characters["reflection"])) > TOL:
        raise AssertionError("right action lacks standard S3 characters")

    print("\n=== interacting two-event diamond ===")
    sectors, path_residual, formula_residual = complete_cross_sector_audit()
    representative = (1, 2)
    raw_defect = max_abs(path_ab(representative) - path_ba(representative))
    print("inequivalent y sectors / physical sectors : %d / 81" % len(sectors))
    print("charge-coherence blocks represented        : 6561")
    print("raw overlapping path defect                : %.6f" % raw_defect)
    print("post-expectation complete-basis residual   : %.3e" % path_residual)
    print("effective controlled-map formula residual  : %.3e" % formula_residual)
    if max(path_residual, formula_residual) > TOL or raw_defect < 0.1:
        raise AssertionError("charge-controlled right action failed the diamond")

    print("\n=== conservation, locality and higher coherence ===")
    # A one-edge controlled unitary on C[Z3] tensor C2_right.
    controlled = np.zeros((6, 6), dtype=complex)
    for y in range(3):
        controlled[2 * y:2 * (y + 1), 2 * y:2 * (y + 1)] = right_clock(y)
    charge_read = np.kron(np.diag([0.0, 1.0, 2.0]), I2)
    conservation_residual = max_abs(controlled @ charge_read
                                    - charge_read @ controlled)

    u1 = coupled_tube_event(R, 1)
    u2 = coupled_tube_event(F @ R @ F, 2)
    disjoint_1 = np.kron(u1, np.eye(TUBE_DIM))
    disjoint_2 = np.kron(np.eye(TUBE_DIM), u2)
    locality_residual = max_abs(disjoint_1 @ disjoint_2
                                - disjoint_2 @ disjoint_1)

    # Charge-labeled Yang--Baxter: right factors commute and the marked left
    # words satisfy B1 B2 B1 = B2 B1 B2.
    g, h, k = 1, 2, 1
    upper3 = (coupled_tube_event(R, g)
              @ coupled_tube_event(F @ R @ F, h)
              @ coupled_tube_event(R, k))
    lower3 = (coupled_tube_event(F @ R @ F, k)
              @ coupled_tube_event(R, h)
              @ coupled_tube_event(F @ R @ F, g))
    yang_baxter_residual = max_abs(upper3 - lower3)
    j_covariance = max(
        max_abs(REFLECTION @ right_clock(y) @ REFLECTION
                - right_clock((-y) % 3))
        for y in range(3)
    )
    print("incidence-charge conservation residual    : %.3e" % conservation_residual)
    print("disjoint-event commutator                 : %.3e" % locality_residual)
    print("charge-labeled Yang--Baxter residual      : %.3e" %
          yang_baxter_residual)
    print("J charge-conjugation covariance           : %.3e" % j_covariance)
    if max(conservation_residual, locality_residual,
           yang_baxter_residual, j_covariance) > TOL:
        raise AssertionError("coupling violates conservation or coherence")

    print("\n=== physical interaction witness ===")
    charge_superposition = np.array([1.0, 1.0, 0.0], dtype=complex) / np.sqrt(2.0)
    right_plus = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)
    input_state = np.kron(charge_superposition, right_plus)
    output_state = controlled @ input_state
    reduced_charge = partial_trace_right_state(output_state, 3, 2)
    purity = float(np.trace(reduced_charge @ reduced_charge).real)
    linear_entropy = 1.0 - purity
    von_neumann_entropy = entropy_bits(reduced_charge)
    state_schmidt_rank = int(np.linalg.matrix_rank(
        output_state.reshape(3, 2), tol=1e-10
    ))
    operator_schmidt_rank = algebra_span_rank(
        tuple(right_clock(y) for y in range(3))
    )
    # The faithful representation accumulates to the conserved total y.
    # Hence different total sectors entangle with the qubit, while distinct
    # microscopic histories with the same total charge do not.  This is the
    # superselection caveat on the interaction claim.
    inter_sector_linear, inter_sector_bits = two_label_entanglement(
        right_clock(0), right_clock(1)
    )
    intra_sector_linear, intra_sector_bits = two_label_entanglement(
        right_clock(1), right_clock(1)
    )
    print("reduced charge purity / linear entropy    : %.6f / %.6f" %
          (purity, linear_entropy))
    print("entanglement entropy (bits)               : %.6f" %
          von_neumann_entropy)
    print("state / operator Schmidt rank             : %d / %d" %
          (state_schmidt_rank, operator_schmidt_rank))
    print("inter-total-sector linear entropy         : %.6f" %
          inter_sector_linear)
    print("fixed-total-sector linear entropy         : %.6f" %
          intra_sector_linear)
    if linear_entropy < 0.1 or von_neumann_entropy < 0.1:
        raise AssertionError("right action is a product or negligible interaction")
    if state_schmidt_rank != 2 or operator_schmidt_rank != 2:
        raise AssertionError("coupling lacks a genuine controlled interaction")
    if inter_sector_linear < 0.1 or intra_sector_linear > TOL:
        raise AssertionError("superselection-sector diagnostic failed")

    print("\n=== falsifying controls ===")
    # Trivial representation: path-safe but not an interaction.
    trivial_controlled = np.eye(6, dtype=complex)
    trivial_output = trivial_controlled @ input_state
    trivial_rho = partial_trace_right_state(trivial_output, 3, 2)
    trivial_entropy = 1.0 - float(np.trace(trivial_rho @ trivial_rho).real)

    # A nonrepresentation does not respect incidence addition.
    bad_map = (I2, ROTATION, I2)
    group_law_defect = max(
        max_abs(bad_map[(a + b) % 3] - bad_map[a] @ bad_map[b])
        for a in range(3) for b in range(3)
    )

    # Noncommuting right actions for the two events survive the left erasure
    # and restore path dependence.
    angle = 0.37
    rx = np.cos(angle) * I2 + 1j * np.sin(angle) * X2
    rz = np.cos(angle) * I2 + 1j * np.sin(angle) * Z2
    bad1 = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
    bad2 = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
    for block, spin in enumerate(SCALAR_SPINS):
        bad1[block, block] = spin
        bad2[block, block] = spin
    bad1[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(R, rx)
    bad2[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(F @ R @ F, rz)
    noncommuting_path_defect = 0.0
    for unit in matrix_units(TUBE_DIM):
        upper = tube_expectation(
            (bad2 @ bad1).conj().T @ unit @ (bad2 @ bad1)
        )
        lower = tube_expectation(
            (bad1 @ bad2).conj().T @ unit @ (bad1 @ bad2)
        )
        noncommuting_path_defect = max(
            noncommuting_path_defect, max_abs(upper - lower)
        )

    erased_left_coherence = abs(np.trace(ROTATION) / 2.0)
    print("trivial-control linear entropy            : %.6f" % trivial_entropy)
    print("nonrepresentation group-law defect        : %.6f" % group_law_defect)
    print("noncommuting-right path defect             : %.6f" %
          noncommuting_path_defect)
    print("same Z3 action on erased-left coherence   : %.6f" %
          erased_left_coherence)
    if trivial_entropy > TOL:
        raise AssertionError("trivial control spuriously entangles")
    if min(group_law_defect, noncommuting_path_defect) < 0.1:
        raise AssertionError("falsifying control did not fail")
    if erased_left_coherence > 0.9:
        raise AssertionError("erased-left control spuriously preserves coherence")

    result = {
        "experiment": "Z3-controlled dynamics on Fibonacci tube-right M2",
        "right_action": {
            "z3_residual": z3_residual,
            "reflection_residual": reflection_residual,
            "dihedral_residual": dihedral_residual,
            "characters": {key: [value.real, value.imag]
                           for key, value in characters.items()},
            "generated_algebra_rank": generated_rank,
            "faithful_equivalence_classes": equivalence_classes,
        },
        "diamond": {
            "physical_charge_sectors": 81,
            "charge_coherence_blocks": 6561,
            "raw_path_defect": raw_defect,
            "post_expectation_residual": path_residual,
            "effective_map_residual": formula_residual,
        },
        "coherence": {
            "conservation_residual": conservation_residual,
            "locality_residual": locality_residual,
            "yang_baxter_residual": yang_baxter_residual,
            "j_covariance": j_covariance,
        },
        "interaction": {
            "reduced_charge_purity": purity,
            "linear_entropy": linear_entropy,
            "von_neumann_entropy_bits": von_neumann_entropy,
            "state_schmidt_rank": state_schmidt_rank,
            "operator_schmidt_rank": operator_schmidt_rank,
            "inter_total_sector_linear_entropy": inter_sector_linear,
            "inter_total_sector_entropy_bits": inter_sector_bits,
            "fixed_total_sector_linear_entropy": intra_sector_linear,
            "fixed_total_sector_entropy_bits": intra_sector_bits,
        },
        "controls": {
            "trivial_linear_entropy": trivial_entropy,
            "nonrepresentation_group_law_defect": group_law_defect,
            "noncommuting_right_path_defect": noncommuting_path_defect,
            "erased_left_coherence_modulus": erased_left_coherence,
        },
        "interpretation": (
            "The incidence character doublet acts as the standard S3 irrep "
            "inside the tube-right M2. This gives a genuine, entangling, "
            "path-covariant interaction between coherent total-charge sectors "
            "and the protected qubit. Within a fixed total-charge sector the "
            "tree causet has no internal holonomy and the action is identical. "
            "It is also still one-way: the right state does not yet alter CST "
            "growth weights."
        ),
    }
    output = HERE / "cst_fibonacci_right_coupling.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("\nVERDICT")
    print("The minimal retained-right coupling passes.  The Z3 clock pair and the")
    print("tube qubit are the same standard S3 doublet, and the controlled action")
    print("entangles distinct coherent total-charge sectors while remaining exactly")
    print("path covariant.  It is trivial inside a fixed total sector because the V")
    print("causet is a tree.  A Hasse cycle is the next minimal arena for local")
    print("intra-sector coupling and eventual quantum -> growth backreaction.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
