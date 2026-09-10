"""Exact controls for the local-CP/scalar-central normal form.

No selected growth law, operator fit, or infinite-horizon numerical inference.
Native finite menus are inherited; the normal-form argument is analytic.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
import hashlib
import json

from support_split_occurrence_normalization_gate import menu, step, continuation

HERE = Path(__file__).resolve().parent
checks = {}


def check(name, condition):
    checks[name] = bool(condition)
    if not condition:
        raise AssertionError(name)


def main():
    # Real diagonal Kraus operators. Each array is its action on matrix units.
    ka = [Q(4 if i == 0 else 3, 5) for i in range(9)]
    kb = [Q(3 if i == 0 else 4, 5) for i in range(9)]
    a = [ka[i]*ka[j] for i, j in product(range(9), repeat=2)]
    b = [kb[i]*kb[j] for i, j in product(range(9), repeat=2)]
    sa, sb = sum(x*x for x in ka)/9, sum(x*x for x in kb)/9
    shapes_a, shapes_b = [x/sa for x in a], [x/sb for x in b]
    check('trace_normalized_CP_shapes',
          sum(shapes_a[9*i+i] for i in range(9))/9 == 1
          and sum(shapes_b[9*i+i] for i in range(9))/9 == 1)
    check('shape_is_not_necessarily_trace_preserving_or_TNI', shapes_a[0] > 1)
    scale = Q(2, 3)
    check('matched_tensor_square_rescaling', all(x*(scale*y) == (scale*x)*y for x in a for y in b))
    check('unequal_rescaling_rejected', any(x*(scale*y) != (Q(1, 2)*x)*y for x in a for y in b))
    twisted = [a[9*i+j] * (-1 if (i == 0) != (j == 0) else 1)
               for i, j in product(range(9), repeat=2)]
    check('equal_effects_can_hide_wrong_backaction', all(
        twisted[9*i+i] == a[9*i+i] for i in range(9)) and twisted != a)
    check('full_CP_square_detects_phase_change', any(x*y != z*y for x, z in zip(a, twisted) for y in b))

    # Exact normalized native scalar prefix. This is a finite check, not the
    # proof of an infinite central measure supplied in the source document.
    root = ((0,), (('A', 0), ('B', 0)))
    weights = (1, 1, 1, 1, 1)
    rows = squares = 0
    stack = [(root, 3)]
    seen = set()
    while stack:
        state, remaining = stack.pop()
        key = (state, remaining)
        if key in seen or remaining == 0:
            continue
        seen.add(key)
        actions = menu(state)
        h = continuation(state, remaining, weights)
        rates = {action: Q(continuation(step(state, action), remaining-1, weights), h)
                 for action in actions}
        assert sum(rates.values()) == 1 and all(p > 0 for p in rates.values())
        rows += 1
        if remaining >= 2:
            for left, right in combinations(actions, 2):
                if set(left[1]) & set(right[1]):
                    continue
                sl, sr = step(state, left), step(state, right)
                assert right in menu(sl) and left in menu(sr)
                p_rl = Q(continuation(step(sl, right), remaining-2, weights),
                         continuation(sl, remaining-1, weights))
                p_lr = Q(continuation(step(sr, left), remaining-2, weights),
                         continuation(sr, remaining-1, weights))
                assert rates[left]*p_rl == rates[right]*p_lr
                assert p_rl/rates[right] == p_lr/rates[left]
                squares += 1
        stack.extend((step(state, action), remaining-1) for action in actions)
    check('positive_normalized_scalar_prefix', rows > 0)
    check('native_scalar_squares_and_pair_rescaling', squares > 0)

    # Complete local row balance; the profile is supplied, not a law choice.
    f = [Q(1, 2)]+[Q(-1, 16)]*8  # trace mean zero
    check('unary_profile_centering', sum(f) == 0)
    profile_rows = 0
    for state in [root, step(root, menu(root)[0]), step(root, menu(root)[1])]:
        names = [name for name, _ in state[1]]
        actions = menu(state)
        for charges in product(range(9), repeat=len(names)):
            q = dict(zip(names, charges))
            terms = []
            for kind, tokens, owners in actions:
                correction = f[q[tokens[0]]] if kind == 'T' else -f[q[tokens[0]]] if kind == 'S' else 0
                terms.append((1+correction)/len(actions))
            assert sum(terms) == 1 and min(terms) > 0
            profile_rows += 1
    check('charge_sensitive_all_input_rows_normalize', profile_rows == 891)
    ta = next(a for a in menu(root) if a[:2] == ('T', ('A',)))
    sb_action = next(a for a in menu(root) if a[:2] == ('S', ('B',)))
    counts = (len(menu(root)), len(menu(step(root, ta))), len(menu(step(root, sb_action))))
    forward = Q(1, counts[0])*(1+f[0])*Q(1, counts[1])*(1-f[0])
    reverse = Q(1, counts[0])*(1-f[0])*Q(1, counts[2])*(1+f[0])
    check('normalized_charge_profile_fails_native_order_square',
          counts == (5, 4, 7) and (forward, reverse) == (Q(3, 80), Q(3, 140)))

    # Centered two-input interaction: unary terms cannot cancel this sector.
    g = [Q(1)]+[Q(-1, 8)]*8
    interaction = {(i, j): g[i]*g[j] for i, j in product(range(9), repeat=2)}
    check('pair_interaction_has_zero_unary_marginals', all(
        sum(interaction[i, j] for j in range(9)) == 0 for i in range(9))
        and any(value != 0 for value in interaction.values()))
    ki = {key: 1+value/4 for key, value in interaction.items()}
    fusion = {key: 1-value/2 for key, value in interaction.items()}
    check('native_Ki_F_row_interaction_balance', all(
        4*Q(7, 40)+Q(1, 5)*ki[key]+Q(1, 10)*fusion[key] == 1
        and min(ki[key], fusion[key]) > 0 for key in interaction))
    check('wrong_Ki_F_ratio_breaks_all_input_normalization', any(
        4*Q(7, 40)+Q(3, 20)*ki[key]+Q(3, 20)*fusion[key] != 1 for key in interaction))

    # Correlated classical central tables show square factors need not be
    # the same for all alternatives against a fixed spectator.
    joint = {(0, 0): Q(5, 16), (0, 1): Q(3, 16),
             (1, 0): Q(3, 16), (1, 1): Q(5, 16)}
    # Fair interleaving: each initial marked option has weight 1/4;
    # after one sector acts, only the other sector remains in this control.
    marg_a = {i: sum(joint[i, j] for j in (0, 1)) for i in (0, 1)}
    marg_b = {j: sum(joint[i, j] for i in (0, 1)) for j in (0, 1)}
    factors = [joint[a_out, 0]/marg_a[a_out]/(marg_b[0]/2) for a_out in (0, 1)]
    check('pair_rescaling_does_not_imply_common_spectator_odds', factors == [Q(5, 2), Q(3, 2)])
    check('correlated_control_is_order_consistent', all(
        (marg_a[i]/2)*(joint[i, j]/marg_a[i]) ==
        (marg_b[j]/2)*(joint[i, j]/marg_b[j]) == joint[i, j]/2
        for i, j in joint) and sum(joint.values()) == 1)

    sources = ['selection_backaction_classification.md', 'full_archive_cylinder_extension_theorem.md',
               'full_archive_isolated_spectator_theorem.md', 'support_split_occurrence_normalization_gate.py']
    result = {'status': 'joint-equation normal form; uncoupled existence; coupled classification remains open',
              'checks': checks, 'all_checks_pass': all(checks.values()),
              'finite_scalar_rows': rows, 'finite_scalar_squares': squares,
              'charge_profile_assignments': profile_rows,
              'rejected_profile_square': [str(forward), str(reverse)],
              'unequal_spectator_factors': list(map(str, factors)),
              'source_sha256': {s: hashlib.sha256((HERE/s).read_bytes()).hexdigest() for s in sources},
              'limits': ['No state-sensitive all-depth local instrument family is constructed.',
                         'CP-map equality is not an amplitude-phase covariance theorem.',
                         'The correlated two-sector control is not the full native growth graph.',
                         'Finite scalar boundary checks do not select an infinite boundary law.']}
    (HERE/'support_joint_instrument_normal_form.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
