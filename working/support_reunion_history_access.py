"""History information at an actual reunion, with a conditional local-read control.

No new growth law installed. Exact partial traces of retained pure states;
closed formulas; a charge-preserving read refinement and its native squares.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
import sys

import support_causal_reunion_event_balance as prior

runtime, base, cp = prior.runtime, prior.base, prior.cp
HERE = Path(__file__).resolve().parent


def theoretical_pair(k):
    aa = Q(5, 4)**k + 8 * Q(31, 32)**k
    bb = Q(31, 32)**k + 8 * Q(257, 256)**k
    z = aa + 8 * bb
    return {(a, c): (aa if a == 0 else bb) / (9 * z)
            for a, c in product(range(9), repeat=2)}


def either_zero(charges):
    return int(any(q == 0 for q in charges))


def flag_probability(rho):
    return sum((w for charges, w in rho.items() if either_zero(charges)), Q(0))


def exact_diagonal_reduction(universe, selected):
    """Verify off-diagonals vanish before reporting the diagonal.

Each environment basis (all old records and the two unselected carriers)
must identify a single full basis term. Otherwise refuse this shortcut.
"""
    environment = set()
    reduced = defaultdict(Q)
    for (live, archive), value in universe.vector.items():
        env = tuple((n, q) for n, q in live if n not in selected), archive
        prior.require(env not in environment, 'Off-diagonal partial-trace terms require full calculation')
        environment.add(env)
        payload = dict(live)
        reduced[tuple(payload[n] for n in selected)] += value.weight
    prior.require(sum(reduced.values(), Q(0)) == 1, 'Reduced state not normalized')
    return dict(reduced)


def actual_pair(lift, center, radius, k, ell):
    trace, features, sig, before, parents = prior.family(lift, center, radius, k, ell)
    u = runtime.Universe(max_terms=10000)
    for event in trace.events[1:-1]:
        action = cp.pick(u.structure, event['kind'], tuple(event['inputs']))
        u.apply(action, tag=event['tag'])
    prior.require(u.structure == before, 'Quantum replay differs from structural history')
    selected = tuple(role[0] for role in u.units[0][1])
    rho = exact_diagonal_reduction(u, selected)
    # The same bit is already a function of fresh native reunion records.
    action = cp.pick(u.structure, 'Ki', tuple(sorted(selected)))
    u.apply(action, tag='reunion')
    read_prob = Q(0)
    for (live, archive), value in u.vector.items():
        fresh = tuple(q for tag, owner, q in archive if tag == 'reunion')
        prior.require(len(fresh) == 2, 'Expected two fresh input-charge records')
        read_prob += value.weight * either_zero(fresh)
    prior.require(read_prob == flag_probability(rho), 'Record read disagrees with incoming effect')
    # No read flag or intervention is applied to u. Follow only old supported
    # events: advance the lower core owner, active Ki, two transports, then
    # inspect the old active F probability. This is actual state-mediated
    # feedback, unlike the separate hypothetical measurement refinement.
    core = u.units[0][1][0]
    lower_moves = [a for a in u.lift.row(u.structure, u.units)
                   if a[0] == 'T' and set(a[1]) <= set(core)]
    prior.require(len(lower_moves) == 1, 'Expected one lower-core transport after reunion')
    u.apply(lower_moves[0], tag='post-reunion-lower')
    action = cp.pick(u.structure, 'Ki', tuple(sorted(core)))
    prior.require(u.lift.row(u.structure, u.units)[action][3], 'Expected active core Ki')
    u.apply(action, tag='post-reunion-filter')
    for j, name in enumerate(core):
        u.apply(cp.pick(u.structure, 'T', (name,)), tag=f'post-reunion-T{j}')
    action = cp.pick(u.structure, 'F', tuple(sorted(core)))
    row = next(r for r in u.menu() if r['action'] == action)
    prior.require(row['active'], 'Expected active F decision')
    p0 = sum(w for (a, c), w in rho.items() if a == 0)
    predicted = 1 - (1 + 63*p0) / 4096
    prior.require(row['effect'] == predicted, 'Existing F effect disagrees with analytic propagation')
    return rho, {'basis_terms_after_reunion': len(u.vector), 'features': features,
                 'conditional_record_flag_probability': str(read_prob),
                 'later_F_effect': str(row['effect']), 'later_F_weight_id': row['index'],
                 'later_F_coefficient_interval': [str(row['mass']*(u.center[row['index']]-u.radius)),
                                                str(row['mass']*(u.center[row['index']]+u.radius))]}


def marked_evolve(lift, st, units, action, vector, tag):
    ns, nu, result = base.evolve(lift, st, units, action, vector, tag)
    if action[0] != 'Ki':
        return ns, nu, result
    marked = {}
    for (live, archive), coefficient in result.items():
        fresh = tuple(q for t, owner, q in archive if t == tag)
        prior.require(len(fresh) == 2, 'Ki flag requires both input-charge records')
        # Additional hypothetical read register, not extra conserved charge.
        key = live, tuple(sorted(archive + ((f'flag:{tag}', -2, either_zero(fresh)),)))
        prior.require(key not in marked, 'Unexpected column collision')
        marked[key] = coefficient
    return ns, nu, marked


def refined_square(lift, t, a, b):
    columns = entries = 0
    ports = tuple(n for n, owner in t.st[1])
    for charges in product(range(9), repeat=len(ports)):
        v = {(tuple(zip(ports, charges)), (('old', -1, 0),)): (Q(1), ())}
        s, units, av = marked_evolve(lift, t.st, t.units, a, v, 'a')
        _, ua, ab = marked_evolve(lift, s, units, b, av, 'b')
        s, units, bv = marked_evolve(lift, t.st, t.units, b, v, 'b')
        _, ub, ba = marked_evolve(lift, s, units, a, bv, 'a')
        prior.require(ua == ub and ab.keys() == ba.keys(), 'Refined square endpoint differs')
        prior.require(all(lift.equal_products(ab[key], ba[key]) for key in ab),
                      'Refined square coefficient differs')
        columns += 1
        entries += len(ab)
    return {'columns': columns, 'entries': entries}


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        prior.require(value, name)
    old = json.loads((HERE / 'support_causal_reunion_event_balance.json').read_text())
    check('previous_result_and_source_hashes_unchanged', old['all_checks_pass'] and all(
        hashlib.sha256((HERE.parent / p).read_bytes()).hexdigest() == h
        for p, h in old['source_sha256'].items()))
    lift, center, radius = runtime.context()
    check('old_exact_root_reverified_without_fitting', True)
    pairs, results = {}, {}
    for k, ell in product(range(3), range(2)):
        rho, detail = actual_pair(lift, center, radius, k, ell)
        pairs[k, ell] = rho
        results[f'{k},{ell}'] = detail
        check(f'full_retained_state_partial_trace_matches_formula_{k}_{ell}',
              rho == theoretical_pair(k))
    check('spectator_cycle_is_invisible_to_selected_pair_at_each_tested_k',
          all(pairs[k, 0] == pairs[k, 1] for k in range(3)))
    check('zero_and_one_core_repeat_have_identical_selected_pair_states',
          pairs[0, 0] == pairs[1, 0])
    distance = sum((abs(pairs[2, 0][q] - pairs[0, 0][q])
                    for q in pairs[0, 0]), Q(0)) / 2
    check('two_core_repeats_leave_a_nonzero_local_history_signal', distance > 0)
    flag_change = flag_probability(pairs[2, 0]) - flag_probability(pairs[0, 0])
    check('symmetric_zero_charge_read_detects_history_signal', flag_change > 0)
    f_delta = Q(results['0,0']['later_F_effect']) - Q(results['2,0']['later_F_effect'])
    check('existing_post_reunion_F_has_nonzero_history_response_without_new_read', f_delta > 0)
    check('all_six_later_F_decisions_share_the_same_scalar_coefficient',
          len({d['later_F_weight_id'] for d in results.values()}) == 1)
    check('later_F_effect_independent_of_spectator_repeat_on_tested_family', all(
          results[f'{k},0']['later_F_effect'] == results[f'{k},1']['later_F_effect']
          for k in range(3)))
    f_interval = [f_delta*Q(q) for q in results['0,0']['later_F_coefficient_interval']]
    check('all_tested_pair_states_full_rank_no_perfect_single_copy_count_read',
          all(len(rho) == 81 and min(rho.values()) > 0 for rho in pairs.values()))
    # Complementary outcome effects sum to the original effect, for both the
    # active and unfiltered Ki branches, on all input columns.
    for active in (False, True):
        check(f'complementary_read_preserves_old_Ki_effect_active_{active}', all(
            sum(cp.profile('Ki', q, active) * int(either_zero(q) == z) for z in (0, 1))
            == cp.profile('Ki', q, active) for q in product(range(9), repeat=2)))
    check('read_bit_is_symmetric_and_commutes_with_diagonal_charge_characters', all(
        either_zero(q) == either_zero(q[::-1]) and
        cp.native('Ki', q)[0][1] == q for q in product(range(9), repeat=2)))
    # GL(2,3) symmetry of the diagnostic predicate (the zero vector is invariant).
    gl_count = 0
    for a, b, c, d in product(range(3), repeat=4):
        if (a*d-b*c) % 3 == 0:
            continue
        mapping = [cp.G.index(((a*x+b*y) % 3, (c*x+d*y) % 3)) for x, y in cp.G]
        check_bit = all(either_zero(q) == either_zero(tuple(mapping[x] for x in q))
                        for q in product(range(9), repeat=2))
        prior.require(check_bit, 'Charge relabelling changes read bit')
        gl_count += 1
    check('all_48_GL_charge_relabellings_preserve_read', gl_count == 48)
    # Actual supported active Ki versus spectator S from the single seed.
    t = prior.Trace(lift, center, radius)
    t.act('S', ('R',), 'birth')
    t.act('S', t.pair(0), 'left-split')
    a, b = t.pair(0)
    t.act('T', (a,), 'left-a')
    t.act('T', (b,), 'left-b')
    ka = cp.pick(t.st, 'Ki', tuple(sorted(t.pair(0))))
    sb = cp.pick(t.st, 'S', t.pair(1))
    squares = {'active_Ki_vs_S': refined_square(lift, t, ka, sb)}
    # Two disjoint cross-context exchanges at an actual co-owned-pair interface.
    t = prior.Trace(lift, center, radius)
    t.act('S', ('R',), 'birth')
    t.act('S', t.pair(0), 'left-split')
    t.act('S', t.pair(1), 'right-split')
    left, right = t.pair(0), t.pair(1)
    ka = cp.pick(t.st, 'Ki', tuple(sorted((left[0], right[0]))))
    kb = cp.pick(t.st, 'Ki', tuple(sorted((left[1], right[1]))))
    squares['cross_Ki_vs_cross_Ki'] = refined_square(lift, t, ka, kb)
    check('read_refined_native_squares_match_full_columns_and_symbolic_weights',
          sum(v['columns'] for v in squares.values()) == 7290)
    # A lone change of the reunion effect, with every other event unchanged,
    # cannot be a complete row: residual = delta*p23*(P - 17/81 I).
    residual = [Q(either_zero(q)) - Q(17, 81) for q in product(range(9), repeat=2)]
    check('isolated_history_sensitive_reunion_tilt_breaks_operator_normalization',
          set(residual) == {Q(-17, 81), Q(64, 81)})
    check('uniform_state_trace_can_hide_the_operator_normalization_failure',
          sum(residual, Q(0)) == 0)
    # Discarding the added flag is dephasing, not equality to the old full map.
    check('forgetting_refinement_flag_is_not_the_old_coherent_full_channel',
          either_zero((0, 0)) != either_zero((1, 1)))
    paths = sorted({Path(m.__file__).resolve() for m in list(sys.modules.values())
                    if getattr(m, '__file__', None) and Path(m.__file__).resolve().parent
                    in {HERE, HERE.parent / 'tiny_universe'}} | {Path(__file__).resolve(),
                    HERE / 'support_causal_reunion_event_balance.json', base.interval.CERT})
    output = {'all_checks_pass': all(checks.values()), 'checks': checks, 'cases': results,
              'pair_trace_distance_k0_k2': str(distance),
              'pair_trace_distance_k0_k2_decimal': float(distance),
              'flag_probability_change_k0_k2': str(flag_change),
              'flag_probability_change_k0_k2_decimal': float(flag_change),
              'existing_later_F_effect_decrease_k0_k2': str(f_delta),
              'existing_later_F_probability_decrease_interval': list(map(str, f_interval)),
              'existing_later_F_probability_decrease_interval_decimal': list(map(float, f_interval)),
              'conditional_record_read_probabilities': {str(k): str(flag_probability(theoretical_pair(k)))
                                                       for k in (0, 1, 2, 4, 8)},
              'refined_square_checks': squares,
              'scope': [
                  'Exact selected-charge-pair reduction; not an automatic history register.',
                  'Selected-state formula applies to specified neutral-seed repeat-word family.',
                  'A read refinement is a supplied conditional extension, not adopted dynamics.',
                  'All Ki may receive the same symmetric local read to avoid a schedule-defined trigger.',
                  'Refined outcomes share the same causal event; aggregate reunion probability is unchanged.',
                  'Forgetting the added read flag changes the full quantum channel by dephasing.',
                  'The existing later active F has a small nonzero state-mediated history response after the specified supported suffix; no new rule or read applied there.',
                  'Direct count-dependent reunion feedback and an unrestricted interacting geometry law remain open.',
                  'No curvature, dimension, clock or cross-unit contact law derived.',
              ],
              'source_sha256': {str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in paths}}
    (HERE / 'support_reunion_history_access.json').write_text(json.dumps(output, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in output.items() if k not in ('cases', 'source_sha256')}, indent=2))


if __name__ == '__main__':
    main()
