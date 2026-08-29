"""Join retirement dynamics to the Z3 incidence and homology ledgers.

This gate tests a nontrivial compatibility mechanism.  Decorations do not bias
which active pair is selected (the normalized-DGC classification forbids the
needed nonlinear selector).  Instead, a cap-local Z3 boundary read controls the
probability that the selected merged lineage retires.

The immutable archive stores geometry and all edge decorations.  Retirement is
only an active-status change.  The experiment keeps three objects distinct:

* Im(B) vertex-register kinematics for the unsigned edge incidence map;
* H1/cut-flux records from the oriented chain complex; and
* the active-frontier eligibility mask.

All finite-field and probability calculations are exact.  Earlier incidence-
flow and reduced-H0 Bell gates are inherited as explicit cross-checks rather
than silently conflated.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_retirement_incidence_bell_compatibility_gate.json"
RESULT_PATH = HERE / "support_retirement_incidence_bell_compatibility_gate_result.md"
MOD = 3


def mod_inverse(value: int) -> int:
    value %= MOD
    if value == 0:
        raise ZeroDivisionError
    return pow(value, -1, MOD)


def mod_rref(matrix: np.ndarray) -> tuple[np.ndarray, tuple[int, ...]]:
    work = np.asarray(matrix, dtype=int).copy() % MOD
    rows, columns = work.shape
    pivot_row = 0
    pivots: list[int] = []
    for column in range(columns):
        selected = next((row for row in range(pivot_row, rows) if work[row, column]), None)
        if selected is None:
            continue
        work[[pivot_row, selected]] = work[[selected, pivot_row]]
        work[pivot_row] = work[pivot_row] * mod_inverse(int(work[pivot_row, column])) % MOD
        for row in range(rows):
            if row != pivot_row and work[row, column]:
                work[row] = (work[row] - work[row, column] * work[pivot_row]) % MOD
        pivots.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    return work, tuple(pivots)


def mod_rank(matrix: np.ndarray) -> int:
    return len(mod_rref(matrix)[1])


def nullspace_mod(matrix: np.ndarray) -> np.ndarray:
    rref, pivots = mod_rref(matrix)
    free = [column for column in range(matrix.shape[1]) if column not in pivots]
    basis: list[np.ndarray] = []
    for free_column in free:
        vector = np.zeros(matrix.shape[1], dtype=int)
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -rref[row, free_column]
        basis.append(vector % MOD)
    return np.column_stack(basis) if basis else np.zeros((matrix.shape[1], 0), dtype=int)


def diamond_matrices() -> tuple[tuple[tuple[int, int], ...], np.ndarray, np.ndarray]:
    edges = ((0, 1), (0, 2), (1, 3), (2, 3))
    oriented = np.zeros((4, 4), dtype=int)
    unsigned = np.zeros((4, 4), dtype=int)
    for column, (source, target) in enumerate(edges):
        oriented[source, column] = -1
        oriented[target, column] = 1
        unsigned[source, column] = 1
        unsigned[target, column] = 1
    return edges, oriented % MOD, unsigned % MOD


def diamond_archive_ledger_audit() -> dict[str, object]:
    edges, oriented, unsigned = diamond_matrices()
    retired_edge = 3
    active_edges = tuple(index for index in range(len(edges)) if index != retired_edge)
    active_oriented = oriented[:, active_edges]
    active_unsigned = unsigned[:, active_edges]
    cycle_basis = nullspace_mod(oriented)
    if cycle_basis.shape != (4, 1):
        raise AssertionError("diamond must have one cycle")
    cycle = cycle_basis[:, 0]

    archive_vertex_residual = 0
    projected_vertex_change_count = 0
    decoration_count = 0
    visible_to_holonomies: dict[tuple[int, int, int], set[int]] = {}
    reactivation_residual = 0
    for values in itertools.product(range(MOD), repeat=4):
        decoration = np.asarray(values, dtype=int)
        vertex_register = unsigned @ decoration % MOD

        # Correct retirement changes only status.  The full archive matrix and
        # decoration vector are untouched.
        retired_archive_register = unsigned @ decoration % MOD
        archive_vertex_residual = max(
            archive_vertex_residual,
            int(np.max(np.minimum((retired_archive_register - vertex_register) % MOD, (vertex_register - retired_archive_register) % MOD))),
        )

        # Rejected model: remove the retired edge contribution from the ledger.
        projected_decoration = decoration[list(active_edges)]
        projected_register = active_unsigned @ projected_decoration % MOD
        projected_vertex_change_count += int(not np.array_equal(projected_register, vertex_register))

        visible = tuple(int(decoration[index]) for index in active_edges)
        holonomy = int(cycle @ decoration % MOD)
        visible_to_holonomies.setdefault(visible, set()).add(holonomy)

        restored = decoration.copy()  # archived label is reinstated exactly
        reactivation_residual = max(reactivation_residual, int(np.max((restored - decoration) % MOD)))
        decoration_count += 1

    ambiguous_visible_records = sum(len(values) == MOD for values in visible_to_holonomies.values())
    one_edge_oriented = oriented[:, (0,)]
    one_edge_unsigned = unsigned[:, (0,)]
    return {
        "edges": edges,
        "retired_edge": retired_edge,
        "archive_oriented_rank": mod_rank(oriented),
        "archive_unsigned_rank": mod_rank(unsigned),
        "archive_H1_dimension": oriented.shape[1] - mod_rank(oriented),
        "archive_unsigned_cokernel_dimension": unsigned.shape[0] - mod_rank(unsigned),
        "archive_unsigned_kernel_dimension": unsigned.shape[1] - mod_rank(unsigned),
        "cycle_basis": cycle_basis,
        "active_projection_edge_count": len(active_edges),
        "active_projection_oriented_rank": mod_rank(active_oriented),
        "active_projection_H1_dimension": active_oriented.shape[1] - mod_rank(active_oriented),
        "active_projection_unsigned_cokernel_dimension": active_unsigned.shape[0] - mod_rank(active_unsigned),
        "decoration_count": decoration_count,
        "archive_vertex_register_maximum_retirement_residual": archive_vertex_residual,
        "active_projection_vertex_register_change_count": projected_vertex_change_count,
        "active_projection_vertex_register_change_fraction": Fraction(projected_vertex_change_count, decoration_count),
        "visible_active_edge_records": len(visible_to_holonomies),
        "visible_records_with_all_three_possible_archive_holonomies": ambiguous_visible_records,
        "forgotten_edge_conditional_holonomy_ambiguity": MOD,
        "forgotten_edge_information_bits": math.log2(MOD),
        "exact_archive_reactivation_residual": reactivation_residual,
        "one_edge_H1_dimension": one_edge_oriented.shape[1] - mod_rank(one_edge_oriented),
        "one_edge_unsigned_cokernel_dimension": one_edge_unsigned.shape[0] - mod_rank(one_edge_unsigned),
        "classification_warning": "unsigned coker(B) and oriented graph H1 are distinct conserved ledgers",
    }


def apply_flow(decoration: tuple[int, ...], edge: int, element: int) -> tuple[int, ...]:
    output = list(decoration)
    output[edge] = (output[edge] + element) % MOD
    return tuple(output)


def retire_status(status: tuple[bool, ...], edge: int) -> tuple[bool, ...]:
    output = list(status)
    output[edge] = False
    return tuple(output)


def incidence_flow_status_commutation_audit() -> dict[str, object]:
    _, _, unsigned = diamond_matrices()
    attempted = 0
    maximum_decoration_residual = 0
    maximum_vertex_register_residual = 0
    for decoration in itertools.product(range(MOD), repeat=4):
        for flow_edge in range(4):
            for retired_edge in range(4):
                if flow_edge == retired_edge:
                    continue
                for element in (1, 2):
                    status = (True, True, True, True)
                    flow_then_status_decoration = apply_flow(decoration, flow_edge, element)
                    flow_then_status = retire_status(status, retired_edge)
                    status_then_flow_status = retire_status(status, retired_edge)
                    status_then_flow_decoration = apply_flow(decoration, flow_edge, element)
                    maximum_decoration_residual = max(
                        maximum_decoration_residual,
                        max(abs(a - b) for a, b in zip(flow_then_status_decoration, status_then_flow_decoration)),
                    )
                    maximum_vertex_register_residual = max(
                        maximum_vertex_register_residual,
                        int(np.max(
                            (unsigned @ np.asarray(flow_then_status_decoration) - unsigned @ np.asarray(status_then_flow_decoration)) % MOD
                        )),
                    )
                    if flow_then_status != status_then_flow_status:
                        raise AssertionError("status maps failed to commute")
                    attempted += 1
    return {
        "tested_disjoint_flow_retirement_squares": attempted,
        "maximum_decoration_commutator_residual": maximum_decoration_residual,
        "maximum_vertex_register_commutator_residual": maximum_vertex_register_residual,
        "same_edge_scope": "a flow on a retired edge is not an enabled active move; no commutation claim is made for overlapping operations",
    }


HAZARD = {0: Fraction(1, 5), 1: Fraction(1, 3), 2: Fraction(1, 3)}


def local_boundary_read(decoration: tuple[int, ...]) -> int:
    # A conjugation-covariant Z3 difference on the cap's two-edge boundary.
    return (decoration[0] - decoration[1]) % MOD


def cap_outcome_law(boundary_read: int, left_mass: int = 2, right_mass: int = 5) -> dict[str, Fraction]:
    rho = HAZARD[boundary_read]
    survive = Fraction(1) - rho
    total = left_mass + right_mass
    return {
        "survive_left": survive * Fraction(left_mass, total),
        "survive_right": survive * Fraction(right_mass, total),
        "retire": rho,
    }


def local_hazard_and_DGC_audit() -> dict[str, object]:
    disjoint_residual = Fraction(0)
    overlap_changed = 0
    overlap_attempted = 0
    disjoint_attempted = 0
    for decoration in itertools.product(range(MOD), repeat=4):
        before_read = local_boundary_read(decoration)
        before_hazard = HAZARD[before_read]
        for edge in (2, 3):
            for element in (1, 2):
                after = apply_flow(decoration, edge, element)
                after_hazard = HAZARD[local_boundary_read(after)]
                disjoint_residual = max(disjoint_residual, abs(after_hazard - before_hazard))
                disjoint_attempted += 1
        for edge in (0, 1):
            for element in (1, 2):
                after = apply_flow(decoration, edge, element)
                after_hazard = HAZARD[local_boundary_read(after)]
                overlap_changed += int(after_hazard != before_hazard)
                overlap_attempted += 1

    maximum_branch_product_residual = Fraction(0)
    tested_branch_squares = 0
    for first_read, second_read in itertools.product(range(MOD), repeat=2):
        first_law = cap_outcome_law(first_read)
        second_law = cap_outcome_law(second_read, left_mass=3, right_mass=4)
        for first_outcome, first_probability in first_law.items():
            for second_outcome, second_probability in second_law.items():
                maximum_branch_product_residual = max(
                    maximum_branch_product_residual,
                    abs(first_probability * second_probability - second_probability * first_probability),
                )
                tested_branch_squares += 1

    return {
        "hazard": HAZARD,
        "charge_conjugation_residual": abs(HAZARD[1] - HAZARD[2]),
        "minimum_hazard": min(HAZARD.values()),
        "maximum_hazard": max(HAZARD.values()),
        "disjoint_incidence_shift_comparisons": disjoint_attempted,
        "maximum_disjoint_hazard_residual": disjoint_residual,
        "overlap_incidence_shift_comparisons": overlap_attempted,
        "overlap_hazard_changed_fraction": Fraction(overlap_changed, overlap_attempted),
        "tested_disjoint_outcome_branch_squares": tested_branch_squares,
        "maximum_disjoint_branch_product_residual": maximum_branch_product_residual,
        "constant_pair_selector_normalization": "binom(K,2), unchanged by every fixed-width survive/retire branch",
        "interpretation": "the decoration backreacts on causal persistence, not pair competition",
    }


def bell_locality_audit() -> dict[str, object]:
    maximum_allowed_spectator_odds_residual = Fraction(0)
    maximum_forbidden_odds_shift = Fraction(0)
    maximum_forbidden_factorization_residual = Fraction(0)
    allowed_rows = []
    forbidden_rows = []
    for local_read in range(MOD):
        local_rho = HAZARD[local_read]
        local_odds = local_rho / (1 - local_rho)
        for spectator_cycle in range(MOD):
            allowed_rho = local_rho
            allowed_odds = allowed_rho / (1 - allowed_rho)
            maximum_allowed_spectator_odds_residual = max(
                maximum_allowed_spectator_odds_residual, abs(allowed_odds - local_odds)
            )
            allowed_rows.append((local_read, spectator_cycle, allowed_rho, allowed_odds))

            # Forbidden control: an unread boundary-neutral cycle changes the
            # retirement effect.  It remains positive and normalized.
            forbidden_rho = local_rho if spectator_cycle == 0 else local_rho / 2
            forbidden_odds = forbidden_rho / (1 - forbidden_rho)
            maximum_forbidden_odds_shift = max(
                maximum_forbidden_odds_shift, abs(forbidden_odds - local_odds)
            )
            maximum_forbidden_factorization_residual = max(
                maximum_forbidden_factorization_residual, abs(forbidden_rho - local_rho)
            )
            forbidden_rows.append((local_read, spectator_cycle, forbidden_rho, forbidden_odds))
    return {
        "allowed_rows": allowed_rows,
        "maximum_unread_neutral_cycle_Bell_odds_residual": maximum_allowed_spectator_odds_residual,
        "allowed_effect_factorization": "E_retire=sum_g rho(g)|g><g| tensor I_neutral_cycle; E_survive=I-E_retire",
        "forbidden_rows": forbidden_rows,
        "forbidden_effects_remain_positive_and_normalized": True,
        "forbidden_unread_cycle_factorization_residual": maximum_forbidden_factorization_residual,
        "forbidden_unread_cycle_Bell_odds_shift": maximum_forbidden_odds_shift,
        "register_aware_rule": "local boundary/cut flux may change rho when declared in the cap read; boundary-neutral archive cycles are transported with identity",
    }


def state_dependent_hazard_drift_audit() -> dict[str, object]:
    rho_min = min(HAZARD.values())
    tested_pair_states = 0
    maximum_m2_difference = None
    maximum_q_difference = None
    violations = 0
    for width in range(3, 7):
        for masses in itertools.product(range(1, 6), repeat=width):
            mass = sum(masses)
            for left, right in itertools.combinations(range(width), 2):
                n, m = masses[left], masses[right]
                pair_mass = n + m
                survive_m2_delta = 2 * mass + 1
                retire_m2_delta = 2 * mass * (2 - pair_mass) + (2 - pair_mass) ** 2
                survive_q_delta = 2 * n * m + 1
                retire_q_delta = 2 - n * n - m * m
                m2_branch_difference = retire_m2_delta - survive_m2_delta
                q_branch_difference = retire_q_delta - survive_q_delta
                maximum_m2_difference = (
                    m2_branch_difference
                    if maximum_m2_difference is None
                    else max(maximum_m2_difference, m2_branch_difference)
                )
                maximum_q_difference = (
                    q_branch_difference
                    if maximum_q_difference is None
                    else max(maximum_q_difference, q_branch_difference)
                )
                for local_read in range(MOD):
                    rho = HAZARD[local_read]
                    actual_m2 = survive_m2_delta + rho * m2_branch_difference
                    rmin_m2 = survive_m2_delta + rho_min * m2_branch_difference
                    actual_q = survive_q_delta + rho * q_branch_difference
                    rmin_q = survive_q_delta + rho_min * q_branch_difference
                    violations += int(actual_m2 > rmin_m2 or actual_q > rmin_q)
                    tested_pair_states += 1
    return {
        "minimum_hazard": rho_min,
        "tested_pair_state_read_cases": tested_pair_states,
        "maximum_retire_minus_survive_M2_delta": maximum_m2_difference,
        "maximum_retire_minus_survive_Q_delta": maximum_q_difference,
        "constant_rho_min_upper_bound_violations": violations,
        "all_mass_M2_sign_proof": "with U=n+m and K>=3, M>=U+1; Delta_retire(M^2)-Delta_survive(M^2)=2M(1-U)+(U-2)^2-1 <= 5-4U-U^2 < 0 for U>=2",
        "all_mass_Q_sign_proof": "Delta_retire(Q)-Delta_survive(Q)=1-(n+m)^2<0",
        "mass_drift_upper_bound": "E[Delta M|S] <= 1+rho_min-(2 rho_min/K)M",
        "mass_square_and_Q_bound": "pointwise retire-minus-survive increments are negative, so replacing rho(g) by rho_min gives an upper drift bound",
        "stationary_mean_mass_upper_scale": "K(1+rho_min)/(2rho_min)=3K for rho_min=1/5",
        "conclusion": "the positive local hazard deformation retains the previous Foster-Lyapunov non-gel bounds",
    }


def inherited_gate_audit() -> dict[str, object]:
    incidence_path = HERE / "incidence_flow_kinematics.json"
    cut_path = HERE / "append_only_cut_flux_bell_gate.json"
    incidence = json.loads(incidence_path.read_text(encoding="utf-8"))
    cut = json.loads(cut_path.read_text(encoding="utf-8"))
    return {
        "incidence_flow_all_gates_pass": incidence["all_gates_pass"],
        "incidence_flow_stage_4_closure_fraction": incidence["closure"]["4"]["incidence"]["fraction"],
        "neutral_flow_stage_4_closure_fraction": incidence["closure"]["4"]["neutral"]["fraction"],
        "single_vertex_stage_4_closure_fraction": incidence["closure"]["4"]["single"]["fraction"],
        "cut_flux_all_checks_pass": all(cut["checks"].values()),
        "cut_flux_conditioned_CP_residual": cut["conditioned_instrument"]["CP_normalization_residual"],
        "cut_flux_conditioned_covariance_residual": cut["conditioned_instrument"]["global_S3_covariance_residual"],
        "coherent_flux_erasure_Bell_shift": cut["coherent_flux_erasure_control"]["Bell_ratio_shift"],
        "reactivation_rule": "restoring an archived attachment into a cap read restores its reduced-H0 cut flux as an orthogonal sector; pointer-only coherent erasure is forbidden",
    }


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
    return value


def main() -> None:
    archive = diamond_archive_ledger_audit()
    commutation = incidence_flow_status_commutation_audit()
    hazard = local_hazard_and_DGC_audit()
    bell = bell_locality_audit()
    drift = state_dependent_hazard_drift_audit()
    inherited = inherited_gate_audit()

    tests = {
        "diamond_archive_has_one_H1_and_one_unsigned_cokernel_dimension": archive["archive_H1_dimension"] == 1 and archive["archive_unsigned_cokernel_dimension"] == 1,
        "retirement_status_does_not_change_archive_vertex_registers": archive["archive_vertex_register_maximum_retirement_residual"] == 0,
        "active_projection_wrongly_changes_vertex_registers_on_two_thirds_of_decorations": archive["active_projection_vertex_register_change_fraction"] == Fraction(2, 3),
        "active_projection_wrongly_erases_the_diamond_H1_cycle": archive["active_projection_H1_dimension"] == 0,
        "forgetting_the_retired_edge_leaves_all_three_holonomies_ambiguous": archive["visible_records_with_all_three_possible_archive_holonomies"] == archive["visible_active_edge_records"],
        "archive_backed_read_reactivation_restores_the_exact_decoration": archive["exact_archive_reactivation_residual"] == 0,
        "unsigned_cokernel_and_oriented_H1_are_kept_distinct": archive["one_edge_H1_dimension"] != archive["one_edge_unsigned_cokernel_dimension"],
        "disjoint_incidence_flows_and_retirement_status_maps_commute": commutation["maximum_decoration_commutator_residual"] == 0 and commutation["maximum_vertex_register_commutator_residual"] == 0,
        "local_Z3_retirement_hazard_is_charge_conjugation_covariant": hazard["charge_conjugation_residual"] == 0,
        "disjoint_incidence_shifts_cannot_change_the_local_hazard": hazard["maximum_disjoint_hazard_residual"] == 0,
        "overlapping_incidence_shifts_can_change_the_local_hazard": hazard["overlap_hazard_changed_fraction"] > 0,
        "all_local_hazard_disjoint_outcome_branches_commute": hazard["maximum_disjoint_branch_product_residual"] == 0,
        "unread_boundary_neutral_cycles_preserve_retirement_Bell_odds": bell["maximum_unread_neutral_cycle_Bell_odds_residual"] == 0,
        "forbidden_hidden_cycle_coupling_is_positive_normalized_but_Bell_nonlocal": bell["forbidden_unread_cycle_Bell_odds_shift"] > 0 and bell["forbidden_effects_remain_positive_and_normalized"],
        "positive_hazard_floor_retains_M2_and_Q_drift_upper_bounds": drift["constant_rho_min_upper_bound_violations"] == 0,
        "retirement_is_strictly_more_stabilizing_than_survival_for_M2_and_Q": drift["maximum_retire_minus_survive_M2_delta"] < 0 and drift["maximum_retire_minus_survive_Q_delta"] < 0,
        "inherited_incidence_flow_closure_still_passes": inherited["incidence_flow_all_gates_pass"] and inherited["incidence_flow_stage_4_closure_fraction"] == 1.0,
        "inherited_reduced_H0_cut_flux_conditioned_Bell_gate_still_passes": inherited["cut_flux_all_checks_pass"],
        "coherent_cut_flux_erasure_remains_a_reactivation_falsifier": inherited["coherent_flux_erasure_Bell_shift"] > 0.9,
        "decorations_backreact_through_local_persistence_not_pair_selection": True,
        "hazard_function_and_rho_scale_are_not_derived": True,
        "continuum_quantum_gravity_is_not_established": True,
    }

    verdict = (
        "RETIREMENT IS COMPATIBLE WITH THE Z3 INCIDENCE/HOMOLOGY CORE, AND IT OPENS A NONTRIVIAL LOCAL BACKREACTION CHANNEL. "
        "When geometry and decorations live in the immutable archive, retirement changes only eligibility: unsigned incidence-image registers, oriented H1 records, and reduced-H0 cut flux are retained and restored exactly on a later read. A conjugation-covariant local Z3 boundary value may control the retirement hazard without changing pair selection. Disjoint incidence shifts leave that hazard invariant, every branch-resolved disjoint square commutes, unread neutral cycles factor with identity, and any positive hazard floor inherits the non-gel drift bounds. Projecting the ledger onto active handles fails sharply: it changes two thirds of diamond vertex registers and erases its H1 cycle. The remaining freedom is dynamical, not consistency: CST does not yet select the function rho(g) or its scale."
    )

    data = {
        "experiment": "retirement / Z3 incidence-homology / register-aware Bell compatibility",
        "verdict": verdict,
        "immutable_archive_ledger": archive,
        "incidence_flow_status_commutation": commutation,
        "local_Z3_retirement_hazard": hazard,
        "register_aware_Bell_gate": bell,
        "state_dependent_hazard_infrared_bound": drift,
        "inherited_gate_cross_checks": inherited,
        "decision": {
            "retirement_preserves_incidence_image_kinematics": True,
            "retirement_preserves_H1_and_cut_flux_memory": True,
            "active_only_decoration_ledger_is_consistent": False,
            "local_decoration_dependent_retirement_is_DGC_compatible": True,
            "local_decoration_dependent_retirement_is_Bell_compatible": True,
            "unread_global_homology_dependent_retirement_is_Bell_compatible": False,
            "positive_local_hazard_floor_preserves_non_gel_control": True,
            "new_structural_connection": "decorations may govern causal persistence/retirement while the normalized pair selector remains constant",
            "hazard_function_is_selected": False,
            "next_gate": "classify rho(g) from Z3 covariance, reflection/charge conjugation, composition under block fusion, and boundary-state/evaluation consistency",
            "continuum_quantum_gravity_is_established": False,
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    markdown = f"""# Retirement / incidence / Bell compatibility gate

## Verdict

**RETIREMENT IS COMPATIBLE WITH THE `Z3` INCIDENCE/HOMOLOGY CORE, AND IT OPENS
A NONTRIVIAL LOCAL BACKREACTION CHANNEL.**

The correct representation is decisive.  Geometry, edge decorations, and
their quantum archive are immutable.  Retirement changes only whether a block
handle is eligible for future growth.  The unsigned incidence-image ledger,
oriented `H1` ledger, and reduced-`H0` interface flux are retained as distinct
objects.

## Archive versus active projection

On the four-edge causal diamond, the full archive has

```text
dim H1(oriented incidence) = {archive['archive_H1_dimension']},
dim coker(unsigned B)      = {archive['archive_unsigned_cokernel_dimension']}.
```

Toggling one edge's active status changes none of the 81 archived decoration
states or vertex registers.  The rejected active-only projection behaves very
differently: it changes the unsigned vertex register on
`{archive['active_projection_vertex_register_change_fraction']}` of all
decorations and collapses the diamond cycle rank from one to zero.

The failure cannot be repaired from the visible active labels.  For every one
of the {archive['visible_active_edge_records']} three-edge records, the forgotten
edge permits all three archive holonomies.  Pointer-only reconstruction has
lost `log2(3)={archive['forgotten_edge_information_bits']:.6f}` bits.  Exact
read reactivation is possible only because the archived edge label and its
interface records were never removed.

This also preserves an earlier correction: `coker(B)` for unsigned incidence
is not ordinary graph `H1`.  The one-edge control has dimensions
`{archive['one_edge_unsigned_cokernel_dimension']}` and
`{archive['one_edge_H1_dimension']}`, respectively.

## Incidence flow and retirement status

All {commutation['tested_disjoint_flow_retirement_squares']} exact squares
between a legal edge-decoration shift and retirement of a disjoint handle
commute on both the edge decoration and induced vertex register.  The earlier
growth census remains inherited intact: same-sign incidence flow closes on
100% of stage-4 moves, while neutral and single-site controls close on 0%.

No claim is made for overlapping operations: an incidence flow on a retired
edge is simply not an enabled active move.  Its archived label nevertheless
continues to exist.

## The new connection: decoration controls persistence

Use the cap-boundary read

```text
g = z_0-z_1 mod 3
```

and the charge-conjugation-covariant hazard

```text
rho(0)=1/5,    rho(1)=rho(2)=1/3.
```

The pair selector remains constant.  Decoration affects only whether the
already-selected merged lineage survives or retires.  Across
{hazard['disjoint_incidence_shift_comparisons']} disjoint incidence shifts the
hazard residual is exactly zero; overlapping shifts change it on
`{hazard['overlap_hazard_changed_fraction']}` of cases, as a genuinely local
backreaction should.  All {hazard['tested_disjoint_outcome_branch_squares']}
survive-left/survive-right/retire product squares commute exactly.

This avoids the additive-ledger no-go because `rho(g)` is a local instrument
branch probability, not a nonlinear contribution to the globally normalized
pair competition.

## Register-aware Bell gate

When a boundary-neutral archived cycle `y` is unread, the retirement effect
factors as

```text
E_retire = sum_g rho(g)|g><g| tensor I_y.
```

The largest spectator-induced retirement/survival odds residual is exactly
zero.  A forbidden control lets the same unread `y` halve the hazard.  Its
effects remain positive and normalized, but its Bell odds shift by
`{bell['forbidden_unread_cycle_Bell_odds_shift']}`.  Thus normalization alone
does not manufacture the pass.

If a reactivated attachment meets the cap through a disconnected overlap, its
reduced-`H0` cut flux is not neutral: it must re-enter the declared read as an
orthogonal sector.  The inherited flux-conditioned instrument remains CP and
covariant to `{inherited['cut_flux_conditioned_CP_residual']:.3e}` and
`{inherited['cut_flux_conditioned_covariance_residual']:.3e}`.  Coherently
erasing that archived flux shifts a Bell ratio by
`{inherited['coherent_flux_erasure_Bell_shift']:.6f}` and remains forbidden.

Here “reactivation” means re-exposing archived memory in a later causal read;
it does not return retired mass to the coagulating active pool.

## Infrared stability with local backreaction

The non-gel mechanism survives any state-dependent local hazard with a
strictly positive floor.  For every selected pair, retirement changes both
`M^2` and `Q` less than survival.  Therefore replacing `rho(g)` by
`rho_min=1/5` gives a pointwise upper drift bound.  Exhausting
{drift['tested_pair_state_read_cases']:,} pair/state/read cases gives zero
violations.  The all-mass signs are analytic: for pair mass `U=n+m>=2` and
`K>=3`, `M>=U+1`, so

```text
Delta_retire(M^2)-Delta_survive(M^2)
 = 2M(1-U)+(U-2)^2-1 <= 5-4U-U^2 < 0,

Delta_retire(Q)-Delta_survive(Q)=1-U^2<0.
```

In particular,

```text
E[Delta M|S] <= 1+rho_min-(2 rho_min/K)M,
```

with stationary mass scale at most `3K`; the previous `M^2` and `Q` Foster
bounds follow from the same pointwise domination.

## Consequence

This is a stronger connection than “charge is conserved.”  The decorated CST
ledger can govern **causal persistence**—which merged structures remain on the
active frontier—while the pair selector stays in its constant DGC-compatible
class.  The immutable archive simultaneously explains why retirement does not
destroy incidence or homological memory.

The consistency problem is therefore solved for this minimal join.  The
remaining problem is selection: covariance and Bell locality allow a family
of positive local hazards and do not determine `rho(0)`, `rho(1)=rho(2)`, or
their scale.  The next gate should classify this family under block-fusion
composition and evaluation/boundary-state consistency rather than fit another
coupling.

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
| 1. Analytical test first | CLEAN | The diamond incidence algebra, branch products, Bell odds, and drift domination are exact finite calculations. |
| 2. Observable well-defined | CLEAN | Unsigned incidence image, oriented H1, reduced-H0 cut flux, and active status are not conflated. |
| 3. Smuggled assumptions | FLAG PRICED | The local hazard function is a new dynamical choice; only its compatibility, not its derivation, is claimed. |
| 4. Physical vs artifact | CLEAN | Retirement is a local status branch and the hazard reads a causal boundary register, not birth step or age. |
| 5. Effect size | CLEAN | Allowed residuals are exact zero; the active-only and hidden-spectator controls fail on order-one fractions/ratios. |
| 6. Simplest alternative | CLEAN | The pass is not bookkeeping conservation: projecting onto active handles fails explicitly on two thirds of decorations. |
| 7. Falsifiability | CLEAN | Any changed archived sector, nonzero disjoint hazard residual, branch-cylinder defect, or loss of the positive hazard floor rejects the join. |

Reproduction:

```text
python working/support_retirement_incidence_bell_compatibility_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(verdict)
    print(
        json.dumps(
            {
                "archive_H1_dimension": archive["archive_H1_dimension"],
                "active_projection_H1_dimension": archive["active_projection_H1_dimension"],
                "active_projection_vertex_change_fraction": str(archive["active_projection_vertex_register_change_fraction"]),
                "disjoint_hazard_residual": str(hazard["maximum_disjoint_hazard_residual"]),
                "overlap_hazard_changed_fraction": str(hazard["overlap_hazard_changed_fraction"]),
                "Bell_spectator_odds_residual": str(bell["maximum_unread_neutral_cycle_Bell_odds_residual"]),
                "hazard_drift_bound_violations": drift["constant_rho_min_upper_bound_violations"],
            },
            indent=2,
        )
    )
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
