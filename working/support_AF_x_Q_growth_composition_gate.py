"""Q_raw face and append-composition gate for x = Pr(A=F).

The earliest noncommutative region sees one coordinate from the currently
reachable invariant diagonal payload family:

    x = probability that the two full-top triangle labels agree.

This gate separates three operations that are easy to conflate:

1. resolved Q_raw faces (parent plus resolved newborn label),
2. ordinary parent-only marginals (newborn label forgotten), and
3. actual preparation of the A,F pair in either append order.

It asks whether common-Q face consistency or the append square fixes x.  No
independence or preferred newborn state is inserted.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

import support_AF_evaluation_state_gate as evaluation
import support_commutant_block_locality_gate as locality
import support_commutant_wedderburn_gate as wedderburn
import support_raw_boundary_Q_lift_gate as raw


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_AF_x_Q_growth_composition_gate.json"
MD_PATH = HERE / "support_AF_x_Q_growth_composition_gate_result.md"
SECTORS = raw.AXES
DIMENSION = math.prod(raw.DIMS)
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def trace_distance(left, right):
    difference = (left - right + (left - right).conj().T) / 2.0
    return float(np.sum(np.abs(np.linalg.eigvalsh(difference))) / 2.0)


def alignment_state(x):
    """Maximum-entropy invariant diagonal state at fixed Pr(A=F)=x."""
    if not -TOL <= x <= 1.0 + TOL:
        raise ValueError(x)
    diagonal = np.zeros(DIMENSION, dtype=float)
    carrier = raw.product_carrier()
    aligned = [index for index, point in enumerate(carrier)
               if point[:2] == point[2:4]]
    misaligned = [index for index, point in enumerate(carrier)
                  if point[:2] != point[2:4]]
    diagonal[aligned] = x / len(aligned)
    diagonal[misaligned] = (1.0 - x) / len(misaligned)
    return np.diag(diagonal.astype(complex))


def alignment_probability(rho):
    return float(sum(
        rho[index, index].real
        for index, point in enumerate(raw.product_carrier())
        if point[:2] == point[2:4]
    ))


def partial_trace_axis(rho, axis):
    tensor = rho.reshape(raw.DIMS + raw.DIMS)
    reduced = np.trace(tensor, axis1=axis, axis2=len(raw.DIMS) + axis)
    dimension = DIMENSION // raw.DIMS[axis]
    return reduced.reshape(dimension, dimension)


def block_indices(parent_sectors, child_sectors):
    indices = []
    for sector in child_sectors:
        block = parent_sectors.index(sector)
        indices.extend(range(block * DIMENSION, (block + 1) * DIMENSION))
    return np.asarray(indices, dtype=int)


def coherent_lift(rho, sectors, append_unitaries, weights):
    total = sum(weights[sector] for sector in sectors)
    isometry = np.vstack([
        math.sqrt(weights[sector] / total)
        * append_unitaries[sector].conj().T
        for sector in sectors
    ])
    q_map = isometry.conj().T
    lifted = isometry @ rho @ isometry.conj().T
    return isometry, q_map, lifted


def q_face_audit(rho, append_unitaries, weights):
    full_isometry, full_q, full_lift = coherent_lift(
        rho, SECTORS, append_unitaries, weights
    )
    full_mass = sum(weights.values())
    one_step = []
    two_step = []
    for omitted in SECTORS:
        face = tuple(sector for sector in SECTORS if sector != omitted)
        indices = block_indices(SECTORS, face)
        retained_mass = sum(weights[sector] for sector in face) / full_mass
        restricted = full_lift[np.ix_(indices, indices)] / retained_mass
        face_isometry, face_q, expected = coherent_lift(
            rho, face, append_unitaries, weights
        )
        reconstructed = face_q @ restricted @ face_q.conj().T
        one_step.append({
            "omitted_sector": omitted,
            "face": list(face),
            "normalized_face_residual": max_abs(restricted - expected),
            "Q_reconstruction_residual": max_abs(reconstructed - rho),
            "reconstructed_x_residual": abs(
                alignment_probability(reconstructed)
                - alignment_probability(rho)
            ),
            "face_isometry_residual": max_abs(
                face_isometry.conj().T @ face_isometry - np.eye(DIMENSION)
            ),
        })

    for target in itertools.combinations(SECTORS, 3):
        target = tuple(target)
        target_indices = block_indices(SECTORS, target)
        target_mass = sum(weights[sector] for sector in target)
        direct = full_lift[np.ix_(target_indices, target_indices)] / (target_mass / full_mass)
        routes = []
        omitted = tuple(sector for sector in SECTORS if sector not in target)
        for first_omitted in omitted:
            intermediate = tuple(
                sector for sector in SECTORS if sector != first_omitted
            )
            intermediate_indices = block_indices(SECTORS, intermediate)
            intermediate_mass = sum(weights[sector] for sector in intermediate)
            first = full_lift[np.ix_(intermediate_indices, intermediate_indices)] / (
                intermediate_mass / full_mass
            )
            second_indices = block_indices(intermediate, target)
            second = first[np.ix_(second_indices, second_indices)] / (
                target_mass / intermediate_mass
            )
            routes.append(second)
        _, target_q, expected = coherent_lift(
            rho, target, append_unitaries, weights
        )
        two_step.append({
            "target": list(target),
            "direct_expected_residual": max_abs(direct - expected),
            "route_1_expected_residual": max_abs(routes[0] - expected),
            "route_2_expected_residual": max_abs(routes[1] - expected),
            "two_route_residual": max_abs(routes[0] - routes[1]),
            "Q_reconstruction_residual": max_abs(
                target_q @ direct @ target_q.conj().T - rho
            ),
        })
    return {
        "sector_weights": dict(weights),
        "full_isometry_residual": max_abs(
            full_isometry.conj().T @ full_isometry - np.eye(DIMENSION)
        ),
        "full_Q_coisometry_residual": max_abs(
            full_q @ full_q.conj().T - np.eye(DIMENSION)
        ),
        "one_step": one_step,
        "two_step": two_step,
        "maximum_one_step_residual": max(
            max(row["normalized_face_residual"], row["Q_reconstruction_residual"])
            for row in one_step
        ),
        "maximum_two_step_residual": max(
            max(row["direct_expected_residual"],
                row["route_1_expected_residual"],
                row["route_2_expected_residual"],
                row["two_route_residual"],
                row["Q_reconstruction_residual"])
            for row in two_step
        ),
        "maximum_x_residual": max(
            row["reconstructed_x_residual"] for row in one_step
        ),
    }


def append_square(x):
    """Both causal orders for the complete simultaneous-permutation kernel."""
    conditional = np.full((3, 3), (1.0 - x) / 2.0, dtype=float)
    np.fill_diagonal(conditional, x)
    forward = conditional / 3.0  # P(A=a) P(F=f|A=a)
    reverse = conditional.T / 3.0  # P(F=f) P(A=a|F=f)
    forward_vector = np.sqrt(forward.reshape(-1))
    reverse_vector = np.sqrt(reverse.T.reshape(-1))

    permutations = tuple(itertools.permutations(range(3)))
    covariance_residual = 0.0
    for permutation in permutations:
        transformed = forward[np.ix_(permutation, permutation)]
        covariance_residual = max(
            covariance_residual, max_abs(transformed - forward)
        )
    return {
        "x": x,
        "conditional_equal_probability": x,
        "conditional_each_unequal_probability": (1.0 - x) / 2.0,
        "minimum_kernel_entry": float(np.min(conditional)),
        "maximum_row_normalization_residual": max_abs(
            np.sum(conditional, axis=1) - np.ones(3)
        ),
        "uniform_A_marginal_residual": max_abs(
            np.sum(forward, axis=1) - np.ones(3) / 3.0
        ),
        "uniform_F_marginal_residual": max_abs(
            np.sum(forward, axis=0) - np.ones(3) / 3.0
        ),
        "classical_two_order_residual": max_abs(forward - reverse),
        "positive_cone_two_order_residual": max_abs(
            forward_vector - reverse_vector
        ),
        "full_top_swap_residual": max_abs(forward - forward.T),
        "simultaneous_label_covariance_residual": covariance_residual,
        "recovered_alignment_probability": float(np.trace(forward)),
    }


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def markdown(result):
    summary = result["summary"]
    face_rows = "\n".join(
        "| {axis} | {meaning} | {distance:.6f} |".format(
            axis=row["missing_axis"],
            meaning=row["x_status"],
            distance=row["endpoint_parent_marginal_trace_distance"],
        )
        for row in result["parent_only_faces"]
    )
    return rf"""# Q_raw and append-composition gate for the A+F state coordinate

## Verdict

**Neither `Q_raw` face consistency nor the append-composition square fixes
the relational state coordinate (x=Pr(A=F)).**

They do something more precise:

```text
resolved Q_raw face:     preserves every x exactly
parent missing A or F:   forgets x
parent missing P,Q,R:    retains x
two append orders:       agree for every 0 <= x <= 1
```

Across the tested values `{summary['x_values_tested']}` and both uniform and
unequal positive missing-sector weights, all one-step and two-step
resolved-face residuals are below
`{summary['maximum_Q_face_residual']:.3e}`; the reconstructed alignment
probability changes by at most `{summary['maximum_Q_x_residual']:.3e}`.
The two causal append orders agree below
`{summary['maximum_append_square_residual']:.3e}` throughout the interval.

## Why the two kinds of face differ

The passing raw functor uses a *resolved newborn* domain.  Parent plus newborn
label is unitarily the same 72-state child carrier, so the correlation between
`A` and `F` is still present.  Normalized restriction of the coherent `Q_raw`
lift therefore returns the same internal density operator for every sector
subset.  This proves durability, not selection.

An ordinary parent-only marginal really deletes the missing tensor factor:

| missing record | status of x | trace distance between x=0 and x=1 parent marginals |
|---|---|---:|
{face_rows}

Thus an `A`-missing or `F`-missing parent contains no alignment correlation by
itself.  The correlation is supplied when the second full-top record is
appended.

## Complete covariant append square

Simultaneous relabeling of the three triangle labels and exchange `A<->F`
allow the stochastic kernel

\[
 P(F=f\mid A=a)=
 \begin{{cases}}
 x,&f=a,\\
 (1-x)/2,&f\ne a.
 \end{{cases}}
\]

Starting from uniform `A`, or starting from uniform `F` and applying the
reverse kernel, produces the same joint state:

\[
 P_x(a,f)=
 \begin{{cases}}
 x/3,&a=f,\\
 (1-x)/6,&a\ne f.
 \end{{cases}}
\]

The positive-cone amplitudes `sqrt(P_x)` also close the square for every `x`.
Hence order independence, covariance, positivity, and full-top exchange leave
the entire interval.  The special value `x=1/3` follows only after imposing
independent uniform newborn labels.  Independence is an additional dynamical
premise; it is not implied by `Q_raw` or register-aware locality.

## Interpretation

This gate does not promote `x` to a new bulk coupling.  It shows that the same
finite mathematics admits two readings:

1. `x` is a boundary-state correlation transported unchanged by resolved
   comparison; or
2. a universal conditional append kernel prepares that correlation whenever
   the second full top is born, making `x` a genuine law parameter.

The present one-carrier composition square cannot distinguish those readings.
Doing so requires reuse across overlapping `A+F` regions or scale extension,
where one already-prepared full-top record participates in more than one
alignment relation.  That is the first context in which a state assignment
and a repeatable coupling make different predictions.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The conditional kernel and normalized-Q identities decide the interval analytically. |
| Observable well-defined | CLEAN | `x=Pr(A=F)` is a relational equality read invariant under common relabeling and top exchange. |
| Smuggled assumptions | CAUGHT | Independent newborns would force `x=1/3`; the gate reports this only as an extra premise. |
| Physical vs algorithmic | CLEAN | Every Q face, both routes to every three-sector face, and both append orders are exhausted. |
| Effect size | CLEAN | Endpoint parent marginals are either identical or trace distance one. |
| Simplest alternative | CLEAN | Q preservation is identified as resolved-label unitarity, not emergent state selection. |
| Falsifiability | CLEAN | Any face changing x or any append-order defect away from a special x would have constrained the interval. |

The caught assumption stops us from declaring `x=1/3` derived.

Reproduction:

```text
python working/support_AF_x_Q_growth_composition_gate.py
```
"""


def main():
    data = wedderburn.commutant_basis()
    regional_basis, _, regional_residual = locality.intersection_basis(
        data["matrices"], (0, 1)
    )
    append_unitaries = {
        sector: raw.resolved_append_unitary(sector) for sector in SECTORS
    }
    x_values = (0.0, 0.2, 1.0 / 3.0, 0.7, 1.0)
    weight_sets = {
        "uniform": {sector: 1.0 for sector in SECTORS},
        "unequal": dict(zip(SECTORS, (1.0, 2.0, 3.0, 5.0, 7.0))),
    }
    state_rows = []
    q_rows = []
    square_rows = []
    for x in x_values:
        rho = alignment_state(x)
        projected = evaluation.hs_projection(rho, regional_basis)
        state_rows.append({
            "x": x,
            "trace": float(np.trace(rho).real),
            "minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(rho))),
            "recovered_x": alignment_probability(rho),
            "regional_projection_trace": float(np.trace(projected).real),
            "causal_commutator_residual": max(
                max_abs(rho @ operator - operator @ rho)
                for operator in data["causal_operators"]
            ),
            "associator_commutator_residual": max(
                max_abs(rho @ operator - operator @ rho)
                for operator in data["associators"]
            ),
        })
        for weight_name, weights in weight_sets.items():
            q_rows.append({
                "x": x,
                "weight_control": weight_name,
                **q_face_audit(rho, append_unitaries, weights),
            })
        square_rows.append(append_square(x))

    endpoint0 = alignment_state(0.0)
    endpoint1 = alignment_state(1.0)
    parent_faces = []
    for axis, name in enumerate(raw.AXES):
        marginal0 = partial_trace_axis(endpoint0, axis)
        marginal1 = partial_trace_axis(endpoint1, axis)
        distance = trace_distance(marginal0, marginal1)
        parent_faces.append({
            "missing_axis": name,
            "endpoint_parent_marginal_trace_distance": distance,
            "x_status": "erased" if distance < TOL else "retained",
            "marginal_trace_residual": max(
                abs(np.trace(marginal0).real - 1.0),
                abs(np.trace(marginal1).real - 1.0),
            ),
        })

    # Directly certify that the regional endpoint line is the restriction of
    # these maximum-entropy full-carrier states.
    regional0 = evaluation.hs_projection(endpoint0, regional_basis)
    regional1 = evaluation.hs_projection(endpoint1, regional_basis)
    regional_endpoint_distance = trace_distance(regional0, regional1)

    max_q_face = max(
        max(row["maximum_one_step_residual"], row["maximum_two_step_residual"])
        for row in q_rows
    )
    max_q_x = max(row["maximum_x_residual"] for row in q_rows)
    max_square = max(
        max(row["classical_two_order_residual"],
            row["positive_cone_two_order_residual"],
            row["full_top_swap_residual"],
            row["simultaneous_label_covariance_residual"],
            row["maximum_row_normalization_residual"])
        for row in square_rows
    )
    result = {
        "experiment": "common-x Q_raw face and append-composition square",
        "verdict": (
            "Q_raw preserves every x and covariant append-order consistency "
            "leaves the full interval 0<=x<=1"
        ),
        "summary": {
            "x_definition": "Pr(A=F)",
            "x_values_tested": list(x_values),
            "Q_sector_weight_controls": weight_sets,
            "maximum_Q_face_residual": max_q_face,
            "maximum_Q_x_residual": max_q_x,
            "maximum_append_square_residual": max_square,
            "regional_endpoint_trace_distance": regional_endpoint_distance,
            "Q_raw_fixes_x": False,
            "append_composition_fixes_x": False,
            "independent_uniform_append_value": 1.0 / 3.0,
            "independence_is_derived": False,
        },
        "state_family": state_rows,
        "resolved_Q_raw_faces": q_rows,
        "parent_only_faces": parent_faces,
        "append_composition_square": {
            "complete_covariant_classical_kernel": (
                "P(equal|old)=x; P(each unequal|old)=(1-x)/2"
            ),
            "rows": square_rows,
            "allowed_interval": [0.0, 1.0],
            "positive_cone_phase_used": 0.0,
            "phase_selection_source": (
                "previous cross-context Q-growth theorem; not re-fitted here"
            ),
        },
        "checks": {
            "regional_intersection_residual": regional_residual,
            "parent_missing_A_erases_x": parent_faces[0]["x_status"] == "erased",
            "parent_missing_F_erases_x": parent_faces[1]["x_status"] == "erased",
            "parents_missing_PQR_retain_x": all(
                row["x_status"] == "retained" for row in parent_faces[2:]
            ),
            "all_state_samples_covariant": all(
                row["causal_commutator_residual"] < TOL
                and row["associator_commutator_residual"] < TOL
                for row in state_rows
            ),
            "all_Q_faces_pass": max_q_face < TOL and max_q_x < TOL,
            "all_append_squares_pass": max_square < TOL,
        },
        "decision": {
            "one_common_x_survives_all_resolved_faces": True,
            "one_common_x_survives_append_order_exchange": True,
            "x_selected_by_current_composition_laws": False,
            "x_may_be_boundary_state_data": True,
            "x_may_be_repeatable_append_kernel_parameter": True,
            "single_carrier_gate_distinguishes_state_from_law": False,
            "next_gate": (
                "overlapping A+F regions sharing one full-top record, with one "
                "global state versus one reusable local kernel"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN"},
            {"check": "2. Observable well-defined", "status": "CLEAN"},
            {"check": "3. Smuggled assumptions", "status": "CAUGHT"},
            {"check": "4. Physical vs artifact", "status": "CLEAN"},
            {"check": "5. Effect size", "status": "CLEAN"},
            {"check": "6. Simplest alternative", "status": "CLEAN"},
            {"check": "7. Falsifiability", "status": "CLEAN"},
        ],
        "stopped_before_imposing_newborn_independence": True,
    }

    assert DIMENSION == 72
    assert len(regional_basis) == 10
    assert regional_residual < TOL
    assert all(abs(row["trace"] - 1.0) < TOL for row in state_rows)
    assert all(row["minimum_eigenvalue"] > -TOL for row in state_rows)
    assert all(abs(row["recovered_x"] - row["x"]) < TOL for row in state_rows)
    assert result["checks"]["all_state_samples_covariant"]
    assert result["checks"]["parent_missing_A_erases_x"]
    assert result["checks"]["parent_missing_F_erases_x"]
    assert result["checks"]["parents_missing_PQR_retain_x"]
    assert result["checks"]["all_Q_faces_pass"]
    assert result["checks"]["all_append_squares_pass"]
    assert regional_endpoint_distance > 1.0 - TOL
    assert all(
        abs(row["recovered_alignment_probability"] - row["x"]) < TOL
        for row in square_rows
    )

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8"
    )
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
