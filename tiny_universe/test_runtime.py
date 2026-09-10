"""Integration checks for the executable, not a replacement for old proofs."""
import unittest
from fractions import Fraction as Q
from itertools import combinations

import run as demo


def clone(u):
    v = demo.Universe(u.max_terms)
    v.structure, v.units, v.vector, v.log = u.structure, u.units, u.vector.copy(), list(u.log)
    return v


class RuntimeTests(unittest.TestCase):
    def test_exact_seed_superposition_and_partial_trace(self):
        u = demo.Universe()
        u.apply(demo.cp.pick(u.structure, 'S', ('R',)))
        self.assertEqual(len(u.vector), 9)
        self.assertEqual({v.weight for v in u.vector.values()}, {Q(1, 9)})
        s = u.summary()
        self.assertAlmostEqual(s['live_purity'], 1)
        self.assertAlmostEqual(s['live_diagonal_purity'], 1/9)
        self.assertEqual(s['charge_sectors'], {'(0, 0)': '1'})
        u.apply(demo.cp.pick(u.structure, 'S', ('S0(R)',)))
        self.assertAlmostEqual(u.summary()['live_purity'], 1/9)
        self.assertEqual(sum((c.weight for c in u.vector.values()), Q(0)), 1)

    def test_relative_phase_is_retained_not_replaced_by_probabilities(self):
        u = demo.Universe()
        u.apply(demo.cp.pick(u.structure, 'S', ('R',)))
        items = list(u.vector)
        old_key = items[1]
        u.vector[old_key] = demo.Component(u.vector[old_key].weight, 1j)
        u.apply(demo.cp.pick(u.structure, 'S', ('S0(R)',)))
        phases = [c.phase for c in u.vector.values()]
        self.assertEqual(phases.count(1j), 9)
        self.assertEqual(phases.count(1+0j), 72)
        self.assertTrue(any(abs(c.amplitude.imag) > 0 for c in u.vector.values()))

    def test_native_exact_weight_adapter_matches_existing_evolve(self):
        u = demo.Universe()
        for action in demo.guided_actions(u):
            source = {(live, archive): (v.weight, ()) for (live, archive), v in u.vector.items()}
            tag = f'test{len(u.structure[0]):04d}'
            state, units, reference = demo.base.evolve(u.lift, u.structure, u.units, action, source, tag)
            common_indices = {indices for coef, indices in reference.values()}
            self.assertEqual(len(common_indices), 1)
            total = sum((coef for coef, indices in reference.values()), Q(0))
            u.apply(action, tag)
            self.assertEqual((u.structure, u.units), (state, units))
            self.assertEqual({key: v.weight for key, v in u.vector.items()},
                             {key: coef/total for key, (coef, indices) in reference.items()})

    def test_guided_end_to_end_and_nonvacuous_quantum_filter(self):
        trace = demo.make_trace('guided')
        self.assertEqual(len(trace['events']), 10)
        self.assertEqual(trace['snapshots'][-1]['unit_count'], 2)
        self.assertEqual(trace['snapshots'][-1]['support_terms'], 6561)
        self.assertTrue(any(e.get('mode') == 'fork' for e in trace['events']))
        self.assertTrue(any(e.get('active') for e in trace['events']))
        # Averaging a nonidentity profile can yield mean 1 in this neutral
        # state. Do not require an event-frequency contrast where none exists.
        self.assertTrue(any(row['active'] for s in trace['snapshots'] for row in s['menu']))
        for s in trace['snapshots']:
            self.assertEqual(s['global_norm_exact'], '1')
            self.assertEqual(s['charge_sectors'], {'(0, 0)': '1'})
            self.assertLess(abs(s['center_row_residual']), 1e-10)
        self.assertEqual([s['record_slots'] for s in trace['snapshots']],
                         sorted(s['record_slots'] for s in trace['snapshots']))

    def test_independent_order_on_actual_retained_amplitudes(self):
        u = demo.Universe()
        found = False
        for action in demo.guided_actions(u):
            u.apply(action)
            row = u.menu()
            pair = next(((a, b) for a, b in combinations(row, 2)
                         if (a['active'] or b['active']) and
                         not set(a['action'][1]) & set(b['action'][1])), None)
            if pair is None:
                continue
            a, b = (r['action'] for r in pair)
            # Include a relative phase to test amplitudes, not only diagonals.
            key = next(iter(u.vector)); u.vector[key] = demo.Component(u.vector[key].weight, -1)
            left, right = clone(u), clone(u)
            left.apply(a, 'a'); left.apply(b, 'b')
            right.apply(b, 'b'); right.apply(a, 'a')
            self.assertEqual(left.vector, right.vector)
            self.assertEqual(left.units, right.units)
            n = len(u.structure[0]); rename = dict(enumerate(range(n+2)))
            rename[n], rename[n+1] = n+1, n
            self.assertEqual(demo.cp.shape(left.structure), demo.cp.shape(right.structure, rename))
            old_archives = {archive for live, archive in u.vector}
            self.assertTrue(all(tuple(record for record in new_archive if record[0] not in ('a', 'b')) in old_archives
                                for live, new_archive in left.vector))
            found = True
            break
        self.assertTrue(found, 'No active disjoint pair was tested')

    def test_operator_basis_control_has_nontrivial_born_effect(self):
        # Mathematical input-column control at a reached interface, NOT an
        # adopted preparation, publication, or event in either displayed run.
        u = demo.Universe()
        for action in demo.guided_actions(u):
            u.apply(action)
            active = [r for r in u.menu() if r['active']]
            if not active:
                continue
            inputs = active[0]['action'][1]
            key = next(key for key in u.vector if all(dict(key[0])[n] == 0 for n in inputs))
            u.vector = {key: demo.Component(Q(1))}
            effects = {r['action'][0]: r['effect'] for r in u.menu() if r['active']}
            self.assertEqual(effects['Ki'], Q(5, 4))
            self.assertEqual(effects['F'], Q(1, 2))
            self.assertLess(abs(u.summary()['center_row_residual']), 1e-10)
            return
        self.fail('No reached active interface')

    def test_interval_sampler_refuses_ambiguous_draw(self):
        menu = [{'lower': Q(49, 100), 'upper': Q(51, 100)},
                {'lower': Q(49, 100), 'upper': Q(51, 100)}]
        with self.assertRaises(demo.AmbiguousDraw):
            demo.Universe.select(menu, Q(1, 2))
        self.assertIs(demo.Universe.select(menu, Q(1, 4)), menu[0])
        self.assertIs(demo.Universe.select(menu, Q(3, 4)), menu[1])

    def test_sample_replay_and_changed_seed(self):
        first = demo.make_trace('sampled', 7, 5)
        second = demo.make_trace('sampled', 7, 5)
        self.assertEqual(first, second)
        third = demo.make_trace('sampled', 8, 5)
        self.assertNotEqual([e.get('draw') for e in first['events']],
                            [e.get('draw') for e in third['events']])
        for e in first['events'][1:]:
            self.assertEqual(e['selection'], 'certified interval inverse-CDF')

    def test_resource_stop_does_not_modify_support_or_state(self):
        u = demo.Universe(max_terms=1)
        before = u.vector.copy(), u.structure, u.units, u.menu()
        with self.assertRaises(demo.ResourceLimit):
            u.apply(demo.cp.pick(u.structure, 'S', ('R',)))
        self.assertEqual(before, (u.vector, u.structure, u.units, u.menu()))
        t = demo.make_trace('sampled', 7, 5, 1)
        self.assertEqual(len(t['events']), 1)
        self.assertEqual(t['stopped_before']['kind'], 'S')

    def test_no_cross_unit_contacts_imported(self):
        u = demo.Universe()
        for action in demo.guided_actions(u):
            u.apply(action)
        self.assertEqual(len(u.units), 2)
        for row in u.menu():
            self.assertTrue(any(set(row['action'][1]) <= set(demo.base.names(unit)) for unit in u.units))


if __name__ == '__main__':
    unittest.main(verbosity=2)
