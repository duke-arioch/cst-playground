"""Finite checks for the anonymous-active, grade-dependent obstruction.

The all-depth conclusion is proved in the companion note, not inferred
from finite infeasibility or a fitted asymptotic. No new law is installed.
"""
from fractions import Fraction
from functools import lru_cache
from math import comb
import hashlib
import itertools
import json
from pathlib import Path

from support_split_occurrence_normalization_gate import menu, step, pick, weight, incomparable

HERE = Path(__file__).resolve().parent
ONE = ((0,), (('A', 0),))


def active_signature(state):
    """Relations in persistent-token order; labels themselves are omitted.

    Used for unchanged-token self moves and one-token returns, not as a
    general canonicalizer for arbitrary permutations of many tokens.
    """
    past, entries = state
    owners = [u for _, u in entries]
    return tuple(tuple(0 if u == v else -1 if past[v] >> u & 1
                       else 1 if past[u] >> v & 1 else 2 for v in owners) for u in owners)


def self_action(state):
    # Latest occupied owner is maximal; every event produces at most two
    # carriers, so move its whole block using T or Kc.
    owner = max(u for _, u in state[1])
    tokens = [t for t, u in state[1] if u == owner]
    assert len(tokens) in (1, 2)
    return pick(state, 'T' if len(tokens) == 1 else 'Kc', tokens)


def b_edges(state, weights):
    delta = min(weights[0], weights[2])
    selected = self_action(state)
    return [(a, weight(a, weights)-(delta if a == selected else 0)) for a in menu(state)
            if weight(a, weights)-(delta if a == selected else 0) > 0]


@lru_cache(None)
def l_count(state, depth, weights):
    if depth == 0:
        return 1
    return sum(weight(a, weights)*l_count(step(state, a), depth-1, weights) for a in menu(state))


@lru_cache(None)
def b_count(state, depth, weights):
    if depth == 0:
        return 1
    return sum(w*b_count(step(state, a), depth-1, weights) for a, w in b_edges(state, weights))


def word_count(state, word, weights):
    if not word:
        return 1
    if word[0] == 'I':
        return min(weights[0], weights[2])*word_count(step(state, self_action(state)), word[1:], weights)
    return sum(w*word_count(step(state, a), word[1:], weights) for a, w in b_edges(state, weights))


def excursion(n):
    state = ONE
    length = 0
    for _ in range(n-1):
        state = step(state, pick(state, 'S', [state[1][0][0]]))
        length += 1
    for token, _ in list(state[1]):
        state = step(state, pick(state, 'T', [token]))
        length += 1
    middle = state
    while len(state[1]) > 1:
        state = step(state, pick(state, 'F', [t for t, _ in state[1][:2]]))
        length += 1
    return middle, state, length


def main():
    levels = [[ONE]]
    for _ in range(4):
        levels.append([step(s, a) for s in levels[-1] for a in menu(s)])
    contexts = [s for level in levels for s in level]
    self_ok = block_ok = future_ok = True
    for state in contexts:
        occupancy = [sum(v == u for _, v in state[1]) for _, u in state[1]]
        block_ok &= max(occupancy) <= 2
        nxt = step(state, self_action(state))
        self_ok &= active_signature(nxt) == active_signature(state)
        self_ok &= tuple(t for t, _ in nxt[1]) == tuple(t for t, _ in state[1])
        future_ok &= l_count(nxt, 2, (1, 1, 1, 1, 1)) == l_count(state, 2, (1, 1, 1, 1, 1))

    binary = []
    binomial_ok = exchangeable = variance_ok = True
    for weights in [(1, 1, 1, 1, 1), (2, 3, 5, 7, 11)]:
        delta = min(weights[0], weights[2])
        for depth in range(2, 5):
            z = l_count(ONE, depth, weights)
            binomial_ok &= z == sum(comb(depth, k)*delta**(depth-k)*b_count(ONE, k, weights) for k in range(depth+1))
            counts = {}
            for word in itertools.product('IB', repeat=depth):
                count = word_count(ONE, word, weights)
                k = word.count('B')
                exchangeable &= count == delta**(depth-k)*b_count(ONE, k, weights)
                counts[word] = Fraction(count, z)
            p = sum(q for word, q in counts.items() if word[0] == 'I')
            p2 = sum(q for word, q in counts.items() if word[:2] == ('I', 'I'))
            variance = sum(q*(Fraction(word.count('I'), depth)-p)**2 for word, q in counts.items())
            covariance = p2-p*p
            expected = (p*(1-p)+(depth-1)*covariance)/depth
            variance_ok &= variance == expected and variance >= 0 and sum(counts.values()) == 1
            binary.append({'weights': weights, 'word_length': depth, 'one_I_probability': str(p),
                           'two_I_probability': str(p2), 'empirical_variance': str(variance)})

    excursions = []
    for n in range(1, 9):
        middle, returned, length = excursion(n)
        owners = [u for _, u in middle[1]]
        antichain = all(incomparable(middle[0], u, v) for u, v in itertools.combinations(owners, 2))
        transports = [a for a in menu(middle) if a[0] == 'T']
        excursions.append({'N': n, 'antichain': antichain, 'transport_choices': len(transports),
                           'all_transports_preserve_active_pattern': all(active_signature(step(middle, a)) == active_signature(middle) for a in transports),
                           'returned_anonymous_pattern': active_signature(returned) == active_signature(ONE),
                           'genealogy_changed': returned[1][0][0] != ONE[1][0][0],
                           'excursion_births_excluding_dwell': length,
                           'archive_event_count_after_return': len(returned[0])})

    amplification = []
    for ratio in (2, 3, 5, 10):
        n = ratio+1
        _, _, length = excursion(n)
        dwell = 0
        bound = Fraction(1, ratio**length)
        while bound <= 1:
            dwell += 1
            bound *= Fraction(n, ratio)
        amplification.append({'hypothetical_initial_H_ratio': ratio, 'N': n,
                              'excursion_length': length, 'dwell_steps_to_contradiction': dwell,
                              'normalized_lower_bound_exceeds_one': bound > 1})

    # A finite exchangeable binary pair can have negative covariance.
    # The proof needs arbitrary extension with the SAME earlier marginals.
    finite_pair_covariance = Fraction(0)-Fraction(1, 2)**2
    checks = {
        'every_reachable_owner_block_in_census_has_at_most_two_carriers': block_ok,
        'maximal_owner_T_or_Kc_preserves_active_pattern_and_live_names': self_ok,
        'selected_self_birth_preserves_two_step_future_counts': future_ok,
        'L_equals_delta_I_plus_nonnegative_B_binomial_identity': binomial_ok,
        'auxiliary_I_B_words_are_exchangeable_at_each_fixed_cut': exchangeable,
        'exchangeable_frequency_variance_identity_is_exact': variance_ok,
        'finite_exchangeability_alone_does_not_imply_nonnegative_covariance': finite_pair_covariance < 0,
        'all_excursions_reach_N_incomparable_carriers_with_N_self_transports': all(r['antichain'] and r['transport_choices'] == r['N'] and r['all_transports_preserve_active_pattern'] for r in excursions),
        'fusion_returns_every_excursion_to_one_anonymous_live_carrier': all(r['returned_anonymous_pattern'] for r in excursions),
        'return_is_not_identity_on_genealogy_or_archive': all(r['genealogy_changed'] and r['archive_event_count_after_return'] > 1 for r in excursions if r['N'] > 1),
        'sample_finite_ratio_hypotheses_have_exact_dwell_amplification_contradictions': all(r['normalized_lower_bound_exceeds_one'] for r in amplification),
    }
    paths = ['support_cut_spectator_continuation_gate.json', 'support_split_occurrence_normalization_gate.py']
    checks['upstream_cut_spectator_certificate_passes'] = json.loads((HERE/paths[0]).read_text())['all_checks_pass']
    result = {'status': 'analytic obstruction to strictly positive all-depth continuation weights depending only on grade and anonymous active ownership pattern',
              'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
              'history_counts_by_depth': [len(x) for x in levels], 'self_birth_contexts': len(contexts),
              'finite_exchangeability_controls': binary, 'excursions': excursions, 'amplification_controls': amplification,
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in paths},
              'scope': ['the all-depth conclusion uses the analytic proof, not a finite infeasibility inference',
                        'strictly positive fixed type weights include T, S, Kc and F; unrestricted live capacity is essential',
                        'H_n is anonymous-active-pattern dependent; lineage, archive and quantum-state dependence are not excluded',
                        'auxiliary I/B is an algebraic partition of existing weights, not a new idle event or physical coin',
                        'failure of this continuation ansatz is not a general no-go for CST, decorated growth or quantum dynamics']}
    (HERE/'support_grade_active_continuation_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
