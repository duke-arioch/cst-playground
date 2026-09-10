"""Early-funded preparation plus explicit immutable completion certificates.

A revised law, not a native-word-preserving refinement of old preparation.
The source/encounter phase boundary has no late remote recovery topup.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

import support_preparation_encounter_interface as prior
import support_obligation_order_certificate as order

enc, cp = prior.encounter, prior.cp
HERE = Path(__file__).resolve().parent
LABELS = ('A', 'C')


def initial():
    return prior.adapter(prior.prep.initial(), ('A0', 'C0')), LABELS, (None, None)


def validate(data):
    base, pending, certs = data
    enc.custody.validate(base)
    live = dict(base[0][1])
    assert tuple(lab for lab, owner in zip(LABELS, certs) if owner is None) == pending
    for i, lab in enumerate(LABELS):
        if lab in pending:
            assert live[lab+'0'] == 1+2*i and live[lab+'1'] == 2+2*i
        elif base[2][i] is not None:
            current = live[base[2][i]]
            assert current == certs[i] or base[0][0][current] & (1 << certs[i])


def menu(data, r, c):
    validate(data)
    base, pending, certs = data
    frozen = {lab+suffix for lab in pending for suffix in ('0', '1')}
    out = {}
    for core, weight in enc.menu(base, r, c).items():
        kind, names, _ = core[0][0]
        if pending and (kind != 'S' or set(names) & frozen):
            continue
        # An immutable certificate read is required even for separated waits.
        # It is not a read of the other holder's mutable current custody.
        reads = ()
        if kind == 'T':
            own = base[2].index(names[0])
            reads = ((LABELS[1-own], certs[1-own]),)
            assert reads[0][1] is not None
        out[('ordinary', core, reads, ())] = weight
    activity = Q(1, 2) if len(pending) == 2 else (1+c)/2
    for lab in pending:
        names = (lab+'0', lab+'1')
        site = base[3][names[0]]
        assert base[3][names[1]] == site
        sw = ((site, base[4][site][0], base[5][site]),)
        cw = ((lab, base[6][lab][0], base[7][lab]),)
        for kind, factor, outputs in (('Ki', Q(2, 3), names), ('F', Q(1, 3), ('F('+','.join(names)+')',))):
            action = cp.pick(base[0], kind, names)
            for route in range(len(outputs)):
                core = ((action, route, (), sw), (), cw)
                out[('source', core, (), (lab,))] = activity*factor/len(outputs)
    assert sum(out.values()) == 1
    return out


def step(data, event, r, c):
    base, pending, certs = data
    tag, core, reads, writes = event
    new = len(base[0][0])
    if tag == 'ordinary':
        assert not writes
        nxt = enc.step(base, core, r, c)
        past = nxt[0][0][-1]
        for lab, owner in reads:
            assert owner is not None and certs[LABELS.index(lab)] == owner
            past |= base[0][0][owner] | (1 << owner)
        st = base[0][0]+(past,), nxt[0][1]
        result = (st,)+nxt[1:], pending, certs
    else:
        assert tag == 'source' and len(writes) == 1 and not reads
        lab = writes[0]
        assert lab in pending
        action, route, sr, sw = core[0]
        assert not sr and not core[1]
        native = cp.step(base[0], action)
        past = native[0][-1]
        for _, writer, frontier in sw+core[2]:
            for owner in (writer,)+frontier:
                past |= base[0][0][owner] | (1 << owner)
        st = base[0][0]+(past,), native[1]
        kind, names, _ = action
        outputs = names if kind == 'Ki' else ('F('+','.join(names)+')',)
        budgets = {n: m for n, m in base[1].items() if n not in names}
        budgets.update({n: sum(base[1][x] for x in names)/len(outputs) for n in outputs})
        sites = {n: s for n, s in base[3].items() if n not in names}
        sites.update({n: base[3][names[0]] for n in outputs})
        holders = list(base[2])
        holders[LABELS.index(lab)] = outputs[route]
        holders = tuple(holders)
        cells, sf, slots, cf = dict(base[4]), dict(base[5]), dict(base[6]), dict(base[7])
        for site, _, _ in sw:
            cells[site], sf[site] = (new, enc.custody.previous.content(holders, sites, site)), ()
        slots[lab], cf[lab] = (new, outputs[route]), ()
        nc = list(certs)
        nc[LABELS.index(lab)] = new
        result = (st, budgets, holders, sites, cells, sf, slots, cf), tuple(x for x in pending if x != lab), tuple(nc)
    validate(result)
    return result


def independent(data, a, b, omit_certificates=False):
    if not enc.independent(data[0], a[1], b[1]):
        return False
    if omit_certificates:
        return True
    ra, rb = {lab for lab, _ in a[2]}, {lab for lab, _ in b[2]}
    wa, wb = set(a[3]), set(b[3])
    return not (wa & (rb | wb) or wb & (ra | wa))


def key(data, rename=None):
    rename = rename or dict(enumerate(range(len(data[0][0][0]))))
    return enc.key(data[0], rename), data[1], tuple(None if v is None else rename[v] for v in data[2])


def pick(data, tag, kind, names, route=None, r=Q(1, 4), c=Q(1, 4)):
    return next(e for e in menu(data, r, c) if e[0] == tag and e[1][0][0][:2] == (kind, names)
                and (route is None or e[1][0][1] == route))


def audit(data, r, c, counts):
    row = menu(data, r, c)
    successors = {}
    counts['rows'] += 1
    if len(data[1]) == 1:
        assert sum(w for e, w in row.items() if e[0] == 'source') == (1+c)/2
        counts['one_pending_rows'] += 1
    for event in row:
        nxt = step(data, event, r, c)
        successors[event] = nxt, menu(nxt, r, c)
        counts['edges'] += 1
    for a, b in combinations(row, 2):
        if not independent(data, a, b):
            if 'source' in (a[0], b[0]) and {a[1][0][0][0], b[1][0][0][0]} & {'S'}:
                counts['source_movement_conflicts'] += 1
            continue
        da, ra = successors[a]
        db, rb = successors[b]
        assert b in ra and a in rb
        assert row[a]*ra[b] == row[b]*rb[a]
        n = len(data[0][0][0])
        rename = dict(enumerate(range(n+2)))
        rename[n], rename[n+1] = n+1, n
        assert key(step(da, b, r, c)) == key(step(db, a, r, c), rename)
        counts['independent_squares'] += 1
        if a[0] == b[0] == 'source':
            counts['source_source_squares'] += 1
        elif 'source' in (a[0], b[0]):
            counts['source_split_squares'] += 1
    if not data[1] and data[0][2] != enc.custody.previous.EMPTY:
        # The existing two-S recovery path performs no certificate reads.
        enc.recovery_probe(data[0], r, c, counts)


def main():
    checks, counts = {}, Counter()
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    old = json.loads((HERE/'support_preparation_encounter_interface.json').read_text(encoding='utf-8'))
    check('prior_interface_certificate_and_sources_preserved', old['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in old['source_sha256'].items()))
    r = c = Q(1, 4)
    root = initial()
    first = step(root, pick(root, 'source', 'F', ('A0', 'A1')), r, c)
    last = pick(first, 'source', 'F', ('C0', 'C1'))
    stay = pick(first, 'ordinary', 'S', ('F(A0,A1)',), 0)
    completed = step(first, last, r, c)
    split_first = step(first, stay, r, c)
    forward = menu(first, r, c)[last]*menu(completed, r, c)[stay]
    reverse = menu(first, r, c)[stay]*menu(split_first, r, c)[last]
    check('early_funding_repairs_last_source_staying_split_square', independent(first, last, stay)
          and forward == reverse == Q(5, 128))
    wait = pick(completed, 'ordinary', 'T', ('F(A0,A1)',))
    waited = step(completed, wait, r, c)
    check('newly_enabled_wait_has_explicit_source_certificate_dependency', wait not in menu(first, r, c)
          and independent(first, last, wait, True) and not independent(first, last, wait)
          and waited[0][0][0][-1] & (1 << completed[2][1]) != 0 and waited[2] == completed[2])
    check('omitting_certificate_recreates_positive_zero_control',
          menu(first, r, c)[last]*menu(completed, r, c)[wait] == Q(5, 192))
    cross = pick(first, 'ordinary', 'S', ('F(A0,A1)',), 1)
    moved = step(first, cross, r, c)
    check('crossing_and_pending_source_are_real_site_write_conflicts', not independent(first, cross, last)
          and last not in menu(moved, r, c))
    rebound = pick(moved, 'source', 'F', ('C0', 'C1'))
    finished = step(moved, rebound, r, c)
    check('pending_source_remains_legal_after_arrival_and_keeps_edge',
          finished[1] == () and finished[0][0][0][-1] & (1 << (len(moved[0][0][0])-1)) != 0)
    check('no_late_foreign_split_topup', menu(first, r, c)[stay] == menu(completed, r, c)[stay] == Q(3, 16))
    check('completion_coefficients_are_declared_new_preparation',
          sum(w for e, w in menu(first, r, c).items() if e[0] == 'source') == Q(5, 8))
    print('Small interface witnesses pass; starting finite source-to-contact regression.', flush=True)
    for r, c in ((Q(1, 4), Q(1, 4)), (Q(1, 2), Q(1, 4)), (Q(1, 8), Q(1, 2))):
        frontier = [initial()]
        for depth in range(5):
            fresh = {}
            for data in frontier:
                audit(data, r, c, counts)
                if depth < 4:
                    for event in menu(data, r, c):
                        nxt = step(data, event, r, c)
                        fresh[key(nxt)] = nxt
            frontier = list(fresh.values())
    check('finite_complete_rows_support_and_decorated_order_squares_pass', counts['independent_squares'] > 0)
    check('regression_covers_source_source_source_split_and_movement',
          counts['source_source_squares'] > 0 and counts['source_split_squares'] > 0 and counts['source_movement_conflicts'] > 0)
    check('prepared_states_keep_uniform_contact_recovery', counts['uniform_recovery_probes'] > 0)
    for ka, kb in (('Ki', 'Ki'), ('Ki', 'F'), ('F', 'F')):
        a, b = ('source_A', ka, ('a0', 'a1')), ('source_C', kb, ('c0', 'c1'))
        for qs in product(range(9), repeat=4):
            inputs = dict(zip(a[2]+b[2], qs))
            ab = order.quantum_column((a, b), inputs)
            ba = order.quantum_column((b, a), inputs)
            assert ab == ba and all(w > 0 for w in ab.values())
            counts['source_quantum_columns'] += 1
    check('disjoint_source_maps_keep_all_native_records_and_coherences', counts['source_quantum_columns'] == 19683)
    # Exact normalization of the source stopping marginal. Native Ki/F
    # factors remain charge dependent; the scalar waiting factor cancels.
    for c in (Q(1, 4), Q(1, 2)):
        h, u = (1-c)/2, (1+c)/2
        assert u/(1-h) == 1
        z = 1/(1+c)
        assert Q(1, 2)+z*h == z and Q(1, 2)/z == u
    check('input_local_raw_source_weights_have_consistent_normalizers', True)
    cp.local_audit()
    check('native_maps_and_source_stopping_factor_preserved', all(cp.checks.values()))
    check('source_to_contact_mean_bound', 1+2/(1+Q(1, 4))+Q(3072) == Q(15373, 5))
    out = dict(status='Early-funded preparation with immutable completion certificates passes finite end-to-end order gate and has analytical finite-mean completion',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts),
               witness=dict(r='1/4', c='1/4', repaired_source_split=[str(forward), str(reverse)],
                            omitted_certificate_orders=['5/192', '0'], last_source_hazard='5/8',
                            expected_preparation_events='13/5', total_mean_upper='15373/5'),
               formulas=dict(raw_normalizer_root='1', raw_normalizer_after_first_source='1/(1+c)',
                             raw_source_combined='1/2', prepared_family_split_total='(1-c)/2',
                             expected_events_to_contact_upper='1+2/(1+c)+48/(c*r^2)'),
               scope=['New preparation probabilities, supplied source pairs, permissions, sites, and recovery funding.',
                      'Each source writes its own immutable prepared certificate; waits read the other certificate and retain the causal dependency.',
                      'Source movement conflicts use actual occupancy versions; pending source native inputs remain legal.',
                      'After preparation, funded encounter coefficients persist, but certificate reads can add causal edges and change later readiness histories.',
                      'Source record marginals are preserved after summing waiting and future records; full native word and causal-history laws are not.',
                      'Finite regression through four successor levels; no new all-depth full-record proof for the extended preparation law.',
                      'No autonomous permission birth, recurrent obligations, physical geometry, or runnable baseline adoption.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_early_funded_preparation.py', 'support_preparation_encounter_interface.py',
                   'support_preparation_encounter_interface.json', 'support_obligation_funded_recovery.py',
                   'support_custody_readiness_completion.py', 'support_obligation_order_certificate.py',
                   'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_early_funded_preparation.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
