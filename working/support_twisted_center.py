"""Finite Drinfeld-center audit for the certified Z3^3 associator.

This treats Z(Vec_G^alpha) as a conditional minimal braided completion.  It
classifies all loop-transgressed projective sectors, constructs explicit
operator-valued half-braidings, extracts fusion by projective characters, and
checks the resulting modular data.
"""

from collections import Counter
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
OMEGA = np.exp(2j * np.pi / MOD)
TOL = 2.0e-9
GROUP = tuple(itertools.product(range(MOD), repeat=3))
ZERO = (0, 0, 0)


def add(left, right):
    return tuple((left[index] + right[index]) % MOD for index in range(3))


def scale(coefficient, vector):
    return tuple((coefficient * value) % MOD for value in vector)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right)) % MOD


def det3(first, second, third):
    matrix = np.column_stack((first, second, third)).astype(int)
    return int(round(np.linalg.det(matrix))) % MOD


def support_pairing(orientation, left, right):
    return orientation * (left[1] * right[2] - left[2] * right[1]) % MOD


def alpha_exponent(orientation, first, second, third):
    return (-first[0] * support_pairing(orientation, second, third)) % MOD


def beta_exponent(orientation, flux, first, second):
    """Loop transgression restricted to the centralizer of ``flux``."""
    return (
        alpha_exponent(orientation, first, second, flux)
        + alpha_exponent(orientation, flux, first, second)
        - alpha_exponent(orientation, first, flux, second)
    ) % MOD


def commutator_exponent(orientation, flux, first, second):
    return (
        beta_exponent(orientation, flux, first, second)
        - beta_exponent(orientation, flux, second, first)
    ) % MOD


def inverse_mod3(matrix):
    matrix = np.asarray(matrix, dtype=int) % MOD
    size = matrix.shape[0]
    augmented = np.concatenate((matrix, np.eye(size, dtype=int)), axis=1)
    for column in range(size):
        pivot = next(row for row in range(column, size)
                     if augmented[row, column] % MOD)
        augmented[[column, pivot]] = augmented[[pivot, column]]
        augmented[column] = (
            pow(int(augmented[column, column]), -1, MOD)
            * augmented[column]
        ) % MOD
        for row in range(size):
            if row != column:
                augmented[row] = (
                    augmented[row]
                    - augmented[row, column] * augmented[column]
                ) % MOD
    return augmented[:, size:] % MOD


def flux_basis(flux):
    """Return L=[flux,a,b], L^-1, and det(L), deterministically."""
    for first in GROUP:
        for second in GROUP:
            determinant = det3(flux, first, second)
            if determinant:
                matrix = np.column_stack((flux, first, second)).astype(int) % MOD
                return matrix, inverse_mod3(matrix), determinant
    raise ValueError("nonzero flux failed to extend to a basis")


def qutrit_weyl():
    shift = np.zeros((MOD, MOD), dtype=complex)
    for value in range(MOD):
        shift[(value + 1) % MOD, value] = 1.0
    clock = np.diag([OMEGA ** value for value in range(MOD)])
    return shift, clock


SHIFT, CLOCK = qutrit_weyl()


class TwistedSector:
    """One explicit beta_flux-projective irreducible representation."""

    def __init__(self, orientation, flux, label):
        self.orientation = orientation
        self.flux = tuple(flux)
        self.label = label
        self.dimension = 1 if self.flux == ZERO else 3
        if self.flux != ZERO:
            self.basis, self.inverse_basis, self.basis_det = flux_basis(self.flux)
            self.weyl_orientation = orientation * self.basis_det % MOD

    def coordinates(self, element):
        return tuple(int(value) for value in
                     (self.inverse_basis @ np.asarray(element, dtype=int)) % MOD)

    def standard_beta_exponent(self, first, second):
        first_coordinates = self.coordinates(first)
        second_coordinates = self.coordinates(second)
        first_support = (0, first_coordinates[1], first_coordinates[2])
        second_support = (0, second_coordinates[1], second_coordinates[2])
        return (-support_pairing(
            self.weyl_orientation, first_support, second_support
        )) % MOD

    def cochain_exponent(self, element):
        # beta_flux - beta_standard is symmetric bilinear.  In F3,
        # s(x)=D(x,x) has delta(s)=D because -1/2 = 1 (mod 3).
        return (
            beta_exponent(self.orientation, self.flux, element, element)
            - self.standard_beta_exponent(element, element)
        ) % MOD

    def operator(self, element):
        if self.flux == ZERO:
            exponent = dot(self.label, element)
            return np.asarray([[OMEGA ** exponent]], dtype=complex)

        central, first, second = self.coordinates(element)
        orientation = self.weyl_orientation
        weyl_phase = orientation * first * second % MOD
        operator = (
            OMEGA ** weyl_phase
            * np.linalg.matrix_power(SHIFT, first)
            @ np.linalg.matrix_power(CLOCK, (-orientation * second) % MOD)
        )
        phase = (self.cochain_exponent(element)
                 + self.label * central) % MOD
        return OMEGA ** phase * operator

    def character(self, element):
        return np.trace(self.operator(element))

    def twist(self):
        return self.character(self.flux) / self.dimension

    def record(self):
        return {
            "flux": list(self.flux),
            "kind": "charge" if self.flux == ZERO else "qutrit_flux",
            "label": list(self.label) if self.flux == ZERO else self.label,
            "dimension": self.dimension,
            "twist_real": float(np.real(self.twist())),
            "twist_imag": float(np.imag(self.twist())),
        }


def build_sectors(orientation):
    sectors = [TwistedSector(orientation, ZERO, charge) for charge in GROUP]
    for flux in GROUP:
        if flux != ZERO:
            sectors.extend(TwistedSector(orientation, flux, label)
                           for label in range(MOD))
    return sectors


def transgression_audit(orientation):
    cocycle_residual = 0
    determinant_residual = 0
    equations = 0
    radical_sizes = Counter()
    for flux in GROUP:
        radical = []
        for first in GROUP:
            if all(commutator_exponent(
                    orientation, flux, first, second
            ) == 0 for second in GROUP):
                radical.append(first)
        radical_sizes[len(radical)] += 1

        for first in GROUP:
            first_plus_second_cache = {}
            for second in GROUP:
                first_plus_second_cache[second] = add(first, second)
                determinant_residual = max(
                    determinant_residual,
                    (commutator_exponent(
                        orientation, flux, first, second
                    ) - orientation * det3(flux, first, second)) % MOD,
                )
                for third in GROUP:
                    left = (
                        beta_exponent(orientation, flux, first, second)
                        + beta_exponent(
                            orientation, flux,
                            first_plus_second_cache[second], third
                        )
                    ) % MOD
                    right = (
                        beta_exponent(orientation, flux, second, third)
                        + beta_exponent(
                            orientation, flux, first, add(second, third)
                        )
                    ) % MOD
                    cocycle_residual = max(cocycle_residual,
                                            (left - right) % MOD)
                    equations += 1
    return {
        "two_cocycle_equations": equations,
        "two_cocycle_exponent_residual": cocycle_residual,
        "determinant_commutator_exponent_residual": determinant_residual,
        "radical_size_histogram": {
            str(size): count for size, count in sorted(radical_sizes.items())
        },
    }


def operator_hexagon_audit(sectors):
    maximum_residual = 0.0
    central_eigenvalue_residual = 0.0
    equations = 0
    qutrit_equations = 0
    character_formula_residual = 0.0
    for sector in sectors:
        identity = np.eye(sector.dimension, dtype=complex)
        expected_central = (
            1.0 if sector.flux == ZERO else OMEGA ** sector.label
        )
        central_eigenvalue_residual = max(
            central_eigenvalue_residual,
            float(np.max(np.abs(
                sector.operator(sector.flux) - expected_central * identity
            ))),
        )
        for first in GROUP:
            if sector.flux != ZERO:
                multiple = next((coefficient for coefficient in range(MOD)
                                 if first == scale(coefficient, sector.flux)),
                                None)
                expected_character = (
                    3 * OMEGA ** (sector.label * multiple)
                    if multiple is not None else 0.0
                )
                character_formula_residual = max(
                    character_formula_residual,
                    abs(sector.character(first) - expected_character),
                )
            for second in GROUP:
                expected = (
                    OMEGA ** beta_exponent(
                        sector.orientation, sector.flux, first, second
                    )
                    * sector.operator(add(first, second))
                )
                maximum_residual = max(
                    maximum_residual,
                    float(np.max(np.abs(
                        sector.operator(first) @ sector.operator(second)
                        - expected
                    ))),
                )
                equations += 1
                if sector.dimension == 3:
                    qutrit_equations += 1
    return {
        "center_half_braiding_hexagons": equations,
        "operator_valued_qutrit_hexagons": qutrit_equations,
        "maximum_operator_residual": maximum_residual,
        "central_flux_eigenvalue_residual": central_eigenvalue_residual,
        "projective_character_formula_residual": character_formula_residual,
    }


def fusion_and_modular_audit(sectors):
    count = len(sectors)
    characters = np.asarray([
        [sector.character(element) for element in GROUP]
        for sector in sectors
    ], dtype=complex)
    dimensions = np.asarray([sector.dimension for sector in sectors], dtype=int)
    twists = np.asarray([sector.twist() for sector in sectors], dtype=complex)

    targets_by_flux = {}
    for index, sector in enumerate(sectors):
        targets_by_flux.setdefault(sector.flux, []).append(index)

    fusion = np.zeros((count, count, count), dtype=np.int8)
    character_integrality_residual = 0.0
    for first, first_sector in enumerate(sectors):
        for second, second_sector in enumerate(sectors):
            output_flux = add(first_sector.flux, second_sector.flux)
            product_character = characters[first] * characters[second]
            for target in targets_by_flux[output_flux]:
                raw = np.vdot(characters[target], product_character) / len(GROUP)
                multiplicity = int(round(float(np.real(raw))))
                character_integrality_residual = max(
                    character_integrality_residual,
                    abs(raw - multiplicity),
                )
                if multiplicity < 0:
                    raise AssertionError("negative fusion multiplicity")
                fusion[first, second, target] = multiplicity

    sector_index = {}
    for index, sector in enumerate(sectors):
        if sector.flux == ZERO:
            sector_index[("charge", sector.label)] = index
        else:
            sector_index[("dyon", sector.flux, sector.label)] = index

    def compact_prediction(first_sector, second_sector):
        first_flux = first_sector.flux
        second_flux = second_sector.flux
        if first_flux == ZERO and second_flux == ZERO:
            label = add(first_sector.label, second_sector.label)
            return {sector_index[("charge", label)]: 1}
        if first_flux == ZERO:
            label = (second_sector.label
                     + dot(first_sector.label, second_flux)) % MOD
            return {sector_index[("dyon", second_flux, label)]: 1}
        if second_flux == ZERO:
            label = (first_sector.label
                     + dot(second_sector.label, first_flux)) % MOD
            return {sector_index[("dyon", first_flux, label)]: 1}

        output_flux = add(first_flux, second_flux)
        if second_flux == first_flux:
            label = 2 * (first_sector.label + second_sector.label) % MOD
            return {sector_index[("dyon", output_flux, label)]: 3}
        if second_flux == scale(2, first_flux):
            target_value = (first_sector.label
                            + 2 * second_sector.label) % MOD
            return {
                sector_index[("charge", charge)]: 1
                for charge in GROUP if dot(charge, first_flux) == target_value
            }
        return {
            sector_index[("dyon", output_flux, label)]: 1
            for label in range(MOD)
        }

    compact_rule_residual = 0
    compact_rule_pairs = Counter()
    for first, first_sector in enumerate(sectors):
        for second, second_sector in enumerate(sectors):
            prediction = compact_prediction(first_sector, second_sector)
            predicted_row = np.zeros(count, dtype=int)
            for target, multiplicity in prediction.items():
                predicted_row[target] = multiplicity
            compact_rule_residual = max(
                compact_rule_residual,
                int(np.max(np.abs(fusion[first, second].astype(int)
                                  - predicted_row))),
            )
            if first_sector.flux == ZERO and second_sector.flux == ZERO:
                compact_rule_pairs["charge_charge"] += 1
            elif first_sector.flux == ZERO or second_sector.flux == ZERO:
                compact_rule_pairs["charge_dyon"] += 1
            elif second_sector.flux == first_sector.flux:
                compact_rule_pairs["same_flux_dyons"] += 1
            elif second_sector.flux == scale(2, first_sector.flux):
                compact_rule_pairs["opposite_flux_dyons"] += 1
            else:
                compact_rule_pairs["independent_flux_dyons"] += 1

    fusion_dimension_residual = float(np.max(np.abs(
        np.einsum("abc,c->ab", fusion, dimensions)
        - np.outer(dimensions, dimensions)
    )))
    fusion_commutativity_residual = int(np.max(np.abs(
        fusion.astype(int) - np.swapaxes(fusion.astype(int), 0, 1)
    )))

    total_dimension = float(np.sqrt(np.sum(dimensions ** 2)))
    balancing_s = np.einsum("abc,c->ab", fusion,
                            twists * dimensions).astype(complex)
    balancing_s /= (
        total_dimension * np.outer(twists, twists)
    )
    s_symmetry_residual = float(np.max(np.abs(balancing_s - balancing_s.T)))
    s_unitarity_residual = float(np.max(np.abs(
        balancing_s @ balancing_s.conjugate().T - np.eye(count)
    )))

    vacuum = next(index for index, sector in enumerate(sectors)
                  if sector.flux == ZERO and sector.label == ZERO)
    duals = []
    for first in range(count):
        candidates = [second for second in range(count)
                      if fusion[first, second, vacuum] == 1]
        if len(candidates) != 1:
            raise AssertionError("fusion did not define a unique dual")
        duals.append(candidates[0])
    charge_conjugation = np.zeros((count, count), dtype=complex)
    for first, dual in enumerate(duals):
        charge_conjugation[first, dual] = 1.0
    s_squared_residual = float(np.max(np.abs(
        balancing_s @ balancing_s - charge_conjugation
    )))

    verlinde_residual = 0.0
    denominators = balancing_s[vacuum]
    for first in range(count):
        prediction = (
            balancing_s
            @ np.diag(balancing_s[first] / denominators)
            @ balancing_s.conjugate().T
        )
        verlinde_residual = max(
            verlinde_residual,
            float(np.max(np.abs(prediction - fusion[first]))),
        )

    gauss_sum = np.sum(dimensions ** 2 * twists)
    gauss_center_residual = abs(gauss_sum - total_dimension)
    twist_histogram = Counter()
    for twist in twists:
        exponent = min(range(MOD), key=lambda value: abs(twist - OMEGA ** value))
        twist_histogram[exponent] += 1
    fusion_histogram = Counter(int(value) for value in fusion.flatten() if value)

    # The sector generated by the neutral full-flux qutrit.  It consists of
    # the support charges t_F=0 and the two conjugate fluxes +/-F at label 0.
    full_flux = (1, 0, 0)
    opposite_full_flux = scale(2, full_flux)
    cst_axis = [
        index for index, sector in enumerate(sectors)
        if ((sector.flux == ZERO and sector.label[0] == 0)
            or (sector.flux in (full_flux, opposite_full_flux)
                and sector.label == 0))
    ]
    cst_axis_set = set(cst_axis)
    cst_axis_closure_residual = 0
    for first in cst_axis:
        for second in cst_axis:
            for target in range(count):
                if target not in cst_axis_set:
                    cst_axis_closure_residual = max(
                        cst_axis_closure_residual,
                        int(fusion[first, second, target]),
                    )
    cst_axis_symmetric_residual = max(
        abs(balancing_s[first, second]
            - dimensions[first] * dimensions[second] / total_dimension)
        for first in cst_axis for second in cst_axis
    )
    cst_axis_twist_residual = max(abs(twists[index] - 1.0)
                                  for index in cst_axis)
    muger_centralizer = [
        target for target in range(count)
        if all(abs(balancing_s[source, target]
                   - dimensions[source] * dimensions[target] / total_dimension)
               < TOL for source in cst_axis)
    ]
    cst_axis_dimension = int(np.sum(dimensions[cst_axis] ** 2))

    return {
        "simple_sector_count": count,
        "dimension_histogram": {
            str(dimension): int(np.sum(dimensions == dimension))
            for dimension in sorted(set(dimensions))
        },
        "sum_squared_quantum_dimensions": int(np.sum(dimensions ** 2)),
        "total_quantum_dimension": total_dimension,
        "twist_exponent_histogram": {
            str(exponent): count
            for exponent, count in sorted(twist_histogram.items())
        },
        "fusion_nonzero_multiplicity_histogram": {
            str(multiplicity): count
            for multiplicity, count in sorted(fusion_histogram.items())
        },
        "maximum_fusion_multiplicity": int(np.max(fusion)),
        "compact_fusion_rule_residual": compact_rule_residual,
        "compact_fusion_pair_histogram": dict(compact_rule_pairs),
        "projective_character_integrality_residual": float(
            character_integrality_residual
        ),
        "fusion_dimension_residual": fusion_dimension_residual,
        "fusion_commutativity_residual": fusion_commutativity_residual,
        "S_symmetry_residual": s_symmetry_residual,
        "S_unitarity_residual": s_unitarity_residual,
        "S_squared_charge_conjugation_residual": s_squared_residual,
        "Verlinde_residual": verlinde_residual,
        "Gauss_sum_real": float(np.real(gauss_sum)),
        "Gauss_sum_imag": float(np.imag(gauss_sum)),
        "Gauss_sum_center_residual": float(gauss_center_residual),
        "chiral_central_charge_mod_8": 0,
        "CST_full_flux_axis": {
            "simple_sector_count": len(cst_axis),
            "dimension_histogram": {
                "1": int(np.sum(dimensions[cst_axis] == 1)),
                "3": int(np.sum(dimensions[cst_axis] == 3)),
            },
            "categorical_dimension": cst_axis_dimension,
            "fusion_closure_residual": cst_axis_closure_residual,
            "twist_one_residual": float(cst_axis_twist_residual),
            "symmetric_monodromy_residual": float(
                cst_axis_symmetric_residual
            ),
            "Muger_centralizer_sector_count": len(muger_centralizer),
            "Muger_centralizer_equals_axis": set(muger_centralizer)
                == cst_axis_set,
            "fusion_signature": [
                "nine Z3^2 support charges act trivially on A and B",
                "A*A = 3 B",
                "B*B = 3 A",
                "A*B = sum of all nine support charges",
            ],
            "identification": (
                "Tannakian Lagrangian fusion sector with the representation "
                "ring of the exponent-three Heisenberg group of order 27"
            ),
        },
    }


def orientation_audit(orientation):
    sectors = build_sectors(orientation)
    transgression = transgression_audit(orientation)
    hexagons = operator_hexagon_audit(sectors)
    modular = fusion_and_modular_audit(sectors)
    full_flux = (1, 0, 0)
    full_flux_sectors = [sector for sector in sectors
                         if sector.flux == full_flux]
    restriction_residual = 0.0
    for element in GROUP:
        if element[0] != 0:
            continue
        for first in full_flux_sectors:
            for second in full_flux_sectors:
                restriction_residual = max(
                    restriction_residual,
                    float(np.max(np.abs(
                        first.operator(element) - second.operator(element)
                    ))),
                )
    return {
        "orientation": orientation,
        "transgression": transgression,
        "operator_hexagons": hexagons,
        "modular_completion": modular,
        "CST_qutrit_extension_ambiguity": {
            "support_restriction_residual_across_three_labels":
                restriction_residual,
            "full_flux_extensions": [
                {
                    "label": sector.label,
                    "topological_spin_exponent": sector.label,
                }
                for sector in full_flux_sectors
            ],
            "interpretation": (
                "The earlier support-Weyl qutrit is the identical restriction "
                "of three distinct full center sectors; CST support data alone "
                "does not select the central-flux phase/topological spin."
            ),
        },
        "sectors": [sector.record() for sector in sectors],
    }


def run_test():
    audits = [orientation_audit(orientation) for orientation in (1, 2)]
    return {
        "experiment": "twisted center of the certified Z3^3 associator",
        "group": "Z3^3",
        "group_order": len(GROUP),
        "completion": "Z(Vec_G^alpha), treated as a conditional candidate",
        "orientation_audits": audits,
        "interpretation": (
            "Each nonzero flux has radical <g> and three irreducible qutrit "
            "charges.  Together with the 27 electric charges this gives a "
            "105-sector non-pointed modular completion."
        ),
    }


def main():
    result = run_test()
    print("=== twisted Z3^3 center ===")
    for audit in result["orientation_audits"]:
        transgression = audit["transgression"]
        hexagons = audit["operator_hexagons"]
        modular = audit["modular_completion"]
        print("j=%d sectors / dimensions          : %d / %s" % (
            audit["orientation"], modular["simple_sector_count"],
            modular["dimension_histogram"],
        ))
        print("    radical histogram / D^2       : %s / %d" % (
            transgression["radical_size_histogram"],
            modular["sum_squared_quantum_dimensions"],
        ))
        print("    operator hexagons / residual  : %d / %.3e" % (
            hexagons["center_half_braiding_hexagons"],
            hexagons["maximum_operator_residual"],
        ))
        print("    S unitary / Verlinde residual : %.3e / %.3e" % (
            modular["S_unitarity_residual"],
            modular["Verlinde_residual"],
        ))
        print("    twists / max fusion mult      : %s / %d" % (
            modular["twist_exponent_histogram"],
            modular["maximum_fusion_multiplicity"],
        ))

    failures = []
    for audit in result["orientation_audits"]:
        transgression = audit["transgression"]
        hexagons = audit["operator_hexagons"]
        modular = audit["modular_completion"]
        failures.extend([
            transgression["two_cocycle_exponent_residual"] != 0,
            transgression["determinant_commutator_exponent_residual"] != 0,
            transgression["radical_size_histogram"] != {"3": 26, "27": 1},
            hexagons["maximum_operator_residual"] > TOL,
            hexagons["central_flux_eigenvalue_residual"] > TOL,
            hexagons["projective_character_formula_residual"] > TOL,
            modular["simple_sector_count"] != 105,
            modular["dimension_histogram"] != {"1": 27, "3": 78},
            modular["sum_squared_quantum_dimensions"] != 729,
            abs(modular["total_quantum_dimension"] - 27.0) > TOL,
            modular["twist_exponent_histogram"]
                != {"0": 53, "1": 26, "2": 26},
            modular["projective_character_integrality_residual"] > TOL,
            modular["compact_fusion_rule_residual"] != 0,
            modular["fusion_dimension_residual"] > TOL,
            modular["fusion_commutativity_residual"] != 0,
            modular["S_symmetry_residual"] > TOL,
            modular["S_unitarity_residual"] > TOL,
            modular["S_squared_charge_conjugation_residual"] > TOL,
            modular["Verlinde_residual"] > TOL,
            modular["Gauss_sum_center_residual"] > TOL,
            modular["CST_full_flux_axis"]["simple_sector_count"] != 11,
            modular["CST_full_flux_axis"]["dimension_histogram"]
                != {"1": 9, "3": 2},
            modular["CST_full_flux_axis"]["categorical_dimension"] != 27,
            modular["CST_full_flux_axis"]["fusion_closure_residual"] != 0,
            modular["CST_full_flux_axis"]["twist_one_residual"] > TOL,
            modular["CST_full_flux_axis"]["symmetric_monodromy_residual"]
                > TOL,
            not modular["CST_full_flux_axis"]
                ["Muger_centralizer_equals_axis"],
            audit["CST_qutrit_extension_ambiguity"]
                ["support_restriction_residual_across_three_labels"] > TOL,
        ])
    if any(failures):
        raise AssertionError("twisted-center audit failed")

    output = HERE / "support_twisted_center.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
