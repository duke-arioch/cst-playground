"""Classify joint public-interface / holonomy archive overlaps.

The previous complete-history gate found that the old public-interface O6
overlap is normalized on its original diagonal, but not on the diagnostic
direct-product extension of the actual factorized history weights after the
diamond heat action is restored.  Here we ask whether allowing the overlap to
depend on both independent ledgers can repair the mismatch.

For x=(g,h) in K=(Z3^2)^2, every normalized positive-definite overlap has the
finite Bochner form

    z(x) = sum_k w_k chi_k(x),  w_k >= 0,  sum_k w_k = 1.

The heat kernel is affine in r=exp(-t).  Therefore normalization for every
t>=0 is equivalent to two complex linear equations in w, rather than a scan
over selected areas.  Reflection is imposed by z(g,-h)=conj(z(g,h)).

The direct-product Z3^2 history diagonal remains a diagnostic assumption and
is not promoted by this gate.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import decorated_diamond_decoherence_kernel as diamond  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402
import support_missing_bulk_diamond_action_reconciliation_gate as action  # noqa: E402


MOD = 3
TOL = 1.0e-9
OMEGA = np.exp(2j * np.pi / MOD)
JSON_PATH = HERE / "support_joint_interface_holonomy_overlap_classification_gate.json"
REPORT_PATH = HERE / "support_joint_interface_holonomy_overlap_classification_gate_result.md"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def dot_mod(first, second):
    return sum(a * b for a, b in zip(first, second)) % MOD


def character(dual, state):
    return OMEGA ** dot_mod(dual, state)


def rank(matrix, tolerance=1.0e-9):
    return int(np.linalg.matrix_rank(np.asarray(matrix, dtype=float), tol=tolerance))


def independent_rows(matrix, rhs, tolerance=1.0e-10):
    kept_rows = []
    kept_rhs = []
    current_rank = 0
    for row, value in zip(np.asarray(matrix, dtype=float), np.asarray(rhs, dtype=float)):
        trial = np.asarray(kept_rows + [row.tolist()])
        trial_rank = rank(trial, tolerance)
        if trial_rank > current_rank:
            kept_rows.append(row.tolist())
            kept_rhs.append(float(value))
            current_rank = trial_rank
    return np.asarray(kept_rows), np.asarray(kept_rhs)


def reflection_orbits(duals):
    index = {value: item for item, value in enumerate(duals)}
    unseen = set(range(len(duals)))
    orbits = []
    while unseen:
        seed = min(unseen)
        kg0, kg1, kh0, kh1 = duals[seed]
        reflected = ((-kg0) % MOD, (-kg1) % MOD, kh0, kh1)
        orbit = tuple(sorted((seed, index[reflected])))
        orbits.append(tuple(sorted(set(orbit))))
        unseen -= set(orbit)
    return tuple(orbits)


def solve_polytope(orbits, coefficient_a, coefficient_b, duals, mode="all"):
    selected = []
    for orbit in orbits:
        members = [duals[index] for index in orbit]
        if mode == "g_only" and not all(member[2:] == (0, 0) for member in members):
            continue
        if mode == "h_only" and not all(member[:2] == (0, 0) for member in members):
            continue
        if mode == "joint_only" and not all(
            member[:2] != (0, 0) and member[2:] != (0, 0) for member in members
        ):
            continue
        selected.append(orbit)

    averaged_a = np.asarray([
        np.mean([coefficient_a[index] for index in orbit]) for orbit in selected
    ])
    averaged_b = np.asarray([
        np.mean([coefficient_b[index] for index in orbit]) for orbit in selected
    ])
    equality = np.vstack((
        np.ones(len(selected)),
        averaged_a.real,
        averaged_a.imag,
        averaged_b.real,
        averaged_b.imag,
    ))
    rhs = np.asarray((1.0, 0.0, 0.0, 0.0, 0.0))
    equality, rhs = independent_rows(equality, rhs)
    if not selected:
        return {"feasible": False, "mode": mode, "orbit_count": 0}

    solution = linprog(
        np.zeros(len(selected)), A_eq=equality, b_eq=rhs,
        bounds=(0.0, None), method="highs",
    )
    if not solution.success:
        return {
            "feasible": False,
            "mode": mode,
            "orbit_count": len(selected),
            "equality_rank": rank(equality),
            "solver_message": solution.message,
        }

    orbit_weights = np.asarray(solution.x)
    full_weights = np.zeros(len(duals))
    for value, orbit in zip(orbit_weights, selected):
        for index in orbit:
            full_weights[index] = value / len(orbit)

    # Determine the actual feasible face: an orbit is allowed if its maximum
    # over the polytope is nonzero.  This turns solver existence into a finite
    # dimension classification rather than one arbitrary representative.
    allowed = []
    maxima = []
    for variable in range(len(selected)):
        objective = np.zeros(len(selected))
        objective[variable] = -1.0
        maximum = linprog(
            objective, A_eq=equality, b_eq=rhs,
            bounds=(0.0, None), method="highs",
        )
        value = -float(maximum.fun) if maximum.success else 0.0
        maxima.append(value)
        if value > TOL:
            allowed.append(variable)
    face_rank = rank(equality[:, allowed]) if allowed else 0
    dimension = len(allowed) - face_rank

    residual = equality @ orbit_weights - rhs
    return {
        "feasible": True,
        "mode": mode,
        "orbit_count": len(selected),
        "equality_rank": rank(equality),
        "allowed_orbit_count": len(allowed),
        "affine_dimension": dimension,
        "maximum_equality_residual": float(np.max(np.abs(residual))),
        "orbit_weights": orbit_weights,
        "full_character_weights": full_weights,
        "support_character_count": int(np.count_nonzero(full_weights > TOL)),
        "maximum_orbit_weights": maxima,
    }


def evaluate_overlap(weights, duals, states):
    return np.asarray([
        sum(weight * character(dual, state)
            for weight, dual in zip(weights, duals) if weight > TOL)
        for state in states
    ])


def main():
    retained = diamond.load("joint_overlap_retained", "retained_information_rg.py")
    public_labels = tuple(retained.closure.LABELS)
    public_index = {label: index for index, label in enumerate(public_labels)}
    old_orbits, _actions = diamond.dual_character_orbits(retained, public_labels)
    old_functions = [diamond.orbit_function(orbit, public_labels)
                     for orbit in old_orbits]
    old_six_index = [len(orbit) for orbit in old_orbits].index(6)
    old_overlap = np.real_if_close(old_functions[old_six_index]).astype(float)

    states = tuple(itertools.product(range(MOD), repeat=4))
    state_index = {state: index for index, state in enumerate(states)}
    duals = states
    reflection_classes = reflection_orbits(duals)

    scalar_group = growth.cyclic_group(MOD)
    scalar_edges = tuple(itertools.product(range(MOD), repeat=4))
    scalar_weights = np.asarray([
        abs(action.history_amplitudes(scalar_group, edges)[0]) ** 2
        for edges in scalar_edges
    ])

    # U_r(x)=A(x)+r B(x), r=exp(-t).  The selected heat coordinate is h_y.
    coefficient_state_a = np.zeros(len(states))
    coefficient_state_b = np.zeros(len(states))
    for x_index, x_edges in enumerate(scalar_edges):
        gx = sum(x_edges) % MOD
        hx = action.diamond_flux(x_edges)
        for y_index, y_edges in enumerate(scalar_edges):
            gy = sum(y_edges) % MOD
            hy = action.diamond_flux(y_edges)
            weight = scalar_weights[x_index] * scalar_weights[y_index]
            state = (gx, gy, hx, hy)
            coefficient_state_a[state_index[state]] += weight / 3.0
            coefficient_state_b[state_index[state]] += weight * (
                2.0 / 3.0 if hy == 0 else -1.0 / 3.0
            )

    transform_a = np.asarray([
        sum(coefficient_state_a[index] * character(dual, state)
            for index, state in enumerate(states))
        for dual in duals
    ])
    transform_b = np.asarray([
        sum(coefficient_state_b[index] * character(dual, state)
            for index, state in enumerate(states))
        for dual in duals
    ])
    scale = float(np.sum(coefficient_state_a))
    transform_a = transform_a / scale
    transform_b = transform_b / scale
    uniform_heat_halfspace = {
        "minimum_character_expectation_real_part": float(np.min(transform_a.real)),
        "maximum_character_expectation_real_part": float(np.max(transform_a.real)),
        "maximum_character_expectation_imaginary_part": float(
            np.max(np.abs(transform_a.imag))
        ),
        "all_character_expectations_strictly_positive_real": bool(
            np.min(transform_a.real) > TOL
            and np.max(np.abs(transform_a.imag)) < TOL
        ),
        "consequence": (
            "At r=0 (uniform heat), every normalized positive-definite overlap "
            "has expectation sum_k w_k Ahat_k>0.  No Bochner mixture can "
            "normalize the scalar decoherence functional, even without "
            "reflection or any subdivision condition."
        ),
    }

    classifications = {
        mode: solve_polytope(
            reflection_classes, transform_a, transform_b, duals, mode
        )
        for mode in ("all", "g_only", "h_only", "joint_only")
    }

    candidate_metrics = None
    if classifications["all"]["feasible"]:
        weights = np.asarray(classifications["all"]["full_character_weights"])
        overlap = evaluate_overlap(weights, duals, states)
        dense_normalization_residual = 0.0
        for r in np.linspace(0.0, 1.0, 101):
            numerator = np.dot(
                coefficient_state_a + r * coefficient_state_b, overlap
            )
            denominator = np.sum(coefficient_state_a + r * coefficient_state_b)
            dense_normalization_residual = max(
                dense_normalization_residual, abs(numerator / denominator)
            )

        reflection_residual = 0.0
        for state, value in zip(states, overlap):
            g0, g1, h0, h1 = state
            reflected = (g0, g1, (-h0) % MOD, (-h1) % MOD)
            reflection_residual = max(
                reflection_residual,
                abs(overlap[state_index[reflected]] - np.conjugate(value)),
            )

        g_variation = 0.0
        h_variation = 0.0
        for first, second in itertools.combinations(range(len(states)), 2):
            if states[first][:2] == states[second][:2]:
                g_variation = max(g_variation, abs(overlap[first] - overlap[second]))
            if states[first][2:] == states[second][2:]:
                h_variation = max(h_variation, abs(overlap[first] - overlap[second]))

        candidate_metrics = {
            "minimum_two_history_block_factor": float(
                np.min(1.0 - np.abs(overlap))
            ),
            "maximum_overlap_modulus": float(np.max(np.abs(overlap))),
            "maximum_overlap_real_redistribution": float(
                np.max(np.abs(np.real(overlap)))
            ),
            "dense_all_heat_times_normalization_residual": float(
                dense_normalization_residual
            ),
            "reflection_residual": reflection_residual,
            "variation_with_h_at_fixed_g": g_variation,
            "variation_with_g_at_fixed_h": h_variation,
            "is_g_only": g_variation <= TOL,
            "is_h_only": h_variation <= TOL,
            "overlap": overlap,
        }

    # An extremal character needs no latent mixture label under subdivision.
    extremal_characters = []
    for index, dual in enumerate(duals):
        reflection_fixed = dual[:2] == (0, 0)
        if (abs(transform_a[index]) <= TOL
                and abs(transform_b[index]) <= TOL
                and reflection_fixed):
            extremal_characters.append(dual)

    # Rigidity of retaining the old O6 kernel after Haar-forgetting h.  The old
    # overlap already uses total Bochner mass one on six (kg,kh=0) characters.
    # Nonnegativity leaves no mass for kh!=0, so the extension is forced to be
    # h-independent.  We audit the explicit weights and their hard-diagonal
    # normalization defect.
    old_weights = np.zeros(len(duals))
    old_six_orbit = old_orbits[old_six_index]
    for public_dual_index in old_six_orbit:
        kg = public_labels[public_dual_index]
        old_weights[duals.index((kg[0], kg[1], 0, 0))] = 1.0 / len(old_six_orbit)
    old_extended_overlap = evaluate_overlap(old_weights, duals, states)
    old_extension_h_variation = 0.0
    for g in public_labels:
        values = [
            old_extended_overlap[state_index[(g[0], g[1], h[0], h[1])]]
            for h in public_labels
        ]
        old_extension_h_variation = max(
            old_extension_h_variation,
            float(np.max(np.abs(np.asarray(values) - values[0]))),
        )
    old_all_t_defects = []
    for r in np.linspace(0.0, 1.0, 101):
        numerator = np.dot(
            coefficient_state_a + r * coefficient_state_b,
            old_extended_overlap,
        )
        denominator = np.sum(coefficient_state_a + r * coefficient_state_b)
        old_all_t_defects.append(abs(numerator / denominator))

    rigidity = {
        "old_O6_fourier_support_size": len(old_six_orbit),
        "old_O6_prescribed_weight_per_character": 1.0 / len(old_six_orbit),
        "prescribed_fourier_mass": float(np.sum(old_weights)),
        "remaining_nonnegative_mass_for_h_dependence": 1.0 - float(np.sum(old_weights)),
        "forced_extension_h_variation": old_extension_h_variation,
        "minimum_hard_diagonal_normalization_defect": float(min(old_all_t_defects)),
        "maximum_hard_diagonal_normalization_defect": float(max(old_all_t_defects)),
        "joint_PD_extension_preserving_old_Haar_marginal_exists": False,
        "proof": (
            "Haar averaging over h keeps exactly the kh=0 Fourier weights. "
            "Matching normalized z_O6 fixes six such weights to 1/6, exhausting "
            "the unit Bochner mass; positivity forces every kh!=0 weight to zero."
        ),
    }

    all_solution = classifications["all"]
    decision = {
        "reflection_covariant_joint_PD_solution_exists_for_all_heat_times": bool(
            all_solution["feasible"]
        ),
        "solution_is_unique": bool(
            all_solution.get("affine_dimension", -1) == 0
        ),
        "g_only_solution_exists": bool(classifications["g_only"]["feasible"]),
        "h_only_solution_exists": bool(classifications["h_only"]["feasible"]),
        "joint_only_solution_exists": bool(classifications["joint_only"]["feasible"]),
        "memoryless_extremal_subdivision_solution_exists": bool(extremal_characters),
        "old_O6_preserving_joint_PD_extension_exists": False,
        "unconstrained_joint_PD_solution_exists_at_uniform_heat": not bool(
            uniform_heat_halfspace[
                "all_character_expectations_strictly_positive_real"
            ]
        ),
        "programme_adoption": False,
    }

    result = {
        "experiment": "joint interface-holonomy positive-overlap classification",
        "scope": {
            "group": "K=(Z3^2 public g) x (Z3^2 holonomy h)",
            "diagonal": (
                "conditional diagnostic: direct-product extension of scalar "
                "factorized complete-history weights times the h_y heat kernel"
            ),
            "heat_parameter": "r=exp(-t), all r in [0,1] analytically",
            "reflection": "z(g,-h)=conj(z(g,h))",
            "positive_overlap": "finite Bochner weights w_k>=0, sum w_k=1",
            "programme_adoption": False,
        },
        "finite_counts": {
            "joint_states": len(states),
            "joint_characters": len(duals),
            "reflection_character_orbits": len(reflection_classes),
            "scalar_edge_configurations": len(scalar_edges),
            "vector_edge_configurations": len(scalar_edges) ** 2,
        },
        "all_t_reduction": {
            "formula": (
                "U_r=A+rB; E_r[z]=0 for every r iff "
                "sum_k w_k Ahat_k=sum_k w_k Bhat_k=0"
            ),
            "A_transform": transform_a,
            "B_transform": transform_b,
            "uniform_heat_halfspace_certificate": uniform_heat_halfspace,
        },
        "classifications": classifications,
        "representative_candidate": candidate_metrics,
        "subdivision_audit": {
            "extremal_reflection_covariant_characters_normalized_for_all_t": (
                extremal_characters
            ),
            "memoryless_extremal_solution_exists": bool(extremal_characters),
            "mixture_interpretation": (
                "a non-extremal Bochner solution composes character phases only "
                "if the sampled dual character is retained across subdivisions; "
                "otherwise the mixture label is silently resampled"
            ),
        },
        "old_kernel_extension_rigidity": rigidity,
        "decision": decision,
        "premortem": {
            "analytic_first": "CLEAN: all heat times reduce to two linear equations",
            "observable": "CLEAN: g and supported h are the two certified independent ledgers",
            "smuggled_assumption": (
                "FLAG: the direct-product Z3^2 diagonal is a diagnostic extension, "
                "so every existence result is conditional and unadopted"
            ),
            "physical_vs_algorithmic": "CLEAN: finite Fourier/LP certificate, no sampling",
            "effect_size": "CLEAN: exact normalization and order-one overlap are reported",
            "simplest_alternative": (
                "CLEAN: h-only and g-only repairs are separately tested, and a "
                "shared latent character is not renamed local dynamics"
            ),
            "falsifier": (
                "CLEAN: infeasible Bochner cone, loss of reflection/positivity, "
                "or failure of the two all-t equations rejects a candidate"
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2), encoding="utf-8")

    rows = []
    for mode in ("all", "g_only", "h_only", "joint_only"):
        item = classifications[mode]
        rows.append(
            "| {mode} | {feasible} | {dimension} | {support} |".format(
                mode=mode,
                feasible="YES" if item["feasible"] else "NO",
                dimension=item.get("affine_dimension", "--"),
                support=item.get("support_character_count", "--"),
            )
        )
    classification_table = "\n".join(rows)
    candidate_text = "not available"
    if candidate_metrics is not None:
        candidate_text = (
            f"all-time normalization residual "
            f"`{candidate_metrics['dense_all_heat_times_normalization_residual']:.3e}`, "
            f"reflection residual `{candidate_metrics['reflection_residual']:.3e}`, "
            f"maximum `|z|={candidate_metrics['maximum_overlap_modulus']:.6f}`"
        )

    report = f"""# Joint interface-holonomy overlap classification

## Verdict

The all-heat-time Bochner problem is
**{'feasible' if decision['reflection_covariant_joint_PD_solution_exists_for_all_heat_times'] else 'infeasible'}**.  In fact the obstruction already occurs at uniform heat,
before reflection or subdivision is imposed: all 81 joint-character
expectations lie in the positive real interval
`[{uniform_heat_halfspace['minimum_character_expectation_real_part']:.6f},
{uniform_heat_halfspace['maximum_character_expectation_real_part']:.6f}]`.
No convex Bochner mixture can have expectation zero.

The decisive result is a rigidity theorem: **no normalized positive-definite
joint overlap can both depend nontrivially on holonomy and reduce to the old
`O6` public-interface kernel when holonomy is Haar-forgotten.**  The old kernel
already places total Fourier mass one on its six public characters.  Positivity
leaves exactly zero mass for a new holonomy-dependent character.

## Exact all-time reduction

The diagnostic complete-history diagonal is

```text
U_r(g,h) = A(g,h) + r B(g,h),       r=exp(-t).
```

For a Bochner overlap `z=sum_k w_k chi_k`, normalization for every face area is
equivalent to only

```text
sum_k w_k Ahat_k = 0,
sum_k w_k Bhat_k = 0,
w_k >= 0,  sum_k w_k = 1.
```

Thus no sampled-area fit is involved.  Reflection reduces the 81 dual
characters to `{len(reflection_classes)}` weight orbits.

The first equation alone is impossible: at `r=0`, every `Ahat_k` is strictly
positive (maximum imaginary part
`{uniform_heat_halfspace['maximum_character_expectation_imaginary_part']:.3e}`).
This is a Fourier half-space certificate, so the negative result is not an LP
or reflection artifact.

| Fourier support allowed | Feasible? | affine dimension | representative support |
|---|---:|---:|---:|
{classification_table}

`g_only` tests the failed public-ledger repair; `h_only` tests whether a boring
holonomy-only answer suffices; `joint_only` forbids both coordinate axes.

## Subdivision

There are `{len(extremal_characters)}` reflection-covariant single characters
that satisfy both all-time normalization equations.  A single character would
compose locally because its phase is multiplicative.  A non-extremal Bochner
mixture instead requires its dual-character label to be retained across every
subdivision.  Treating independent faces as resampling that label would be a
different dynamics.  The gate therefore does not disguise a global latent
record as a local face law.

## Old-kernel rigidity

Haar averaging in `h` deletes every Fourier coefficient with `k_h != 0`.
Reproducing `z_O6(g)` fixes six `k_h=0` weights to `1/6` each:

```text
fixed mass = 6(1/6) = 1,
remaining positive mass for h-dependence = 0.
```

The forced extension is exactly `z(g,h)=z_O6(g)` and retains the hard-diagonal
normalization defect `{rigidity['minimum_hard_diagonal_normalization_defect']:.6f}`--
`{rigidity['maximum_hard_diagonal_normalization_defect']:.6f}`.  Consequently a
joint positive-definite overlap cannot simultaneously repair the new diagonal
and preserve the old quantum kernel.

## Meaning

This closes the scalar positive-definite coupling route on the hard-control
diagonal.  The honest remaining possibilities are:

1. keep the old `O6` sector and the curvature law factorized;
2. derive a different complete-history diagonal whose Fourier transform
   actually reaches zero, rather than product-extending the current scalar
   event weights;
3. relax the archive-Gram/positive-definite condition, which would be genuinely
   new physics and loses the existing Bochner interpretation;
4. move from one scalar overlap to a complementary CP instrument, where
   normalization is supplied by outcome completeness rather than cancellation
   in a single global functional.

Only the first is presently certified as a compatible construction, and it is
not backreaction.  The fourth is the next principled dynamical possibility, but it must preserve
the unread curvature-weighted diagonal and pass subdivision as an instrument.

## Premortem status

The direct-product `Z3 x Z3` diagonal remains flagged as a diagnostic modelling
extension.  Nothing in this gate is promoted into the programme.  The analytic
rigidity result itself does not depend on that extension; it follows from
positive-definite Fourier mass and exact recovery of the old normalized `O6`
kernel.

Reproduce with:

```text
python working/support_joint_interface_holonomy_overlap_classification_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== joint interface-holonomy overlap classification ===")
    print(json.dumps(decision, indent=2))
    if all_solution["feasible"] and candidate_metrics is not None:
        if candidate_metrics["dense_all_heat_times_normalization_residual"] > TOL:
            raise AssertionError("all-time normalization certificate failed")
        if candidate_metrics["reflection_residual"] > TOL:
            raise AssertionError("reflection certificate failed")
        if candidate_metrics["minimum_two_history_block_factor"] < -TOL:
            raise AssertionError("positive-definite overlap lost block positivity")
    if abs(rigidity["remaining_nonnegative_mass_for_h_dependence"]) > TOL:
        raise AssertionError("old-kernel Fourier mass audit failed")
    if not uniform_heat_halfspace[
        "all_character_expectations_strictly_positive_real"
    ]:
        raise AssertionError("uniform-heat half-space certificate failed")
    print("JOINT INTERFACE-HOLONOMY CLASSIFICATION COMPLETE")


if __name__ == "__main__":
    main()
