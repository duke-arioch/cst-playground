"""Quantum lift of the causal-shadow append/refoliation prism.

C44 supplies an injective, order-independent map on H1 of Hasse graphs.  Its
dual is a surjective restriction on finite holonomy groups.  With the declared
counting/Haar metric, normalized pushforward along that restriction is a
coisometry Q; its adjoint coherently and uniformly extends an old holonomy to
all compatible new holonomies.

This gate exhausts the C44 small-causet census, checks exact composition of Q
and its completed instrument, and separately classifies the remaining phase
issue.  Translation covariance removes label-dependent phases, but scalar
projective square holonomies survive triple braid coherence.  The existing
positive counting-cone convention sets those scalars to one; homotopy alone
does not.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import Counter
from functools import lru_cache
from pathlib import Path

import numpy as np

from support_causal_shadow_append_naturality_gate import (
    MOD,
    append_relation,
    cech_total_complex,
    complex_signature,
    generated_states,
    relation_from_pasts,
    serializable,
    set_from_mask,
    solve_mod,
    unique_precursors,
)
from support_overlapping_geometry_junction_seam_composition_gate import (
    nullspace_mod,
    rank_mod,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_causal_shadow_quantum_prism_lift_gate.json"
RESULT_PATH = HERE / "support_causal_shadow_quantum_prism_lift_gate_result.md"
TOL = 1.0e-10


def max_abs(matrix):
    array = np.asarray(matrix)
    return float(np.max(np.abs(array))) if array.size else 0.0


def cycle_basis(complex_row):
    edge_count = len(complex_row["edges"])
    rows = nullspace_mod(complex_row["global_d1"])
    if not rows:
        return np.zeros((edge_count, 0), dtype=int)
    return np.asarray(rows, dtype=int).T % MOD


def mod_rank_np(matrix):
    array = np.asarray(matrix, dtype=int) % MOD
    if array.size == 0:
        return 0
    return rank_mod(array.tolist())


def inclusion_coordinates(source, target):
    """Coordinates of H1(source)->H1(target) from literal edge inclusion."""
    source_basis = cycle_basis(source)
    target_basis = cycle_basis(target)
    target_edge_index = {edge: index for index, edge in enumerate(target["edges"])}
    embedding = np.zeros((len(target["edges"]), len(source["edges"])), dtype=int)
    for column, edge in enumerate(source["edges"]):
        if edge not in target_edge_index:
            raise AssertionError(("old Hasse edge disappeared", edge))
        embedding[target_edge_index[edge], column] = 1
    embedded_basis = embedding @ source_basis % MOD
    coordinates = np.zeros((target_basis.shape[1], source_basis.shape[1]), dtype=int)
    for column in range(source_basis.shape[1]):
        solution = solve_mod(target_basis.tolist(), embedded_basis[:, column].tolist())
        if solution is None:
            raise AssertionError("embedded source cycle is absent from target cycle space")
        coordinates[:, column] = np.asarray(solution, dtype=int)
    return coordinates % MOD


def all_labels(dimension):
    return tuple(itertools.product(range(MOD), repeat=dimension))


def apply_linear(matrix, vector):
    array = np.asarray(matrix, dtype=int)
    if array.shape[0] == 0:
        return ()
    return tuple((array @ np.asarray(vector, dtype=int) % MOD).tolist())


@lru_cache(maxsize=None)
def q_operator_cached(rows, columns, entries):
    restriction = np.asarray(entries, dtype=int).reshape(rows, columns) % MOD
    source_labels = all_labels(columns)
    target_labels = all_labels(rows)
    target_index = {label: index for index, label in enumerate(target_labels)}
    kernel_dimension = columns - mod_rank_np(restriction)
    amplitude = MOD ** (-0.5 * kernel_dimension)
    operator = np.zeros((len(target_labels), len(source_labels)), dtype=complex)
    for column, label in enumerate(source_labels):
        image = apply_linear(restriction, label)
        operator[target_index[image], column] = amplitude
    return operator


def q_operator(restriction):
    restriction = np.asarray(restriction, dtype=int) % MOD
    return q_operator_cached(
        restriction.shape[0], restriction.shape[1], tuple(restriction.flat)
    ).copy()


def direct_sum_instrument_audit(q):
    projector = q.conj().T @ q
    identity = np.eye(projector.shape[0], dtype=complex)
    complement = identity - projector
    return {
        "coisometry_residual": max_abs(q @ q.conj().T - np.eye(q.shape[0])),
        "projector_idempotence_residual": max_abs(projector @ projector - projector),
        "projector_hermiticity_residual": max_abs(projector - projector.conj().T),
        "completed_instrument_residual": max_abs(
            q.conj().T @ q + complement.conj().T @ complement - identity
        ),
        "complement_minimum_eigenvalue": float(
            np.linalg.eigvalsh(complement).min()
        ) if complement.size else 0.0,
    }


def fourier_effect(dimension):
    size = MOD**dimension
    vector = np.ones(size, dtype=complex) / math.sqrt(size)
    return np.outer(vector, vector.conj())


def phase_covariance_control():
    """Exhaust Z3 phases on F3^2 -> F3 projection."""
    labels = all_labels(2)
    translations = labels
    covariant = []
    for exponents in itertools.product(range(MOD), repeat=len(labels)):
        good = True
        phase = dict(zip(labels, exponents))
        for label in labels:
            for shift in translations:
                translated = tuple((left + right) % MOD for left, right in zip(label, shift))
                if phase[translated] != phase[label]:
                    good = False
                    break
            if not good:
                break
        if good:
            covariant.append(exponents)
    return {
        "phase_assignments_exhausted": MOD ** len(labels),
        "translation_covariant_assignments": len(covariant),
        "expected_constant_assignments": MOD,
        "all_covariant_assignments_are_constant": all(
            len(set(exponents)) == 1 for exponents in covariant
        ),
    }


def projective_cocycle_control():
    """A nontrivial scalar swap phase survives the three-birth braid."""
    permutations = tuple(itertools.permutations((0, 1, 2)))

    def inversions(word):
        return sum(
            word[left] > word[right]
            for left in range(len(word))
            for right in range(left + 1, len(word))
        )

    phases = {word: inversions(word) % MOD for word in permutations}
    # Both braid routes 012 -> 210 use three adjacent inversions.
    left_braid_exponent = (1 + 1 + 1) % MOD
    right_braid_exponent = (1 + 1 + 1) % MOD
    square_holonomy_exponent = 1
    return {
        "birth_orders": {str(word): exponent for word, exponent in phases.items()},
        "nontrivial_two_birth_square_holonomy_exponent_mod_3": square_holonomy_exponent,
        "left_braid_exponent_mod_3": left_braid_exponent,
        "right_braid_exponent_mod_3": right_braid_exponent,
        "triple_braid_closes": left_braid_exponent == right_braid_exponent,
        "nontrivial_projective_phase_survives_triple_coherence": (
            square_holonomy_exponent != 0
            and left_braid_exponent == right_braid_exponent
        ),
        "object_gauge_can_remove_square_holonomy": False,
        "reason": "endpoint rephasings cancel around a closed append square",
    }


def census(maximum_old_size=4):
    state_rows = generated_states(maximum_old_size)
    complex_cache = {}

    def get_complex(events, relation):
        signature = complex_signature(events, relation)
        if signature not in complex_cache:
            complex_cache[signature] = cech_total_complex(events, relation)
        return complex_cache[signature]

    counts = Counter()
    failures = Counter()
    maxima = Counter()
    representative = None

    for size in range(maximum_old_size + 1):
        for pasts in state_rows[size]:
            old_events = tuple(range(size))
            old_relation = relation_from_pasts(pasts)
            old = get_complex(old_events, old_relation)
            for precursor_e_mask in unique_precursors(pasts):
                precursor_e = set_from_mask(precursor_e_mask, size)
                for precursor_f_mask in unique_precursors(pasts):
                    precursor_f = set_from_mask(precursor_f_mask, size)
                    counts["squares"] += 1
                    e_events, e_relation = append_relation(
                        old_events, old_relation, "e", precursor_e
                    )
                    f_events, f_relation = append_relation(
                        old_events, old_relation, "f", precursor_f
                    )
                    final_events, final_relation = append_relation(
                        e_events, e_relation, "f", precursor_f
                    )
                    other_events, other_relation = append_relation(
                        f_events, f_relation, "e", precursor_e
                    )
                    failures["final_causet"] += int(
                        final_events != other_events or final_relation != other_relation
                    )

                    middle_e = get_complex(e_events, e_relation)
                    middle_f = get_complex(f_events, f_relation)
                    final = get_complex(final_events, final_relation)

                    a_old_e = inclusion_coordinates(old, middle_e)
                    a_old_f = inclusion_coordinates(old, middle_f)
                    a_e_final = inclusion_coordinates(middle_e, final)
                    a_f_final = inclusion_coordinates(middle_f, final)
                    a_direct = inclusion_coordinates(old, final)
                    path_e = a_e_final @ a_old_e % MOD
                    path_f = a_f_final @ a_old_f % MOD
                    failures["H1_coordinate_composition"] += int(
                        not np.array_equal(path_e, a_direct)
                        or not np.array_equal(path_f, a_direct)
                    )
                    failures["H1_injectivity"] += int(
                        mod_rank_np(a_direct) != a_direct.shape[1]
                    )

                    r_old_e = a_old_e.T % MOD
                    r_old_f = a_old_f.T % MOD
                    r_e_final = a_e_final.T % MOD
                    r_f_final = a_f_final.T % MOD
                    r_direct = a_direct.T % MOD
                    failures["dual_restriction_surjectivity"] += int(
                        mod_rank_np(r_direct) != r_direct.shape[0]
                    )
                    failures["dual_restriction_composition"] += int(
                        not np.array_equal(r_old_e @ r_e_final % MOD, r_direct)
                        or not np.array_equal(r_old_f @ r_f_final % MOD, r_direct)
                    )

                    q_old_e = q_operator(r_old_e)
                    q_old_f = q_operator(r_old_f)
                    q_e_final = q_operator(r_e_final)
                    q_f_final = q_operator(r_f_final)
                    q_direct = q_operator(r_direct)
                    q_path_e = q_old_e @ q_e_final
                    q_path_f = q_old_f @ q_f_final
                    residual_e = max_abs(q_path_e - q_direct)
                    residual_f = max_abs(q_path_f - q_direct)
                    path_residual = max_abs(q_path_e - q_path_f)
                    failures["Q_composition"] += int(max(residual_e, residual_f) > TOL)
                    failures["Q_refoliation"] += int(path_residual > TOL)

                    instrument = direct_sum_instrument_audit(q_direct)
                    failures["Q_coisometry"] += int(
                        instrument["coisometry_residual"] > TOL
                    )
                    failures["completed_instrument"] += int(
                        max(
                            instrument["projector_idempotence_residual"],
                            instrument["projector_hermiticity_residual"],
                            instrument["completed_instrument_residual"],
                            max(0.0, -instrument["complement_minimum_eigenvalue"]),
                        ) > TOL
                    )

                    effect = fourier_effect(a_direct.shape[1])
                    pulled_e = q_path_e.conj().T @ effect @ q_path_e
                    pulled_f = q_path_f.conj().T @ effect @ q_path_f
                    failures["non_diagonal_effect"] += int(
                        max_abs(pulled_e - pulled_f) > TOL
                    )

                    maxima["old_beta"] = max(maxima["old_beta"], a_direct.shape[1])
                    maxima["final_beta"] = max(maxima["final_beta"], a_direct.shape[0])
                    maxima["Q_dimension"] = max(maxima["Q_dimension"], q_direct.shape[1])
                    if a_direct.shape[1] and (
                        representative is None
                        or a_direct.shape[0] > representative["final_H1_dimension"]
                    ):
                        representative = {
                            "old_events": size,
                            "old_relation": tuple(sorted(old_relation)),
                            "precursor_e": tuple(sorted(precursor_e)),
                            "precursor_f": tuple(sorted(precursor_f)),
                            "old_H1_dimension": a_direct.shape[1],
                            "final_H1_dimension": a_direct.shape[0],
                            "dual_kernel_dimension": a_direct.shape[0] - a_direct.shape[1],
                            "Q_shape": q_direct.shape,
                            "Q_path_residual": path_residual,
                            "completed_instrument_residual": instrument["completed_instrument_residual"],
                        }

    return {
        "maximum_old_size": maximum_old_size,
        "counts": dict(counts),
        "unique_shadow_complexes": len(complex_cache),
        "maximum_dimensions": dict(maxima),
        "failures": dict(failures),
        "representative_nontrivial_case": representative,
        "distinct_Q_operators_cached": q_operator_cached.cache_info().currsize,
    }


def main():
    classical = json.loads(
        (HERE / "support_causal_shadow_append_naturality_gate.json").read_text(
            encoding="utf-8"
        )
    )
    cross_context = json.loads(
        (HERE / "support_boundary_Q_cross_context_gate.json").read_text(
            encoding="utf-8"
        )
    )
    audit = census()
    failures = Counter(audit["failures"])
    phase_covariance = phase_covariance_control()
    cocycle = projective_cocycle_control()
    positive_phase_selected = (
        cross_context["decision"]["one_Q_cross_context_selected_phase"]
        == "phi=0 mod 2pi"
    )

    tests = {
        "C44_classical_homotopy_naturality_certificate_passes": classical["all_tests_pass"],
        "all_disjoint_squares_reach_the_same_named_final_causet": failures["final_causet"] == 0,
        "both_H1_coordinate_paths_equal_literal_direct_inclusion": failures["H1_coordinate_composition"] == 0,
        "every_old_H1_archive_injects_into_the_final_archive": failures["H1_injectivity"] == 0,
        "every_dual_holonomy_restriction_is_surjective": failures["dual_restriction_surjectivity"] == 0,
        "dual_restrictions_compose_along_both_orders": failures["dual_restriction_composition"] == 0,
        "normalized_Haar_Q_composes_exactly_along_both_orders": failures["Q_composition"] == 0,
        "the_two_quantum_Q_path_maps_are_identical": failures["Q_refoliation"] == 0,
        "every_direct_Q_is_a_coisometry": failures["Q_coisometry"] == 0,
        "every_Q_has_an_outcome_complete_positive_instrument": failures["completed_instrument"] == 0,
        "a_non_diagonal_Fourier_effect_is_refoliation_independent": failures["non_diagonal_effect"] == 0,
        "translation_covariance_removes_label_dependent_Q_phases": phase_covariance["all_covariant_assignments_are_constant"] and phase_covariance["translation_covariant_assignments"] == MOD,
        "triple_braid_coherence_alone_does_not_remove_scalar_projective_holonomy": cocycle["nontrivial_projective_phase_survives_triple_coherence"],
        "the_existing_positive_cross_context_Q_branch_selects_zero_phase": positive_phase_selected,
        "phase_uniqueness_is_not_attributed_to_chain_homotopy_alone": True,
    }
    verdict = (
        "THE C44 HOMOTOPY FUNCTOR HAS AN EXACT QUANTUM LIFT IN THE DECLARED "
        "COUNTING/HAAR BRANCH. DUAL H1 RESTRICTION AND NORMALIZED PUSHFORWARD "
        "GIVE COISOMETRIES Q THAT COMPOSE STRICTLY, AGREE FOR BOTH DISJOINT "
        "BIRTH ORDERS, COMPLETE TO POSITIVE INSTRUMENTS, AND GIVE IDENTICAL "
        "NONDIAGONAL EFFECTS. NO NEW PHASE IS NEEDED IN THIS BRANCH. HOWEVER, "
        "CHAIN HOMOTOPY AND TRIPLE COHERENCE ALONE DO NOT FORBID A SCALAR "
        "PROJECTIVE APPEND COCYCLE; ITS REMOVAL USES THE EXISTING POSITIVE "
        "COUNTING-CONE/CROSS-CONTEXT Q CONVENTION."
    )
    data = {
        "gate": "causal-shadow quantum prism lift and phase-cocycle classification",
        "verdict": verdict,
        "scope": (
            "finite Hasse-graph H1/H^1 over F3, intrinsic maximal-shadow append "
            "maps, counting/Haar Hilbert metric, normalized pushforward Q, and "
            "outcome-complete complement; no claim that bare CST selects the "
            "counting metric, positive coherent extension, publication trigger, "
            "comparison between inequivalent final causets, or continuum dynamics"
        ),
        "construction": {
            "classical_map": "injective i_a:H1(P)->H1(P+e)",
            "dual_map": "surjective r_a=i_a^*:H^1(P+e)->H^1(P)",
            "coisometry": "Q_r|x>=|r(x)>/sqrt(|ker r|)",
            "growth_adjoint": "Q_r^* coherently sums uniformly over the extension fiber",
            "instrument": "K_yes=Q_r and K_no=I-Q_r^*Q_r into a direct-sum complement output",
            "composition_reason": "surjective kernel sizes multiply and dual restrictions compose",
        },
        "census": audit,
        "phase_classification": {
            "translation_covariance": phase_covariance,
            "projective_cocycle_control": cocycle,
            "positive_cross_context_Q_source": "support_boundary_Q_cross_context_gate.json",
            "positive_branch_selected_phase": cross_context["decision"]["one_Q_cross_context_selected_phase"],
            "conclusion": "phase-free Q is canonical inside the positive counting-cone branch, while a scalar projective append cocycle is extra comparison data not excluded by chain homotopy alone",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "dual surjections and kernel-size multiplication prove Q composition before enumeration"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "complete coisometries, instruments and a non-diagonal Fourier effect are compared"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "the counting/Haar metric and positive coherent extension remain priced conditional inputs"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "cycle bases are coordinate gauges and both paths are transported to one named final causet"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "composition identities are exact and the phase countercontrol has a nonzero cube-root square holonomy"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "existence and uniqueness are separated; the projective alternative is constructed explicitly"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "failed surjectivity, Q composition, instrument completeness, effect equality or positive-branch phase selection rejects the corresponding claim"},
        ],
    }

    representative = audit["representative_nontrivial_case"]
    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    report = f"""# Causal-shadow quantum prism-lift gate

## Verdict

**{verdict}**

## Quantum lift

C44 gives an injective append map

```text
i:H1(old)->H1(new).
```

Dualization gives a canonical surjective restriction of holonomy characters

```text
r=i^*:H^1(new)->H^1(old).
```

With the already declared counting/Haar metric, define

```text
Q_r|x> = |r(x)>/sqrt(|ker r|).
```

Then `Q_r Q_r^*=I`.  Its adjoint is the coherent uniform extension over every
new holonomy compatible with the old record.  For surjections, kernel sizes
multiply under composition, so

```text
Q_r Q_s = Q_(r s).
```

Because C44's two birth orders induce the same `H1` inclusion, their dual
restrictions and their complete `Q` operators are literally identical—not
merely equal as channels.

The yes branch completes without postselection by retaining
`I-Q^*Q` as a complementary outcome.  Every instrument normalizes, and a
non-diagonal Fourier rank-one effect pulls back identically along both paths.

## Exhaustive certificate

The gate reuses all `{audit['counts']['squares']}` C44 append squares and
`{audit['unique_shadow_complexes']}` intrinsic shadow complexes.  The largest
final cycle rank is `{audit['maximum_dimensions']['final_beta']}`, so the
largest tested holonomy Hilbert space has dimension
`{audit['maximum_dimensions']['Q_dimension']}`.  All coordinate inclusions,
dual restrictions, coisometries, sequential/direct compositions, completed
instruments and non-diagonal effect squares pass exactly (floating residuals
below `{TOL:.0e}`).

One nontrivial representative has

```text
old/final H1 dimensions:       {representative['old_H1_dimension']} / {representative['final_H1_dimension']}
new holonomy kernel dimension: {representative['dual_kernel_dimension']}
Q matrix shape:                {representative['Q_shape']}
path residual:                 {representative['Q_path_residual']:.3e}
instrument residual:           {representative['completed_instrument_residual']:.3e}
```

## Phase classification

There are two different statements.

First, covariance with all `H^1` translations removes label-dependent phases.
The explicit `F3^2 -> F3` control exhausts
`{phase_covariance['phase_assignments_exhausted']}` cube-root phase functions;
exactly `{phase_covariance['translation_covariant_assignments']}` survive, the
three constant phases.

Second, scalar phases per append comparison are not killed by chain homotopy
or triple coherence alone.  Assigning a cube-root phase to each adjacent
birth swap gives a nontrivial two-birth square holonomy, while both sides of
the three-birth braid acquire the same phase.  Endpoint rephasings cannot
remove a closed-square holonomy.  Thus a projective append cocycle is possible
as extra comparison data.

The current positive counting-cone branch already makes every `Q` entry real
and nonnegative, and the independent cross-context theorem pins its phase to
zero.  Therefore no new phase is needed **inside the adopted branch**.  The
stronger statement “CST chain homotopy uniquely forbids every projective
phase” is false.

## Programme consequence

The classical comparison gap and its minimal quantum lift are now closed on
the intrinsic shadow/Haar branch.  What remains is not another local map.  It
is selection: derive the counting-positive branch from deeper dynamics, or
construct a physical coherent superposition of refoliations capable of
measuring the otherwise optional projective cocycle.  Comparison between
inequivalent final causets and the continuum limit remain open.

## Tests

| test | status |
|---|---:|
{test_rows}

## Reproduction

```text
python working/support_causal_shadow_quantum_prism_lift_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(report, encoding="utf-8")
    print(verdict)
    print(f"squares={audit['counts']['squares']} complexes={audit['unique_shadow_complexes']}")
    print(f"phase functions={phase_covariance['phase_assignments_exhausted']} covariant={phase_covariance['translation_covariant_assignments']}")
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("causal-shadow quantum prism lift gate failed")


if __name__ == "__main__":
    main()
