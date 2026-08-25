"""Causal-semantics audit of the peer versus nested kernel diagrams.

The peer causet is the K_3,3 triple-top motif: three minima below three
incomparable tops x,y,z.  A causal interpretation of reanchoring the final
append on y adds y<z and produces a different poset.  If reanchoring is only a
read marking on the peer causet, the top swap x<->y is an automorphism and it
must transport the attached decoration values as well.

This gate exhausts poset isomorphisms, automorphisms, linear extensions,
closed decorations, and top birth orders.  It tests the correct covariance
identity L(x,y,z)=R(y,x,z), rather than the stronger fixed-decoration equation
L(x,y,z)=R(x,y,z).
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 1.0e-10


def transitive_closure(size, generating_relations):
    relation = np.zeros((size, size), dtype=bool)
    for first, second in generating_relations:
        relation[first, second] = True
    for middle in range(size):
        for first in range(size):
            if relation[first, middle]:
                relation[first] |= relation[middle]
    if np.any(np.diag(relation)):
        raise ValueError("relations contain a cycle")
    return relation


def hasse_edges(relation):
    size = relation.shape[0]
    edges = []
    for first in range(size):
        for second in range(size):
            if not relation[first, second]:
                continue
            if not any(
                relation[first, middle] and relation[middle, second]
                for middle in range(size)
            ):
                edges.append((first, second))
    return tuple(edges)


def preserves_relation(source, target, permutation):
    size = source.shape[0]
    return all(
        bool(source[first, second])
        == bool(target[permutation[first], permutation[second]])
        for first in range(size) for second in range(size)
    )


def automorphisms(relation):
    return tuple(
        permutation
        for permutation in itertools.permutations(range(relation.shape[0]))
        if preserves_relation(relation, relation, permutation)
    )


def isomorphisms(source, target):
    if source.shape != target.shape:
        return ()
    return tuple(
        permutation
        for permutation in itertools.permutations(range(source.shape[0]))
        if preserves_relation(source, target, permutation)
    )


def linear_extensions(relation):
    size = relation.shape[0]
    extensions = []
    for order in itertools.permutations(range(size)):
        position = {event: index for index, event in enumerate(order)}
        if all(
            not relation[first, second]
            or position[first] < position[second]
            for first in range(size) for second in range(size)
        ):
            extensions.append(order)
    return tuple(extensions)


def height(relation):
    size = relation.shape[0]
    best = 1
    for length in range(2, size + 1):
        for chain in itertools.permutations(range(size), length):
            if all(relation[chain[index], chain[index + 1]]
                   for index in range(length - 1)):
                best = max(best, length)
                break
    return best


def poset_invariants(relation):
    size = relation.shape[0]
    minima = [
        event for event in range(size) if not np.any(relation[:, event])
    ]
    maxima = [
        event for event in range(size) if not np.any(relation[event, :])
    ]
    return {
        "events": size,
        "comparable_pairs": int(np.sum(relation)),
        "Hasse_edges": len(hasse_edges(relation)),
        "height": height(relation),
        "minimal_events": len(minima),
        "maximal_events": len(maxima),
        "automorphisms": len(automorphisms(relation)),
        "linear_extensions": len(linear_extensions(relation)),
    }


def add(*values):
    return tuple(
        sum((np.asarray(value, dtype=int) for value in values),
            np.zeros(2, dtype=int)) % MOD
    )


def negate(value):
    return tuple((-np.asarray(value, dtype=int)) % MOD)


def kernel_amplitude(first, second, same, distinct_total):
    return same if first == second else distinct_total / np.sqrt(8.0)


def left_marked(first, second, third, same, distinct_total):
    return (
        kernel_amplitude(first, second, same, distinct_total)
        * kernel_amplitude(first, third, same, distinct_total)
    )


def right_marked(first, second, third, same, distinct_total):
    return (
        kernel_amplitude(first, second, same, distinct_total)
        * kernel_amplitude(second, third, same, distinct_total)
    )


def main():
    names = ("a0", "a1", "a2", "x", "y", "z")
    minima = range(3)
    tops = range(3, 6)
    peer_generators = tuple(
        (minimum, top) for minimum in minima for top in tops
    )
    peer = transitive_closure(len(names), peer_generators)
    nested = transitive_closure(
        len(names), peer_generators + ((4, 5),)  # y < z
    )

    peer_automorphisms = automorphisms(peer)
    nested_automorphisms = automorphisms(nested)
    peer_nested_isomorphisms = isomorphisms(peer, nested)
    peer_extensions = linear_extensions(peer)
    nested_extensions = linear_extensions(nested)

    # The peer top swap x<->y is a true causet automorphism.  It transports
    # event-attached decoration values with the events.
    top_swap = (0, 1, 2, 4, 3, 5)
    top_swap_is_peer_automorphism = top_swap in peer_automorphisms
    top_swap_is_nested_automorphism = top_swap in nested_automorphisms

    # Top-only growth orders after the common three-minimum stem.
    peer_top_orders = tuple(itertools.permutations(range(3)))
    nested_top_orders = tuple(
        order for order in itertools.permutations(range(3))
        if order.index(1) < order.index(2)  # y before z
    )

    labels = tuple(itertools.product(range(MOD), repeat=2))
    closed_histories = tuple(
        (first, second, negate(add(first, second)))
        for first in labels for second in labels
    )
    all_open_triples = tuple(itertools.product(labels, repeat=3))
    samples = {
        "all_equal": (1.0 + 0j, 0.0 + 0j),
        "all_distinct": (0.0 + 0j, 1.0 + 0j),
        "independent_Haar": (1.0 / 3.0, np.sqrt(8.0) / 3.0),
        "generic_real": (np.sqrt(0.4), np.sqrt(0.6)),
        "phase_twisted": (1.0 / np.sqrt(2.0), 1j / np.sqrt(2.0)),
    }

    sample_rows = []
    maximum_proper_transport_residual = 0.0
    maximum_peer_path_residual = 0.0
    maximum_decorated_orbit_residual = 0.0
    maximum_wrong_fixed_decoration_defect = 0.0
    for sample, (same, distinct_total) in samples.items():
        # Correct marked-read covariance under x<->y:
        # L(x,y,z)=R(y,x,z).  Decorations move with their events.
        proper_transport_residual = max(
            abs(
                left_marked(first, second, third, same, distinct_total)
                - right_marked(second, first, third, same, distinct_total)
            )
            for first, second, third in all_open_triples
        )
        wrong_fixed_decoration_defect = float(np.sqrt(sum(
            abs(
                left_marked(first, second, third, same, distinct_total)
                - right_marked(first, second, third, same, distinct_total)
            ) ** 2
            for first, second, third in all_open_triples
        )))

        # Actual discrete general covariance on K3,3.  Whichever incomparable
        # top is born first gets the uniform 1/3 amplitude; the second uses A;
        # the third is the unique incidence closer.  Every top order must give
        # the same amplitude to the same event-decorated final causet.
        peer_path_residual = 0.0
        decorated_orbit_residual = 0.0
        for history in closed_histories:
            path_amplitudes = []
            for order in peer_top_orders:
                first = history[order[0]]
                second = history[order[1]]
                third = history[order[2]]
                expected_closer = negate(add(first, second))
                if third != expected_closer:
                    raise RuntimeError("closed history failed closer identity")
                path_amplitudes.append(
                    kernel_amplitude(first, second, same, distinct_total) / 3.0
                )
            peer_path_residual = max(
                peer_path_residual,
                max(abs(value - path_amplitudes[0])
                    for value in path_amplitudes)
            )

            reference_amplitude = path_amplitudes[0]
            for permutation in peer_top_orders:
                transported = tuple(history[permutation[index]]
                                    for index in range(3))
                transported_amplitude = (
                    kernel_amplitude(
                        transported[0], transported[1], same, distinct_total
                    ) / 3.0
                )
                decorated_orbit_residual = max(
                    decorated_orbit_residual,
                    abs(transported_amplitude - reference_amplitude),
                )

        maximum_proper_transport_residual = max(
            maximum_proper_transport_residual, proper_transport_residual
        )
        maximum_peer_path_residual = max(
            maximum_peer_path_residual, peer_path_residual
        )
        maximum_decorated_orbit_residual = max(
            maximum_decorated_orbit_residual, decorated_orbit_residual
        )
        maximum_wrong_fixed_decoration_defect = max(
            maximum_wrong_fixed_decoration_defect,
            wrong_fixed_decoration_defect,
        )
        sample_rows.append({
            "kernel": sample,
            "proper_top_swap_transport_residual": proper_transport_residual,
            "wrong_fixed_decoration_Frobenius_defect": (
                wrong_fixed_decoration_defect
            ),
            "six_peer_growth_path_residual": peer_path_residual,
            "decorated_S3_orbit_amplitude_residual": decorated_orbit_residual,
        })

    peer_invariants = poset_invariants(peer)
    nested_invariants = poset_invariants(nested)

    result = {
        "experiment": (
            "causal semantics of peer and nested register assignments for the "
            "triple-top decorated growth kernel"
        ),
        "event_order": names,
        "peer_K33_causet": {
            "generating_relations": [
                [names[first], names[second]]
                for first, second in peer_generators
            ],
            "invariants": peer_invariants,
            "top_growth_orders": len(peer_top_orders),
            "top_swap_x_y_is_automorphism": top_swap_is_peer_automorphism,
        },
        "causally_nested_causet": {
            "extra_relation": ["y", "z"],
            "invariants": nested_invariants,
            "top_growth_orders": len(nested_top_orders),
            "top_swap_x_y_is_automorphism": top_swap_is_nested_automorphism,
        },
        "isomorphism_audit": {
            "all_6_factorial_bijections_checked": 720,
            "peer_to_nested_isomorphism_count": len(peer_nested_isomorphisms),
            "isomorphic": bool(peer_nested_isomorphisms),
            "distinguishing_invariants": {
                "comparable_pairs": [
                    peer_invariants["comparable_pairs"],
                    nested_invariants["comparable_pairs"],
                ],
                "height": [peer_invariants["height"], nested_invariants["height"]],
                "maximal_events": [
                    peer_invariants["maximal_events"],
                    nested_invariants["maximal_events"],
                ],
            },
        },
        "decoration_transport": {
            "correct_covariance_equation": "L(x,y,z)=R(y,x,z)",
            "incorrect_extra_equation": "L(x,y,z)=R(x,y,z)",
            "open_decoration_triples_exhausted": len(all_open_triples),
            "closed_decorated_histories_exhausted": len(closed_histories),
            "sample_results": sample_rows,
            "maximum_proper_transport_residual": (
                maximum_proper_transport_residual
            ),
            "maximum_wrong_fixed_decoration_defect": (
                maximum_wrong_fixed_decoration_defect
            ),
        },
        "discrete_general_covariance": {
            "peer_top_orders_per_history": len(peer_top_orders),
            "history_order_comparisons": (
                len(closed_histories) * len(peer_top_orders) * len(samples)
            ),
            "maximum_growth_path_residual": maximum_peer_path_residual,
            "maximum_decorated_orbit_residual": (
                maximum_decorated_orbit_residual
            ),
            "interpretation": (
                "all CP1 kernels assign the same amplitude to every natural "
                "growth path of a fixed decorated K3,3 causet"
            ),
        },
        "semantic_fork": {
            "causal_reanchoring": (
                "if y must be in z's precursor, adding y<z changes the poset; "
                "peer and nested diagrams are not alternative labelings"
            ),
            "register_reanchoring_only": (
                "if both reads live on the peer K3,3 interface, x<->y is an "
                "automorphism and decorations must be transported; proper "
                "covariance holds for every kernel"
            ),
        },
        "premortem": {
            "analytical_test_first": (
                "height and comparable-pair counts already distinguish the "
                "causally nested poset before exhaustive isomorphism"
            ),
            "observable": (
                "unlabeled decorated causets are compared with event-attached "
                "decorations transported"
            ),
            "smuggled_assumption": (
                "holding decorations fixed while swapping their event anchors "
                "is identified as the source of the false Haar selection"
            ),
            "algorithm_artifact": (
                "all bijections, linear extensions, top orders, and finite "
                "decorations are exhausted"
            ),
            "effect_size": "all valid covariance residuals vanish exactly",
            "simplest_alternative": (
                "the peer and nested formulas encode different causal/read "
                "markings rather than a missed dynamical identity"
            ),
            "falsifier": (
                "a peer-nested poset isomorphism or nonzero properly "
                "transported path residual would restore a selection constraint"
            ),
        },
    }

    result["gates"] = {
        "causal_peer_and_nested_diagrams_are_not_isomorphic": (
            not peer_nested_isomorphisms
            and peer_invariants["height"] != nested_invariants["height"]
        ),
        "register_anchor_swap_is_peer_but_not_nested_automorphism": (
            top_swap_is_peer_automorphism
            and not top_swap_is_nested_automorphism
        ),
        "proper_decoration_transport_covariance_holds_for_all_kernels": (
            maximum_proper_transport_residual < TOL
        ),
        "fixed_decoration_raw_coassociativity_is_strictly_stronger": (
            maximum_wrong_fixed_decoration_defect > 0.1
        ),
        "all_CP1_kernels_satisfy_peer_discrete_general_covariance": (
            maximum_peer_path_residual < TOL
            and maximum_decorated_orbit_residual < TOL
        ),
    }
    result["all_gates_pass"] = all(result["gates"].values())
    result["decision"] = (
        "raw peer-to-nested coassociativity is not derived by causal-set "
        "general covariance: causal reanchoring changes the poset, while pure "
        "register reanchoring requires decoration transport and then every "
        "CP1 kernel is covariant; the surviving parameters are genuine local "
        "couplings unless a new context-free append axiom is adopted"
    )

    output_path = HERE / "append_only_causal_semantics_gate.json"
    output_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
