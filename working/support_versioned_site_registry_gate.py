"""Exclusive current-holder site records: dependency repair, native-menu failure.

Reads renew records; every marked holder update writes its occupancy record.
All registry edges enter the same causal order as native carrier owners.
This declared design is a rejected diagnostic, not a general registry no-go.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json
import support_two_site_rendezvous_gate as previous

cp, HERE = previous.cp, Path(__file__).resolve().parent


def payload(st, holders, sites, site):
    live = dict(st[1])
    return tuple((label, name, live[name]) for label, name in zip(('A', 'C'), holders) if name is not None and sites[name] == site)


def initial():
    st = ((0, 1, 1, 1, 1), (('A', 1), ('B', 2), ('C', 3), ('D', 4)))
    budgets = {n: Q(1, 4) for n in 'ABCD'}
    holders, sites = ('A', 'C'), {'A': 0, 'B': 0, 'C': 1, 'D': 1}
    cells = {s: (owner, payload(st, holders, sites, s)) for s, owner in ((0, 1), (1, 3))}
    return st, budgets, holders, sites, cells


def colocated(data):
    return data[3][data[2][0]] == data[3][data[2][1]]


def validate(data):
    st, budgets, holders, sites, cells = data
    assert sum(budgets.values()) == 1 and all(m > 0 for m in budgets.values())
    assert set(budgets) == set(dict(st[1])) == set(sites)
    assert len(set(holders)) == 2 and all(n in budgets for n in holders)
    for site, (owner, content) in cells.items():
        assert content == payload(st, holders, sites, site)
        for _, _, physical_owner in content:
            assert physical_owner == owner or st[0][owner] & (1 << physical_owner)
    if colocated(data):
        a, b = (dict(st[1])[n] for n in holders)
        latest = cells[sites[holders[0]]][0]
        assert latest in (a, b) and a != b
        assert st[0][a] & (1 << b) or st[0][b] & (1 << a)


def menu(data, p):
    st, budgets, holders, sites, cells = data
    validate(data)
    out = {}
    for name, mass in budgets.items():
        action = cp.pick(st, 'S', (name,))
        if name in holders:
            for child in (0, 1):
                destination = sites[name] if child == 0 else 1-sites[name]
                footprint = tuple(sorted({sites[name], destination}))
                versioned = tuple((s, cells[s][0]) for s in footprint)
                out[(action, child, versioned)] = (1-p)*mass/2
        else:
            out[(action, None, ())] = (1-p)*mass
    if not colocated(data) and p:
        for name in holders:
            action = cp.pick(st, 'T', (name,))
            site = sites[name]
            out[(action, None, ((site, cells[site][0]),))] = p/2
    # A diagnostic gate, not renormalization: the expected reserve has no
    # legal Ki/F action after colocation creates comparable charged owners.
    if colocated(data):
        pair = tuple(sorted(holders))
        eligible = [a for a in cp.menu(st) if a[0] in ('Ki', 'F', 'Kc') and a[1] == pair]
        assert eligible == []
    return out


def support(data, event):
    action, child, versions = event
    resources = {('carrier', n) for n in action[1]} | {('site', site) for site, _ in versions}
    resources |= {('permission', label) for label, holder in zip(('A', 'C'), data[2]) if holder in action[1]}
    return frozenset(resources)


def step(data, event):
    st, budgets, holders, sites, cells = data
    action, child, versions = event
    for site, owner in versions:
        assert cells[site][0] == owner
    native_next = cp.step(st, action)
    new = len(st[0])
    precursor = native_next[0][-1]
    for _, owner in versions:
        precursor |= st[0][owner] | (1 << owner)
    nxt = st[0]+(precursor,), native_next[1]
    name = action[1][0]
    nb, nh, ns = dict(budgets), list(holders), dict(sites)
    if action[0] == 'S':
        mass, site = nb.pop(name), ns.pop(name)
        children = ('S0('+name+')', 'S1('+name+')')
        nb.update({n: mass/2 for n in children})
        ns.update({children[0]: site, children[1]: 1-site})
        if name in nh:
            assert child in (0, 1)
            nh[nh.index(name)] = children[child]
        else:
            assert child is None
    else:
        assert action[0] == 'T' and name in nh
    nh = tuple(nh)
    nc = dict(cells)
    for site, _ in versions:
        nc[site] = new, payload(nxt, nh, ns, site)
    result = nxt, nb, nh, ns, nc
    validate(result)
    return result


def pick(data, kind, names, child=None, p=Q(1, 2)):
    return next(e for e in menu(data, p) if e[0][:2] == (kind, names) and e[1] == child)


def key(data, rename=None):
    st, budgets, holders, sites, cells = data
    rename = rename or dict(enumerate(range(len(st[0]))))
    cell_key = tuple((s, rename[o], tuple((label, n, rename[u]) for label, n, u in content))
                     for s, (o, content) in sorted(cells.items()))
    return cp.shape(st, rename), tuple(sorted(budgets.items())), holders, tuple(sorted(sites.items())), cell_key


def audit(data, p, counts):
    rr = menu(data, p)
    mass = sum(rr.values())
    assert mass == (1-p if colocated(data) else Q(1))
    counts['deficient_colocated_rows' if colocated(data) else 'normalized_separated_rows'] += 1
    for event, w in rr.items():
        nxt = step(data, event)
        assert w > 0
        counts['valid_registry_edges'] += 1
    for a, b in combinations(rr, 2):
        if support(data, a) & support(data, b):
            if not set(a[0][1]) & set(b[0][1]):
                counts['new_registry_conflicts'] += 1
            continue
        da, db = step(data, a), step(data, b)
        ra, rb = menu(da, p), menu(db, p)
        assert b in ra and a in rb
        assert rr[a]*ra[b] == rr[b]*rb[a]
        n = len(data[0][0])
        rename = dict(enumerate(range(n+2)))
        rename[n], rename[n+1] = n+1, n
        assert key(step(da, b)) == key(step(db, a), rename)
        counts['independent_subinstrument_squares'] += 1
    counts['fixtures'] += 1


def main():
    checks = {}
    def check(name, condition):
        checks[name] = bool(condition)
        assert condition, name
    prev = json.loads((HERE/'support_two_site_rendezvous_gate.json').read_text(encoding='utf-8'))
    check('previous_rendezvous_certificate_and_sources_preserved', prev['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in prev['source_sha256'].items()))
    counts = Counter()
    for p in (Q(1, 3), Q(1, 2), Q(3, 4)):
        frontier = [initial()]
        for depth in range(3):
            nxt = {}
            for data in frontier:
                audit(data, p, counts)
                if depth < 2:
                    for event in menu(data, p):
                        after = step(data, event)
                        nxt[key(after)] = after
            frontier = list(nxt.values())
    check('remaining_independent_registry_kernels_agree', counts['independent_subinstrument_squares'] > 0)
    check('registry_conflicts_are_explicit_not_hidden', counts['new_registry_conflicts'] > 0)
    check('colocated_rows_are_incomplete_not_silently_renormalized', counts['deficient_colocated_rows'] > 0)
    data, p = initial(), Q(1, 2)
    wait = pick(data, 'T', ('A',))
    crossing = pick(data, 'S', ('C',), 1)
    check('former_wait_arrival_defect_has_shared_site_input', not set(wait[0][1]) & set(crossing[0][1]) and
          support(data, wait) & support(data, crossing) == {('site', 0)})
    waited = step(data, wait)
    new_crossing = pick(waited, 'S', ('C',), 1)
    arrived = step(waited, new_crossing)
    check('arrival_depends_on_new_wait_record', arrived[0][0][-1] & (1 << len(data[0][0])) != 0)
    check('old_registry_version_is_stale_after_wait', crossing not in menu(waited, p))
    first_arrival = step(data, crossing)
    owners = tuple(dict(first_arrival[0][1])[n] for n in first_arrival[2])
    check('arrival_serializes_with_destination_holder', owners == (1, 5) and first_arrival[0][0][5] & (1 << 1) != 0)
    pair = tuple(sorted(first_arrival[2]))
    native_contacts = [a for a in cp.menu(first_arrival[0]) if a[0] in ('Ki', 'F', 'Kc') and a[1] == pair]
    check('neither_incomparable_contact_nor_coowned_contact_is_native', native_contacts == [])
    check('first_arrival_missing_effect_is_exactly_p', sum(menu(first_arrival, p).values()) == 1-p)
    remote = pick(data, 'S', ('B',))
    remote_first = step(data, remote)
    normalized_forward = menu(data, p)[crossing]*menu(first_arrival, p)[remote]/sum(menu(first_arrival, p).values())
    normalized_reverse = menu(data, p)[remote]*menu(remote_first, p)[crossing]/sum(menu(remote_first, p).values())
    check('renormalizing_deficit_revives_independent_event_defect',
          not support(data, remote) & support(data, crossing) and
          normalized_forward == Q(1, 64) and normalized_reverse == Q(1, 128))
    # Advancing the other holder while maintaining the same complete registry
    # swaps which holder is later; it does not restore incomparability.
    advanced = step(first_arrival, pick(first_arrival, 'S', ('A',), 0))
    a, c = (dict(advanced[0][1])[n] for n in advanced[2])
    check('same_site_holder_advance_preserves_strict_comparability', advanced[0][0][a] & (1 << c) != 0 and colocated(advanced))
    # Omitting registry edges is a different causal relation, not a harmless
    # forgetting of extra labels on the full causal order.
    charge_only = cp.step(data[0], crossing[0])
    control = [a for a in cp.menu(charge_only) if a[0] in ('Ki', 'F') and a[1] == pair]
    check('ignoring_registry_causality_changes_native_eligibility', len(control) == 2 and cp.shape(charge_only) != cp.shape(first_arrival[0]))
    # A narrowly scoped redesign probe: permission identity remains present
    # if a local staying split does not read or renew the registry. Its
    # physical owner can regain incomparability, but the old full-version
    # payload would then be stale. This is NOT a completed alternative law.
    local_only = cp.step(first_arrival[0], cp.pick(first_arrival[0], 'S', ('A',)))
    new_holders = ('S0(A)', 'S1(C)')
    new_sites = {n: s for n, s in first_arrival[3].items() if n != 'A'}
    new_sites.update({'S0(A)': 0, 'S1(A)': 1})
    old_payload = first_arrival[4][0][1]
    new_payload = payload(local_only, new_holders, new_sites, 0)
    redesigned_contacts = [a for a in cp.menu(local_only) if a[0] in ('Ki', 'F') and a[1] == tuple(sorted(new_holders))]
    check('identity_only_registry_redesign_probe_is_not_full_version_update',
          len(redesigned_contacts) == 2 and old_payload != new_payload and
          tuple(x[0] for x in old_payload) == tuple(x[0] for x in new_payload))
    cp.local_audit()
    check('unchanged_charge_map_audit_does_not_override_menu_failure', all(cp.checks.values()))
    out = dict(status='Exclusive versioned site registry resolves support accounting but forces colocated holders comparable and blocks native contact',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts),
               witness=dict(p='1/2', source_holder_owners=[1, 3], first_arrival_holder_owners=list(owners),
                            first_arrival_past_mask=first_arrival[0][0][-1],
                            first_arrival_row_effect='(1/2)*I', missing_contact_effect='(1/2)*I',
                            deficit_renormalization_orders=[str(normalized_forward), str(normalized_reverse)],
                            identity_only_probe_contact_kinds=[a[0] for a in redesigned_contacts],
                            full_order_contact_kinds=[], charge_only_control_kinds=[a[0] for a in control]),
               invariant='At any reachable colocated state, the occupied site version is owned by one current holder and is a strict causal successor of the other holder.',
               scope=['A conservative exclusive registry of current permission-holder versions, not every possible occupancy model.',
                      'Every marked S or T renews its current site record; crossing writes both records; all registry dependencies enter one causal order.',
                      'Initial site records are supplied extra neutral outputs at owners of the separate initial holders.',
                      'Remaining independent comparisons are subinstrument identities; colocated rows lack p*I and are not complete stochastic laws.',
                      'The invariant proves native Ki/F/Kc contact inaccessible in this declared reachable class, not all local rendezvous impossible.',
                      'Ignoring registry edges would change which causal relation native eligibility uses; not an accepted projection trick.',
                      'No repair of earlier preparation, registry redesign, comparable-owner contact extension, renewal or baseline adoption.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_versioned_site_registry_gate.py', 'support_two_site_rendezvous_gate.json',
                   'support_two_site_rendezvous_gate.py', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_versioned_site_registry_gate.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
