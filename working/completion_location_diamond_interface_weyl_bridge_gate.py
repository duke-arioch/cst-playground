"""Can the selected diamond overlap canonically feed the cylinder qutrit?

The selected overlap z(g) is an ordinary positive-definite function on
G=Z3^2.  A qutrit density would instead define a *twisted* Weyl
characteristic function Tr(rho D_g).  We invert that relation for every
Hermitian cube-root Weyl section and both cocycle orientations, then audit
positivity, symmetry, section independence and the resulting cylinder Born
probabilities.  No map g -> rho_g is introduced.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
OMEGA = np.exp(2j * np.pi / MOD)
TOL = 1.0e-10
I3 = np.eye(3, dtype=complex)


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


diamond = load_module(
    "interface_bridge_diamond", "decorated_diamond_decoherence_kernel.py"
)
archive = load_module("interface_bridge_archive", "weyl_archive_functor.py")
triangle = load_module(
    "interface_bridge_triangle", "completion_location_three_cylinder_operator_gate.py"
)


def max_abs(value):
    return float(np.max(np.abs(np.asarray(value))))


def oriented_weyl(coupling):
    shift = archive.WEYL[archive.LABELS.index((1, 0))]
    clock = archive.WEYL[archive.LABELS.index((0, 1))]
    return tuple(
        np.linalg.matrix_power(shift, full)
        @ np.linalg.matrix_power(clock, coupling * partial)
        for full, partial in archive.LABELS
    )


def inverse_label(label):
    return tuple((-value) % MOD for value in label)


def hermitian_sections(coupling, raw_weyl):
    """Enumerate beta_g in <omega> with D_g^dagger=D_-g."""
    labels = archive.LABELS
    pairs = []
    used = {(0, 0)}
    for label in labels[1:]:
        if label in used:
            continue
        inverse = inverse_label(label)
        pairs.append((label, inverse))
        used.update((label, inverse))

    rows = []
    for choices in itertools.product(range(MOD), repeat=len(pairs)):
        exponents = {(0, 0): 0}
        for (label, inverse), exponent in zip(pairs, choices):
            full, partial = label
            exponents[label] = exponent
            exponents[inverse] = (
                coupling * full * partial - exponent
            ) % MOD
        section = tuple(
            OMEGA ** exponents[label] * raw_weyl[index]
            for index, label in enumerate(labels)
        )
        inverse_residual = max(
            max_abs(
                section[index].conj().T
                - section[labels.index(inverse_label(label))]
            )
            for index, label in enumerate(labels)
        )
        rows.append((exponents, section, inverse_residual))
    return rows


def selected_overlap():
    labels = archive.LABELS
    orbits, _actions = diamond.dual_character_orbits(
        archive.retained, labels
    )
    selected = next(orbit for orbit in orbits if len(orbit) == 6)
    return diamond.orbit_function(selected, labels), selected


def invert_characteristic(overlap, section):
    return sum(
        overlap[index] * operator.conj().T
        for index, operator in enumerate(section)
    ) / 3.0


def characteristic(state, section):
    return np.asarray([
        np.trace(state @ operator) for operator in section
    ])


def root_effects(baseline, realization):
    probabilities = triangle.harmonic.probabilities(
        triangle.factor.PARENT_MASK,
        triangle.harmonic.OLD_COUNT,
        baseline,
    )
    operators = triangle.operator_assignment(probabilities, realization)
    epsilon = 0.5 * triangle.positivity_bound(operators)
    effects = {}
    for support, probability in probabilities.items():
        perturbation = operators.get(support, np.zeros((3, 3), dtype=complex))
        effects[support] = float(probability) * (I3 + epsilon * perturbation)
    return effects


def born_distribution(effects, state):
    values = np.asarray([
        float(np.trace(effect @ state).real) for effect in effects.values()
    ])
    return values / np.sum(values)


def distinct_state_count(states):
    representatives = []
    for state in states:
        if not any(max_abs(state - other) < TOL for other in representatives):
            representatives.append(state)
    return len(representatives)


def operator_weyl_support(operator, section):
    return tuple(
        archive.LABELS[index]
        for index, basis in enumerate(section)
        if abs(np.trace(basis.conj().T @ operator) / 3.0) > TOL
    )


def orientation_audit(coupling, overlap):
    raw_weyl = oriented_weyl(coupling)
    sections = hermitian_sections(coupling, raw_weyl)
    _permutations, _duals, symmetry_unitaries = (
        archive.retained.closure.rg.group_data()
    )
    exchange = triangle.weyl_qutrit_realization()["exchange"]

    rows = []
    positive_states = []
    for exponents, section, inverse_residual in sections:
        state = invert_characteristic(overlap, section)
        hermiticity = max_abs(state - state.conj().T)
        eigenvalues = np.linalg.eigvalsh(0.5 * (state + state.conj().T))
        reconstruction = max_abs(characteristic(state, section) - overlap)
        symmetry_residual = max(
            max_abs(unitary @ state @ unitary.conj().T - state)
            for unitary in symmetry_unitaries
        )
        exchange_residual = max_abs(exchange @ state @ exchange - state)
        positive = bool(
            hermiticity < TOL
            and abs(np.trace(state) - 1.0) < TOL
            and eigenvalues[0] > -TOL
            and reconstruction < TOL
        )
        if positive:
            positive_states.append(state)
        rows.append({
            "section_exponents": {
                str(label): exponents[label] for label in archive.LABELS
            },
            "inverse_residual": inverse_residual,
            "Hermiticity_residual": hermiticity,
            "trace_residual": float(abs(np.trace(state) - 1.0)),
            "characteristic_reconstruction_residual": reconstruction,
            "eigenvalues": eigenvalues.tolist(),
            "positive": positive,
            "S3_state_invariance_residual": symmetry_residual,
            "completion_exchange_invariance_residual": exchange_residual,
        })

    # A canonical bridge must not make cylinder predictions depend on the
    # unphysical choice of Weyl section.  Test both triangle realizations and
    # every scalar baseline on every positive reconstruction.
    prediction_audits = {}
    for realization_name, realization in (
        ("noncommuting_M3", triangle.weyl_qutrit_realization()),
        ("commuting_control", triangle.commuting_control()),
    ):
        baseline_rows = []
        for baseline in triangle.harmonic.baseline_specs():
            effects = root_effects(baseline, realization)
            distributions = np.asarray([
                born_distribution(effects, state) for state in positive_states
            ])
            maximally_mixed = born_distribution(effects, I3 / 3.0)
            section_spread = float(np.max(
                np.max(distributions, axis=0) - np.min(distributions, axis=0)
            ))
            response_size = float(np.max(np.abs(
                distributions - maximally_mixed[None, :]
            )))
            baseline_rows.append({
                **triangle.sewing.serializable_baseline(baseline),
                "section_prediction_spread": section_spread,
                "maximum_response_from_maximally_mixed": response_size,
            })
        prediction_audits[realization_name] = {
            "rows": baseline_rows,
            "maximum_section_prediction_spread": max(
                row["section_prediction_spread"] for row in baseline_rows
            ),
            "maximum_response_from_maximally_mixed": max(
                row["maximum_response_from_maximally_mixed"]
                for row in baseline_rows
            ),
        }

    reference_section = sections[0][1]
    overlap_state_support = tuple(
        archive.LABELS[index]
        for index, value in enumerate(overlap)
        if archive.LABELS[index] != (0, 0) and abs(value) > TOL
    )
    realization_supports = {}
    maximum_centered_pairing = {}
    for realization_name, realization in (
        ("noncommuting_M3", triangle.weyl_qutrit_realization()),
        ("commuting_control", triangle.commuting_control()),
    ):
        centered = (
            realization["first"], realization["second"],
            realization["shared"],
        )
        support = sorted(set().union(*(
            set(operator_weyl_support(operator, reference_section))
            for operator in centered
        )))
        realization_supports[realization_name] = support
        maximum_centered_pairing[realization_name] = max(
            abs(np.trace(operator @ state))
            for operator in centered for state in positive_states
        )

    return {
        "coupling_orientation": coupling,
        "Hermitian_cube_root_sections": len(sections),
        "positive_reconstructions": len(positive_states),
        "distinct_positive_density_matrices": distinct_state_count(
            positive_states
        ),
        "fully_S3_invariant_positive_reconstructions": sum(
            row["positive"] and row["S3_state_invariance_residual"] < TOL
            for row in rows
        ),
        "completion_exchange_invariant_positive_reconstructions": sum(
            row["positive"]
            and row["completion_exchange_invariance_residual"] < TOL
            for row in rows
        ),
        "maximum_inverse_residual": max(
            row["inverse_residual"] for row in rows
        ),
        "maximum_characteristic_reconstruction_residual": max(
            row["characteristic_reconstruction_residual"] for row in rows
        ),
        "minimum_reconstructed_eigenvalue": min(
            min(row["eigenvalues"]) for row in rows
        ),
        "maximum_S3_state_invariance_residual": max(
            row["S3_state_invariance_residual"] for row in rows
        ),
        "Fourier_selection_rule": {
            "overlap_state_nonidentity_support": overlap_state_support,
            "cylinder_operator_supports": realization_supports,
            "support_intersections": {
                name: sorted(set(overlap_state_support) & set(support))
                for name, support in realization_supports.items()
            },
            "maximum_centered_Born_pairing": maximum_centered_pairing,
        },
        "section_rows": rows,
        "cylinder_predictions": prediction_audits,
    }


def main():
    overlap, selected_orbit = selected_overlap()
    orientations = [
        orientation_audit(coupling, overlap) for coupling in (1, 2)
    ]
    all_positive = all(
        row["positive_reconstructions"] == row["Hermitian_cube_root_sections"]
        for row in orientations
    )
    any_unique = any(
        row["distinct_positive_density_matrices"] == 1
        for row in orientations
    )
    any_symmetric = any(
        row["fully_S3_invariant_positive_reconstructions"] > 0
        for row in orientations
    )
    maximum_prediction_spread = max(
        audit["maximum_section_prediction_spread"]
        for row in orientations
        for audit in row["cylinder_predictions"].values()
    )
    quantum_response = max(
        row["cylinder_predictions"]["noncommuting_M3"][
            "maximum_response_from_maximally_mixed"
        ] for row in orientations
    )
    commuting_response = max(
        row["cylinder_predictions"]["commuting_control"][
            "maximum_response_from_maximally_mixed"
        ] for row in orientations
    )
    result = {
        "experiment": "decorated-diamond interface overlap to cylinder-Weyl bridge",
        "selected_overlap": {
            "ordinary_character_orbit": [
                archive.LABELS[index] for index in selected_orbit
            ],
            "values": [
                [float(value.real), float(value.imag)] for value in overlap
            ],
        },
        "orientations": orientations,
        "decision": {
            "ordinary_overlap_has_positive_twisted_qutrit_reconstructions": (
                all_positive
            ),
            "reconstruction_is_unique_across_Weyl_sections": any_unique,
            "an_S3_invariant_positive_reconstruction_exists": any_symmetric,
            "maximum_cylinder_prediction_section_spread": (
                maximum_prediction_spread
            ),
            "noncommuting_triangle_can_show_a_response": quantum_response,
            "commuting_control_can_show_a_response": commuting_response,
            "commuting_control_excluded": bool(
                quantum_response > TOL and commuting_response < TOL
            ),
            "cylinder_prediction_is_section_independent": bool(
                maximum_prediction_spread < TOL
            ),
            "canonical_nontrivial_Bell_local_bridge_derived": False,
            "verdict": (
                "The ordinary overlap has positive rank-two qutrit realizations. Although the density is not unique across Weyl sections, every realization gives the same cylinder prediction: exactly the scalar baseline. The selected overlap occupies diagonal Weyl modes (1,1) and (2,2), while the cylinder triangles read only axial modes, so their Hilbert-Schmidt pairing vanishes. The only canonical coupling is therefore Bell-local but dynamically inert."
            ),
        },
        "premortem": {
            "analytical_test_first": "twisted inversion before growth",
            "observable": "density positivity, symmetry and cylinder Born laws",
            "smuggled_assumption": "all Hermitian cube-root sections retained",
            "algorithmic_artifact": "finite exact enumeration",
            "effect_size": "response and section spread both reported",
            "simplest_alternative": "ordinary six-character GNS remains available",
            "falsifier": "unique symmetric reconstruction and quantum-only response",
        },
        "pass": bool(all_positive),
    }
    output = HERE / "completion_location_diamond_interface_weyl_bridge_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    for row in orientations:
        print("orientation", row["coupling_orientation"])
        print("  sections/positive/distinct:",
              row["Hermitian_cube_root_sections"],
              row["positive_reconstructions"],
              row["distinct_positive_density_matrices"])
        print("  S3/exchange invariant:",
              row["fully_S3_invariant_positive_reconstructions"],
              row["completion_exchange_invariant_positive_reconstructions"])
        for name, audit in row["cylinder_predictions"].items():
            print(" ", name, "spread/response",
                  audit["maximum_section_prediction_spread"],
                  audit["maximum_response_from_maximally_mixed"])
    print(json.dumps(result["decision"], indent=2))
    print("saved", output)
    if not result["pass"]:
        raise AssertionError("twisted qutrit positivity failed")


if __name__ == "__main__":
    main()
