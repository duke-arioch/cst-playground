"""Capacity consequences of the existing supplied-boundary matching law.

Not a new dynamics, seed construction, or universal obstruction theorem.
Run from the repository root with Python; emits an exact JSON audit.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import support_joint_pending_contact as pending

HERE = Path(__file__).resolve().parent
birth, cp = pending.birth, pending.cp


def perfect_matchings(names):
    if not names:
        yield ()
        return
    a, *rest = names
    for b in rest:
        for tail in perfect_matchings(tuple(n for n in rest if n != b)):
            yield pending.canonical_matching(((a, b),) + tail)


def maximum_complete_matchings(names):
    if len(names) % 2 == 0:
        return tuple(perfect_matchings(names))
    return tuple(m for a in names for m in perfect_matchings(tuple(n for n in names if n != a)))


def boundary(n, budgets=None):
    names = tuple(chr(65 + i) for i in range(n))
    st = ((0,) + (1,) * n, tuple((a, i + 1) for i, a in enumerate(names)))
    budgets = budgets or (Q(1, n),) * n
    cs = birth.canonical([((a,), m) for a, m in zip(names, budgets)])
    birth.validate(st, cs)
    return names, st, cs


def marginals(post):
    out = Counter()
    for matching, weight in post.items():
        for edge in matching:
            out[edge] += weight
    return dict(out)


def contact_weight(st, rr, edge):
    return sum(rr[cp.pick(st, kind, edge)][0] for kind in ('Ki', 'F'))


def square(st, cs, post, p, specifications):
    acts = [cp.pick(st, kind, names) for kind, names in specifications]
    ends = []
    for a, b in (acts, acts[::-1]):
        w1, c1, p1 = pending.row(st, cs, post, p)[a]
        s1 = cp.step(st, a)
        w2, c2, p2 = pending.row(s1, c1, p1, p)[b]
        ends.append((w1 * w2, c2, p2, cp.step(s1, b)))
    assert ends[0][:3] == ends[1][:3] and ends[0][0] > 0
    n = len(st[0])
    rename = dict(enumerate(range(n + 2)))
    rename[n], rename[n + 1] = n + 1, n
    assert cp.shape(ends[0][3]) == cp.shape(ends[1][3], rename)
    return str(ends[0][0])


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name

    previous = json.loads((HERE / 'support_joint_pending_contact.json').read_text(encoding='utf-8'))
    check('pending_certificate_and_direct_sources_preserved', previous['all_checks_pass'] and all(
        hashlib.sha256((HERE / f).read_bytes()).hexdigest() == h
        for f, h in previous['source_sha256'].items()))
    cp.local_audit()
    check('native_column_audit_rerun', all(cp.checks.values()))
    check('pair_sector_effect_identity_on_all_81_columns', all(
        Q(2, 3) * cp.profile('Ki', qs, True) + Q(1, 3) * cp.profile('F', qs, True) == 1
        for qs in product(range(9), repeat=2)))

    p = Q(1, 2)  # Diagnostic control, not a selected physical parameter.
    complete, squares, counts = [], {}, Counter()
    for n in range(2, 9):
        names, st, cs = boundary(n)
        mm = maximum_complete_matchings(names)
        post = {m: Q(1, len(mm)) for m in mm}
        check(f'K{n}_distinct_maximum_matchings', len(post) == len(mm) and all(len(m) == n // 2 for m in mm))
        x = marginals(post)
        target_x = Q(n // 2, n * (n - 1) // 2)
        rr = pending.row(st, cs, post, p)
        target_q = 2 * p * target_x / n
        target_s = (1 - p * Q(2 * (n // 2), n)) / n
        check(f'K{n}_exact_marginal_and_native_row_formulas',
              len(x) == n * (n - 1) // 2 and all(v == target_x for v in x.values()) and
              all(contact_weight(st, rr, edge) == target_q for edge in x) and
              all(rr[cp.pick(st, 'S', (a,))][0] == target_s for a in names) and
              sum(w for w, _, _ in rr.values()) == 1)
        check(f'K{n}_every_subset_capacity', all(
            sum(v for edge, v in x.items() if set(edge) <= set(subset)) <= len(subset) // 2
            for k in range(n + 1) for subset in combinations(names, k)))
        specs = [(('S', ('A',)), ('S', ('B',)))]
        if n >= 3:
            specs.append((('Ki', ('A', 'B')), ('S', ('C',))))
        if n >= 4:
            specs.append((('Ki', ('A', 'B')), ('F', ('C', 'D'))))
        squares[str(n)] = [square(st, cs, post, p, spec) for spec in specs]
        if n in (3, 4):
            pending.audit(st, cs, post, p, counts)
        complete.append(dict(N=n, prior_components=len(post), possible_partner_degree=n - 1,
                             edge_marginal=str(target_x), pair_sector_probability=str(target_q),
                             total_contact_probability=str(target_q * len(x)), S_i=str(target_s)))
    check('selected_positive_squares_for_N2_through_N8', sum(map(len, squares.values())) == 18)
    check('complete_native_menu_squares_N3_N4', counts['native_squares'] > 0 and counts['positive_squares'] > 0)

    # A normalized row is not a proof of a compatible continuation law.
    names, st, cs = boundary(3)
    fractional_x = {edge: Q(1, 2) for edge in combinations(names, 2)}
    check('triangle_bad_allocation_passes_vertex_capacities', all(
        sum(x for edge, x in fractional_x.items() if a in edge) == 1 for a in names))
    max_size = max(map(len, pending.matchings(st, cs)))
    check('triangle_bad_allocation_fails_joint_matching_capacity', sum(fractional_x.values()) == Q(3, 2) > max_size == 1)
    check('triangle_bad_allocation_still_has_normalized_row',
          3 * (1 - p) / 3 + sum(2 * p * x / 3 for x in fractional_x.values()) == 1)
    triangle = dict(proposed_edge_marginal='1/2', incident_sum='1', expected_edges='3/2',
                    maximum_edges_in_any_matching=max_size, scalar_row_normalized=True,
                    verdict='No matching prior realizes this row; not a no-go for other classes of law.')

    stars = []
    for n in (3, 4, 8):
        for allocation in ('equal', 'half_at_center'):
            budgets = None if allocation == 'equal' else (Q(1, 2),) + (Q(1, 2 * (n - 1)),) * (n - 1)
            names, st, cs = boundary(n, budgets)
            post = {((names[0], a),): Q(1, n - 1) for a in names[1:]}
            rr = pending.row(st, cs, post, p)
            total = sum(contact_weight(st, rr, edge) for edge in marginals(post))
            expected = 2 * p / n if allocation == 'equal' else p * (Q(1, 2) + Q(1, 2 * (n - 1)))
            check(f'star_{n}_{allocation}_capacity', total == expected)
            stars.append(dict(N=n, allocation=allocation, total_contact_probability=str(total)))

    # Conditionals can change even though independent-order products agree.
    names, st, cs = boundary(4)
    mm = maximum_complete_matchings(names)
    post = {m: Q(1, len(mm)) for m in mm}
    rr = pending.row(st, cs, post, p)
    ab = cp.pick(st, 'Ki', ('A', 'B'))
    w, nc, np = rr[ab]
    ns = cp.step(st, ab)
    before = contact_weight(st, rr, ('C', 'D'))
    after = contact_weight(ns, pending.row(ns, nc, np, p), ('C', 'D'))
    check('conditioning_changes_disjoint_candidate_without_order_defect', before == Q(1, 12) and after == Q(1, 4))

    out = dict(status='Exact capacity audit of an existing finite-boundary construction; no new law',
               all_checks_pass=all(checks.values()), checks=checks, p_control=str(p),
               complete_graphs=complete, selected_square_products=squares, full_menu_counts=dict(counts),
               triangle_countercontrol=triangle, stars=stars,
               K4_conditioning=dict(CD_sector_before=str(before), CD_sector_after_Ki_AB=str(after)),
               analytic_claims={
                   'marginals': 'S_i=m_i(1-p sum_j x_ij); q_ij=p(m_i+m_j)x_ij',
                   'subset_necessity': 'sum_{ij internal to U} x_ij <= floor(|U|/2)',
                   'equal_budget_general_graph': 'P(contact)=2p E|M|/N <= 2p nu(G)/N',
                   'complete_graph_all_finite_N': 'x_ij=floor(N/2)/choose(N,2)>0; degree=N-1',
                   'lifetime_capacity': 'Initial pending edges are only deleted; at most floor(N/2) cross contacts'},
               scope=['Same common physical event maps and posterior rule as the prior certificate.',
                      'General N statements follow by counting and the inherited mixture proof, not enumeration.',
                      'Supplied boundary, compatible singleton owners, positive budgets, supplied prior and 0<p<1.',
                      'Possible alternatives are not simultaneous contacts or recurrent partners.',
                      'No group-size cutoff, emergent cohesion, physical pressure, geometry, or observer protocol derived.',
                      'Matching-capacity obstruction is representation-specific, not universal quantum inconsistency.',
                      'No changes to the atomic runnable baseline; no seed-to-boundary probability assigned.'],
               source_sha256={f: hashlib.sha256((HERE / f).read_bytes()).hexdigest() for f in (
                   'support_relational_contact_capacity.py', 'support_joint_pending_contact.py',
                   'support_joint_pending_contact.json', 'support_generative_context_fission.py')})
    (HERE / 'support_relational_contact_capacity.json').write_text(json.dumps(out, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
