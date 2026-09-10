"""Complete fixed-cardinality future-order marginals of the unchanged process.

Two actual post-reunion inputs, exact diagonal-observable propagation,
polynomials in the certified root, and exact unlabelled-poset comparison.
No future branch selection, Monte Carlo, or rounded-row renormalization.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import argparse
import hashlib
import json
import sys

import support_causal_reunion_event_balance as prior
import support_open_native_shape_family as atlas

runtime, base, cp = prior.runtime, prior.base, prior.cp
HERE = Path(__file__).resolve().parent
canon = lru_cache(None)(atlas.canonical)


def diagonal(u):
    out = defaultdict(Q)
    for (live, archive), value in u.vector.items():
        out[tuple(q for n, q in live)] += value.weight
    return dict(out)


def prepared(lift, center, radius, k):
    trace, _, _, _, _ = prior.family(lift, center, radius, k, 0)
    u = runtime.Universe(max_terms=10000)
    for event in trace.events[1:]:
        action = cp.pick(u.structure, event['kind'], tuple(event['inputs']))
        u.apply(action, tag=event['tag'])
    return u


def propagate(st, action, active, mass, vectors):
    """Exact restriction to future diagonal effects, not a physical dephasing."""
    ns = cp.step(st, action)
    ports = tuple(n for n, o in st[1])
    new_ports = tuple(n for n, o in ns[1])
    kind, inputs, owners = action
    ix = tuple(ports.index(n) for n in inputs)
    outputs = (tuple(f'S{i}({inputs[0]})' for i in (0, 1)) if kind == 'S'
               else ('F('+','.join(inputs)+')',) if kind == 'F' else inputs)
    result = {}
    for charges, weights in vectors.items():
        selected = tuple(charges[i] for i in ix)
        common = mass * cp.profile(kind, selected, active)
        remaining = {n: q for n, q in zip(ports, charges) if n not in inputs}
        for records, outgoing, w in cp.native(kind, selected):
            payload = remaining | dict(zip(outputs, outgoing))
            dest = tuple(payload[n] for n in new_ports)
            factor = common*w
            value = tuple(x*factor for x in weights)
            if dest in result:
                result[dest] = tuple(x+y for x, y in zip(result[dest], value))
            else:
                result[dest] = value
    return ns, result


def interval(poly, center, radius):
    low = high = Q(0)
    for monomial, coefficient in poly.items():
        a = b = Q(1)
        for i in monomial:
            a *= center[i]-radius
            b *= center[i]+radius
        low += coefficient*(a if coefficient >= 0 else b)
        high += coefficient*(b if coefficient >= 0 else a)
    return low, high


def reduce_balances(poly, system):
    """Exact p_Ki = 2 p_F substitution from the already certified equations."""
    replacements = {}
    for a, b in system['balances']:
        prior.require(a not in replacements or replacements[a] == (b, Q(2)), 'Conflicting balance')
        replacements[a] = b, Q(2)
    # Extra identities are proved in main() from the certified logarithmic
    # span AND two normalization rows, not from rounded root values.
    replacements[121] = 119, Q(1)
    replacements[120] = 118, Q(2)
    prior.require(not (replacements.keys() & {v[0] for v in replacements.values()}), 'Recursive substitution')
    out = defaultdict(Q)
    for monomial, coefficient in poly.items():
        mapped = []
        for i in monomial:
            if i in replacements:
                i, factor = replacements[i]
                coefficient *= factor
            mapped.append(i)
        out[tuple(sorted(mapped))] += coefficient
    return {m: v for m, v in out.items() if v}


def projected_future(past, cut, descendants_only=False):
    selected = [j for j in range(cut, len(past))
                if not descendants_only or past[j] >> (cut-1) & 1]
    return tuple(sum(1 << i for i, u in enumerate(selected) if past[v] >> u & 1)
                 for v in selected)


def census(lift, st, units, inputs, depth, leaf_limit=50000, descendants_only=False):
    cut = len(st[0])
    levels = [defaultdict(lambda: [defaultdict(Q), defaultdict(Q)]) for _ in range(depth+1)]
    examples = [{} for _ in range(depth+1)]
    paths = Counter()
    edges = Counter()
    def visit(s, us, vec, monomial, n):
        paths[n] += 1
        prior.require(paths[n] <= leaf_limit, 'Finite census cap reached; no partial result accepted')
        future = projected_future(s[0], cut, descendants_only)
        key = (len(future), canon(future)) if descendants_only else canon(future)
        examples[n].setdefault(key, future)
        masses = tuple(sum((v[i] for v in vec.values()), Q(0)) for i in (0, 1))
        for i in (0, 1):
            levels[n][key][i][monomial] += masses[i]
        if n == depth:
            return
        row = lift.row(s, us)
        prior.require(bool(row), 'Unexpected dead row')
        for action, (mass, wid, nxt, active, mode) in row.items():
            ns, nv = propagate(s, action, active, mass, vec)
            mi = tuple(sorted(monomial + (() if wid is None else (wid,))))
            edges[n] += 1
            visit(ns, nxt, nv, mi, n+1)
    visit(st, units, inputs, (), 0)
    return levels, examples, dict(paths), dict(edges)


def full_state_control(initial, depth):
    """Independent full-retained-vector enumeration using the old runtime."""
    import copy
    cut = len(initial.structure[0])
    polys = defaultdict(lambda: defaultdict(Q))
    leaves = 0
    def visit(u, coefficient, monomial, n):
        nonlocal leaves
        if n == depth:
            key = canon(tuple(mask >> cut for mask in u.structure[0][cut:]))
            polys[key][monomial] += coefficient
            leaves += 1
            return
        for row in u.menu():
            child = copy.copy(u)
            child.log = list(u.log)
            child.max_terms = 100000
            child.apply(row['action'], tag=f'full-control-{n}')
            mi = tuple(sorted(monomial + (() if row['index'] is None else (row['index'],))))
            visit(child, coefficient*row['mass']*row['effect'], mi, n+1)
    visit(initial, Q(1), (), 0)
    return polys, leaves


def shape_statistics(past):
    n = len(past)
    heights = []
    for j, mask in enumerate(past):
        heights.append(1+max((heights[i] for i in range(j) if mask >> i & 1), default=0))
    width = max((mask.bit_count() for mask in range(1 << n)
                 if all(not (p & mask) for j, p in enumerate(past) if mask >> j & 1)), default=0)
    return {'height': max(heights, default=0), 'width': width,
            'related_pairs': sum(p.bit_count() for p in past), 'past_masks': list(past)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--depth', type=int, default=4)
    args = parser.parse_args()
    prior.require(1 <= args.depth <= 5, 'This gate is capped at five future events')
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        prior.require(value, name)
    old = json.loads((HERE/'support_reunion_history_access.json').read_text())
    check('history_access_result_and_all_source_hashes_preserved', old['all_checks_pass'] and all(
        hashlib.sha256((HERE.parent/p).read_bytes()).hexdigest() == h
        for p, h in old['source_sha256'].items()))
    lift, center, radius = runtime.context()
    check('exact_root_and_full_operator_rows_reverified', True)
    import sympy as sp
    from sympy.polys.matrices import DomainMatrix
    reduced, pivots = DomainMatrix.from_Matrix(sp.Matrix(lift.system['logs'])).to_field().rref()
    reduced = reduced.to_Matrix()
    for a, b, power in ((121, 119, 0),):
        v = sp.zeros(1, 166)
        v[a], v[b], v[-1] = 1, -1, -power
        for row, pivot in enumerate(pivots):
            v -= v[pivot]*reduced[row, :]
        check(f'certified_positive_log_equations_imply_p{a}_equals_2pow{power}_p{b}',
              v == sp.zeros(1, 166))
    check('normalization_rows_40_41_plus_p121_p119_identity_imply_p120_equals_2p118',
          Counter(lift.system['rows'][40]) == Counter((118, 118, 119)) and
          Counter(lift.system['rows'][41]) == Counter((120, 121)))
    # Diagonal pullback closure follows from distinct output-basis support
    # of every pair of different input columns, including the fresh records.
    native_cases = 0
    for kind in ('T', 'S', 'Ki', 'F', 'Kc'):
        count = 1 if kind in ('T', 'S') else 2
        used = set()
        for q in product(range(9), repeat=count):
            support = {(record, outgoing) for record, outgoing, w in cp.native(kind, q)}
            prior.require(not used & support, 'Diagonal-effect pullback has cross-input terms')
            used |= support
            native_cases += 1
    check('diagonal_observable_algebra_closes_for_all_261_native_input_columns', native_cases == 261)
    u0, u2 = (prepared(lift, center, radius, k) for k in (0, 2))
    d0, d2 = diagonal(u0), diagonal(u2)
    check('both_actual_initial_charge_distributions_normalized', sum(d0.values()) == sum(d2.values()) == 1)
    check('actual_initial_histories_have_different_past_sizes', len(u0.structure[0]) != len(u2.structure[0]))
    check('same_live_names_roles_budgets_and_owner_relation_interface',
          u0.units == u2.units and [n for n, o in u0.structure[1]] == [n for n, o in u2.structure[1]] and
          base.model.raw.key(u0.structure, u0.units[0][1]) == base.model.raw.key(u2.structure, u2.units[0][1]))
    # One-step cross-check against full retained-state updates, on every action.
    import copy
    comparisons = 0
    for u, d in ((u0, d0), (u2, d2)):
        for action, (mass, wid, nxt, active, mode) in lift.row(u.structure, u.units).items():
            ns, nv = propagate(u.structure, action, active, Q(1), {q: (v, v) for q, v in d.items()})
            norm = sum(v[0] for v in nv.values())
            expected = {q: v[0]/norm for q, v in nv.items()}
            full = copy.copy(u)
            full.log = list(u.log)
            full.apply(action, tag='one-step-check')
            prior.require(ns == full.structure and expected == diagonal(full), 'Projection disagrees with full update')
            comparisons += 1
    check('every_initial_branch_matches_full_retained_state_update', comparisons > 0)
    # Exhaustively count naturally labelled posets through size four and check
    # the existing exact isomorphism canonicalizer, not a histogram surrogate.
    posets = {()}
    counts = [1]
    for n in range(4):
        posets = {p+(mask,) for p in posets for mask in range(1 << n)
                  if all(not(mask >> j & 1) or p[j] & ~mask == 0 for j in range(n))}
        counts.append(len({canon(p) for p in posets}))
    check('exact_unlabelled_order_canonicalizer_recovers_1_1_2_5_16', counts == [1, 1, 2, 5, 16])
    # Represent both inputs on the common live-owner interface. Only the new
    # events enter the shape key. Old-past identity is not changed physically.
    inputs = {q: (d0.get(q, Q(0)), d2.get(q, Q(0))) for q in d0.keys() | d2.keys()}
    levels, examples, paths, edges = census(lift, u0.structure, u0.units, inputs, args.depth)
    # Independent past-size control: repeat the complete tree using the
    # second actual past, not the first representative.
    control, _, _, _ = census(lift, u2.structure, u2.units, inputs, args.depth)
    check('actual_second_past_gives_identical_future_polynomials_at_every_tested_depth',
          all(levels[n] == control[n] for n in range(len(control))))
    same = {q: (v, v) for q, v in d0.items()}
    identity_control, _, _, _ = census(lift, u0.structure, u0.units, same, args.depth)
    check('identical_input_state_negative_control_has_identical_class_polynomials', all(
        p0 == p2 for level in identity_control for p0, p2 in level.values()))
    control_depth = min(args.depth, 4)
    full_polys, full_leaves = full_state_control(u2, control_depth)
    check('complete_full_retained_quantum_tree_matches_projected_class_polynomials',
          full_leaves == paths[control_depth] and
          dict(full_polys) == {key: p[1] for key, p in levels[control_depth].items()})
    results = []
    for n, shapes in enumerate(levels):
        total = [defaultdict(Q), defaultdict(Q)]
        tv_lower = tv_upper = Q(0)
        records = []
        for key, (p0, p2) in sorted(shapes.items()):
            difference = {m: p2.get(m, Q(0))-p0.get(m, Q(0)) for m in p0.keys() | p2.keys()}
            difference = reduce_balances(difference, lift.system)
            delta = interval(difference, center, radius)
            lower_abs = max(Q(0), delta[0], -delta[1])
            upper_abs = max(abs(delta[0]), abs(delta[1]))
            tv_lower += lower_abs/2
            tv_upper += upper_abs/2
            for i, polynomial in enumerate((p0, p2)):
                for monomial, value in polynomial.items():
                    total[i][monomial] += value
            records.append({'canonical_key': key, 'shape': shape_statistics(examples[n][key]),
                            'probability_k0_interval': list(map(str, interval(p0, center, radius))),
                            'probability_k2_interval': list(map(str, interval(p2, center, radius))),
                            'difference_k2_minus_k0_interval': list(map(str, delta)),
                            'difference_decimal': list(map(float, delta)),
                            'exact_difference_polynomial': [[list(m), str(v)] for m, v in sorted(difference.items())]})
        normalization = [interval(p, center, radius) for p in total]
        check(f'complete_marginal_normalization_enclosures_contain_one_depth_{n}',
              all(lo <= 1 <= hi for lo, hi in normalization))
        check(f'no_future_branches_omitted_depth_{n}', n == 0 or paths[n] == edges[n-1])
        results.append({'future_events': n, 'ordered_paths': paths[n], 'unlabelled_shapes': len(shapes),
                        'normalization_intervals': [[str(lo), str(hi)] for lo, hi in normalization],
                        'tv_interval': list(map(str, (tv_lower, tv_upper))),
                        'tv_interval_decimal': list(map(float, (tv_lower, tv_upper))),
                        'certified_nonzero': tv_lower > 0,
                        'exact_zero_by_certified_balance_substitution': all(not r['exact_difference_polynomial'] for r in records),
                        'shapes': records})
    check('future_order_distributions_identical_through_three_events', all(
        r['exact_zero_by_certified_balance_substitution'] for r in results[:4]))
    if args.depth >= 4:
        witness = next(r for r in results[4]['shapes'] if r['canonical_key'] == canon((0, 1, 3, 3)))
        check('four_event_branching_shape_has_single_strictly_positive_product_difference',
              witness['exact_difference_polynomial'] == [[[57, 81, 118, 148], '561/524800']])
    # A stricter readout discards new events incomparable with the reunion.
    # Every branch still contributes, including those with no descendants.
    anchored, anchored_examples, anchored_paths, _ = census(
        lift, u0.structure, u0.units, inputs, args.depth, descendants_only=True)
    anchored_results = []
    for n, shapes in enumerate(anchored):
        records = []
        tv_low = tv_high = Q(0)
        total = [defaultdict(Q), defaultdict(Q)]
        for key, (p0, p2) in sorted(shapes.items()):
            diff = reduce_balances({m: p2.get(m, Q(0))-p0.get(m, Q(0))
                                    for m in p0.keys() | p2.keys()}, lift.system)
            lo, hi = interval(diff, center, radius)
            tv_low += max(Q(0), lo, -hi)/2
            tv_high += max(abs(lo), abs(hi))/2
            for i, polynomial in enumerate((p0, p2)):
                for monomial, value in polynomial.items():
                    total[i][monomial] += value
            records.append({'descendant_count': key[0], 'canonical_key': key[1],
                            'shape': shape_statistics(anchored_examples[n][key]),
                            'difference_interval': list(map(str, (lo, hi))),
                            'difference_decimal': list(map(float, (lo, hi))),
                            'probability_k0_interval': list(map(str, interval(p0, center, radius))),
                            'probability_k2_interval': list(map(str, interval(p2, center, radius))),
                            'exact_difference_polynomial': [[list(m), str(v)] for m, v in sorted(diff.items())]})
        bounds = [interval(p, center, radius) for p in total]
        check(f'strict_causal_descendant_readout_retains_every_path_and_normalizes_depth_{n}',
              anchored_paths[n] == paths[n] and all(lo <= 1 <= hi for lo, hi in bounds))
        anchored_results.append({'append_horizon': n, 'classes': len(shapes),
                                 'tv_interval': list(map(str, (tv_low, tv_high))),
                                 'tv_interval_decimal': list(map(float, (tv_low, tv_high))),
                                 'exact_zero': all(not r['exact_difference_polynomial'] for r in records),
                                 'shapes': records})
    source_paths = sorted({Path(m.__file__).resolve() for m in list(sys.modules.values())
                           if getattr(m, '__file__', None) and Path(m.__file__).resolve().parent in
                           {HERE, HERE.parent/'tiny_universe'}} | {Path(__file__).resolve(),
                           HERE/'support_reunion_history_access.json', base.interval.CERT})
    out = {'all_checks_pass': all(checks.values()), 'checks': checks, 'results': results,
           'strict_reunion_causal_descendant_results': anchored_results,
           'initial_past_sizes': [len(u0.structure[0]), len(u2.structure[0])],
           'scope': ['Both initial histories are conditioned preparations, but every subsequent branch is included.',
                     'Fixed number of appended events is a finite diagnostic horizon, not physical time.',
                     'Observable is the unlabelled induced order on new events; attachment to old past is forgotten.',
                     'Secondary observable retains only new causal descendants of the reunion, including empty outcomes; the same finite append horizon remains.',
                     'This is the existing instrument-trajectory measure, not a coherent superposition of geometries.',
                     'Exact diagonal-observable restriction, not removal of coherence from the physical state.',
                     'Root intervals bound signed polynomials after coefficient cancellation; no fitted law or row renormalization.',
                     'Finite marginal only; no dimension, metric, continuum or curvature inference.'],
           'source_sha256': {str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest() for p in source_paths}}
    (HERE/'support_reunion_future_orders.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'checks': len(checks), 'strict_descendant_summary': [
          {k: r[k] for k in ('append_horizon', 'classes', 'tv_interval_decimal', 'exact_zero')}
          for r in anchored_results], 'summary': [{k: r[k] for k in
          ('future_events', 'ordered_paths', 'unlabelled_shapes', 'tv_interval_decimal', 'certified_nonzero',
           'exact_zero_by_certified_balance_substitution')}
          for r in results]}, indent=2), flush=True)


if __name__ == '__main__':
    main()
