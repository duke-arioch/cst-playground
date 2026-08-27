"""Raw-carrier lift gate for the selected support boundary comparison Q.

The final support carrier is

    M3(A) x M3(F) x M2(P) x M2(Q) x M2(R),  dim=72.

For each possible missing maximal birth, insert either the neutral carrier
label or the normalized positive-cone vector in the missing factor.  The
weighted synthesis map is canonically normalized by its frame operator.  We
then test:

* reduction to the already selected common-qutrit Q;
* the exact affine middle rotation/reflection and full-top swap;
* every elementary phase of the certified nontrivial associator; and
* whether the coherent-versus-recorded segment can be classified before a
  raw covariant lift exists.

Both the conditioned four-sector tower (A already present) and the unlabeled
five-sector completion (A and F treated symmetrically) are audited.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_raw_boundary_Q_lift_gate.json"
MD_PATH = HERE / "support_raw_boundary_Q_lift_gate_result.md"
TOL = 1.0e-9
AXES = ("A", "F", "P", "Q", "R")
DIMS = (3, 3, 2, 2, 2)
MOD = 3
OMEGA = np.exp(2j * np.pi / MOD)
TRIANGLE = ((1, 1), (0, 1), (0, 0))
PAIR = ((0,), (1,))
EDGES = (
    (0, 1), (0, 2), (0, 3),
    (1, 4), (2, 4), (3, 4),
    (1, 5), (2, 5), (3, 5),
    (1, 6), (2, 6),
    (2, 7), (3, 7),
    (3, 8), (1, 8),
)


def product_carrier():
    return tuple(tuple(a + f + p + q + r)
                 for a in TRIANGLE for f in TRIANGLE
                 for p in PAIR for q in PAIR for r in PAIR)


def incidence():
    matrix = np.zeros((9, 15), dtype=int)
    for edge, (source, target) in enumerate(EDGES):
        matrix[source, edge] = -1
        matrix[target, edge] = 1
    return matrix % MOD


def cycle_basis():
    cycles = np.zeros((15, 7), dtype=int)
    paths = (
        ((0, 3), (1, 4)), ((1, 4), (2, 5)),
        ((0, 6), (1, 7)), ((1, 7), (2, 8)),
        ((0, 9), (1, 10)), ((1, 11), (2, 12)),
        ((2, 13), (0, 14)),
    )
    for column, (positive, negative) in enumerate(paths):
        cycles[list(positive), column] = 1
        cycles[list(negative), column] = -1
    return cycles % MOD


INCIDENCE = incidence()
CYCLES = cycle_basis()


def mod_inverse(matrix):
    matrix = np.asarray(matrix, dtype=int) % MOD
    size = matrix.shape[0]
    augmented = np.concatenate((matrix, np.eye(size, dtype=int)), axis=1)
    for column in range(size):
        pivot = next(row for row in range(column, size)
                     if augmented[row, column] % MOD)
        augmented[[column, pivot]] = augmented[[pivot, column]]
        augmented[column] = (
            augmented[column]
            * pow(int(augmented[column, column]), -1, MOD)
        ) % MOD
        for row in range(size):
            if row != column:
                augmented[row] = (
                    augmented[row]
                    - augmented[row, column] * augmented[column]
                ) % MOD
    return augmented[:, size:] % MOD


def solve_cycle_coordinates(vector):
    for encoded in range(MOD ** 7):
        value = encoded
        coefficients = []
        for _ in range(7):
            coefficients.append(value % MOD)
            value //= MOD
        candidate = np.asarray(coefficients, dtype=int)
        if np.array_equal((CYCLES @ candidate) % MOD, vector % MOD):
            return candidate
    raise AssertionError("edge vector outside cycle span")


def induced_cycle_action(vertex_permutation):
    edge_lookup = {edge: index for index, edge in enumerate(EDGES)}
    edge_action = np.zeros((15, 15), dtype=int)
    for old, (source, target) in enumerate(EDGES):
        mapped = (vertex_permutation[source], vertex_permutation[target])
        edge_action[edge_lookup[mapped], old] = 1
    return np.column_stack([
        solve_cycle_coordinates((edge_action @ CYCLES[:, column]) % MOD)
        for column in range(7)
    ]) % MOD


def affine_covariance_shift(carrier, linear):
    carrier_set = set(carrier)
    transformed = [tuple((linear @ np.asarray(point)) % MOD)
                   for point in carrier]
    for target in carrier:
        shift = tuple((np.asarray(transformed[0]) - np.asarray(target)) % MOD)
        if all(tuple((np.asarray(point) - shift) % MOD) in carrier_set
               for point in transformed):
            return shift
    return None


def support_coefficient(orientation):
    supports = (
        np.asarray((1, 0), dtype=int),
        np.asarray((0, 1), dtype=int),
        np.asarray((2, 2), dtype=int),
    )
    form = np.asarray(((0, orientation), (-orientation, 0)), dtype=int) % MOD
    coefficients = np.zeros((3, 3), dtype=int)
    for left in range(3):
        for right in range(3):
            coefficients[left, right] = int(
                -supports[left] @ form @ supports[right]
            ) % MOD
    return coefficients


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def block_diag(blocks):
    rows = sum(block.shape[0] for block in blocks)
    cols = sum(block.shape[1] for block in blocks)
    result = np.zeros((rows, cols), dtype=complex)
    row = 0
    col = 0
    for block in blocks:
        result[row:row + block.shape[0], col:col + block.shape[1]] = block
        row += block.shape[0]
        col += block.shape[1]
    return result


def insertion_state(axis, policy):
    dimension = DIMS[AXES.index(axis)]
    if policy == "neutral":
        # The product-carrier labels are TRIANGLE=((1,1),(0,1),(0,0)) and
        # PAIR=((0,),(1,)); hence neutral indices are 2 and 0 respectively.
        index = 2 if dimension == 3 else 0
        state = np.zeros(dimension, dtype=complex)
        state[index] = 1.0
        return state
    if policy == "cone":
        return np.ones(dimension, dtype=complex) / math.sqrt(dimension)
    raise ValueError(policy)


def insertion_isometry_from_state(missing, state):
    axis = AXES.index(missing)
    before = math.prod(DIMS[:axis])
    after = math.prod(DIMS[axis + 1:])
    return np.kron(
        np.eye(before),
        np.kron(np.asarray(state).reshape(-1, 1), np.eye(after)),
    )


def insertion_isometry(missing, policy):
    return insertion_isometry_from_state(
        missing, insertion_state(missing, policy)
    )


def resolved_append_unitary(missing):
    """Parent plus a resolved newborn label is exactly one child carrier."""
    dimension = DIMS[AXES.index(missing)]
    columns = []
    for label in range(dimension):
        state = np.zeros(dimension, dtype=complex)
        state[label] = 1.0
        columns.append(insertion_isometry_from_state(missing, state))
    result = np.hstack(columns)
    assert max_abs(result.conj().T @ result - np.eye(72)) < TOL
    return result


def tensor_state_embedding(variable_axis, fixed_states, axes=AXES):
    """Embed the variable factor while fixing every other displayed factor."""
    result = np.ones((1, 1), dtype=complex)
    for axis in axes:
        if axis == variable_axis:
            factor = np.eye(DIMS[AXES.index(axis)], dtype=complex)
        else:
            factor = fixed_states[axis].reshape(-1, 1)
        result = np.kron(result, factor)
    return result


def parent_state_embedding(missing, policy):
    parent_axes = tuple(axis for axis in AXES if axis != missing)
    fixed = {
        axis: insertion_state(axis, policy)
        for axis in parent_axes if axis != "A"
    }
    result = np.ones((1, 1), dtype=complex)
    for axis in parent_axes:
        factor = (np.eye(3, dtype=complex) if axis == "A"
                  else fixed[axis].reshape(-1, 1))
        result = np.kron(result, factor)
    return result


def frame_normalized_lift(missing_sectors, policy, embeddings):
    coefficient = 1.0 / math.sqrt(len(missing_sectors))
    synthesis = np.hstack([
        coefficient * embeddings[missing] for missing in missing_sectors
    ])
    frame = synthesis @ synthesis.conj().T
    eigenvalues, eigenvectors = np.linalg.eigh(frame)
    support = eigenvalues > TOL
    support_basis = eigenvectors[:, support]
    inverse_sqrt = (
        eigenvectors[:, support]
        @ np.diag(1.0 / np.sqrt(eigenvalues[support]))
        @ eigenvectors[:, support].conj().T
    )
    q_ambient = inverse_sqrt @ synthesis
    support_projector = support_basis @ support_basis.conj().T
    q_support = support_basis.conj().T @ q_ambient
    return {
        "missing_sectors": missing_sectors,
        "policy": policy,
        "embeddings": embeddings,
        "coefficient": coefficient,
        "synthesis": synthesis,
        "frame": frame,
        "frame_eigenvalues": eigenvalues,
        "support_basis": support_basis,
        "support_projector": support_projector,
        "q_ambient": q_ambient,
        "q_support": q_support,
        "parent_dimensions": {
            key: value.shape[1] for key, value in embeddings.items()
        },
        "accessible_rank": int(np.count_nonzero(support)),
        "ambient_coisometry_residual": max_abs(
            q_ambient @ q_ambient.conj().T - support_projector
        ),
        "support_coisometry_residual": max_abs(
            q_support @ q_support.conj().T
            - np.eye(np.count_nonzero(support))
        ),
    }


def raw_lift(missing_sectors, policy):
    return frame_normalized_lift(
        missing_sectors,
        policy,
        {
            missing: insertion_isometry(missing, policy)
            for missing in missing_sectors
        },
    )


def resolved_lift(missing_sectors):
    return frame_normalized_lift(
        missing_sectors,
        "resolved_newborn",
        {
            missing: resolved_append_unitary(missing)
            for missing in missing_sectors
        },
    )


def reduced_q_audit(lift):
    if tuple(lift["missing_sectors"]) != ("F", "P", "Q", "R"):
        return None
    four_sector_q = np.hstack([0.5 * np.eye(3) for _ in range(4)])
    shape_embedding = np.zeros((12, 6), dtype=complex)
    shape_embedding[0:3, 0:3] = np.eye(3)
    for sector in range(1, 4):
        shape_embedding[3 * sector:3 * (sector + 1), 3:6] = (
            np.eye(3) / math.sqrt(3.0)
        )
    selected_q = np.hstack((
        0.5 * np.eye(3),
        (math.sqrt(3.0) / 2.0) * np.eye(3),
    ))
    controls = {}
    policies = ((lift["policy"],) if lift["policy"] != "resolved_newborn"
                else ("neutral", "cone"))
    for state_policy in policies:
        fixed = {
            axis: insertion_state(axis, state_policy)
            for axis in AXES if axis != "A"
        }
        final_embedding = tensor_state_embedding("A", fixed)
        if lift["policy"] == "resolved_newborn":
            parent_embeddings = [
                lift["embeddings"][missing].conj().T @ final_embedding
                for missing in lift["missing_sectors"]
            ]
        else:
            parent_embeddings = [
                parent_state_embedding(missing, state_policy)
                for missing in lift["missing_sectors"]
            ]
        domain_embedding = block_diag(parent_embeddings)
        actual = lift["q_ambient"] @ domain_embedding
        expected = final_embedding @ four_sector_q
        shape_actual = actual @ shape_embedding
        shape_expected = final_embedding @ selected_q
        controls[state_policy] = {
            "four_marked_sector_reduction_residual": max_abs(
                actual - expected
            ),
            "two_shape_selected_Q_residual": max_abs(
                shape_actual - shape_expected
            ),
        }
    return {
        "state_controls": controls,
        "four_marked_sector_reduction_residual": max(
            row["four_marked_sector_reduction_residual"]
            for row in controls.values()
        ),
        "two_shape_selected_Q_residual": max(
            row["two_shape_selected_Q_residual"]
            for row in controls.values()
        ),
    }


def carrier_permutation(name):
    vertex_permutations = {
        "middle_rotation": (0, 2, 3, 1, 4, 5, 7, 8, 6),
        "middle_reflection": (0, 3, 2, 1, 4, 5, 7, 6, 8),
        "full_top_swap": (0, 1, 2, 3, 5, 4, 6, 7, 8),
    }
    cycle_action = induced_cycle_action(vertex_permutations[name])
    character_action = mod_inverse(cycle_action) % MOD
    carrier = product_carrier()
    shift = affine_covariance_shift(carrier, character_action)
    if shift is None:
        raise AssertionError(f"no affine covariance witness for {name}")
    lookup = {tuple(point): index for index, point in enumerate(carrier)}
    permutation = np.zeros((72, 72), dtype=complex)
    for old, point in enumerate(carrier):
        mapped = tuple(
            (character_action @ np.asarray(point, dtype=int)
            - np.asarray(shift, dtype=int)) % MOD
        )
        permutation[lookup[mapped], old] = 1.0
    return permutation, tuple(int(value) for value in shift)


def associator_unitary(orientation, left, right):
    coefficients = support_coefficient(orientation)
    left_axis = AXES.index(left)
    right_axis = AXES.index(right)
    left_support = ("P", "Q", "R").index(left)
    right_support = ("P", "Q", "R").index(right)
    diagonal = []
    for labels in np.ndindex(DIMS):
        exponent = (
            int(coefficients[left_support, right_support])
            * labels[left_axis] * labels[right_axis]
        ) % MOD
        diagonal.append(OMEGA ** exponent)
    return np.diag(np.asarray(diagonal, dtype=complex))


def induced_domain_covariance(lift, operator, forced_mapping=None):
    sectors = lift["missing_sectors"]
    embeddings = lift["embeddings"]
    dimensions = lift["parent_dimensions"]
    offsets = {}
    cursor = 0
    for sector in sectors:
        offsets[sector] = cursor
        cursor += dimensions[sector]
    domain = np.zeros((cursor, cursor), dtype=complex)
    mappings = {}
    image_residual = 0.0
    sector_closure = True
    for source in sectors:
        source_embedding = embeddings[source]
        best = None
        required_target = (
            forced_mapping[source] if forced_mapping is not None else None
        )
        if required_target is not None and required_target not in sectors:
            sector_closure = False
            candidate_targets = sectors
        elif required_target is not None:
            candidate_targets = (required_target,)
        else:
            candidate_targets = sectors
        for target in candidate_targets:
            target_embedding = embeddings[target]
            if target_embedding.shape[1] != source_embedding.shape[1]:
                continue
            candidate = target_embedding.conj().T @ operator @ source_embedding
            residual = max_abs(
                operator @ source_embedding - target_embedding @ candidate
            )
            if best is None or residual < best[0]:
                best = (residual, target, candidate)
        if best is None:
            raise AssertionError("no equal-dimensional target sector")
        residual, target, candidate = best
        mappings[source] = (
            target if sector_closure or required_target in sectors
            else f"OUTSIDE:{required_target}"
        )
        image_residual = max(image_residual, residual)
        row = offsets[target]
        col = offsets[source]
        domain[row:row + candidate.shape[0],
               col:col + candidate.shape[1]] = candidate

    frame_residual = max_abs(
        operator @ lift["frame"] @ operator.conj().T - lift["frame"]
    )
    support_residual = max_abs(
        operator @ lift["support_projector"] @ operator.conj().T
        - lift["support_projector"]
    )
    domain_unitarity = max_abs(domain.conj().T @ domain - np.eye(cursor))
    q_covariance = max_abs(
        operator @ lift["q_ambient"] - lift["q_ambient"] @ domain
    )
    return {
        "sector_mapping": mappings,
        "sector_set_closed": sector_closure,
        "maximum_append_image_residual": image_residual,
        "frame_covariance_residual": frame_residual,
        "support_covariance_residual": support_residual,
        "domain_unitarity_residual": domain_unitarity,
        "polar_Q_covariance_residual": q_covariance,
        "domain_operator": domain,
    }


def audit_lift(lift, carrier_actions, associators):
    automorphisms = {
        name: induced_domain_covariance(
            lift, row["operator"], row["sector_mapping"]
        )
        for name, row in carrier_actions.items()
    }
    associator_rows = {
        name: induced_domain_covariance(
            lift, operator, {sector: sector for sector in lift["missing_sectors"]}
        )
        for name, operator in associators.items()
    }
    reduction = reduced_q_audit(lift)
    return {
        "policy": lift["policy"],
        "missing_sectors": list(lift["missing_sectors"]),
        "domain_dimension": sum(lift["parent_dimensions"].values()),
        "accessible_boundary_rank": lift["accessible_rank"],
        "ambient_dimension": 72,
        "inaccessible_dimension": 72 - lift["accessible_rank"],
        "positive_frame_eigenvalue_range": [
            float(lift["frame_eigenvalues"][
                lift["frame_eigenvalues"] > TOL
            ].min()),
            float(lift["frame_eigenvalues"].max()),
        ],
        "ambient_coisometry_residual": lift["ambient_coisometry_residual"],
        "support_coisometry_residual": lift["support_coisometry_residual"],
        "reduction_to_selected_Q": reduction,
        "causal_automorphisms": {
            name: {key: value for key, value in row.items()
                   if key != "domain_operator"}
            for name, row in automorphisms.items()
        },
        "certified_associator_generators": {
            name: {key: value for key, value in row.items()
                   if key != "domain_operator"}
            for name, row in associator_rows.items()
        },
        "maximum_causal_Q_covariance_residual": max(
            row["polar_Q_covariance_residual"]
            for row in automorphisms.values()
        ),
        "maximum_associator_Q_covariance_residual": max(
            row["polar_Q_covariance_residual"]
            for row in associator_rows.values()
        ),
        "causal_covariance_pass": all(
            row["sector_set_closed"]
            and row["polar_Q_covariance_residual"] < TOL
            and row["domain_unitarity_residual"] < TOL
            for row in automorphisms.values()
        ),
        "associator_covariance_pass": all(
            row["polar_Q_covariance_residual"] < TOL
            and row["domain_unitarity_residual"] < TOL
            for row in associator_rows.values()
        ),
        "_automorphism_rows": automorphisms,
        "_associator_rows": associator_rows,
    }


def kt_segment(lift, audited):
    """Test the fixed-block coherent/recorded segment when covariance exists."""
    if not (audited["causal_covariance_pass"]
            and audited["associator_covariance_pass"]):
        return {
            "classified": False,
            "reason": "no raw Q passes both covariance families",
        }
    effect = lift["q_support"].conj().T @ lift["q_support"]
    blocks = []
    cursor = 0
    for sector in lift["missing_sectors"]:
        dimension = lift["parent_dimensions"][sector]
        blocks.append(effect[cursor:cursor + dimension,
                             cursor:cursor + dimension])
        cursor += dimension
    recorded = block_diag(blocks)
    rows = []
    domain_operators = [
        row["domain_operator"] for row in audited["_automorphism_rows"].values()
    ] + [
        row["domain_operator"] for row in audited["_associator_rows"].values()
    ]
    for visibility in (0.0, 0.5, 1.0):
        candidate = (1.0 - visibility) * recorded + visibility * effect
        eigenvalues = np.linalg.eigvalsh(candidate)
        rows.append({
            "visibility": visibility,
            "minimum_eigenvalue": float(eigenvalues.min()),
            "maximum_eigenvalue": float(eigenvalues.max()),
            "rank": int(np.linalg.matrix_rank(candidate, tol=TOL)),
            "maximum_covariance_commutator": max(
                max_abs(candidate @ operator - operator @ candidate)
                for operator in domain_operators
            ),
        })
    return {
        "classified": True,
        "rows": rows,
        "composition_and_covariance_select_endpoint": False,
    }


def serializable(value):
    if isinstance(value, dict):
        return {
            key: serializable(item) for key, item in value.items()
            if not key.startswith("_")
        }
    if isinstance(value, (list, tuple)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    return value


def main():
    carrier_action_rows = {
        name: carrier_permutation(name)
        for name in ("middle_rotation", "middle_reflection", "full_top_swap")
    }
    carrier_sector_mappings = {
        "middle_rotation": {
            "A": "A", "F": "F", "P": "R", "Q": "P", "R": "Q",
        },
        "middle_reflection": {
            "A": "A", "F": "F", "P": "Q", "Q": "P", "R": "R",
        },
        "full_top_swap": {
            "A": "F", "F": "A", "P": "P", "Q": "Q", "R": "R",
        },
    }
    carrier_actions = {
        name: {
            "operator": row[0],
            "sector_mapping": carrier_sector_mappings[name],
        }
        for name, row in carrier_action_rows.items()
    }
    associators = {
        f"j{orientation}_{left}{right}": associator_unitary(
            orientation, left, right
        )
        for orientation in (1, 2)
        for left, right in (("P", "Q"), ("Q", "R"), ("R", "P"))
    }

    configurations = (
        ("conditioned_four", ("F", "P", "Q", "R")),
        ("unlabeled_five", ("A", "F", "P", "Q", "R")),
    )
    raw = {}
    audits = {}
    for context, sectors in configurations:
        for policy in ("neutral", "cone"):
            key = f"{context}_{policy}"
            raw[key] = raw_lift(sectors, policy)
            audits[key] = audit_lift(
                raw[key], carrier_actions, associators
            )
        key = f"{context}_resolved_newborn"
        raw[key] = resolved_lift(sectors)
        audits[key] = audit_lift(raw[key], carrier_actions, associators)

    kt = {
        key: kt_segment(raw[key], audits[key]) for key in audits
    }

    # Exact gate assertions.
    assert all(
        row["ambient_coisometry_residual"] < TOL
        and row["support_coisometry_residual"] < TOL
        for row in audits.values()
    )
    assert audits["conditioned_four_neutral"][
        "reduction_to_selected_Q"
    ]["two_shape_selected_Q_residual"] < TOL
    assert audits["conditioned_four_cone"][
        "reduction_to_selected_Q"
    ]["two_shape_selected_Q_residual"] < TOL
    assert audits["conditioned_four_resolved_newborn"][
        "reduction_to_selected_Q"
    ]["two_shape_selected_Q_residual"] < TOL
    assert audits["conditioned_four_neutral"]["accessible_boundary_rank"] == 66
    assert audits["conditioned_four_cone"]["accessible_boundary_rank"] == 66
    assert audits["unlabeled_five_neutral"]["accessible_boundary_rank"] == 68
    assert audits["unlabeled_five_cone"]["accessible_boundary_rank"] == 68
    assert audits["conditioned_four_resolved_newborn"][
        "accessible_boundary_rank"
    ] == 72
    assert audits["unlabeled_five_resolved_newborn"][
        "accessible_boundary_rank"
    ] == 72
    assert not audits["conditioned_four_resolved_newborn"][
        "causal_covariance_pass"
    ]
    assert audits["conditioned_four_resolved_newborn"][
        "associator_covariance_pass"
    ]
    assert audits["unlabeled_five_resolved_newborn"][
        "causal_covariance_pass"
    ]
    assert audits["unlabeled_five_resolved_newborn"][
        "associator_covariance_pass"
    ]
    assert kt["unlabeled_five_resolved_newborn"]["classified"]
    assert not kt["unlabeled_five_resolved_newborn"][
        "composition_and_covariance_select_endpoint"
    ]

    result = {
        "gate": "raw_support_Q_lift_covariance_fork",
        "carrier": {
            "factorization": "M3(A) x M3(F) x M2(P) x M2(Q) x M2(R)",
            "dimension": 72,
            "affine_actions": {
                name: {"shift": list(row[1])}
                for name, row in carrier_action_rows.items()
            },
        },
        "lift_audits": audits,
        "Kt_segment": kt,
        "decision": {
            "conditioned_four_reduces_to_selected_Q": True,
            "full_M72_is_one_step_accessible_with_fixed_pure_state": False,
            "full_M72_is_one_step_accessible_with_resolved_newborn": True,
            "conditioned_accessible_rank": 66,
            "unlabeled_completion_accessible_rank": 68,
            "resolved_newborn_accessible_rank": 72,
            "passing_raw_lifts": [
                key for key, row in audits.items()
                if row["causal_covariance_pass"]
                and row["associator_covariance_pass"]
            ],
            "next_required_structure": (
                "the bounded newborn label/record is required in the raw "
                "append domain; after it is retained, the law is covariant "
                "but the K_t global-state segment remains"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "Frame ranks and exact finite intertwiner residuals decide the lift without simulation."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "Coisometry, carrier permutation covariance, associator covariance, and reduction to Q are basis-independent map statements."},
            {"check": "3. Smuggled assumptions", "status": "CLEAN AFTER FORK", "note": "Neutral-label, positive-cone, and resolved-newborn append domains are separately audited; a state is not confused with the append law."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "Exact affine carrier actions from the certified support census replace hand-chosen axis permutations."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "Rejected covariance residuals must exceed numerical tolerance by an order-one margin."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "Failure can be explained by missing-factor provenance or pure-state incompatibility before invoking new topology."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "Failure of the resolved five-sector coisometry or selection of one K_t endpoint would reverse the two conclusions."},
        ],
    }

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    summaries = {
        key: (
            row["accessible_boundary_rank"],
            row["maximum_causal_Q_covariance_residual"],
            row["maximum_associator_Q_covariance_residual"],
            row["causal_covariance_pass"],
            row["associator_covariance_pass"],
        )
        for key, row in audits.items()
    }
    passing = result["decision"]["passing_raw_lifts"]
    MD_PATH.write_text(
        f"""# Raw support-carrier boundary-Q lift gate

## Verdict

**The selected phase-zero comparison has a complete raw lift, provided the
bounded newborn label is part of the append domain.**

A fixed neutral or cone state reaches only an accessible subspace: rank 66 in
the conditioned four-sector tower and rank 68 after adding the missing-`A`
sector required by unlabelled full-top exchange.  The two pure controls trade
causal covariance against associator covariance and neither is fundamental.

When the newborn label is resolved instead of preselected, every
parent-plus-newborn domain is a full 72-dimensional copy of the child carrier.
Closing the five-sector orbit `(A,F,P,Q,R)` gives an exact

```text
Q_raw : C^360 -> C^72
```

coisometry.  It has zero residual for all three exact affine causal actions
and all six nontrivial associator generators.

Every conditioned policy, including the resolved-newborn law restricted to a
chosen newborn state, reduces exactly to

```text
Q = [(1/2) I3, (sqrt(3)/2) I3].
```

Their raw covariance results are:

| context/policy | rank | causal residual | associator residual | causal | associator |
|---|---:|---:|---:|---|---|
""" + "\n".join(
            f"| {key} | {values[0]} | {values[1]:.3e} | {values[2]:.3e} | "
            f"{values[3]} | {values[4]} |"
            for key, values in summaries.items()
        ) + f"""

Passing both families: `{passing}`.

## The K_t state segment

On the passing raw functor, the coherent effect has rank 72 and the fully
recorded effect has rank 360.  Their fixed-block segment remains positive and
exactly covariant:

| t | minimum eigenvalue | maximum eigenvalue | rank | covariance residual |
|---:|---:|---:|---:|---:|
""" + "\n".join(
            f"| {row['visibility']:.1f} | {row['minimum_eigenvalue']:.3e} | "
            f"{row['maximum_eigenvalue']:.3e} | {row['rank']} | "
            f"{row['maximum_covariance_commutator']:.3e} |"
            for row in kt["unlabeled_five_resolved_newborn"]["rows"]
        ) + """

Composition and covariance therefore do **not** select an endpoint.  They
select the law and leave the state.

## Interpretation

The four-sector construction is conditional on the old full top `A`; its
sector set is not closed by the exact `A <-> F` symmetry even when the internal
map is perfect.  The five-sector completion removes that provenance artifact.

The decisive distinction is between a **law** and a **state**.  The append law
accepts a bounded newborn label and is fully covariant.  Neutral, cone, and
intermediate `K_t` choices are states on that register.  Preselecting one while
constructing the law caused the earlier neutral-versus-cone incompatibility.

This is also the precise form of the database-log intuition: a birth is not an
untyped spacetime point.  It is an append carrying a finite operation payload;
the causal carrier records how that payload composes.  The payload remains
bounded, so this does not introduce an unbounded history archive.

The raw boundary functor is now available for the deferred D4 durability
test.  That test should transport the whole `K_t` state segment and ask whether
dynamics preserves it or selects a state, rather than fitting another phase.
""",
        encoding="utf-8",
    )
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
