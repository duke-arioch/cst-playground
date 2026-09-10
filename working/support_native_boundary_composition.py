"""Exact finite-interface certificates for the native boundary composition theorem.

The native backend is the existing asymmetric C_r law. Abstract matrix
controls are labelled separately; they are not new native physics models.
"""
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

from support_asymmetric_boundary_matching import Law
from support_joint_release_resolvent import M, INITIAL, relation, resolvent, mv
from support_split_occurrence_normalization_gate import ROOT, menu, pick, step, shape
from support_pair_contact_sectors import BASE

HERE = Path(__file__).resolve().parent


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def sub(a, b):
    return [[x-y for x, y in zip(r, s)] for r, s in zip(a, b)]


def transfer(a, b, lam):
    cols = [resolvent(a, lam, col) for col in zip(*b)]
    return [list(row) for row in zip(*cols)]


def rank(a):
    rows = [list(map(Q, row)) for row in a]
    pivot = 0
    for j in range(len(rows[0])):
        found = next((i for i in range(pivot, len(rows)) if rows[i][j]), None)
        if found is None:
            continue
        rows[pivot], rows[found] = rows[found], rows[pivot]
        d = rows[pivot][j]; rows[pivot] = [v/d for v in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot:
                d = rows[i][j]
                rows[i] = [x-d*y for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def module_matrices(law):
    # All matrices are raw, including multiplicities of distinct native
    # actions with the same logical successor. C,I,L,R ordering below.
    lam = law.lam; beta = 1-law.gamma
    ax = [[Q(v) for v in row] for row in (
        (Q(3, 2)+beta, 0, 2, 1),
        (Q(3, 2), 3+beta, 0, 0),
        (0, 1, 2+beta, 0),
        (0, 2, 0, 1+beta))]
    ay = [[Q(v) for v in row] for row in (
        (law.kc_y, 0, law.left_y, 1),
        (law.ki_y, law.left_y+1, 0, 0),
        (0, 1, law.left_y, 0),
        (0, law.left_y, 0, 1))]
    u = [[Q(v) for v in row] for row in ((0, 0, 1, 0), (0, 1, 0, 0),
                                        (0, 0, 1, 0), (0, 1, 0, 0))]
    by = [[law.split*x for x in row] for row in u]
    bw = [[Q(0)]*4]+u
    aw = [[v+Q(i == j) for j, v in enumerate(row)] for i, row in enumerate(M)]
    return ax, ay, by, aw, bw


def native_representatives(law):
    # A finite structural-case audit, NOT an exhaustive full-archive census.
    todo = deque([(BASE, INITIAL)]); reps = {}
    while todo:
        state, data = todo.popleft()
        key = (data[0], relation(state, data))
        if key in reps:
            continue
        reps[key] = (state, data)
        todo.extend((step(state, a), nd) for a, (_, nd) in law.row(state, data).items())
    assert len(reps) == 23
    counts = Counter()
    for state, data in reps.values():
        choices = law.row(state, data)
        for x, y in combinations(menu(state), 2):
            if set(x[1]) & set(y[1]):
                continue
            values, raw_values, ends = [], [], []
            for a, b in ((x, y), (y, x)):
                if a not in choices:
                    values.append(Q(0)); raw_values.append(Q(0)); ends.append(None)
                    continue
                p, nd = choices[a]; ns = step(state, a)
                q, nn = law.row(ns, nd).get(b, (Q(0), None))
                values.append(p*q); ends.append(nn)
                raw_values.append(law.raw(state, data)[a][0]*law.raw(ns, nd).get(b, (Q(0), None))[0])
            assert values[0] == values[1] and raw_values[0] == raw_values[1]
            if values[0]:
                assert ends[0] == ends[1]
            n = len(state[0]); ren = dict(enumerate(range(n+2)))
            ren[n], ren[n+1] = n+1, n
            assert shape(step(step(state, x), y)) == shape(step(step(state, y), x), ren)
            counts['native_squares'] += 1
            counts['zero_squares'] += values[0] == 0
    return reps, counts


def main():
    law = Law(); lam = law.lam
    ax, ay, by, aw, bw = module_matrices(law)
    hx, hy = law.h['X'][1:], law.h['Y'][1:]
    assert mv(ax, hx) == [lam*x for x in hx]
    ty = transfer(ay, by, lam)
    tw = transfer(aw, bw, lam)
    assert mv(ty, hx) == hy
    vk, vf = mv(tw, hx), mv(mm(tw, ty), hx)
    assert vk == vf == law.h['K']
    assert all(x > 0 for x in vk+hy+hx)
    assert mv(bw, hx) == mv(bw, hy)
    # Direct block completion equals sequential elimination of Y then W.
    block = [a+b for a, b in zip(aw, bw)] + [[Q(0)]*5+a for a in ay]
    source = [Q(0)]*5+mv(by, hx)
    assert resolvent(block, lam, source) == vf+hy
    # A second arbitrary finite shell gives the same associative transfer.
    shell = transfer(M, eye(5), lam)
    assert mm(mm(shell, tw), ty) == mm(shell, mm(tw, ty))
    assert mv(shell, [(1+law.r)*v for v in vk]) == law.h['D']
    # Convergence certificates: ordinary norm for W,D; h-weighted norm for Y.
    bound_w = max(map(sum, aw))/lam
    bound_d = max(map(sum, M))/lam
    bound_y = max(v/(lam*h) for v, h in zip(mv(ay, hy), hy))
    assert 0 <= bound_w < 1 and 0 <= bound_d < 1 and 0 <= bound_y < 1
    # Equality is required on admissible downstream harmonic data, not
    # arbitrary vectors. X's harmonic space is exactly one-dimensional.
    harmonic_rank = rank(sub(ax, [[lam*x for x in row] for row in eye(4)]))
    assert harmonic_rank == 3
    diff = sub(mm(tw, ty), tw)
    assert any(x for row in diff for x in row)
    assert mv(diff, hx) == [Q(0)]*5
    # Select a witnessed nonzero column: not every nonharmonic perturbation
    # must break transfer matching. Positivity alone still is insufficient.
    column = next(j for j in range(4) if any(row[j] for row in diff))
    invalid_h = hx[:]; invalid_h[column] += Q(1, 10)
    assert mv(ax, invalid_h) != [lam*x for x in invalid_h]
    assert any(mv(diff, invalid_h))
    # Positive abstract algebra control: different waiting operators can
    # match without equal sources. No native lift asserted for this control.
    different_waiting = [resolvent([[Q(1)]], Q(3), [Q(2)]),
                         resolvent([[Q(2)]], Q(3), [Q(1)])]
    assert different_waiting == [[Q(1)], [Q(1)]]
    # Equal aggregate source preserves waiting and total exit, not each exit.
    h1, h2 = [Q(1), Q(3)], [Q(2), Q(2)]
    b = [[Q(1), Q(1)]]
    v1 = resolvent([[Q(1)]], Q(3), mv(b, h1))[0]
    v2 = resolvent([[Q(1)]], Q(3), mv(b, h2))[0]
    exits1 = [x/(3*v1) for x in h1]; exits2 = [x/(3*v2) for x in h2]
    assert v1 == v2 == 2 and exits1 != exits2 and sum(exits1) == sum(exits2)
    # Without transience, a nonzero harmonic tail can exist with zero source.
    singular = [[Q(2)]]
    assert rank(sub([[Q(2)]], singular)) == 0
    assert mv(singular, [Q(1)]) == [Q(2)]
    # Native seam countercontrol: h=1 and common Lambda=10 normalize all
    # these rows, but the raw independent square is 2 versus 1. Unlisted
    # states can use a forced native transport of raw weight 10.
    sa, tb = pick(ROOT, 'S', ('A',)), pick(ROOT, 'T', ('B',))
    after_s, after_t = step(ROOT, sa), step(ROOT, tb)
    root_row = {sa: Q(1), tb: Q(1), pick(ROOT, 'T', ('A',)): Q(8)}
    s_row = {pick(after_s, 'T', ('B',)): Q(2), pick(after_s, 'T', ('S0(A)',)): Q(8)}
    t_row = {pick(after_t, 'S', ('A',)): Q(1), pick(after_t, 'T', ('B',)): Q(9)}
    assert all(sum(row.values()) == 10 for row in (root_row, s_row, t_row))
    bad_square = [root_row[sa]*s_row[tb]/100, root_row[tb]*t_row[sa]/100]
    assert bad_square == [Q(1, 50), Q(1, 100)]
    reps, counts = native_representatives(law)
    # Verify the earlier certificate still identifies the current sources.
    earlier = json.loads((HERE/'support_asymmetric_boundary_matching.json').read_text())
    assert earlier['all_checks_pass']
    assert all(hashlib.sha256((HERE/name).read_bytes()).hexdigest() == digest
               for name, digest in earlier['source_sha256'].items())
    checks = {
        'downstream_X_harmonic_and_Y_positive_completion': True,
        'Ki_F_entry_transfer_equality_on_admissible_data': vk == vf,
        'block_completion_equals_sequential_elimination': True,
        'finite_shell_composition_associative': True,
        'three_strict_resolvent_convergence_bounds': True,
        'matching_holds_on_entire_fixed_X_harmonic_space': harmonic_rank == 3,
        'unrestricted_operator_identity_correctly_rejected': any(x for row in diff for x in row),
        'different_waiting_operators_can_match': True,
        'aggregate_exit_equality_does_not_preserve_exit_labels': exits1 != exits2,
        'nontransient_zero_source_tail_control_retained': True,
        'normalized_native_seam_without_raw_cocycle_rejected': bad_square[0] != bad_square[1],
        'native_phase_relation_representatives_and_zero_squares_pass': len(reps) == 23,
        'prior_full_archive_census_certificate_and_hashes_verified': True,
    }
    result = {
        'status': 'finite native boundary composition theorem certified on existing matched family',
        'checks': checks, 'all_checks_pass': all(checks.values()),
        'native_representative_classes': len(reps), 'representative_counts': dict(counts),
        'contraction_bounds': {'D': str(bound_d), 'waiting': str(bound_w), 'Y': str(bound_y)},
        'fixed_X_harmonic_dimension': 4-harmonic_rank,
        'transfer_difference_rank': rank(diff),
        'exit_label_countercontrol': {'before': list(map(str, exits1)), 'after': list(map(str, exits2))},
        'normalized_native_bad_seam_square': list(map(str, bad_square)),
        'prior_census_counts': earlier['counts'],
        'scope': ['finite interfaces may describe unbounded native histories; no universal finite-summary theorem',
                  'raw native seam covariance and recoverable phase data are independent hypotheses',
                  'aggregate boundary preservation differs from individual exit-label preservation',
                  'transfer equality is restricted to certified admissible harmonic data',
                  'arbitrary finite nesting only with all seams and common Lambda certified; no infinite-nesting claim',
                  'abstract scalar controls are algebra tests, not native physical constructions'],
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
            ('support_native_boundary_composition.py', 'support_asymmetric_boundary_matching.py',
             'support_joint_release_resolvent.py', 'support_pair_contact_sectors.py',
             'support_split_occurrence_normalization_gate.py', 'support_asymmetric_boundary_matching.json')},
    }
    (HERE/'support_native_boundary_composition.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
