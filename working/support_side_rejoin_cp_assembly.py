"""Exact conditional CP assembly on the existing one-side-rejoin scalar law.

Positive-root sparse Kraus columns certify maps, not merely effects. No
parameter fitting, source-law mutation, hidden reset or depth extrapolation.
"""
from collections import Counter, deque
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import math

import support_rejoin_original_boundary as scalar
from support_split_occurrence_normalization_gate import menu, step, pick, shape

HERE = Path(__file__).resolve().parent
G = tuple(product(range(3), repeat=2))
EPS = Q(1, 4)
R = Q(2)
g = (Q(1),) + (Q(-1, 8),)*8
checks = {}


def check(name, value):
    checks[name] = bool(value)
    assert value, name


def add(a, b):
    return G.index(tuple((x+y) % 3 for x, y in zip(G[a], G[b])))


def neg(a):
    return G.index(tuple(-x % 3 for x in G[a]))


def protected(action):
    # Owner versions, not persistent token names and not current front size.
    return action[0] in ('Ki', 'F') and action[1:] == (('A', 'B'), (1, 2))


def profile(kind, q, active=False, eps=EPS):
    if not active:
        return Q(1)
    return 1 + (eps if kind == 'Ki' else -R*eps)*g[q[0]]*g[q[1]]


@lru_cache(None)
def native(kind, q):
    """(fresh edge charges, live output charges, amplitude squared).

    All actual amplitudes are the POSITIVE square roots of these rationals.
    Edge slots follow consumed distinct owners (one slot for co-owned Kc).
    """
    if kind == 'T':
        return ((q, q, Q(1)),)
    if kind == 'S':
        return tuple((q, (a, add(q[0], neg(a))), Q(1, 9)) for a in range(9))
    if kind == 'F':
        return ((q, (add(*q),), Q(1)),)
    if kind == 'Ki':
        return ((q, q, Q(1)),)
    assert kind == 'Kc'
    return (((add(*q),), q, Q(1)),)


@lru_cache(None)
def local_shape(kind, active):
    n = 1 if kind in ('T', 'S') else 2
    return tuple(tuple((edges, outputs, weight*profile(kind, q, active))
                       for edges, outputs, weight in native(kind, q))
                 for q in product(range(9), repeat=n))


def local_audit():
    counts = Counter()
    for kind in ('T', 'S', 'Kc', 'Ki', 'F'):
        n = 1 if kind in ('T', 'S') else 2
        support = set()
        for q in product(range(9), repeat=n):
            col = native(kind, q)
            assert sum(w for _, _, w in col) == 1
            keys = {(e, o) for e, o, _ in col}
            assert len(keys) == len(col) and not (support & keys)
            support |= keys
            for edges, out, w in col:
                # Exact independent parent/newborn character identities.
                assert edges == ((add(*q),) if kind == 'Kc' else q)
                total = 0
                for x in out:
                    total = add(total, x)
                incoming = q[0] if n == 1 else add(*q)
                assert total == incoming and w > 0
                counts['native_nonzero_entries'] += 1
            counts['native_input_columns'] += 1
        for active in ((False, True) if kind in ('Ki', 'F') else (False,)):
            table = local_shape(kind, active)
            trace = 0
            for q, col in zip(product(range(9), repeat=n), table):
                effect = sum(w for _, _, w in col)
                assert effect == profile(kind, q, active) > 0
                trace += effect
            assert trace == 9**n
    check('native_full_column_orthogonality_and_norm', counts['native_input_columns'] == 261)
    check('independent_vertex_character_matching', True)
    check('filtered_shapes_have_unit_normalized_effect_trace', True)
    check('interaction_has_zero_one_input_marginals', sum(g) == 0 and any(g))
    check('strict_profile_positivity', min(profile(k, q, True)
          for k in ('Ki', 'F') for q in product(range(9), repeat=2)) > 0)
    return counts


def interface_audit(law):
    counts = Counter()
    seen = {scalar.interface_key(scalar.BASE, scalar.INITIAL)}
    todo = deque([(scalar.BASE, scalar.INITIAL)])
    while todo:
        state, data = todo.popleft()
        row = law.row(state, data)
        counts['interface_rows'] += 1
        active = [a for a in row if protected(a)]
        assert bool(active) == (data[0] == 'D')
        pairs = {}
        for a in row:
            if a[0] in ('Ki', 'F'):
                pairs.setdefault(a[1:], set()).add(a[0])
        for pair, kinds in pairs.items():
            if len(kinds) == 2:
                assert pair == (('A', 'B'), (1, 2)) and data[0] == 'D'
                counts['two_supported_signatures_on_same_pair'] += 1
            else:
                counts['one_sided_distinct_parent_pair_contexts'] += 1
        if active:
            k, f = [pick(state, kind, ('A', 'B')) for kind in ('Ki', 'F')]
            sk, sf = row[k][0], row[f][0]
            assert sk == R*sf
            other = sum(p for a, (p, _) in row.items() if a not in (k, f))
            # Conditional sector probabilities are constant on the stopped
            # D process; absorption is inherited from its transient blocks.
            assert sk+other*R/(1+R) == R/(1+R)
            assert sf+other/(1+R) == 1/(1+R)
            for q in product(range(9), repeat=2):
                ek, ef = sk*profile('Ki', q, True), sf*profile('F', q, True)
                assert other+ek+ef == 1 and 0 < ek <= 1 and 0 < ef <= 1
                counts['protected_charge_rows'] += 1
            counts['protected_contexts'] += 1
            counts['protected_grafted_contexts'] += data[5] is not None
        # Other input charges factor as identity; no 9^width state sampling.
        for a, b in combinations(menu(state), 2):
            if set(a[1]) & set(b[1]):
                continue
            factors = []
            for x, y in ((a, b), (b, a)):
                if x not in row:
                    factors.append((Q(0), None)); continue
                sx, dx = row[x]; xx = step(state, x)
                sy, dy = law.row(xx, dx).get(y, (Q(0), None))
                if sy:
                    # Full fixed-phase Kraus-column descriptors, not effects.
                    assert protected(y) == (dy is not None and protected(pick(xx, y[0], y[1])))
                    assert local_shape(y[0], protected(y)) == local_shape(y[0], protected(pick(xx, y[0], y[1])))
                factors.append((sx*sy, dy))
            assert factors[0][0] == factors[1][0]
            if factors[0][0]:
                assert factors[0][1] == factors[1][1]
                # Named local maps act on disjoint factors, incl. shared-owner
                # cases. Their tensor products therefore agree on matrix units.
                counts['positive_factorized_CP_squares'] += 1
                if protected(a) or protected(b):
                    counts['charged_spectator_CP_squares'] += 1
                    counts['charged_grafted_CP_squares'] += data[5] is not None
            else:
                counts['zero_CP_squares'] += 1
            n = len(state[0]); rename = dict(enumerate(range(n+2)))
            rename[n], rename[n+1] = n+1, n
            assert shape(step(step(state, a), b)) == shape(step(step(state, b), a), rename)
            counts['native_CP_squares'] += 1
        for a, (_, da) in row.items():
            xx = step(state, a); key = scalar.interface_key(xx, da)
            if key not in seen:
                seen.add(key); todo.append((xx, da))
    check('all_reachable_operator_rows_complete', counts['interface_rows'] == 369)
    check('native_CP_squares_including_legal_zeros', counts['native_CP_squares'] == 24103)
    check('nonvacuous_charged_spectator_squares', counts['charged_spectator_CP_squares'] > 0)
    check('charged_grafted_spectator_squares', counts['charged_grafted_CP_squares'] > 0)
    check('constant_stopped_sector_harmonics', counts['protected_contexts'] == 20)
    check('only_original_pair_has_both_supported_Ki_and_F', counts['two_supported_signatures_on_same_pair'] == 20
          and counts['one_sided_distinct_parent_pair_contexts'] > 0)
    return counts


def evolve_column(law, state, data, action, vector, tag):
    """Sequential named-resource columns. Values are positive amplitude squares.

    Disjoint local isometries below have no colliding output paths, checked
    explicitly; hence no interference terms are lost by this representation.
    """
    s, nd = law.row(state, data)[action]
    kind, names, owners = action
    result = {}
    for (live_tuple, archive), mass in vector.items():
        live = dict(live_tuple); q = tuple(live[t] for t in names)
        for edges, out, v2 in native(kind, q):
            outputs = (tuple('S'+str(i)+'('+names[0]+')' for i in range(2)) if kind == 'S'
                       else ('F('+','.join(names)+')',) if kind == 'F' else names)
            nxt = {t: c for t, c in live.items() if t not in names}
            nxt.update(zip(outputs, out))
            es = tuple((tag, owner, charge) for owner, charge in zip(dict.fromkeys(owners), edges))
            key = tuple(sorted(nxt.items())), tuple(sorted(archive+es))
            assert key not in result
            result[key] = mass*s*profile(kind, q, protected(action))*v2
    return step(state, action), nd, result


def direct_square(law, word, pair):
    _, state, data, _ = law.run(word)
    a, b = [pick(state, k, tuple(sorted(names))) for k, names in pair]
    assert not set(a[1]) & set(b[1])
    varying = tuple(sorted(set(a[1]+b[1])))
    columns = entries = 0
    for qs in product(range(9), repeat=len(varying)):
        live = {t: 0 for t, _ in state[1]}; live.update(zip(varying, qs))
        v = {(tuple(sorted(live.items())), (('old-record', -1, 0),)): Q(1)}
        x, dx, vx = evolve_column(law, state, data, a, v, 'a')
        _, _, ab = evolve_column(law, x, dx, b, vx, 'b')
        x, dx, vx = evolve_column(law, state, data, b, v, 'b')
        _, _, ba = evolve_column(law, x, dx, a, vx, 'a')
        assert ab == ba
        assert all(('old-record', -1, 0) in key[1] for key in ab)
        columns += 1; entries += len(ab)
    return {'columns': columns, 'nonzero_entries': entries}


def controls(law):
    row = law.row(scalar.BASE, scalar.INITIAL)
    ki, fusion = [pick(scalar.BASE, k, ('A', 'B')) for k in ('Ki', 'F')]
    sk, sf = row[ki][0], row[fusion][0]
    means = {'trivial_neutral': Q(1), 'uniform_neutral': sum(g[q]*g[neg(q)] for q in range(9))/9}
    result = {}
    for name, m in means.items():
        fk, ff = 1+EPS*m, 1-R*EPS*m
        result[name] = {'M_mean': str(m), 'next_Ki': str(sk*fk), 'next_F': str(sf*ff),
                        'eventual_Ki': str(R/(1+R)*fk), 'eventual_F': str(ff/(1+R)),
                        'next_Ki_over_F': str(sk*fk/(sf*ff))}
        assert R/(1+R)*fk+ff/(1+R) == 1
    check('neutral_preparation_changes_structural_event_selection', means == {'trivial_neutral': Q(1), 'uniform_neutral': Q(1, 8)})
    check('eventual_pair_choice_contrast', Q(result['trivial_neutral']['eventual_Ki'])-Q(result['uniform_neutral']['eventual_Ki']) == Q(7, 48))
    # Boundary filter B_b=sqrt(pi_b F_b); no new charge or profile fitted.
    for q in product(range(9), repeat=2):
        assert R/(1+R)*profile('Ki', q, True)+profile('F', q, True)/(1+R) == 1
    check('complete_boundary_filter_identity', True)
    # A full-system neutral preparation uses old arm Fourier charges (q,-q)
    # and live charges (q,-q), with neutral root and independent C=0.
    check('neutral_boundary_preparations_match_vertex_gauges', all(add(q, neg(q)) == 0 for q in range(9)))
    check('no_immediate_phase_signal_from_equal_populations', all(
        profile(k, (q, neg(q)), True) == local_shape(k, True)[9*q+neg(q)][0][2]
        for k in ('Ki', 'F') for q in range(9)))
    # Actual Ki/T_C sequential Kraus columns on two different inputs. Flip
    # Ki's phase on q_A=0 ONLY after T_C. Diagonal matrix-unit images stay
    # identical; an off-diagonal matrix-unit image must change sign.
    tc = pick(scalar.BASE, 'T', ('C',))
    paths = []
    for qa in (0, 1):
        v = {((('A', qa), ('B', 0), ('C', 0)), ()): Q(1)}
        x, dx, vx = evolve_column(law, scalar.BASE, scalar.INITIAL, ki, v, 'k')
        _, _, forward = evolve_column(law, x, dx, tc, vx, 't')
        x, dx, vx = evolve_column(law, scalar.BASE, scalar.INITIAL, tc, v, 't')
        _, _, reverse = evolve_column(law, x, dx, ki, vx, 'k')
        assert forward == reverse
        paths.append((forward, reverse, -1 if qa == 0 else 1))
    def matrix_unit(left, right, sign=1):
        return {(a, b): (sign, x*y) for a, x in left.items() for b, y in right.items()}
    assert all(matrix_unit(f, f) == matrix_unit(v, v, sign*sign) for f, v, sign in paths)
    untwisted = matrix_unit(paths[0][0], paths[1][0])
    twisted = matrix_unit(paths[0][1], paths[1][1], paths[0][2]*paths[1][2])
    check('phase_twist_same_effect_but_distinct_CP_map', untwisted != twisted and
          all(untwisted[k][1] == twisted[k][1] > 0 for k in untwisted))
    # Deliberately mismatching F leaves a trace-balanced scalar row, not an
    # operator-balanced row: at M=1 residual is nonzero.
    wrong_residual = sk*EPS-sf*(R*EPS+Q(1, 16))
    check('wrong_profile_ratio_rejected', wrong_residual == -sf/16 != 0)
    check('zero_coupling_recovers_uncoupled_baseline', all(profile(k, q, True, Q(0)) == 1 for k in ('Ki', 'F') for q in product(range(9), repeat=2)))
    # Exact first-event conditional-law/boundary-filter factorization.
    for q in product(range(9), repeat=2):
        for a, (s, _) in row.items():
            branches = ('Ki', 'F') if not protected(a) else (a[0],)
            reconstructed = Q(0)
            for b in branches:
                pi = R/(1+R) if b == 'Ki' else 1/(1+R)
                conditional = s if not protected(a) else s/pi
                reconstructed += pi*profile(b, q, True)*conditional
            assert reconstructed == s*profile(a[0], tuple(q), protected(a))
    check('boundary_factorization_all_first_row_inputs', True)
    # Do NOT upgrade post-choice factorization to equality at earlier cuts.
    # On a neutral full-archive superposition, an unread early boundary filter
    # multiplies one off-diagonal by c<1, whereas no event yet is identity.
    q0, q1 = (0, 0), (1, neg(1))
    bk = [R/(1+R)*profile('Ki', q, True) for q in (q0, q1)]
    bf = [profile('F', q, True)/(1+R) for q in (q0, q1)]
    determinant_test = bk[0]*bf[1]-bk[1]*bf[0]
    assert bk[0]+bf[0] == bk[1]+bf[1] == 1
    # Positive normalized square-root vectors are non-collinear, so strict
    # Cauchy-Schwarz proves c<1 exactly, without comparing rounded roots.
    check('early_boundary_filter_is_not_identity_channel', determinant_test == Q(21, 128) != 0)
    overlap = math.sqrt(float(bk[0]*bk[1]))+math.sqrt(float(bf[0]*bf[1]))
    return {'states': result, 'eventual_Ki_gap': '7/48',
            'wrong_profile_row_residual': str(wrong_residual),
            'phase_twist_offdiagonal_entries_rejected': len(untwisted),
            'boundary_early_cut': {'noncollinearity_witness': str(determinant_test),
                                   'offdiagonal_multiplier_approx': overlap,
                                   'exact_multiplier': '(sqrt(1285)+sqrt(127))/48',
                                   'all_cut_channel_equivalence': False}}


def geometry_control(law):
    # Unmarked new-event order relative to the unchanged four-node BASE:
    # one root above old A/B (not C), with two incomparable successors.
    # No token names or operation labels enter this endpoint predicate.
    n = len(scalar.BASE[0])
    todo = [(scalar.BASE, scalar.INITIAL, Q(1), None, ())]
    ends = []
    for _ in range(3):
        nxt = []
        for state, data, mass, chosen, word in todo:
            for a, (s, nd) in law.row(state, data).items():
                b = a[0] if protected(a) else chosen
                assert not (protected(a) and chosen is not None)
                nxt.append((step(state, a), nd, mass*s, b, word+(a,)))
        todo = nxt
    branch_counts = Counter(); geometries = []
    for state, data, mass, chosen, word in todo:
        p = state[0]
        hit = (p[n] == 7 and bool(p[n+1] & (1 << n)) and bool(p[n+2] & (1 << n))
               and not (p[n+2] & (1 << (n+1))))
        if hit:
            assert chosen == 'Ki'
            branch_counts[word[0][0]] += 1
            geometries.append(mass)
        ends.append((mass, chosen, hit))
    values = {}
    for name, mean in (('trivial_neutral', Q(1)), ('uniform_neutral', Q(1, 8))):
        total = fork = Q(0)
        for mass, chosen, hit in ends:
            f = 1+(EPS if chosen == 'Ki' else -R*EPS)*mean if chosen is not None else Q(1)
            total += mass*f
            if hit:
                fork += mass*f
        assert total == 1
        values[name] = fork
    ki = pick(scalar.BASE, 'Ki', ('A', 'B'))
    sk = law.row(scalar.BASE, scalar.INITIAL)[ki][0]
    check('complete_three_birth_quantum_history_totals', len(ends) > len(geometries))
    check('relative_boundary_unmarked_fork_has_only_two_Ki_histories', branch_counts == {'Ki': 2})
    check('unmarked_fork_state_response', sum(geometries) == sk*Q(6, 361)
          and values['trivial_neutral']-values['uniform_neutral'] == sk*Q(21, 5776) > 0)
    return {'all_supported_three_birth_histories': len(ends), 'fork_histories': len(geometries),
            'fork_probabilities': {k: str(v) for k, v in values.items()},
            'fork_probability_gap': str(values['trivial_neutral']-values['uniform_neutral']),
            'gap_approx': float(values['trivial_neutral']-values['uniform_neutral']),
            'scope': 'unmarked new-event fork relative to fixed BASE, not boundary-free geometry or continuum'}


def main():
    cert = json.loads((HERE/'support_rejoin_original_boundary.json').read_text())
    check('upstream_scalar_certificate_passes', cert['all_checks_pass'])
    check('all_nine_scalar_source_hashes_match', all(hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in cert['source_sha256'].items()))
    lc = local_audit()
    print('Local full-column, effect and character checks pass.', flush=True)
    law = scalar.Law(r=R)
    counts = interface_audit(law)
    print('Complete native interface and CP-factor squares pass.', flush=True)
    direct = {
        'Ki_with_actual_S_C': direct_square(law, (), (('Ki', ('A', 'B')), ('S', ('C',)))),
        'F_with_actual_S_C': direct_square(law, (), (('F', ('A', 'B')), ('S', ('C',)))),
        'Ki_with_grafted_side_transport': direct_square(law, (('S', ('C',)), ('S', ('S0(C)',))),
            (('Ki', ('A', 'B')), ('T', ('S1(S0(C))',)))),
        'Ki_with_outside_Ki': direct_square(law, (('S', ('C',)), ('T', ('S0(C)',)), ('T', ('S1(C)',))),
            (('Ki', ('A', 'B')), ('Ki', ('S0(C)', 'S1(C)')))),
    }
    check('direct_sequential_named_Kraus_columns_agree', all(x['columns'] > 0 for x in direct.values()))
    demo = controls(law)
    geometry = geometry_control(law)
    sources = ['support_side_rejoin_cp_assembly.py', 'support_rejoin_original_boundary.json',
               'joint_instrument_normal_form.md', 'selection_backaction_classification.md',
               'vertex_intertwiner_signature_classification.md']
    result = {'status': 'conditional one-shot charge-sensitive CP assembly; post-choice boundary factorization, not all-cut equivalence',
              'all_checks_pass': all(checks.values()), 'checks': checks, 'local_counts': dict(lc),
              'counts': dict(counts), 'direct_named_column_squares': direct, 'state_controls': demo,
              'relative_boundary_geometry_control': geometry,
              'parameters': {'r': str(R), 'epsilon': str(EPS), 'M': 'g(q)g(r), g(0)=1, g(nonzero)=-1/8'},
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
              'scope': ['one original protected pair, no recurrent or universal coupling',
                        'full-input CP instruments with orthogonal event records, not coherent geometry alternatives',
                        'unchanged supplied scalar law, support and rates',
                        'charged signature alternative, not independent-Haar edge preparation',
                        'positive-root local columns plus factorized full CP square proof; not dense global superoperators',
                        'boundary-filter factorization for resolved post-choice maps and history probabilities, not pre-choice quantum states or arbitrary interventions',
                        'no selected coupling, state, observer trigger, full-support law or QG']}
    assert result['all_checks_pass']
    (HERE/'support_side_rejoin_cp_assembly.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
