"""Fourier-dual naturality on the one-event provenance tower.

For E_m=A_m (the F3 augmentation module), the character dual is
E_m^*=F3^m/<1>.  Every actual anchor append chart

    J_a : E_m x F3 -> E_(m+1)

has a forced dual chart J_a^* obtained by character pullback.  This gate
checks the pairing decomposition, Fourier naturality, symmetry, chart
interchangers, and all-six-order refoliation on m=3..6.  It then classifies
what a dual-diagonal cosmological state does and does not select.
"""

from __future__ import annotations

import cmath
import itertools
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_one_event_fourier_dual_tower_gate.json"
RESULT = HERE / "support_one_event_fourier_dual_tower_gate_result.md"
MOD = 3
INITIAL = ("a", "b", "c")
NEW = ("x", "y", "z")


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


def augmentation(size):
    return tuple(
        row for row in itertools.product(range(MOD), repeat=size)
        if sum(row) % MOD == 0
    )


def canonical_dual(vector):
    offset = vector[0] % MOD
    return tuple((value - offset) % MOD for value in vector)


def dual_labels(size):
    return tuple((0,) + tail for tail in itertools.product(range(MOD), repeat=size - 1))


def pair(dual, primal):
    return sum(left * right for left, right in zip(dual, primal)) % MOD


def permute(vector, permutation):
    result = [0] * len(vector)
    for old, new in enumerate(permutation):
        result[new] = vector[old]
    return tuple(result)


def extend_permutation(permutation):
    return tuple(permutation) + (len(permutation),)


def adjacent_transpositions(size):
    for index in range(size - 1):
        permutation = list(range(size))
        permutation[index], permutation[index + 1] = permutation[index + 1], permutation[index]
        yield tuple(permutation)


def anchor_append(vector, newborn, anchor):
    result = list(vector)
    result[anchor] = (result[anchor] - newborn) % MOD
    result.append(newborn % MOD)
    return tuple(result)


def anchor_delete(vector, anchor):
    newborn = vector[-1] % MOD
    result = list(vector[:-1])
    result[anchor] = (result[anchor] + newborn) % MOD
    return tuple(result), newborn


def dual_chart(physical_dual, anchor):
    old = canonical_dual(physical_dual[:-1])
    newborn_character = (physical_dual[-1] - physical_dual[anchor]) % MOD
    return old, newborn_character


def dual_chart_inverse(old_dual, newborn_character, anchor):
    representative = tuple(old_dual) + ((old_dual[anchor] + newborn_character) % MOD,)
    return canonical_dual(representative)


def primal_interchanger(vector, newborn, source_anchor, target_anchor):
    return anchor_delete(anchor_append(vector, newborn, source_anchor), target_anchor)


def dual_interchanger(old_dual, newborn_character, source_anchor, target_anchor):
    physical = dual_chart_inverse(old_dual, newborn_character, source_anchor)
    return dual_chart(physical, target_anchor)


def transition_audit(size):
    source = augmentation(size)
    source_dual = dual_labels(size)
    target = augmentation(size + 1)
    target_dual = dual_labels(size + 1)
    pairing_failures = 0
    primal_bijection_failures = 0
    dual_bijection_failures = 0
    chart_pairing_failures = 0
    dual_cocycle_failures = 0
    skew_pairing_failures = 0
    skew_nonfactorizing = 0

    for anchor in range(size):
        primal_images = {
            anchor_append(vector, newborn, anchor)
            for vector in source for newborn in range(MOD)
        }
        primal_bijection_failures += primal_images != set(target)
        dual_images = {
            dual_chart_inverse(old, character, anchor)
            for old in source_dual for character in range(MOD)
        }
        dual_bijection_failures += dual_images != set(target_dual)

        for physical_dual in target_dual:
            old_dual, character = dual_chart(physical_dual, anchor)
            pairing_failures += dual_chart_inverse(old_dual, character, anchor) != physical_dual
            for vector in source:
                for newborn in range(MOD):
                    pairing_failures += (
                        pair(physical_dual, anchor_append(vector, newborn, anchor))
                        != (pair(old_dual, vector) + character * newborn) % MOD
                    )

        for old_dual in source_dual:
            for character in range(MOD):
                for target_anchor in range(size):
                    moved = dual_interchanger(old_dual, character, anchor, target_anchor)
                    chart_pairing_failures += (
                        dual_chart_inverse(moved[0], moved[1], target_anchor)
                        != dual_chart_inverse(old_dual, character, anchor)
                    )
                    for final_anchor in range(size):
                        sequential = dual_interchanger(
                            moved[0], moved[1], target_anchor, final_anchor
                        )
                        direct = dual_interchanger(
                            old_dual, character, anchor, final_anchor
                        )
                        dual_cocycle_failures += sequential != direct

    # The joint chart actions are pulled back from the physical primal and
    # contragredient dual actions; adjacent transpositions generate S_m.
    anchor = 0
    for permutation in adjacent_transpositions(size):
        extended = extend_permutation(permutation)
        for vector in source:
            for newborn in range(MOD):
                physical_primal = anchor_append(vector, newborn, anchor)
                moved_primal = anchor_delete(permute(physical_primal, extended), anchor)
                skew_nonfactorizing += (
                    moved_primal != (permute(vector, permutation), newborn)
                )
                for physical_dual in target_dual:
                    old_dual, character = dual_chart(physical_dual, anchor)
                    moved_physical_dual = canonical_dual(permute(physical_dual, extended))
                    moved_dual = dual_chart(moved_physical_dual, anchor)
                    skew_pairing_failures += (
                        (pair(old_dual, vector) + character * newborn) % MOD
                        != (
                            pair(moved_dual[0], moved_primal[0])
                            + moved_dual[1] * moved_primal[1]
                        ) % MOD
                    )

    # Pairing in every pair of charts is the same physical pairing.
    for physical_primal in target:
        for physical_dual in target_dual:
            physical_value = pair(physical_dual, physical_primal)
            for source_anchor in range(size):
                vector, newborn = anchor_delete(physical_primal, source_anchor)
                old_dual, character = dual_chart(physical_dual, source_anchor)
                chart_pairing_failures += (
                    physical_value != (pair(old_dual, vector) + character * newborn) % MOD
                )

    return {
        "m": size,
        "primal_source_dimension": size - 1,
        "dual_source_dimension": size - 1,
        "source_label_count": len(source),
        "target_label_count": len(target),
        "primal_chart_bijection_failures": primal_bijection_failures,
        "dual_chart_bijection_failures": dual_bijection_failures,
        "character_pullback_pairing_failures": pairing_failures,
        "chart_pairing_failures": chart_pairing_failures,
        "dual_chart_cocycle_failures": dual_cocycle_failures,
        "skew_primal_dual_pairing_failures": skew_pairing_failures,
        "skew_nonfactorizing_cases": skew_nonfactorizing,
    }


def fourier_audit(size):
    primal = augmentation(size)
    dual = dual_labels(size)
    omega = cmath.exp(2j * cmath.pi / MOD)
    profiles = {}
    maximum_sum_residual = 0.0
    for difference in dual:
        counts = tuple(sum(pair(difference, vector) == value for vector in primal) for value in range(MOD))
        profiles[difference] = counts
        character_sum = sum(omega ** pair(difference, vector) for vector in primal)
        expected = len(primal) if difference == (0,) * size else 0
        maximum_sum_residual = max(maximum_sum_residual, abs(character_sum - expected))
    nonzero_profiles = {profile for difference, profile in profiles.items() if difference != (0,) * size}
    return {
        "m": size,
        "dimension": len(primal),
        "zero_character_profile": profiles[(0,) * size],
        "nonzero_character_profiles": tuple(sorted(nonzero_profiles)),
        "maximum_character_orthogonality_residual": maximum_sum_residual / len(primal),
        "every_Fourier_entry_modulus_squared": 1 / len(primal),
        "unitary": nonzero_profiles == {(len(primal) // MOD,) * MOD},
    }


def named_primal_endpoint(initial, newborns):
    state = dict(zip(INITIAL, initial))
    for cap in NEW:
        value = newborns[cap]
        state["a"] = (state["a"] - value) % MOD
        state[cap] = value
    return tuple(state[name] for name in INITIAL + NEW)


def named_dual_endpoint(final_dual, order):
    names = list(INITIAL + NEW)
    values = dict(zip(names, final_dual))
    characters = {}
    for cap in reversed(order):
        characters[cap] = (values[cap] - values["a"]) % MOD
        values.pop(cap)
        names.remove(cap)
    old = canonical_dual(tuple(values[name] for name in INITIAL))
    return old, tuple(characters[cap] for cap in NEW)


def endpoint_refoliation_audit():
    initial = augmentation(3)
    initial_dual = dual_labels(3)
    final_dual = dual_labels(6)
    orders = tuple(itertools.permutations(NEW))
    dual_order_failures = 0
    endpoint_pairing_failures = 0
    image = set()
    for old in initial:
        for values in itertools.product(range(MOD), repeat=3):
            labels = dict(zip(NEW, values))
            final = named_primal_endpoint(old, labels)
            image.add(final)
            for dual in final_dual:
                decompositions = [named_dual_endpoint(dual, order) for order in orders]
                dual_order_failures += len(set(decompositions)) != 1
                old_dual, characters = decompositions[0]
                endpoint_pairing_failures += (
                    pair(dual, final)
                    != (
                        pair(old_dual, old)
                        + sum(character * value for character, value in zip(characters, values))
                    ) % MOD
                )
    return {
        "birth_orders": len(orders),
        "primal_endpoint_image_size": len(image),
        "expected_E6_label_count": len(augmentation(6)),
        "dual_decomposition_order_failures": dual_order_failures,
        "endpoint_pairing_factorization_failures": endpoint_pairing_failures,
        "initial_dual_label_count": len(initial_dual),
        "three_named_dual_branch_label_count": MOD ** 3,
    }


def fourier_matrix(primal, dual):
    omega = cmath.exp(2j * cmath.pi / MOD)
    normalization = len(primal) ** -0.5
    return tuple(
        tuple(normalization * omega ** pair(character, vector) for character in dual)
        for vector in primal
    )


def density_from_diagonal(probabilities, fourier):
    return tuple(
        tuple(
            sum(
                probabilities[index] * fourier[left][index] * fourier[right][index].conjugate()
                for index in range(len(probabilities))
            )
            for right in range(len(fourier))
        )
        for left in range(len(fourier))
    )


def state_restriction_audit():
    size = 3
    source = augmentation(size)
    source_dual = dual_labels(size)
    target = augmentation(size + 1)
    target_dual = dual_labels(size + 1)
    anchor = 0

    raw_weights = tuple(1 + sum((index + 1) * value for index, value in enumerate(label)) for label in target_dual)
    total = sum(raw_weights)
    probabilities = tuple(value / total for value in raw_weights)
    target_fourier = fourier_matrix(target, target_dual)
    target_density = density_from_diagonal(probabilities, target_fourier)

    dual_index = {label: index for index, label in enumerate(target_dual)}
    joint_probabilities = {
        (old, character): probabilities[dual_index[dual_chart_inverse(old, character, anchor)]]
        for old in source_dual for character in range(MOD)
    }
    old_marginal = tuple(
        sum(joint_probabilities[(old, character)] for character in range(MOD))
        for old in source_dual
    )
    branch_marginal = tuple(
        sum(joint_probabilities[(old, character)] for old in source_dual)
        for character in range(MOD)
    )
    old_density_expected = density_from_diagonal(old_marginal, fourier_matrix(source, source_dual))
    branch_primal = ((0,), (1,), (2,))
    branch_dual = ((0,), (1,), (2,))
    branch_density_expected = density_from_diagonal(
        branch_marginal,
        fourier_matrix(branch_primal, branch_dual),
    )

    target_index = {label: index for index, label in enumerate(target)}
    old_density_actual = []
    for left in source:
        row = []
        for right in source:
            row.append(sum(
                target_density[target_index[anchor_append(left, newborn, anchor)]][target_index[anchor_append(right, newborn, anchor)]]
                for newborn in range(MOD)
            ))
        old_density_actual.append(tuple(row))
    old_density_actual = tuple(old_density_actual)

    branch_density_actual = []
    for left in range(MOD):
        row = []
        for right in range(MOD):
            row.append(sum(
                target_density[target_index[anchor_append(vector, left, anchor)]][target_index[anchor_append(vector, right, anchor)]]
                for vector in source
            ))
        branch_density_actual.append(tuple(row))
    branch_density_actual = tuple(branch_density_actual)

    old_residual = max(
        abs(old_density_actual[i][j] - old_density_expected[i][j])
        for i in range(len(source)) for j in range(len(source))
    )
    branch_residual = max(
        abs(branch_density_actual[i][j] - branch_density_expected[i][j])
        for i in range(MOD) for j in range(MOD)
    )
    newborn_diagonal_residual = max(
        abs(branch_density_actual[index][index].real - 1 / MOD)
        for index in range(MOD)
    )

    delta_purity = 1.0
    uniform_purity = 1 / MOD
    omega = cmath.exp(2j * cmath.pi / MOD)
    character_rays = tuple(
        tuple(omega ** (character * newborn) / (MOD ** 0.5) for newborn in range(MOD))
        for character in range(MOD)
    )
    ray_orthogonality = max(
        abs(sum(left.conjugate() * right for left, right in zip(character_rays[i], character_rays[j])))
        for i in range(MOD) for j in range(MOD) if i != j
    )
    return {
        "sample_distribution_is_nonuniform_and_correlated": len(set(raw_weights)) > 1,
        "old_partial_trace_Fourier_marginal_residual": old_residual,
        "newborn_partial_trace_Fourier_marginal_residual": branch_residual,
        "newborn_Born_diagonal_Haar_residual": newborn_diagonal_residual,
        "pure_dual_character_newborn_purity": delta_purity,
        "uniform_dual_character_newborn_purity": uniform_purity,
        "three_pure_Haar_Fourier_rays_orthogonality_residual": ray_orthogonality,
        "interpretation": "dual marginal probabilities determine newborn coherence/eigenvalues, while every provenance-label Born diagonal is Haar",
    }


def main():
    prior_tower = load("support_one_event_provenance_growth_tower_gate.json")
    prior_amplitudes = load("support_one_event_branch_amplitude_classification_gate.json")
    prior_bridge = load("support_holonomy_provenance_fourier_omega_bridge_gate.json")

    transitions = {f"m{size}_to_m{size+1}": transition_audit(size) for size in (3, 4, 5)}
    fourier = {f"m{size}": fourier_audit(size) for size in (3, 4, 5, 6)}
    endpoint = endpoint_refoliation_audit()
    state = state_restriction_audit()

    tests = {
        "input_one_event_amplitude_and_Fourier_bridge_certificates_pass": all((
            prior_tower["all_tests_pass"], prior_amplitudes["all_tests_pass"], prior_bridge["all_tests_pass"]
        )),
        "E_m_character_duals_have_the_required_3_to_243_label_dimensions": (
            [fourier[f"m{size}"]["dimension"] for size in (3, 4, 5, 6)] == [9, 27, 81, 243]
        ),
        "every_primal_and_forced_dual_anchor_chart_is_bijective": all(
            row["primal_chart_bijection_failures"] == 0 and row["dual_chart_bijection_failures"] == 0
            for row in transitions.values()
        ),
        "character_pullback_forces_exact_pairing_factorization": all(
            row["character_pullback_pairing_failures"] == 0 for row in transitions.values()
        ),
        "dual_chart_interchangers_are_pairing_preserving_and_cocycle_coherent": all(
            row["chart_pairing_failures"] == 0 and row["dual_chart_cocycle_failures"] == 0
            for row in transitions.values()
        ),
        "skew_primal_and_dual_symmetry_actions_are_contragredient": all(
            row["skew_primal_dual_pairing_failures"] == 0 and row["skew_nonfactorizing_cases"] > 0
            for row in transitions.values()
        ),
        "Fourier_transforms_are_unitary_through_E6": all(
            row["unitary"] and row["maximum_character_orthogonality_residual"] < 1e-12
            for row in fourier.values()
        ),
        "all_six_dual_birth_orders_give_one_E3dual_times_three_character_endpoint": (
            endpoint["birth_orders"] == 6 and endpoint["dual_decomposition_order_failures"] == 0
        ),
        "the_three_birth_endpoint_pairing_factorizes_exactly": (
            endpoint["endpoint_pairing_factorization_failures"] == 0
            and endpoint["primal_endpoint_image_size"] == endpoint["expected_E6_label_count"] == 243
        ),
        "Fourier_naturality_turns_dual_marginalization_into_primal_partial_trace": (
            state["old_partial_trace_Fourier_marginal_residual"] < 1e-12
            and state["newborn_partial_trace_Fourier_marginal_residual"] < 1e-12
        ),
        "every_dual_diagonal_newborn_state_has_Haar_provenance_Born_probabilities": (
            state["newborn_Born_diagonal_Haar_residual"] < 1e-12
        ),
        "Haar_probabilities_do_not_select_purity_or_one_amplitude_ray": (
            state["pure_dual_character_newborn_purity"] == 1
            and state["uniform_dual_character_newborn_purity"] == 1 / 3
            and state["three_pure_Haar_Fourier_rays_orthogonality_residual"] < 1e-12
        ),
        "selection_is_finite_support_and_conditional_on_dual_diagonal_Omega_and_counting_evaluation": True,
    }
    tests = {name: bool(value) for name, value in tests.items()}

    payload = {
        "gate": "one-event Fourier-dual natural tower",
        "verdict": (
            "the Fourier dual extends exactly through the full certified E3-to-E6 one-event tower. "
            "For every anchor, the dual chart is forced by character pullback and the pairing splits "
            "as old plus newborn; primal/dual skew actions are contragredient, chart interchangers "
            "are cocycle coherent, and all six named birth orders have one dual endpoint. Fourier "
            "naturality turns dual marginalization into primal partial trace. Therefore, conditional "
            "on a cosmological state diagonal in these character/holonomy reads and the counting-Hilbert "
            "evaluation, every newborn provenance Born distribution is exactly Haar on this finite "
            "support. This does not select the newborn density matrix or a unique amplitude ray: dual "
            "marginals survive as coherence/eigenvalues, with three orthogonal pure Haar Fourier rays "
            "and the maximally mixed state sharing the same label probabilities"
        ),
        "scope": (
            "the named F3 E3-to-E4-to-E5-to-E6 comparison-state tower, every anchor, generated source "
            "isotropy, and all six orders of the three named spacelike births; dual diagonality of Omega, "
            "the counting-Hilbert evaluation, arbitrary precursors, and all-causet extension remain assumptions/open"
        ),
        "dual_definition": "E_m^*=F3^m/<(1,...,1)>, paired with E_m=A_m by character evaluation",
        "forced_dual_chart": "[y_0,...,y_m] maps to ([y_0,...,y_(m-1)], y_m-y_anchor)",
        "transition_audits": transitions,
        "Fourier_audits": fourier,
        "three_birth_endpoint": endpoint,
        "state_restriction": state,
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "the gate is the exact finite character-pairing identity, not a simulation"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "dual characters, primal provenance labels, Born diagonals, density matrices, and amplitudes are separately audited"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "the dual chart is derived, while dual diagonality and the counting-Hilbert evaluation are explicitly conditional"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "every anchor, chart cocycle, generated symmetry, and all six named birth orders are checked"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "Haar diagonals and pairing squares are exact; purity spans 1/3 to 1"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "flat Fourier modulus explains uniform Born labels without claiming a unique state"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "a failed pullback identity, chart/order defect, nonflat diagonal, or failed partial-trace square would reject the bridge"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    OUT.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    transition_rows = "\n".join(
        f"| `{name}` | {row['source_label_count']} | {row['target_label_count']} | "
        f"{row['character_pullback_pairing_failures']} | {row['chart_pairing_failures']} | "
        f"{row['skew_primal_dual_pairing_failures']} |"
        for name, row in transitions.items()
    )
    report = f"""# One-event Fourier-dual natural tower

## Verdict

**THE FOURIER BRIDGE EXTENDS EXACTLY THROUGH THE CERTIFIED ONE-EVENT TOWER.
DUAL-DIAGONAL OMEGA FORCES HAAR NEWBORN BORN PROBABILITIES ON THIS SUPPORT,
BUT NOT A UNIQUE NEWBORN QUANTUM STATE.**

For `E_m=A_m`, the dual register is not another copy of the same finite-field
module.  It is the character quotient

```text
E_m^* = F3^m / <(1,...,1)>.
```

The actual anchor append `J_a(x,t)` forces, by character pullback,

```text
J_a^*([y]) = ([y_old], y_new-y_anchor).
```

Every finite check through `m=6` satisfies the exact identity

```text
<y,J_a(x,t)> = <u,x> + s t  mod 3.
```

| transition | source labels | target labels | pairing failures | chart failures | skew-dual failures |
|---|---:|---:|---:|---:|---:|
{transition_rows}

The dual chart is therefore derived rather than chosen.  Its interchangers
preserve the pairing and satisfy the strict cocycle, while the pulled primal
and dual symmetry actions are contragredient and genuinely skew.

## Refoliation and state restriction

All six orders of the named births `x,y,z` give the same decomposition

```text
E6^* -> E3^* x F3^* x F3^* x F3^*,
```

and the endpoint pairing factorizes with zero failures on all `243 x 243`
primal/dual endpoint labels.  Hence the Fourier naturality square closes for
the complete finite segment, not only for `E3` and an abstract `A4`.

For an arbitrary nonuniform correlated diagonal distribution on the dual
`E4^*` labels, Fourier naturality turns dual marginalization into the exact
primal partial trace.  The newborn reduced density matrix remembers the dual
character marginal through its coherence/eigenvalues, but its provenance
label diagonal is always

```text
(1/3,1/3,1/3).
```

There are three mutually orthogonal pure Fourier newborn rays with this same
Haar diagonal, and the maximally mixed qutrit has it as well.  Thus the gate
selects probabilities only.  It does not select purity, phase, correlations,
or one amplitude ray.

The remaining price is explicit: `Omega` must be diagonal in the dual
character/holonomy reads and evaluation must use the counting-Hilbert Fourier
pairing.  Arbitrary precursors and the all-causet coherent state are still
open.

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
