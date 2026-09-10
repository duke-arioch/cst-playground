"""Stable permission occupancy with read/write versions and reader frontiers.

Gap rule: dependency-consistent subinstrument, not normalized at blocked meetings.
Fill rule: normalized diagnostic with an undeclared readiness dependency.
Neither is adopted as a complete covariant encounter law.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json
import support_versioned_site_registry_gate as previous

cp, HERE = previous.cp, Path(__file__).resolve().parent
EMPTY = (None, None)


def content(holders, sites, site):
    return tuple(label for label, name in zip(('A', 'C'), holders) if name is not None and sites[name] == site)


def initial():
    st, budgets, holders, sites, old = previous.initial()
    cells = {s: (v[0], content(holders, sites, s)) for s, v in old.items()}
    return st, budgets, holders, sites, cells, {0: (), 1: ()}


def colocated(data):
    return data[2] != EMPTY and data[3][data[2][0]] == data[3][data[2][1]]


def ready(data):
    if not colocated(data):
        return False
    pair = tuple(sorted(data[2]))
    return any(a[0] == 'Ki' and a[1] == pair for a in cp.menu(data[0]))


def validate(data):
    st, budgets, holders, sites, cells, readers = data
    assert set(budgets) == set(dict(st[1])) == set(sites)
    assert sum(budgets.values()) == 1 and all(m > 0 for m in budgets.values())
    assert holders == EMPTY or (len(set(holders)) == 2 and all(h in budgets for h in holders))
    for s, (writer, identities) in cells.items():
        assert identities == content(holders, sites, s)
        assert readers[s] == tuple(sorted(set(readers[s])))
        assert all(st[0][r] & (1 << writer) for r in readers[s])


def menu(data, p, mode='gap'):
    validate(data)
    st, budgets, holders, sites, cells, readers = data
    active = holders != EMPTY
    def writes(sites0):
        return tuple((s, cells[s][0], readers[s]) for s in sorted(set(sites0)))
    out = {}
    for name, mass in budgets.items():
        act = cp.pick(st, 'S', (name,))
        if name in holders:
            out[(act, 0, (), ())] = (1-p)*mass/2
            out[(act, 1, (), writes((0, 1)))] = (1-p)*mass/2
        else:
            out[(act, None, (), ())] = mass*(1-p if active else 1)
    offer_wait = active and (not colocated(data) if mode == 'gap' else not ready(data))
    if offer_wait and p:
        for name in holders:
            s = sites[name]
            act = cp.pick(st, 'T', (name,))
            out[(act, None, ((s, cells[s][0]),), ())] = p/2
    if active and ready(data) and p:
        names = tuple(sorted(holders))
        for kind, factor in (('Ki', Q(2, 3)), ('F', Q(1, 3))):
            act = cp.pick(st, kind, names)
            out[(act, None, (), writes((sites[names[0]],)))] = p*factor
    return out


def footprint(data, event):
    act, child, read_refs, write_refs = event
    local = {('carrier', n) for n in act[1]}
    local |= {('permission', lab) for lab, name in zip(('A', 'C'), data[2]) if name in act[1]}
    return local, {s for s, _ in read_refs}, {s for s, _, _ in write_refs}


def independent(data, a, b):
    la, ra, wa = footprint(data, a)
    lb, rb, wb = footprint(data, b)
    return not (la & lb or wa & (rb | wb) or wb & (ra | wa))


def step(data, event, p):
    st, budgets, holders, sites, cells, readers = data
    act, child, read_refs, write_refs = event
    native = cp.step(st, act)
    new, past = len(st[0]), native[0][-1]
    for s, writer in read_refs:
        assert cells[s][0] == writer
        past |= st[0][writer] | (1 << writer)
    for s, writer, frontier in write_refs:
        assert cells[s][0] == writer and readers[s] == frontier
        for owner in (writer,)+frontier:
            past |= st[0][owner] | (1 << owner)
    nxt = st[0]+(past,), native[1]
    nb, nh, ns = dict(budgets), list(holders), dict(sites)
    names = act[1]
    if act[0] == 'S':
        name = names[0]
        mass, site = nb.pop(name), ns.pop(name)
        children = ('S0('+name+')', 'S1('+name+')')
        nb.update({n: mass/2 for n in children})
        ns.update({children[0]: site, children[1]: 1-site})
        if name in nh:
            nh[nh.index(name)] = children[child]
    elif act[0] in ('Ki', 'F'):
        total = p+(1-p)*sum(budgets[n] for n in names)
        nb = {n: (1-p)*m for n, m in budgets.items() if n not in names}
        outputs = names if act[0] == 'Ki' else ('F('+','.join(names)+')',)
        nb.update({n: total/len(outputs) for n in outputs})
        ns = {n: s for n, s in sites.items() if n not in names}
        ns.update({n: sites[names[0]] for n in outputs})
        nh = list(EMPTY)
    else:
        assert act[0] == 'T'
    nh = tuple(nh)
    nc, nr = dict(cells), dict(readers)
    for s, _ in read_refs:
        nr[s] = tuple(sorted(set(nr[s]) | {new}))
    for s, _, _ in write_refs:
        nc[s], nr[s] = (new, content(nh, ns, s)), ()
    result = nxt, nb, nh, ns, nc, nr
    validate(result)
    return result


def pick(data, kind, names, child=None, mode='gap', p=Q(1, 2)):
    return next(e for e in menu(data, p, mode) if e[0][:2] == (kind, names) and e[1] == child)


def key(data, rename=None):
    st, budgets, holders, sites, cells, readers = data
    rename = rename or dict(enumerate(range(len(st[0]))))
    return (cp.shape(st, rename), tuple(sorted(budgets.items())), holders, tuple(sorted(sites.items())),
            tuple((s, rename[o], ids) for s, (o, ids) in sorted(cells.items())),
            tuple((s, tuple(sorted(rename[r] for r in rs))) for s, rs in sorted(readers.items())))


def audit(data, p, mode, counts):
    rr = menu(data, p, mode)
    expected = 1-p if mode == 'gap' and colocated(data) and not ready(data) else Q(1)
    assert sum(rr.values()) == expected
    counts['rows'] += 1
    counts['deficient_rows'] += expected != 1
    successors = {}
    for event in rr:
        after = step(data, event, p)
        successors[event] = after, menu(after, p, mode)
        counts['edges'] += 1
    for a, b in combinations(rr, 2):
        if not independent(data, a, b):
            continue
        da, ra = successors[a]
        db, rb = successors[b]
        if b not in ra or a not in rb:
            counts['support_failures'] += 1
            continue
        n = len(data[0][0])
        rename = dict(enumerate(range(n+2)))
        rename[n], rename[n+1] = n+1, n
        assert rr[a]*ra[b] == rr[b]*rb[a]
        assert key(step(da, b, p)) == key(step(db, a, p), rename)
        counts['positive_squares'] += 1


def main():
    checks = {}
    def check(name, condition):
        checks[name] = bool(condition)
        assert condition, name
    prev = json.loads((HERE/'support_versioned_site_registry_gate.json').read_text(encoding='utf-8'))
    check('previous_registry_certificate_and_sources_preserved', prev['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in prev['source_sha256'].items()))
    counts = {mode: Counter() for mode in ('gap', 'fill')}
    for p in (Q(1, 3), Q(1, 2), Q(3, 4)):
        for mode in counts:
            frontier = [initial()]
            for depth in range(4):
                fresh = {}
                for data in frontier:
                    audit(data, p, mode, counts[mode])
                    if depth < 3:
                        for event in menu(data, p, mode):
                            after = step(data, event, p)
                            fresh[key(after)] = after
                frontier = list(fresh.values())
    check('gap_candidate_read_write_subinstrument_squares_pass', counts['gap']['positive_squares'] > 0 and counts['gap']['support_failures'] == 0)
    check('gap_candidate_has_deficient_temporary_meetings', counts['gap']['deficient_rows'] > 0)
    check('filled_candidate_is_normalized_but_has_support_failures', counts['fill']['deficient_rows'] == 0 and counts['fill']['support_failures'] > 0)
    data, p = initial(), Q(1, 2)
    wait = pick(data, 'T', ('A',))
    cross = pick(data, 'S', ('C',), 1)
    read = step(data, wait, p)
    check('read_preserves_occupancy_version_and_tracks_frontier', read[4] == data[4] and read[5][0] == (5,))
    check('read_write_conflict_and_stale_writer_frontier_are_explicit', not independent(data, wait, cross) and cross not in menu(read, p))
    cross_after_read = pick(read, 'S', ('C',), 1)
    after_read_write = step(read, cross_after_read, p)
    check('writer_causally_depends_on_completed_reader', after_read_write[0][0][-1] & (1 << 5) != 0 and after_read_write[5] == {0: (), 1: ()})
    arrived = step(data, cross, p)
    check('arrival_gap_still_exists', colocated(arrived) and not ready(arrived) and sum(menu(arrived, p).values()) == Q(1, 2))
    stay = pick(arrived, 'S', ('A',), 0)
    recovered = step(arrived, stay, p)
    check('local_stay_restores_legal_contact_without_registry_update', ready(recovered) and recovered[4:] == arrived[4:] and
          footprint(arrived, stay)[1:] == (set(), set()))
    contact = pick(recovered, 'Ki', tuple(sorted(recovered[2])))
    done = step(recovered, contact, p)
    check('contact_consumes_both_permissions_and_clears_occupancy', done[2] == EMPTY and all(ids == () for _, ids in done[4].values()) and sum(menu(done, p).values()) == 1)
    # A wait on the later holder reads occupancy, but its extra readiness
    # guard is invalidated by the earlier holder's registry-free staying S.
    upper = arrived[2][1]
    upper_wait = pick(arrived, 'T', (upper,), mode='fill')
    lower_stay = pick(arrived, 'S', ('A',), 0, mode='fill')
    waited = step(arrived, upper_wait, p)
    advanced = step(arrived, lower_stay, p)
    forward = menu(arrived, p, 'fill')[upper_wait]*menu(waited, p, 'fill')[lower_stay]
    reverse = Q(0) if upper_wait not in menu(advanced, p, 'fill') else Q(-1)
    check('readiness_fill_positive_zero_witness', independent(arrived, upper_wait, lower_stay) and forward == Q(1, 64) and reverse == 0)
    # Two read-only holder waits can share a site version without serializing
    # each other: the next writer must incorporate BOTH reader completions.
    lower_wait = pick(arrived, 'T', ('A',), mode='fill')
    check('read_read_access_is_not_exclusive_renewal', independent(arrived, upper_wait, lower_wait))
    both_read = step(step(arrived, upper_wait, p), lower_wait, p)
    check('reader_frontier_retains_both_completions', both_read[4] == arrived[4] and both_read[5][0] == (6, 7))
    cp.local_audit()
    check('native_charge_and_record_maps_remain_unchanged', all(cp.checks.values()))
    # This is a positive weighted path in the deficient construction, not an
    # unconditional history probability from a complete stochastic law.
    path_weight = menu(data, p)[cross]*menu(arrived, p)[stay]*menu(recovered, p)[contact]
    check('positive_contact_path_does_not_assert_almost_sure_completion', path_weight == Q(1, 768))
    out = dict(status='Stable occupancy permits native contact and consistent read/write subkernels, but readiness interval lacks a covariant normalization',
               all_checks_pass=all(checks.values()), checks=checks,
               counts={mode: dict(v) for mode, v in counts.items()},
               witness=dict(p='1/2', first_arrival_row_effect='(1/2)*I', after_local_stay_row_effect='I',
                            after_contact_permissions=list(done[2]), readiness_wait_orders=[str(forward), str(reverse)],
                            positive_subinstrument_path_weight=str(path_weight),
                            read_only_version_unchanged=True, reader_frontier=list(both_read[5][0])),
               scope=['Stable permission-identity occupancy; supplied two-site routing and boundary certificates.',
                      'Staying S has no occupancy access; separated wait reads; crossing/contact writes. Writers incorporate reader-frontier causal dependencies.',
                      'Both quantum record payloads and classical read/write edges are explicit; no registry edges are deleted from the causal order.',
                      'Gap construction is a subinstrument at comparable colocated cuts, not a completed stochastic law.',
                      'Normalized fill control uses a causal-readiness guard not represented by the stated read set and fails independent support comparison.',
                      'A legal contact path is demonstrated, not almost-sure rendezvous or a finite-mean bound.',
                      'No readiness-completion instrument, modified native eligibility, semaphore renewal, geometry or baseline adoption.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_stable_occupancy_readiness_gate.py', 'support_versioned_site_registry_gate.py',
                   'support_versioned_site_registry_gate.json', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_stable_occupancy_readiness_gate.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
