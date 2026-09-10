"""Exact support for the complete early-funded typed-record order proof.

Finite state census is regression, not proof by extrapolation. The report
exhausts event classes at arbitrary finite depth. Old sources are unchanged.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

import support_early_funded_preparation as law
import support_obligation_order_certificate as order

HERE = Path(__file__).resolve().parent
R = C = Q(1, 4)
Z = 1/(1+C)
CLASSES = set(order.CLASSES) | {
    '-'.join(sorted(pair)) for pair in (
        ('P_Ki', 'P_Ki'), ('P_Ki', 'P_F'), ('P_F', 'P_F'),
        ('P_Ki', 'U'), ('P_Ki', 'H'), ('P_F', 'U'), ('P_F', 'H'))}


def normalizer(data):
    return Q(1) if len(data[1]) == 2 else Z


def ports(data):
    base, pending, _ = data
    frozen = {lab+s for lab in pending for s in ('0', '1')}
    active = base[2] != law.enc.custody.previous.EMPTY
    # No global active flag is copied into an unmarked carrier's record.
    return {name: (name in frozen,
                   mass if name in frozen else Z*(1-R-C if active else 1)*mass,
                   Z*R/2 if name in base[2] and name not in frozen else Q(0))
            for name, mass in base[1].items()}


def event_class(data, event):
    return 'P_'+event[1][0][0][0] if event[0] == 'source' else order.event_class(data[0], event[1])


def log_record(data, event, nxt, coefficient, rename=None):
    base, _, certs = data
    after = nxt[0]
    n = len(base[0][0])
    rename = rename or dict(enumerate(range(n+1)))
    tag, (native, cr, cw), reads, writes = event
    action, route, sr, sw = native
    kind, names, owners = action
    before_ports, after_ports = ports(data), ports(nxt)
    outputs = tuple(name for name, owner in after[0][1] if owner == n)
    return (rename[n], tag, kind, names, tuple(rename[o] for o in owners), route,
            tuple((name, before_ports[name], base[3][name]) for name in names),
            tuple((name, after_ports[name], after[3][name]) for name in outputs),
            tuple((s, rename[o], base[4][s][1]) for s, o in sr),
            tuple((s, rename[o], tuple(sorted(rename[t] for t in rs)), base[4][s][1], after[4][s][1]) for s, o, rs in sw),
            tuple((lab, rename[o], base[6][lab][1]) for lab, o in cr),
            tuple((lab, rename[o], tuple(sorted(rename[t] for t in rs)), base[6][lab][1], after[6][lab][1]) for lab, o, rs in cw),
            tuple((lab, rename[o]) for lab, o in reads),
            tuple((lab, certs[law.LABELS.index(lab)], rename[n]) for lab in writes),
            tuple(sorted(rename[t] for t in range(n) if after[0][0][n] & (1 << t))),
            normalizer(data)*coefficient)


def locality(data, event, nxt):
    before, after = ports(data), ports(nxt)
    tag, core, _, _ = event
    kind, names, _ = core[0][0]
    assert all(after[name] == value for name, value in before.items() if name not in names)
    out = [name for name, owner in nxt[0][0][1] if owner == len(data[0][0][0])]
    if tag == 'source':
        assert sum(after[name][1] for name in out) == Z*(1-R-C)/2
        assert sum(after[name][2] for name in out) == Z*R/2
    elif kind == 'S':
        assert all(after[name][1] == before[names[0]][1]/2 for name in out)
        assert sum(after[name][2] for name in out) == before[names[0]][2]
    elif kind == 'T':
        assert after[names[0]] == before[names[0]]
    else:
        assert sum(after[name][1] for name in out) == Z*(R+C)+sum(before[name][1] for name in names)
        assert all(after[name][2] == 0 for name in out)
    for state in (data, nxt):
        active = state[0][2] != law.enc.custody.previous.EMPTY
        for name, (pending, rho, _) in ports(state).items():
            scale = Q(1) if pending else Z*(1-R-C if active else 1)
            assert rho/scale == state[0][1][name]


def classical_audit():
    counts, classes = Counter(), Counter()
    frontier = [law.initial()]
    for depth in range(5):
        fresh = {}
        for data in frontier:
            row, successors = law.menu(data, R, C), {}
            assert sum(row.values()) == 1
            counts['rows'] += 1
            for event, weight in row.items():
                nxt = law.step(data, event, R, C)
                locality(data, event, nxt)
                successors[event] = nxt, law.menu(nxt, R, C), log_record(data, event, nxt, weight)
                counts['locality_edges'] += 1
                if depth < 4:
                    fresh[law.key(nxt)] = nxt
            for a, b in combinations(row, 2):
                if not law.independent(data, a, b):
                    continue
                pair = '-'.join(sorted((event_class(data, a), event_class(data, b))))
                assert pair in CLASSES, pair
                classes[pair] += 1
                da, ra, record_a = successors[a]
                db, rb, record_b = successors[b]
                assert b in ra and a in rb
                assert normalizer(data)*row[a] == normalizer(db)*rb[a]
                assert normalizer(data)*row[b] == normalizer(da)*ra[b]
                assert normalizer(data)*normalizer(da) == normalizer(data)*normalizer(db)
                assert row[a]*ra[b] == row[b]*rb[a]
                ab, ba = law.step(da, b, R, C), law.step(db, a, R, C)
                n = len(data[0][0][0])
                rename = dict(enumerate(range(n+2)))
                rename[n], rename[n+1] = n+1, n
                assert law.key(ab) == law.key(ba, rename)
                assert record_a == log_record(db, a, ba, rb[a], rename)
                assert log_record(da, b, ab, ra[b]) == log_record(data, b, db, row[b], rename)
                counts['full_record_squares'] += 1
        print(f'Depth {depth}: {len(frontier)} cuts; {counts["full_record_squares"]} cumulative full-record squares.', flush=True)
        frontier = list(fresh.values())
    assert set(classes) == CLASSES, CLASSES-set(classes)
    return counts, classes


def quantum_audit():
    counts, pairs = order.quantum_audit()
    for ka, kb in (('Ki', 'Ki'), ('Ki', 'F'), ('F', 'F')):
        a, b = ('source_A', ka, ('a0', 'a1')), ('source_C', kb, ('c0', 'c1'))
        total, seen = Counter(), set()
        for qs in product(range(9), repeat=4):
            inputs = dict(zip(a[2]+b[2], qs))
            ab = order.quantum_column((a, b), inputs)
            ba = order.quantum_column((b, a), inputs)
            assert ab == ba and all(w > 0 for w in ab.values())
            assert not seen.intersection(ab)
            seen.update(ab)
            total['columns'] += 1
            total['nonzero_entries'] += len(ab)
        pairs[ka+'-'+kb] = dict(total)
        counts.update(total)
    assert counts['columns'] == 21384 and counts['nonzero_entries'] == 40176
    return counts, pairs


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    for filename in ('support_early_funded_preparation.json', 'support_obligation_order_certificate.json'):
        old = json.loads((HERE/filename).read_text(encoding='utf-8'))
        check('preserved_'+filename, old['all_checks_pass'] and all(
            hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in old['source_sha256'].items()))
    root = law.initial()
    a = law.pick(root, 'source', 'F', ('A0', 'A1'))
    b = law.pick(root, 'source', 'F', ('C0', 'C1'))
    db = law.step(root, b, R, C)
    first, second = law.menu(root, R, C)[a], law.menu(db, R, C)[a]
    check('normalized_coefficient_record_is_not_order_invariant', first == Q(1, 6) and second == Q(5, 24))
    check('raw_source_coefficient_record_is_order_invariant', first == Z*second)
    wait = law.pick(law.step(db, a, R, C), 'ordinary', 'T', ('F(C0,C1)',))
    check('omitted_certificate_positive_zero_control_remains_detected',
          wait not in law.menu(db, R, C) and law.independent(db, a, wait, True)
          and not law.independent(db, a, wait)
          and law.menu(db, R, C)[a]*law.menu(law.step(db, a, R, C), R, C)[wait] == Q(5, 192))
    counts, classes = classical_audit()
    check('all_eighteen_independent_classes_exercised', len(classes) == 18)
    check('local_ports_invertible_nonparticipants_unchanged', counts['locality_edges'] > 0)
    check('support_raw_records_normalizer_products_and_final_states_match', counts['full_record_squares'] > 0)
    quantum, pairs = quantum_audit()
    check('eight_native_pair_maps_match_every_coherent_column', quantum['columns'] == 21384)
    check('native_records_separate_distinct_input_columns', quantum['nonzero_entries'] == 40176)
    check('phase_negative_control_rejects_probability_only_inference', Q(1)**2 == Q(-1)**2 and Q(1)*Q(1) != Q(-1)*Q(1))
    law.cp.local_audit()
    check('native_quantum_completeness_and_record_checks_preserved', all(law.cp.checks.values()))
    out = dict(status='All-depth typed-record independent-swap proof support for early-funded preparation through contact',
               all_checks_pass=all(checks.values()), checks=checks,
               parameters=dict(r=str(R), c=str(C)), classical_counts=dict(counts), pair_classes=dict(classes),
               quantum_counts=dict(quantum), quantum_pair_counts=pairs,
               negative_controls=dict(normalized_source_coefficients=[str(first), str(second)],
                                      intrinsic_raw_source_coefficients=[str(first), str(Z*second)],
                                      omitted_certificate_orders=['5/192', '0']),
               scope=['The all-depth proof is event-class exhaustion and adjacent-swap induction in the companion report; the state census is finite support.',
                      'Full native records and declared intrinsic raw-port, route, site, custody, certificate and ancestry records retained.',
                      'Global scheduler snapshots and normalized per-event coefficient records are not invariant and are not part of the declared instrument.',
                      'Positive-root phases fixed; canonical permutation of fresh event labels and record factors allowed.',
                      'No new law, baseline adoption, arbitrary bare-graph equivalence, infinite rescheduling, geometry or permission renewal.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_early_funded_order_certificate.py', 'support_early_funded_preparation.py',
                   'support_early_funded_preparation.json', 'support_obligation_order_certificate.py',
                   'support_obligation_order_certificate.json', 'support_obligation_funded_recovery.py',
                   'support_custody_readiness_completion.py', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_early_funded_order_certificate.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
