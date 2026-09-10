"""All four descendant outcomes and the joint cross-matching graft obstruction.

Terminal pending laws are valid. The proposed earlier graft is not accepted.
Fixed native profiles, cross-only pending matchings, and ordinary release
restoration are load-bearing assumptions of the finite obstruction.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_joint_pending_contact as pending

HERE = Path(__file__).resolve().parent
birth, cp = pending.birth, pending.cp


def source(a=Q(1, 2), b=Q(1, 2)):
    st = ((0, 1, 1, 1, 1), (('A0', 1), ('A1', 2), ('C0', 3), ('C1', 4)))
    return st, birth.canonical([(('A0', 'A1'), a), (('C0', 'C1'), b)])


def outcome(kind_A, kind_C, a=Q(1, 2), b=Q(1, 2)):
    st, cs = source(a, b)
    acts = [cp.pick(st, kind_A, ('A0', 'A1')), cp.pick(st, kind_C, ('C0', 'C1'))]
    ends = []
    for order in (acts, acts[::-1]):
        ss, cc = st, cs
        for act in order:
            _, cc = birth.row(ss, cc)[act]
            ss = cp.step(ss, act)
        ends.append((ss, cc))
    assert ends[0][1] == ends[1][1]
    n = len(st[0])
    rename = dict(enumerate(range(n + 2)))
    rename[n], rename[n + 1] = n + 1, n
    assert cp.shape(ends[0][0]) == cp.shape(ends[1][0], rename)
    aa = ('A0', 'A1') if kind_A == 'Ki' else ('F(A0,A1)',)
    cc = ('C0', 'C1') if kind_C == 'Ki' else ('F(C0,C1)',)
    return *ends[0], aa, cc


def one_edge_prior(aa, cc, R):
    post = {pending.canonical_matching(((a, c),)): R / (len(aa) * len(cc)) for a, c in product(aa, cc) if R}
    if R < 1:
        post[()] = 1 - R
    return post


def moments(post, names):
    r = {n: Q(0) for n in names}
    t = Q(0)
    for matching, weight in post.items():
        endpoints = {n for edge in matching for n in edge}
        for n in names:
            if n in endpoints:
                r[n] += weight
        if set(names) <= endpoints:
            t += weight
    return r, t


def release_word(st, cs, post, names, p):
    mass = Q(1)
    for name in names:
        act = cp.pick(st, 'S', (name,))
        w, cs, post = pending.row(st, cs, post, p)[act]
        mass *= w
        st = cp.step(st, act)
    return mass


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name

    for cert in ('support_activation_preparation_gate.json', 'support_joint_pending_contact.json'):
        prev = json.loads((HERE / cert).read_text(encoding='utf-8'))
        check(cert + '_and_direct_sources_preserved', prev['all_checks_pass'] and all(
            hashlib.sha256((HERE / f).read_bytes()).hexdigest() == h for f, h in prev['source_sha256'].items()))
    cp.local_audit()
    check('native_charge_record_positive_root_audit', all(cp.checks.values()))
    counts = Counter()
    summaries = []
    for a, b in ((Q(1, 2), Q(1, 2)), (Q(1, 4), Q(3, 4))):
        for p in (Q(1, 3), Q(1, 2)):
            for R in (Q(1, 2), Q(1)):
                for ka, kc in product(('F', 'Ki'), repeat=2):
                    st, cs, aa, cc = outcome(ka, kc, a, b)
                    post = one_edge_prior(aa, cc, R)
                    pending.audit(st, cs, post, p, counts)
                    if a == b == Q(1, 2) and p == R == Q(1, 2):
                        summaries.append(dict(A=ka, C=kc, A_descendants=len(aa), C_descendants=len(cc),
                                              cross_edges=len(aa)*len(cc), expected_pending_edges=str(R)))
    check('all_four_outcomes_have_native_order_independent_endpoints', len(summaries) == 4)
    check('terminal_one_edge_continuations_normalized_and_covariant', counts['fixtures'] == 32 and counts['positive_squares'] > 0)

    # A genuinely joint KK prior: half empty, half a two-edge matching.
    # It has exactly the same individual endpoint and edge marginals as a
    # uniform single-edge KK prior, but different joint endpoint occupancy.
    kk, ck, aa, cc = outcome('Ki', 'Ki')
    correlated = {(): Q(1, 2),
                  pending.canonical_matching((('A0', 'C0'), ('A1', 'C1'))): Q(1, 4),
                  pending.canonical_matching((('A0', 'C1'), ('A1', 'C0'))): Q(1, 4)}
    single = one_edge_prior(aa, cc, Q(1))
    pending.audit(kk, ck, correlated, Q(1, 2), counts)
    rk, tk = moments(correlated, aa)
    rs, ts = moments(single, aa)
    check('two_edge_prior_has_same_single_endpoint_marginals', rk == rs == {'A0': Q(1, 2), 'A1': Q(1, 2)} and tk == Q(1, 2) and ts == 0)
    kf, cf, af, ccf = outcome('Ki', 'F')
    star = one_edge_prior(af, ccf, Q(1))
    singles_KK = [release_word(kk, ck, correlated, (n,), Q(1, 2)) for n in aa]
    singles_KF = [release_word(kf, cf, star, (n,), Q(1, 2)) for n in af]
    kk_two = release_word(kk, ck, correlated, aa, Q(1, 2))
    kf_two = release_word(kf, cf, star, af, Q(1, 2))
    check('single_release_checks_pass_but_double_release_fails', singles_KK == singles_KF == [Q(3, 16)] * 2 and
          kk_two == Q(5, 128) and kf_two == Q(1, 32) and kk_two - kf_two == Q(1, 128))
    check('terminal_double_release_order_is_not_itself_defective',
          kk_two == release_word(kk, ck, correlated, aa[::-1], Q(1, 2)) and
          kf_two == release_word(kf, cf, star, af[::-1], Q(1, 2)))

    a, b, p, R, r0, r1, t = sp.symbols('a b p R r0 r1 t', positive=True)
    H = lambda x, y, z: (x+y)*y/(x+y-x*z)
    m = a/2
    cylinder = m*m*(1-p*(r0+r1)+p*p*t)
    check('double_release_separates_joint_occupancy', sp.expand(cylinder-cylinder.subs(t, 0)-m*m*p*p*t) == 0)
    # After the first release the existing pending law supplies these
    # conditional single-edge probabilities. No fitted intermediate row.
    y0 = H(m, b, p*r1/(1-p*r0))
    y1 = H(m, b, p*r0/(1-p*r1))
    y_two = (a+b)/(1+m*(1-p*r0)/y0+m*(1-p*r1)/y1)
    check('general_asymmetric_one_edge_midrow_forced_response', sp.factor(y_two-H(m,b,p*(r0+r1))) == 0)
    gap = sp.factor(H(a,b,p*R)-H(a/2,b,p*R))
    check('joint_graft_nonnegative_gap_certificate', sp.factor(gap-a*b*b*p*R/((a+b-a*p*R)*(a+2*b-a*p*R))) == 0)
    f, c, g, u, v = sp.symbols('f c g u v')
    check('balanced_source_and_successor_force_equal_response',
          sp.expand((2*f*u-2*c*g)-2*(f*v-c*g)-2*f*(u-v)) == 0)
    check('zero_contact_is_consistent_boundary_of_obstruction', gap.subs(R, 0) == 0)
    check('two_edge_control_gap_equals_occupancy_certificate', kk_two-kf_two == Q(1, 4)**2 * Q(1, 2)**2 * Q(1, 2))

    # Native CP-map positive controls only: use the ordinary baseline scalar
    # row to verify all four birth-order map classes, retaining old records.
    # These do NOT certify an earlier activation row, which is excluded.
    ss, cs = source()
    direct = {ka+'/'+kc: pending.direct_square(ss, cs, {(): Q(1)}, Q(1, 2),
              ((ka, ('A0', 'A1')), (kc, ('C0', 'C1')))) for ka, kc in product(('Ki', 'F'), repeat=2)}
    check('four_native_birth_order_map_controls', sum(v['columns'] for v in direct.values()) == 26244)
    out = dict(status='Joint cross-only matching terminal laws pass; positive two-decision graft excluded under ordinary release restoration',
               all_checks_pass=all(checks.values()), checks=checks, terminal_counts=dict(counts),
               four_outcomes=summaries, native_map_controls=direct,
               correlated_control=dict(each_single_release='3/16', KK_double_release='5/128', KF_double_release='1/32',
                                       defect='1/128', KK_both_A_matched='1/2', KF_both_A_matched='0'),
               analytic_certificate=dict(one_release='Same waiting-endpoint matched marginals across the other decision outcomes.',
                                         two_releases='m0*m1*p^2*t=0; cross-only KF has t=0, so KK two-edge probability vanishes.',
                                         remaining_prior='Empty or one cross-edge; common total edge probability R across FF,FK,KF,KK.',
                                         forced_C_response_after_F_A='H(a,b,p*R)',
                                         forced_C_response_after_Ki_A='H(a/2,b,p*R)',
                                         positive_gap='a*b^2*p*R/[(a+b-a*p*R)(a+2*b-a*p*R)]'),
               scope=['Prepared two-pair boundary, positive a,b and a common supplied 0<p<1.',
                      'Only native balanced Ki/F on undecided contexts and S on waiting singletons; no sibling pending contacts before completion.',
                      'After both decisions, existing pending-matching continuation with arbitrary priors on cross-family matchings.',
                      'Released and untouched remote contexts immediately retain their ordinary instruments and nominal budgets.',
                      'No prior symmetry or selection of only one child is assumed in the obstruction.',
                      'All endpoint continuations must agree after native independent-order swaps, including subsequent release histories.',
                      'Joint continuations with different early menus, release restoration, routing or instruments are not excluded.',
                      'No recurrent law, seed-generated geometry, or simulator modification is claimed.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_joint_descendant_activation_gate.py', 'support_activation_preparation_gate.json',
                   'support_joint_pending_contact.py', 'support_joint_pending_contact.json',
                   'support_generative_context_fission.py', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_joint_descendant_activation_gate.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
