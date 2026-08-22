"""Proof-carrying minimal decorated-CST/qutrit toy model.

The model is deliberately one local diamond followed by one CST birth.  It
combines only certified pieces:

* Z3^2 incidence-flow conservation;
* the parameter-free decorated-diamond decoherence kernel;
* the forced projective qutrit carrier; and
* the minimal exchange-equivariant conclusion that the next geometry effect
  is scalar on the qutrit.

It is a genuine nonclassical decorated causal model, but quantum-to-geometry
backreaction is exactly absent.  The script treats that as a result, not a
defect to hide.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 1.0e-10
I3 = np.eye(3, dtype=complex)
OMEGA = np.exp(2j * np.pi / 3.0)


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


diamond = load_module(
    "minimal_toy_diamond", "decorated_diamond_decoherence_kernel.py"
)
triangle = load_module(
    "minimal_toy_triangle", "completion_location_three_cylinder_operator_gate.py"
)
bridge = load_module(
    "minimal_toy_bridge", "completion_location_diamond_interface_weyl_bridge_gate.py"
)
archive = bridge.archive


def max_abs(value):
    return float(np.max(np.abs(np.asarray(value))))


def json_load(filename):
    return json.loads((HERE / filename).read_text(encoding="utf-8"))


def complex_vector(rows):
    return np.asarray([complex(real, imag) for real, imag in rows])


def scalar_cylinder_probabilities(baseline):
    probabilities = triangle.harmonic.probabilities(
        triangle.factor.PARENT_MASK,
        triangle.harmonic.OLD_COUNT,
        baseline,
    )
    supports = tuple(sorted(probabilities))
    values = np.asarray([float(probabilities[key]) for key in supports])
    return supports, values


def positive_qutrit_representative(overlap):
    """Choose an exchange-invariant representative; predictions are section-free."""
    raw = bridge.oriented_weyl(1)
    exchange = triangle.weyl_qutrit_realization()["exchange"]
    for exponents, section, _residual in bridge.hermitian_sections(1, raw):
        state = bridge.invert_characteristic(overlap, section)
        eigenvalues = np.linalg.eigvalsh(state)
        if (eigenvalues[0] > -TOL
                and max_abs(exchange @ state @ exchange - state) < TOL):
            return exponents, section, state
    raise AssertionError("no exchange-invariant qutrit representative")


def matrix_span_dimension(matrices):
    stacked = np.column_stack([matrix.reshape(-1) for matrix in matrices])
    return int(np.linalg.matrix_rank(stacked, tol=TOL))


def qutrit_audit(overlap):
    exponents, section, state = positive_qutrit_representative(overlap)
    characteristic = np.asarray([
        np.trace(state @ operator) for operator in section
    ])
    shift = archive.WEYL[archive.LABELS.index((1, 0))]
    clock = archive.WEYL[archive.LABELS.index((0, 1))]
    generators = (I3, shift, shift @ shift, clock, clock @ clock)
    algebra_dimension = triangle.generated_algebra_dimension((shift, clock))
    state_eigenvalues = np.linalg.eigvalsh(state)
    return {
        "section_exponents": {
            str(label): exponents[label] for label in archive.LABELS
        },
        "state_eigenvalues": state_eigenvalues.tolist(),
        "state_trace_residual": float(abs(np.trace(state) - 1.0)),
        "characteristic_residual": max_abs(characteristic - overlap),
        "clock_shift_Weyl_residual": max_abs(
            clock @ shift - OMEGA * shift @ clock
        ),
        "first_read_MASA_dimension": matrix_span_dimension(
            (I3, shift, shift @ shift)
        ),
        "second_read_MASA_dimension": matrix_span_dimension(
            (I3, clock, clock @ clock)
        ),
        "joint_generated_algebra_dimension": algebra_dimension,
        "clock_shift_commutator_frobenius_norm": float(np.linalg.norm(
            clock @ shift - shift @ clock
        )),
        "state": state,
    }


def combined_kernel_audit(diamond_probability, overlap, cylinder_probability):
    local = diamond.build_kernel(diamond_probability, overlap)
    geometry_diagonal = np.diag(cylinder_probability)
    combined = np.kron(geometry_diagonal, local)
    history_count = local.shape[0]

    pulled_diamond = sum(
        combined[
            index * history_count:(index + 1) * history_count,
            index * history_count:(index + 1) * history_count,
        ]
        for index in range(len(cylinder_probability))
    )
    geometry_measures = []
    for index in range(len(cylinder_probability)):
        block = combined[
            index * history_count:(index + 1) * history_count,
            index * history_count:(index + 1) * history_count,
        ]
        geometry_measures.append(float(np.sum(block).real))

    size = len(diamond_probability)
    sector_measures = np.asarray([
        diamond.quantum_measure(local, (g, size + g)) for g in range(size)
    ])
    sector_ratios = sector_measures / diamond_probability

    spectator_probability = np.asarray((0.2, 0.3, 0.5))
    with_spectator = np.kron(combined, np.diag(spectator_probability))
    marginalized = np.zeros_like(combined)
    for left in range(combined.shape[0]):
        for right in range(combined.shape[1]):
            marginalized[left, right] = sum(
                with_spectator[3 * left + spectator,
                               3 * right + spectator]
                for spectator in range(3)
            )

    return {
        "combined_history_count": combined.shape[0],
        "minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(combined))),
        "Hermiticity_residual": max_abs(combined - combined.conj().T),
        "classical_diagonal_normalization_residual": abs(
            float(np.trace(combined).real) - 1.0
        ),
        "quantum_measure_normalization_residual": abs(
            float(np.sum(combined).real) - 1.0
        ),
        "diamond_pullback_residual": max_abs(pulled_diamond - local),
        "geometry_marginal_residual": max_abs(
            np.asarray(geometry_measures) - cylinder_probability
        ),
        "off_geometry_coherence_residual": max(
            max_abs(combined[
                first * history_count:(first + 1) * history_count,
                second * history_count:(second + 1) * history_count,
            ])
            for first in range(len(cylinder_probability))
            for second in range(len(cylinder_probability))
            if first != second
        ),
        "spectator_marginal_residual": max_abs(marginalized - combined),
        "decoration_sector_measure_ratios": sector_ratios.tolist(),
        "maximum_nonclassical_sector_ratio_shift": float(np.max(
            np.abs(sector_ratios - 1.0)
        )),
    }


def main():
    incidence = json_load("incidence_flow_kinematics.json")
    diamond_certificate = json_load(
        "decorated_diamond_decoherence_kernel.json"
    )
    qutrit_certificate = json_load("support_twisted_qutrit_sector.json")
    support_certificate = json_load(
        "completion_location_weyl_read_support_classification.json"
    )

    overlap = complex_vector(
        diamond_certificate["orbit_functions"][
            diamond_certificate["decision"]["selected_orbit_index"]
        ]
    )
    qutrit = qutrit_audit(overlap)
    qutrit_state = qutrit.pop("state")

    rows = []
    maximum_scalar_effect_residual = 0.0
    maximum_qutrit_geometry_shift = 0.0
    for diamond_row in diamond_certificate["rows"]:
        probability = np.asarray(diamond_row["probabilities"], dtype=float)
        for baseline in triangle.harmonic.baseline_specs():
            supports, cylinder_probability = scalar_cylinder_probabilities(
                baseline
            )
            audit = combined_kernel_audit(
                probability, overlap, cylinder_probability
            )

            effects = tuple(value * I3 for value in cylinder_probability)
            effect_residual = max_abs(sum(effects) - I3)
            born = np.asarray([
                float(np.trace(effect @ qutrit_state).real)
                for effect in effects
            ])
            qutrit_shift = max_abs(born - cylinder_probability)
            maximum_scalar_effect_residual = max(
                maximum_scalar_effect_residual, effect_residual
            )
            maximum_qutrit_geometry_shift = max(
                maximum_qutrit_geometry_shift, qutrit_shift
            )
            rows.append({
                "diamond_scale": diamond_row["scale"],
                "diamond_lambda": diamond_row["lambda"],
                **triangle.sewing.serializable_baseline(baseline),
                "cylinder_supports": supports,
                "cylinder_probabilities": cylinder_probability.tolist(),
                "scalar_qutrit_effect_completeness_residual": effect_residual,
                "qutrit_induced_geometry_shift": qutrit_shift,
                **audit,
            })

    maximum_kernel_residual = max(
        max(
            row["Hermiticity_residual"],
            row["classical_diagonal_normalization_residual"],
            row["quantum_measure_normalization_residual"],
            row["diamond_pullback_residual"],
            row["geometry_marginal_residual"],
            row["off_geometry_coherence_residual"],
            row["spectator_marginal_residual"],
            max(0.0, -row["minimum_eigenvalue"]),
        ) for row in rows
    )
    minimum_nonclassical_shift = min(
        row["maximum_nonclassical_sector_ratio_shift"] for row in rows
    )

    result = {
        "experiment": "minimal honest decorated-CST/qutrit toy model",
        "state_space": {
            "causal": "one CST diamond followed by one seven-ideal birth",
            "decoration": "conserved final interface g in Z3 x Z3",
            "history": "two natural birth orders at fixed g",
            "quantum_carrier": "orientation-sector qutrit with complementary Weyl read MASAs",
        },
        "law": {
            "past_quantum_measure": (
                "D[(o,g),(o',g')]=delta_(g,g') p_g/2 times [[1,z(g)],[z(g)*,1]] on the order pair"
            ),
            "next_geometry_kernel": (
                "D_total[(s,alpha),(s',beta)]=delta_(s,s') q_s D[alpha,beta]"
            ),
            "q_s": "any tested positive scalar CSG baseline",
            "interpretation": (
                "nonclassical decoration histories with a classical conditional future geometry birth"
            ),
        },
        "input_certificates": {
            "incidence_flow_all_gates": incidence["all_gates_pass"],
            "incidence_closure_stage4": incidence["closure"]["4"][
                "incidence"
            ],
            "neutral_flow_stage4": incidence["closure"]["4"]["neutral"],
            "single_vertex_stage4": incidence["closure"]["4"]["single"],
            "decorated_diamond_pass": diamond_certificate["decision"][
                "decorated_diamond_kernel_pass"
            ],
            "projective_qutrit_dimension_proof": qutrit_certificate[
                "dimension_proof"
            ],
            "exchange_equivariant_bridge_inert": support_certificate[
                "decision"
            ]["conditional_inertness_under_linear_exchange_equivariant_bridge"],
        },
        "qutrit_audit": qutrit,
        "combined_rows": rows,
        "summary": {
            "combined_models_tested": len(rows),
            "maximum_kernel_gate_residual": maximum_kernel_residual,
            "minimum_order_one_decoration_interference": (
                minimum_nonclassical_shift
            ),
            "maximum_scalar_effect_completeness_residual": (
                maximum_scalar_effect_residual
            ),
            "maximum_qutrit_induced_geometry_shift": (
                maximum_qutrit_geometry_shift
            ),
        },
        "decision": {
            "causal_growth_present": True,
            "conserved_decoration_present": True,
            "strongly_positive_quantum_measure_present": True,
            "nonclassical_history_interference_present": (
                minimum_nonclassical_shift > 0.5
            ),
            "noncommutative_qutrit_read_algebra_present": (
                qutrit["joint_generated_algebra_dimension"] == 9
            ),
            "register_aware_spectator_gate_passes": (
                maximum_kernel_residual < TOL
            ),
            "quantum_sector_changes_next_geometry_probabilities": (
                maximum_qutrit_geometry_shift > TOL
            ),
            "escapes_classical_SS_assumptions_on_decorated_histories": True,
            "is_a_full_quantum_gravity_model": False,
            "honest_name": (
                "passive topological qutrit sector over conserved decorated CST"
            ),
            "missing_for_QG": (
                "a derived non-scalar geometry effect or a new higher-order interface law that passes Bell locality, sewing and exchange covariance"
            ),
        },
        "premortem": {
            "analytical_test_first": "block tensor law",
            "observable": "separate geometry/interface/order/qutrit ledgers",
            "smuggled_assumption": (
                "scalar CSG input and finite local scope declared explicitly"
            ),
            "algorithmic_artifact": "exact eigenspectrum and pullbacks",
            "effect_size": "decoration interference versus zero geometry shift",
            "simplest_alternative": "passive quantum sector",
            "falsifier": "negative kernel, failed marginal, or geometry shift",
        },
        "pass": bool(
            incidence["all_gates_pass"]
            and diamond_certificate["decision"][
                "decorated_diamond_kernel_pass"
            ]
            and support_certificate["pass"]
            and maximum_kernel_residual < TOL
            and minimum_nonclassical_shift > 0.5
            and qutrit["joint_generated_algebra_dimension"] == 9
            and maximum_scalar_effect_residual < TOL
            and maximum_qutrit_geometry_shift < TOL
        ),
    }
    output = HERE / "minimal_honest_cst_qutrit_toy_model.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("combined models", len(rows))
    print("maximum kernel residual", maximum_kernel_residual)
    print("minimum decoration interference shift", minimum_nonclassical_shift)
    print("qutrit algebra dimension",
          qutrit["joint_generated_algebra_dimension"])
    print("maximum quantum geometry shift", maximum_qutrit_geometry_shift)
    print(json.dumps(result["decision"], indent=2))
    print("saved", output)
    if not result["pass"]:
        raise AssertionError("minimal honest toy model failed")


if __name__ == "__main__":
    main()
