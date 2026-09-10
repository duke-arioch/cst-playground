"""Finite controls for the full-archive common-cap extension theorem.

The theorem is analytic in the companion note. The active-only quotient is
not used as the ontic endpoint equivalence in this construction.
"""
from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from support_grade_active_continuation_gate import ONE
from support_provenance_recurrence_gate import tagged_step
from support_split_occurrence_normalization_gate import menu, pick, incomparable
from support_stamped_coupled_spectral_gate import canonical as active_key

HERE = Path(__file__).resolve().parent
MODE = 'exact_merge_depth'


def advance(stamped, action):
    state, tags = stamped
    nxt, vals = tagged_step(state, dict(tags), action, MODE)
    return nxt, tuple(sorted(vals.items()))


def take(stamped, kind, names):
    return advance(stamped, pick(stamped[0], kind, sorted(names)))


def covered_events(stamped):
    past, entries = stamped[0]
    covered = 0
    for _, owner in entries:
        covered |= past[owner] | (1 << owner)
    return covered


def live_front_covers_archive(stamped):
    return covered_events(stamped) == (1 << len(stamped[0][0]))-1


def cap(stamped):
    """Aggregate live carriers pairwise, then return one universal carrier."""
    current = stamped
    operations = []
    while len(current[0][1]) > 1:
        past, entries = current[0]
        (a, u), (b, v) = entries[:2]
        if u == v:
            action = pick(current[0], 'T', [a])
            current = advance(current, action)
            operations.append('T')
            action = pick(current[0], 'T', [b])
            current = advance(current, action)
            operations.append('T')
        elif not incomparable(past, u, v):
            lower = a if past[v] >> u & 1 else b
            action = pick(current[0], 'T', [lower])
            current = advance(current, action)
            operations.append('T')
        action = pick(current[0], 'F', sorted([a, b]))
        current = advance(current, action)
        operations.append('F')
        assert live_front_covers_archive(current)
    return current, operations


def append_transport_tail(stamped, length):
    current = stamped
    all_universal = True
    for _ in range(length):
        token = current[0][1][0][0]
        current = take(current, 'T', [token])
        past, entries = current[0]
        owner = entries[0][1]
        all_universal &= (past[owner] | (1 << owner)) == (1 << len(past))-1
    return current, all_universal


def relation_count(stamped):
    return sum(p.bit_count() for p in stamped[0][0])


def linear_extensions(past):
    n = len(past)

    @lru_cache(None)
    def count(done):
        if done == (1 << n)-1:
            return 1
        return sum(count(done | (1 << v)) for v in range(n)
                   if not done >> v & 1 and past[v] & ~done == 0)

    return count(0)


def main():
    root = (ONE, (('A', 0),))
    levels = [[root]]
    for _ in range(4):
        levels.append([advance(s, a) for s in levels[-1] for a in menu(s[0])])
    contexts = [s for level in levels for s in level]
    coverage = caps = tail = prefix_preserved = exact_fusions = bounded_cost = True
    records = []
    for stamped in contexts:
        coverage &= live_front_covers_archive(stamped)
        before = stamped[0][0]
        capped, operations = cap(stamped)
        caps &= len(capped[0][1]) == 1 and live_front_covers_archive(capped)
        prefix_preserved &= capped[0][0][:len(before)] == before
        exact_fusions &= operations.count('F') == len(stamped[0][1])-1
        bounded_cost &= len(operations) <= 3*(len(stamped[0][1])-1)
        tailed, universal = append_transport_tail(capped, 3)
        tail &= universal and tailed[0][0][:len(capped[0][0])] == capped[0][0]
        records.append({'birth_grade': len(before)-1, 'live_before': len(stamped[0][1]),
                        'cap_births': len(operations), 'fusion_births': operations.count('F'),
                        'final_stamp': capped[1][0][1]})

    # Same active state and grade, different retained causal archives.
    s = take(root, 'S', ['A'])
    children = [t for t, _ in s[0][1]]
    k_history = s
    for _ in range(3):
        k_history = take(k_history, 'Kc', [t for t, _ in k_history[0][1]])
    i_history = take(take(s, 'T', [children[0]]), 'T', [children[1]])
    i_history = take(i_history, 'Ki', children)
    same_active = active_key(k_history) == active_key(i_history)
    different_archive = relation_count(k_history) != relation_count(i_history)
    k_cap, _ = cap(k_history)
    i_cap, _ = cap(i_history)
    retained_after_cap = relation_count(k_cap) != relation_count(i_cap)

    # Once a universal cap exists, appending a future chain leaves the number
    # of causal-set linear extensions unchanged: every tail event is forced
    # after the capped past. This prices natural-label alternatives, not every
    # possible decoration/channel multiplicity.
    extension_rows = []
    for label, capped in [('Kc_archive', k_cap), ('Ki_archive', i_cap)]:
        values = []
        current = capped
        for r in range(5):
            values.append(linear_extensions(current[0][0]))
            current, _ = append_transport_tail(current, 1)
        extension_rows.append({'archive': label, 'linear_extensions_by_tail_length_0_to_4': values,
                               'constant': len(set(values)) == 1})

    cap_birth_counts = [r['cap_births'] for r in records]
    checks = {
        'every_censused_live_front_covers_complete_archive': coverage,
        'pairwise_aggregation_caps_every_censused_state': caps,
        'cap_uses_exactly_live_count_minus_one_fusions': exact_fusions,
        'cap_birth_cost_is_at_most_three_times_live_reductions': bounded_cost,
        'cap_and_tail_preserve_original_causal_order': prefix_preserved and tail,
        'postcap_transport_tail_events_are_universal_future': tail,
        'active_quotient_identifies_distinct_full_archives_control': same_active and different_archive,
        'common_cap_does_not_erase_archive_distinction': retained_after_cap,
        'universal_tail_does_not_increase_linear_extension_count': all(r['constant'] for r in extension_rows),
        'all_five_native_operation_types_occur_in_source_census': set(a[0] for s in contexts for a in menu(s[0])) == {'T', 'S', 'Kc', 'Ki', 'F'},
    }
    sources = ['support_retention_boundary_phase_gate.json', 'support_stamped_entrance_cone_gate.json',
               'support_provenance_recurrence_gate.py', 'support_split_occurrence_normalization_gate.py']
    checks['upstream_retention_and_entrance_certificates_pass'] = all(json.loads((HERE/f).read_text())['all_checks_pass'] for f in sources[:2])
    result = {
        'status': 'common-cap construction supports every finite cylinder on the full append-only state graph; active-only full support remains a separate stronger question',
        'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
        'census_history_counts_by_depth': [len(level) for level in levels],
        'censused_contexts': len(contexts), 'cap_birth_range': [min(cap_birth_counts), max(cap_birth_counts)],
        'cap_record_type_counts': [dict(zip(('birth_grade', 'live_before', 'cap_births', 'fusion_births', 'final_stamp', 'multiplicity'), key+ (count,)))
                                   for key, count in sorted(Counter((r['birth_grade'], r['live_before'], r['cap_births'], r['fusion_births'], r['final_stamp']) for r in records).items())],
        'archive_separation_control': {
            'same_active_key': same_active, 'Kc_archive_relations': relation_count(k_history),
            'Ki_archive_relations': relation_count(i_history),
            'different_after_common_cap': retained_after_cap,
        },
        'linear_extension_tail_controls': extension_rows,
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
        'scope': [
            'the theorem uses full append-only causal/decorated state as endpoint data, not the stronger active-only Markov quotient',
            'full archive is native ontic CST information; making it an argument of boundary H changes the tested compression but adds no event or live register',
            'the constructed countable mixture proves existence and is not unique, canonical or selected by the primitive maps',
            'full-support centrality does not imply Bell causality, spectator independence, local accessibility or a coherent quantum boundary functional',
            'linear-extension controls price causal-label alternatives only; the analytic proof uses finiteness of all full endpoint histories',
            'no boundary state, archive-reading event, occurrence law, geometry or continuum prediction is adopted',
        ],
    }
    (HERE/'support_full_archive_cylinder_extension_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
