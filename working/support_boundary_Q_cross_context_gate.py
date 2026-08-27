"""Cross-context and cone-evaluation gate for the support boundary functor Q.

The previous one-context classification left a relative phase in

    Q_[m,n](phi) = [sqrt(m/(m+n)) I, exp(-i phi) sqrt(n/(m+n)) I].

Here one and the same phase convention is required on every binary
decomposition of the four equal marked D3 sectors.  We test the resulting
growth-composition square exactly, then construct the phase-zero comparison as
pairing against the positive state grown from the empty boundary.

Scope: this is the shape-multiplicity/common-qutrit reduction.  It does not
invent the absent raw 24/36-to-72 rectangular append maps or an inter-object
associator acting on shape multiplicity.
"""

from __future__ import annotations

import itertools
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_boundary_Q_cross_context_gate.json"
MD_PATH = HERE / "support_boundary_Q_cross_context_gate_result.md"
TOL = 1.0e-10
SECTORS = ("F", "P", "Q", "R")


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


@lru_cache(maxsize=None)
def binary_trees(leaves):
    """All planar full binary trees preserving the supplied leaf order."""
    if len(leaves) == 1:
        return (leaves[0],)
    trees = []
    for split in range(1, len(leaves)):
        for left in binary_trees(leaves[:split]):
            for right in binary_trees(leaves[split:]):
                trees.append((left, right))
    return tuple(trees)


def fold_coefficients(tree, masses, phase):
    """Return total mass and normalized leaf coefficients for one tree."""
    if isinstance(tree, str):
        return float(masses[tree]), {tree: 1.0 + 0.0j}
    left_mass, left = fold_coefficients(tree[0], masses, phase)
    right_mass, right = fold_coefficients(tree[1], masses, phase)
    total = left_mass + right_mass
    left_scale = math.sqrt(left_mass / total)
    right_scale = np.exp(-1j * phase) * math.sqrt(right_mass / total)
    coefficients = {
        key: left_scale * value for key, value in left.items()
    }
    coefficients.update({
        key: right_scale * value for key, value in right.items()
    })
    return total, coefficients


def canonical_vector(coefficients):
    return np.asarray([coefficients[key] for key in SECTORS], dtype=complex)


def projective_distance(left, right):
    """Distance after the best single output/boundary phase alignment."""
    overlap = np.vdot(left, right)
    alignment = overlap / abs(overlap) if abs(overlap) > TOL else 1.0
    return float(np.linalg.norm(right - alignment * left))


def all_context_vectors(masses, phase):
    rows = []
    for order in itertools.permutations(SECTORS):
        for tree in binary_trees(order):
            total, coefficients = fold_coefficients(tree, masses, phase)
            rows.append({
                "order": "".join(order),
                "tree": repr(tree),
                "total_mass": total,
                "vector": canonical_vector(coefficients),
            })
    return rows


def growth_square(mass_a, mass_b, mass_c, phase):
    """Compare Q_[a+b,c](Q_[a,b]+I) with Q_[a,b+c](I+Q_[b,c])."""
    total = mass_a + mass_b + mass_c
    z = np.exp(-1j * phase)
    left = np.asarray((
        math.sqrt(mass_a / total),
        z * math.sqrt(mass_b / total),
        z * math.sqrt(mass_c / total),
    ), dtype=complex)
    right = np.asarray((
        math.sqrt(mass_a / total),
        z * math.sqrt(mass_b / total),
        z ** 2 * math.sqrt(mass_c / total),
    ), dtype=complex)
    return left, right


def phase_audit(phase, masses):
    contexts = all_context_vectors(masses, phase)
    reference = contexts[0]["vector"]
    distances = [
        projective_distance(reference, row["vector"]) for row in contexts
    ]
    square_rows = []
    for block_sizes in ((1, 1, 1), (1, 1, 2), (1, 2, 1), (2, 1, 1)):
        left, right = growth_square(
            *(6.0 * value for value in block_sizes), phase
        )
        square_rows.append({
            "block_sector_counts": list(block_sizes),
            "ordinary_residual": float(np.linalg.norm(left - right)),
            "projective_residual": projective_distance(left, right),
        })
    return {
        "phase_radians": phase,
        "phase_over_pi": phase / math.pi,
        "contexts_checked": len(contexts),
        "maximum_cross_context_projective_residual": max(distances),
        "contexts_projectively_equal": max(distances) < TOL,
        "maximum_growth_square_residual": max(
            row["ordinary_residual"] for row in square_rows
        ),
        "maximum_projective_growth_square_residual": max(
            row["projective_residual"] for row in square_rows
        ),
        "growth_squares": square_rows,
    }


def cone_evaluation():
    """Construct the normalized positive evaluation state for 4x6 histories."""
    sector_state = np.ones(4, dtype=complex) / 2.0
    history_state = np.ones(24, dtype=complex) / math.sqrt(24.0)

    # Each column embeds the normalized uniform state of one six-history sector.
    sector_embedding = np.zeros((24, 4), dtype=complex)
    for sector in range(4):
        sector_embedding[6 * sector:6 * (sector + 1), sector] = (
            1.0 / math.sqrt(6.0)
        )

    # Coarse shapes: missing F, and the normalized sum of missing P/Q/R.
    shape_embedding = np.zeros((4, 2), dtype=complex)
    shape_embedding[0, 0] = 1.0
    shape_embedding[1:, 1] = 1.0 / math.sqrt(3.0)
    recovered_shape_q = sector_state.conj() @ shape_embedding
    expected_shape_q = np.asarray((0.5, math.sqrt(3.0) / 2.0))

    kernel = np.outer(sector_state, sector_state.conj())
    history_kernel = np.outer(history_state, history_state.conj())

    # Multiplicity reflection fixes F,Q and exchanges P,R.  Since the state is
    # fixed, both the strong-positive and reflected quadratic forms coincide.
    reflection = np.eye(4)[[0, 3, 2, 1]]
    reflected_kernel = reflection @ kernel

    # Reflection positivity certifies the coherent ray but does not select it.
    # Fixed diagonal growth probabilities admit a whole reflected PSD segment
    # between the retained-record state and the maximally coherent state.
    diagonal_kernel = np.eye(4, dtype=complex) / 4.0
    cone_segment = []
    for visibility in (0.0, 0.5, 1.0):
        candidate = (
            (1.0 - visibility) * diagonal_kernel + visibility * kernel
        )
        cone_segment.append({
            "visibility": visibility,
            "minimum_eigenvalue": float(np.linalg.eigvalsh(candidate).min()),
            "rank": int(np.linalg.matrix_rank(candidate, tol=TOL)),
            "trace": float(np.real(np.trace(candidate))),
            "diagonal_residual_from_growth_weights": max_abs(
                np.diag(candidate) - np.ones(4) / 4.0
            ),
            "reflection_invariance_residual": max_abs(
                reflection @ candidate @ reflection.T - candidate
            ),
            "maximum_offdiagonal": max_abs(
                candidate - np.diag(np.diag(candidate))
            ),
        })

    # Tensoring the evaluation with the common internal qutrit gives Q.
    q = np.kron(sector_state.conj().reshape(1, 4), np.eye(3))

    return {
        "sector_state": sector_state,
        "history_state": history_state,
        "sector_embedding_isometry_residual": max_abs(
            sector_embedding.conj().T @ sector_embedding - np.eye(4)
        ),
        "history_to_sector_state_residual": max_abs(
            history_state.conj() @ sector_embedding - sector_state.conj()
        ),
        "coarse_shape_Q": recovered_shape_q,
        "coarse_shape_Q_expected": expected_shape_q,
        "coarse_shape_Q_residual": max_abs(
            recovered_shape_q - expected_shape_q
        ),
        "sector_kernel_minimum_eigenvalue": float(
            np.linalg.eigvalsh(kernel).min()
        ),
        "sector_kernel_rank": int(np.linalg.matrix_rank(kernel, tol=TOL)),
        "history_kernel_minimum_eigenvalue": float(
            np.linalg.eigvalsh(history_kernel).min()
        ),
        "history_kernel_rank": int(
            np.linalg.matrix_rank(history_kernel, tol=TOL)
        ),
        "reflection_invariance_residual": max_abs(
            reflection @ kernel @ reflection.T - kernel
        ),
        "reflected_form_minimum_eigenvalue": float(
            np.linalg.eigvalsh(reflected_kernel).min()
        ),
        "fixed_diagonal_reflection_positive_segment": cone_segment,
        "reflection_positivity_uniquely_selects_rank_one_state": False,
        "rank_one_selection_requires": (
            "the minimal no-record coisometric boundary branch, or an "
            "equivalent purity/maximal-coherence condition"
        ),
        "qutrit_coisometry_residual": max_abs(
            q @ q.conj().T - np.eye(3)
        ),
        "general_weight_formula": (
            "For positive growth weights p_h, |Omega>_h=sqrt(p_h/sum p); "
            "Q_A=<Omega_A| tensor I. Additivity of weights makes every "
            "growth-composition square commute."
        ),
    }


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        if np.iscomplexobj(value):
            return [[float(item.real), float(item.imag)] for item in value]
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    return value


def main():
    record = json.loads(
        (HERE / "support_record_cylinder_tower_gate.json").read_text(
            encoding="utf-8"
        )
    )
    sector_sizes = record["D3_sector_sizes"]
    assert set(sector_sizes.values()) == {6}

    uniform_masses = {sector: 6.0 for sector in SECTORS}
    phases = (0.0, 2.0 * math.pi / 3.0, 4.0 * math.pi / 3.0, math.pi)
    phase_rows = [phase_audit(phase, uniform_masses) for phase in phases]

    # A nonuniform control shows that the result is weight-additivity, not an
    # accident of four equal sectors.
    nonuniform_masses = {"F": 1.0, "P": 2.0, "Q": 3.0, "R": 5.0}
    nonuniform_zero = phase_audit(0.0, nonuniform_masses)
    nonuniform_twisted = phase_audit(2.0 * math.pi / 3.0, nonuniform_masses)
    evaluation = cone_evaluation()

    # The minimal analytical witness is z=z^2 on the unit circle.  Since z is
    # nonzero, the sole solution is z=1, i.e. phi=0 mod 2 pi.
    z_witness = {
        "left_route_proportional_coefficients": ["1", "z", "z"],
        "right_route_proportional_coefficients": ["1", "z", "z^2"],
        "projective_first_component_fixes_global_phase": True,
        "unit_circle_equation": "z=z^2 with |z|=1",
        "solutions": ["z=1"],
        "selected_phase": "phi=0 mod 2pi",
        "common_output_unitary_can_repair_nonzero_phase": False,
        "reason": (
            "The first input block fixes the common output unitary up to the "
            "same global phase; the third block then still requires z=z^2."
        ),
    }

    # Assertions make the claimed pinning and constructive completion the gate.
    assert phase_rows[0]["contexts_checked"] == 120
    assert phase_rows[0]["maximum_cross_context_projective_residual"] < TOL
    assert phase_rows[0]["maximum_growth_square_residual"] < TOL
    assert all(
        row["maximum_cross_context_projective_residual"] > 0.5
        for row in phase_rows[1:]
    )
    assert all(
        row["maximum_projective_growth_square_residual"] > 0.2
        for row in phase_rows[1:]
    )
    assert nonuniform_zero["maximum_cross_context_projective_residual"] < TOL
    assert nonuniform_zero["maximum_growth_square_residual"] < TOL
    assert nonuniform_twisted[
        "maximum_cross_context_projective_residual"
    ] > 0.5
    assert evaluation["sector_embedding_isometry_residual"] < TOL
    assert evaluation["history_to_sector_state_residual"] < TOL
    assert evaluation["coarse_shape_Q_residual"] < TOL
    assert evaluation["sector_kernel_minimum_eigenvalue"] > -TOL
    assert evaluation["history_kernel_minimum_eigenvalue"] > -TOL
    assert evaluation["reflection_invariance_residual"] < TOL
    assert evaluation["reflected_form_minimum_eigenvalue"] > -TOL
    assert all(
        row["minimum_eigenvalue"] > -TOL
        and row["diagonal_residual_from_growth_weights"] < TOL
        and row["reflection_invariance_residual"] < TOL
        for row in evaluation["fixed_diagonal_reflection_positive_segment"]
    )
    assert [
        row["rank"]
        for row in evaluation["fixed_diagonal_reflection_positive_segment"]
    ] == [4, 4, 1]
    assert evaluation["qutrit_coisometry_residual"] < TOL

    result = {
        "gate": "cross_context_pins_Q_and_cone_constructs_evaluation",
        "scope": (
            "shape-multiplicity/common-qutrit reduction with one normalized "
            "fold law on every marked decomposition"
        ),
        "marked_support_data": {
            "sectors": list(SECTORS),
            "histories_per_sector": 6,
            "binary_tree_contexts_checked": 120,
            "raw_rectangular_append_maps_added": False,
        },
        "analytical_witness": z_witness,
        "phase_controls": phase_rows,
        "nonuniform_weight_control": {
            "masses": nonuniform_masses,
            "phase_zero": nonuniform_zero,
            "phase_two_pi_over_three": nonuniform_twisted,
        },
        "cone_evaluation_state": evaluation,
        "associator_scope": {
            "certified_support_associator_retained": True,
            "acts_on_internal_support_label_orderings": True,
            "inter_object_associator_on_shape_multiplicity_supplied": False,
            "scalar_or_common_output_associator_repairs_twisted_fold": False,
            "branch_dependent_repair_status": (
                "would be new decomposition-dependent comparison data"
            ),
        },
        "decision": {
            "single_context_U1_survives": False,
            "one_Q_cross_context_selected_phase": "phi=0 mod 2pi",
            "Q_growth_composition_square": "PASS at the selected phase",
            "evaluation_state_requires_independent_postulate_here": False,
            "evaluation_state_constructed_from": (
                "normalized positive growth/counting cone from the empty object"
            ),
            "finite_reflection_positive_control": "PASS",
            "reflection_positivity_selects_coherent_evaluation_uniquely": False,
            "within_minimal_no_record_coisometric_branch_Q_unique": True,
            "discrete_Hartle_Hawking_state_needed_for_relative_Q_phase": False,
            "discrete_Hartle_Hawking_interpretation_remaining": (
                "possible name for the global choice of coherence/record policy "
                "and growth weights if later laws do not select them"
            ),
            "remaining_global_state_freedom": (
                "the underlying positive growth weights and, outside the "
                "minimal no-record branch, the coherent-versus-recorded "
                "completion of their fixed diagonal"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "The three-block equation z=z^2 pins the phase before the 120-context exhaustion."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "Maps are compared projectively in a single fixed boundary gauge; the growth-square residual is basis invariant."},
            {"check": "3. Smuggled assumptions", "status": "CAUGHT AND CONTAINED", "note": "No raw append map is invented, and the rank-one cone state is not claimed to follow from reflection positivity alone; it is selected only inside the stated no-record coisometric branch."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "All permutations and binary decomposition trees are exhausted, with a nonuniform-weight control."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "Nonzero phase controls have order-one cross-context and composition defects."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "A common output phase/unitary cannot absorb the mismatch; a branch-dependent repair would add the missing datum by hand."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "Any nonzero phase satisfying all 120 contexts, or a negative reflected Gram eigenvalue, would reverse the conclusion."},
        ],
    }

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    MD_PATH.write_text(
        f"""# Cross-context boundary-Q and cone-evaluation gate

## Verdict

**Cross-context consistency removes the apparent new-physics phase.**

Resolve the earlier 6:18 shape split into its four marked sectors
`F,P,Q,R`, each containing six histories.  Apply the same normalized binary
comparison law in every context.  For three blocks the two composition routes
have coefficients

```text
left  ~ (1,z,z)
right ~ (1,z,z^2),      z=exp(-i phi).
```

Projective equality fixes the common output phase from the first component and
then requires `z=z^2`.  On the unit circle the unique solution is `z=1`, hence

```text
phi = 0 mod 2 pi.
```

The exhaustive control checks all {phase_rows[0]['contexts_checked']} ordered
binary decomposition contexts of the four sectors.  Phase zero has maximum
cross-context and growth-square residuals
`{phase_rows[0]['maximum_cross_context_projective_residual']:.3e}` and
`{phase_rows[0]['maximum_growth_square_residual']:.3e}`.  Every displayed
nonzero control fails by order one.  The conclusion also passes unequal
positive sector weights `(1,2,3,5)`, so it is a consequence of additive growth
weight, not the accidental 6:6:6:6 count.

## Constructive evaluation state

Inside the minimal no-record coisometric branch, the selected map is
constructed rather than separately postulated.  Let the 24 natural histories
carry the normalized positive cone vector

```text
|Omega> = (1/sqrt(24)) sum_h |h>.
```

Pairing with `Omega` and tensoring the common internal qutrit gives the
comparison coisometry.  On the four marked sectors its vector is
`(1/2,1/2,1/2,1/2)`; after combining `P,Q,R` it is exactly the previously
classified

```text
Q = [ (1/2) I3, (sqrt(3)/2) I3 ].
```

The corresponding kernels are normalized rank-one positive Gram matrices.
The multiplicity reflection exchanging `P` and `R` fixes `Omega`; the reflected
Gram form has minimum eigenvalue
`{evaluation['reflected_form_minimum_eigenvalue']:.3e}`.  Thus the finite
reflection-positivity control passes.

There is an essential qualification.  Reflection positivity proves that this
state is allowed; it does not select its rank-one coherence.  At the same fixed
diagonal growth weights, every

```text
K_t = (1-t) diag(p) + t |sqrt(p)><sqrt(p)|,   0 <= t <= 1,
```

is positive and reflection invariant.  The controls at `t=0,1/2,1` have ranks
`4,4,1`.  Selecting `t=1` is automatic only after choosing the minimal
no-record coisometric boundary branch.  The retained-record branch remains a
different consistent global state/completion.

More generally, positive growth weights give
`Omega_h=sqrt(p_h/sum p)`.  Weight additivity makes the same composition square
commute on every decomposition.  What remains free is only the underlying
growth state if the CST dynamics have not fixed those weights—not an additional
relative phase in Q.

## Scope and consequence

This result lives in the same common-qutrit/multiplicity reduction as the
one-context classification.  The certified support associator remains active
on internal support-label orderings, but the current package supplies no
separate inter-object associator on shape multiplicity.  A scalar or common
output associator cannot repair a nonzero phase; a branch-dependent one would
be new comparison data.

Therefore a discrete Hartle--Hawking boundary condition is **not required for
the relative phase of Q**.  The prior U(1) was a single-context artifact.  A
global state question nevertheless remains: do later laws select both the
positive growth weights and the coherent-versus-recorded cone completion?  If
not, *that pair*, rather than the discarded Q phase, is the honest discrete
Hartle--Hawking datum.
""",
        encoding="utf-8",
    )
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
