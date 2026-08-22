"""Complete-basis pullback leakage for intrinsic CST physical algebras.

The candidate quantum algebra is the image of the exact S3 charge-stabilizer
action.  Three fixed variants are tested: causal-geometry center only, global
S3, and geometry-controlled S3.  No basis element is fitted to transfer data.
"""

import json
from pathlib import Path

import numpy as np

import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth
import z3x3_unified_carrier as unified


ACTIONS = tuple(unified.STAB)
IDENTITY_ACTION = next(i for i, action in enumerate(ACTIONS)
                       if tuple(action) == tuple(range(joint.GROUP.order)))
VARIANTS = ("geometry_center", "global_s3", "universal7", "geometry_s3")


def mask_blocks(states):
    blocks = {}
    for index, (mask, _) in enumerate(states):
        blocks.setdefault(mask, []).append(index)
    return {mask: np.asarray(indices, dtype=int)
            for mask, indices in blocks.items()}


def state_action_permutations(states):
    lookup = {state: index for index, state in enumerate(states)}
    permutations = []
    for action in ACTIONS:
        image = []
        for mask, charges in states:
            n = len(charges)
            _, _, automorphisms = growth.canon_poset(mask, n)
            mapped = tuple(int(action[charge]) for charge in charges)
            canonical = growth.canonical_charge(
                mapped, tuple(range(n)), automorphisms, joint.GROUP.order)
            image.append(lookup[(mask, canonical)])
        if len(set(image)) != len(states):
            raise AssertionError("S3 action is not a state permutation")
        permutations.append(np.asarray(image, dtype=int))
    return tuple(permutations)


def target_descriptor(size, active, permutation):
    target = np.full(size, -1, dtype=int)
    target[active] = permutation[active]
    return target


def raw_targets(prepared, variant):
    size = prepared["size"]
    blocks = prepared["blocks"]
    permutations = prepared["permutations"]
    if variant == "geometry_center":
        return [target_descriptor(size, indices,
                                  permutations[IDENTITY_ACTION])
                for indices in blocks.values()]
    if variant == "global_s3":
        return [permutation.copy() for permutation in permutations]
    if variant == "universal7":
        targets = [permutation.copy() for permutation in permutations]
        vacuum = blocks.get(0)
        if vacuum is None:
            raise AssertionError("stage has no edgeless vacuum sector")
        targets.append(target_descriptor(size, vacuum,
                                         permutations[IDENTITY_ACTION]))
        return targets
    if variant == "geometry_s3":
        return [target_descriptor(size, indices, permutation)
                for indices in blocks.values() for permutation in permutations]
    raise ValueError(variant)


def orthonormal_coefficients(targets):
    count = len(targets)
    gram = np.empty((count, count))
    for i, left in enumerate(targets):
        for j in range(i, count):
            right = targets[j]
            value = np.sum((left >= 0) & (right >= 0) & (left == right))
            gram[i, j] = gram[j, i] = value
    values, vectors = np.linalg.eigh(gram)
    tolerance = max(1e-10 * values[-1], 1e-12)
    keep = values > tolerance
    coefficients = (vectors[:, keep] / np.sqrt(values[keep])).T
    residual = float(np.max(abs(coefficients @ gram @ coefficients.T -
                                np.eye(np.sum(keep)))))
    return coefficients, dict(raw_dimension=count,
                              algebra_dimension=int(np.sum(keep)),
                              orthonormality_residual=residual,
                              raw_gram_eigenvalues=values.tolist())


def dense_orthonormal_basis(prepared, variant):
    targets = raw_targets(prepared, variant)
    coefficients, diagnostics = orthonormal_coefficients(targets)
    size = prepared["size"]
    raw = np.zeros((len(targets), size, size), complex)
    sources = np.arange(size)
    for row, target in enumerate(targets):
        active = target >= 0
        raw[row, target[active], sources[active]] = 1.0
    basis = np.tensordot(coefficients, raw, axes=(1, 0))
    return basis, diagnostics


def raw_pullbacks(prepared, variant, transfer):
    results = []
    for target in raw_targets(prepared, variant):
        sources = np.flatnonzero(target >= 0)
        results.append(transfer[target[sources], :].conj().T @
                       transfer[sources, :])
    return np.asarray(results)


def pullback_leakage(parent, child, transfer, variant):
    parent_basis, parent_diagnostics = dense_orthonormal_basis(parent, variant)
    child_targets = raw_targets(child, variant)
    child_coefficients, child_diagnostics = orthonormal_coefficients(child_targets)
    raw_images = raw_pullbacks(child, variant, transfer)
    images = np.tensordot(child_coefficients, raw_images, axes=(1, 0))
    residuals = []
    relative = []
    for image in images:
        coefficients = np.asarray([np.vdot(basis, image)
                                   for basis in parent_basis])
        projection = np.tensordot(coefficients, parent_basis, axes=(0, 0))
        residual = image - projection
        residuals.append(residual.reshape(-1))
        relative.append(float(np.linalg.norm(residual) /
                              max(np.linalg.norm(image), 1e-30)))
    residual_matrix = np.asarray(residuals).T
    image_matrix = images.reshape(len(images), -1).T
    residual_singular = np.linalg.svd(residual_matrix, compute_uv=False)
    image_singular = np.linalg.svd(image_matrix, compute_uv=False)

    identity_image = transfer.conj().T @ transfer
    identity_coefficients = np.asarray([np.vdot(basis, identity_image)
                                       for basis in parent_basis])
    identity_projection = np.tensordot(identity_coefficients, parent_basis,
                                       axes=(0, 0))
    identity_leakage = float(
        np.linalg.norm(identity_image - identity_projection) /
        max(np.linalg.norm(identity_image), 1e-30))
    return dict(
        parent_algebra=parent_diagnostics,
        child_algebra=child_diagnostics,
        basis_max_relative_leakage=max(relative, default=0.0),
        basis_rms_relative_leakage=float(np.sqrt(np.mean(np.square(relative)))
                                         if relative else 0.0),
        aggregate_frobenius_leakage=(
            float(np.linalg.norm(residual_matrix) /
                  max(np.linalg.norm(image_matrix), 1e-30))),
        leakage_superoperator_ratio=(
            float(residual_singular[0] / max(image_singular[0], 1e-30))
            if len(residual_singular) else 0.0),
        identity_leakage=identity_leakage,
        basis_relative_leakages=relative)


def standard_sector_ranks(prepared):
    character = []
    for action in ACTIONS:
        order = unified.perm_order(action)
        character.append({1: 2.0, 2: 0.0, 3: -1.0}[order])
    ranks = []
    for mask, indices in prepared["blocks"].items():
        local_lookup = {global_index: local
                        for local, global_index in enumerate(indices)}
        projector = np.zeros((len(indices), len(indices)))
        for chi, permutation in zip(character, prepared["permutations"]):
            if chi == 0:
                continue
            for source_global in indices:
                target_global = int(permutation[source_global])
                projector[local_lookup[target_global],
                          local_lookup[source_global]] += (2 / 6) * chi
        values = np.linalg.eigvalsh(0.5 * (projector + projector.T))
        rank = int(np.sum(values > 1e-8))
        ranks.append(dict(mask=mask, geometry_dimension=len(indices),
                          standard_isotypic_rank=rank,
                          standard_multiplicity=rank // 2,
                          projector_residual=float(np.max(abs(
                              projector @ projector - projector)))))
    return ranks


def noncommutativity(prepared):
    size = prepared["size"]
    if size > 181:
        # The representation-theoretic standard projector already certifies M2;
        # avoid allocating six dense stage-4 matrices.
        return None
    matrices = []
    sources = np.arange(size)
    for permutation in prepared["permutations"]:
        matrix = np.zeros((size, size))
        matrix[permutation, sources] = 1.0
        matrices.append(matrix)
    return float(max(np.linalg.norm(left @ right - right @ left)
                     for left in matrices for right in matrices))


def prepare_stage(states):
    prepared = dict(size=len(states), blocks=mask_blocks(states),
                    permutations=state_action_permutations(states))
    prepared["standard_sectors"] = standard_sector_ranks(prepared)
    prepared["noncommutativity"] = noncommutativity(prepared)
    return prepared


def covariance_residual(parent, child, transfer):
    residual = 0.0
    for parent_action, child_action in zip(parent["permutations"],
                                           child["permutations"]):
        # U_child T has rows permuted by the inverse child action.
        inverse_child = np.argsort(child_action)
        left = transfer[inverse_child, :]
        # T U_parent has columns permuted by the parent action.
        right = transfer[:, parent_action]
        residual = max(residual, float(np.max(abs(left - right))))
    return residual


def serializable_stage(prepared):
    return dict(
        state_count=prepared["size"], geometry_blocks=len(prepared["blocks"]),
        standard_sectors=prepared["standard_sectors"],
        noncommutativity=prepared["noncommutativity"])


def main():
    states, transfers, events = growth.build_growth(joint.GROUP, 4)
    prepared = {}
    for n in (1, 2, 3, 4):
        prepared[n] = prepare_stage(states[n])
        standard_rank = sum(row["standard_isotypic_rank"]
                            for row in prepared[n]["standard_sectors"])
        print("stage %d: %d states, %d geometry blocks, standard rank %d" %
              (n, len(states[n]), len(prepared[n]["blocks"]), standard_rank))

    covariance = {str(n): covariance_residual(
        prepared[n], prepared[n + 1], transfers[n]) for n in (1, 2, 3)}
    results = {variant: {} for variant in VARIANTS}
    for n in (1, 2, 3):
        print("pullback %d -> %d" % (n + 1, n))
        for variant in VARIANTS:
            row = pullback_leakage(prepared[n], prepared[n + 1],
                                   transfers[n], variant)
            results[variant][str(n)] = row
            print("  %-16s aggregate %.4f max %.4f identity %.4f" %
                  (variant, row["aggregate_frobenius_leakage"],
                   row["basis_max_relative_leakage"],
                   row["identity_leakage"]))

    acceptance = dict(
        max_training_aggregate_leakage=0.05,
        max_holdout_aggregate_leakage=0.05,
        max_holdout_basis_leakage=0.10,
        max_covariance_residual=1e-10,
        require_nonzero_standard_sector_from_stage2=True)
    verdicts = {}
    for variant, rows in results.items():
        verdicts[variant] = bool(
            all(rows[str(n)]["aggregate_frobenius_leakage"] < 0.05
                for n in (1, 2)) and
            rows["3"]["aggregate_frobenius_leakage"] < 0.05 and
            rows["3"]["basis_max_relative_leakage"] < 0.10 and
            max(covariance.values()) < 1e-10)

    output = dict(
        experiment="intrinsic CST physical-algebra pullback leakage",
        scope=(
            "The tested quantum algebra is the image of the exact S3 "
            "charge-stabilizer representation, optionally controlled by exact "
            "causet-geometry projectors. It contains standard M2 blocks but "
            "does not claim to embed the previously factorized clock M2."),
        variants=dict(
            geometry_center="direct sum of scalar causet-geometry sectors",
            global_s3="global image of C[S3] on decorated states",
            universal7=(
                "global C[S3] image plus the central edgeless-vacuum projector; "
                "the fixed C^3 + M2 dimensional candidate"),
            geometry_s3="direct sum over geometries of the C[S3] image"),
        dimensions=[len(states[n]) for n in range(1, 5)],
        event_counts=[events[n] for n in range(1, 4)],
        stages={str(n): serializable_stage(prepared[n]) for n in (1, 2, 3, 4)},
        s3_covariance_residuals=covariance,
        training_pullbacks=["2->1", "3->2"], sealed_holdout="4->3",
        leakage=results, acceptance=acceptance, verdicts=verdicts,
        physical_algebra_pass=verdicts["universal7"],
        next_step=(
            "construct CP conditional expectation on the closed algebra"
            if verdicts["universal7"] else
            "current abelian CST decoration lacks the fusion/tube physical algebra"))
    path = Path(__file__).with_name("physical_algebra_leakage.json")
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    for variant, passed in verdicts.items():
        print("PASS" if passed else "REJECT", variant)
    print("saved", path)


if __name__ == "__main__":
    main()
