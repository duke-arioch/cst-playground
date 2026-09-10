"""Fast exact end-to-end and negative-control tests for the bounded demo."""
from copy import deepcopy
from fractions import Fraction as Q
import json
from pathlib import Path
import tempfile
import unittest

import early_funded_demo as demo


def perform(engine, count):
    for spec in demo.selected_trace()[:count]:
        engine.apply(demo.choose(engine, *spec))
    return engine


class DemoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix='early-funded-demo-tests-')
        cls.root = Path(cls.temp.name)
        cls.output = cls.root/'valid'
        cls.final = demo.generate(cls.output)
        cls.rows = [json.loads(line) for line in (cls.output/'events.jsonl').read_text(encoding='utf-8').splitlines()]

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def write_rows(self, name, rows, reseal=False):
        path, previous = self.root/name, None
        with path.open('w', encoding='utf-8', newline='\n') as stream:
            for row in rows:
                if reseal:
                    row = demo.seal({k: v for k, v in row.items() if k not in ('sha256', 'previous_sha256')}, previous)
                stream.write(demo.canonical(row)+'\n')
                previous = row['sha256']
        return path

    def test_certified_sources_unchanged(self):
        demo.verify_certified_sources()

    def test_end_to_end_exact_replay_and_contact(self):
        rebuilt, frames, complete = demo.replay(self.output/'events.jsonl')
        self.assertTrue(complete)
        self.assertEqual(len(frames), 9)
        self.assertEqual(rebuilt.snapshot(), self.final.snapshot())
        self.assertEqual(rebuilt.count, 8)
        self.assertEqual(rebuilt.state[0][2], (None, None))
        self.assertEqual(len(rebuilt.vector), 1458)
        self.assertEqual(rebuilt.probability, Q(12805, 154618822656))
        self.assertTrue(all(len(archive) == 8 for live, archive in rebuilt.vector))

    def test_born_weights_are_not_scalar_coefficients(self):
        engine = demo.Engine()
        result = engine.apply(demo.choose(engine, *demo.selected_trace()[0]))
        self.assertEqual(result['diagnostics']['normalized_coefficient'], '1/6')
        self.assertEqual(result['diagnostics']['born_probability'], '71/384')
        self.assertEqual(sorted(engine.vector.values()), [Q(31, 71), Q(40, 71)])
        # These are amplitudes +sqrt(31/71), +sqrt(40/71), not a mixture.
        # Their off-diagonal magnitude squared remains strictly positive.
        self.assertEqual(Q(31, 71)*Q(40, 71), Q(1240, 5041))

    def test_every_cut_complete_normalized_charge_conserving(self):
        engine = demo.Engine()
        for spec in demo.selected_trace():
            self.assertEqual(sum(a['born_probability'] for a in engine.alternatives()), 1)
            engine.apply(demo.choose(engine, *spec))
            self.assertEqual(sum(engine.vector.values()), 1)
            for live, archive in engine.vector:
                total = 0
                for _, q in live:
                    total = demo.law.cp.add(total, q)
                self.assertEqual(total, 0)

    def test_state_limit_is_atomic_not_branch_truncation(self):
        engine = perform(demo.Engine(max_terms=2), 3)
        before = engine.snapshot()
        with self.assertRaisesRegex(ValueError, 'no branches discarded'):
            engine.apply(demo.choose(engine, *demo.selected_trace()[3]))
        self.assertEqual(engine.snapshot(), before)
        self.assertEqual(len(engine.vector), 2)

    def test_limit_leaves_replayable_unfinished_prefix(self):
        out = self.root/'bounded-stop'
        with self.assertRaisesRegex(ValueError, 'Exact-state limit'):
            demo.generate(out, max_terms=2)
        with self.assertRaisesRegex(ValueError, 'Incomplete trace'):
            demo.replay(out/'events.jsonl')
        engine, frames, complete = demo.replay(out/'events.jsonl', allow_prefix=True)
        self.assertFalse(complete)
        self.assertEqual(engine.count, 3)
        self.assertFalse((out/'index.html').exists())

    def test_stale_source_version_rejected_before_mutation(self):
        engine = perform(demo.Engine(), 1)
        old_source = demo.choose(engine, 'source', 'Ki', 'C', 0)
        engine.apply(demo.choose(engine, 'ordinary', 'S', 'A', 1))
        before = engine.snapshot()
        with self.assertRaisesRegex(ValueError, 'not currently legal'):
            engine.apply(old_source)
        self.assertEqual(engine.snapshot(), before)
        rebound = demo.choose(engine, 'source', 'Ki', 'C', 0)
        event = engine.apply(rebound)
        self.assertIn(6, event['intrinsic']['full_causal_past'])

    def test_missing_certificate_prevents_wait(self):
        engine = perform(demo.Engine(), 1)
        other = deepcopy(engine)
        other.apply(demo.choose(other, 'source', 'Ki', 'C', 0))
        future_wait = demo.choose(other, 'ordinary', 'T', 'A', None)
        before = engine.snapshot()
        with self.assertRaisesRegex(ValueError, 'not currently legal'):
            engine.apply(future_wait)
        self.assertEqual(engine.snapshot(), before)

    def test_corrupt_hash_rejected(self):
        rows = deepcopy(self.rows)
        rows[1]['intrinsic']['raw_coefficient'] = '999'
        with self.assertRaisesRegex(ValueError, 'Hash chain mismatch'):
            demo.replay(self.write_rows('corrupt.jsonl', rows))

    def test_resealed_false_materialization_rejected(self):
        rows = deepcopy(self.rows)
        rows[1]['diagnostics']['after']['carriers'][0]['raw_activity'] = '999'
        with self.assertRaisesRegex(ValueError, 'Recomputed event/materialization mismatch'):
            demo.replay(self.write_rows('resealed.jsonl', rows, reseal=True))

    def test_wrong_source_manifest_rejected(self):
        rows = deepcopy(self.rows)
        rows[0]['source_sha256']['early_funded_demo.py'] = '0'*64
        with self.assertRaisesRegex(ValueError, 'Runtime source manifest mismatch'):
            demo.replay(self.write_rows('wrong-source.jsonl', rows, reseal=True))

    def test_prefix_not_misreported_as_complete(self):
        path = self.write_rows('prefix.jsonl', self.rows[:4])
        with self.assertRaisesRegex(ValueError, 'Incomplete trace'):
            demo.replay(path)
        engine, _, complete = demo.replay(path, allow_prefix=True)
        self.assertFalse(complete)
        self.assertEqual(engine.count, 3)

    def test_truncated_line_and_post_footer_data_rejected(self):
        path = self.root/'partial-line.jsonl'
        path.write_text(demo.canonical(self.rows[0]), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Incomplete JSONL line'):
            demo.replay(path, allow_prefix=True)
        with self.assertRaises(ValueError):
            demo.replay(self.write_rows('extra.jsonl', self.rows+[self.rows[1]], reseal=True))

    def test_existing_output_not_overwritten(self):
        before = (self.output/'events.jsonl').read_bytes()
        with self.assertRaises(FileExistsError):
            demo.generate(self.output)
        self.assertEqual((self.output/'events.jsonl').read_bytes(), before)

    def test_export_keeps_pure_state_and_all_records(self):
        data = json.loads((self.output/'final_quantum.json').read_text(encoding='utf-8'))
        self.assertTrue(data['not_a_mixture'])
        self.assertEqual(len(data['entries']), 1458)
        self.assertEqual(sum(Q(x['amplitude_squared']) for x in data['entries']), 1)
        self.assertTrue(all(len(x['retained_records']) == 8 for x in data['entries']))

    def assert_swap(self, engine, a, b):
        self.assertTrue(demo.law.independent(engine.state, a, b))
        left, right = deepcopy(engine), deepcopy(engine)
        old, n = engine.state, len(engine.state[0][0][0])
        rename = dict(enumerate(range(n+2)))
        rename[n], rename[n+1] = n+1, n
        left_a = left.apply(a)
        after_a = left.state
        left_b = left.apply(b)
        right.apply(b)
        after_b = right.state
        right.apply(a)
        self.assertEqual(demo.law.key(left.state), demo.law.key(right.state, rename))
        self.assertEqual(demo.quantum_entries(left.vector), demo.quantum_entries(right.vector, rename))
        self.assertEqual(left.probability, right.probability)
        ra = demo.records.log_record(after_b, a, right.state, demo.law.menu(after_b, demo.R, demo.C)[a], rename)
        rb = demo.records.log_record(old, b, after_b, demo.law.menu(old, demo.R, demo.C)[b], rename)
        self.assertEqual(left_a['intrinsic'], demo.packed(dict(zip(demo.RECORD_FIELDS, ra))))
        self.assertEqual(left_b['intrinsic'], demo.packed(dict(zip(demo.RECORD_FIELDS, rb))))

    def test_swaps_keep_full_entangled_state_and_intrinsic_records(self):
        engine = demo.Engine()
        self.assert_swap(engine, demo.choose(engine, 'source', 'Ki', 'A', 0), demo.choose(engine, 'source', 'F', 'C', 0))
        engine = perform(demo.Engine(), 1)
        self.assert_swap(engine, demo.choose(engine, 'source', 'Ki', 'C', 0), demo.choose(engine, 'ordinary', 'S', 'A', 0))
        engine = perform(demo.Engine(), 5)
        self.assert_swap(engine, demo.choose(engine, 'ordinary', 'S', 'A', 0), demo.choose(engine, 'ordinary', 'S', 'C', 0))
        engine = perform(demo.Engine(), 2)
        engine.apply(demo.choose(engine, 'ordinary', 'S', 'A', 1))
        engine.apply(demo.choose(engine, 'ordinary', 'S', 'C', 0))
        unmarked = demo.law.pick(engine.state, 'ordinary', 'S', ('A1',))
        self.assert_swap(engine, demo.choose(engine, 'ordinary', 'F', 'contact', None), unmarked)


if __name__ == '__main__':
    unittest.main(verbosity=2)
