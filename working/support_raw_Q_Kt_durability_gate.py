"""Durability of the raw support-boundary K_t state segment.

This is the carrier-correct replacement for the old chain/V D4 lift.  The
passing raw functor has five missing-birth sectors A,F,P,Q,R.  Each resolved
parent-plus-newborn domain is unitarily identified with the common M72 child
carrier.  We form the coherent/recorded state segment, restrict it to every
four-sector face, and compare every two-step route to a three-sector face.

The cylinder used here is normalized face restriction on this support orbit.
It does not import the unrelated 132,283-history chain/V cylinder.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

import support_raw_boundary_Q_lift_gate as raw


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_raw_Q_Kt_durability_gate.json"
MD_PATH = HERE / "support_raw_Q_Kt_durability_gate_result.md"
SECTORS = raw.AXES
INTERNAL_DIMENSION = 72
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def normalized_weights(sectors, weights):
    total = sum(weights[sector] for sector in sectors)
    return {sector: weights[sector] / total for sector in sectors}


def state_effect(sectors, weights, visibility, append_unitaries):
    probabilities = normalized_weights(sectors, weights)
    synthesis = np.hstack([
        math.sqrt(probabilities[sector]) * append_unitaries[sector]
        for sector in sectors
    ])
    coherent = synthesis.conj().T @ synthesis
    recorded = raw.block_diag([
        probabilities[sector] * np.eye(INTERNAL_DIMENSION)
        for sector in sectors
    ])
    effect = (1.0 - visibility) * recorded + visibility * coherent
    return {
        "effect": effect,
        "coherent": coherent,
        "recorded": recorded,
        "probabilities": probabilities,
        "coisometry_residual": max_abs(
            synthesis @ synthesis.conj().T - np.eye(INTERNAL_DIMENSION)
        ),
    }


def block_indices(parent_sectors, child_sectors):
    indices = []
    for sector in child_sectors:
        block = parent_sectors.index(sector)
        indices.extend(range(
            block * INTERNAL_DIMENSION,
            (block + 1) * INTERNAL_DIMENSION,
        ))
    return np.asarray(indices, dtype=int)


def restrict_effect(effect, parent_sectors, child_sectors, weights):
    indices = block_indices(parent_sectors, child_sectors)
    retained_mass = sum(weights[sector] for sector in child_sectors) / sum(
        weights[sector] for sector in parent_sectors
    )
    return effect[np.ix_(indices, indices)] / retained_mass


def infer_uniform_visibility(effect, sector_count):
    eigenvalues = np.linalg.eigvalsh(effect)
    low = float(np.mean(eigenvalues[:(sector_count - 1) * INTERNAL_DIMENSION]))
    high = float(np.mean(eigenvalues[(sector_count - 1) * INTERNAL_DIMENSION:]))
    return high - low, low, high


def infer_block_visibility(effect, sectors, probabilities, append_unitaries):
    values = []
    for left_index, left in enumerate(sectors):
        for right in sectors[left_index + 1:]:
            left_slice = slice(
                left_index * INTERNAL_DIMENSION,
                (left_index + 1) * INTERNAL_DIMENSION,
            )
            right_index = sectors.index(right)
            right_slice = slice(
                right_index * INTERNAL_DIMENSION,
                (right_index + 1) * INTERNAL_DIMENSION,
            )
            block = effect[left_slice, right_slice]
            transported = (
                append_unitaries[left]
                @ block
                @ append_unitaries[right].conj().T
            )
            scale = math.sqrt(probabilities[left] * probabilities[right])
            values.append(float(np.real(np.trace(transported)
                                        / INTERNAL_DIMENSION / scale)))
    return values


def one_step_audit(weights, visibility, append_unitaries):
    parent = state_effect(SECTORS, weights, visibility, append_unitaries)
    rows = []
    for omitted in SECTORS:
        face = tuple(sector for sector in SECTORS if sector != omitted)
        restricted = restrict_effect(
            parent["effect"], SECTORS, face, weights
        )
        expected = state_effect(
            face, weights, visibility, append_unitaries
        )["effect"]
        inferred = infer_block_visibility(
            restricted,
            face,
            normalized_weights(face, weights),
            append_unitaries,
        )
        rows.append({
            "omitted_sector": omitted,
            "face": list(face),
            "cylinder_residual": max_abs(restricted - expected),
            "inferred_visibility_min": min(inferred),
            "inferred_visibility_max": max(inferred),
            "visibility_residual": max(
                abs(value - visibility) for value in inferred
            ),
        })
    return parent, rows


def two_step_audit(weights, visibility, append_unitaries):
    parent = state_effect(SECTORS, weights, visibility, append_unitaries)
    rows = []
    for target in itertools.combinations(SECTORS, 3):
        target = tuple(target)
        omitted = tuple(sector for sector in SECTORS if sector not in target)
        direct = restrict_effect(
            parent["effect"], SECTORS, target, weights
        )
        routes = []
        for first_omitted in omitted:
            intermediate = tuple(
                sector for sector in SECTORS if sector != first_omitted
            )
            first = restrict_effect(
                parent["effect"], SECTORS, intermediate, weights
            )
            second = restrict_effect(
                first, intermediate, target, weights
            )
            routes.append(second)
        expected = state_effect(
            target, weights, visibility, append_unitaries
        )["effect"]
        rows.append({
            "target_face": list(target),
            "omitted_sectors": list(omitted),
            "direct_expected_residual": max_abs(direct - expected),
            "route_one_expected_residual": max_abs(routes[0] - expected),
            "route_two_expected_residual": max_abs(routes[1] - expected),
            "two_route_residual": max_abs(routes[0] - routes[1]),
        })
    return rows


def positivity_formula(stage, visibility):
    parallel = (1.0 + (stage - 1) * visibility) / stage
    perpendicular = (1.0 - visibility) / stage
    return parallel, perpendicular


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    return value


def main():
    raw_certificate = json.loads(
        (HERE / "support_raw_boundary_Q_lift_gate.json").read_text(
            encoding="utf-8"
        )
    )
    assert raw_certificate["decision"]["passing_raw_lifts"] == [
        "unlabeled_five_resolved_newborn"
    ]

    append_unitaries = {
        sector: raw.resolved_append_unitary(sector) for sector in SECTORS
    }
    uniform_weights = {sector: 1.0 for sector in SECTORS}
    unequal_weights = dict(zip(SECTORS, (1.0, 2.0, 3.0, 5.0, 7.0)))
    visibilities = (0.0, 0.25, 0.5, 0.75, 1.0)

    uniform_rows = []
    unequal_rows = []
    for visibility in visibilities:
        parent, faces = one_step_audit(
            uniform_weights, visibility, append_unitaries
        )
        two_step = two_step_audit(
            uniform_weights, visibility, append_unitaries
        )
        inferred, low, high = infer_uniform_visibility(
            parent["effect"], len(SECTORS)
        )
        uniform_rows.append({
            "visibility": visibility,
            "parent_minimum_eigenvalue": float(
                np.linalg.eigvalsh(parent["effect"]).min()
            ),
            "parent_maximum_eigenvalue": float(
                np.linalg.eigvalsh(parent["effect"]).max()
            ),
            "parent_coisometry_residual": parent["coisometry_residual"],
            "spectrally_inferred_visibility": inferred,
            "spectral_low": low,
            "spectral_high": high,
            "maximum_one_step_cylinder_residual": max(
                row["cylinder_residual"] for row in faces
            ),
            "maximum_one_step_visibility_residual": max(
                row["visibility_residual"] for row in faces
            ),
            "maximum_two_step_path_residual": max(
                row["two_route_residual"] for row in two_step
            ),
            "maximum_two_step_expected_residual": max(
                max(row["direct_expected_residual"],
                    row["route_one_expected_residual"],
                    row["route_two_expected_residual"])
                for row in two_step
            ),
            "faces": faces,
            "two_step_faces": two_step,
        })

        unequal_parent, unequal_faces = one_step_audit(
            unequal_weights, visibility, append_unitaries
        )
        unequal_two_step = two_step_audit(
            unequal_weights, visibility, append_unitaries
        )
        unequal_rows.append({
            "visibility": visibility,
            "parent_minimum_eigenvalue": float(
                np.linalg.eigvalsh(unequal_parent["effect"]).min()
            ),
            "maximum_one_step_cylinder_residual": max(
                row["cylinder_residual"] for row in unequal_faces
            ),
            "maximum_one_step_visibility_residual": max(
                row["visibility_residual"] for row in unequal_faces
            ),
            "maximum_two_step_path_residual": max(
                row["two_route_residual"] for row in unequal_two_step
            ),
            "maximum_two_step_expected_residual": max(
                max(row["direct_expected_residual"],
                    row["route_one_expected_residual"],
                    row["route_two_expected_residual"])
                for row in unequal_two_step
            ),
        })

    # All-stage exchangeable positivity.  At stage n the two scalar
    # eigenvalues are (1+(n-1)t)/n and (1-t)/n.  Their intersection over all
    # n is exactly 0 <= t <= 1.
    all_stage_controls = []
    for visibility in (-0.1, 0.0, 0.5, 1.0, 1.1):
        rows = []
        for stage in range(2, 21):
            parallel, perpendicular = positivity_formula(stage, visibility)
            rows.append({
                "stage": stage,
                "parallel_eigenvalue": parallel,
                "perpendicular_eigenvalue": perpendicular,
                "positive": min(parallel, perpendicular) >= -TOL,
            })
        all_stage_controls.append({
            "visibility": visibility,
            "stages_2_to_20_all_positive": all(row["positive"] for row in rows),
            "first_failing_stage": next(
                (row["stage"] for row in rows if not row["positive"]), None
            ),
            "rows": rows,
        })

    # Assertions certify exact durability rather than approximate persistence.
    assert all(
        row["parent_coisometry_residual"] < TOL
        and row["parent_minimum_eigenvalue"] > -TOL
        and abs(row["spectrally_inferred_visibility"] - row["visibility"]) < TOL
        and row["maximum_one_step_cylinder_residual"] < TOL
        and row["maximum_one_step_visibility_residual"] < TOL
        and row["maximum_two_step_path_residual"] < TOL
        and row["maximum_two_step_expected_residual"] < TOL
        for row in uniform_rows
    )
    assert all(
        row["parent_minimum_eigenvalue"] > -TOL
        and row["maximum_one_step_cylinder_residual"] < TOL
        and row["maximum_one_step_visibility_residual"] < TOL
        and row["maximum_two_step_path_residual"] < TOL
        and row["maximum_two_step_expected_residual"] < TOL
        for row in unequal_rows
    )
    assert all_stage_controls[0]["first_failing_stage"] == 12
    assert all_stage_controls[1]["stages_2_to_20_all_positive"]
    assert all_stage_controls[2]["stages_2_to_20_all_positive"]
    assert all_stage_controls[3]["stages_2_to_20_all_positive"]
    assert all_stage_controls[4]["first_failing_stage"] == 2

    result = {
        "gate": "raw_Q_Kt_exact_face_durability",
        "scope": (
            "five-sector resolved-newborn support carrier and all normalized "
            "four-/three-sector face restrictions"
        ),
        "carrier_guard": {
            "correct_carrier": "support M72 with F/P/Q/R typed births",
            "old_chain_V_D4_harness_reused": False,
            "reason": "the earlier applicability gate proved the carriers nonisomorphic",
        },
        "uniform_weight_audits": uniform_rows,
        "unequal_weight_control": {
            "weights": unequal_weights,
            "audits": unequal_rows,
        },
        "analytical_theorem": {
            "uniform_effect": (
                "E_t^(n)=((1-t)/n) I_n tensor I72 + "
                "t |Omega_n><Omega_n| tensor I72"
            ),
            "eigenvalues": {
                "parallel_multiplicity_72": "(1+(n-1)t)/n",
                "perpendicular_multiplicity_72_times_n_minus_1": "(1-t)/n",
            },
            "normalized_face_restriction": (
                "E_t^(n) restricted to m sectors, divided by retained mass "
                "m/n, equals E_t^(m)"
            ),
            "all_stage_positive_interval": "0 <= t <= 1",
            "negative_control": "t=-0.1 first fails positivity at n=12",
            "above_one_control": "t=1.1 fails positivity at n=2",
        },
        "all_stage_controls": all_stage_controls,
        "decision": {
            "Kt_segment_positive": True,
            "all_five_one_step_faces_pass": True,
            "all_ten_two_step_faces_are_path_independent": True,
            "unequal_positive_weights_pass": True,
            "visibility_is_spectrally_observable": True,
            "visibility_preserved_exactly": True,
            "dynamics_selects_endpoint": False,
            "interpretation": (
                "t is a durable global state coordinate (a discrete "
                "Hartle-Hawking datum), not a local growth coupling"
            ),
            "next_question": (
                "whether the decorated CST growth law fixes the positive "
                "history weights p_h; Q_raw and cylinder consistency do not"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "The face-restriction identity and two eigenvalues decide durability before the matrix census."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "For uniform weights t is the gauge-invariant spectral gap; for unequal weights it is recovered from transported off-diagonal block singular values."},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "Only Q_raw, its existing K_t segment, and normalized support-face restriction are used; no decohering channel is added."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "Every face and both orders of every two-step restriction are exhausted, with unequal weights."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "Visibility is preserved exactly, not statistically or approximately."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The result is identified as an exchangeable Gram identity, not claimed as emergent dynamics."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "Any face changing t, any path defect, or loss of positivity on 0<=t<=1 would reject durability."},
        ],
    }

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    maximum_uniform_face = max(
        row["maximum_one_step_cylinder_residual"] for row in uniform_rows
    )
    maximum_uniform_path = max(
        row["maximum_two_step_path_residual"] for row in uniform_rows
    )
    maximum_unequal_face = max(
        row["maximum_one_step_cylinder_residual"] for row in unequal_rows
    )
    maximum_unequal_path = max(
        row["maximum_two_step_path_residual"] for row in unequal_rows
    )
    MD_PATH.write_text(
        f"""# Raw-Q K_t durability theorem

## Verdict

**The complete `K_t` segment is exactly durable on the raw support-carrier
tower.  The cylinder does not select an endpoint.**

This is the carrier-correct test.  It uses the passing resolved-newborn
`Q_raw : C^360 -> C^72` and its five sectors `(A,F,P,Q,R)`.  It does not reuse
the rejected chain/V D4 history harness.

For uniform sector weights, the state effect is unitarily equivalent to

```text
E_t^(n) = ((1-t)/n) I_n tensor I72
          + t |Omega_n><Omega_n| tensor I72.
```

Its eigenvalues are

```text
parallel:      (1+(n-1)t)/n     multiplicity 72
perpendicular: (1-t)/n           multiplicity 72(n-1).
```

Restricting to any `m` sectors and dividing by their retained probability
`m/n` gives exactly `E_t^(m)`.  Therefore `t` is preserved, not merely bounded.

## Exhaustive finite checks

- visibilities tested: `0, 1/4, 1/2, 3/4, 1`
- one-step faces per visibility: 5
- three-sector targets per visibility: 10
- restriction orders per target: 2
- maximum uniform one-step residual: `{maximum_uniform_face:.3e}`
- maximum uniform two-route residual: `{maximum_uniform_path:.3e}`
- maximum unequal-weight one-step residual: `{maximum_unequal_face:.3e}`
- maximum unequal-weight two-route residual: `{maximum_unequal_path:.3e}`

The unequal control uses weights `(1,2,3,5,7)` and also preserves `t` exactly.
For uniform weights, `t` is the spectral gap between the parallel and
perpendicular eigenvalues, so it is invariant under every branch basis gauge.

## All-stage positivity

At a fixed finite stage, negative anticorrelation down to `-1/(n-1)` is
possible.  Requiring extension through arbitrarily many sectors intersects
these intervals to

```text
0 <= t <= 1.
```

The control `t=-0.1` first fails at `n=12`; `t=1.1` fails already at `n=2`.
Thus the same positive segment found at the raw gate is precisely the
all-stage exchangeable cone—not a numerical choice of test points.

## Meaning

`Q_raw` and cylinder consistency select the compositional law.  They preserve
the state coordinate `t` exactly and therefore cannot choose between the
fully recorded state (`t=0`), the pure coherent state (`t=1`), or their mixed
interior.

This is the clean discrete Hartle--Hawking outcome: `t` is a durable global
state datum, not an unfixed local coupling.  The remaining dynamical question
is narrower: does decorated CST determine the positive history weights
`p_h`, or are those the rest of the cosmological state?
""",
        encoding="utf-8",
    )
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
