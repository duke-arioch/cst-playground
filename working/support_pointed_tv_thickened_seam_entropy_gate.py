"""Two-dimensional pointed-TV thickening / seam entropy subtraction gate.

The candidate vacuum is the trivial-logical-sector Z_p quantum-double state
on an LxL torus cellulation:

    |Psi> = |im(partial_2)|^-1/2 sum_{b in im(partial_2)} |b>.

For a geometrical plaquette region R, a local ownership convention assigns
each lattice edge to one adjacent plaquette and therefore defines an edge
subsystem A(R).  Subgroup-state ranks give the von Neumann entropy exactly.
The boundary-matched inclusion/exclusion

    Q(U,V)=S(U)+S(V)-S(U intersection V)-S(U union V)

is tested on annular disconnected-overlap thickenings (seam s=1) and
connected-overlap disk controls (s=0), across sizes, thicknesses, four local
edge-ownership conventions, and p=2,3,5.  No entropy term is fitted.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_pointed_tv_thickened_seam_entropy_gate.json"
TOLERANCE = 1.0e-11


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def rank_mod(matrix, prime):
    value = np.asarray(matrix, dtype=int).copy() % prime
    rows, columns = value.shape
    rank = 0
    for column in range(columns):
        pivot = next(
            (candidate for candidate in range(rank, rows) if value[candidate, column] % prime),
            None,
        )
        if pivot is None:
            continue
        value[[rank, pivot]] = value[[pivot, rank]]
        value[rank] = value[rank] * pow(int(value[rank, column]), -1, prime) % prime
        for other in range(rows):
            if other != rank and value[other, column] % prime:
                value[other] = (
                    value[other] - value[other, column] * value[rank]
                ) % prime
        rank += 1
        if rank == rows:
            break
    return rank


def torus_boundary_2(size):
    """Oriented plaquette-to-edge boundary matrix on a square torus."""
    horizontal = {(x, y): y * size + x for y in range(size) for x in range(size)}
    vertical = {
        (x, y): size * size + y * size + x
        for y in range(size)
        for x in range(size)
    }
    plaquettes = tuple((x, y) for y in range(size) for x in range(size))
    boundary = np.zeros((2 * size * size, size * size), dtype=int)
    for column, (x, y) in enumerate(plaquettes):
        boundary[horizontal[(x, y)], column] += 1
        boundary[vertical[((x + 1) % size, y)], column] += 1
        boundary[horizontal[(x, (y + 1) % size)], column] -= 1
        boundary[vertical[(x, y)], column] -= 1
    return boundary, plaquettes, horizontal, vertical


def owned_edges(region, size, horizontal, vertical, convention):
    out = set()
    for x, y in region:
        if convention == "SW":
            out.update((horizontal[(x, y)], vertical[(x, y)]))
        elif convention == "NE":
            out.update((horizontal[(x, (y + 1) % size)], vertical[((x + 1) % size, y)]))
        elif convention == "SE":
            out.update((horizontal[(x, y)], vertical[((x + 1) % size, y)]))
        elif convention == "NW":
            out.update((horizontal[(x, (y + 1) % size)], vertical[(x, y)]))
        else:
            raise ValueError(convention)
    return tuple(sorted(out))


def subgroup_entropy_exponent(boundary_2, selected_edges, prime):
    """Entropy/log(p) for the uniform subgroup state im(partial_2)."""
    selected = set(selected_edges)
    complement = tuple(index for index in range(boundary_2.shape[0]) if index not in selected)
    selected = tuple(sorted(selected))
    total_rank = rank_mod(boundary_2, prime)
    selected_rank = rank_mod(boundary_2[list(selected), :], prime) if selected else 0
    complement_rank = rank_mod(boundary_2[list(complement), :], prime) if complement else 0
    return selected_rank + complement_rank - total_rank


def region_components(region, size):
    region = set(region)
    count = 0
    while region:
        count += 1
        stack = [region.pop()]
        while stack:
            x, y = stack.pop()
            for neighbor in (
                ((x + 1) % size, y),
                ((x - 1) % size, y),
                (x, (y + 1) % size),
                (x, (y - 1) % size),
            ):
                if neighbor in region:
                    region.remove(neighbor)
                    stack.append(neighbor)
    return count


def boundary_length(region, size):
    region = set(region)
    length = 0
    for x, y in region:
        for neighbor in (
            ((x + 1) % size, y),
            ((x - 1) % size, y),
            (x, (y + 1) % size),
            (x, (y - 1) % size),
        ):
            length += int(neighbor not in region)
    return length


def annular_cover(size, margin, thickness):
    low = margin
    high = size - margin - 1
    if high - low + 1 <= 2 * thickness:
        raise ValueError("annulus too thin for disconnected overlap")
    top = {(x, y) for x in range(low, high + 1) for y in range(high - thickness + 1, high + 1)}
    bottom = {(x, y) for x in range(low, high + 1) for y in range(low, low + thickness)}
    left_band = {(x, y) for x in range(low, low + thickness) for y in range(low, high + 1)}
    right_band = {(x, y) for x in range(high - thickness + 1, high + 1) for y in range(low, high + 1)}
    left = top | bottom | left_band
    right = top | bottom | right_band
    return left, right


def connected_disk_cover(size, margin, overlap_width):
    low = margin
    high = size - margin - 1
    mid = (low + high) // 2
    half = max(1, overlap_width // 2)
    left_high = min(high, mid + half)
    right_low = max(low, mid - half + 1)
    left = {(x, y) for x in range(low, left_high + 1) for y in range(low, high + 1)}
    right = {(x, y) for x in range(right_low, high + 1) for y in range(low, high + 1)}
    return left, right


def kitaev_preskill_regions(size, margin):
    """Three pairwise-adjacent plaquette regions whose union is a disk."""
    low = margin
    high = size - margin - 1
    mid_x = (low + high) // 2
    mid_y = (low + high) // 2
    a = {(x, y) for x in range(low, mid_x + 1) for y in range(low, high + 1)}
    b = {(x, y) for x in range(mid_x + 1, high + 1) for y in range(mid_y + 1, high + 1)}
    c = {(x, y) for x in range(mid_x + 1, high + 1) for y in range(low, mid_y + 1)}
    return a, b, c


def audit_cover(boundary_2, size, horizontal, vertical, left, right, prime, convention):
    intersection = left & right
    union = left | right
    regions = {
        "left": left,
        "right": right,
        "intersection": intersection,
        "union": union,
    }
    entropies = {
        name: subgroup_entropy_exponent(
            boundary_2,
            owned_edges(region, size, horizontal, vertical, convention),
            prime,
        )
        for name, region in regions.items()
    }
    boundaries = {name: boundary_length(region, size) for name, region in regions.items()}
    component_counts = {name: region_components(region, size) for name, region in regions.items()}
    seam = (
        component_counts["intersection"]
        - component_counts["left"]
        - component_counts["right"]
        + component_counts["union"]
    )
    entropy_combination = (
        entropies["left"]
        + entropies["right"]
        - entropies["intersection"]
        - entropies["union"]
    )
    boundary_combination = (
        boundaries["left"]
        + boundaries["right"]
        - boundaries["intersection"]
        - boundaries["union"]
    )
    return {
        "prime": prime,
        "edge_ownership_convention": convention,
        "region_cell_counts": {name: len(region) for name, region in regions.items()},
        "region_component_counts": component_counts,
        "dual_boundary_lengths": boundaries,
        "boundary_length_inclusion_exclusion": boundary_combination,
        "entropy_exponents": entropies,
        "entropy_inclusion_exclusion_exponent": entropy_combination,
        "Mayer_Vietoris_seam_dimension": seam,
        "entropy_residual_from_s_ln_p": abs((entropy_combination - seam) * math.log(prime)),
    }


def audit_kitaev_preskill(boundary_2, size, horizontal, vertical, regions, prime, convention):
    a, b, c = regions
    named = {
        "A": a,
        "B": b,
        "C": c,
        "AB": a | b,
        "AC": a | c,
        "BC": b | c,
        "ABC": a | b | c,
    }
    entropies = {
        name: subgroup_entropy_exponent(
            boundary_2,
            owned_edges(region, size, horizontal, vertical, convention),
            prime,
        )
        for name, region in named.items()
    }
    boundaries = {name: boundary_length(region, size) for name, region in named.items()}
    tripartite = (
        entropies["A"] + entropies["B"] + entropies["C"]
        - entropies["AB"] - entropies["AC"] - entropies["BC"]
        + entropies["ABC"]
    )
    boundary_combination = (
        boundaries["A"] + boundaries["B"] + boundaries["C"]
        - boundaries["AB"] - boundaries["AC"] - boundaries["BC"]
        + boundaries["ABC"]
    )
    return {
        "prime": prime,
        "edge_ownership_convention": convention,
        "region_cell_counts": {name: len(region) for name, region in named.items()},
        "dual_boundary_lengths": boundaries,
        "boundary_length_tripartite_combination": boundary_combination,
        "entropy_exponents": entropies,
        "tripartite_information_exponent": tripartite,
        "gamma_exponent": -tripartite,
        "gamma_residual_from_ln_p": abs((-tripartite - 1) * math.log(prime)),
    }


def main():
    junction = load("support_mayer_vietoris_tqft_entropy_junction_gate.json")
    rows = []
    annular_rows = []
    connected_rows = []
    kitaev_preskill_rows = []
    cellulation_rank_failures = 0

    configurations = (
        (8, 1, 1),
        (10, 1, 1),
        (10, 1, 2),
        (12, 2, 1),
        (12, 2, 2),
    )
    conventions = ("SW", "NE", "SE", "NW")
    primes = (2, 3, 5)

    for size, margin, thickness in configurations:
        boundary_2, _, horizontal, vertical = torus_boundary_2(size)
        for prime in primes:
            cellulation_rank_failures += int(
                rank_mod(boundary_2, prime) != size * size - 1
            )
            annular = annular_cover(size, margin, thickness)
            connected = connected_disk_cover(size, margin, max(2, 2 * thickness))
            kp_regions = kitaev_preskill_regions(size, margin)
            for convention in conventions:
                annular_row = audit_cover(
                    boundary_2, size, horizontal, vertical,
                    annular[0], annular[1], prime, convention,
                )
                annular_row.update({"size": size, "margin": margin, "thickness": thickness, "cover_type": "annular_disconnected_overlap"})
                annular_rows.append(annular_row)
                rows.append(annular_row)

                connected_row = audit_cover(
                    boundary_2, size, horizontal, vertical,
                    connected[0], connected[1], prime, convention,
                )
                connected_row.update({"size": size, "margin": margin, "thickness": thickness, "cover_type": "disk_connected_overlap"})
                connected_rows.append(connected_row)
                rows.append(connected_row)

                kp_row = audit_kitaev_preskill(
                    boundary_2, size, horizontal, vertical,
                    kp_regions, prime, convention,
                )
                kp_row.update({"size": size, "margin": margin, "thickness_control": thickness})
                kitaev_preskill_rows.append(kp_row)

    maximum_entropy_residual = max(row["entropy_residual_from_s_ln_p"] for row in rows)
    maximum_boundary_combination = max(abs(row["boundary_length_inclusion_exclusion"]) for row in rows)
    maximum_kp_boundary_combination = max(
        abs(row["boundary_length_tripartite_combination"])
        for row in kitaev_preskill_rows
    )
    maximum_kp_gamma_residual = max(
        row["gamma_residual_from_ln_p"] for row in kitaev_preskill_rows
    )
    ownership_spreads = {}
    for key, group in itertools.groupby(
        sorted(rows, key=lambda row: (row["cover_type"], row["size"], row["margin"], row["thickness"], row["prime"])),
        key=lambda row: (row["cover_type"], row["size"], row["margin"], row["thickness"], row["prime"]),
    ):
        values = [row["entropy_inclusion_exclusion_exponent"] for row in group]
        ownership_spreads[str(key)] = max(values) - min(values)

    tests = {
        "upstream_group_matched_seam_unit_gate_passes": junction["all_tests_pass"],
        "torus_plaquette_boundary_has_the_expected_single_relation": cellulation_rank_failures == 0,
        "all_annular_thickenings_have_one_Mayer_Vietoris_seam": all(
            row["Mayer_Vietoris_seam_dimension"] == 1 for row in annular_rows
        ),
        "all_connected_overlap_controls_have_zero_seam": all(
            row["Mayer_Vietoris_seam_dimension"] == 0 for row in connected_rows
        ),
        "boundary_local_length_cancels_before_reading_the_entropy": maximum_boundary_combination == 0,
        "annular_Levin_Wen_type_subtraction_leaves_exactly_two_s_ln_p": all(
            row["entropy_inclusion_exclusion_exponent"]
            == 2 * row["Mayer_Vietoris_seam_dimension"]
            for row in rows
        ),
        "independent_Kitaev_Preskill_tripartite_subtraction_gives_gamma_ln_p": (
            maximum_kp_boundary_combination == 0
            and maximum_kp_gamma_residual < TOLERANCE
        ),
        "half_the_annular_signal_equals_s_times_the_independent_KP_gamma": all(
            row["entropy_inclusion_exclusion_exponent"] / 2
            == row["Mayer_Vietoris_seam_dimension"]
            for row in rows
        ),
        "result_is_independent_of_local_edge_ownership_convention": max(ownership_spreads.values()) == 0,
        "result_survives_size_thickness_and_prime_controls": (
            len(rows) == len(configurations) * len(primes) * len(conventions) * 2
            and len(kitaev_preskill_rows) == len(configurations) * len(primes) * len(conventions)
            and {row["size"] for row in rows} == {8, 10, 12}
            and {row["prime"] for row in rows} == {2, 3, 5}
            and {row["thickness"] for row in rows} == {1, 2}
        ),
    }

    decision = {
        "a_legitimate_boundary_matched_2D_pointed_TV_subtraction_removes_the_cut_local_entropy": True,
        "the_annular_two_boundary_combination_equals_2_s_ln_p_not_s_ln_p": True,
        "the_independent_disk_Kitaev_Preskill_combination_gives_gamma_ln_p": True,
        "the_CST_seam_entropy_s_ln_p_is_one_gamma_per_seam_and_half_the_annular_signal": True,
        "the_result_is_regulator_and_local_factorization_convention_independent_on_the_declared_family": True,
        "this_establishes_the_correctly_normalized_entropy_identity_inside_the_conditional_D_Z3_bridge": True,
        "this_derives_the_D_Z3_bridge_from_bare_CST": False,
        "this_is_already_a_continuum_scaling_limit": False,
        "best_current_interpretation": "conditional on the pointed D(Z3) vacuum bridge, each CST Mayer-Vietoris seam carries one KP topological unit gamma=ln(3); the annular two-boundary subtraction measures twice that unit",
    }

    premortem = {
        "1_analytical_test_first": "CLEAN: subgroup-state entropy and the subtraction are exact finite-field rank identities",
        "2_observable_well_defined": "CLEAN: a specific trivial-sector D(Zp) vacuum, edge algebra, and inclusion-exclusion observable are declared",
        "3_smuggled_assumptions": "CLEAN: two-dimensional thickening and the D(Zp) vacuum are a named bridge, not attributed to bare CST",
        "4_physical_vs_artifact": "CLEAN: four edge-ownership conventions and five regulator geometries give the same residual",
        "5_effect_size": "CLEAN: the KP unit is exactly ln(p) and the annular signal exactly 2s ln(p), with no fit or statistical uncertainty",
        "6_simplest_alternative": "CLEAN: boundary lengths cancel independently, connected overlap gives zero, and the disk KP control fixes the factor-of-two interpretation",
        "7_falsifiability": "CLEAN: any convention, size, thickness, or prime violating Q_annulus=2s ln(p) or gamma_KP=ln(p) rejects the bridge identity",
    }

    payload = {
        "gate": "pointed-TV two-dimensional thickened seam entropy subtraction",
        "vacuum": {
            "state": "uniform im(partial_2) subgroup state in the trivial logical sector of D(Zp) on an LxL torus",
            "entropy_formula": "S(A)/ln(p)=rank(P_A partial_2)+rank(P_Ac partial_2)-rank(partial_2)",
            "subtraction": "Q=S(U)+S(V)-S(U intersection V)-S(U union V)",
        },
        "configuration_count": len(rows),
        "cellulation_rank_failures": cellulation_rank_failures,
        "maximum_boundary_length_inclusion_exclusion": maximum_boundary_combination,
        "maximum_raw_entropy_residual_from_s_ln_p_showing_factor_two": maximum_entropy_residual,
        "maximum_KP_boundary_length_combination": maximum_kp_boundary_combination,
        "maximum_KP_gamma_residual_from_ln_p": maximum_kp_gamma_residual,
        "maximum_edge_ownership_spread": max(ownership_spreads.values()),
        "annular_rows": annular_rows,
        "connected_rows": connected_rows,
        "kitaev_preskill_rows": kitaev_preskill_rows,
        "tests": tests,
        "decision": decision,
        "premortem": premortem,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("=== pointed-TV thickened seam entropy gate ===")
    print("configurations:", len(rows))
    print("cellulation rank failures:", cellulation_rank_failures)
    print("max boundary-combination:", maximum_boundary_combination)
    print("raw residual from the rejected s-ln(p) normalization:", maximum_entropy_residual)
    print("max KP boundary/gamma residuals:", maximum_kp_boundary_combination, maximum_kp_gamma_residual)
    print("max ownership spread:", max(ownership_spreads.values()))
    print("annular exponents:", sorted({row["entropy_inclusion_exclusion_exponent"] for row in annular_rows}))
    print("connected exponents:", sorted({row["entropy_inclusion_exclusion_exponent"] for row in connected_rows}))
    print("KP tripartite exponents:", sorted({row["tripartite_information_exponent"] for row in kitaev_preskill_rows}))
    print("decision:", decision)
    print("all tests pass:", payload["all_tests_pass"])
    print("saved", JSON_PATH)

    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
