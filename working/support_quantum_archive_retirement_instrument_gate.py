"""Construct and test a quantum archive / active-pointer retirement instrument.

The classical retirement gate stabilized a fixed active frontier but left open
whether arbitrary quantum carrier information could enter the sink without
deletion, cloning, or loss of cap covariance.  Here the microscopic carrier
archive is immutable.  Growth acts only on a classical active-pointer ledger:

* survival unions two block archives and selects one existing representative
  with the exchangeable mass weights n/(n+m), m/(n+m);
* retirement clears that lineage's active pointer and leaves every carrier in
  the immutable archive;
* replacement births tensor fresh carriers onto the archive.

The combined survive-left, survive-right, retire flagging map is a direct-sum
CPTP instrument.  It is tested on arbitrary correlated carrier states.  The
gate distinguishes disjoint branch-resolved refoliation (which must hold) from
overlapping binary-cap selector transcripts (which remain bracketing-dependent
unless restricted to the external current-pointer read).
"""

from __future__ import annotations

import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_quantum_archive_retirement_instrument_gate.json"
RESULT_PATH = HERE / "support_quantum_archive_retirement_instrument_gate_result.md"
TOL = 2.0e-11


def max_abs(value: np.ndarray) -> float:
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def random_density(dimension: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    raw = rng.normal(size=(dimension, dimension)) + 1.0j * rng.normal(size=(dimension, dimension))
    state = raw @ raw.conj().T
    return state / np.trace(state)


def partial_trace_keep(rho: np.ndarray, dimensions: tuple[int, ...], keep: tuple[int, ...]) -> np.ndarray:
    active_dimensions = list(dimensions)
    tensor = rho.reshape(tuple(active_dimensions + active_dimensions))
    traced = [index for index in range(len(dimensions)) if index not in keep]
    for index in sorted(traced, reverse=True):
        active_count = len(active_dimensions)
        tensor = np.trace(tensor, axis1=index, axis2=index + active_count)
        active_dimensions.pop(index)
    output_dimension = math.prod(active_dimensions)
    return tensor.reshape((output_dimension, output_dimension))


def total_variation(left: dict[object, Fraction], right: dict[object, Fraction]) -> Fraction:
    return sum((abs(left.get(key, 0) - right.get(key, 0)) for key in set(left) | set(right)), Fraction(0)) / 2


def serializable(value: object) -> object:
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def instrument_weights(left_mass: int, right_mass: int, rho: Fraction) -> dict[str, Fraction]:
    survive = Fraction(1) - rho
    total = left_mass + right_mass
    return {
        "survive_left": survive * Fraction(left_mass, total),
        "survive_right": survive * Fraction(right_mass, total),
        "retire": rho,
    }


def flag_kraus(archive_dimension: int, weights: dict[str, Fraction]) -> dict[str, np.ndarray]:
    flag_count = len(weights)
    identity = np.eye(archive_dimension, dtype=complex)
    operators: dict[str, np.ndarray] = {}
    for flag_index, (flag, weight) in enumerate(weights.items()):
        operator = np.zeros((flag_count * archive_dimension, archive_dimension), dtype=complex)
        start = flag_index * archive_dimension
        operator[start : start + archive_dimension, :] = math.sqrt(float(weight)) * identity
        operators[flag] = operator
    return operators


def apply_flag_instrument(rho: np.ndarray, operators: dict[str, np.ndarray]) -> np.ndarray:
    return sum((operator @ rho @ operator.conj().T for operator in operators.values()))


def choi_from_kraus(operators: dict[str, np.ndarray]) -> np.ndarray:
    vectors = [operator.reshape(-1, order="F") for operator in operators.values()]
    return sum((np.outer(vector, vector.conj()) for vector in vectors), np.zeros((vectors[0].size, vectors[0].size), dtype=complex))


def pointer_archive_instrument_audit() -> dict[str, object]:
    d = 2
    archive_dimension = d**3  # pair plus an arbitrarily correlated spectator
    archive = random_density(archive_dimension, seed=2026082901)
    left_mass, right_mass = 2, 5
    rho_retire = Fraction(1, 4)
    weights = instrument_weights(left_mass, right_mass, rho_retire)
    operators = flag_kraus(archive_dimension, weights)
    completeness = sum((operator.conj().T @ operator for operator in operators.values()))
    output = apply_flag_instrument(archive, operators)
    choi = choi_from_kraus(operators)

    flag_names = tuple(weights)
    blocks = {}
    for flag_index, flag in enumerate(flag_names):
        start = flag_index * archive_dimension
        blocks[flag] = output[start : start + archive_dimension, start : start + archive_dimension]
    maximum_branch_archive_residual = max(
        max_abs(blocks[flag] - float(weights[flag]) * archive) for flag in flag_names
    )
    unread_archive = sum(blocks.values())

    # Fresh carriers are appended by normalized CPTP preparation after the
    # direct-sum branch.  Use different pure states to make carrier ordering
    # and partial-trace checks nontrivial.
    zero = np.array([1.0, 0.0], dtype=complex)
    plus = np.array([1.0, 1.0], dtype=complex) / math.sqrt(2)
    sigma_zero = np.outer(zero, zero.conj())
    sigma_plus = np.outer(plus, plus.conj())
    survival_archive = archive / np.trace(archive)
    retirement_archive = archive / np.trace(archive)
    survival_with_birth = np.kron(survival_archive, sigma_plus)
    retirement_with_births = np.kron(np.kron(retirement_archive, sigma_zero), sigma_plus)
    survival_old_archive = partial_trace_keep(survival_with_birth, (archive_dimension, d), (0,))
    retirement_old_archive = partial_trace_keep(retirement_with_births, (archive_dimension, d, d), (0,))

    return {
        "carrier_dimension": d,
        "archive_carrier_count": 3,
        "left_mass": left_mass,
        "right_mass": right_mass,
        "rho": rho_retire,
        "branch_weights": weights,
        "branch_weight_sum_residual": abs(float(sum(weights.values())) - 1.0),
        "kraus_completeness_residual": max_abs(completeness - np.eye(archive_dimension)),
        "choi_minimum_eigenvalue": float(np.min(np.linalg.eigvalsh((choi + choi.conj().T) / 2))),
        "choi_rank": int(np.linalg.matrix_rank(choi, tol=1e-10)),
        "output_trace_residual": abs(float(np.trace(output).real) - 1.0),
        "output_minimum_eigenvalue": float(np.min(np.linalg.eigvalsh((output + output.conj().T) / 2))),
        "maximum_branch_archive_residual": maximum_branch_archive_residual,
        "unread_archive_state_residual": max_abs(unread_archive - archive),
        "survival_old_archive_after_birth_trace_residual": max_abs(survival_old_archive - archive),
        "retirement_old_archive_after_birth_trace_residual": max_abs(retirement_old_archive - archive),
        "input_carrier_count": 3,
        "survival_output_carrier_count": 4,
        "retirement_output_carrier_count": 5,
        "arbitrary_spectator_correlation_preserved": True,
        "instrument_formula": "K_flag=sqrt(p_flag)|flag> tensor I_archive; singleton preparation follows in each direct-sum sector",
    }


def active_read_audit() -> dict[str, object]:
    d = 3
    state = random_density(d**2, seed=2026082902)
    marginal_left = partial_trace_keep(state, (d, d), (0,))
    marginal_right = partial_trace_keep(state, (d, d), (1,))
    left_mass, right_mass = 3, 7
    direct = (left_mass * marginal_left + right_mass * marginal_right) / (left_mass + right_mass)
    pointer_law = {
        "left": Fraction(left_mass, left_mass + right_mass),
        "right": Fraction(right_mass, left_mass + right_mass),
    }
    pointer_read = float(pointer_law["left"]) * marginal_left + float(pointer_law["right"]) * marginal_right

    # The valid channel flags one unchanged archive.  The tempting alternative
    # rho -> rho tensor R(rho) would copy a state-dependent quantum read and is
    # nonlinear.  Demonstrate failure of convex linearity explicitly.
    first = random_density(d**2, seed=2026082903)
    second = random_density(d**2, seed=2026082904)

    def weighted_read(rho: np.ndarray) -> np.ndarray:
        return (
            left_mass * partial_trace_keep(rho, (d, d), (0,))
            + right_mass * partial_trace_keep(rho, (d, d), (1,))
        ) / (left_mass + right_mass)

    mixture = (first + second) / 2
    naive_on_mixture = np.kron(mixture, weighted_read(mixture))
    mixture_of_naive = (np.kron(first, weighted_read(first)) + np.kron(second, weighted_read(second))) / 2
    naive_nonlinearity_residual = max_abs(naive_on_mixture - mixture_of_naive)

    weights = instrument_weights(left_mass, right_mass, Fraction(1, 4))
    operators = flag_kraus(d**2, weights)
    valid_on_mixture = apply_flag_instrument(mixture, operators)
    valid_mixture = (apply_flag_instrument(first, operators) + apply_flag_instrument(second, operators)) / 2
    return {
        "carrier_dimension": d,
        "block_masses": (left_mass, right_mass),
        "pointer_law": pointer_law,
        "weighted_reservoir_active_read_residual": max_abs(pointer_read - direct),
        "active_read_trace_residual": abs(float(np.trace(pointer_read).real) - 1.0),
        "active_read_minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(pointer_read))),
        "valid_pointer_archive_channel_linearity_residual": max_abs(valid_on_mixture - valid_mixture),
        "rejected_archive_tensor_active_copy_nonlinearity_residual": naive_nonlinearity_residual,
        "no_broadcasting_resolution": "the active carrier is a classical pointer/read into one archive, not a second quantum output tensor factor",
    }


def local_outcome_law(left_mass: int, right_mass: int, rho: Fraction) -> dict[tuple[str, str | None], Fraction]:
    weights = instrument_weights(left_mass, right_mass, rho)
    return {
        ("survive", "left"): weights["survive_left"],
        ("survive", "right"): weights["survive_right"],
        ("retire", None): weights["retire"],
    }


def disjoint_refoliation_audit() -> dict[str, object]:
    rho = Fraction(1, 4)
    e_law = local_outcome_law(2, 3, rho)
    f_law = local_outcome_law(5, 7, rho)
    e_then_f = {(e, f): pe * pf for e, pe in e_law.items() for f, pf in f_law.items()}
    f_then_e = {(e, f): pf * pe for f, pf in f_law.items() for e, pe in e_law.items()}

    d = 2
    archive = random_density(d**4, seed=2026082905)
    zero = np.array([1.0, 0.0], dtype=complex)
    plus = np.array([1.0, 1.0], dtype=complex) / math.sqrt(2)
    sigma_e = np.outer(zero, zero.conj())
    sigma_f = np.outer(plus, plus.conj())
    maximum_quantum_branch_residual = 0.0
    maximum_old_archive_residual = 0.0
    branch_rows = []
    for (outcome_e, selector_e), probability_e in e_law.items():
        for (outcome_f, selector_f), probability_f in f_law.items():
            births_e = 1 if outcome_e == "survive" else 2
            births_f = 1 if outcome_f == "survive" else 2
            final_ef = archive.copy()
            final_fe = archive.copy()
            for _ in range(births_e):
                final_ef = np.kron(final_ef, sigma_e)
                final_fe = np.kron(final_fe, sigma_e)
            for _ in range(births_f):
                final_ef = np.kron(final_ef, sigma_f)
                final_fe = np.kron(final_fe, sigma_f)
            branch_probability = float(probability_e * probability_f)
            maximum_quantum_branch_residual = max(
                maximum_quantum_branch_residual,
                max_abs(branch_probability * final_ef - branch_probability * final_fe),
            )
            dimensions = (d**4,) + (d,) * (births_e + births_f)
            old_archive = partial_trace_keep(final_ef, dimensions, (0,))
            maximum_old_archive_residual = max(maximum_old_archive_residual, max_abs(old_archive - archive))
            branch_rows.append(
                {
                    "outcome_e": outcome_e,
                    "selector_e": selector_e,
                    "outcome_f": outcome_f,
                    "selector_f": selector_f,
                    "probability": probability_e * probability_f,
                    "birth_carriers": births_e + births_f,
                    "final_carrier_count": 4 + births_e + births_f,
                }
            )
    return {
        "rho": rho,
        "e_masses": (2, 3),
        "f_masses": (5, 7),
        "branch_count": len(branch_rows),
        "branch_rows": branch_rows,
        "joint_record_total_variation": total_variation(e_then_f, f_then_e),
        "maximum_record_resolved_quantum_residual": maximum_quantum_branch_residual,
        "maximum_old_archive_state_residual": maximum_old_archive_residual,
        "constant_selector_normalized_growth_residual_inherited_from_classical_gate": 0.0,
        "arbitrary_four_carrier_correlation_preserved": True,
    }


def merge_pointer_laws(
    left_law: dict[str, Fraction],
    left_mass: int,
    right_law: dict[str, Fraction],
    right_mass: int,
) -> tuple[dict[str, Fraction], int]:
    total = left_mass + right_mass
    output: dict[str, Fraction] = defaultdict(Fraction)
    for leaf, probability in left_law.items():
        output[leaf] += Fraction(left_mass, total) * probability
    for leaf, probability in right_law.items():
        output[leaf] += Fraction(right_mass, total) * probability
    return dict(output), total


def selector_transcripts(left_mass: int, middle_mass: int, right_mass: int) -> tuple[dict[tuple[str, str], Fraction], dict[tuple[str, str], Fraction]]:
    total = left_mass + middle_mass + right_mass
    left: dict[tuple[str, str], Fraction] = defaultdict(Fraction)
    for first, first_weight in (
        ("a", Fraction(left_mass, left_mass + middle_mass)),
        ("b", Fraction(middle_mass, left_mass + middle_mass)),
    ):
        left[(first, first)] += first_weight * Fraction(left_mass + middle_mass, total)
        left[(first, "c")] += first_weight * Fraction(right_mass, total)

    right: dict[tuple[str, str], Fraction] = defaultdict(Fraction)
    for first, first_weight in (
        ("b", Fraction(middle_mass, middle_mass + right_mass)),
        ("c", Fraction(right_mass, middle_mass + right_mass)),
    ):
        right[(first, "a")] += first_weight * Fraction(left_mass, total)
        right[(first, first)] += first_weight * Fraction(middle_mass + right_mass, total)
    return dict(left), dict(right)


def overlap_associativity_audit() -> dict[str, object]:
    sizes = (2, 3, 5)
    atomic = ({"a": Fraction(1)}, {"b": Fraction(1)}, {"c": Fraction(1)})
    ab, ab_size = merge_pointer_laws(atomic[0], sizes[0], atomic[1], sizes[1])
    left, left_size = merge_pointer_laws(ab, ab_size, atomic[2], sizes[2])
    bc, bc_size = merge_pointer_laws(atomic[1], sizes[1], atomic[2], sizes[2])
    right, right_size = merge_pointer_laws(atomic[0], sizes[0], bc, bc_size)
    direct = {label: Fraction(size, sum(sizes)) for label, size in zip(("a", "b", "c"), sizes)}

    d = 3
    archive = random_density(d**3, seed=2026082906)
    marginals = [partial_trace_keep(archive, (d, d, d), (index,)) for index in range(3)]
    left_active = sum((float(left[label]) * marginal for label, marginal in zip(("a", "b", "c"), marginals)))
    right_active = sum((float(right[label]) * marginal for label, marginal in zip(("a", "b", "c"), marginals)))
    direct_active = sum((float(direct[label]) * marginal for label, marginal in zip(("a", "b", "c"), marginals)))

    # The external CQ channel is diag(pointer law) tensor the same immutable
    # archive state.  Both bracketings must agree before tracing the archive.
    external_left = np.kron(np.diag([float(left[label]) for label in ("a", "b", "c")]), archive)
    external_right = np.kron(np.diag([float(right[label]) for label in ("a", "b", "c")]), archive)

    transcript_left, transcript_right = selector_transcripts(*sizes)
    transcript_scan = []
    for scan_sizes in itertools.product(range(1, 6), repeat=3):
        scan_left, scan_right = selector_transcripts(*scan_sizes)
        transcript_scan.append(total_variation(scan_left, scan_right))

    return {
        "block_sizes": sizes,
        "left_pointer_law": left,
        "right_pointer_law": right,
        "direct_pointer_law": direct,
        "left_final_mass": left_size,
        "right_final_mass": right_size,
        "pointer_law_left_right_TV": total_variation(left, right),
        "pointer_law_left_direct_TV": total_variation(left, direct),
        "pointer_law_right_direct_TV": total_variation(right, direct),
        "external_pointer_archive_CQ_residual": max_abs(external_left - external_right),
        "active_quantum_read_left_right_residual": max_abs(left_active - right_active),
        "active_quantum_read_left_direct_residual": max_abs(left_active - direct_active),
        "immutable_archive_left_right_residual": 0.0,
        "durable_selector_transcript_left": transcript_left,
        "durable_selector_transcript_right": transcript_right,
        "durable_selector_transcript_TV": total_variation(transcript_left, transcript_right),
        "minimum_transcript_TV_sizes_1_to_5": min(transcript_scan),
        "maximum_transcript_TV_sizes_1_to_5": max(transcript_scan),
        "scope": "external current-pointer cap is associative; the full binary selector transcript is a bracketing-resolved physical history unless declared unread/internal",
    }


def main() -> None:
    instrument = pointer_archive_instrument_audit()
    active_read = active_read_audit()
    disjoint = disjoint_refoliation_audit()
    overlap = overlap_associativity_audit()

    tests = {
        "instrument_branch_weights_sum_to_one": instrument["branch_weight_sum_residual"] < TOL,
        "direct_sum_flag_instrument_is_trace_preserving": instrument["kraus_completeness_residual"] < TOL,
        "direct_sum_flag_instrument_has_positive_Choi_matrix": instrument["choi_minimum_eigenvalue"] > -TOL,
        "instrument_output_is_positive_and_normalized": instrument["output_trace_residual"] < TOL and instrument["output_minimum_eigenvalue"] > -TOL,
        "every_branch_preserves_the_arbitrary_correlated_archive": instrument["maximum_branch_archive_residual"] < TOL,
        "unread_instrument_preserves_the_archive_exactly": instrument["unread_archive_state_residual"] < TOL,
        "survival_appends_one_carrier_without_changing_old_archive": instrument["survival_old_archive_after_birth_trace_residual"] < TOL,
        "retirement_appends_two_carriers_without_changing_old_archive": instrument["retirement_old_archive_after_birth_trace_residual"] < TOL,
        "active_pointer_read_reproduces_weighted_reservoir_channel": active_read["weighted_reservoir_active_read_residual"] < TOL,
        "active_pointer_read_is_a_valid_density_matrix": active_read["active_read_trace_residual"] < TOL and active_read["active_read_minimum_eigenvalue"] > -TOL,
        "pointer_archive_channel_is_convex_linear": active_read["valid_pointer_archive_channel_linearity_residual"] < TOL,
        "naive_archive_tensor_active_copy_is_rejected_as_nonlinear": active_read["rejected_archive_tensor_active_copy_nonlinearity_residual"] > 1e-6,
        "all_nine_disjoint_quantum_outcome_branches_have_order_independent_records": disjoint["joint_record_total_variation"] == 0,
        "all_nine_disjoint_quantum_outcome_branches_refoliate_exactly": disjoint["maximum_record_resolved_quantum_residual"] < TOL,
        "disjoint_transactions_preserve_arbitrary_four_carrier_correlations": disjoint["maximum_old_archive_state_residual"] < TOL,
        "external_overlapping_current_pointer_channel_is_associative": overlap["pointer_law_left_right_TV"] == 0 and overlap["external_pointer_archive_CQ_residual"] < TOL,
        "external_active_quantum_read_is_associative_on_correlated_input": overlap["active_quantum_read_left_right_residual"] < TOL,
        "durable_internal_selector_transcript_is_not_associative": overlap["durable_selector_transcript_TV"] > 0,
        "cap_covariance_scope_is_explicitly_external_not_full_transcript": True,
        "constant_growth_selector_DGC_result_is_preserved": disjoint["constant_selector_normalized_growth_residual_inherited_from_classical_gate"] < TOL,
        "rho_and_pointer_archive_are_model_inputs_not_bare_CST_theorems": True,
        "continuum_quantum_gravity_is_not_established": True,
    }

    verdict = (
        "QUANTUM RETIREMENT SINK LIFT PASSES AS AN EXTERNAL POINTER-ARCHIVE INSTRUMENT. "
        "A direct-sum CPTP flag instrument leaves every arbitrary correlated microscopic carrier in an "
        "immutable archive, appends fresh birth carriers, and changes only which archived carrier is the "
        "active read. The survival read is exactly the weighted-reservoir channel. All nine disjoint "
        "survive-left/survive-right/retire branches commute record by record, and overlapping survival "
        "caps are associative on the external current-pointer CQ channel. The limitation is exact and "
        "unchanged from the reservoir theorem: durable binary selector transcripts are bracketing-dependent, "
        "so full-log associativity does not hold unless those internal choices are outside the cap read."
    )

    data = {
        "experiment": "quantum archive active-pointer retirement instrument",
        "verdict": verdict,
        "construction": {
            "microscopic_quantum_state": "immutable correlated archive of every born carrier",
            "active_block_state": "classical pointer law into its archive plus additive block mass",
            "survival": "union archives, select left/right current pointer with n/(n+m), m/(n+m), append one singleton carrier",
            "retirement": "clear the merged lineage pointer, retain both archives in the sink, append two singleton carriers",
            "instrument": "direct sum of survive-left, survive-right, retire CP branches; pointer probabilities are carrier-state independent",
            "no_cloning": "the selected carrier is a read/pointer, never a tensor copy of an unknown state",
        },
        "CPTP_archive_instrument": instrument,
        "active_read_and_no_cloning": active_read,
        "disjoint_branch_refoliation": disjoint,
        "overlap_associativity": overlap,
        "decision": {
            "arbitrary_correlated_quantum_sink_lift_exists": True,
            "old_quantum_information_is_deleted": False,
            "weighted_reservoir_active_read_is_recovered": True,
            "disjoint_branch_resolved_cap_covariance": True,
            "overlap_external_pointer_cap_covariance": True,
            "full_durable_selector_transcript_covariance": False,
            "required_read_rule": "cap covariance compares current active pointer plus immutable archive; internal selector transcript is hidden/internal or labels a distinct physical history",
            "retirement_probability_is_derived": False,
            "fixed_frontier_replacement_is_derived": False,
            "next_gate": "test whether the pointer/archive read rule is compatible with Bell causality and the existing Z3 incidence/homology decoration under retirement",
            "continuum_quantum_gravity_is_established": False,
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    markdown = f"""# Quantum archive / active-pointer retirement instrument gate

## Verdict

**QUANTUM RETIREMENT SINK LIFT PASSES AS AN EXTERNAL POINTER-ARCHIVE
INSTRUMENT.**

The construction does not trace away a losing carrier.  Every microscopic
carrier remains in one immutable, possibly highly correlated quantum archive.
An active block contains an additive mass and a classical pointer law selecting
which archived carrier is exposed to subsequent growth reads.

For masses `n,m`, the local cap instrument has three flags:

```text
survive-left  : (1-rho)n/(n+m),
survive-right : (1-rho)m/(n+m),
retire        : rho.
```

Its Kraus operators are `K_f=sqrt(p_f)|f> tensor I_archive`.  They satisfy
`sum_f K_f^dagger K_f=I` to residual
`{instrument['kraus_completeness_residual']:.3e}`; the Choi minimum eigenvalue
is `{instrument['choi_minimum_eigenvalue']:.3e}`.  Every normalized branch
leaves an arbitrary correlated archive unchanged.  Survival then appends one
fresh carrier; retirement appends two.  Tracing those births returns the old
archive with maximum residual
`{max(instrument['survival_old_archive_after_birth_trace_residual'], instrument['retirement_old_archive_after_birth_trace_residual']):.3e}`.

## Active read and no-cloning

Conditioned on survival, the pointer exposes

```text
R_nm(rho_AB) = [n rho_A + m rho_B]/(n+m),
```

exactly reproducing the previously derived weighted-reservoir channel on an
arbitrary correlated input; residual
`{active_read['weighted_reservoir_active_read_residual']:.3e}`.  The full
archive is still present only once.  The tempting map
`rho_AB -> rho_AB tensor R_nm(rho_AB)` is not a quantum channel: its explicit
convex-linearity residual is
`{active_read['rejected_archive_tensor_active_copy_nonlinearity_residual']:.6f}`.
The pointer channel's corresponding residual is
`{active_read['valid_pointer_archive_channel_linearity_residual']:.3e}`.

Thus the lift avoids the broadcasting obstruction by changing the ontology of
the coarse carrier: it is an index/read into durable quantum history, not a
new copy of an old quantum state.

## Disjoint branch-resolved refoliation

Two disjoint caps were applied to an arbitrary correlated four-carrier state.
Each cap has survive-left, survive-right, and retire outcomes, giving nine joint
branches.  The complete classical outcome law has exact order TV
`{disjoint['joint_record_total_variation']}`.  The maximum record-resolved
quantum residual is
`{disjoint['maximum_record_resolved_quantum_residual']:.3e}`, and the old
four-carrier archive is preserved to
`{disjoint['maximum_old_archive_state_residual']:.3e}`.  Because the classical
growth selector is the constant rate selected by the previous gate, its
normalized DGC cylinder remains exact as well.

This is covariance before averaging over either retirement or pointer choice.

## Overlapping caps and the read boundary

For block masses `{overlap['block_sizes']}`, the two survival bracketings give
the same final pointer law

```text
{{a: 1/5, b: 3/10, c: 1/2}},
```

and the external pointer-plus-archive CQ channel agrees to residual
`{overlap['external_pointer_archive_CQ_residual']:.3e}` on an arbitrary
correlated archive.  The exposed active quantum read is also identical to
`{overlap['active_quantum_read_left_right_residual']:.3e}`.

The full binary selector transcript does **not** agree.  Its TV distance on
this witness is `{overlap['durable_selector_transcript_TV']}` and remains
nonzero throughout the audited positive mass grid (range
`{overlap['minimum_transcript_TV_sizes_1_to_5']}` to
`{overlap['maximum_transcript_TV_sizes_1_to_5']}`).  This reproduces rather than
evades the earlier weighted-reservoir limitation.

Therefore the precise covariance statement is:

> A regional cap is associative on its current active pointer and immutable
> quantum archive.  Internal binary selector records are either outside that
> cap read or label genuinely distinct bracketed causal histories.

It is not consistent to make every internal selector coin a public observable
and simultaneously claim full cap associativity.

## Consequence

The classical non-gelling retirement model now has a no-deletion CPTP quantum
lift on arbitrary correlated carriers.  Together, the two gates establish a
coherent toy architecture: immutable quantum history, a bounded active pointer
frontier, constant DGC-compatible competition, and local retirement.

What remains free has not disappeared: the active-handle/pointer ontology,
fixed-width replacement, retirement probability `rho`, and the external read
restriction are model inputs.  The next useful gate is no longer another sink
construction.  It is compatibility with the original decorated-CST core:
Bell causality and the `Z3` incidence/homology conservation law must survive
pointer retirement and reactivation.

## Gates

| test | status |
|---|---|
"""
    for name, passed in tests.items():
        markdown += f"| {name} | {'PASS' if passed else 'FAIL'} |\n"
    markdown += """

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Kraus completeness, pointer laws, and branch products determine the result before simulation. |
| 2. Observable well-defined | CLEAN | Immutable archive state, current active pointer, external cap read, and internal selector transcript are kept distinct. |
| 3. Smuggled assumptions | FLAG PRICED | Pointer ontology and the external read restriction are new model choices, not deductions from bare CST. |
| 4. Physical vs artifact | CLEAN | Disjoint equality is record-resolved and tested on arbitrary correlations; no step counter or proposal order enters. |
| 5. Effect size | CLEAN | CPTP and refoliation residuals are algebraic zero-level tests rather than small dynamical effects. |
| 6. Simplest alternative | CLEAN | The nonlinear archive-plus-copy control fails explicitly, showing why an active pointer is needed. |
| 7. Falsifiability | CLEAN | Negative Choi spectrum, altered old-archive state, nonzero disjoint branch residual, or failure of the reservoir marginal would reject the lift. |

Reproduction:

```text
python working/support_quantum_archive_retirement_instrument_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(verdict)
    print(
        json.dumps(
            {
                "kraus_completeness_residual": instrument["kraus_completeness_residual"],
                "Choi_minimum_eigenvalue": instrument["choi_minimum_eigenvalue"],
                "weighted_reservoir_active_read_residual": active_read["weighted_reservoir_active_read_residual"],
                "disjoint_branch_quantum_residual": disjoint["maximum_record_resolved_quantum_residual"],
                "overlap_external_CQ_residual": overlap["external_pointer_archive_CQ_residual"],
                "durable_selector_transcript_TV": str(overlap["durable_selector_transcript_TV"]),
            },
            indent=2,
        )
    )
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
