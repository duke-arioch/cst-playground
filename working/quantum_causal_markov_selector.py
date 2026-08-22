"""Test a maximum-entropy selector for the decorated decoherence hierarchy.

Ordinary conditional mutual information is not defined on permutation-history
spaces without adding a tensor factorization.  The intrinsic substitute used
here is maximum von Neumann entropy of the normalized Gram matrix, constrained
only by the certified overlapping-window compressions and unit diagonal.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares, minimize


HERE = Path(__file__).resolve().parent
TOL = 5e-9


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def max_abs(value):
    return float(np.max(np.abs(value)))


def constraint_system(dimension, marginals, target, factor):
    rows = []
    targets = []
    for index in range(dimension):
        unit = np.zeros((dimension, dimension))
        unit[index, index] = 1.0
        rows.append(unit.reshape(-1))
        targets.append(1.0)
    for marginal in marginals:
        local_dimension = marginal.shape[0]
        for row in range(local_dimension):
            for col in range(row, local_dimension):
                operator = np.outer(marginal[row], marginal[col])
                if row != col:
                    operator = (operator + operator.T) / 2.0
                rows.append(operator.reshape(-1))
                targets.append(factor * target[row, col])
    return np.asarray(rows), np.asarray(targets)


def forced_support(dimension, marginals, target):
    values, vectors = np.linalg.eigh(target)
    null = vectors[:, values < 1e-10]
    if null.shape[1] == 0:
        return np.eye(dimension), 0
    forced = np.column_stack([
        marginal.T @ null[:, index]
        for marginal in marginals for index in range(null.shape[1])
    ])
    u, singular, _vh = np.linalg.svd(forced, full_matrices=True)
    rank = int(np.sum(singular > 1e-10))
    return u[:, rank:], rank


def reduced_constraints(design, targets, support):
    rows = []
    for row in design:
        operator = row.reshape(support.shape[0], support.shape[0])
        rows.append((support.T @ operator @ support).reshape(-1))
    return np.asarray(rows), targets


def maximum_von_neumann_entropy(design, targets, support, trace):
    reduced, targets = reduced_constraints(design, targets, support)
    dimension = support.shape[1]
    identity = np.eye(dimension)
    expectation_targets = targets / trace

    centered_rows = []
    centered_targets = []
    for row, target in zip(reduced, expectation_targets):
        operator = row.reshape(dimension, dimension)
        scalar = np.trace(operator) / dimension
        centered_rows.append((operator - scalar * identity).reshape(-1))
        centered_targets.append(target - scalar)
    centered_rows = np.asarray(centered_rows)
    centered_targets = np.asarray(centered_targets)
    u, singular, vh = np.linalg.svd(centered_rows, full_matrices=False)
    rank = int(np.sum(singular > 2e-10))
    observables = vh[:rank].reshape(rank, dimension, dimension)
    observable_targets = (
        u[:, :rank].T @ centered_targets / singular[:rank]
    )
    compatibility = max_abs(
        centered_rows @ (vh[:rank].T @ observable_targets)
        - centered_targets
    )

    def state_and_objective(parameters):
        hamiltonian = -np.tensordot(parameters, observables, axes=(0, 0))
        values, vectors = np.linalg.eigh(hamiltonian)
        shift = float(np.max(values))
        weights = np.exp(values - shift)
        partition = float(np.sum(weights))
        state = (vectors * (weights / partition)) @ vectors.T
        expectations = np.einsum("kij,ji->k", observables, state)
        objective = shift + np.log(partition) + parameters @ observable_targets
        gradient = observable_targets - expectations
        return state, float(objective), gradient

    def objective(parameters):
        _state, value, gradient = state_and_objective(parameters)
        return value, gradient

    optimization = minimize(
        objective, np.zeros(rank), jac=True, method="BFGS",
        options={"gtol": 2e-12, "maxiter": 5000},
    )
    refinement = least_squares(
        lambda parameters: state_and_objective(parameters)[2],
        optimization.x, method="lm", ftol=1e-14, xtol=1e-14, gtol=1e-14,
        max_nfev=5000,
    )
    state, _value, gradient = state_and_objective(refinement.x)
    matrix = trace * support @ state @ support.T
    constraint_residual = max_abs(design @ matrix.reshape(-1) - targets)
    eigenvalues = np.linalg.eigvalsh(state)
    entropy = float(-np.sum(eigenvalues * np.log(eigenvalues)))

    log_state_values, log_state_vectors = np.linalg.eigh(state)
    log_state = ((log_state_vectors * np.log(log_state_values))
                 @ log_state_vectors.T)
    local_span = np.column_stack([
        identity.reshape(-1),
        *[observable.reshape(-1) for observable in observables],
    ])
    coefficients = np.linalg.lstsq(local_span, log_state.reshape(-1),
                                    rcond=None)[0]
    exponential_locality_residual = max_abs(
        local_span @ coefficients - log_state.reshape(-1)
    )
    return matrix, {
        "support_dimension": dimension,
        "independent_local_constraints": rank,
        "constraint_compatibility_residual": compatibility,
        "constraint_residual": constraint_residual,
        "optimizer_success": bool(refinement.success),
        "optimizer_message": str(refinement.message),
        "optimizer_iterations": int(optimization.nit),
        "root_refinement_evaluations": int(refinement.nfev),
        "dual_gradient_residual": max_abs(gradient),
        "support_minimum_eigenvalue": float(np.min(eigenvalues)),
        "von_neumann_entropy": entropy,
        "exponential_locality_residual": exponential_locality_residual,
    }


def maximum_linear_entropy(design, targets, support):
    reduced, targets = reduced_constraints(design, targets, support)
    dimension = support.shape[1]
    initial = np.eye(dimension)
    gram_inverse = np.linalg.pinv(reduced @ reduced.T, rcond=1e-11)
    vector = initial.reshape(-1)
    vector += reduced.T @ gram_inverse @ (targets - reduced @ vector)
    local = vector.reshape(dimension, dimension)
    local = (local + local.T) / 2.0
    matrix = support @ local @ support.T
    values = np.linalg.eigvalsh(local)
    state_values = values / np.sum(values)
    entropy = float(-np.sum(state_values * np.log(state_values)))
    return matrix, {
        "constraint_residual": max_abs(design @ matrix.reshape(-1) - targets),
        "support_minimum_eigenvalue": float(np.min(values)),
        "von_neumann_entropy": entropy,
    }


def reflection_residual(matrix, operator):
    return max_abs(operator @ matrix @ operator.T - matrix)


def main():
    three = load("two_diamond_markov", "overlapping_diamond_decoherence_sewing.py")
    four = load("three_diamond_markov", "three_diamond_decoherence_associativity.py")

    sectors = {
        "positive": np.asarray(((1.0, 1.0), (1.0, 1.0))),
        "negative": np.asarray(((1.0, -0.5), (-0.5, 1.0))),
        "zero": np.eye(2),
    }
    two_selected = {}
    two_rows = {}
    for name, local_target in sectors.items():
        design, targets = constraint_system(
            6, (three.M_LEFT, three.M_RIGHT), local_target, 3.0
        )
        support, forced_rank = forced_support(
            6, (three.M_LEFT, three.M_RIGHT), local_target
        )
        von, von_data = maximum_von_neumann_entropy(
            design, targets, support, 6.0
        )
        linear, linear_data = maximum_linear_entropy(design, targets, support)
        two_selected[name] = von
        inherited = {
            "positive": three.C_POSITIVE,
            "negative": three.C_NEGATIVE,
            "zero": np.eye(6),
        }[name]
        two_rows[name] = {
            "forced_kernel_rank": forced_rank,
            "von_neumann": von_data,
            "linear_entropy": linear_data,
            "von_vs_linear_frobenius": float(np.linalg.norm(von - linear)),
            "von_vs_inherited_frobenius": float(np.linalg.norm(von - inherited)),
        }
        print("two %-8s S=%.8f residual=%.2e V-L=%.3e" %
              (name, von_data["von_neumann_entropy"],
               von_data["constraint_residual"],
               two_rows[name]["von_vs_linear_frobenius"]))

    left = four.restriction_map(three, (0, 1, 2))
    right = four.restriction_map(three, (1, 2, 3))
    order_reflection = four.order_reflection()
    four_rows = {}
    four_selected = {}
    for name, local_target in two_selected.items():
        design, targets = constraint_system(
            24, (left, right), local_target, 4.0
        )
        support, forced_rank = forced_support(
            24, (left, right), local_target
        )
        von, von_data = maximum_von_neumann_entropy(
            design, targets, support, 24.0
        )
        linear, linear_data = maximum_linear_entropy(design, targets, support)
        four_selected[name] = von
        one_target = sectors[name]
        pair_maps = (
            four.pair_order_map(0, 1),
            four.pair_order_map(1, 2),
            four.pair_order_map(2, 3),
        )
        direct_design, direct_targets = constraint_system(
            24, pair_maps, one_target, 12.0
        )
        direct_support, direct_forced_rank = forced_support(
            24, pair_maps, one_target
        )
        direct, direct_data = maximum_von_neumann_entropy(
            direct_design, direct_targets, direct_support, 24.0
        )
        direct_left = left @ direct @ left.T / 4.0
        direct_right = right @ direct @ right.T / 4.0
        four_rows[name] = {
            "forced_kernel_rank": forced_rank,
            "von_neumann": von_data,
            "linear_entropy": linear_data,
            "von_vs_linear_frobenius": float(np.linalg.norm(von - linear)),
            "reflection_residual": reflection_residual(von, order_reflection),
            "left_window_residual": max_abs(left @ von @ left.T
                                             - 4.0 * local_target),
            "right_window_residual": max_abs(right @ von @ right.T
                                              - 4.0 * local_target),
            "direct_one_window_maxent": direct_data,
            "direct_one_window_forced_kernel_rank": direct_forced_rank,
            "direct_left_vs_selected_two_window": max_abs(
                direct_left - local_target
            ),
            "direct_right_vs_selected_two_window": max_abs(
                direct_right - local_target
            ),
            "direct_vs_hierarchical_frobenius": float(
                np.linalg.norm(direct - von)
            ),
        }
        print("four %-8s S=%.8f residual=%.2e V-L=%.3e" %
              (name, von_data["von_neumann_entropy"],
               von_data["constraint_residual"],
               four_rows[name]["von_vs_linear_frobenius"]))

    maximum_residual = max(
        *[
            max(row["von_neumann"]["constraint_compatibility_residual"],
                row["von_neumann"]["constraint_residual"],
                row["von_neumann"]["dual_gradient_residual"],
                row["von_neumann"]["exponential_locality_residual"],
                max(0.0, -row["von_neumann"]["support_minimum_eigenvalue"]))
            for row in two_rows.values()
        ],
        *[
            max(row["von_neumann"]["constraint_compatibility_residual"],
                row["von_neumann"]["constraint_residual"],
                row["von_neumann"]["dual_gradient_residual"],
                row["von_neumann"]["exponential_locality_residual"],
                row["reflection_residual"], row["left_window_residual"],
                row["right_window_residual"],
                row["direct_one_window_maxent"]["constraint_residual"],
                row["direct_one_window_maxent"]["dual_gradient_residual"],
                row["direct_one_window_maxent"]["exponential_locality_residual"],
                max(0.0, -row["direct_one_window_maxent"][
                    "support_minimum_eigenvalue"]),
                max(0.0, -row["von_neumann"]["support_minimum_eigenvalue"]))
            for row in four_rows.values()
        ],
    )
    entropy_dependence = max(
        row["von_vs_linear_frobenius"] for row in
        (*two_rows.values(), *four_rows.values())
    )
    decision = {
        "ordinary_tensor_cmi_is_intrinsic": False,
        "unique_von_neumann_maximum_entropy_completions_found": (
            maximum_residual < TOL
        ),
        "maximum_gate_residual": maximum_residual,
        "generalized_exponential_markov_locality_passes": all(
            row["von_neumann"]["exponential_locality_residual"] < TOL
            for row in (*two_rows.values(), *four_rows.values())
        ),
        "hierarchical_window_constraints_pass": all(
            max(row["left_window_residual"], row["right_window_residual"]) < TOL
            for row in four_rows.values()
        ),
        "direct_maxent_is_projectively_consistent": all(
            max(row["direct_left_vs_selected_two_window"],
                row["direct_right_vs_selected_two_window"]) < TOL
            for row in four_rows.values()
        ),
        "entropy_choice_changes_completion": entropy_dependence > 1e-7,
        "maximum_von_neumann_vs_linear_distance": entropy_dependence,
        "selector_derived_from_bell_causality": False,
        "fundamental_parameter_free_selection_established": False,
    }
    result = {
        "experiment": "algebraic quantum causal-Markov selector",
        "premortem_correction": (
            "ordinary conditional mutual information is unavailable because "
            "permutation histories have no derived tensor-product separator; "
            "use intrinsic maximum-entropy completion under window compressions"
        ),
        "state_definition": "rho=C/d on the forced support of each order Gram matrix",
        "selector": "maximize von Neumann entropy subject to unit diagonal and certified local window compressions",
        "markov_surrogate": "log(rho) lies in the linear span of local constraint observables",
        "two_diamond": two_rows,
        "three_diamond": four_rows,
        "decision": decision,
        "scope": (
            "finite order-Gram completion only; maximum entropy is tested as "
            "an explicit candidate axiom and is not derived from CST Bell causality"
        ),
    }
    (HERE / "quantum_causal_markov_selector.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print("=== decision ===")
    print(json.dumps(decision, indent=2))


if __name__ == "__main__":
    main()
