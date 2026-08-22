"""Search the full coherent hierarchy for a positive MPO bond <= 9.

The two-diamond Gram matrix is allowed to vary.  A rank-D factorization is
imposed on the second canonical Lehmer/MPO unfolding of the four-event matrix.
All coherent window pullbacks, unit diagonals, positivity, and reflection are
enforced simultaneously.  A numerical pass is accepted only after an
independent matrix-level audit.
"""

from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path

import numpy as np
import torch
from scipy.optimize import least_squares


HERE = Path(__file__).resolve().parent
DTYPE = torch.float64
TOL = 2e-8
BOND = int(os.environ.get("CST_MPO_BOND", "9"))
ATTEMPTS = int(os.environ.get("CST_MPO_ATTEMPTS", "2"))
SEED_LIST = [int(item) for item in os.environ.get(
    "CST_MPO_SEEDS", ",".join(str(seed) for seed in range(ATTEMPTS))
).split(",") if item]
SEEDS_EXPLICIT = "CST_MPO_SEEDS" in os.environ
ENFORCE_PSD = os.environ.get("CST_MPO_ENFORCE_PSD", "1") != "0"
SYM_BOND_OVERRIDE = os.environ.get("CST_MPO_SYM_BOND")
SECTOR_LIST = [item for item in os.environ.get(
    "CST_MPO_SECTORS", "positive,negative"
).split(",") if item]


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def max_abs(value):
    return float(np.max(np.abs(value)))


def unfolding_from_original(comb, matrix, permutations):
    coded, dimensions = comb.coded_matrix(matrix, permutations)
    assert dimensions == (2, 3, 4)
    tensor = coded.reshape(6, 4, 6, 4).transpose(0, 2, 1, 3)
    return tensor.reshape(36, 16)


def factors_from_matrix(comb, matrix, permutations, bond):
    unfolding = unfolding_from_original(comb, matrix, permutations)
    left, singular, right = np.linalg.svd(unfolding, full_matrices=False)
    root = np.sqrt(singular[:bond])
    return left[:, :bond] * root, right[:bond].T * root


def parity_bases(dimension):
    symmetric = []
    antisymmetric = []
    for row in range(dimension):
        unit = np.zeros((dimension, dimension))
        unit[row, row] = 1.0
        symmetric.append(unit.reshape(-1))
        for col in range(row + 1, dimension):
            sym = np.zeros((dimension, dimension))
            sym[row, col] = sym[col, row] = 1.0 / np.sqrt(2.0)
            symmetric.append(sym.reshape(-1))
            anti = np.zeros((dimension, dimension))
            anti[row, col] = 1.0 / np.sqrt(2.0)
            anti[col, row] = -1.0 / np.sqrt(2.0)
            antisymmetric.append(anti.reshape(-1))
    return np.column_stack(symmetric), np.column_stack(antisymmetric)


class Model:
    def __init__(self, two, three, comb, target, initial, seed):
        order4, _dimensions = comb.code_order(three.PERMS4)
        inverse4 = np.argsort(order4)
        self.inverse4 = torch.tensor(inverse4, dtype=torch.long)
        self.left = torch.tensor(
            three.restriction_map(two, (0, 1, 2)), dtype=DTYPE
        )
        self.right = torch.tensor(
            three.restriction_map(two, (1, 2, 3)), dtype=DTYPE
        )
        self.m_left = torch.tensor(two.M_LEFT, dtype=DTYPE)
        self.m_right = torch.tensor(two.M_RIGHT, dtype=DTYPE)
        self.target = torch.tensor(target, dtype=DTYPE)
        self.reflection = torch.tensor(three.order_reflection(), dtype=DTYPE)
        unfolding = unfolding_from_original(comb, initial, three.PERMS4)
        prefix_sym, prefix_anti = parity_bases(6)
        suffix_sym, suffix_anti = parity_bases(4)
        sym_block = prefix_sym.T @ unfolding @ suffix_sym
        anti_block = prefix_anti.T @ unfolding @ suffix_anti
        sym_left, sym_singular, sym_right = np.linalg.svd(
            sym_block, full_matrices=False
        )
        anti_left, anti_singular, anti_right = np.linalg.svd(
            anti_block, full_matrices=False
        )
        ordering = sorted(
            [(value, "s") for value in sym_singular]
            + [(value, "a") for value in anti_singular],
            reverse=True,
        )[:BOND]
        self.sym_bond = (
            int(SYM_BOND_OVERRIDE) if SYM_BOND_OVERRIDE is not None
            else sum(kind == "s" for _value, kind in ordering)
        )
        self.anti_bond = BOND - self.sym_bond
        if not (0 <= self.sym_bond <= len(sym_singular)
                and 0 <= self.anti_bond <= len(anti_singular)):
            raise ValueError("requested parity split exceeds block dimensions")
        sym_root = np.sqrt(sym_singular[:self.sym_bond])
        anti_root = np.sqrt(anti_singular[:self.anti_bond])
        sym_first = sym_left[:, :self.sym_bond] * sym_root
        sym_second = sym_right[:self.sym_bond].T * sym_root
        anti_first = anti_left[:, :self.anti_bond] * anti_root
        anti_second = anti_right[:self.anti_bond].T * anti_root
        generator = np.random.default_rng(seed)
        if seed:
            sym_first += 0.01 * generator.normal(size=sym_first.shape)
            sym_second += 0.01 * generator.normal(size=sym_second.shape)
            anti_first += 0.01 * generator.normal(size=anti_first.shape)
            anti_second += 0.01 * generator.normal(size=anti_second.shape)
        self.prefix_sym = torch.tensor(prefix_sym, dtype=DTYPE)
        self.prefix_anti = torch.tensor(prefix_anti, dtype=DTYPE)
        self.suffix_sym = torch.tensor(suffix_sym, dtype=DTYPE)
        self.suffix_anti = torch.tensor(suffix_anti, dtype=DTYPE)
        self.sym_first = torch.nn.Parameter(torch.tensor(
            np.ascontiguousarray(sym_first), dtype=DTYPE
        ))
        self.sym_second = torch.nn.Parameter(torch.tensor(
            np.ascontiguousarray(sym_second), dtype=DTYPE
        ))
        self.anti_first = torch.nn.Parameter(torch.tensor(
            np.ascontiguousarray(anti_first), dtype=DTYPE
        ))
        self.anti_second = torch.nn.Parameter(torch.tensor(
            np.ascontiguousarray(anti_second), dtype=DTYPE
        ))

    def parameters(self):
        return (self.sym_first, self.sym_second,
                self.anti_first, self.anti_second)

    def matrices(self):
        sym_block = self.sym_first @ self.sym_second.T
        anti_block = self.anti_first @ self.anti_second.T
        unfolding = (self.prefix_sym @ sym_block @ self.suffix_sym.T
                     + self.prefix_anti @ anti_block @ self.suffix_anti.T)
        coded = unfolding.reshape(6, 6, 4, 4).permute(0, 2, 1, 3)
        coded = coded.reshape(24, 24)
        raw = coded[self.inverse4][:, self.inverse4]
        matrix = raw
        c3_left = self.left @ matrix @ self.left.T / 4.0
        c3_right = self.right @ matrix @ self.right.T / 4.0
        return unfolding, raw, matrix, c3_left, c3_right

    def residual_terms(self):
        _unfolding, raw, matrix, c3_left, c3_right = self.matrices()
        eigenvalues = torch.linalg.eigvalsh(matrix)
        terms = {
            "c4_diagonal": torch.diagonal(matrix) - 1.0,
            "two_window_agreement": c3_left - c3_right,
            "c3_diagonal": torch.diagonal(c3_left) - 1.0,
            "left_local": self.m_left @ c3_left @ self.m_left.T
                          - 3.0 * self.target,
            "right_local": self.m_right @ c3_left @ self.m_right.T
                           - 3.0 * self.target,
            "reflection": self.reflection @ matrix @ self.reflection.T - matrix,
            "negative_eigenvalues": torch.minimum(
                eigenvalues + 1e-10, torch.zeros_like(eigenvalues)
            ),
        }
        return terms

    def loss(self, include_gauge=False):
        terms = self.residual_terms()
        total = torch.zeros((), dtype=DTYPE)
        for name, value in terms.items():
            if name == "negative_eigenvalues" and not ENFORCE_PSD:
                continue
            weight = 20.0 if name == "negative_eigenvalues" else 1.0
            total = total + weight * torch.sum(value * value)
        # Fix the U,V gauge softly without changing the represented unfolding.
        if include_gauge:
            sym_gauge = (self.sym_first.T @ self.sym_first
                         - self.sym_second.T @ self.sym_second)
            anti_gauge = (self.anti_first.T @ self.anti_first
                          - self.anti_second.T @ self.anti_second)
            total = total + 1e-5 * (
                torch.sum(sym_gauge * sym_gauge)
                + torch.sum(anti_gauge * anti_gauge)
            )
        return total


def optimize_model(model, adam_steps=2800):
    optimizer = torch.optim.Adam(model.parameters(), lr=0.015)
    for step in range(adam_steps):
        optimizer.zero_grad()
        loss = model.loss()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 10.0)
        optimizer.step()
        if step in (1800, 2400):
            for group in optimizer.param_groups:
                group["lr"] *= 0.25
    optimizer = torch.optim.LBFGS(
        model.parameters(), lr=0.2, max_iter=180,
        tolerance_grad=1e-13, tolerance_change=1e-15,
        line_search_fn=None,
    )

    def closure():
        optimizer.zero_grad()
        loss = model.loss()
        loss.backward()
        return loss

    optimizer.step(closure)


def refine_physical_constraints(model):
    # Rebuild LBFGS between polishing passes: its finite memory can otherwise
    # declare convergence on one residual component while the maximum-norm
    # audit is still just above the certificate threshold.
    for learning_rate in (0.5, 0.2, 0.1, 0.05):
        optimizer = torch.optim.LBFGS(
            model.parameters(), lr=learning_rate, max_iter=500,
            tolerance_grad=1e-15, tolerance_change=1e-18,
            line_search_fn="strong_wolfe",
        )

        def closure():
            optimizer.zero_grad()
            loss = model.loss(include_gauge=False)
            loss.backward()
            return loss

        optimizer.step(closure)


def refine_equalities_scipy(model):
    """Polish an interior-PSD near-solution without an eigenvalue surrogate."""
    parameters = model.parameters()
    shapes = [tuple(parameter.shape) for parameter in parameters]
    sizes = [parameter.numel() for parameter in parameters]

    def unpack(vector):
        offset = 0
        with torch.no_grad():
            for parameter, shape, size in zip(parameters, shapes, sizes):
                value = vector[offset:offset + size].reshape(shape)
                parameter.copy_(torch.tensor(value, dtype=DTYPE))
                offset += size

    def residual(vector):
        unpack(vector)
        with torch.no_grad():
            terms = model.residual_terms()
            # Positivity is audited afterwards.  This polish is invoked only
            # when the candidate has a >0.1 eigenvalue margin.
            physical = [
                value.detach().numpy().reshape(-1)
                for name, value in terms.items()
                if name != "negative_eigenvalues"
            ]
        return np.concatenate(physical)

    initial = np.concatenate([
        parameter.detach().numpy().reshape(-1) for parameter in parameters
    ])
    result = least_squares(
        residual, initial, method="trf", jac="2-point", x_scale="jac",
        ftol=1e-14, xtol=1e-14, gtol=1e-14, max_nfev=1200,
    )
    unpack(result.x)
    return {
        "success": bool(result.success),
        "status": int(result.status),
        "nfev": int(result.nfev),
        "cost": float(result.cost),
        "optimality": float(result.optimality),
    }


def audit(model, two, three, comb):
    with torch.no_grad():
        unfolding, raw, matrix, c3_left, c3_right = model.matrices()
    unfolding = unfolding.numpy()
    raw = raw.numpy()
    matrix = matrix.numpy()
    c3_left = c3_left.numpy()
    c3_right = c3_right.numpy()
    singular = np.linalg.svd(unfolding, compute_uv=False)
    c3_coded, dims3 = comb.coded_matrix(c3_left, two.PERMS)
    c4_coded, dims4 = comb.coded_matrix(matrix, three.PERMS4)
    ranks3 = comb.mpo_ranks(c3_coded, dims3)
    ranks4 = comb.mpo_ranks(c4_coded, dims4)
    residuals = {
        "antisymmetry_residual": max_abs(raw - raw.T),
        "c4_diagonal_residual": max_abs(np.diag(matrix) - 1.0),
        "two_window_agreement_residual": max_abs(c3_left - c3_right),
        "c3_diagonal_residual": max_abs(np.diag(c3_left) - 1.0),
        "left_local_residual": max_abs(
            two.M_LEFT @ c3_left @ two.M_LEFT.T - 3.0 * model.target.numpy()
        ),
        "right_local_residual": max_abs(
            two.M_RIGHT @ c3_left @ two.M_RIGHT.T - 3.0 * model.target.numpy()
        ),
        "reflection_residual": max_abs(
            three.order_reflection() @ matrix @ three.order_reflection().T
            - matrix
        ),
        "c4_minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(matrix))),
        "c3_minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(c3_left))),
        "unfolding_rank": int(np.sum(singular > 1e-8)),
        "largest_discarded_singular_value": float(
            singular[BOND] if len(singular) > BOND else 0.0
        ),
        "c3_mpo_ranks": ranks3,
        "c4_mpo_ranks": ranks4,
        "loss": float(model.loss().detach().numpy()),
    }
    equality_gate = max(
        residuals["antisymmetry_residual"],
        residuals["c4_diagonal_residual"],
        residuals["two_window_agreement_residual"],
        residuals["c3_diagonal_residual"],
        residuals["left_local_residual"],
        residuals["right_local_residual"],
        residuals["reflection_residual"],
        residuals["largest_discarded_singular_value"],
    )
    gate = max(
        equality_gate,
        max(0.0, -residuals["c4_minimum_eigenvalue"]),
        max(0.0, -residuals["c3_minimum_eigenvalue"]),
    )
    residuals["maximum_equality_residual"] = equality_gate
    residuals["maximum_gate_residual"] = gate
    acceptance_gate = gate if ENFORCE_PSD else equality_gate
    residuals["pass"] = bool(acceptance_gate < TOL and ranks4[-1] <= BOND)
    return residuals, matrix, c3_left


def main():
    torch.set_num_threads(1)
    two = load("bond_two", "overlapping_diamond_decoherence_sewing.py")
    three = load("bond_three", "three_diamond_decoherence_associativity.py")
    comb = load("bond_comb", "finite_memory_comb_realization.py")
    left = three.restriction_map(two, (0, 1, 2))
    right = three.restriction_map(two, (1, 2, 3))
    sectors = {
        "positive": (np.asarray(((1.0, 1.0), (1.0, 1.0))), two.C_POSITIVE),
        "negative": (np.asarray(((1.0, -0.5), (-0.5, 1.0))),
                     two.C_NEGATIVE),
    }
    sectors = {name: sectors[name] for name in SECTOR_LIST}
    result_rows = {}
    certificates = {}
    best_candidates = {}
    for name, (target, initial_c3) in sectors.items():
        initial_c4, *_rest = three.reduced_dykstra_extension(
            left, right, initial_c3
        )
        attempts = []
        best = None
        best_payload = None
        for seed in SEED_LIST:
            model = Model(two, three, comb, target, initial_c4, seed)
            initial_audit, matrix, c3 = audit(model, two, three, comb)
            print("%-8s seed=%d initial=%.3e minEig=% .3e split=%d+%d" %
                  (name, seed, initial_audit["maximum_gate_residual"],
                   initial_audit["c4_minimum_eigenvalue"],
                   model.sym_bond, model.anti_bond), flush=True)
            # A known feasible SVD initialization is itself the strongest
            # certificate.  Do not let a first-order optimizer step away from
            # a boundary solution merely because its PSD kernel is numerical.
            if initial_audit["pass"]:
                audit_row = initial_audit
            else:
                optimize_model(model)
                audit_row, matrix, c3 = audit(model, two, three, comb)
                if ((audit_row["c4_minimum_eigenvalue"] > 0.1 or not ENFORCE_PSD)
                        and audit_row["maximum_equality_residual"] < 1e-3):
                    refine_physical_constraints(model)
                    audit_row, matrix, c3 = audit(model, two, three, comb)
                scipy_threshold = 1e-3 if not ENFORCE_PSD else 1e-6
                if ((audit_row["c4_minimum_eigenvalue"] > 0.1 or not ENFORCE_PSD)
                        and audit_row["maximum_equality_residual"]
                        < scipy_threshold):
                    audit_row["scipy_polish"] = refine_equalities_scipy(model)
                    polish_metadata = audit_row["scipy_polish"]
                    audit_row, matrix, c3 = audit(model, two, three, comb)
                    audit_row["scipy_polish"] = polish_metadata
            audit_row["initial_maximum_gate_residual"] = initial_audit[
                "maximum_gate_residual"
            ]
            audit_row["parity_bond_split"] = [
                model.sym_bond, model.anti_bond
            ]
            audit_row["seed"] = seed
            attempts.append(audit_row)
            print("%-8s seed=%d gate=%.3e minEig=% .3e ranks=%s" %
                  (name, seed, audit_row["maximum_gate_residual"],
                   audit_row["c4_minimum_eigenvalue"],
                   audit_row["c4_mpo_ranks"]), flush=True)
            if best is None or audit_row["maximum_gate_residual"] < best:
                best = audit_row["maximum_gate_residual"]
                best_payload = (audit_row, matrix, c3)
        result_rows[name] = {
            "attempts": attempts,
            "best": best_payload[0],
        }
        best_candidates[name] = {
            "c4": best_payload[1],
            "c3": best_payload[2],
        }
        if best_payload[0]["pass"]:
            certificates[name] = {
                "c4": best_payload[1],
                "c3": best_payload[2],
            }

    decision = {
        "target_bond": BOND,
        "positive_target_bond_completion_found": (
            result_rows.get("positive", {}).get("best", {}).get("pass")
        ),
        "negative_target_bond_completion_found": (
            result_rows.get("negative", {}).get("best", {}).get("pass")
        ),
        "full_quantum_target_bond_completion_found": (
            set(result_rows) == {"positive", "negative"}
            and all(row["best"]["pass"] for row in result_rows.values())
        ),
        "failure_is_a_no_go": False,
    }
    result = {
        "experiment": "coherent positive MPO bond-9 completion search",
        "parameterization": (
            "rank-9 factorization of the second canonical Lehmer unfolding; "
            "two-diamond matrix varies inside the full coherent affine cone"
        ),
        "acceptance": (
            "independent positivity, symmetry, diagonal, local-window, "
            "reflection and singular-rank residuals below 2e-8"
        ),
        "positivity_enforced": ENFORCE_PSD,
        "rows": result_rows,
        "decision": decision,
        "scope": (
            "constructive nonconvex search; a pass is an explicit certificate, "
            "while failure of all starts is not a mathematical impossibility proof"
        ),
    }
    run_suffix = "" if set(SECTOR_LIST) == {"positive", "negative"} else (
        "_" + "_".join(SECTOR_LIST)
    )
    if SEEDS_EXPLICIT:
        run_suffix += "_seeds_" + "_".join(str(seed) for seed in SEED_LIST)
    if not ENFORCE_PSD:
        run_suffix += "_affine"
    if SYM_BOND_OVERRIDE is not None:
        run_suffix += f"_split_{SYM_BOND_OVERRIDE}_{BOND-int(SYM_BOND_OVERRIDE)}"
    (HERE / f"coherent_mpo_bond{BOND}{run_suffix}_search.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    if certificates:
        arrays = {}
        for name, payload in certificates.items():
            arrays[name + "_c4"] = payload["c4"]
            arrays[name + "_c3"] = payload["c3"]
        np.savez(
            HERE / f"coherent_mpo_bond{BOND}{run_suffix}_certificate.npz",
            **arrays,
        )
    candidate_arrays = {}
    for name, payload in best_candidates.items():
        candidate_arrays[name + "_c4"] = payload["c4"]
        candidate_arrays[name + "_c3"] = payload["c3"]
    np.savez(
        HERE / f"coherent_mpo_bond{BOND}{run_suffix}_best_candidates.npz",
        **candidate_arrays,
    )
    print("=== decision ===")
    print(json.dumps(decision, indent=2))


if __name__ == "__main__":
    main()
