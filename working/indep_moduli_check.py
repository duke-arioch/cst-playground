"""
Independent replication of the shifter-square moduli computation.

This script is written FROM SCRATCH from a mathematical specification only.
No existing project code was consulted. Only numpy, itertools, and
collections are used.

Overview of the computation (see spec for full detail):

1. Enumerate isomorphism classes of finite posets ("P-shapes") on
   n = 1, 2, 3 elements.
2. For each P-shape, enumerate isomorphism classes of "decorated" posets
   ("classes") where every maximal element x gets an assignment
   (q_x, phi_x) in Z4 x Z4, up to the automorphism group of the poset.
3. For each (P-shape, maximal element x) pair, compute the "register
   shape": the isomorphism class of the down-closure of x (a poset with
   a unique maximal/top element).
4. For each class, compute its "pattern": the class with all q-values
   forgotten (only phi retained).
5. Generate "shifter-square" linear constraints among the classes.
6. Compute the nullity of the constraint matrix and the rank of a "span"
   matrix built from patterns and register-shape indicator differences,
   and check that they agree, and that the span columns satisfy the
   constraints.
"""

import itertools
from collections import defaultdict
import sys
import numpy as np


# ---------------------------------------------------------------------------
# Step 1: Poset enumeration and canonicalization
# ---------------------------------------------------------------------------

def all_ordered_pairs(n):
    """All ordered pairs (i, j) with i != j, i, j in range(n)."""
    return [(i, j) for i in range(n) for j in range(n) if i != j]


def is_transitive(n, relset):
    """
    Check transitivity of a strict-order candidate relset (a set of
    ordered pairs (i, j) meaning i < j), over elements range(n).

    Since relset never contains diagonal pairs (i, i) by construction,
    transitivity failure on a 2-cycle (i, j) and (j, i) both present
    automatically requires (i, i) in relset, which can never hold --
    so this same check also enforces asymmetry (no genuine strict order
    can have a 2-cycle), without a separate asymmetry test.
    """
    for i in range(n):
        for j in range(n):
            if (i, j) in relset:
                for k in range(n):
                    if (j, k) in relset and (i, k) not in relset:
                        return False
    return True


def canonicalize_poset(n, rel):
    """
    Given a strict-order relation `rel` (frozenset of pairs) on elements
    range(n), find the canonical relabeling: the relabeled relation that
    is lexicographically smallest (as a sorted tuple of pairs) over all
    permutations of range(n).

    Returns (canonical_relation_frozenset, perm) where perm is the
    permutation used (perm[old_label] = new_label under the canonical
    relabeling).
    """
    best_key = None
    best_relabeled = None
    best_perm = None
    for perm in itertools.permutations(range(n)):
        relabeled = frozenset((perm[i], perm[j]) for (i, j) in rel)
        key = tuple(sorted(relabeled))
        if best_key is None or key < best_key:
            best_key = key
            best_relabeled = relabeled
            best_perm = perm
    return best_relabeled, best_perm


def build_shapes_for_n(n, shape_registry):
    """
    Enumerate all strict-order relations on range(n), canonicalize each,
    and register new isomorphism classes ("shapes") into shape_registry
    (keyed by shape_id = (n, canonical_relation)).

    Returns the number of distinct shapes found for this n.
    """
    pairs = all_ordered_pairs(n)
    seen_local = set()
    for bits in itertools.product([0, 1], repeat=len(pairs)):
        relset = frozenset(p for p, b in zip(pairs, bits) if b)
        if not is_transitive(n, relset):
            continue
        canon_rel, _ = canonicalize_poset(n, relset)
        shape_id = (n, canon_rel)
        if shape_id in seen_local:
            continue
        seen_local.add(shape_id)
        if shape_id not in shape_registry:
            maxlist = tuple(sorted(
                x for x in range(n)
                if not any((x, y) in canon_rel for y in range(n))
            ))
            aut = [
                g for g in itertools.permutations(range(n))
                if frozenset((g[i], g[j]) for (i, j) in canon_rel) == canon_rel
            ]
            shape_registry[shape_id] = {
                'n': n, 'rel': canon_rel, 'maxlist': maxlist, 'aut': aut
            }
    return len(seen_local)


# ---------------------------------------------------------------------------
# Step 2: Assignment canonicalization (used for classes, patterns, and
#          register-shape "classes" s1/s2)
# ---------------------------------------------------------------------------

def invert_perm(g):
    n = len(g)
    ginv = [0] * n
    for i in range(n):
        ginv[g[i]] = i
    return tuple(ginv)


def canonicalize_assignment(aut, maxlist, f_dict):
    """
    Given the automorphism group `aut` (list of permutation tuples) of a
    poset, its sorted list of maximal elements `maxlist`, and an
    assignment dict f_dict: maxlist-element -> value, return the
    canonical assignment tuple (aligned with maxlist order), i.e. the
    lexicographically smallest image of f_dict under the action of aut.

    The action: for automorphism g, (g.f)(y) = f(g^{-1}(y)) for y in
    maxlist (automorphisms of the poset permute the maximal elements
    among themselves).
    """
    best = None
    for g in aut:
        ginv = invert_perm(g)
        transformed = tuple(f_dict[ginv[y]] for y in maxlist)
        if best is None or transformed < best:
            best = transformed
    return best


# ---------------------------------------------------------------------------
# Step 3: Register shapes (down-closures of maximal elements)
# ---------------------------------------------------------------------------

_register_cache = {}


def get_register(shape_id, x):
    """
    Compute (sigma_id, m) for maximal element x of poset shape_id, where
    sigma_id is the isomorphism class of the induced subposet on the
    down-closure of x, and m is the (canonical-label) image of x within
    that shape -- the unique maximal element of sigma_id.
    """
    key = (shape_id, x)
    if key in _register_cache:
        return _register_cache[key]
    n, rel = shape_id
    S = sorted(y for y in range(n) if y == x or (y, x) in rel)
    old_to_new = {old: i for i, old in enumerate(S)}
    induced = frozenset(
        (old_to_new[i], old_to_new[j])
        for (i, j) in rel
        if i in old_to_new and j in old_to_new
    )
    k = len(S)
    canon_rel, perm = canonicalize_poset(k, induced)
    m = perm[old_to_new[x]]
    result = ((k, canon_rel), m)
    _register_cache[key] = result
    return result


# ---------------------------------------------------------------------------
# Main computation
# ---------------------------------------------------------------------------

def main():
    # ---- Step 1: build all P-shapes for n = 1, 2, 3 ----
    shape_registry = {}
    shape_counts = {}
    for n in (1, 2, 3):
        shape_counts[n] = build_shapes_for_n(n, shape_registry)
    print("Poset shape counts by n (sanity check, expect 1, 2, 5):",
          shape_counts)

    # ---- Step 2: enumerate all classes over all P-shapes ----
    classes = {}       # class_key -> index
    class_list = []    # index -> class_key = (shape_id, canon_tuple)
    qphi_values = list(itertools.product(range(4), range(4)))  # 16 (q,phi)

    for shape_id, info in shape_registry.items():
        maxlist = info['maxlist']
        aut = info['aut']
        k = len(maxlist)
        for assign_tuple in itertools.product(qphi_values, repeat=k):
            f_dict = dict(zip(maxlist, assign_tuple))
            canon = canonicalize_assignment(aut, maxlist, f_dict)
            key = (shape_id, canon)
            if key not in classes:
                classes[key] = len(class_list)
                class_list.append(key)

    num_classes = len(class_list)

    # ---- Step 3: register shapes ----
    register_shape_set = set()
    for shape_id, info in shape_registry.items():
        for x in info['maxlist']:
            sigma_id, m = get_register(shape_id, x)
            register_shape_set.add(sigma_id)
            # sanity: sigma has a unique maximal element, equal to m
            sigma_maxlist = shape_registry[sigma_id]['maxlist']
            assert sigma_maxlist == (m,), (
                f"register shape {sigma_id} maxlist {sigma_maxlist} "
                f"does not equal singleton ({m},)"
            )
    num_register_shapes = len(register_shape_set)
    register_index = {sid: i for i, sid in enumerate(register_shape_set)}

    # ---- Step 4: patterns ----
    pattern_index = {}
    class_pattern = []
    for (shape_id, canon_tuple) in class_list:
        maxlist = shape_registry[shape_id]['maxlist']
        aut = shape_registry[shape_id]['aut']
        phi_dict = {maxlist[i]: canon_tuple[i][1] for i in range(len(maxlist))}
        canon_phi = canonicalize_assignment(aut, maxlist, phi_dict)
        pkey = (shape_id, canon_phi)
        if pkey not in pattern_index:
            pattern_index[pkey] = len(pattern_index)
        class_pattern.append(pkey)
    num_patterns = len(pattern_index)

    # ---- Step 5: shifter-square constraint rows ----
    rows = []             # list of (c_idx, s1_idx, s2_idx, cprime_idx)
    seen_rows = set()
    raw_count = 0
    skipped_zero = 0

    for c_idx, (shape_id, canon_tuple) in enumerate(class_list):
        maxlist = shape_registry[shape_id]['maxlist']
        aut = shape_registry[shape_id]['aut']
        for xi, x in enumerate(maxlist):
            q_x, phi_x = canon_tuple[xi]
            sigma_id, m = get_register(shape_id, x)
            for psi in range(4):
                raw_count += 1
                s1_key = (sigma_id, ((q_x, psi),))
                s2_key = (sigma_id, (((q_x + phi_x) % 4, psi),))

                new_assign = list(canon_tuple)
                new_assign[xi] = ((q_x + psi) % 4, phi_x)
                f_dict = dict(zip(maxlist, new_assign))
                canon_cprime = canonicalize_assignment(aut, maxlist, f_dict)
                cprime_key = (shape_id, canon_cprime)

                c_key = (shape_id, canon_tuple)

                if c_key == cprime_key and s1_key == s2_key:
                    skipped_zero += 1
                    continue

                row_tuple = (
                    classes[c_key], classes[s1_key],
                    classes[s2_key], classes[cprime_key]
                )
                if row_tuple in seen_rows:
                    continue
                seen_rows.add(row_tuple)
                rows.append(row_tuple)

    num_rows = len(rows)
    print(f"(diagnostic) raw (class, max-elt, psi) triples: {raw_count}, "
          f"skipped identically-zero: {skipped_zero}, "
          f"rows after dedup: {num_rows}")

    # Build the constraint matrix M: f[c] + f[s2] - f[s1] - f[c'] = 0
    M = np.zeros((num_rows, num_classes), dtype=np.float64)
    for r, (ci, s1i, s2i, cpi) in enumerate(rows):
        M[r, ci] += 1.0
        M[r, s2i] += 1.0
        M[r, s1i] += -1.0
        M[r, cpi] += -1.0

    rank_constraints = np.linalg.matrix_rank(M)
    dim_null = num_classes - rank_constraints

    # ---- Step 6: span matrix ----
    num_span_cols = num_patterns + num_register_shapes * 4
    S = np.zeros((num_classes, num_span_cols), dtype=np.float64)

    # pattern indicator columns
    for idx, pkey in enumerate(class_pattern):
        S[idx, pattern_index[pkey]] = 1.0

    # register-shape / value columns
    offset = num_patterns
    for idx, (shape_id, canon_tuple) in enumerate(class_list):
        maxlist = shape_registry[shape_id]['maxlist']
        for xi, x in enumerate(maxlist):
            q_x, phi_x = canon_tuple[xi]
            sigma_id, m = get_register(shape_id, x)
            sidx = register_index[sigma_id]
            for v in range(4):
                contrib = (1 if (q_x + phi_x) % 4 == v else 0) - \
                          (1 if q_x == v else 0)
                if contrib != 0:
                    S[idx, offset + sidx * 4 + v] += contrib

    rank_span = np.linalg.matrix_rank(S)

    # Verify every span column satisfies every constraint row
    violation_matrix = M @ S
    max_violation = float(np.max(np.abs(violation_matrix))) if violation_matrix.size else 0.0

    # ---- Step 7: output ----
    print()
    print("===== RESULTS =====")
    print(f"total classes            = {num_classes}")
    print(f"number of patterns        = {num_patterns}")
    print(f"number of register shapes = {num_register_shapes}")
    print(f"number of constraint rows = {num_rows}")
    print(f"dim_null                  = {dim_null}")
    print(f"rank_span                 = {rank_span}")
    print(f"dim_null == rank_span     : {dim_null == rank_span}")
    print(f"max violation of constraints by span columns = {max_violation:e}")

    print()
    print("===== ACCEPTANCE TARGETS =====")

    def check(name, actual, target, cmp='eq'):
        if cmp == 'eq':
            ok = actual == target
        elif cmp == 'lt':
            ok = actual < target
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name}: actual={actual}, target={target}")
        return ok

    results = []
    results.append(check("classes", num_classes, 1408))
    results.append(check("patterns", num_patterns, 72))
    results.append(check("register shapes", num_register_shapes, 4))
    results.append(check("rows", num_rows, 12240))
    results.append(check("dim_null", dim_null, 84))
    results.append(check("rank_span", rank_span, 84))
    results.append(check("dim_null == rank_span", dim_null == rank_span, True))
    results.append(check("violation < 1e-9", max_violation, 1e-9, cmp='lt'))

    print()
    if all(results):
        print("ALL TARGETS PASSED")
    else:
        print("SOME TARGETS FAILED")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
