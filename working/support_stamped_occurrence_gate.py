"""Scoped occurrence audit: delivered stamps do not select a normalizer.

Rejects named local/stationary/multiset-only ansatzes, not general stamped H_n.
Finite terminal weighting is an exploratory control with exact arithmetic.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path

from support_split_occurrence_normalization_gate import menu, pick, shape
from support_provenance_recurrence_gate import tagged_step
from support_grade_active_continuation_gate import ONE, active_signature

HERE = Path(__file__).resolve().parent
ROOT = (ONE, (('A', 0),))


@lru_cache(None)
def advance(stamped, action):
    state, tags = stamped
    nxt, vals = tagged_step(state, dict(tags), action, 'exact_merge_depth')
    return nxt, tuple(sorted(vals.items()))


def actions(stamped):
    return menu(stamped[0])


def choose(stamped, kind, names):
    return pick(stamped[0], kind, names)


def terminal(stamped, beta):
    return beta**sum(k for _, k in stamped[1])


@lru_cache(None)
def h(stamped, remaining, beta):
    if remaining == 0:
        return terminal(stamped, beta)
    return sum(h(advance(stamped, a), remaining-1, beta) for a in actions(stamped))


def p(stamped, action, remaining, beta):
    return Fraction(h(advance(stamped, action), remaining-1, beta), h(stamped, remaining, beta))


def local_weight(stamped, action):
    """One illustrative stamp-local positive weight; theorem covers more."""
    tags = dict(stamped[1])
    values = [tags[t] for t in action[1]]
    return Fraction(1, 2**sum(values))


def local_p(stamped, action):
    return local_weight(stamped, action)/sum(local_weight(stamped, a) for a in actions(stamped))


def multiset_successors(stamped):
    return Counter(tuple(sorted(k for _, k in advance(stamped, a)[1])) for a in actions(stamped))


def main():
    co = advance(ROOT, choose(ROOT, 'S', ['A']))
    names = [t for t, _ in co[0][1]]
    sa, tb = choose(co, 'S', [names[0]]), choose(co, 'T', [names[1]])
    ss, st = advance(co, sa), advance(co, tb)
    local_paths = [local_p(co, sa)*local_p(ss, tb), local_p(co, tb)*local_p(st, sa)]

    # Same grade and same stamp multiset, different owner relations.
    common = advance(co, choose(co, 'Kc', names))
    comparable = advance(co, choose(co, 'T', [names[0]]))
    row_common, row_comparable = multiset_successors(common), multiset_successors(comparable)
    difference = {str(k): row_common[k]-row_comparable[k] for k in row_common.keys() | row_comparable.keys()
                  if row_common[k] != row_comparable[k]}

    # A reachable incomparable zero-stamp pair exposes the terminal choice.
    separated = advance(comparable, choose(comparable, 'T', [names[1]]))
    fusion = choose(separated, 'F', names)
    finite_cut_fusion = [p(separated, fusion, r, 2) for r in (1, 2, 3)]
    # Explicit H=2 prefix marginal, not a reinitialized H=1 conditional.
    after_f = advance(separated, fusion)
    marginal_fusion = sum(p(separated, fusion, 2, 2)*p(after_f, a, 1, 2) for a in actions(after_f))

    horizon = 4
    levels = [[ROOT]]
    for _ in range(horizon):
        levels.append([advance(s, a) for s in levels[-1] for a in actions(s)])
    normalized = positive = squares = True
    square_count = 0
    for depth, level in enumerate(levels[:-1]):
        remaining = horizon-depth
        for s in level:
            probabilities = [p(s, a, remaining, 2) for a in actions(s)]
            normalized &= sum(probabilities) == 1
            positive &= all(x > 0 for x in probabilities)
            if remaining < 2:
                continue
            for a, b in itertools.combinations(actions(s), 2):
                if set(a[1]) & set(b[1]):
                    continue
                ab, ba = advance(advance(s, a), b), advance(advance(s, b), a)
                n = len(s[0][0])
                rename = dict(enumerate(range(n+2)))
                rename[n], rename[n+1] = n+1, n
                squares &= ab[1] == ba[1] and shape(ab[0]) == shape(ba[0], rename)
                squares &= p(s, a, remaining, 2)*p(advance(s, a), b, remaining-1, 2) == p(s, b, remaining, 2)*p(advance(s, b), a, remaining-1, 2)
                square_count += 1
    terminal_sensitive = p(separated, fusion, 1, 2) != p(separated, fusion, 1, 1)

    # Product with an isolated deterministic one-choice transport chain.
    # No cross-sector joins, no shared cap, no physical-time interpretation.
    @lru_cache(None)
    def h_with_clock(s, remaining):
        if remaining == 0:
            return terminal(s, 2)
        return h_with_clock(s, remaining-1)+sum(h_with_clock(advance(s, a), remaining-1) for a in actions(s))
    source_s, source_t = choose(ROOT, 'S', ['A']), choose(ROOT, 'T', ['A'])
    isolated_odds = p(ROOT, source_s, 2, 2)/p(ROOT, source_t, 2, 2)
    clock_odds = Fraction(h_with_clock(advance(ROOT, source_s), 1), h_with_clock(advance(ROOT, source_t), 1))

    # Stationary continuation still sees N self-transports at one
    # fixed stamp, independent of what fusion does to the stamp elsewhere.
    antichains = []
    for n in range(1, 9):
        s = ROOT
        for _ in range(n-1):
            s = advance(s, choose(s, 'S', [s[0][1][0][0]]))
        for t, _ in list(s[0][1]):
            s = advance(s, choose(s, 'T', [t]))
        transports = [a for a in actions(s) if a[0] == 'T']
        unchanged = all(advance(s, a)[1] == s[1] and active_signature(advance(s, a)[0]) == active_signature(s[0]) for a in transports)
        antichains.append({'carriers': n, 'zero_stamps': all(k == 0 for _, k in s[1]),
                           'self_transports': len(transports), 'unchanged_tagged_active_pattern': unchanged})

    checks = {
        'stamp_local_normalization_still_has_paths_1_over_35_and_1_over_20': local_paths == [Fraction(1, 35), Fraction(1, 20)],
        'split_copies_zero_stamp_so_weights_do_not_acquire_hidden_age': all(k == 0 for _, k in ss[1]),
        'same_grade_owner_contexts_have_identical_stamp_multisets': len(common[0][0]) == len(comparable[0][0]) and sorted(k for _, k in common[1]) == sorted(k for _, k in comparable[1]),
        'grade_plus_stamp_multiset_ansatz_has_one_positive_extra_retention_term': difference == {'(0, 0)': 1},
        'finite_stamp_sensitive_rows_normalize_and_remain_positive': normalized and positive,
        'finite_stamp_sensitive_independent_squares_match': squares and square_count > 0,
        'chosen_terminal_weight_really_changes_fusion_probability': terminal_sensitive,
        'two_cut_fusion_marginals_disagree_exactly': finite_cut_fusion[:2] == [Fraction(2, 7), Fraction(2, 17)] and marginal_fusion == Fraction(2, 17),
        'isolated_clock_changes_stamp_sensitive_local_odds': isolated_odds == Fraction(5, 2) and clock_odds == 2,
        'stationary_active_stamp_normalizer_has_unbounded_self_transport_lower_bound': all(r['zero_stamps'] and r['self_transports'] == r['carriers'] and r['unchanged_tagged_active_pattern'] for r in antichains),
    }
    paths = ['support_charged_provenance_composition_gate.json', 'support_provenance_recurrence_gate.py',
             'support_split_occurrence_normalization_gate.py']
    checks['upstream_charged_stamp_composition_certificate_passes'] = json.loads((HERE/paths[0]).read_text())['all_checks_pass']
    result = {'status': 'named stamped occurrence ansatzes rejected; general grade-and-ownership-sensitive continuation remains unresolved',
              'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
              'local_normalization_path_probabilities': list(map(str, local_paths)),
              'same_grade_stamp_multiset_row_difference': difference,
              'finite_terminal_beta': 2, 'history_counts_by_birth_depth': [len(v) for v in levels],
              'finite_independent_squares': square_count,
              'fusion_probabilities_by_remaining_horizon_1_2_3': list(map(str, finite_cut_fusion)),
              'fusion_probability_with_flat_one_step_terminal': str(p(separated, fusion, 1, 1)),
              'S_over_T_odds_without_and_with_isolated_clock': [str(isolated_odds), str(clock_odds)],
              'stationary_antichain_witnesses': antichains,
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in paths},
              'scope': ['positive fixed weights are used for continuation controls; stamp-local weights are tested as a separate locally normalized ansatz',
                        'no theorem here rejects all H_n depending on full active ownership pattern and unbounded stamps',
                        'tests concern scalar diagonal-stamp probabilities and necessary conditions; general coherent quantum instruments are not classified',
                        'the finite terminal family is not one projectively consistent infinite law',
                        'no new provenance, clock, occurrence selector, or fundamental axiom is installed']}
    (HERE/'support_stamped_occurrence_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
