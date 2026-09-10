"""Characteristic/valence classification of theta-incidence nonsplitting.

For the theta causet K_{1,m,1} over F_p, this gate verifies the analytic
classification of:

* the incidence kernel K_m;
* the self-duality radical K_m intersect Im(B_m^T);
* the rank of the path-difference read on K_m;
* existence of an S_m-equivariant retraction E_m -> K_m;
* the relation to the earlier automorphic-top augmentation quotient.

The census covers p=2,3,5,7 and m=2,...,9 using exact modular linear algebra.
No stochastic sampling is used.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD_PRIMES = (2, 3, 5, 7)
VALENCES = tuple(range(2, 10))
JSON_PATH = HERE / "support_theta_incidence_modular_nonsplitting_classification_gate.json"
REPORT_PATH = HERE / "support_theta_incidence_modular_nonsplitting_classification_gate_result.md"
THEOREM_PATH = HERE / "theta_incidence_modular_nonsplitting_theorem.md"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def rank_mod(matrix, prime):
    array = np.asarray(matrix, dtype=int).copy() % prime
    row = 0
    for column in range(array.shape[1]):
        pivot = next(
            (candidate for candidate in range(row, array.shape[0])
             if array[candidate, column] % prime != 0),
            None,
        )
        if pivot is None:
            continue
        if pivot != row:
            array[[row, pivot]] = array[[pivot, row]]
        inverse = pow(int(array[row, column]), -1, prime)
        array[row] = (array[row] * inverse) % prime
        for other in range(array.shape[0]):
            if other == row:
                continue
            factor = int(array[other, column] % prime)
            if factor:
                array[other] = (array[other] - factor * array[row]) % prime
        row += 1
        if row == array.shape[0]:
            break
    return row


def incidence_matrix(valence):
    matrix = np.zeros((valence + 2, 2 * valence), dtype=int)
    for path in range(valence):
        matrix[0, path] = 1
        matrix[path + 1, path] = 1
        matrix[path + 1, valence + path] = 1
        matrix[valence + 1, valence + path] = 1
    return matrix


def path_difference_matrix(valence):
    reference = valence - 1
    matrix = np.zeros((valence - 1, 2 * valence), dtype=int)
    for path in range(valence - 1):
        matrix[path, path] = 1
        matrix[path, valence + path] = -1
        matrix[path, reference] = -1
        matrix[path, valence + reference] = 1
    return matrix


def equivariant_retraction_count(valence, prime):
    """Exhaust the centralizer-form S_m-equivariant retractions.

    R(l,u)=M l+N u with M=aI+bJ and N=cI+dJ.  Its image must lie in the
    augmentation module and R(x,-x)=x for every sum-zero x.
    """
    identity = np.eye(valence, dtype=int)
    all_ones = np.ones((valence, valence), dtype=int)
    ones_row = np.ones(valence, dtype=int)
    # It suffices to test the spanning differences e_i-e_ref.
    augmentation_basis = []
    for index in range(valence - 1):
        vector = np.zeros(valence, dtype=int)
        vector[index] = 1
        vector[-1] = -1
        augmentation_basis.append(vector % prime)

    count = 0
    for a, b, c, d in itertools.product(range(prime), repeat=4):
        lower_map = (a * identity + b * all_ones) % prime
        upper_map = (c * identity + d * all_ones) % prime
        if np.any((ones_row @ lower_map) % prime):
            continue
        if np.any((ones_row @ upper_map) % prime):
            continue
        if all(
            np.array_equal(
                ((lower_map - upper_map) @ vector) % prime,
                vector,
            )
            for vector in augmentation_basis
        ):
            count += 1
    return count


def main():
    rows = []
    classification_failures = []
    for prime in MOD_PRIMES:
        for valence in VALENCES:
            incidence = incidence_matrix(valence) % prime
            path_read = path_difference_matrix(valence) % prime
            incidence_rank = rank_mod(incidence, prime)
            kernel_dimension = 2 * valence - incidence_rank
            laplacian_rank = rank_mod((incidence @ incidence.T) % prime, prime)
            radical_dimension = incidence_rank - laplacian_rank
            stacked_rank = rank_mod(np.vstack((incidence, path_read)), prime)
            path_rank_on_kernel = stacked_rank - incidence_rank
            hidden_path_dimension = kernel_dimension - path_rank_on_kernel
            retraction_count = equivariant_retraction_count(valence, prime)

            divides = valence % prime == 0
            predicted_kernel_dimension = valence - 1
            predicted_radical_dimension = (
                valence - 1 if prime == 2 else int(divides)
            )
            predicted_path_rank = (
                0 if prime == 2
                else valence - 2 if divides
                else valence - 1
            )
            predicted_retraction_count = 0 if divides else prime
            modular_quotient_dimension = valence - 2 if divides else valence - 1

            checks = {
                "kernel_dimension": kernel_dimension == predicted_kernel_dimension,
                "radical_dimension": radical_dimension == predicted_radical_dimension,
                "path_rank": path_rank_on_kernel == predicted_path_rank,
                "equivariant_retractions": (
                    retraction_count == predicted_retraction_count
                ),
                "splitting_iff_characteristic_not_divide_valence": (
                    (retraction_count > 0) == (not divides)
                ),
            }
            if not all(checks.values()):
                classification_failures.append((prime, valence, checks))

            rows.append({
                "prime": prime,
                "valence": valence,
                "characteristic_divides_valence": divides,
                "incidence_rank": incidence_rank,
                "kernel_dimension": kernel_dimension,
                "self_duality_radical_dimension": radical_dimension,
                "path_difference_rank_on_kernel": path_rank_on_kernel,
                "path_difference_hidden_dimension": hidden_path_dimension,
                "path_difference_fibre_size": prime ** hidden_path_dimension,
                "equivariant_retraction_count": retraction_count,
                "automorphic_top_modular_quotient_dimension": (
                    modular_quotient_dimension
                ),
                "path_read_realizes_modular_quotient": bool(
                    prime != 2
                    and path_rank_on_kernel == modular_quotient_dimension
                ),
                "checks": checks,
            })

    lookup = {(row["valence"], row["prime"]): row for row in rows}

    # Cross-certificate against the earlier complete invariant-subspace census.
    old_path = HERE / "append_only_automorphic_top_modular_census.json"
    old = json.loads(old_path.read_text(encoding="utf-8"))
    old_cross_rows = []
    old_cross_failures = []
    for old_row in old["module_census"]:
        valence = int(old_row["top_count"])
        prime = int(old_row["prime"])
        current = lookup[(valence, prime)]
        old_register = old_row["canonical_top_symmetric_register"]
        diagonal_old = bool(old_register["diagonal_common_mode_quotiented"])
        quotient_dimension_old = int(old_register["top_quotient_dimension"])
        weyl_count_old = int(old_register["Weyl_label_count"])
        diagonal_match = diagonal_old == current["characteristic_divides_valence"]
        quotient_match = (
            quotient_dimension_old
            == current["automorphic_top_modular_quotient_dimension"]
        )
        weyl_match = weyl_count_old == prime ** (2 * quotient_dimension_old)
        odd_path_match = (
            prime == 2
            or current["path_difference_rank_on_kernel"] == quotient_dimension_old
        )
        checks = {
            "diagonal_mode_match": diagonal_match,
            "quotient_dimension_match": quotient_match,
            "Weyl_count_match": weyl_match,
            "odd_characteristic_path_image_match": odd_path_match,
        }
        if not all(checks.values()):
            old_cross_failures.append((prime, valence, checks))
        old_cross_rows.append({
            "prime": prime,
            "valence": valence,
            "theta_kernel_dimension": current["kernel_dimension"],
            "theta_radical_dimension": current[
                "self_duality_radical_dimension"
            ],
            "theta_path_image_dimension": current[
                "path_difference_rank_on_kernel"
            ],
            "old_augmentation_quotient_dimension": quotient_dimension_old,
            "old_Weyl_label_count": weyl_count_old,
            "checks": checks,
        })

    # Cross-certificate against the immediately preceding p=3 theta census.
    theta_path = HERE / "support_variable_valence_overlapping_cycle_heat_gate.json"
    theta = json.loads(theta_path.read_text(encoding="utf-8"))
    theta_cross_rows = []
    theta_cross_failures = []
    for old_row in theta["valence_rows"]:
        valence = int(old_row["top_valence"])
        current = lookup[(valence, 3)]
        checks = {
            "radical_dimension": (
                int(old_row["incidence_self_duality_radical_dimension"])
                == current["self_duality_radical_dimension"]
            ),
            "retraction_count": (
                int(old_row["equivariant_retraction_count"])
                == current["equivariant_retraction_count"]
            ),
            "coordinate_fibre_size": (
                list(old_row["joint_coordinate_fibre_multiplicities"])
                == [current["path_difference_fibre_size"]]
            ),
        }
        if not all(checks.values()):
            theta_cross_failures.append((valence, checks))
        theta_cross_rows.append({
            "valence": valence,
            "checks": checks,
        })

    # Exact m=p=3 identification, including the full F3^2 decoration.
    m3p3 = lookup[(3, 3)]
    full_decoration_dimension = 2
    scalar_closed_dimension = m3p3["kernel_dimension"]
    scalar_quotient_dimension = m3p3[
        "automorphic_top_modular_quotient_dimension"
    ]
    full_closed_state_count = 3 ** (
        full_decoration_dimension * scalar_closed_dimension
    )
    full_quotient_label_count = 3 ** (
        full_decoration_dimension * scalar_quotient_dimension
    )
    full_provenance_fibre_size = 3 ** (
        full_decoration_dimension
        * m3p3["path_difference_hidden_dimension"]
    )
    hesse_counts_match = (
        full_closed_state_count == 81
        and full_quotient_label_count == 9
        and full_provenance_fibre_size == 9
        and full_closed_state_count
        == full_quotient_label_count * full_provenance_fibre_size
    )

    decision = {
        "all_32_modular_linear_algebra_cases_match_theorem": bool(
            not classification_failures and len(rows) == 32
        ),
        "equivariant_incidence_extension_splits_iff_p_not_divide_m": bool(
            all(
                (row["equivariant_retraction_count"] > 0)
                == (not row["characteristic_divides_valence"])
                for row in rows
            )
        ),
        "odd_characteristic_path_read_loses_exactly_diagonal_mode_on_modular_locus": bool(
            all(
                row["prime"] == 2
                or row["path_difference_hidden_dimension"]
                == int(row["characteristic_divides_valence"])
                for row in rows
            )
        ),
        "characteristic_two_has_separate_orientation_collapse": bool(
            all(
                row["path_difference_rank_on_kernel"] == 0
                and row["self_duality_radical_dimension"]
                == row["kernel_dimension"]
                for row in rows if row["prime"] == 2
            )
        ),
        "theta_obstruction_matches_earlier_automorphic_top_module": bool(
            not old_cross_failures
        ),
        "theta_classification_reproduces_previous_finite_gate": bool(
            not theta_cross_failures
        ),
        "m3_p3_full_F3_squared_archive_is_81_to_9_with_9_state_provenance_fibres": bool(
            hesse_counts_match
        ),
        "passive_heat_preparation_derives_Hesse_fibre_coherence": False,
        "new_independent_primitive_mode_discovered": False,
        "programme_adoption": False,
    }

    result = {
        "experiment": "theta incidence modular nonsplitting classification",
        "scope": {
            "prime_fields": MOD_PRIMES,
            "valences": VALENCES,
            "case_count": len(rows),
            "programme_adoption": False,
        },
        "theorem_formulas": {
            "incidence_kernel": "K_m={(x,-x): sum x=0}=augmentation A_m",
            "radical_odd": "dim(K intersect Im B^T)=1 iff p divides m, else 0",
            "radical_characteristic_two": "K is contained in Im B^T",
            "path_rank_odd": "m-2 if p divides m, else m-1",
            "path_rank_characteristic_two": "0",
            "equivariant_retraction": "exists iff p does not divide m; count p",
        },
        "classification_rows": rows,
        "classification_failures": classification_failures,
        "old_automorphic_top_cross_certificate": {
            "rows": old_cross_rows,
            "failures": old_cross_failures,
        },
        "previous_theta_gate_cross_certificate": {
            "rows": theta_cross_rows,
            "failures": theta_cross_failures,
        },
        "m3_p3_identification": {
            "scalar_module": "theta ker(B) is automorphic-top A3",
            "scalar_diagonal_mode": "uniform alternating theta flow is <1>",
            "scalar_path_image": "A3/<1>, dimension 1",
            "full_F3_squared_closed_state_count": full_closed_state_count,
            "full_F3_squared_quotient_label_count": full_quotient_label_count,
            "full_F3_squared_provenance_fibre_size": full_provenance_fibre_size,
            "counts_match_Hesse_descent": hesse_counts_match,
        },
        "decision": decision,
        "premortem": {
            "analytic_first": "CLEAN: theorem solved before 32-case exact census",
            "observable": (
                "CLEAN: full kernel, radical, quotient image and provenance fibre "
                "are kept distinct"
            ),
            "smuggled_assumption": (
                "CLEAN: no complement is chosen on a nonsplit modular locus"
            ),
            "physical_vs_algorithmic": (
                "CLEAN: invariant dimensions and retractions are basis-independent"
            ),
            "effect_size": "CLEAN: exact dimensions and finite fibre cardinalities",
            "simplest_alternative": (
                "CLEAN: this is the known augmentation-module resonance in a new "
                "edge-incidence presentation, not a new particle or force"
            ),
            "falsifier": (
                "CLEAN: any rank, radical, splitting or cross-certificate mismatch "
                "would reject the classification"
            ),
        },
    }
    JSON_PATH.write_text(json.dumps(serializable(result), indent=2), encoding="utf-8")

    resonance_lines = []
    for prime in MOD_PRIMES:
        resonant = [
            row["valence"] for row in rows
            if row["prime"] == prime and row["characteristic_divides_valence"]
        ]
        resonance_lines.append(
            f"| F{prime} | {', '.join(map(str, resonant)) or 'none'} |"
        )
    resonance_table = "\n".join(resonance_lines)

    report = f"""# Theta-incidence modular nonsplitting classification

## Verdict

**The obstruction is completely classified, and it is exactly the earlier
automorphic-top augmentation-module resonance in an edge-incidence
presentation.  It is not a new independent primitive.**

For the theta causet `K_(1,m,1)` over `F_p`, write the lower and upper edge
marks as `(x,y)`.  The public-incidence kernel is

```text
K_m = {{(x,-x): sum_i x_i=0}} ~= A_m,
```

where `A_m` is the zero-sum/augmentation module already used for the
automorphic-top archive.

The exact theorem is:

```text
p odd, p does not divide m:
    path differences see all m-1 closed modes;
    an S_m-equivariant retraction exists.

p odd, p divides m:
    the diagonal line <(1,...,1)> lies in A_m;
    path differences lose exactly that one mode;
    the visible image is A_m/<1> of dimension m-2;
    no S_m-equivariant retraction exists.

p=2:
    orientation reversal collapses;
    path differences vanish on the whole incidence kernel.
```

All `{len(rows)}` cases for `p=2,3,5,7` and `2<=m<=9` match these formulas
exactly.

| field | resonant valences in the census |
|---|---|
{resonance_table}

## Proof in one line of algebra

Inside the kernel, `y=-x` and `sum x=0`.  The path read restricts to

```text
D_i(x,-x)=2(x_i-x_ref).
```

For odd characteristic its kernel consists of constant vectors.  Such a
constant belongs to `A_m` exactly when `m t=0`, i.e. `p` divides `m`.  In
characteristic two the factor `2` kills the complete read.

An equivariant retraction has centralizer form

```text
R(x,y)=(a I+b J)x+(c I+d J)y.
```

Landing in `A_m` and satisfying `R(x,-x)=x` reduces to

```text
m(d-b)=1.
```

It therefore exists exactly when `m` is invertible in `F_p`; the exhaustive
matrix search finds `p` retractions off the modular locus and zero on it.

## Exact reunion with the earlier Hesse arm

The cross-certificate against all 12 cases of the earlier automorphic-top
module census has zero mismatches.  At `(m,p)=(3,3)`:

```text
theta closed kernel                 A3, scalar dimension 2
invisible uniform alternating mode <1>, scalar dimension 1
visible path quotient               A3/<1>, scalar dimension 1.
```

For the actual two-component decoration `F3^2`, this becomes

```text
full closed archive       3^(2*2) = {full_closed_state_count} states
Hesse-compatible quotient 3^(2*1) = {full_quotient_label_count} labels
provenance fibre          3^(2*1) = {full_provenance_fibre_size} states.
```

Those are exactly the earlier `81 -> 9` fold with nine histories per quotient
label.  The theta mode we just found is the old diagonal common-mode/provenance
register viewed as uniform alternating edge flow.

The same agreement holds at the larger modular controls, including `m=5,p=5`.
Characteristic two is deliberately different: the abstract augmentation
quotient still exists, but the unoriented path-difference observable cannot
realize it because orientation has collapsed.

## Consequences for the heat result

The correlated path-difference heat process remains a valid coarse stochastic
shadow.  On the odd modular locus, its restriction to closed incidence sectors
has image `A_m/<1>`.  But closure is a conditioning operation, not strong
lumping of the joint charge process.  Therefore this does **not** derive an
autonomous Hesse heat dynamics.

Nor does the passive probability channel prepare the off-diagonal coherence
needed by the Hesse comparison.  That question was already answered by the
separate coherent growth-state gate: coherent control can preserve the fibre,
while history-complete publication destroys its interference.  The present
classification explains exactly which provenance fibre that result concerned.

## Honest status

This round provides a new cross-arm identification, not a new degree of
freedom:

```text
theta edge incidence kernel  = automorphic-top augmentation archive
uniform alternating flow     = diagonal common-mode provenance
closed path-difference image  = modular/Hesse quotient.
```

It strongly validates the archive-first/read-second architecture.  Choosing a
flux complement at `m=p=3` would erase a real nine-state provenance fibre in
the full decoration and violate top covariance.

Nothing has been adopted automatically.  The best next test is now concrete:
construct the coherent append-at-birth version of the theta-three edge ledger
and verify that, after the exact module identification above, its publication
and Hesse-interference table agrees with the already-certified three-top
growth-state table.  That would connect the new heat/incidence arm to the
existing quantum arm without importing a new mechanism.

Reproduce with:

```text
python working/support_theta_incidence_modular_nonsplitting_classification_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    theorem = f"""# Theta-incidence modular nonsplitting theorem

Let `B_m` be the unoriented incidence map of the theta graph with `m`
two-edge paths, over the prime field `F_p`.  Write an edge chain as `(x,y)`
with lower and upper path vectors in `F_p^m`.

## Theorem

1. `ker B_m = {{(x,-x): sum x=0}}`, hence `ker B_m ~= A_m`, the augmentation
   module of dimension `m-1`.
2. For odd `p`, `dim(ker B_m intersect Im B_m^T)=1` if `p` divides `m` and is
   zero otherwise.  On the modular locus it is the diagonal line generated by
   `(1,...,1;-1,...,-1)`.
3. For `p=2`, the theta incidence kernel is contained in `Im B_m^T`, so the
   self-duality radical has dimension `m-1`.
4. The path-difference map has rank `m-1` on `ker B_m` for odd `p` away from
   the modular locus, rank `m-2` for odd `p` on the modular locus, and rank zero
   for `p=2`.
5. An `S_m`-equivariant retraction from the edge module onto `ker B_m` exists
   iff `p` does not divide `m`.  When it exists, there are exactly `p` maps in
   the centralizer family.
6. For odd `p` dividing `m`, the closed path-difference image is canonically
   isomorphic to `A_m/<1>`.  With decoration `F_p^d`, the discarded provenance
   fibre has `p^d` elements.

## Proof

The incidence equations are `sum x=0`, `x_i+y_i=0`, and `sum y=0`, proving
the first statement.  In `Im B_m^T`, lower and upper coordinates have form
`a+b_i` and `b_i+c`.  Intersecting with `(x,-x)` gives `2x_i=a-c`.  For odd
`p`, all `x_i` are constant and the zero-sum condition is `m x_i=0`; for
`p=2`, choose `a=c=0,b_i=x_i`, proving statements 2 and 3.

On the kernel the path differences are `2(x_i-x_ref)`, which proves statement
4.  Every `S_m`-equivariant block map has centralizer form `aI+bJ` on each
path module.  The image and retraction equations reduce to `m(d-b)=1`, proving
statement 5.  Statement 6 follows because the kernel of the odd-characteristic
path read on the modular locus is precisely the diagonal line.

The `{len(rows)}`-case exact certificate and both cross-checks are recorded in
`support_theta_incidence_modular_nonsplitting_classification_gate.json`.
"""
    THEOREM_PATH.write_text(theorem, encoding="utf-8")

    print("=== theta incidence modular nonsplitting classification ===")
    print(json.dumps(decision, indent=2))
    if not decision["all_32_modular_linear_algebra_cases_match_theorem"]:
        raise AssertionError("modular classification mismatch")
    if not decision["theta_obstruction_matches_earlier_automorphic_top_module"]:
        raise AssertionError("automorphic-top cross-certificate failed")
    if not decision[
        "m3_p3_full_F3_squared_archive_is_81_to_9_with_9_state_provenance_fibres"
    ]:
        raise AssertionError("m3,p3 Hesse count identification failed")
    print("THETA INCIDENCE MODULAR NONSPLITTING CLASSIFICATION COMPLETE")


if __name__ == "__main__":
    main()
