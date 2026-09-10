"""All-depth transport-stream fork match: exact controls, not full support.

The analytic law has a finite internal poset and arbitrarily many native T
births on the C lineage, including after an early cross contact. No new mark
or clock register is added to the physical endpoint.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
import hashlib
import json

from support_split_occurrence_normalization_gate import menu, pick, step, shape
from support_pair_contact_sectors import BASE, fingerprint, extension_count

HERE = Path(__file__).resolve().parent
NB = len(BASE[0])


def program(style, branch):
    if branch == 'Ki':
        a, b = 'A', 'B'
        specs = [('Ki', ('A', 'B'))]
        deps = [0]
        root = 0
    else:
        a, b = 'S0(F(A,B))', 'S1(F(A,B))'
        specs = [('F', ('A', 'B')), ('S', ('F(A,B)',))]
        deps = [0, 1]
        root = 1
    u = len(specs)
    if style == 'early_cross':
        cross_tokens = tuple(sorted((a, 'C')))
        merged = 'F(' + ','.join(cross_tokens) + ')'
        specs += [('F', cross_tokens), ('T', (b,))]
        deps += [1 << root, 1 << root]
        final_tokens = tuple(sorted((merged, b)))
        specs += [('F', final_tokens)]
        deps += [(1 << u) | (1 << (u + 1))]
        cross_index = u
        stream_after_cross = merged
    else:
        specs += [('T', (a,)), ('T', (b,))]
        deps += [1 << root, 1 << root]
        merged_tokens = tuple(sorted((a, b)))
        merged = 'F(' + ','.join(merged_tokens) + ')'
        specs += [('F', merged_tokens)]
        deps += [(1 << u) | (1 << (u + 1))]
        final_tokens = tuple(sorted((merged, 'C')))
        specs += [('F', final_tokens)]
        deps += [1 << (u + 2)]
        cross_index = len(specs) - 1
        stream_after_cross = None
    tip = 'F(' + ','.join(final_tokens) + ')'
    return {'specs': tuple(specs), 'deps': tuple(deps), 'cross_index': cross_index,
            'stream_after_cross': stream_after_cross, 'tip': tip,
            'style': style, 'branch': branch}


@lru_cache(None)
def remaining_orders(deps, done):
    if done == (1 << len(deps)) - 1:
        return 1
    return sum(remaining_orders(deps, done | (1 << j)) for j, need in enumerate(deps)
               if not done >> j & 1 and need & ~done == 0)


def transitions(st, done, prog, p):
    deps, specs = prog['deps'], prog['specs']
    if done == (1 << len(specs)) - 1:
        return {pick(st, 'T', (prog['tip'],)): (Q(1), done, 'tail')}
    out = {}
    total = remaining_orders(deps, done)
    for j, need in enumerate(deps):
        if done >> j & 1 or need & ~done:
            continue
        action = pick(st, *specs[j])
        nxt = done | (1 << j)
        out[action] = (p * Q(remaining_orders(deps, nxt), total), nxt, 'internal')
    token = ('C' if not done >> prog['cross_index'] & 1 else prog['stream_after_cross'])
    tick = pick(st, 'T', (token,))
    assert tick not in out
    out[tick] = (1 - p, done, 'stream')
    assert sum(v[0] for v in out.values()) == 1
    return out


def row_square_audit(prog, p, depth=7):
    frontier = [(BASE, 0)]
    rows = squares = zero_squares = 0
    zero_edges = 0
    for grade in range(depth):
        following = []
        for st, done in frontier:
            tr = transitions(st, done, prog, p)
            assert sum(v[0] for v in tr.values()) == 1
            rows += 1
            zero_edges += len(menu(st)) - len(tr)
            for a, b in combinations(menu(st), 2):
                if set(a[1]) & set(b[1]):
                    continue
                values = []
                for x, y in ((a, b), (b, a)):
                    if x not in tr:
                        values.append(Q(0))
                    else:
                        px, next_done, _ = tr[x]
                        sx = step(st, x)
                        following_tr = transitions(sx, next_done, prog, p)
                        values.append(px * following_tr.get(y, (Q(0), None, None))[0])
                assert values[0] == values[1], (prog['style'], prog['branch'], a, b, values)
                ab, ba = step(step(st, a), b), step(step(st, b), a)
                rename = dict(enumerate(range(len(ba[0]))))
                rename[len(ba[0])-2], rename[len(ba[0])-1] = len(ba[0])-1, len(ba[0])-2
                assert shape(ab) == shape(ba, rename)
                squares += 1
                zero_squares += values[0] == 0
            for a, (_, d, _) in tr.items():
                following.append((step(st, a), d))
        frontier = following
    return {'normalized_rows': rows, 'all_native_disjoint_squares': squares,
            'squares_with_zero_mass': zero_squares, 'legal_zero_probability_edges': zero_edges,
            'all_rows_and_squares_exact': True}


def terminal_audit(prog, p, max_stream=5):
    m = len(prog['specs'])
    counts = Counter()
    endpoint_masses = defaultdict(list)
    endpoint_fingerprints = {}
    endpoint_presentation_counts = {}

    def visit(st, done, ticks, prob, marks, roles):
        if done == (1 << m) - 1:
            assert st[0][-1] == (1 << (len(st[0]) - 1)) - 1
            counts[ticks] += 1
            assert prob == p**m * (1-p)**ticks / 2
            # In this template, endpoint data are determined by the number
            # of stream ticks before versus after the early cross event.
            before_cross = sum(role == 'stream' for role in roles[:next(
                i for i, a in enumerate(marks) if a[:2] == prog['specs'][prog['cross_index']])])
            key = (ticks, before_cross)
            endpoint_masses[key].append(prob)
            order, stream_index = [], 0
            for a, role in zip(marks, roles):
                if role == 'internal':
                    order.append(prog['specs'].index(a[:2]))
                else:
                    order.append(m + stream_index)
                    stream_index += 1
            fp = fingerprint(st, marks, order)
            if key in endpoint_fingerprints:
                assert endpoint_fingerprints[key] == fp
            else:
                endpoint_fingerprints[key] = fp
                endpoint_presentation_counts[key] = extension_count(st[0])
            return
        for a, (pa, ndone, role) in transitions(st, done, prog, p).items():
            if role == 'stream' and ticks == max_stream:
                continue
            visit(step(st, a), ndone, ticks + (role == 'stream'), prob * pa,
                  marks + (a,), roles + (role,))

    visit(BASE, 0, 0, Q(1), (), ())
    assert all(counts[n] == 2 * comb(n + m - 1, m - 1) for n in range(max_stream + 1))
    for key, masses in endpoint_masses.items():
        assert len(set(masses)) == 1
        assert len(masses) == endpoint_presentation_counts[key]
    cutoff_mass = sum(Q(counts[n]) * p**m * (1-p)**n / 2 for n in counts)
    tail = sum(Q(comb(m + max_stream, j)) * p**j * (1-p)**(m + max_stream - j)
               for j in range(m))
    assert cutoff_mass + tail == 1
    return {'internal_births': m, 'terminal_histories_by_stream_count': dict(counts),
            'constant_weight_per_terminal_history': True,
            'all_full_marked_endpoint_presentations_counted': True,
            'endpoint_presentation_counts': {str(k): v for k, v in endpoint_presentation_counts.items()},
            'cutoff_mass': str(cutoff_mass), 'exact_remaining_mass': str(tail),
            'cutoff_plus_remainder_is_one': True}


def prefix_probability(prog, p, prefix):
    state, done, result = BASE, 0, Q(1)
    for kind, names in prefix:
        action = pick(state, kind, names)
        tr = transitions(state, done, prog, p)
        if action not in tr:
            return Q(0)
        pa, done, _ = tr[action]
        result *= pa
        state = step(state, action)
    return result


def main():
    cases = {}
    for style in ('early_cross', 'late_cross'):
        for branch in ('Ki', 'F'):
            prog = program(style, branch)
            assert remaining_orders(prog['deps'], 0) == 2
            for p in (Q(1, 3), Q(2, 5)):
                key = f'{style}_{branch}_{p}'
                cases[key] = {'rows': row_square_audit(prog, p), 'terminals': terminal_audit(prog, p)}
    prefixes = []
    tilt_comparisons = 0
    contact_comparisons = 0
    for style in ('early_cross', 'late_cross'):
        for p in (Q(1, 3), Q(2, 5)):
            kc = cases[f'{style}_Ki_{p}']['terminals']['endpoint_presentation_counts']
            fc = cases[f'{style}_F_{p}']['terminals']['endpoint_presentation_counts']
            assert kc.keys() == fc.keys()
            m = len(program(style, 'Ki')['specs'])
            for key in kc:
                n = int(key[1:].split(',')[0])
                ak = kc[key] * p**m * (1-p)**n / 2
                af = fc[key] * p**(m+1) * (1-p)**n / 2
                assert af == p * Q(fc[key], kc[key]) * ak
                tilt_comparisons += 1
            for n in (0, 2):
                for lag_outside in range(6):
                    laws = []
                    for branch in ('Ki', 'F'):
                        prog = program(style, branch)
                        prefix = (('T', ('C',)),) * n + ((branch, ('A', 'B')),)
                        plus_outside = prefix + (('T', ('C',)),) * lag_outside
                        contacts = (prog['specs'][1:3] if branch == 'Ki' else prog['specs'][1:2])
                        mass = sum(prefix_probability(prog, p, plus_outside + (a,)) for a in contacts)
                        laws.append(mass / prefix_probability(prog, p, prefix))
                    assert laws[0] == laws[1] == (1-p)**lag_outside * p
                    contact_comparisons += 1
    for p in (Q(1, 3), Q(2, 5)):
        for ratio in (Q(1), Q(2), Q(7, 3)):
            for style in ('early_cross', 'late_cross'):
                for n in range(9):
                    outside = (('T', ('C',)),) * n
                    pk = ratio / (1+ratio) * prefix_probability(program(style, 'Ki'), p, outside + (('Ki', ('A', 'B')),))
                    pf = 1 / (1+ratio) * prefix_probability(program(style, 'F'), p, outside + (('F', ('A', 'B')),))
                    assert pk == ratio * pf == ratio / (1+ratio) * (1-p)**n * p
                    prefixes.append((str(pk), str(pf)))
    p = Q(2, 5)
    pure_fork = (('Ki', ('A', 'B')), ('T', ('A',)), ('T', ('B',)))
    crossed_fork = (('Ki', ('A', 'B')), ('F', ('A', 'C')), ('T', ('B',)))
    pure = prefix_probability(program('late_cross', 'Ki'), p, pure_fork)
    crossed = prefix_probability(program('early_cross', 'Ki'), p, crossed_fork)
    assert pure == crossed == p**3 / 2 > 0
    missing = (('S', ('C',)),) + pure_fork
    assert all(prefix_probability(program(style, 'Ki'), p, missing) == 0
               for style in ('early_cross', 'late_cross'))
    # The negative prefix is native, irrespective of this selected support.
    state = BASE
    for kind, names in missing:
        state = step(state, pick(state, kind, names))
    checks = {
        'every_program_has_two_internal_presentations': True,
        'all_native_rows_and_disjoint_squares_pass': all(c['rows']['all_rows_and_squares_exact'] for c in cases.values()),
        'terminal_counts_follow_negative_binomial_formula': True,
        'exact_cutoff_mass_plus_analytic_remainder_equals_one': all(c['terminals']['cutoff_plus_remainder_is_one'] for c in cases.values()),
        'matched_ratios_on_real_transport_prefixes': bool(prefixes),
        'pure_two_contact_fork_has_positive_mass': pure > 0,
        'early_cross_contact_fork_has_positive_mass': crossed > 0,
        'every_terminal_history_has_positive_geometric_weight': True,
        'full_marked_endpoint_presentations_exhausted': all(c['terminals']['all_full_marked_endpoint_presentations_counted'] for c in cases.values()),
        'split_partner_boundary_reweighting_exact': tilt_comparisons > 0,
        'common_contact_law_is_geometric_after_outside_prefixes': contact_comparisons > 0,
        'full_support_control_rejects_outside_split_followed_by_fork': True,
    }
    result = {'status': 'positive all-depth fork-bearing matched family with cross contact; not full support',
              'checks': checks, 'all_checks_pass': all(checks.values()), 'cases': cases,
              'protected_prefix_comparisons': len(prefixes),
              'boundary_tilt_comparisons': tilt_comparisons, 'contact_law_comparisons': contact_comparisons,
              'positive_prefix_control': {'p': str(p), 'pure_fork_Ki_sector': str(pure),
                                          'crossed_fork_Ki_sector': str(crossed)},
              'legal_missing_prefix': missing,
              'scope': ['arbitrary 0<p<1 and r>0 analytically, rational values used only as controls',
                        'no full-support family and no selected physical parameters',
                        'transport stream uses native T and a named carrier lineage, not an extra clock register',
                        'cross contact may occur before the other retained output is used',
                        'infinite normalization is analytic, not inferred by truncating the sum'],
              'source_sha256': {name: hashlib.sha256((HERE/name).read_bytes()).hexdigest()
                                for name in ('support_geometric_fork_mixture.py', 'support_split_occurrence_normalization_gate.py',
                                             'support_pair_contact_sectors.py')}}
    (HERE/'support_geometric_fork_mixture.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'cases'}, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
