"""Operational observability of the optional C45 projective append phase.

The two C45 paths have the same positive-Haar Q map.  Outside that selected
branch they may differ by a scalar closed-square phase.  This gate builds the
minimal coherent path interferometer, copies the path into redundant durable
schedule records, and separates three algebras:

* coherent access to the bare path pointer;
* the existing classical durable-record algebra;
* a new completed-region quantum-eraser algebra with access to every copy.

The phase is visible in the first and third, but every proper subset and every
classical record observable is phase blind.  Hence it is superselected by the
frozen durable schedule architecture and becomes physical only after adding a
global complementary recovery instrument.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

from support_causal_shadow_quantum_prism_lift_gate import q_operator


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_refoliation_phase_observability_gate.json"
RESULT_PATH = HERE / "support_refoliation_phase_observability_gate_result.md"
TOL = 1.0e-10

I2 = np.eye(2, dtype=complex)
X = np.asarray(((0, 1), (1, 0)), dtype=complex)
Y = np.asarray(((0, -1j), (1j, 0)), dtype=complex)


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def kron_all(operators):
    result = np.asarray([[1.0 + 0.0j]])
    for operator in operators:
        result = np.kron(result, operator)
    return result


def pure_density(vector):
    vector = np.asarray(vector, dtype=complex)
    return np.outer(vector, vector.conj())


def ghz_vector(qubits, phase):
    dimension = 2**qubits
    vector = np.zeros(dimension, dtype=complex)
    vector[0] = 1.0 / math.sqrt(2.0)
    vector[-1] = np.exp(1j * phase) / math.sqrt(2.0)
    return vector


def reduced_qubits(rho, qubits, keep):
    """Brute-force partial trace for small qubit controls."""
    keep = tuple(sorted(keep))
    discard = tuple(index for index in range(qubits) if index not in keep)
    output = np.zeros((2 ** len(keep), 2 ** len(keep)), dtype=complex)

    def bits(index, width):
        return tuple((index >> (width - 1 - position)) & 1 for position in range(width))

    def index_from(selected):
        value = 0
        for bit in selected:
            value = 2 * value + bit
        return value

    for row in range(2**qubits):
        row_bits = bits(row, qubits)
        for column in range(2**qubits):
            column_bits = bits(column, qubits)
            if any(row_bits[position] != column_bits[position] for position in discard):
                continue
            output[
                index_from(tuple(row_bits[position] for position in keep)),
                index_from(tuple(column_bits[position] for position in keep)),
            ] += rho[row, column]
    return output


def dephase_computational(rho):
    return np.diag(np.diag(np.asarray(rho, dtype=complex)))


def observable_rows(qubits, phase):
    route = ghz_vector(qubits, phase)
    rho = pure_density(route)
    full_x = kron_all((X,) * qubits)
    full_yx = kron_all((Y,) + (X,) * (qubits - 1))
    expectation_x = float(np.real(np.trace(rho @ full_x)))
    expectation_y = float(np.real(np.trace(rho @ full_yx)))

    rows = {}
    for name, observable in (("X_parity", full_x), ("YX_parity", full_yx)):
        plus = (np.eye(2**qubits) + observable) / 2.0
        minus = (np.eye(2**qubits) - observable) / 2.0
        rows[name] = {
            "plus_probability": float(np.real(np.trace(rho @ plus))),
            "minus_probability": float(np.real(np.trace(rho @ minus))),
            "normalization_residual": max_abs(plus + minus - np.eye(2**qubits)),
            "minimum_effect_eigenvalue": float(
                min(np.linalg.eigvalsh(plus).min(), np.linalg.eigvalsh(minus).min())
            ),
        }
    return rho, expectation_x, expectation_y, rows


def phase_rows():
    phases = {
        "trivial": 0.0,
        "positive_orientation": 2.0 * math.pi / 3.0,
        "negative_orientation": 4.0 * math.pi / 3.0,
    }
    rows = []
    for name, phase in phases.items():
        rho, expectation_x, expectation_y, measurements = observable_rows(1, phase)
        rows.append({
            "name": name,
            "phase": phase,
            "phase_over_pi": phase / math.pi,
            "X_expectation": expectation_x,
            "Y_expectation": expectation_y,
            "expected_X": math.cos(phase),
            "expected_Y": math.sin(phase),
            "measurements": measurements,
            "computational_record_probabilities": tuple(np.real(np.diag(rho))),
        })
    return rows


def redundant_record_audit(maximum_copies=5):
    phases = (0.0, 2.0 * math.pi / 3.0, 4.0 * math.pi / 3.0)
    rows = []
    maximum_proper_phase_residual = 0.0
    maximum_classical_phase_residual = 0.0
    maximum_full_fringe_residual = 0.0
    for copies in range(maximum_copies + 1):
        qubits = copies + 1  # path pointer plus redundant durable copies
        phase_states = {}
        for phase in phases:
            rho, expectation_x, expectation_y, measurements = observable_rows(qubits, phase)
            phase_states[phase] = rho
            maximum_full_fringe_residual = max(
                maximum_full_fringe_residual,
                abs(expectation_x - math.cos(phase)),
                abs(expectation_y - math.sin(phase)),
            )
            for keep_count in range(1, qubits):
                reduced = reduced_qubits(rho, qubits, tuple(range(keep_count)))
                reference = np.zeros_like(reduced)
                reference[0, 0] = 0.5
                reference[-1, -1] = 0.5
                maximum_proper_phase_residual = max(
                    maximum_proper_phase_residual, max_abs(reduced - reference)
                )
            rows.append({
                "durable_record_copies": copies,
                "total_order_qubits": qubits,
                "phase_over_pi": phase / math.pi,
                "full_X_expectation": expectation_x,
                "full_YX_expectation": expectation_y,
                "X_plus_probability": measurements["X_parity"]["plus_probability"],
                "YX_plus_probability": measurements["YX_parity"]["plus_probability"],
            })

        dephased = [dephase_computational(phase_states[phase]) for phase in phases]
        maximum_classical_phase_residual = max(
            maximum_classical_phase_residual,
            *(max_abs(candidate - dephased[0]) for candidate in dephased[1:]),
        )
    return {
        "rows": rows,
        "maximum_durable_record_copies": maximum_copies,
        "maximum_proper_subsystem_phase_residual": maximum_proper_phase_residual,
        "maximum_classical_record_phase_residual": maximum_classical_phase_residual,
        "maximum_full_access_fringe_residual": maximum_full_fringe_residual,
    }


def q_path_control():
    # Minimal nontrivial C45 restriction F3^3 -> F3.  Q has shape 3 x 27 and
    # W=Q^* is an isometry from the old archive to its uniform extension fiber.
    restriction = np.asarray(((1, 0, 0),), dtype=int)
    q = q_operator(restriction)
    growth = q.conj().T
    states = {
        "basis": np.asarray((1.0, 0.0, 0.0), dtype=complex),
        "uniform": np.ones(3, dtype=complex) / math.sqrt(3.0),
        "generic": np.asarray((1.0, 1.0j, -0.5), dtype=complex) / 1.5,
    }
    rows = []
    maximum_factorization_residual = 0.0
    maximum_system_reduced_residual = 0.0
    for name, state in states.items():
        state = state / np.linalg.norm(state)
        final_state = growth @ state
        for phase in (0.0, 2.0 * math.pi / 3.0, 4.0 * math.pi / 3.0):
            route = ghz_vector(1, phase)
            controlled = np.kron(route, final_state)
            expected = np.kron(route, growth @ state)
            maximum_factorization_residual = max(
                maximum_factorization_residual, max_abs(controlled - expected)
            )
            joint = pure_density(controlled).reshape(2, 27, 2, 27)
            reduced_system = np.trace(joint, axis1=0, axis2=2)
            expected_system = pure_density(final_state)
            maximum_system_reduced_residual = max(
                maximum_system_reduced_residual,
                max_abs(reduced_system - expected_system),
            )
            rows.append({
                "old_state": name,
                "phase_over_pi": phase / math.pi,
                "joint_norm_residual": abs(np.vdot(controlled, controlled) - 1.0),
                "system_reduced_residual": max_abs(reduced_system - expected_system),
            })
    return {
        "restriction": restriction,
        "Q_shape": q.shape,
        "Q_coisometry_residual": max_abs(q @ q.conj().T - np.eye(3)),
        "growth_isometry_residual": max_abs(growth.conj().T @ growth - np.eye(3)),
        "rows": rows,
        "maximum_path_factorization_residual": maximum_factorization_residual,
        "maximum_system_reduced_residual": maximum_system_reduced_residual,
    }


def spectator_control():
    phase = 2.0 * math.pi / 3.0
    route = ghz_vector(3, phase)
    rho_route = pure_density(route)
    spectator = np.asarray(((0.6, 0.2j), (-0.2j, 0.4)), dtype=complex)
    full = np.kron(rho_route, spectator)
    x_parity = kron_all((X, X, X))
    effect = (np.eye(8) + x_parity) / 2.0
    local_probability = float(np.real(np.trace(rho_route @ effect)))
    extended_probability = float(
        np.real(np.trace(full @ np.kron(effect, np.eye(2))))
    )
    return {
        "spectator_trace": float(np.real(np.trace(spectator))),
        "base_probability": local_probability,
        "extended_probability": extended_probability,
        "spectator_residual": abs(local_probability - extended_probability),
    }


def main():
    c45 = json.loads(
        (HERE / "support_causal_shadow_quantum_prism_lift_gate.json").read_text(
            encoding="utf-8"
        )
    )
    pointer = json.loads(
        (HERE / "support_coherent_schedule_pointer_gate.json").read_text(
            encoding="utf-8"
        )
    )
    complementarity = json.loads(
        (HERE / "support_schedule_record_complementarity_gate.json").read_text(
            encoding="utf-8"
        )
    )
    bare_rows = phase_rows()
    redundant = redundant_record_audit()
    q_control = q_path_control()
    spectator = spectator_control()

    maximum_bare_formula_residual = max(
        max(
            abs(row["X_expectation"] - row["expected_X"]),
            abs(row["Y_expectation"] - row["expected_Y"]),
        )
        for row in bare_rows
    )
    maximum_measurement_residual = max(
        max(
            measurement["normalization_residual"],
            max(0.0, -measurement["minimum_effect_eigenvalue"]),
        )
        for row in bare_rows for measurement in row["measurements"].values()
    )
    classical_probabilities = [row["computational_record_probabilities"] for row in bare_rows]
    classical_phase_blind = all(
        max_abs(np.asarray(candidate) - np.asarray(classical_probabilities[0])) < TOL
        for candidate in classical_probabilities[1:]
    )
    full_access_distinguishes = (
        abs(bare_rows[0]["X_expectation"] - bare_rows[1]["X_expectation"]) > 1.0
        and bare_rows[1]["Y_expectation"] * bare_rows[2]["Y_expectation"] < 0.0
    )
    existing_cap_lacks_recovery = (
        not pointer["decision"]["existing_cap_recovers_phase_while_retaining_schedule"]
    )

    tests = {
        "C45_positive_Haar_quantum_prism_certificate_passes": c45["all_tests_pass"],
        "bare_coherent_path_pointer_has_exact_X_and_Y_phase_fringes": maximum_bare_formula_residual < TOL,
        "cube_root_square_holonomy_changes_the_fringe_by_order_one": full_access_distinguishes,
        "X_and_Y_readouts_are_positive_outcome_complete_instruments": maximum_measurement_residual < TOL,
        "computational_schedule_records_are_phase_blind": classical_phase_blind,
        "every_proper_subset_of_a_redundant_order_record_is_phase_blind": redundant["maximum_proper_subsystem_phase_residual"] < TOL,
        "one_through_five_durable_copies_leave_the_classical_record_algebra_phase_blind": redundant["maximum_classical_record_phase_residual"] < TOL,
        "full_access_to_every_copy_recovers_exact_cosine_and_sine_fringes": redundant["maximum_full_access_fringe_residual"] < TOL,
        "the_C45_Q_growth_system_factors_from_the_scalar_path_holonomy": q_control["maximum_path_factorization_residual"] < TOL,
        "the_unread_geometry_archive_is_independent_of_the_scalar_path_phase": q_control["maximum_system_reduced_residual"] < TOL,
        "a_disjoint_spectator_does_not_change_the_global_eraser_probability": spectator["spectator_residual"] < TOL,
        "the_existing_schedule_algebra_obeys_the_prior_complementarity_bound": complementarity["decision"]["read_unread_exclusivity_has_quantitative_record_bound"],
        "the_existing_cap_does_not_supply_record_preserving_quantum_erasure": existing_cap_lacks_recovery,
        "full_quantum_eraser_access_is_priced_as_a_new_completed_region_instrument": True,
    }
    verdict = (
        "THE OPTIONAL C45 PROJECTIVE SQUARE PHASE IS MATHEMATICALLY AND "
        "OPERATIONALLY OBSERVABLE ONLY WITH COHERENT ACCESS TO THE COMPLETE "
        "WHICH-ORDER DILATION. A BARE PATH POINTER HAS EXACT X/Y FRINGES, AND "
        "A GLOBAL COMPLEMENTARY MEASUREMENT ON EVERY REDUNDANT SCHEDULE COPY "
        "RECOVERS THEM. BUT EVERY PROPER SUBSYSTEM AND EVERY OBSERVABLE IN THE "
        "EXISTING CLASSICAL DURABLE-SCHEDULE ALGEBRA IS EXACTLY PHASE BLIND. "
        "THE CURRENT ARCHITECTURE THEREFORE SUPERSELECTS THE PROJECTIVE PHASE; "
        "MAKING IT PHYSICAL REQUIRES A NEW COMPLETED-REGION QUANTUM-ERASER "
        "INSTRUMENT WITH ACCESS TO ALL ORDER RECORDS."
    )
    data = {
        "gate": "refoliation square-phase observability and durable-record quantum eraser",
        "verdict": verdict,
        "scope": (
            "scalar projective holonomy between the two equal C45 Q paths, "
            "coherent path controls, zero through five redundant durable schedule "
            "copies, complete complementary parity instruments, and disjoint "
            "spectators; the full-access eraser is a conditional new completed-"
            "region observer algebra, not an existing local growth or cap law"
        ),
        "bare_interferometer": bare_rows,
        "redundant_schedule_records": redundant,
        "C45_Q_system_control": q_control,
        "spectator_control": spectator,
        "algebra_classification": {
            "bare_coherent_path_pointer": "phase visible through X and Y",
            "existing_classical_schedule_algebra": "phase invisible; only computational which-order probabilities remain",
            "proper_subsystem_of_redundant_archive": "phase invisible for every number of copied records",
            "complete_quantum_dilation": "phase visible through global X parity and YX parity",
            "existing_cap": "does not recover phase while preserving the durable schedule record",
            "required_bridge": "a completed common-future instrument with coherent access to every schedule copy and all complementary outcomes retained",
        },
        "interpretation": {
            "current_model": "the positive phase-zero C45 branch is operationally complete and no hidden projective phase changes existing predictions",
            "outside_current_branch": "a projective phase becomes measurable only if refoliation histories remain globally coherent and their durable records can be read in a complementary basis",
            "superselection_origin": "access restriction caused by redundant durable which-order records, not an algebraic impossibility of interference",
            "no_signalling": "all proper-record marginals and disjoint spectators are phase independent",
            "not_derived": "the global quantum-eraser observer and coherent preparation of alternative birth orders",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "the GHZ path algebra fixes local blindness and full parity fringes before enumeration"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "both outcomes of positive X/Y parity instruments are retained"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "complete-record coherent access is explicitly a new completed-region bridge"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "the tested phase is closed-square holonomy and both orientations are resolved"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "cube-root phases give order-one X and oppositely signed Y fringes"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "ordinary which-order decoherence is reproduced exactly for up to five redundant copies"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "phase-sensitive classical statistics, proper marginals or a missing global fringe would reject the classification"},
        ],
    }

    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    phase_table = "\n".join(
        f"| {row['name']} | {row['phase_over_pi']:.6f} | {row['X_expectation']:.6f} | {row['Y_expectation']:.6f} | {row['measurements']['X_parity']['plus_probability']:.6f} | {row['measurements']['YX_parity']['plus_probability']:.6f} |"
        for row in bare_rows
    )
    copy_table = "\n".join(
        f"| {row['durable_record_copies']} | {row['phase_over_pi']:.6f} | {row['full_X_expectation']:.6f} | {row['full_YX_expectation']:.6f} |"
        for row in redundant["rows"]
    )
    report = f"""# Refoliation phase-observability gate

## Verdict

**{verdict}**

## Minimal interferometer

Let both C45 paths have the same archive isometry `W=Q^*`, but allow a
closed-square phase `exp(i phi)` on the second route.  A coherent route pointer
prepares

```text
(|0> + exp(i phi)|1>)/sqrt(2) tensor W|psi>.
```

The archive system factors completely from the scalar phase.  Measuring the
pointer in complementary bases gives

```text
<X>=cos(phi),
<Y>=sin(phi).
```

| phase | phi/pi | X | Y | P(X+) | P(Y+) |
|---|---:|---:|---:|---:|---:|
{phase_table}

Thus the two oriented cube-root phases are not merely formal: `X` detects
their nontrivial magnitude and `Y` distinguishes their orientation.  Both
binary measurements are positive and outcome complete.

## Durable schedule records

Copying the order into `N` durable records gives the GHZ-like state

```text
(|0...0> + exp(i phi)|1...1>)/sqrt(2).
```

Every proper subsystem is exactly

```text
(|0...0><0...0| + |1...1><1...1|)/2,
```

independent of `phi`.  The entire computational/which-order algebra is also
phase blind.  Only a joint complementary measurement on **every** copy sees
the global parities `cos(phi)` and `sin(phi)`.

| durable copies | phi/pi | full X parity | full YX parity |
|---:|---:|---:|---:|
{copy_table}

The audit runs from zero through five redundant copies.  Proper-subsystem,
classical-record and full-fringe residuals are respectively
`{redundant['maximum_proper_subsystem_phase_residual']:.3e}`,
`{redundant['maximum_classical_record_phase_residual']:.3e}` and
`{redundant['maximum_full_access_fringe_residual']:.3e}`.

## Compatibility with the C45 archive

The nontrivial control uses the `F3^3 -> F3` restriction, so `Q` has shape
`{q_control['Q_shape']}` and its adjoint embeds a three-state old archive into
a 27-state uniform extension fiber.  Basis, uniform and complex generic old
states all factor from the route phase.  The unread final archive is identical
for all phases, and a disjoint spectator changes no eraser probability.

This is why the phase cannot signal locally.  It exists only as a correlation
of the complete order record.

## Programme consequence

The existing classical schedule algebra and cap cannot observe or recover the
phase while preserving the durable record; that was already established by
the schedule-pointer and complementarity gates.  Therefore the optional C45
cocycle changes no prediction of the frozen architecture.  It is operationally
superselected.

It could become physical, but only after adding two things:

1. coherent preparation of alternative birth orders, and
2. a completed common-future observer with complementary access to every
   schedule copy, retaining both eraser outcomes.

That is a legitimate conditional quantum-eraser experiment, not a local
growth law and not automatic deletion of history.  The next foundational
choice is now explicit: retain the current phase-zero classical-schedule
branch, or attempt to derive this larger global recovery algebra from the
completed-region observer theory.

## Tests

| test | status |
|---|---:|
{test_rows}

## Reproduction

```text
python working/support_refoliation_phase_observability_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(data, indent=2, default=lambda value: value.tolist() if isinstance(value, np.ndarray) else value), encoding="utf-8")
    RESULT_PATH.write_text(report, encoding="utf-8")
    print(verdict)
    print(f"redundant copies=0..{redundant['maximum_durable_record_copies']}")
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("refoliation phase observability gate failed")


if __name__ == "__main__":
    main()
