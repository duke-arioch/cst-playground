"""Exact full-state decoding, joint-contraction and seeded-prefix tests."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import tempfile
import unittest

import early_funded_compressed as compressed

d = compressed.demo


class CompressionTests(unittest.TestCase):
    def assert_equivalent(self, small, explicit):
        self.assertEqual(compressed.law.key(small.state), compressed.law.key(explicit.state))
        self.assertEqual(small.alternatives(), explicit.alternatives())
        self.assertEqual(small.quantum.expand(), explicit.vector)
        self.assertEqual(small.probability, explicit.probability)

    def test_group_expressions(self):
        for a, b in product(range(9), repeat=2):
            self.assertEqual(compressed.evaluate((1, 1), (a, b)), compressed.cp.add(a, b))
            self.assertEqual(compressed.evaluate((1, 2), (a, b)), compressed.cp.add(a, compressed.cp.neg(b)))
        self.assertEqual(compressed.linear((1, 2), (2, 1)), ())

    def test_initial_full_coherent_state(self):
        self.assertEqual(compressed.Circuit().expand(), d.initial_quantum())

    def test_scripted_every_cut_full_state_and_all_born_probabilities(self):
        small, explicit = compressed.Engine(), d.Engine()
        self.assert_equivalent(small, explicit)
        for spec in d.selected_trace():
            event = d.choose(small, *spec)
            a, b = small.apply(event), explicit.apply(event)
            self.assertEqual(a['intrinsic'], b['intrinsic'])
            self.assertEqual(a['diagnostics']['born_probability'], b['diagnostics']['born_probability'])
            self.assert_equivalent(small, explicit)
        self.assertEqual(small.quantum.terms, 1458)
        self.assertEqual(len(small.quantum.archive), 8)
        self.assertEqual(len(small.quantum.filters), 3)

    def test_all_source_routes_and_both_contacts(self):
        sources = [('Ki', 0), ('Ki', 1), ('F', 0)]
        for sa, sc, final_kind in product(sources, sources, ('Ki', 'F')):
            small, explicit = compressed.Engine(), d.Engine()
            specs = [('source', sa[0], 'A', sa[1]), ('source', sc[0], 'C', sc[1]),
                     ('ordinary', 'S', 'A', 1), ('ordinary', 'S', 'C', 0),
                     ('ordinary', final_kind, 'contact', None)]
            for spec in specs:
                event = d.choose(small, *spec)
                small.apply(event)
                explicit.apply(event)
                self.assert_equivalent(small, explicit)

    def test_correlated_uniform_siblings_not_independent_marginals(self):
        q = compressed.Circuit()
        q.variables, q.live = 1, {'a': (0, 1), 'b': (0, 2)}
        self.assertEqual(q.expectation('Ki', ('a', 'b')), Q(33, 32))
        self.assertEqual(q.expectation('F', ('a', 'b')), Q(15, 16))
        # Each marginal is uniform and E[g]=0; the wrong product-marginal
        # shortcut would predict both effects equal to 1.
        self.assertNotEqual(q.expectation('Ki', ('a', 'b')), 1)

    def test_joint_integrals_equal_direct_enumeration(self):
        forms = [(), (1,), (0, 1), (0, 0, 1), (1, 1, 2), (2, 2, 1)]
        for i, a in enumerate(forms):
            for j, b in enumerate(forms):
                q = compressed.Circuit()
                q.variables = 2
                q.filters = [('Ki', (a, b)), ('F', (forms[(i+1) % 6], forms[(j+2) % 6]))]
                actual, rank = q.integral()
                expected = Q(0)
                for values in product((0, 1), range(9), range(9)):
                    weight = Q(1)
                    for kind, inputs in q.filters:
                        weight *= compressed.cp.profile(kind, tuple(compressed.evaluate(f, values) for f in inputs), True)
                    expected += weight/Q(162)
                self.assertEqual(actual, expected)
                self.assertLessEqual(rank, 2)

    def test_unused_latents_do_not_force_exponential_contraction(self):
        q = compressed.Circuit()
        q.variables = 2
        q.filters = [('Ki', ((0, 1), (0, 0, 1)))]
        initial = q.integral()
        q.variables = 100
        self.assertEqual(q.integral(), initial)
        self.assertEqual(q.terms, 2*9**100)

    def test_excess_joint_rank_rejected_not_factorized(self):
        q = compressed.Circuit(rank_limit=1)
        q.variables, q.live = 2, {'a': (0, 1), 'b': (0, 0, 1)}
        before = q.descriptor()
        with self.assertRaisesRegex(ValueError, 'Joint contraction rank'):
            q.apply('Ki', ('a', 'b'), 5)
        self.assertEqual(q.descriptor(), before)

    def test_decoder_cap_does_not_mutate_state(self):
        engine = compressed.Engine()
        for spec in d.selected_trace()[:4]:
            engine.apply(d.choose(engine, *spec))
        before = engine.quantum.descriptor()
        with self.assertRaisesRegex(ValueError, 'Explicit expansion limit'):
            engine.quantum.expand(max_terms=2)
        self.assertEqual(engine.quantum.descriptor(), before)

    def test_unsupported_operation_and_stale_event_rejected(self):
        q = compressed.Circuit()
        with self.assertRaises(ValueError):
            q.apply('Kc', ('A0', 'A1'), 5)
        engine = compressed.Engine()
        source = d.choose(engine, 'source', 'Ki', 'A', 0)
        engine.apply(source)
        before = engine.snapshot()
        with self.assertRaisesRegex(ValueError, 'not currently legal'):
            engine.apply(source)
        self.assertEqual(engine.snapshot(), before)

    def test_all_eight_archived_seed_prefixes_and_overflow_draws_match(self):
        for seed in range(8):
            engine, rng = compressed.Engine(), compressed.born.RandomStream(seed)
            path = compressed.HERE/f'early_funded_born_batch/seed-{seed}/events.jsonl'
            rows = [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines()]
            for saved in rows[1:-1]:
                event, draw = compressed.born.select(engine, rng)
                self.assertEqual(d.packed(event), saved['event'])
                self.assertEqual(draw, saved['diagnostics']['rng_draw'])
                actual = engine.apply(event)
                self.assertEqual(actual['intrinsic'], saved['intrinsic'])
                self.assertEqual(actual['diagnostics']['alternatives'], saved['diagnostics']['alternatives'])
                self.assertEqual(engine.snapshot()['state_sha256'], saved['diagnostics']['after']['state_sha256'])
                self.assertEqual(d.digest(d.quantum_entries(engine.quantum.expand())), saved['diagnostics']['after']['quantum_sha256'])
            event, draw = compressed.born.select(engine, rng)
            self.assertEqual(d.packed(event), rows[-1]['attempted_event'])
            self.assertEqual(draw, rows[-1]['rng_draw'])

    def test_fourth_split_matches_explicit_13122_term_state(self):
        small, explicit = compressed.Engine(), d.Engine(max_terms=20000)
        rng = compressed.born.RandomStream(0)
        while small.quantum.variables < 4:
            event, _ = compressed.born.select(small, rng)
            small.apply(event)
            explicit.apply(event)
        self.assertEqual(small.quantum.terms, 13122)
        self.assert_equivalent(small, explicit)

    def test_independent_swaps_compare_decoded_states_not_descriptor_hashes(self):
        fixtures = []
        engine = compressed.Engine()
        fixtures.append((deepcopy(engine), d.choose(engine, 'source', 'Ki', 'A', 0), d.choose(engine, 'source', 'F', 'C', 0)))
        engine.apply(d.choose(engine, 'source', 'Ki', 'A', 0))
        fixtures.append((deepcopy(engine), d.choose(engine, 'source', 'Ki', 'C', 0), d.choose(engine, 'ordinary', 'S', 'A', 0)))
        engine.apply(d.choose(engine, 'source', 'Ki', 'C', 0))
        fixtures.append((deepcopy(engine), d.choose(engine, 'ordinary', 'S', 'A', 0), d.choose(engine, 'ordinary', 'S', 'C', 0)))
        engine.apply(d.choose(engine, 'ordinary', 'S', 'A', 1))
        engine.apply(d.choose(engine, 'ordinary', 'S', 'C', 0))
        fixtures.append((deepcopy(engine), d.choose(engine, 'ordinary', 'F', 'contact', None),
                         compressed.law.pick(engine.state, 'ordinary', 'S', ('A1',))))
        for engine, a, b in fixtures:
            self.assertTrue(compressed.law.independent(engine.state, a, b))
            left, right = deepcopy(engine), deepcopy(engine)
            n = len(engine.state[0][0][0])
            rename = {n: n+1, n+1: n}
            for event in (a, b):
                left.apply(event)
            for event in (b, a):
                right.apply(event)
            self.assertEqual(d.quantum_entries(left.quantum.expand()), d.quantum_entries(right.quantum.expand(), rename))
            self.assertEqual(left.probability, right.probability)

    def test_sample_replay_and_tampering(self):
        with tempfile.TemporaryDirectory(prefix='compressed-replay-') as temp:
            root = Path(temp)
            result = compressed.sample(root/'run', 0, max_events=8)
            self.assertTrue(result['replay_verified'])
            self.assertEqual(result['events'], 8)
            self.assertEqual(result['represented_terms'], '13122')
            engine, stop = compressed.replay(root/'run/events.jsonl')
            self.assertEqual(stop['reason'], 'event_limit')
            rows = [json.loads(s) for s in (root/'run/events.jsonl').read_text(encoding='utf-8').splitlines()]
            rows[1]['diagnostics']['rng_draw']['ticket'] = '999'
            previous = None
            with (root/'bad.jsonl').open('w', encoding='utf-8') as stream:
                for row in rows:
                    payload = {k: v for k, v in row.items() if k not in ('sha256', 'previous_sha256')}
                    row = d.seal(payload, previous)
                    stream.write(d.canonical(row)+'\n')
                    previous = row['sha256']
            with self.assertRaisesRegex(ValueError, 'Compressed replay mismatch'):
                compressed.replay(root/'bad.jsonl')

    def test_same_seed_and_old_sources_preserved(self):
        compressed.manifest()
        a, b = compressed.Engine(), compressed.Engine()
        ra, rb = compressed.born.RandomStream(2), compressed.born.RandomStream(2)
        cfg = compressed.settings(2, 10)
        for _ in range(11):
            self.assertEqual(compressed.advance(a, ra, cfg), compressed.advance(b, rb, cfg))

    def test_contact_and_zero_event_stops(self):
        engine, rng = compressed.Engine(), compressed.born.RandomStream(0)
        self.assertEqual(compressed.advance(engine, rng, compressed.settings(0, 0))['reason'], 'event_limit')
        self.assertEqual(rng.counter, 0)
        for spec in d.selected_trace():
            engine.apply(d.choose(engine, *spec))
        self.assertEqual(compressed.advance(engine, rng, compressed.settings(0, 8))['reason'], 'contact')
        self.assertEqual(rng.counter, 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
