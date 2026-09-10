"""Proof-support checks for all-depth typed-history independent-swap invariance.

Finite code checks complement, not replace, the event-class proof in the report.
Quantum columns retain both event records and fixed positive-root amplitudes.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

import support_obligation_funded_recovery as law

cp, HERE = law.cp, Path(__file__).resolve().parent
R = C = Q(1, 4)
CLASSES = {'U-U', 'H-U', 'U-X', 'U-W', 'U-V', 'Ki-U', 'F-U', 'H-H', 'H-X', 'H-W', 'W-W'}


def raw(data):
    scale = 1-R-C if data[2] != law.custody.previous.EMPTY else 1
    return {name: scale*mass for name, mass in data[1].items()}


def event_class(data, event):
    kind, names, _ = event[0][0]
    if kind == 'S':
        return 'U' if names[0] not in data[2] else ('H' if event[0][1] == 0 else 'X')
    if kind == 'T':
        return 'V' if law.custody.previous.colocated(data[:6]) else 'W'
    return kind


def log_record(data, event, nxt, rename=None):
    n = len(data[0][0])
    rename = rename or dict(enumerate(range(n+1)))
    base, cr, cw = event
    action, route, sr, sw = base
    kind, names, owners = action
    before, after = raw(data), raw(nxt)
    outputs = tuple(name for name, owner in nxt[0][1] if owner == n)
    return (rename[n], kind, names, tuple(rename[o] for o in owners), route,
            tuple((name, before[name], data[3][name]) for name in names),
            tuple((name, after[name], nxt[3][name]) for name in outputs),
            tuple((s, rename[o], data[4][s][1]) for s, o in sr),
            tuple((s, rename[o], tuple(sorted(rename[t] for t in rs)), data[4][s][1], nxt[4][s][1]) for s, o, rs in sw),
            tuple((lab, rename[o], data[6][lab][1]) for lab, o in cr),
            tuple((lab, rename[o], tuple(sorted(rename[t] for t in rs)), data[6][lab][1], nxt[6][lab][1]) for lab, o, rs in cw),
            tuple(sorted(rename[t] for t in range(n) if nxt[0][0][n] & (1 << t))),
            law.menu(data, R, C)[event])


def locality(data, event, nxt):
    before, after = raw(data), raw(nxt)
    kind, names, _ = event[0][0]
    assert all(after[name] == mass for name, mass in before.items() if name not in names)
    scale = 1-R-C if data[2] != law.custody.previous.EMPTY else 1
    assert all(before[name]/scale == mass for name, mass in data[1].items())
    out = [name for name, owner in nxt[0][1] if owner == len(data[0][0])]
    if kind == 'S':
        assert all(after[name] == before[names[0]]/2 for name in out)
    elif kind == 'T':
        assert after[names[0]] == before[names[0]]
    else:
        assert sum(after[name] for name in out) == R+C+sum(before[name] for name in names)


def classical_audit():
    counts, classes = Counter(), Counter()
    frontier = [law.initial()]
    for depth in range(4):
        fresh = {}
        for data in frontier:
            row, successors = law.menu(data, R, C), {}
            counts['rows'] += 1
            for event in row:
                nxt = law.step(data, event, R, C)
                locality(data, event, nxt)
                successors[event] = nxt, law.menu(nxt, R, C)
                counts['raw_locality_edges'] += 1
                if depth < 3:
                    fresh[law.key(nxt)] = nxt
            for a, b in combinations(row, 2):
                if not law.independent(data, a, b):
                    continue
                pair = '-'.join(sorted((event_class(data, a), event_class(data, b))))
                assert pair in CLASSES, pair
                classes[pair] += 1
                da, ra = successors[a]
                db, rb = successors[b]
                assert b in ra and a in rb and row[a] == rb[a] and row[b] == ra[b]
                ab, ba = law.step(da, b, R, C), law.step(db, a, R, C)
                n = len(data[0][0])
                rename = dict(enumerate(range(n+2)))
                rename[n], rename[n+1] = n+1, n
                assert law.key(ab) == law.key(ba, rename)
                assert log_record(data, a, da) == log_record(db, a, ba, rename)
                assert log_record(da, b, ab) == log_record(data, b, db, rename)
                counts['full_classical_record_squares'] += 1
        frontier = list(fresh.values())
    assert set(classes) == CLASSES
    return counts, classes


def quantum_column(operations, inputs):
    # A dictionary represents squared magnitudes of a SINGLE coherent column.
    # Every amplitude is its positive square root, not a classical mixture.
    column = {(tuple(sorted(inputs.items())), ()): Q(1)}
    for label, kind, names in operations:
        nxt = {}
        for (live_tuple, records), value in column.items():
            live = dict(live_tuple)
            qs = tuple(live[name] for name in names)
            for edges, outputs, weight in cp.native(kind, qs):
                result = {name: charge for name, charge in live.items() if name not in names}
                out_names = ('S0('+names[0]+')', 'S1('+names[0]+')') if kind == 'S' else (
                    ('F('+','.join(names)+')',) if kind == 'F' else names)
                result.update(zip(out_names, outputs))
                new_records = tuple(sorted(records+((label, kind, edges),)))
                target = (tuple(sorted(result.items())), new_records)
                assert target not in nxt, 'coherent paths must not be silently probability-summed'
                nxt[target] = value*weight*cp.profile(kind, qs, kind in ('Ki', 'F'))
        column = nxt
    return column


def quantum_audit():
    counts, by_pair = Counter(), {}
    for ka, kb in (('S', 'S'), ('S', 'T'), ('S', 'Ki'), ('S', 'F'), ('T', 'T')):
        na = ('a',)
        nb = ('b0', 'b1') if kb in ('Ki', 'F') else ('b',)
        a, b = ('event_a', ka, na), ('event_b', kb, nb)
        totals, seen = Counter(), set()
        for qs in product(range(9), repeat=len(na+nb)):
            inputs = dict(zip(na+nb, qs))
            ab, ba = quantum_column((a, b), inputs), quantum_column((b, a), inputs)
            assert ab == ba and all(w > 0 for w in ab.values())
            assert not seen.intersection(ab)
            seen.update(ab)
            totals['columns'] += 1
            totals['nonzero_entries'] += len(ab)
        by_pair[ka+'-'+kb] = dict(totals)
        counts.update(totals)
    assert counts['columns'] == 1701 and counts['nonzero_entries'] == 20493
    return counts, by_pair


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    prior = json.loads((HERE/'support_obligation_funded_recovery.json').read_text(encoding='utf-8'))
    check('prior_recovery_certificate_and_sources_preserved', prior['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in prior['source_sha256'].items()))
    counts, classes = classical_audit()
    check('all_eleven_declared_independent_pair_classes_exercised', set(classes) == CLASSES)
    check('raw_activity_change_is_local_and_coordinate_map_invertible', counts['raw_locality_edges'] > 0)
    check('full_classical_read_write_records_match_in_both_orders', counts['full_classical_record_squares'] > 0)
    quantum, pairs = quantum_audit()
    check('five_disjoint_native_pair_maps_match_all_coherent_columns', quantum['columns'] == 1701)
    check('retained_records_separate_distinct_input_columns', quantum['nonzero_entries'] == 20493)
    # Negative control: a column-dependent sign is invisible to diagonal
    # probabilities but changes an off-diagonal matrix unit under T tensor T.
    diag = (Q(1)**2, Q(-1)**2)
    off_diagonal = (Q(1)*Q(1), Q(-1)*Q(1))
    check('phase_negative_control_exposes_probability_only_test_limit', diag[0] == diag[1] and off_diagonal[0] != off_diagonal[1])
    data = law.initial()
    cross = law.pick(data, 'S', ('C',), 1)
    data = law.step(data, cross, R, C)
    data = law.step(data, law.pick(data, 'S', ('A',), 0), R, C)
    contact = law.pick(data, 'Ki', tuple(sorted(data[2])))
    done = law.step(data, contact, R, C)
    check('normalized_budget_snapshot_is_not_local_activity_record',
          data[1]['B'] == Q(1, 4) and done[1]['B'] == Q(1, 8) and raw(data)['B'] == raw(done)['B'] == Q(1, 8))
    cp.local_audit()
    check('native_positive_root_and_record_audit_preserved', all(cp.checks.values()))
    out = dict(status='Proof-support certificate for all-depth independent-swap equality of the declared typed record instrument',
               all_checks_pass=all(checks.values()), checks=checks, classical_counts=dict(counts), pair_classes=dict(classes),
               quantum_counts=dict(quantum), quantum_pair_counts=pairs,
               negative_controls=dict(probability_only_phase_test=dict(diagonal=list(map(str, diag)), off_diagonal=list(map(str, off_diagonal))),
                                      normalized_budget=['1/4', '1/8'], invariant_local_activity='1/8'),
               scope=['All-depth statement is proved by event-class exhaustion and adjacent swaps in the companion report, not by census extrapolation.',
                      'Raw activity rho=b*m while active and rho=m after contact is an invertible coordinate change; no event-law change.',
                      'Full native quantum records plus routed permission and read/write event records are retained; positive-root phase convention fixed.',
                      'Equality is up to the canonical permutation of fresh event/record labels and spectator tensor factors.',
                      'No equivalence between arbitrary histories sharing only an untyped causal graph; no measured global scheduler snapshots.',
                      'No preparation graft, general covariance under spacetime transformations, physical geometry, or baseline adoption.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_obligation_order_certificate.py', 'support_obligation_funded_recovery.py',
                   'support_obligation_funded_recovery.json', 'support_custody_readiness_completion.py',
                   'support_stable_occupancy_readiness_gate.py', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_obligation_order_certificate.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
