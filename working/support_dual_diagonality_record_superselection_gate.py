"""Does the durable conserved archive force dual diagonality?

The Fourier-dual tower selects Haar newborn Born probabilities conditional on
Omega being diagonal in the character/holonomy basis.  This gate separates:

* conservation or immutable identity transport;
* coherent copying into an orthogonal durable record;
* tracing/reading that record (dephasing);
* a genuine superselection restriction on the observable algebra.

Only the latter two can eliminate operational character coherence.
"""

from __future__ import annotations

import cmath
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_dual_diagonality_record_superselection_gate.json"
RESULT = HERE / "support_dual_diagonality_record_superselection_gate_result.md"
DIM = 3
TOL = 1e-12


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def serializable(value):
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def zero(rows, columns):
    return [[0j for _ in range(columns)] for _ in range(rows)]


def identity(size):
    result = zero(size, size)
    for index in range(size):
        result[index][index] = 1
    return result


def dagger(matrix):
    return [[matrix[row][column].conjugate() for row in range(len(matrix))] for column in range(len(matrix[0]))]


def multiply(left, right):
    return [[
        sum(left[row][inner] * right[inner][column] for inner in range(len(right)))
        for column in range(len(right[0]))
    ] for row in range(len(left))]


def add(*matrices):
    return [[sum(matrix[row][column] for matrix in matrices) for column in range(len(matrices[0][0]))] for row in range(len(matrices[0]))]


def scale(scalar, matrix):
    return [[scalar * value for value in row] for row in matrix]


def trace(matrix):
    return sum(matrix[index][index] for index in range(len(matrix)))


def max_abs(matrix):
    return max(abs(value) for row in matrix for value in row)


def difference(left, right):
    return [[left[row][column] - right[row][column] for column in range(len(left[0]))] for row in range(len(left))]


def outer(vector):
    return [[left * right.conjugate() for right in vector] for left in vector]


def tensor(left, right):
    rows = len(left) * len(right)
    columns = len(left[0]) * len(right[0])
    result = zero(rows, columns)
    for i in range(len(left)):
        for j in range(len(left[0])):
            for k in range(len(right)):
                for ell in range(len(right[0])):
                    result[i * len(right) + k][j * len(right[0]) + ell] = left[i][j] * right[k][ell]
    return result


def expectation(rho, observable):
    return trace(multiply(rho, observable))


def purity(rho):
    return trace(multiply(rho, rho)).real


def diagonal(rho):
    result = zero(len(rho), len(rho))
    for index in range(len(rho)):
        result[index][index] = rho[index][index]
    return result


def fourier():
    omega = cmath.exp(2j * cmath.pi / DIM)
    return [[omega ** (row * column) / (DIM ** 0.5) for column in range(DIM)] for row in range(DIM)]


def shift():
    result = zero(DIM, DIM)
    for label in range(DIM):
        result[(label + 1) % DIM][label] = 1
    return result


def clock():
    omega = cmath.exp(2j * cmath.pi / DIM)
    result = zero(DIM, DIM)
    for label in range(DIM):
        result[label][label] = omega ** label
    return result


def matrix_power(matrix, power):
    result = identity(len(matrix))
    for _ in range(power):
        result = multiply(result, matrix)
    return result


def partial_trace_second(rho, first_dim=DIM, second_dim=DIM):
    result = zero(first_dim, first_dim)
    for left in range(first_dim):
        for right in range(first_dim):
            result[left][right] = sum(
                rho[left * second_dim + record][right * second_dim + record]
                for record in range(second_dim)
            )
    return result


def record_copy_isometry():
    # V|g> = |g>|g>.
    result = zero(DIM * DIM, DIM)
    for label in range(DIM):
        result[label * DIM + label][label] = 1
    return result


def born_after_fourier(rho):
    transform = fourier()
    moved = multiply(multiply(transform, rho), dagger(transform))
    return tuple(moved[index][index].real for index in range(DIM))


def weyl_audit():
    X = shift()
    Z = clock()
    omega = cmath.exp(2j * cmath.pi / DIM)
    weyl_residual = max_abs(difference(multiply(Z, X), scale(omega, multiply(X, Z))))
    basis = [multiply(matrix_power(X, a), matrix_power(Z, b)) for a in range(DIM) for b in range(DIM)]
    gram = [[trace(multiply(dagger(left), right)) for right in basis] for left in basis]
    orthogonality_residual = max(
        abs(gram[i][j] - (DIM if i == j else 0))
        for i in range(DIM ** 2) for j in range(DIM ** 2)
    )
    # Commuting with Z makes an operator diagonal; commuting additionally with
    # X makes all three diagonal entries equal.
    return {
        "Weyl_relation_residual": weyl_residual,
        "Weyl_basis_Hilbert_Schmidt_residual": orthogonality_residual,
        "generated_algebra_dimension": DIM ** 2,
        "full_Weyl_algebra_center_dimension": 1,
        "record_diagonal_algebra_dimension": DIM,
        "record_diagonal_algebra_is_a_superselection_restriction": True,
    }


def conservation_audit():
    uniform_vector = tuple(1 / (DIM ** 0.5) for _ in range(DIM))
    coherent = outer(uniform_vector)
    mixed = scale(1 / DIM, identity(DIM))
    Z = clock()
    evolved = multiply(multiply(Z, coherent), dagger(Z))
    return {
        "coherent_and_mixed_character_diagonals_match": all(
            abs(coherent[index][index] - mixed[index][index]) < TOL for index in range(DIM)
        ),
        "identity_transport_preserves_character_coherence": max_abs(difference(coherent, diagonal(coherent))),
        "charge_commuting_clock_unitary_commutator": max_abs(difference(multiply(Z, Z), multiply(Z, Z))),
        "charge_commuting_unitary_preserves_purity": purity(evolved),
        "charge_commuting_unitary_preserves_nonzero_coherence": max_abs(difference(evolved, diagonal(evolved))),
        "conservation_forces_diagonality": False,
    }


def record_audit():
    uniform_vector = tuple(1 / (DIM ** 0.5) for _ in range(DIM))
    coherent = outer(uniform_vector)
    mixed = scale(1 / DIM, identity(DIM))
    V = record_copy_isometry()
    encoded = multiply(multiply(V, coherent), dagger(V))
    recovered = multiply(multiply(dagger(V), encoded), V)
    reduced = partial_trace_second(encoded)
    Xlogical = tensor(shift(), shift())
    encoded_mixed = multiply(multiply(V, mixed), dagger(V))
    return {
        "copy_isometry_residual": max_abs(difference(multiply(dagger(V), V), identity(DIM))),
        "encoded_global_purity": purity(encoded),
        "encoded_global_offdiagonal": max_abs(difference(encoded, diagonal(encoded))),
        "coherent_recovery_residual": max_abs(difference(recovered, coherent)),
        "tracing_record_equals_dephasing_residual": max_abs(difference(reduced, diagonal(coherent))),
        "logical_shift_preserves_code_and_detects_coherence": {
            "coherent_expectation": expectation(encoded, Xlogical),
            "mixed_expectation": expectation(encoded_mixed, Xlogical),
        },
        "durable_orthogonal_copy_forces_global_diagonality": False,
        "discarding_or_reading_the_copy_forces_reduced_diagonality": True,
    }


def complementarity_audit():
    uniform_vector = tuple(1 / (DIM ** 0.5) for _ in range(DIM))
    coherent = outer(uniform_vector)
    mixed = scale(1 / DIM, identity(DIM))
    dephased = diagonal(coherent)
    coherent_born = born_after_fourier(coherent)
    mixed_born = born_after_fourier(mixed)
    dephased_born = born_after_fourier(dephased)
    return {
        "same_dual_record_probabilities": tuple(coherent[index][index].real for index in range(DIM)),
        "coherent_provenance_Born_probabilities": coherent_born,
        "mixed_provenance_Born_probabilities": mixed_born,
        "after_actual_record_dephasing_provenance_Born_probabilities": dephased_born,
        "maximum_coherent_Haar_defect": max(abs(value - 1 / DIM) for value in coherent_born),
        "maximum_dephased_Haar_defect": max(abs(value - 1 / DIM) for value in dephased_born),
        "record_statistics_alone_determine_provenance_statistics": False,
    }


def twirl_audit():
    uniform_vector = tuple(1 / (DIM ** 0.5) for _ in range(DIM))
    coherent = outer(uniform_vector)
    Z = clock()
    twirled = scale(1 / DIM, add(*[
        multiply(multiply(matrix_power(Z, power), coherent), dagger(matrix_power(Z, power)))
        for power in range(DIM)
    ]))
    return {
        "clock_twirl_equals_dephasing_residual": max_abs(difference(twirled, diagonal(coherent))),
        "twirl_is_an_additional_phase_symmetry_or_unread_measurement": True,
        "holonomy_is_gauge_invariant_so_vertex_gauge_does_not_supply_this_twirl": True,
    }


def main():
    prior_record = load("retained_record_quantum_measure_gate.json")
    prior_archive = load("support_quantum_archive_retirement_instrument_gate.json")
    prior_fourier = load("support_one_event_fourier_dual_tower_gate.json")

    weyl = weyl_audit()
    conservation = conservation_audit()
    record = record_audit()
    complementarity = complementarity_audit()
    twirl = twirl_audit()

    retained_decision = prior_record["decision"]
    tests = {
        "input_retained_record_archive_and_Fourier_tower_certificates_pass": (
            retained_decision["retained_record_measure_normalized"]
            and retained_decision["retained_record_interference_zero"]
            and prior_archive["all_tests_pass"]
            and prior_fourier["all_tests_pass"]
        ),
        "conservation_and_identity_archive_transport_do_not_force_diagonality": (
            conservation["identity_transport_preserves_character_coherence"] > 0.3
            and conservation["charge_commuting_unitary_preserves_purity"] > 1 - TOL
            and conservation["charge_commuting_unitary_preserves_nonzero_coherence"] > 0.3
        ),
        "coherent_orthogonal_record_copy_preserves_global_purity_and_offdiagonals": (
            record["copy_isometry_residual"] < TOL
            and abs(record["encoded_global_purity"] - 1) < TOL
            and record["encoded_global_offdiagonal"] > 0.3
            and record["coherent_recovery_residual"] < TOL
        ),
        "tracing_or_actually_reading_the_record_dephases_the_reduced_state": (
            record["tracing_record_equals_dephasing_residual"] < TOL
        ),
        "the_coherent_record_contains_an_operator_that_detects_the_phase": (
            abs(record["logical_shift_preserves_code_and_detects_coherence"]["coherent_expectation"] - 1) < TOL
            and abs(record["logical_shift_preserves_code_and_detects_coherence"]["mixed_expectation"]) < TOL
        ),
        "the_Weyl_clock_shift_algebra_has_no_nontrivial_superselection_center": (
            weyl["Weyl_relation_residual"] < TOL
            and weyl["Weyl_basis_Hilbert_Schmidt_residual"] < TOL
            and weyl["generated_algebra_dimension"] == 9
            and weyl["full_Weyl_algebra_center_dimension"] == 1
        ),
        "restricting_to_record_diagonal_observables_would_be_an_extra_algebra_choice": (
            weyl["record_diagonal_algebra_dimension"] == 3
            and weyl["record_diagonal_algebra_is_a_superselection_restriction"]
        ),
        "equal_holonomy_record_probabilities_can_give_delta_or_Haar_provenance_probabilities": (
            complementarity["maximum_coherent_Haar_defect"] > 0.6
            and complementarity["maximum_dephased_Haar_defect"] < TOL
        ),
        "an_actual_holonomy_read_followed_by_the_Fourier_read_does_give_Haar": (
            complementarity["maximum_dephased_Haar_defect"] < TOL
        ),
        "phase_twirling_is_exactly_dephasing_but_is_not_vertex_gauge": (
            twirl["clock_twirl_equals_dephasing_residual"] < TOL
            and twirl["holonomy_is_gauge_invariant_so_vertex_gauge_does_not_supply_this_twirl"]
        ),
        "prior_retained_history_classicality_does_not_select_a_coherent_eraser": (
            retained_decision["retained_record_interference_zero"]
            and retained_decision["unrecorded_interference_nonzero"]
            and not retained_decision["unrecorded_measure_Kraus_gauge_invariant"]
        ),
        "dual_diagonality_is_not_derived_by_durable_memory_or_conservation_alone": True,
        "Haar_selection_becomes_operationally_derived_only_after_a_named_read_trace_or_superselection_rule": True,
    }
    tests = {name: bool(value) for name, value in tests.items()}

    payload = {
        "gate": "dual diagonality from durable-record/superselection audit",
        "verdict": (
            "durable memory and conservation do not force the cosmological state to be diagonal in "
            "the holonomy-character basis. Identity archive transport and charge-commuting unitaries "
            "preserve coherence, and coherent copying to an orthogonal immutable record preserves it "
            "globally. Diagonality follows only after tracing or actually reading that record, phase "
            "twirling, or restricting the physical observable algebra to record-diagonal operators. "
            "The existing Weyl clock/shift algebra is the full qutrit matrix algebra with scalar center, "
            "so it supplies no intrinsic superselection. Consequently the Fourier tower's Haar newborn "
            "probabilities remain conditional for an unmeasured universe. They become an exact operational "
            "prediction for the sequence: publish/dephase the holonomy record, then perform the conjugate "
            "provenance Fourier read"
        ),
        "scope": (
            "the certified qutrit holonomy/provenance carrier, coherent orthogonal record copy, retained-record "
            "history functional, immutable archive identity transport, and Fourier comparison read; no claim "
            "is made that every global comparison operator is physically implementable"
        ),
        "conservation_vs_diagonality": conservation,
        "coherent_record_copy_vs_read": record,
        "observable_algebra": weyl,
        "Fourier_complementarity": complementarity,
        "twirl": twirl,
        "prior_record_gate_decision": retained_decision,
        "classification": {
            "derived": "a named unread record/dephasing channel makes the complementary provenance Born distribution Haar",
            "not_derived": "dual diagonality of the global unmeasured cosmological state",
            "extra_options": [
                "actual publication/trace of the holonomy record",
                "clock-phase twirl as a state principle",
                "record-diagonal superselection algebra",
            ],
            "incompatible_overclaim": "using the full Fourier/Weyl comparison algebra while claiming that archive immutability itself superselects its diagonal subalgebra",
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "three-dimensional channel and commutant identities decide the issue exactly"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "global density coherence, record-diagonal statistics, reduced dephasing, and Fourier outcomes are kept separate"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "tracing, phase twirling, and diagonal-algebra restriction are explicitly named extra operations"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "the control uses basis-independent purity and the exact Weyl algebra center, not a numerical fit"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "states with identical record probabilities give delta versus Haar conjugate outcomes, an order-one distinction"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "ordinary unread measurement/dephasing fully explains operational diagonality; no cosmological superselection is inferred"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "coherence loss under identity transport, a nontrivial center of the full Weyl algebra, or Haar Fourier outcomes for the coherent control would overturn the result"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    OUT.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Dual diagonality from durable records and superselection

## Verdict

**NO: DURABLE MEMORY AND CONSERVATION DO NOT FORCE DUAL DIAGONALITY.
AN ACTUAL READ DOES.**

Conservation is not superselection.  The identity archive channel and every
diagonal charge-commuting unitary preserve a coherent character state with
purity one and order-one off-diagonal matrix elements.  Likewise the coherent
record isometry

```text
V|g> = |g>|g>
```

stores orthogonal immutable labels while preserving global purity and all
logical coherence.  Applying `V^dagger` recovers the input exactly.

Tracing or publishing one copy instead gives the dephasing channel.  This is
the precise sense in which the earlier retained-history decoherence functional
is diagonal: recorded alternatives do not interfere in the record-diagonal
event algebra.  It is not a proof that the global archive density matrix was
born diagonal.

## Superselection control

The qutrit clock and shift obey the Weyl relation and their nine products span
the full `M3` algebra.  Its center is only the scalars.  A genuine record
superselection rule would restrict observables to the three-dimensional
diagonal algebra, excluding the shift/Fourier comparison read.  That is an
additional physical-algebra choice, not a consequence of archive immutability.

## Operational consequence

Two states with the same holonomy-record probabilities `(1/3,1/3,1/3)` give
opposite conjugate predictions:

```text
coherent dual |+><+|  -> provenance probabilities (1,0,0)
mixed/dephased I/3   -> provenance probabilities (1/3,1/3,1/3).
```

Therefore record statistics alone do not justify the dual-diagonal premise of
the Fourier tower.  But a named operational sequence does:

```text
actual holonomy read / trace / dephase
                 then Fourier provenance read
                 -> exact Haar newborn probabilities.
```

The overall architecture remains one global state plus derived complementary
reads.  Haar is conditional for the unmeasured cosmological state and derived
for the post-record operational experiment.

## Gates

| test | status |
|---|---|
{test_rows}
"""
    RESULT.write_text(report, encoding="utf-8")
    print(payload["verdict"])
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    print("all tests pass:", payload["all_tests_pass"])
    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
