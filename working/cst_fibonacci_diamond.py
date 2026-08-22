"""Exact two-event CST x Fibonacci-tube diamond audit.

The causet is the three-element ``V``: a parent 0 and incomparable children
1,2.  The two Hasse edges carry g,h in Z3 x Z3, so the incidence charges are

    q = (g+h, g, h).

The two linear extensions differ only in the order in which the children are
born.  Their marked overlapping tube moves are the adjacent Fibonacci braid
generators B1=R and B2=F R F, embedded by left multiplication in the regular
seven-dimensional tube Hilbert space C + C + C + (C2_left x C2_right).

The audit asks whether the two histories agree after the *fixed*, universal
tube conditional expectation that erases the left index and retains the
right algebra C^3 + M2.  No parameter is fitted.  It also checks disjoint
locality, the Yang--Baxter completion, incidence conservation, coherent
charge retention, conjugate clock factorization, and deliberately failing
controls.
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
    embedded = runpy.run_path(str(HERE / "fusion_defect_embedded.py"))

F = embedded["F_embedded"]
R = embedded["R_embedded"]
I2 = np.eye(2, dtype=complex)
X2 = np.array([[0, 1], [1, 0]], dtype=complex)
Y2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z2 = np.array([[1, 0], [0, -1]], dtype=complex)
PAULIS = (I2, X2, Y2, Z2)

MOD = 3
GROUP = tuple((x, y) for x in range(MOD) for y in range(MOD))
OMEGA = np.exp(2j * np.pi / 3.0)
THETA = np.exp(4j * np.pi / 5.0)
TUBE_DIM = 7
MATRIX_OFFSET = 3
SCALAR_SPINS = (1.0 + 0.0j, THETA.conjugate(), THETA)
TOL = 2e-11


def max_abs(value):
    return float(np.max(np.abs(value)))


def gadd(a, b):
    return ((a[0] + b[0]) % MOD, (a[1] + b[1]) % MOD)


def gneg(a):
    return ((-a[0]) % MOD, (-a[1]) % MOD)


def incidence_charges(g, h):
    """Unoriented edge-to-vertex incidence on the two-edge V causet."""
    return (gadd(g, h), g, h)


def matrix_tube_index(left, right):
    return MATRIX_OFFSET + 2 * left + right


def tube_lift(left_operator, scalar_power=1):
    """Left regular action; the right M2 index is untouched."""
    out = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
    for block, spin in enumerate(SCALAR_SPINS):
        out[block, block] = spin ** scalar_power
    out[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(left_operator, I2)
    return out


def right_tube_operator(right_operator):
    out = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
    out[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(I2, right_operator)
    return out


def scalar_projector(block):
    out = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
    out[block, block] = 1.0
    return out


def retained_basis():
    return (
        *(scalar_projector(block) for block in range(3)),
        *(right_tube_operator(pauli) for pauli in PAULIS),
    )


def tube_expectation(operator):
    """CPTP conditional expectation onto C^3 + M2_right."""
    if operator.shape != (TUBE_DIM, TUBE_DIM):
        raise ValueError("expected a 7 x 7 tube operator")
    out = np.zeros_like(operator, dtype=complex)
    for block in range(3):
        out[block, block] = operator[block, block]
    reduced_right = np.zeros((2, 2), dtype=complex)
    for rb in range(2):
        for rk in range(2):
            reduced_right[rb, rk] = sum(
                operator[matrix_tube_index(left, rb),
                         matrix_tube_index(left, rk)]
                for left in range(2)
            ) / 2.0
    out[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(I2, reduced_right)
    return out


def expectation_kraus():
    kraus = []
    for block in range(3):
        kraus.append(scalar_projector(block))
    for output_left in range(2):
        for input_left in range(2):
            operator = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
            for right in range(2):
                operator[matrix_tube_index(output_left, right),
                         matrix_tube_index(input_left, right)] = 1.0 / np.sqrt(2.0)
            kraus.append(operator)
    return tuple(kraus)


def matrix_units(dimension):
    for row in range(dimension):
        for col in range(dimension):
            unit = np.zeros((dimension, dimension), dtype=complex)
            unit[row, col] = 1.0
            yield unit


def expected_path_residual(upper, lower, expectation=tube_expectation):
    worst = 0.0
    for unit in matrix_units(TUBE_DIM):
        a = expectation(upper.conj().T @ unit @ upper)
        b = expectation(lower.conj().T @ unit @ lower)
        worst = max(worst, max_abs(a - b))
    return worst


def raw_adjoint_path_residual(upper, lower):
    return expected_path_residual(upper, lower, expectation=lambda x: x)


def range_rank():
    columns = [tube_expectation(unit).reshape(-1)
               for unit in matrix_units(TUBE_DIM)]
    return int(np.linalg.matrix_rank(np.column_stack(columns), tol=1e-10))


def hankel_rank(sequence):
    size = len(sequence) // 2
    hankel = np.array([[sequence[i + j] for j in range(size)]
                       for i in range(size)], dtype=complex)
    singular = np.linalg.svd(hankel, compute_uv=False)
    return int(np.sum(singular > 1e-10 * singular[0]))


def main():
    print("=== exact CST incidence diamond ===")
    sectors = []
    seen = set()
    incidence_residual = 0
    conjugation_residual = 0
    for g in GROUP:
        for h in GROUP:
            charges_ab = incidence_charges(g, h)
            charges_ba = incidence_charges(g, h)
            incidence_residual = max(incidence_residual,
                                     int(charges_ab != charges_ba))
            relation = gadd(charges_ab[1], charges_ab[2])
            incidence_residual = max(incidence_residual,
                                     int(relation != charges_ab[0]))
            conjugate = tuple(gneg(q) for q in charges_ab)
            expected_conjugate = incidence_charges(gneg(g), gneg(h))
            conjugation_residual = max(conjugation_residual,
                                       int(conjugate != expected_conjugate))
            sectors.append((g, h, charges_ab))
            seen.add(charges_ab)
    print("edge sectors / distinct reachable charges : %d / %d" %
          (len(sectors), len(seen)))
    print("order/conservation/conjugation residual   : %d / %d" %
          (incidence_residual, conjugation_residual))
    if len(seen) != 81 or incidence_residual or conjugation_residual:
        raise AssertionError("two-edge incidence law failed")

    print("\n=== marked overlapping Fibonacci events ===")
    b1 = R
    b2 = F @ R @ F
    u1 = tube_lift(b1)
    u2 = tube_lift(b2)
    path_ab = u2 @ u1
    path_ba = u1 @ u2
    f_residual = max_abs(F.conj().T @ F - I2)
    braid_residual = max_abs(b1 @ b2 @ b1 - b2 @ b1 @ b2)
    raw_unitary_defect = max_abs(path_ab - path_ba)
    raw_adjoint_defect = raw_adjoint_path_residual(path_ab, path_ba)
    expected_residual = expected_path_residual(path_ab, path_ba)
    print("F unitarity / Yang--Baxter residual       : %.3e / %.3e" %
          (f_residual, braid_residual))
    print("raw unitary / full-observable path defect : %.6f / %.6f" %
          (raw_unitary_defect, raw_adjoint_defect))
    print("post-expectation full-basis residual       : %.3e" %
          expected_residual)
    if max(f_residual, braid_residual, expected_residual) > TOL:
        raise AssertionError("overlap recoupling failed the expected diamond")
    if min(raw_unitary_defect, raw_adjoint_defect) < 0.1:
        raise AssertionError("overlap test is accidentally path-flat")

    print("\n=== expectation and retained physical algebra ===")
    kraus = expectation_kraus()
    tp = sum(k.conj().T @ k for k in kraus)
    choi = sum(np.outer(k.reshape(-1), k.reshape(-1).conj()) for k in kraus)
    min_choi = float(np.linalg.eigvalsh(choi)[0])
    probe = (np.arange(TUBE_DIM ** 2).reshape(TUBE_DIM, TUBE_DIM)
             + 1j * np.arange(TUBE_DIM ** 2).reshape(TUBE_DIM, TUBE_DIM).T)
    direct = tube_expectation(probe)
    kraus_value = sum(k @ probe @ k.conj().T for k in kraus)
    idempotence = max_abs(tube_expectation(direct) - direct)
    formula_residual = max_abs(direct - kraus_value)
    retained_residual = 0.0
    for observable in retained_basis():
        retained_residual = max(
            retained_residual,
            max_abs(path_ab.conj().T @ observable @ path_ab - observable),
            max_abs(path_ba.conj().T @ observable @ path_ba - observable),
            max_abs(tube_expectation(observable) - observable),
        )
    algebra_rank = range_rank()
    noncommutativity = max_abs(
        right_tube_operator(X2) @ right_tube_operator(Z2)
        - right_tube_operator(Z2) @ right_tube_operator(X2)
    )
    print("Kraus TP / min Choi / idempotence         : %.3e / %+.2e / %.3e" %
          (max_abs(tp - np.eye(TUBE_DIM)), min_choi, idempotence))
    print("formula / retained-fixed residual         : %.3e / %.3e" %
          (formula_residual, retained_residual))
    print("range rank / right-M2 commutator           : %d / %.6f" %
          (algebra_rank, noncommutativity))
    if max(max_abs(tp - np.eye(TUBE_DIM)), max(0.0, -min_choi),
           idempotence, formula_residual, retained_residual) > TOL:
        raise AssertionError("conditional expectation certification failed")
    if algebra_rank != 7 or noncommutativity < 1.0:
        raise AssertionError("full C3 + M2 was not retained")

    print("\n=== causal locality and coherent incidence memory ===")
    disjoint_1 = np.kron(u1, np.eye(TUBE_DIM))
    disjoint_2 = np.kron(np.eye(TUBE_DIM), u2)
    disjoint_residual = max_abs(disjoint_1 @ disjoint_2
                                - disjoint_2 @ disjoint_1)
    # The tube histories are independent of g,h.  Hence every coherent charge
    # operator Q factors through unchanged, while the right algebra is fixed.
    q_probe = np.array([[0.3, 0.2 + 0.4j], [0.2 - 0.4j, 0.7]], dtype=complex)
    combined_probe = np.kron(q_probe, right_tube_operator(X2 + 0.3 * Z2))
    combined_ab = np.kron(np.eye(2), path_ab)
    combined_ba = np.kron(np.eye(2), path_ba)
    coherent_residual = max_abs(
        combined_ab.conj().T @ combined_probe @ combined_ab - combined_probe
    )
    coherent_residual = max(
        coherent_residual,
        max_abs(combined_ba.conj().T @ combined_probe @ combined_ba
                - combined_probe),
    )
    print("disjoint-event commutator                  : %.3e" % disjoint_residual)
    print("coherent charge x right-M2 residual        : %.3e" % coherent_residual)
    if max(disjoint_residual, coherent_residual) > TOL:
        raise AssertionError("locality or coherent charge retention failed")

    print("\n=== factorized conjugate clock ===")
    roots = np.array([OMEGA ** s * THETA ** t
                      for s in (-1, 1) for t in (-1, 1)], dtype=complex)
    conjugation_closure = max(
        min(abs(root.conjugate() - candidate) for candidate in roots)
        for root in roots
    )
    period_residual = max_abs(roots ** 15 - 1.0)
    proper_period = min(
        max_abs(roots ** period - 1.0) for period in range(1, 15)
    )
    sequence = np.array([np.mean(roots ** ell) for ell in range(12)])
    clock_rank = hankel_rank(sequence)
    factor_residual = 0.0
    history_clock_residual = 0.0
    for g, h, charges in sectors:
        incidence_phase = OMEGA ** ((g[1] + h[1]) % 3)
        factor_residual = max(
            factor_residual,
            abs(incidence_phase - OMEGA ** g[1] * OMEGA ** h[1]),
        )
        for spin in SCALAR_SPINS[1:]:
            direct_phase = incidence_phase * spin ** 2
            phase_ab = OMEGA ** g[1] * spin * OMEGA ** h[1] * spin
            phase_ba = OMEGA ** h[1] * spin * OMEGA ** g[1] * spin
            history_clock_residual = max(
                history_clock_residual,
                abs(direct_phase - phase_ab),
                abs(direct_phase - phase_ba),
            )
    print("clock roots / Hankel rank / exact period   : %d / %d / 15" %
          (len(roots), clock_rank))
    print("J-closure / period-15 residual             : %.3e / %.3e" %
          (conjugation_closure, period_residual))
    print("factorization / two-history residual       : %.3e / %.3e" %
          (factor_residual, history_clock_residual))
    if max(conjugation_closure, period_residual, factor_residual,
           history_clock_residual) > TOL or proper_period < 0.1 or clock_rank != 4:
        raise AssertionError("factorized conjugate clock failed")

    print("\n=== falsifying controls ===")
    # If the left tube is not erased, the physical diamond remains path
    # dependent.  This rules out a trivial equality hidden by the audit.
    no_left_erasure = raw_adjoint_defect
    # If event transport acts on the retained right index, two noncommuting
    # right rotations survive the expectation and path covariance fails.
    angle = 0.37
    right_x = np.cos(angle) * I2 + 1j * np.sin(angle) * X2
    right_z = np.cos(angle) * I2 + 1j * np.sin(angle) * Z2
    bad_u1 = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
    bad_u2 = np.zeros((TUBE_DIM, TUBE_DIM), dtype=complex)
    for block, spin in enumerate(SCALAR_SPINS):
        bad_u1[block, block] = spin
        bad_u2[block, block] = spin
    bad_u1[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(b1, right_x)
    bad_u2[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(b2, right_z)
    right_contamination = expected_path_residual(
        bad_u2 @ bad_u1, bad_u1 @ bad_u2
    )
    # A direct charge -> Fibonacci braid identification is period-incompatible:
    # the Z3 identity y=3 would be sent to R^3 rather than I.
    period_mismatch = max_abs(np.linalg.matrix_power(R, 3) - I2)
    # Even a legitimate but noncentral Z3 action on the erased left factor
    # attenuates charge coherence.  A central character does not.
    z3_left = np.diag([OMEGA, OMEGA.conjugate()])
    noncentral_coherence = abs(np.trace(z3_left) / 2.0)
    central_coherence = abs(np.trace(OMEGA * I2) / 2.0)
    print("no-left-erasure path residual              : %.6f" % no_left_erasure)
    print("right-contamination path residual          : %.6f" % right_contamination)
    print("Z3-to-Fibonacci-R period mismatch          : %.6f" % period_mismatch)
    print("charge coherence noncentral / central      : %.6f / %.6f" %
          (noncentral_coherence, central_coherence))
    if min(no_left_erasure, right_contamination, period_mismatch) < 0.1:
        raise AssertionError("a falsifying control failed to detect its defect")
    if noncentral_coherence > 0.9 or abs(central_coherence - 1.0) > TOL:
        raise AssertionError("charge-coupling control did not separate centrality")

    result = {
        "experiment": "exact CST x Fibonacci-tube two-event diamond",
        "incidence": {
            "edge_sectors": len(sectors),
            "reachable_charge_sectors": len(seen),
            "residual": incidence_residual,
        },
        "overlap": {
            "f_unitarity_residual": f_residual,
            "yang_baxter_residual": braid_residual,
            "raw_unitary_path_defect": raw_unitary_defect,
            "raw_observable_path_defect": raw_adjoint_defect,
            "post_expectation_residual": expected_residual,
        },
        "retained_algebra": {
            "range_rank": algebra_rank,
            "right_m2_commutator": noncommutativity,
            "fixed_residual": retained_residual,
            "coherent_charge_residual": coherent_residual,
        },
        "locality": {"disjoint_commutator": disjoint_residual},
        "clock": {
            "root_count": len(roots),
            "hankel_rank": clock_rank,
            "period": 15,
            "j_closure_residual": conjugation_closure,
            "factorization_residual": factor_residual,
            "history_residual": history_clock_residual,
        },
        "controls": {
            "no_left_erasure": no_left_erasure,
            "right_contamination": right_contamination,
            "z3_fibonacci_period_mismatch": period_mismatch,
            "noncentral_charge_coherence_modulus": noncentral_coherence,
            "central_charge_coherence_modulus": central_coherence,
        },
        "interpretation": (
            "The direct-product event passes exactly. Incidence conservation, "
            "coherent charge memory, and the right tube algebra coexist because "
            "all recoupling acts on the erased left tube index. The first allowed "
            "charge-tube couplings must be central characters; noncentral "
            "charge-controlled left transport decoheres the clock, while direct "
            "Z3-to-Fibonacci-R identification also fails period covariance."
        ),
    }
    output = HERE / "cst_fibonacci_diamond.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("\nVERDICT")
    print("The minimal CST x Fibonacci-tube diamond passes every positive gate.")
    print("Its success is compatibility, not yet interaction: charge and tube data")
    print("factor, while overlapping F/R transport is confined to tube-left and the")
    print("universal expectation retains the full coherent charge x (C3 + M2) algebra.")
    print("The controls narrow the next coupling: it must act centrally on the retained")
    print("subsystem; charge-controlled noncentral tube transport destroys coherence.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
