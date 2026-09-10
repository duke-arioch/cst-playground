"""First whole-unit cap: all-length absorption proof and exact finite cylinders.

No cutoff defines the observable. Depth only limits the list of reported
completed shapes; the remaining probability stays in an explicit tail bin.
"""
from collections import defaultdict, deque, Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
import sys

import support_reunion_future_orders as old

HERE = Path(__file__).resolve().parent
base, cp = old.base, old.cp


def absorption(lift, center, radius):
    """A state-uniform finite-block lower bound, independent of payload."""
    s = lift.system
    distance = {}
    targets = []
    for i, j, action, nr, wid in s['edges']:
        if base.is_fork(s['reps'][i][1], action):
            distance[i] = 1
            targets.append((i, j, wid))
    changed = True
    while changed:
        changed = False
        for i, j, action, nr, wid in s['edges']:
            if j in distance and not base.is_fork(s['reps'][i][1], action):
                if i not in distance or distance[i] > distance[j]+1:
                    distance[i] = distance[j]+1
                    changed = True
    assert len(distance) == len(s['reps'])
    bounds, paths = {}, {}
    for depth in range(1, max(distance.values())+1):
        for i in sorted(k for k, v in distance.items() if v == depth):
            options = []
            for src, dst, a, nr, wid in s['edges']:
                if src != i:
                    continue
                fork = base.is_fork(s['reps'][i][1], a)
                if not (fork or distance[dst] == depth-1):
                    continue
                active = base.model.base.active(s['reps'][i][1], a)
                minimum = min(cp.profile(a[0], q, active)
                              for q in product(range(9), repeat=len(a[1])))
                edge = (center[wid]-radius)*minimum
                assert edge > 0
                options.append((edge*(1 if fork else bounds[dst]),
                                [wid]+([] if fork else paths[dst])))
            bounds[i], paths[i] = max(options, key=lambda x: x[0])
    return {'interfaces': len(distance), 'fork_edges': targets,
            'L': max(distance.values()), 'epsilon': str(min(bounds.values())),
            'epsilon_decimal': float(min(bounds.values())),
            'distances': distance, 'witness_weight_paths': paths,
            'per_interface_bounds': {i: str(p) for i, p in bounds.items()}}


def stopped(lift, initial, inputs, depth):
    cut = len(initial.structure[0])
    classes = defaultdict(lambda: [defaultdict(Q), defaultdict(Q)])
    examples = {}
    hits, survivors = Counter(), Counter()
    tails = [[defaultdict(Q), defaultdict(Q)] for _ in range(depth+1)]
    leaves = []
    visits = Counter()

    def add(target, vec, monomial):
        for i in (0, 1):
            target[i][monomial] += sum((v[i] for v in vec.values()), Q(0))

    def visit(st, units, vec, monomial, n, marks):
        visits[n] += 1
        assert visits[n] <= 50000, 'No partial certificate on resource stop'
        survivors[n] += 1
        add(tails[n], vec, monomial)
        if n == depth:
            return
        assert len(units) == 1 and units[0][2] == 1
        for a, (mass, wid, nxt, active, mode) in lift.row(st, units).items():
            ns, nv = old.propagate(st, a, active, mass, vec)
            mi = tuple(sorted(monomial+(() if wid is None else (wid,))))
            newmarks = marks+(a,)
            if mode == 'fork':
                assert set(a[1]) == {name for name, owner in st[1]}
                # Every event since the prepared cut is in the cap's past.
                assert ns[0][-1] >> cut == (1 << n)-1
                future = tuple(p >> cut for p in ns[0][cut:])
                key = (n+1, old.canon(future))
                add(classes[key], nv, mi)
                examples.setdefault(key, future)
                hits[n+1] += 1
                leaves.append((ns, newmarks))
            else:
                visit(ns, nxt, nv, mi, n+1, newmarks)
    visit(initial.structure, initial.units, inputs, (), 0, ())
    return classes, examples, tails, dict(hits), dict(survivors), leaves


def schedule_control(lift, initial, endpoint, marks, inputs):
    """Every linear extension of one completed marked slab, with fixed past."""
    cut = len(initial.structure[0])
    deps = tuple(p >> cut for p in endpoint[0][cut:])
    count = 0
    reference = None

    reference_vector = None
    def visit(done, st, units, mapping, weights, coefficient, vec):
        nonlocal count, reference, reference_vector
        if len(done) == len(marks):
            count += 1
            signature = (tuple(sorted(weights)), coefficient)
            if reference is None:
                reference = signature
                reference_vector = vec
            assert vec == reference_vector, 'Schedule-dependent native payload probability'
            # Scalar square equalities may have different raw monomials;
            # equality will be checked using the full certified log span.
            signatures.append(signature)
            return
        mask = sum(1 << j for j in done)
        for j, original in enumerate(marks):
            if j in done or deps[j] & ~mask:
                continue
            a = cp.pick(st, original[0], original[1])
            assert a[2] == tuple(mapping[o] for o in original[2])
            mass, wid, nxt, active, mode = lift.row(st, units)[a]
            assert (mode == 'fork') == (len(done)+1 == len(marks))
            ns, nv = old.propagate(st, a, active, mass, vec)
            visit(done | {j}, ns, nxt,
                  mapping | {cut+j: len(st[0])},
                  weights+(() if wid is None else (wid,)), coefficient*mass, nv)
    signatures = []
    visit(set(), initial.structure, initial.units, dict(enumerate(range(cut))), (), Q(1), inputs)
    return count, signatures


def full_control(initial, depth=4):
    import copy
    cut = len(initial.structure[0])
    classes = defaultdict(lambda: defaultdict(Q))
    def visit(u, coeff, monomial, n):
        if n == depth:
            return
        for row in u.menu():
            child = copy.copy(u)
            child.log = list(u.log)
            child.max_terms = 100000
            child.apply(row['action'], tag=f'full-stopping-{n}')
            mi = tuple(sorted(monomial+(() if row['index'] is None else (row['index'],))))
            weight = coeff*row['mass']*row['effect']
            if row['mode'] == 'fork':
                shape = tuple(p >> cut for p in child.structure[0][cut:])
                classes[(n+1, old.canon(shape))][mi] += weight
            else:
                visit(child, weight, mi, n+1)
    visit(initial, Q(1), (), 0)
    return classes


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    previous = json.loads((HERE/'support_reunion_future_orders.json').read_text())
    check('previous_result_and_dependency_hashes_current', previous['all_checks_pass'] and all(
        hashlib.sha256((HERE.parent/p).read_bytes()).hexdigest() == h
        for p, h in previous['source_sha256'].items()))
    lift, center, radius = old.runtime.context()
    # Check the exact equations used by old.reduce_balances again.
    import sympy as sp
    from sympy.polys.matrices import DomainMatrix
    rr, pivots = DomainMatrix.from_Matrix(sp.Matrix(lift.system['logs'])).to_field().rref()
    rr = rr.to_Matrix()
    def log_zero(v):
        for i, pivot in enumerate(pivots):
            v -= v[pivot]*rr[i, :]
        return v == sp.zeros(1, 166)
    v = sp.zeros(1, 166)
    v[121], v[119] = 1, -1
    check('reused_balance_substitutions_certified', log_zero(v) and
          Counter(lift.system['rows'][40]) == Counter((118, 118, 119)) and
          Counter(lift.system['rows'][41]) == Counter((120, 121)))
    bound = absorption(lift, center, radius)
    check('all_58_interfaces_have_payload_uniform_positive_path_to_cap',
          bound['interfaces'] == 58 and Q(bound['epsilon']) > 0)
    check('unique_existing_whole_front_fork_edge', bound['fork_edges'] == [(2, 9, 9)])
    u0, u2 = (old.prepared(lift, center, radius, k) for k in (0, 2))
    d0, d2 = old.diagonal(u0), old.diagonal(u2)
    inputs = {q: (d0.get(q, Q(0)), d2.get(q, Q(0))) for q in d0.keys() | d2.keys()}
    depth = 6
    classes, examples, tails, hits, survivors, leaves = stopped(lift, u0, inputs, depth)
    control = stopped(lift, u2, inputs, depth)
    check('second_actual_past_preserves_stopped_class_polynomials', classes == control[0])
    for i, u in enumerate((u0, u2)):
        check(f'full_retained_state_stopped_witness_control_input_{i}',
              full_control(u) == {key: p[i] for key, p in classes.items() if key[0] <= 4})
    same = {q: (p, p) for q, p in d0.items()}
    negative = stopped(lift, u0, same, depth)
    check('identical_payload_negative_control', all(a == b for a, b in negative[0].values()))
    records = []
    for key, (p0, p2) in sorted(classes.items()):
        delta = old.reduce_balances({m: p2.get(m, Q(0))-p0.get(m, Q(0))
                                     for m in p0.keys() | p2.keys()}, lift.system)
        bounds = old.interval(delta, center, radius)
        records.append({'size': key[0], 'canonical_key': key[1],
                        'past_masks': examples[key],
                        'probabilities': [list(map(str, old.interval(p, center, radius))) for p in (p0, p2)],
                        'difference_interval': list(map(str, bounds)),
                        'difference_decimal': list(map(float, bounds)),
                        'exact_difference_polynomial': [[m, str(v)] for m, v in sorted(delta.items())]})
    totals = []
    for n in range(depth+1):
        poly = [defaultdict(Q, tails[n][i]) for i in (0, 1)]
        for (size, key), ps in classes.items():
            if size <= n:
                for i in (0, 1):
                    for m, p in ps[i].items():
                        poly[i][m] += p
        boxes = [old.interval(p, center, radius) for p in poly]
        check(f'completed_plus_unresolved_normalization_depth_{n}', all(a <= 1 <= b for a, b in boxes))
        totals.append({'enumerated_depth': n, 'hit_paths_at_depth': hits.get(n, 0),
                       'surviving_paths': survivors.get(n, 0),
                       'tail_intervals': [list(map(str, old.interval(p, center, radius))) for p in tails[n]],
                       'normalization_intervals': [list(map(str, p)) for p in boxes]})
    check('completed_slabs_have_unique_greatest_cap', all(p['past_masks'][-1] == (1 << (p['size']-1))-1 for p in records))
    check('at_least_one_complete_shape_has_certified_nonzero_difference', any(
        Q(p['difference_interval'][0]) > 0 or Q(p['difference_interval'][1]) < 0 for p in records))
    witness = next(p for p in records if p['size'] == 4)
    check('four_event_cap_diamond_has_strictly_negative_polynomial',
          witness['past_masks'] == (0, 1, 1, 7) and
          witness['exact_difference_polynomial'] == [
              [(9, 57, 81, 119), '-561/1049600'],
              [(9, 57, 82, 123), '-561/1049600']])
    # Replay all linear extensions for every enumerated completed marked slab.
    extensions = 0
    for endpoint, marks in leaves:
        count, signatures = schedule_control(lift, u0, endpoint, marks, inputs)
        extensions += count
        w0, m0 = signatures[0]
        for w, mass in signatures[1:]:
            assert mass == m0
            v = sp.zeros(1, 166)
            for j in w: v[j] += 1
            for j in w0: v[j] -= 1
            assert log_zero(v), 'Schedule-dependent scalar weight'
    check('cap_last_scalar_and_native_payload_weights_equal_under_all_tested_refoliations', extensions > 0)
    # Snapshot only: no extra measurements, no assertion about future S output.
    payload_status = []
    for u in (u0, u2):
        groups = defaultdict(set)
        for (live, archive), component in u.vector.items():
            groups[archive].add(live)
        payload_status.append({'full_basis_terms': len(u.vector),
                               'max_distinct_live_terms_per_archive': max(map(len, groups.values())),
                               'live_state_certified_diagonal_by_record_support': all(len(g) == 1 for g in groups.values())})
    source_paths = sorted({Path(m.__file__).resolve() for m in list(sys.modules.values())
                           if getattr(m, '__file__', None) and Path(m.__file__).resolve().parent in
                           {HERE, HERE.parent/'tiny_universe'}} | {Path(__file__).resolve(),
                           HERE/'support_reunion_future_orders.json', base.interval.CERT})
    out = {'all_checks_pass': all(checks.values()), 'checks': checks, 'absorption_bound': bound,
           'completed_shapes': records, 'finite_partition_checks': totals,
           'completed_ordered_paths': len(leaves), 'replayed_linear_extensions': extensions,
           'post_reunion_live_payload_audit': payload_status,
           'scope': ['First existing whole-unit fork, not first scheduler-selected encounter.',
                     'Slab is cap closed past minus the prepared downset, not necessarily strict future of reunion.',
                     'All-length almost-sure absorption follows from finite-graph uniform effect lower bound.',
                     'Finite enumerated shape classes are exact; all remaining shapes stay in unresolved tail.',
                     'Supplied unit roles and law retained. Not metric geometry or a Bell violation.'],
           'source_sha256': {str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest() for p in source_paths}}
    (HERE/'support_reunion_stopping_boundary.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps({'checks': len(checks), 'L': bound['L'], 'epsilon': bound['epsilon_decimal'],
                      'hits': hits, 'survivors': survivors, 'classes': len(records),
                      'nonzero': [p for p in records if p['exact_difference_polynomial']],
                      'replayed_linear_extensions': extensions}, indent=2), flush=True)


if __name__ == '__main__':
    main()
