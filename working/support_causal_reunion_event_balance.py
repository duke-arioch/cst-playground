"""Intrinsic reunion counts in the unchanged atomic exchange baseline.

Finite replay checks accompany an explicit repeatable-word argument. No random
sampling, clock, geometry feedback, parameter fitting, or cross-unit law added.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tiny_universe'))
import run as runtime

base = runtime.base
cp = base.cp
OUT = HERE / 'support_causal_reunion_event_balance.json'


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def closed_past(past, event):
    return {j for j in range(len(past)) if past[event] >> j & 1} | {event}


def height(past, subset):
    """Number of vertices on a longest chain in the induced subposet."""
    memo = {}
    def h(v):
        if v not in memo:
            memo[v] = 1 + max((h(u) for u in subset if past[v] >> u & 1), default=0)
        return memo[v]
    return max((h(v) for v in subset), default=0)


def reunion_features(past, a, b, kinds):
    pa, pb = closed_past(past, a), closed_past(past, b)
    require(a not in pb and b not in pa, 'Reunion parents must be incomparable')
    common, left, right = pa & pb, pa - pb, pb - pa
    ordered_pairs = sum((past[v] >> u) & 1 for u in left | right for v in left | right)
    return {
        'exclusive_counts': [len(left), len(right)],
        'exclusive_heights_vertices': [height(past, left), height(past, right)],
        'exclusive_types': [dict(sorted(Counter(kinds[j] for j in part).items()))
                            for part in (left, right)],
        'common_past_count': len(common),
        'union_past_count': len(pa | pb),
        'exclusive_ordered_pairs': ordered_pairs,
        'signed_count_imbalance': str(Q(len(left) - len(right), len(left) + len(right))),
    }


class Trace:
    def __init__(self, lift, center, radius):
        self.lift, self.center, self.radius = lift, center, radius
        self.st = ((0,), (('R', 0),))
        self.units = base.canonical([('seed', (('R',),), Q(1))])
        self.events = [{'tag': 'root', 'kind': 'root', 'inputs': [], 'owners': []}]

    def act(self, kind, inputs, tag):
        require(tag not in {e['tag'] for e in self.events}, 'Duplicate event tag')
        action = cp.pick(self.st, kind, tuple(sorted(inputs)))
        row = self.lift.row(self.st, self.units)
        require(action in row, 'Not supported in certified baseline')
        mass, wid, units, active, mode = row[action]
        lower = mass if wid is None else mass * (self.center[wid] - self.radius)
        require(lower > 0, 'Nonpositive certified scalar coefficient')
        ninputs = len(action[1])
        profile_min = min(cp.profile(kind, charges, active)
                          for charges in product(range(9), repeat=ninputs))
        require(profile_min > 0, 'Path could be state-forbidden')
        self.events.append({'tag': tag, 'kind': kind, 'inputs': list(action[1]),
                            'owners': list(action[2]), 'mode': mode,
                            'weight_id': wid, 'active': active,
                            'state_uniform_probability_lower': str(lower * profile_min)})
        self.st = cp.step(self.st, action)
        self.units = units
        return action

    def pair(self, role):
        require(len(self.units) == 1 and self.units[0][0] == 'exchange', 'Wrong unit')
        return self.units[0][1][role]

    def signature(self):
        roles = self.units[0][1]
        local = base.project(self.st, base.names(self.units[0]))
        rows = self.lift.row(self.st, self.units)
        return {'interface': self.lift.ids[base.model.raw.key(local, roles)],
                'row': sorted((a[0], str(m), wid, active, mode)
                              for a, (m, wid, nxt, active, mode) in rows.items())}


def family(lift, center, radius, k, ell):
    t = Trace(lift, center, radius)
    t.act('S', ('R',), 'birth')
    t.act('S', t.pair(0), 'left-split')
    t.act('S', t.pair(1), 'right-split')
    # The core word TT Ki preserves two co-owned carriers and their role.
    for j in range(k):
        a, b = t.pair(0)
        t.act('T', (a,), f'L{j}-a')
        t.act('T', (b,), f'L{j}-b')
        t.act('Ki', (a, b), f'L{j}-join')
    # The spectator word TT F S returns to a two-carrier co-owned role.
    for j in range(ell):
        a, b = t.pair(1)
        t.act('T', (a,), f'R{j}-a')
        t.act('T', (b,), f'R{j}-b')
        t.act('F', (a, b), f'R{j}-fusion')
        t.act('S', t.pair(1), f'R{j}-split')
    a, b = t.pair(0)[0], t.pair(1)[0]
    owners = dict(t.st[1])
    parent_owners = (owners[a], owners[b])
    feat = reunion_features(t.st[0], *parent_owners, [e['kind'] for e in t.events])
    signature = t.signature()
    before = t.st
    t.act('Ki', (a, b), 'reunion')
    require(t.events[-1]['mode'] == 'exchange', 'Reunion must not be a whole-unit fork')
    require(closed_past(before[0], parent_owners[0]) |
            closed_past(before[0], parent_owners[1]) ==
            {v for v in range(len(before[0])) if t.st[0][-1] >> v & 1},
            'Reunion past not exact union')
    return t, feat, signature, before, parent_owners


def tagged_shape(t):
    tags = [e['tag'] for e in t.events]
    return (sorted((tags[u], tags[v]) for v, mask in enumerate(t.st[0])
                   for u in range(len(tags)) if mask >> u & 1),
            sorted((n, tags[o]) for n, o in t.st[1]))


def schedule_audit(reference, expected, parents):
    """All linear extensions of one fixed small marked history, not new histories."""
    n = len(reference.events)
    goal_shape = tagged_shape(reference)
    parent_tags = [reference.events[p]['tag'] for p in parents]
    count = 0
    def visit(done, order):
        nonlocal count
        if len(done) == n:
            t = Trace(reference.lift, reference.center, reference.radius)
            for j in order[1:]:
                e = reference.events[j]
                t.act(e['kind'], e['inputs'], e['tag'])
            require(tagged_shape(t) == goal_shape, 'Schedule changed marked endpoint')
            by_tag = {e['tag']: j for j, e in enumerate(t.events)}
            feat = reunion_features(t.st[0], *(by_tag[tag] for tag in parent_tags),
                                    [e['kind'] for e in t.events])
            require(feat == expected, 'Schedule changed intrinsic counts')
            count += 1
            return
        mask = sum(1 << j for j in done)
        for j in range(1, n):
            if j not in done and reference.st[0][j] & ~mask == 0:
                visit(done | {j}, order + [j])
    visit({0}, [0])
    return count


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        require(value, name)
    lift, center, radius = runtime.context()  # Reverify old exact root, no fit.
    check('old_exact_certificate_and_baseline_provenance_reverified', True)
    native = cp.local_audit()
    check('native_charge_record_columns_and_profiles_pass', all(cp.checks.values()))
    cases = {}
    sigs = []
    for k, ell in ((0, 0), (1, 0), (1, 1), (3, 2), (4, 3)):
        t, f, sig, before, parents = family(lift, center, radius, k, ell)
        check(f'counts_formula_{k}_{ell}', f['exclusive_counts'] == [1 + 3*k, 1 + 4*ell])
        check(f'heights_formula_{k}_{ell}', f['exclusive_heights_vertices'] == [1 + 2*k, 1 + 3*ell])
        check(f'common_past_unchanged_{k}_{ell}', f['common_past_count'] == 2)
        sigs.append(sig)
        cases[f'{k},{ell}'] = {'features': f, 'signature': sig, 'past_masks': list(t.st[0]),
                               'events': t.events}
    check('all_five_histories_have_same_current_structural_menu_and_effect_flags',
          all(sig == sigs[0] for sig in sigs))
    reunions = [case['events'][-1] for case in cases.values()]
    check('reunion_is_unfiltered_with_identical_scalar_weight_on_every_history',
          all(not e['active'] and e['weight_id'] == reunions[0]['weight_id'] and
              e['state_uniform_probability_lower'] == reunions[0]['state_uniform_probability_lower']
              for e in reunions))
    # This branch has effect p_j I: equality holds even when actual quantum
    # states differ, unlike the active Ki/F branches elsewhere in the row.
    check('different_event_counts_can_have_equal_causal_heights',
          cases['3,2']['features']['exclusive_counts'] == [10, 9] and
          cases['3,2']['features']['exclusive_heights_vertices'] == [7, 7])
    check('equal_event_counts_can_have_different_causal_heights',
          cases['4,3']['features']['exclusive_counts'] == [13, 13] and
          cases['4,3']['features']['exclusive_heights_vertices'] == [9, 10])
    small, features, sig, before, parents = family(lift, center, radius, 1, 1)
    schedules = schedule_audit(small, features, parents)
    check('all_504_schedules_preserve_intrinsic_reunion_features', schedules == 504)
    # Arbitrary ID permutation, deliberately not a natural topological labelling.
    permutation = list(reversed(range(len(before[0]))))
    remapped = [0] * len(permutation)
    kinds = [''] * len(permutation)
    for old, mask in enumerate(before[0]):
        remapped[permutation[old]] = sum(1 << permutation[u] for u in range(len(permutation))
                                       if mask >> u & 1)
        kinds[permutation[old]] = small.events[old]['kind']
    check('arbitrary_event_relabelling_invariance',
          reunion_features(tuple(remapped), *(permutation[p] for p in parents), kinds) == features)
    # Spectator appended only to the old root: never enters either parent past.
    check('unrelated_appends_do_not_change_reunion_features',
          reunion_features(before[0] + (1, 1, 1), *parents,
                           [e['kind'] for e in small.events[:-1]] + ['T'] * 3) == features)
    swapped = reunion_features(before[0], parents[1], parents[0],
                               [e['kind'] for e in small.events[:-1]])
    check('unlabelled_parent_swap_only_reverses_signed_comparison',
          swapped['exclusive_counts'] == features['exclusive_counts'][::-1] and
          Q(swapped['signed_count_imbalance']) == -Q(features['signed_count_imbalance']))
    # Equal endpoint charge columns do not imply equal geometry or same full archive.
    check('repeated_core_word_preserves_live_basis_charges_but_records_each_step',
          all(cp.native('T', (q,))[0][1] == (q,) for q in range(9)) and
          all(cp.native('Ki', q)[0][1] == q for q in product(range(9), repeat=2)))
    sources = sorted({Path(m.__file__).resolve() for m in list(sys.modules.values())
                      if getattr(m, '__file__', None) and
                      Path(m.__file__).resolve().parent in {HERE, HERE.parent / 'tiny_universe'}} |
                     {Path(__file__).resolve(), base.interval.CERT,
                      HERE / 'support_atomic_exchange_branching.json'})
    result = {
        'status': 'SCOPED POSITIVE REUNION OBSERVABLE; COUNTS DO NOT DETERMINE CAUSAL HEIGHT',
        'all_checks_pass': all(checks.values()), 'checks': checks,
        'cases': cases, 'linear_extensions_checked': schedules, 'native_audit': native,
        'exact_family': {'exclusive_counts': ['1+3k', '1+4l'],
                         'exclusive_heights_vertices': ['1+2k', '1+3l'],
                         'k_l_domain': 'nonnegative integers'},
        'scope': [
            'Supported conditioned histories, not sampled frequencies or typicality.',
            'All repeats positive for all quantum inputs; full history probabilities not computed.',
            'Final meeting is native cross-context Ki with two live outputs, not F or unit fusion.',
            'Same menu/effect flags means no direct structural count response at fixed input state.',
            'The actual quantum input can differ across histories; no Born equality asserted.',
            'Exception: the designated cross-context reunion has identical unfiltered effect p_j I, so its next-event Born probability is exactly equal on this family.',
            'Counters are external archive diagnostics, not new published or accessible registers.',
            'Longest chains are order statistics, not calibrated proper times.',
            'No metric, dimension, curvature, clock, new budget or feedback law installed.',
            'All-k/l formulas follow from repeatable-word argument in accompanying note; finite checks alone do not prove them.',
        ],
        'source_sha256': {str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in sources},
    }
    OUT.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'checks_passed': len(checks), 'schedules': schedules,
                      'cases': {k: v['features'] for k, v in cases.items()}}, indent=2))


if __name__ == '__main__':
    main()
