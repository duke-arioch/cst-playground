"""Three-event sewing for two overlapping partial tops.

Start with one full top A above three middles.  Add three incomparable events:
a second full top F, P above middles {0,1}, and Q above {1,2}.  The script
checks the actual incidence homology, covariance of the product carrier
M36=M3(A)xM3(F)xM2(P)xM2(Q), all six coherent birth orders, and holonomy around
the growth-order permutohedron.
"""

import itertools
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
coherent = runpy.run_path(str(HERE / "coherent_weyl_interchanger.py"),
                          run_name="coherent_connection_module")
mixed = coherent["mixed"]
TRIANGLE = coherent["TRIANGLE"]
PAIR = coherent["PAIR"]
OMEGA = coherent["OMEGA"]
MOD = 3
TOL = coherent["TOL"]


# Vertices: b,m0,m1,m2,A,F,P01,Q12.
EDGES = (
    (0, 1), (0, 2), (0, 3),
    (1, 4), (2, 4), (3, 4),
    (1, 5), (2, 5), (3, 5),
    (1, 6), (2, 6),
    (2, 7), (3, 7),
)
EVENT_DATA = {
    "F": (5, (6, 7, 8)),
    "P": (6, (9, 10)),
    "Q": (7, (11, 12)),
}
ORDERS = tuple(itertools.permutations(("F", "P", "Q")))


def incidence():
    matrix = np.zeros((8, 13), dtype=int)
    for edge, (source, target) in enumerate(EDGES):
        matrix[source, edge] = -1
        matrix[target, edge] = 1
    return matrix % MOD


def cycle_basis():
    cycles = np.zeros((13, 6), dtype=int)
    paths = (
        ((0, 3), (1, 4)),
        ((1, 4), (2, 5)),
        ((0, 6), (1, 7)),
        ((1, 7), (2, 8)),
        ((0, 9), (1, 10)),
        ((1, 11), (2, 12)),
    )
    for column, (positive, negative) in enumerate(paths):
        cycles[list(positive), column] = 1
        cycles[list(negative), column] = -1
    return cycles % MOD


INCIDENCE = incidence()
CYCLES = cycle_basis()


def cycle_rank_for(events):
    vertices = {0, 1, 2, 3, 4}
    edges = set(range(6))
    for event in events:
        vertex, new_edges = EVENT_DATA[event]
        vertices.add(vertex)
        edges.update(new_edges)
    submatrix = INCIDENCE[np.ix_(sorted(vertices), sorted(edges))]
    incidence_rank = mixed["base"]["mod_rank"](submatrix)
    return len(edges) - incidence_rank


def solve_cycle_coordinates(vector):
    for coefficients in itertools.product(range(MOD), repeat=6):
        candidate = np.asarray(coefficients, dtype=int)
        if np.array_equal((CYCLES @ candidate) % MOD, vector % MOD):
            return candidate
    raise ValueError("edge vector is outside the displayed cycle span")


def induced_cycle_action(vertex_permutation):
    edge_lookup = {edge: index for index, edge in enumerate(EDGES)}
    edge_action = np.zeros((13, 13), dtype=int)
    for old, (source, target) in enumerate(EDGES):
        mapped = (vertex_permutation[source], vertex_permutation[target])
        new = edge_lookup[mapped]
        edge_action[new, old] = 1
    return np.column_stack([
        solve_cycle_coordinates((edge_action @ CYCLES[:, column]) % MOD)
        for column in range(6)
    ]) % MOD


def product_carrier():
    return tuple(tuple(a + f + p + q)
                 for a in TRIANGLE for f in TRIANGLE
                 for p in PAIR for q in PAIR)


def affine_covariance_witness(carrier, linear):
    original = [tuple(point) for point in carrier]
    original_set = set(original)
    transformed = [tuple((linear @ np.asarray(point, dtype=int)) % MOD)
                   for point in carrier]
    for target in original:
        shift = tuple((np.asarray(transformed[0])
                       - np.asarray(target)) % MOD)
        shifted_back = [tuple((np.asarray(point) - np.asarray(shift)) % MOD)
                        for point in transformed]
        if set(shifted_back) == original_set:
            return {
                "shift": shift,
                "permutation": tuple(original.index(point)
                                     for point in shifted_back),
            }
    return None


def canonical_birth_isometry(order, vectors):
    matrix = np.eye(3, dtype=complex)
    raw_labels = ["A"]
    raw_shape = [3]
    block_data = {
        "F": (("F", "RF"), (3, 9)),
        "P": (("P", "RP"), (2, 3)),
        "Q": (("Q", "RQ"), (2, 3)),
    }
    for event in order:
        matrix = np.kron(matrix, vectors[event])
        labels, shape = block_data[event]
        raw_labels.extend(labels)
        raw_shape.extend(shape)
    raw_labels.append("input")
    raw_shape.append(3)
    target_labels = ("A", "F", "RF", "P", "RP", "Q", "RQ", "input")
    permutation = tuple(raw_labels.index(label) for label in target_labels)
    return np.transpose(matrix.reshape(raw_shape), permutation)


def path_phase(order, coupling_p, coupling_q):
    full_position = order.index("F")
    phase = np.ones((3, 3, 2, 2), dtype=complex)
    for ancestor in range(3):
        for full in range(3):
            for partial_p in range(2):
                for partial_q in range(2):
                    exponent = coupling_p * partial_p * ancestor
                    exponent += coupling_q * partial_q * ancestor
                    if full_position < order.index("P"):
                        exponent += coupling_p * partial_p * full
                    if full_position < order.index("Q"):
                        exponent += coupling_q * partial_q * full
                    phase[ancestor, full, partial_p, partial_q] = (
                        OMEGA ** (exponent % MOD)
                    )
    return phase


def transport_to_reference(order, coupling_p, coupling_q):
    """Transport a path to reference order P,Q,F by inverse local R maps."""
    correction = np.ones((3, 3, 2, 2), dtype=complex)
    full_position = order.index("F")
    for full in range(3):
        for partial_p in range(2):
            for partial_q in range(2):
                exponent = 0
                if full_position < order.index("P"):
                    exponent -= coupling_p * full * partial_p
                if full_position < order.index("Q"):
                    exponent -= coupling_q * full * partial_q
                correction[:, full, partial_p, partial_q] = (
                    OMEGA ** (exponent % MOD)
                )
    return correction


def local_edge_transport(source, target, coupling_p, coupling_q):
    differing = [index for index in range(3)
                 if source[index] != target[index]]
    if len(differing) != 2 or differing[1] != differing[0] + 1:
        raise ValueError("orders are not adjacent")
    left, right = source[differing[0]], source[differing[1]]
    phase = np.ones((3, 3, 2, 2), dtype=complex)
    if {left, right} == {"P", "Q"}:
        return phase
    partial = right if left == "F" else left
    sign = -1 if left == "F" else 1
    coupling = coupling_p if partial == "P" else coupling_q
    for full in range(3):
        for partial_p in range(2):
            for partial_q in range(2):
                label = partial_p if partial == "P" else partial_q
                phase[:, full, partial_p, partial_q] = OMEGA ** (
                    (sign * coupling * full * label) % MOD
                )
    return phase


def connection_audit(coupling_p, coupling_q):
    reference = path_phase(("P", "Q", "F"), coupling_p, coupling_q)
    transport_residual = 0.0
    edge_residual = 0.0
    for order in ORDERS:
        transported = (transport_to_reference(order, coupling_p, coupling_q)
                       * path_phase(order, coupling_p, coupling_q))
        transport_residual = max(
            transport_residual,
            mixed["base"]["max_abs"](transported - reference),
        )
        for index in (0, 1):
            neighbor = list(order)
            neighbor[index], neighbor[index + 1] = (
                neighbor[index + 1], neighbor[index]
            )
            neighbor = tuple(neighbor)
            actual = (path_phase(neighbor, coupling_p, coupling_q)
                      / path_phase(order, coupling_p, coupling_q))
            predicted = local_edge_transport(
                order, neighbor, coupling_p, coupling_q
            )
            edge_residual = max(
                edge_residual,
                mixed["base"]["max_abs"](actual - predicted),
            )

    hexagon = (
        ("F", "P", "Q"),
        ("P", "F", "Q"),
        ("P", "Q", "F"),
        ("Q", "P", "F"),
        ("Q", "F", "P"),
        ("F", "Q", "P"),
        ("F", "P", "Q"),
    )
    holonomy = np.ones((3, 3, 2, 2), dtype=complex)
    for source, target in zip(hexagon[:-1], hexagon[1:]):
        holonomy *= local_edge_transport(
            source, target, coupling_p, coupling_q
        )
    holonomy_residual = mixed["base"]["max_abs"](
        holonomy - np.ones_like(holonomy)
    )
    return transport_residual, edge_residual, holonomy_residual


def run_test():
    kernel_residual = mixed["base"]["max_abs"]((INCIDENCE @ CYCLES) % MOD)
    cycle_rank = 13 - mixed["base"]["mod_rank"](INCIDENCE)
    order_ranks = {}
    for order in ORDERS:
        prefixes = [(), order[:1], order[:2], order]
        order_ranks["".join(order)] = [cycle_rank_for(prefix)
                                        for prefix in prefixes]

    reflection = (0, 3, 2, 1, 4, 5, 7, 6)
    top_swap = (0, 1, 2, 3, 5, 4, 6, 7)
    reflection_h1 = induced_cycle_action(reflection)
    top_swap_h1 = induced_cycle_action(top_swap)
    reflection_character = mixed["base"]["mod_inverse"](reflection_h1).T % MOD
    top_swap_character = mixed["base"]["mod_inverse"](top_swap_h1).T % MOD

    carrier = product_carrier()
    carrier_rank = mixed["base"]["affine_span_rank"](carrier)
    reflection_witness = affine_covariance_witness(
        carrier, reflection_character
    )
    top_swap_witness = affine_covariance_witness(carrier, top_swap_character)

    factor_residuals = []
    order_swap_residual = 0.0
    for lam in np.linspace(0.0, 1.0, 101):
        full = coherent["coherent_factor"](TRIANGLE, 2, float(lam))
        partial = coherent["coherent_factor"](PAIR, 1, float(lam))
        vectors = {
            "F": full["newborn_vector"],
            "P": partial["newborn_vector"],
            "Q": partial["newborn_vector"],
        }
        canonical = canonical_birth_isometry(("F", "P", "Q"), vectors)
        for order in ORDERS:
            order_swap_residual = max(
                order_swap_residual,
                mixed["base"]["max_abs"](
                    canonical_birth_isometry(order, vectors) - canonical
                ),
            )
        factor_residuals.append(max(
            full["effect_residual"], partial["effect_residual"],
            full["isometry_residual"], partial["isometry_residual"],
            full["record_probability_residual"],
            partial["record_probability_residual"],
        ))

    connections = []
    for coupling_p in range(3):
        for coupling_q in range(3):
            transport, edge, holonomy = connection_audit(
                coupling_p, coupling_q
            )
            connections.append({
                "coupling_p": coupling_p,
                "coupling_q": coupling_q,
                "reflection_invariant": coupling_p == coupling_q,
                "canonical_transport_residual": transport,
                "local_edge_residual": edge,
                "hexagon_holonomy_residual": holonomy,
            })

    return {
        "experiment": "overlapping partial-top three-event sewing",
        "geometry": {
            "vertices": 8,
            "edges": 13,
            "final_cycle_rank": cycle_rank,
            "cycle_basis_residual": kernel_residual,
            "birth_order_cycle_ranks": order_ranks,
        },
        "carrier": {
            "dimension": len(carrier),
            "affine_rank": carrier_rank,
            "factorization": "M3 x M3 x M2 x M2",
            "reflection_h1": reflection_h1.tolist(),
            "top_swap_h1": top_swap_h1.tolist(),
            "reflection_covariant": reflection_witness is not None,
            "top_swap_covariant": top_swap_witness is not None,
            "reflection_shift": ([int(value) for value in
                                  reflection_witness["shift"]]
                                 if reflection_witness else None),
            "top_swap_shift": ([int(value) for value in
                                top_swap_witness["shift"]]
                               if top_swap_witness else None),
        },
        "coherent_factors": {
            "lambda_samples": 101,
            "max_factor_residual": max(factor_residuals),
            "max_six_order_record_swap_residual": order_swap_residual,
        },
        "connections": connections,
        "all_nine_pairs_flat": all(
            row["hexagon_holonomy_residual"] < TOL for row in connections
        ),
        "reflection_invariant_pairs": [
            [row["coupling_p"], row["coupling_q"]]
            for row in connections if row["reflection_invariant"]
        ],
        "max_transport_residual": max(
            row["canonical_transport_residual"] for row in connections
        ),
        "max_local_edge_residual": max(
            row["local_edge_residual"] for row in connections
        ),
        "max_hexagon_holonomy_residual": max(
            row["hexagon_holonomy_residual"] for row in connections
        ),
    }


def main():
    result = run_test()
    geometry = result["geometry"]
    carrier = result["carrier"]
    factors = result["coherent_factors"]
    print("=== overlapping partial-top sewing ===")
    print("V / E / H1 rank                  : %d / %d / %d" %
          (geometry["vertices"], geometry["edges"],
           geometry["final_cycle_rank"]))
    print("cycle-basis residual             : %.3e" %
          geometry["cycle_basis_residual"])
    for order, ranks in geometry["birth_order_cycle_ranks"].items():
        print("cycle ranks %-3s                    : %s" % (order, ranks))
    print("carrier dimension / affine rank  : %d / %d" %
          (carrier["dimension"], carrier["affine_rank"]))
    print("reflection / top-swap covariance : %s / %s" %
          (carrier["reflection_covariant"], carrier["top_swap_covariant"]))
    print("max factor / six-order swap      : %.3e / %.3e" %
          (factors["max_factor_residual"],
           factors["max_six_order_record_swap_residual"]))
    print("all 9 coupling pairs flat        :", result["all_nine_pairs_flat"])
    print("reflection-invariant pairs       :",
          result["reflection_invariant_pairs"])
    print("max transport / local edge       : %.3e / %.3e" %
          (result["max_transport_residual"],
           result["max_local_edge_residual"]))
    print("max hexagon holonomy residual    : %.3e" %
          result["max_hexagon_holonomy_residual"])

    valid_ranks = all(ranks[0] == 2 and ranks[-1] == 6
                      for ranks in geometry["birth_order_cycle_ranks"].values())
    if (geometry["cycle_basis_residual"] > TOL
            or not valid_ranks
            or carrier["dimension"] != 36
            or carrier["affine_rank"] != 6
            or not carrier["reflection_covariant"]
            or not carrier["top_swap_covariant"]
            or factors["max_factor_residual"] > TOL
            or factors["max_six_order_record_swap_residual"] > TOL
            or not result["all_nine_pairs_flat"]
            or result["max_transport_residual"] > TOL
            or result["max_local_edge_residual"] > TOL):
        raise AssertionError("overlapping partial sewing test failed")
    output = HERE / "overlapping_partial_sewing.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", output)


if __name__ == "__main__":
    main()
