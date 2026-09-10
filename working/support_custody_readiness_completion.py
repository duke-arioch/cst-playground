"""Readiness waits read the other permission's independently versioned custody.

Native maps and two-site routing are inherited, not new physical postulates.
Exact finite order checks and positive contact paths; no a.s. liveness claim.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

import support_stable_occupancy_readiness_gate as previous

cp, HERE = previous.cp, Path(__file__).resolve().parent
LABELS = ('A', 'C')


def initial():
    base = previous.initial()
    live = dict(base[0][1])
    slots = {lab: (live[name], name) for lab, name in zip(LABELS, base[2])}
    return base + (slots, {lab: () for lab in LABELS})


def validate(data):
    previous.validate(data[:6])
    st, _, holders = data[:3]
    slots, readers = data[6:]
    live = dict(st[1])
    for lab, name in zip(LABELS, holders):
        owner, payload = slots[lab]
        assert payload == name and (name is None or live[name] == owner)
        assert readers[lab] == tuple(sorted(set(readers[lab])))
        assert all(st[0][r] & (1 << owner) for r in readers[lab])


def menu(data, p):
    validate(data)
    slots, readers = data[6:]
    result = {}
    for base_event, weight in previous.menu(data[:6], p, 'fill').items():
        act = base_event[0]
        affected = tuple(lab for lab, name in zip(LABELS, data[2]) if name in act[1])
        writes = tuple((lab, slots[lab][0], readers[lab]) for lab in affected)
        # In a separated cut the occupancy guard suffices. A colocated wait
        # additionally consults the other owner's causal version.
        read_labels = tuple(lab for lab in LABELS if lab not in affected) if (
            act[0] == 'T' and previous.colocated(data[:6])) else ()
        reads = tuple((lab, slots[lab][0]) for lab in read_labels)
        result[(base_event, reads, writes)] = weight
    return result


def footprint(data, event):
    base, reads, writes = event
    local, br, bw = previous.footprint(data[:6], base)
    rr = {('site', site) for site in br} | {('custody', lab) for lab, _ in reads}
    ww = {('site', site) for site in bw} | {('custody', lab) for lab, _, _ in writes}
    return local, rr, ww


def independent(data, a, b):
    la, ra, wa = footprint(data, a)
    lb, rb, wb = footprint(data, b)
    return not (la & lb or wa & (rb | wb) or wb & (ra | wa))


def step(data, event, p):
    base_event, reads, writes = event
    base = previous.step(data[:6], base_event, p)
    slots, readers = data[6:]
    new, past = len(data[0][0]), base[0][0][-1]
    for lab, writer in reads:
        assert slots[lab][0] == writer
        past |= data[0][0][writer] | (1 << writer)
    for lab, writer, frontier in writes:
        assert slots[lab][0] == writer and readers[lab] == frontier
        for owner in (writer,) + frontier:
            past |= data[0][0][owner] | (1 << owner)
    st = data[0][0] + (past,), base[0][1]
    ns, nr = dict(slots), dict(readers)
    for lab, _ in reads:
        nr[lab] = tuple(sorted(set(nr[lab]) | {new}))
    for lab, _, _ in writes:
        ns[lab], nr[lab] = (new, base[2][LABELS.index(lab)]), ()
    result = (st,) + base[1:] + (ns, nr)
    validate(result)
    return result


def pick(data, kind, names, child=None, p=Q(1, 2)):
    return next(e for e in menu(data, p) if e[0][0][:2] == (kind, names) and e[0][1] == child)


def key(data, rename=None):
    rename = rename or dict(enumerate(range(len(data[0][0]))))
    return (previous.key(data[:6], rename),
            tuple((lab, rename[o], name) for lab, (o, name) in sorted(data[6].items())),
            tuple((lab, tuple(sorted(rename[r] for r in rs))) for lab, rs in sorted(data[7].items())))


def audit(data, p, counts):
    row = menu(data, p)
    assert sum(row.values()) == 1
    counts['rows'] += 1
    if previous.colocated(data[:6]):
        counts['ready_rows' if previous.ready(data[:6]) else 'comparable_meeting_rows'] += 1
    successors = {}
    for event in row:
        nxt = step(data, event, p)
        successors[event] = nxt, menu(nxt, p)
        counts['edges'] += 1
        if event[0][0][0] in ('Ki', 'F'):
            assert previous.ready(data[:6]) and nxt[2] == previous.EMPTY
            counts['contact_edges'] += 1
    for a, b in combinations(row, 2):
        if not independent(data, a, b):
            if previous.independent(data[:6], a[0], b[0]):
                counts['new_custody_conflicts'] += 1
            continue
        da, ra = successors[a]
        db, rb = successors[b]
        assert b in ra and a in rb, ('support', a, b)
        assert row[a]*ra[b] == row[b]*rb[a], ('weight', a, b)
        n = len(data[0][0])
        rename = dict(enumerate(range(n+2)))
        rename[n], rename[n+1] = n+1, n
        assert key(step(da, b, p)) == key(step(db, a, p), rename), ('state', a, b)
        counts['independent_squares'] += 1
    # A bounded structural recovery probe on EVERY active colocated fixture:
    # two staying advances restore incomparability despite any reader history.
    if previous.colocated(data[:6]):
        a = pick(data, 'S', (data[2][0],), 0, p)
        da = step(data, a, p)
        b = pick(da, 'S', (da[2][1],), 0, p)
        dab = step(da, b, p)
        assert previous.ready(dab[:6])
        counts['two_stay_recovery_probes'] += 1


def main():
    checks, counts = {}, Counter()
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    old = json.loads((HERE/'support_stable_occupancy_readiness_gate.json').read_text(encoding='utf-8'))
    check('prior_certificate_and_sources_preserved', old['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in old['source_sha256'].items()))

    data, p = initial(), Q(1, 2)
    cross = pick(data, 'S', ('C',), 1)
    arrived = step(data, cross, p)
    check('arrival_comparable_row_is_now_complete', not previous.ready(arrived[:6]) and sum(menu(arrived, p).values()) == 1)
    stay = pick(arrived, 'S', ('A',), 0)
    wait = pick(arrived, 'T', (arrived[2][1],))
    check('former_positive_zero_pair_is_explicit_read_write_conflict',
          previous.independent(arrived[:6], wait[0], stay[0]) and not independent(arrived, wait, stay)
          and wait[1] == (('A', 1),))
    waited = step(arrived, wait, p)
    check('read_preserves_other_custody_version_and_records_reader',
          waited[6]['A'] == arrived[6]['A'] and waited[7]['A'] == (6,))
    check('old_staying_write_stales_after_read', stay not in menu(waited, p))
    rebound = pick(waited, 'S', ('A',), 0)
    lower = step(waited, rebound, p)
    check('rebound_stay_includes_reader_causal_edge', lower[0][0][-1] & (1 << 6) != 0 and not previous.ready(lower[:6]))
    next_stay = pick(lower, 'S', (lower[2][1],), 0)
    recovered = step(lower, next_stay, p)
    check('second_stay_restores_contact_after_a_readiness_wait', previous.ready(recovered[:6]))
    quick = step(arrived, stay, p)
    check('no_wait_single_stay_contact_path_survives', previous.ready(quick[:6]))
    check('staying_steps_do_not_renew_occupancy', recovered[4:6] == waited[4:6])
    contact = pick(recovered, 'Ki', tuple(sorted(recovered[2])))
    done = step(recovered, contact, p)
    check('contact_consumes_both_permissions_and_custody_payloads', done[2] == previous.EMPTY
          and all(name is None for _, name in done[6].values()) and sum(menu(done, p).values()) == 1)
    # Sum Ki/F at the last step; their weighted effect is pI for every input.
    quick_probability = menu(data, p)[cross]*menu(arrived, p)[stay]*p
    delayed_probability = menu(data, p)[cross]*menu(arrived, p)[wait]*menu(waited, p)[rebound]*menu(lower, p)[next_stay]*p
    check('positive_coarse_contact_cylinders', quick_probability == Q(1, 512) and delayed_probability == Q(1, 65536))
    # An omitted frontier really does lose a dependency, not just a menu tag.
    bad_event = (rebound[0], rebound[1], tuple((lab, writer, ()) for lab, writer, _ in rebound[2]))
    try:
        step(waited, bad_event, p)
        rejected = False
    except AssertionError:
        rejected = True
    check('omitted_reader_frontier_is_rejected', rejected)
    print('Small witnesses pass; starting bounded exact census.', flush=True)

    for p in (Q(1, 3), Q(1, 2), Q(3, 4)):
        frontier = [initial()]
        for depth in range(4):
            fresh = {}
            for state in frontier:
                audit(state, p, counts)
                if depth < 3:
                    for event in menu(state, p):
                        nxt = step(state, event, p)
                        fresh[key(nxt)] = nxt
            frontier = list(fresh.values())
    check('finite_rows_normalized_and_independent_squares_exact', counts['independent_squares'] > 0)
    check('census_includes_legal_contacts_and_new_conflicts', counts['contact_edges'] > 0 and counts['new_custody_conflicts'] > 0)
    check('all_colocated_fixtures_pass_two_stay_recovery', counts['two_stay_recovery_probes'] > 0)
    cp.local_audit()
    check('native_charge_maps_and_retained_records_unchanged', all(cp.checks.values()))
    check('contact_effect_completes_reserve_for_every_charge_pair', all(
        Q(2, 3)*cp.profile('Ki', qs, True)+Q(1, 3)*cp.profile('F', qs, True) == 1
        for qs in product(range(9), repeat=2)))
    out = dict(status='Normalized custody-readiness candidate passes finite independent-order and contact-recovery gates; liveness open',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts),
               witness=dict(p='1/2', quick_contact_probability=str(quick_probability),
                            contact_after_wait_probability=str(delayed_probability),
                            prior_false_independence='now a custody read/write conflict',
                            recovery_after_wait='S_A stays then S_C stays; full causal edges retained'),
               scope=['Prepared two-site terminal boundary; supplied site routing and independently versioned permission custody.',
                      'Colocated readiness waits read other custody and write own; separated waits consult occupancy only and write own custody.',
                      'Custody writers incorporate all completed readers; full causal order used for native eligibility.',
                      'Finite exact census at p=1/3,1/2,3/4 through three successor levels, plus local recovery probes.',
                      'Contact cylinder probabilities sum retained charge records and Ki/F types, not conditioning away their physical effects.',
                      'No almost-sure contact, finite-mean completion, preparation graft, geometry, distributed implementation, or semaphore renewal claim.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_custody_readiness_completion.py', 'support_stable_occupancy_readiness_gate.py',
                   'support_stable_occupancy_readiness_gate.json', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_custody_readiness_completion.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
