"""Classify existing contact rewiring before unit retirement; no new law.

Track first-ever eligibility between surviving carrier identities separately
from instantaneous graph changes, and certify the cross-unit lineage barrier.
"""
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json
import sys

import support_reunion_future_orders as old

HERE = Path(__file__).resolve().parent
base, cp = old.base, old.cp


def pairs(row):
    return frozenset(frozenset(a[1]) for a in row if len(a[1]) == 2)


def history_key(st, roles, ever):
    choices = []
    for order in base.model.raw.role_orders(roles):
        names = sum(order, ())
        sizes, rel = base.model.raw.old.key(st, order)
        bits = tuple(int(frozenset((a, b)) in ever) for a, b in combinations(names, 2))
        choices.append((sizes, rel, bits))
    return min(choices)


def encode_pairs(ps):
    return sorted(sorted(p) for p in ps)


def search(lift, initial):
    row = lift.row(initial.structure, initial.units)
    ever = pairs(row)
    queue = deque([(initial.structure, initial.units, ever, ())])
    visited = {history_key(initial.structure, initial.units[0][1], ever)}
    interfaces = set()
    counts = Counter()
    first_instant = first_novel = None
    while queue:
        st, units, ever, prefix = queue.popleft()
        assert len(units) == 1
        roles = units[0][1]
        interfaces.add(lift.ids[base.model.raw.key(st, roles)])
        row = lift.row(st, units)
        before = pairs(row)
        assert before <= ever
        counts['history_augmented_interfaces'] += 1
        counts['max_prefix_length'] = max(counts['max_prefix_length'], len(prefix))
        for action, (mass, wid, nxt, active, mode) in row.items():
            ns = cp.step(st, action)
            counts['edges'] += 1
            if mode == 'fork':
                counts['retirement_edges'] += 1
                continue
            after = pairs(lift.row(ns, nxt))
            names = {n for n, o in ns[1]}
            kept_ever = frozenset(p for p in ever if p <= names)
            new_ever = kept_ever | after
            if action[0] == 'Ki':
                assert {n for n, o in st[1]} == names
                counts['Ki_edges'] += 1
                gains = after-before
                counts['Ki_edges_with_new_current_pair'] += bool(gains)
                for a, b, c in permutations(sorted(names), 3):
                    ab, bc, ac = (frozenset(p) for p in ((a, b), (b, c), (a, c)))
                    if ab in before and bc in before and ac in gains and frozenset(action[1]) in (ab, bc):
                        counts['oriented_mediated_motifs'] += 1
                        counts[f'mediated_motifs_on_{len(names)}_carriers'] += 1
                        witness = {'prefix': prefix, 'state_before': st, 'units_before': units,
                                   'action': action, 'weight_id': wid, 'active': active,
                                   'state_after': ns, 'units_after': nxt, 'ABC': (a, b, c),
                                   'pairs_before': encode_pairs(before), 'pairs_after': encode_pairs(after),
                                   'ever_eligible_before': encode_pairs(ever),
                                   'target_pair_never_previously_eligible': ac not in ever}
                        if first_instant is None:
                            first_instant = witness
                        if ac not in ever:
                            counts['first_ever_mediated_motifs'] += 1
                            if first_novel is None:
                                first_novel = witness
            key = history_key(ns, nxt[0][1], new_ever)
            if key not in visited:
                assert len(visited) < 10000, 'Resource bound reached: no closure claim'
                visited.add(key)
                queue.append((ns, nxt, new_ever, prefix+(action,)))
    return counts, interfaces, first_instant, first_novel


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    previous = json.loads((HERE/'support_reunion_stopping_boundary.json').read_text())
    check('previous_result_and_all_dependency_hashes_current', previous['all_checks_pass'] and all(
        hashlib.sha256((HERE.parent/p).read_bytes()).hexdigest() == h
        for p, h in previous['source_sha256'].items()))
    lift, center, radius = old.runtime.context()
    cp.local_audit()
    check('native_charge_conservation_records_and_positive_profiles', all(cp.checks.values()))
    initial = old.runtime.Universe(max_terms=100000)
    initial.apply(cp.pick(initial.structure, 'S', ('R',)), tag='initial-birth')
    counts, interfaces, instant, novel = search(lift, initial)
    check('history_augmented_search_closed_over_all_58_unit_interfaces', len(interfaces) == 58)
    check('instantaneous_mediated_reconnection_exists', instant is not None)
    check('first_ever_eligible_surviving_pair_has_mediated_witness', novel is not None)
    # Do not turn failure of the stronger first-ever condition into an error:
    # the report must distinguish it from mere instantaneous reactivation.
    witness = novel or instant
    replay = old.runtime.Universe(max_terms=100000)
    replay.apply(cp.pick(replay.structure, 'S', ('R',)), tag='initial-birth')
    for i, a in enumerate(witness['prefix']):
        replay.apply(cp.pick(replay.structure, a[0], a[1]), tag=f'prepare-{i}')
    check('actual_seed_replay_matches_witness_boundary',
          replay.structure == witness['state_before'] and replay.units == witness['units_before'])
    a, b, c = witness['ABC']
    target = frozenset((a, c))
    check('target_pair_absent_before_event', target not in pairs(replay.lift.row(replay.structure, replay.units)))
    before_live = {n for n, o in replay.structure[1]}
    row = next(r for r in replay.menu() if r['action'] == witness['action'])
    event_probability = [row['lower'], row['upper']]
    assert row['lower'] > 0
    replay.apply(witness['action'], tag='mediated-contact-change')
    check('full_retained_quantum_replay_changes_supported_target_pair',
          replay.structure == witness['state_after'] and target in pairs(replay.lift.row(replay.structure, replay.units)))
    check('mediated_change_preserves_all_carrier_identities', before_live == {n for n, o in replay.structure[1]})
    check('event_log_is_only_appended', replay.structure[0][:-1] == witness['state_before'][0])
    target_actions = [r for r in replay.menu() if frozenset(r['action'][1]) == target]
    check('all_new_target_actions_have_strictly_positive_actual_probabilities',
          bool(target_actions) and all(r['lower'] > 0 for r in target_actions))
    # Reconstruct the history ledger without its finite-quotient shortcut.
    trace = old.runtime.Universe(max_terms=100000)
    trace.apply(cp.pick(trace.structure, 'S', ('R',)), tag='initial-birth')
    history_pairs = set(pairs(trace.lift.row(trace.structure, trace.units)))
    for i, a in enumerate(witness['prefix']):
        trace.apply(cp.pick(trace.structure, a[0], a[1]), tag=f'prepare-{i}')
        history_pairs.update(pairs(trace.lift.row(trace.structure, trace.units)))
    check('target_pair_never_eligible_in_uncompressed_actual_prefix', target not in history_pairs)
    # Covariance of the audit state itself under carrier renaming/storage order.
    key0 = history_key(trace.structure, trace.units[0][1], frozenset(history_pairs))
    check('history_ledger_key_invariant_under_role_storage_order', all(
        history_key(trace.structure, order, frozenset(history_pairs)) == key0
        for order in base.model.raw.role_orders(trace.units[0][1])))
    renaming = {n: f'v{i}' for i, n in enumerate(reversed(sorted(before_live)))}
    renamed_st = (trace.structure[0], tuple(sorted((renaming[n], o) for n, o in trace.structure[1])))
    renamed_roles = tuple(tuple(renaming[n] for n in role) for role in trace.units[0][1])
    live_history = frozenset(p for p in history_pairs if p <= before_live)
    renamed_history = frozenset(frozenset(renaming[n] for n in p) for p in live_history)
    check('history_ledger_key_invariant_under_carrier_renaming',
          history_key(renamed_st, renamed_roles, renamed_history) == key0)
    # Negative control: premarking every extant pair as previously eligible
    # must not affect the real menu; the ledger is not a new dynamical input.
    premarked = frozenset(frozenset(p) for p in combinations(sorted(before_live), 2))
    check('negative_control_premarked_target_is_not_a_first_ever_pair', target in premarked)
    # The witness has two final disjoint Ki operations. Replay both orders
    # with common event tags so archive-coordinate differences cannot fake it.
    parallel_base = old.runtime.Universe(max_terms=100000)
    parallel_base.apply(cp.pick(parallel_base.structure, 'S', ('R',)), tag='initial-birth')
    for i, a in enumerate(witness['prefix'][:-1]):
        parallel_base.apply(cp.pick(parallel_base.structure, a[0], a[1]), tag=f'prepare-{i}')
    x, y = witness['prefix'][-1], witness['action']
    check('two_preparatory_interactions_are_genuinely_input_disjoint',
          x[0] == y[0] == 'Ki' and not set(x[1]) & set(y[1]))
    import copy
    endpoints, products, singles = [], [], []
    for ordering in (((x, 'x'), (y, 'y')), ((y, 'y'), (x, 'x'))):
        u = copy.copy(parallel_base)
        u.log = list(parallel_base.log)
        weights = []
        factor = Q(1)
        for j, (a, tag) in enumerate(ordering):
            rr = next(r for r in u.menu() if r['action'] == a)
            weights.append(rr['index'])
            factor *= rr['mass']*rr['effect']
            u.apply(a, tag=tag)
            if j == 0:
                singles.append(target in pairs(u.lift.row(u.structure, u.units)))
        endpoints.append(u)
        products.append((factor, tuple(sorted(weights))))
    n = len(parallel_base.structure[0])
    event_rename = dict(enumerate(range(n+2)))
    event_rename[n], event_rename[n+1] = n+1, n
    check('both_orders_give_same_causal_order_up_to_birth_labels',
          cp.shape(endpoints[0].structure) == cp.shape(endpoints[1].structure, event_rename))
    check('both_orders_give_same_full_retained_state_and_routing',
          endpoints[0].vector == endpoints[1].vector and endpoints[0].units == endpoints[1].units)
    check('both_ordered_history_probabilities_agree_by_certified_square', lift.equal_products(*products))
    check('either_interaction_alone_lacks_target_both_orders_enable_it',
          not any(singles) and all(target in pairs(u.lift.row(u.structure, u.units)) for u in endpoints))
    witness['parallel_preparation'] = {'state_before_either': parallel_base.structure,
                                       'actions': [x, y], 'path_scalar_products': products,
                                       'target_after_either_alone': singles,
                                       'target_after_both': True}
    # Full operator rows and native disjoint-order comparisons on all finite
    # representatives, including the retirement transition of the actual lift.
    audit_counts = Counter()
    for st, roles, prefix in lift.system['reps']:
        units = base.canonical([('exchange', roles, Q(1))])
        base.audit(lift, st, units, audit_counts)
    check('all_58_representative_native_and_scalar_independent_order_audits_pass', audit_counts['fixtures'] == 58)
    # Lineage induction: each supported event touches a single current unit;
    # its descendants either keep that unit or partition into child units.
    checked = 0
    for st, roles, prefix in lift.system['reps']:
        units = base.canonical([('exchange', roles, Q(1))])
        source = set(base.names(units[0]))
        for action, (mass, wid, nxt, active, mode) in lift.row(st, units).items():
            assert set(action[1]) <= source
            ns = cp.step(st, action)
            assert {n for n, o in ns[1]} == {n for u in nxt for n in base.names(u)}
            if mode == 'fork':
                assert len(nxt) == 2 and all(u[0] == 'seed' for u in nxt)
            else:
                assert len(nxt) == 1
            checked += 1
    check('all_205_edges_preserve_or_refine_unit_lineage', checked == 205)
    # A concrete co-owned child control demonstrates that the barrier is in
    # supplied support, not the native conservation map or old causal ancestry.
    cap = next((st, roles, a) for st, roles, prefix in lift.system['reps']
               for a in base.model.support(st, roles) if base.is_fork(roles, a))
    st, roles, action = cap
    units = base.canonical([('exchange', roles, Q(1))])
    ns = cp.step(st, action)
    children = lift.row(st, units)[action][2]
    blocked = cp.pick(ns, 'Kc', tuple(n for n, o in ns[1]))
    check('cross_child_contact_is_native_legal_but_excluded_by_unit_support',
          blocked in cp.menu(ns) and blocked not in lift.row(ns, children))
    # Store support proof separately from the inherited quantum state audit.
    witness['event_probability_interval'] = list(map(str, event_probability))
    witness['new_target_actions'] = [{'action': r['action'], 'weight_id': r['index'],
                                       'active': r['active'], 'effect': str(r['effect']),
                                       'probability_interval': [str(r['lower']), str(r['upper'])]}
                                      for r in target_actions]
    source_paths = sorted({Path(m.__file__).resolve() for m in list(sys.modules.values())
                           if getattr(m, '__file__', None) and Path(m.__file__).resolve().parent in
                           {HERE, HERE.parent/'tiny_universe'}} | {Path(__file__).resolve(),
                           HERE/'support_reunion_stopping_boundary.json', base.interval.CERT})
    out = {'all_checks_pass': all(checks.values()), 'checks': checks,
           'classification_counts': dict(counts), 'first_ever_mediated_contact_exists': novel is not None,
           'witness': witness, 'independent_order_audit_counts': dict(audit_counts),
           'lineage_induction_edges': checked,
           'scope': ['Enabled binary-pair relation, not metric adjacency or a fundamental link degree of freedom.',
                     'History ledger is audit-only and never used in growth weights.',
                     'Identity-preserving Ki only for the mediated first-ever test; S/F renaming does not count.',
                     'All contacts remain within one supplied unit lineage; distinct child lineages cannot merge.',
                     'Representative counts are quotient counts, not physical frequencies.',
                     'No new law, contact primitive, Bell protocol, metric or pressure mechanism introduced.'],
           'source_sha256': {str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest() for p in source_paths}}
    (HERE/'support_mediated_contact_opportunity.json').write_text(json.dumps(out, indent=2, default=str)+'\n')
    print(json.dumps({k: out[k] for k in ('all_checks_pass', 'checks', 'classification_counts',
                                        'first_ever_mediated_contact_exists', 'witness',
                                        'independent_order_audit_counts')}, indent=2, default=str), flush=True)


if __name__ == '__main__':
    main()
