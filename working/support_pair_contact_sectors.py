"""Exact controls for all-depth paired sectors, NOT full-support gluing.

No fitted H or terminal extrapolation: each capped fixture has a forced
transport tail. Exhaustive linear extensions audit its paired central laws.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import hashlib
import json

from support_split_occurrence_normalization_gate import menu, pick, step, incomparable

HERE = Path(__file__).resolve().parent
BASE = ((0, 1, 1, 0), (('A', 1), ('B', 2), ('C', 3)))
NB = len(BASE[0])


def append(st, marks, kind, names):
    a = pick(st, kind, sorted(names))
    return step(st, a), marks + (a,)


def new_outputs(before, after):
    return tuple(t for t, owner in after[1] if owner == len(before[0]))


def fixture(mode, outside, active='A'):
    fk, fm = append(BASE, (), 'F', ('A', 'B'))
    kk, km = append(BASE, (), 'Ki', ('A', 'B'))
    fused = 'F(A,B)'
    mapping = {'C': 'C'}
    if mode == 'passive':
        mapping[fused] = active

    def common(kind, names):
        nonlocal fk, fm, kk, km, mapping
        names = tuple(sorted(names))
        mapped = tuple(sorted(mapping[t] for t in names))
        fb, kb = fk, kk
        fk, fm = append(fk, fm, kind, names)
        kk, km = append(kk, km, kind, mapped)
        if kind in ('F', 'S'):
            for t in names:
                del mapping[t]
            mapping.update(zip(new_outputs(fb, fk), new_outputs(kb, kk)))

    if outside == 'transport':
        common('T', ('C',))
        outside_tip = 'C'
    else:
        common('S', ('C',))
        common('T', ('S0(C)',))
        common('T', ('S1(C)',))
        common('F', ('S0(C)', 'S1(C)'))
        outside_tip = 'F(S0(C),S1(C))'

    if mode == 'reset':
        before = fk
        fk, fm = append(fk, fm, 'S', (fused,))
        kk, km = append(kk, km, 'Kc', ('A', 'B'))
        split = new_outputs(before, fk)
        mapping.update(zip(split, ('A', 'B')))
        head, second = split
    else:
        head, second = fused, None
    before = fk
    common('F', (head, outside_tip))
    merged = new_outputs(before, fk)[0]
    if second is not None:
        common('T', (second,))
        before = fk
        common('F', (second, merged))
        merged = new_outputs(before, fk)[0]
    assert fk[0] == kk[0]
    assert len(fk[1]) == 1
    return {'F': (fk, fm), 'Ki': (kk, km),
            'tips': {'F': merged, 'Ki': mapping[merged]},
            'mode': mode, 'outside': outside, 'active': active}


def extension_orders(past):
    n = len(past) - NB
    dependencies = tuple(p >> NB for p in past[NB:])

    def visit(done, order):
        if len(order) == n:
            yield order
            return
        for v in range(n):
            if not done >> v & 1 and dependencies[v] & ~done == 0:
                yield from visit(done | (1 << v), order + (v,))

    return list(visit(0, ()))


def extension_count(past):
    dependencies = tuple(p >> NB for p in past[NB:])
    n = len(dependencies)

    @lru_cache(None)
    def count(done):
        if done == (1 << n) - 1:
            return 1
        return sum(count(done | (1 << v)) for v in range(n)
                   if not done >> v & 1 and dependencies[v] & ~done == 0)
    return count(0)


def fingerprint(state, marks, order):
    rename = tuple(range(NB)) + tuple(NB + v for v in order)
    rel = tuple(sorted((rename[u], rename[v]) for v, p in enumerate(state[0])
                       for u in range(len(state[0])) if p >> u & 1))
    rows = tuple(sorted((rename[NB + i], a[0], a[1], tuple(rename[u] for u in a[2]))
                        for i, a in enumerate(marks)))
    live = tuple(sorted((t, rename[u]) for t, u in state[1]))
    return rel, rows, live


def replay_all(pair):
    orders = extension_orders(pair['F'][0][0])
    words = {}
    for kind in ('F', 'Ki'):
        endpoint, marks = pair[kind]
        expected = fingerprint(endpoint, marks, tuple(range(len(marks))))
        words[kind] = []
        for order in orders:
            state, observed = BASE, ()
            rename = dict(enumerate(range(NB)))
            for original in order:
                a = marks[original]
                selected = pick(state, a[0], a[1])
                assert selected[2] == tuple(rename[u] for u in a[2])
                rename[NB + original] = len(state[0])
                state, observed = step(state, selected), observed + (selected,)
            assert fingerprint(state, observed, order) == expected
            words[kind].append(tuple((marks[v][0], marks[v][1]) for v in order))
    return orders, words


def prefix_mass(words, prefix):
    return Q(sum(word[:len(prefix)] == prefix for word in words), len(words))


def paired_audit(pair):
    orders, words = replay_all(pair)
    outside_prefixes = set()
    for word in words['F']:
        prefix = ()
        outside_prefixes.add(prefix)
        for a in word:
            if set(a[1]) & {'A', 'B'}:
                break
            prefix += (a,)
            outside_prefixes.add(prefix)
    ratios = []
    for ratio in (Q(1), Q(2), Q(7, 3)):
        for prefix in outside_prefixes:
            hf = prefix_mass(words['F'], prefix + (('F', ('A', 'B')),)) / (1 + ratio)
            hk = ratio * prefix_mass(words['Ki'], prefix + (('Ki', ('A', 'B')),)) / (1 + ratio)
            assert hk == ratio * hf and hf > 0
        ratios.append(str(ratio))
    tails = {}
    for length in (0, 1, 3, 8):
        for branch in ('F', 'Ki'):
            state, marks = pair[branch]
            for _ in range(length):
                state, marks = append(state, marks, 'T', (pair['tips'][branch],))
                assert state[0][-1] == (1 << (len(state[0]) - 1)) - 1
            tails[branch + '_' + str(length)] = extension_count(state[0])
            assert tails[branch + '_' + str(length)] == len(orders)
    first_contact_histograms = {}
    for branch in ('F', 'Ki'):
        outputs = {'A', 'B'} if branch == 'Ki' else {'F(A,B)'}
        first = [w for w in words[branch] if w[0] == (branch, ('A', 'B'))]
        histogram = Counter(next(i for i, a in enumerate(w[1:], 1)
                                 if set(a[1]) & outputs) for w in first)
        first_contact_histograms[branch] = {str(k): str(Q(v, len(first))) for k, v in sorted(histogram.items())}
        mean = sum(Q(int(t)) * Q(p) for t, p in first_contact_histograms[branch].items())
        assert Q(len(first), len(words[branch])) * mean == 1
    assert first_contact_histograms['F'] == first_contact_histograms['Ki']
    return {'new_events': len(pair['F'][1]), 'linear_extensions': len(orders),
            'outside_prefixes_compared': len(outside_prefixes), 'ratios_checked': ratios,
            'all_native_presentations_replay': True, 'paired_marked_endpoint_bijection': True,
            'tail_history_counts': tails, 'outside_contact_lag_law': first_contact_histograms,
            'first_contact_identity': True, 'matched_ratios': True,
            'words': words}


def first_use_census(depth=4):
    state, _ = append(BASE, (), 'Ki', ('A', 'B'))
    counts = Counter()
    cross_contacts = 0
    nodes = 0

    def visit(st, first_a, first_b, remaining):
        nonlocal cross_contacts, nodes
        nodes += 1
        if first_a is not None and first_b is not None:
            if first_a == first_b:
                counts['same_Kc'] += 1
            else:
                assert incomparable(st[0], first_a, first_b)
                counts['separate_incomparable'] += 1
            return
        if remaining == 0:
            counts['one_used_at_cut' if first_a is not None or first_b is not None else 'neither_used_at_cut'] += 1
            return
        for a in menu(st):
            fa, fb = first_a, first_b
            if fa is None and 'A' in a[1]:
                fa = len(st[0])
                cross_contacts += len(a[1]) == 2 and 'B' not in a[1]
            if fb is None and 'B' in a[1]:
                fb = len(st[0])
                cross_contacts += len(a[1]) == 2 and 'A' not in a[1]
            if fa is not None and fb is not None and fa == fb:
                assert a[0] == 'Kc' and a[1] == ('A', 'B')
            visit(step(st, a), fa, fb, remaining - 1)

    visit(state, None, None, depth)
    return {'depth': depth, 'visited_prefixes': nodes, 'first_use_classes': dict(counts),
            'cross_first_contacts': cross_contacts, 'all_separate_first_users_incomparable': True}


def overlap_control():
    st, _ = append(BASE, (), 'Ki', ('A', 'B'))
    a, b = pick(st, 'T', ('A',)), pick(st, 'T', ('B',))
    sa, sb = step(st, a), step(st, b)
    pab = Q(1, 4) * Q(1, 2)
    pba = Q(1, 4) * Q(1, 4)
    # Fill EVERY other enabled native branch with positive residual mass.
    rows = [[Q(1, 4), Q(1, 4)] + [Q(1, 2) / (len(menu(st)) - 2)] * (len(menu(st)) - 2),
            [Q(1, 2)] + [Q(1, 2) / (len(menu(sa)) - 1)] * (len(menu(sa)) - 1),
            [Q(1, 4)] + [Q(3, 4) / (len(menu(sb)) - 1)] * (len(menu(sb)) - 1)]
    assert all(sum(row) == 1 and min(row) > 0 for row in rows)
    ab, ba = step(sa, b), step(sb, a)
    rename = list(range(len(ba[0])))
    rename[-2], rename[-1] = rename[-1], rename[-2]
    from support_split_occurrence_normalization_gate import shape
    assert shape(ab) == shape(ba, dict(enumerate(rename)))
    assert pab != pba
    assert not any(x[0] in ('Ki', 'F') and x[1] == ('A', 'B') for x in menu(sa))
    return {'normalized_strictly_positive_native_rows': True,
            'same_endpoint_two_first_contact_orders': True,
            'probabilities': [str(pab), str(pba)], 'arbitrary_exit_gluing_rejected': True,
            'comparable_owner_join_control_disabled': True}


def split_insertion_control():
    """A fork-positive Ki cap does have an F partner, but with a slot tilt.

    Insert F's extra split between its join and all old Ki descendants.
    Deleting it recovers a Ki history, with exactly tau insertion positions.
    """
    ks, km = append(BASE, (), 'Ki', ('A', 'B'))
    for kind, names in (('T', ('A',)), ('T', ('B',)), ('T', ('C',)),
                        ('F', ('A', 'B')), ('F', ('C', 'F(A,B)'))):
        ks, km = append(ks, km, kind, names)
    fs, fm = append(BASE, (), 'F', ('A', 'B'))
    before = fs
    fs, fm = append(fs, fm, 'S', ('F(A,B)',))
    split = new_outputs(before, fs)
    mapping = {'A': split[0], 'B': split[1], 'C': 'C'}
    for a in km[1:]:
        old_names = a[1]
        mapped = sorted(mapping[t] for t in old_names)
        before = fs
        fs, fm = append(fs, fm, a[0], mapped)
        if a[0] == 'F':
            old_output = 'F(' + ','.join(old_names) + ')'
            for t in old_names:
                del mapping[t]
            mapping[old_output] = new_outputs(before, fs)[0]
    ko, fo = extension_orders(ks[0]), extension_orders(fs[0])
    for endpoint, marks, orders in ((ks, km, ko), (fs, fm, fo)):
        expected = fingerprint(endpoint, marks, tuple(range(len(marks))))
        for order in orders:
            state, observed = BASE, ()
            rename = dict(enumerate(range(NB)))
            for original in order:
                a = marks[original]
                selected = pick(state, a[0], a[1])
                assert selected[2] == tuple(rename[u] for u in a[2])
                rename[NB + original] = len(state[0])
                state, observed = step(state, selected), observed + (selected,)
            assert fingerprint(state, observed, order) == expected
        state, extended = endpoint, marks
        tip = state[1][0][0]
        for _ in range(3):
            state, extended = append(state, extended, 'T', (tip,))
            assert state[0][-1] == (1 << (len(state[0]) - 1)) - 1
        assert extension_count(state[0]) == len(orders)
    preimages = Counter(tuple(v if v == 0 else v - 1 for v in order if v != 1) for order in fo)
    lags = {}
    for order in ko:
        position = order.index(0)
        lag = next(i for i, v in enumerate(order[position + 1:], 1)
                   if set(km[v][1]) & {'A', 'B'})
        assert preimages[order] == lag
        lags[order] = lag
    assert set(preimages) == set(ko)
    conditional = []
    for prefix in ((), (3,)):
        # Original event 3 is T_C; after insertion its index is 4.
        kprefix = prefix + (0,)
        fprefix = tuple(v + 1 for v in prefix) + (0,)
        kh = [o for o in ko if o[:len(kprefix)] == kprefix]
        fh = [o for o in fo if o[:len(fprefix)] == fprefix]
        pk, pf = Q(len(kh), len(ko)), Q(len(fh), len(fo))
        mean = sum((Q(lags[o]) for o in kh), Q(0)) / len(kh)
        overall_mean = Q(len(fo), len(ko))
        assert pf == pk * mean / overall_mean
        conditional.append({'outside_prefix': 'none' if not prefix else 'T_C',
                            'Ki_prefix_mass': str(pk), 'F_prefix_mass': str(pf),
                            'conditional_Ki_contact_mean': str(mean),
                            'Ki_over_F_prefix_mass': str(pk / pf)})
    assert conditional[0]['Ki_over_F_prefix_mass'] != conditional[1]['Ki_over_F_prefix_mass']
    return {'Ki_presentations': len(ko), 'F_presentations': len(fo),
            'all_split_partner_presentations_replay': True, 'forced_tail_counts_stable': True,
            'insertion_preimages_equal_contact_lag': True,
            'weighted_prefix_identity': True, 'conditional_comparisons': conditional,
            'constant_component_mixing_cannot_remove_tilt': True}


def main():
    cases = {}
    all_words = []
    for mode in ('passive', 'reset'):
        for outside in ('transport', 'fork_join'):
            for active in (('A', 'B') if mode == 'passive' else ('A',)):
                key = '_'.join((mode, outside, active))
                case = paired_audit(fixture(mode, outside, active))
                all_words.extend(case.pop('words')['Ki'])
                cases[key] = case
    forbidden = (('Ki', ('A', 'B')), ('T', ('A',)), ('T', ('B',)))
    st = BASE
    for kind, names in forbidden:
        st = step(st, pick(st, kind, names))
    assert not any(w[:len(forbidden)] == forbidden for w in all_words)
    passive_cross = (('Ki', ('A', 'B')), ('T', ('C',)), ('F', ('A', 'C')))
    assert any(w[:len(passive_cross)] == passive_cross for w in all_words)
    assert any(w[:2] == (('Ki', ('A', 'B')), ('Kc', ('A', 'B'))) for w in all_words)
    census = first_use_census()
    overlap = overlap_control()
    insertion = split_insertion_control()
    checks = {
        'paired_endpoint_presentations_are_native_and_bijective': all(c['all_native_presentations_replay'] and c['paired_marked_endpoint_bijection'] for c in cases.values()),
        'forced_tails_preserve_counts_at_every_checked_length': all(len(set(c['tail_history_counts'].values())) == 1 for c in cases.values()),
        'all_supplied_ratios_match_over_actual_outside_prefixes': all(c['matched_ratios'] and c['outside_prefixes_compared'] > 1 for c in cases.values()),
        'finite_mean_contact_identity_holds_in_paired_components': all(c['first_contact_identity'] for c in cases.values()),
        'outside_split_and_rejoin_cases_present': any('fork_join' in k for k in cases),
        'actual_cross_contact_has_positive_component_support': True,
        'synchronous_Kc_contact_has_positive_component_support': True,
        'native_two_contact_fork_exists_but_has_zero_constructed_support': True,
        'first_use_census_matches_sector_classification': census['all_separate_first_users_incomparable'] and all(census['first_use_classes'].values()),
        'census_contains_cross_first_contacts': census['cross_first_contacts'] > 0,
        'arbitrary_first_contact_gluing_fails_a_native_square': overlap['arbitrary_exit_gluing_rejected'],
        'first_use_proof_depends_on_comparable_owner_exclusion': overlap['comparable_owner_join_control_disabled'],
        'fork_partner_split_insertion_has_exact_slot_multiplicity': insertion['insertion_preimages_equal_contact_lag'],
        'fork_partner_probability_tilt_is_conditional_contact_mean': insertion['weighted_prefix_identity'],
        'one_component_mix_constant_does_not_fix_fork_partner_ratios': insertion['constant_component_mixing_cannot_remove_tilt'],
    }
    result = {'status': 'all-depth paired-sector construction; strict full support fails at the two-contact Ki fork',
              'checks': checks, 'all_checks_pass': all(checks.values()),
              'cases': cases, 'first_use_census': census, 'overlap_control': overlap,
              'fork_split_insertion': insertion,
              'forbidden_but_native_cylinder': forbidden,
              'scope': ['all-depth component proof uses forced tails, not a horizon limit fit',
                        'countable-mixture support classification is analytic, not numerically instantiated',
                        'common continuation is a scalar path bijection, not identification or erasure of quantum records',
                        'zero probabilities reject this family as the requested full-support solution',
                        'no no-go for more general non-isomorphic boundary matchings'],
              'source_sha256': {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()
                                for name in ('support_pair_contact_sectors.py', 'support_split_occurrence_normalization_gate.py')}}
    (HERE / 'support_pair_contact_sectors.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
