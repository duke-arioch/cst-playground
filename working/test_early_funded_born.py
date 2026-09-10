"""Exact rational sampler, deterministic replay and censoring regressions."""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import early_funded_born as born


class SamplerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix='early-funded-born-tests-')
        cls.root = Path(cls.temp.name)
        cls.output = cls.root/'seed0'
        cls.summary = born.generate(cls.output, 0)
        cls.rows = [json.loads(line) for line in (cls.output/'events.jsonl').read_text(encoding='utf-8').splitlines()]

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def rows_file(self, name, rows, reseal=False):
        path, previous = self.root/name, None
        with path.open('w', encoding='utf-8', newline='\n') as stream:
            for row in rows:
                if reseal:
                    row = born.demo.seal({k: v for k, v in row.items() if k not in ('sha256', 'previous_sha256')}, previous)
                stream.write(born.demo.canonical(row)+'\n')
                previous = row['sha256']
        return path

    def test_initial_ticket_intervals_exhaust_exact_born_distribution(self):
        alternatives, weights, total = born.ticket_table(born.demo.Engine().alternatives())
        self.assertEqual(total, 384)
        self.assertEqual(sorted(weights), [50, 50, 71, 71, 71, 71])
        counts = Counter(born.locate(weights, ticket)[0] for ticket in range(total))
        self.assertEqual([counts[i] for i in range(len(weights))], weights)
        for i, alternative in enumerate(alternatives):
            self.assertEqual(Q(counts[i], total), alternative['born_probability'])

    def test_tiny_probability_not_lost_to_float_rounding(self):
        denominator = 2**100+1
        row = [dict(event=('a',), born_probability=Q(1, denominator)),
               dict(event=('b',), born_probability=Q(denominator-1, denominator))]
        _, weights, total = born.ticket_table(row)
        self.assertEqual(total, denominator)
        self.assertEqual(born.locate(weights, 0)[0], 0)
        self.assertEqual(born.locate(weights, 1)[0], 1)
        self.assertEqual(born.locate(weights, denominator-1)[0], 1)

    def test_invalid_rows_and_tickets_rejected(self):
        for probabilities in ([Q(1, 2)], [Q(0), Q(1)], [Q(-1), Q(2)], [0.5, 0.5]):
            with self.assertRaises(ValueError):
                born.ticket_table([dict(event=(str(i),), born_probability=p) for i, p in enumerate(probabilities)])
        for ticket in (-1, 3, 1.0):
            with self.assertRaises(ValueError):
                born.locate([1, 2], ticket)

    def test_rejection_does_not_fold_tickets_modulo_denominator(self):
        class Forced(born.RandomStream):
            def __init__(self):
                super().__init__(0)
                self.values = iter((3, 1))
            def getbits(self, k):
                self.counter += 1
                return next(self.values)
        ticket, record = Forced().below(3)
        self.assertEqual(ticket, 1)
        self.assertEqual(record['attempts'], ['3', '1'])
        self.assertEqual(record['counter_after'], 2)

    def test_stream_definition_and_multiblock_bit_order(self):
        expected = hashlib.sha256(b'early-funded-born-v1:0:0').digest()
        rng = born.RandomStream(0)
        self.assertEqual(rng.getbits(256), int.from_bytes(expected, 'big'))
        self.assertEqual(rng.counter, 1)
        block1 = hashlib.sha256(b'early-funded-born-v1:0:1').digest()
        rng = born.RandomStream(0)
        self.assertEqual(rng.getbits(300), int.from_bytes(expected+block1, 'big') >> 212)
        self.assertEqual(rng.counter, 2)
        ticket, record = born.RandomStream(0).below(1)
        self.assertEqual(ticket, 0)
        self.assertEqual(record['counter_after'], 0)

    def test_canonical_menu_order_does_not_depend_on_input_list_order(self):
        row = born.demo.Engine().alternatives()
        self.assertEqual(born.ticket_table(row), born.ticket_table(list(reversed(row))))

    def test_same_seed_produces_byte_identical_trace(self):
        other = self.root/'seed0-repeat'
        self.assertEqual(born.generate(other, 0), self.summary)
        self.assertEqual((other/'events.jsonl').read_bytes(), (self.output/'events.jsonl').read_bytes())
        self.assertEqual((other/'final_quantum.json').read_bytes(), (self.output/'final_quantum.json').read_bytes())

    def test_different_seeds_have_different_draw_streams(self):
        streams = [[born.RandomStream(seed).getbits(256)] for seed in (0, 1, 2)]
        self.assertEqual(len(set(tuple(x) for x in streams)), 3)

    def test_seed_zero_replays_exact_censored_state(self):
        engine, frames, stop = born.replay(self.output/'events.jsonl')
        self.assertEqual(stop['reason'], 'term_limit')
        self.assertTrue(stop['censored'])
        self.assertFalse(stop['contact_completed'])
        self.assertEqual(engine.count, 7)
        self.assertEqual(len(engine.vector), 1458)
        self.assertEqual(stop['projected_terms'], 13122)
        self.assertEqual(engine.snapshot(), frames[-1]['diagnostics']['after'])
        self.assertEqual(sum(engine.vector.values()), 1)
        self.assertTrue(all(len(archive) == engine.count for live, archive in engine.vector))

    def test_limit_selected_outcome_not_redrawn_or_committed(self):
        engine, rng, settings = born.demo.Engine(2), born.RandomStream(0), born.config(0, 24, 2)
        while True:
            before = engine.snapshot()
            row = born.advance(engine, rng, settings)
            if row['type'] == 'stop':
                break
        self.assertEqual(row['reason'], 'term_limit')
        self.assertEqual(engine.snapshot(), before)
        self.assertEqual(row['attempted_event'][1][0][0][0], 'S')
        self.assertEqual(row['rng_draw']['counter_after'], rng.counter)
        # The chosen S is legal, despite being too large. It was not removed
        # from the Born menu in favor of a cheaper event.
        self.assertIn(born.demo.tuples(row['attempted_event']), born.demo.law.menu(engine.state, born.demo.R, born.demo.C))

    def test_zero_event_limit_consumes_no_randomness(self):
        engine, rng = born.demo.Engine(), born.RandomStream(0)
        row = born.advance(engine, rng, born.config(0, 0))
        self.assertEqual(row['reason'], 'event_limit')
        self.assertEqual(rng.counter, 0)
        self.assertEqual(engine.count, 0)

    def test_completed_contact_stops_before_sampling_or_event_cap(self):
        engine = born.demo.Engine()
        for spec in born.demo.selected_trace():
            engine.apply(born.demo.choose(engine, *spec))
        rng = born.RandomStream(0)
        row = born.advance(engine, rng, born.config(0, 8))
        self.assertEqual(row['reason'], 'contact')
        self.assertFalse(row['censored'])
        self.assertTrue(row['contact_completed'])
        self.assertEqual(rng.counter, 0)

    def test_draw_tampering_detected_after_resealing(self):
        rows = deepcopy(self.rows)
        rows[1]['diagnostics']['rng_draw']['ticket'] = '999'
        with self.assertRaisesRegex(ValueError, 'Seeded selection or materialization mismatch'):
            born.replay(self.rows_file('tampered-draw.jsonl', rows, reseal=True))

    def test_stop_tampering_detected_after_resealing(self):
        rows = deepcopy(self.rows)
        rows[-1]['reason'] = 'contact'
        rows[-1]['contact_completed'] = True
        with self.assertRaisesRegex(ValueError, 'Seeded selection or materialization mismatch'):
            born.replay(self.rows_file('false-contact.jsonl', rows, reseal=True))

    def test_seed_tampering_detected_after_resealing(self):
        rows = deepcopy(self.rows)
        rows[0]['config']['seed'] = '1'
        with self.assertRaisesRegex(ValueError, 'Seeded selection or materialization mismatch'):
            born.replay(self.rows_file('wrong-seed.jsonl', rows, reseal=True))

    def test_manifest_and_hash_corruption_rejected(self):
        rows = deepcopy(self.rows)
        rows[0]['source_sha256']['early_funded_born.py'] = '0'*64
        with self.assertRaisesRegex(ValueError, 'header or source manifest mismatch'):
            born.replay(self.rows_file('source.jsonl', rows, reseal=True))
        rows = deepcopy(self.rows)
        rows[1]['diagnostics']['born_probability'] = '0'
        with self.assertRaisesRegex(ValueError, 'Hash chain mismatch'):
            born.replay(self.rows_file('hash.jsonl', rows))

    def test_prefix_truncation_and_extra_data(self):
        path = self.rows_file('prefix.jsonl', self.rows[:3])
        with self.assertRaisesRegex(ValueError, 'Missing stop record'):
            born.replay(path)
        engine, _, stop = born.replay(path, allow_prefix=True)
        self.assertIsNone(stop)
        self.assertEqual(engine.count, 2)
        path = self.root/'partial.jsonl'
        path.write_text(born.demo.canonical(self.rows[0]), encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Incomplete JSONL line'):
            born.replay(path, allow_prefix=True)
        with self.assertRaisesRegex(ValueError, 'Data after stop record'):
            born.replay(self.rows_file('extra.jsonl', self.rows+[self.rows[1]], reseal=True))

    def test_invalid_settings_fail_before_output_creation(self):
        for seed, events, terms in ((-1, 24, 4096), (0, -1, 4096), (0, 24, 1), (True, 24, 4096)):
            output = self.root/'invalid'
            with self.assertRaises(ValueError):
                born.generate(output, seed, events, terms)
            self.assertFalse(output.exists())

    def test_existing_outputs_not_overwritten(self):
        before = (self.output/'events.jsonl').read_bytes()
        with self.assertRaises(FileExistsError):
            born.generate(self.output, 0)
        self.assertEqual((self.output/'events.jsonl').read_bytes(), before)

    def test_batch_retains_every_censored_run(self):
        report = born.batch(self.root/'batch', 0, 3, max_events=0)
        self.assertEqual(report['counts'], dict(contact=0, event_limit=3, term_limit=0))
        self.assertEqual(len(report['results']), 3)
        self.assertTrue(report['all_runs_retained'])

    def test_archived_scripted_example_replays_in_unchanged_cli(self):
        result = subprocess.run([sys.executable, str(born.HERE/'early_funded_demo.py'), 'replay',
                                 str(born.HERE/'early_funded_demo_run/events.jsonl')],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Verified 8 events; status=complete', result.stdout)

    def test_native_coherence_growth_forecast_is_exact(self):
        engine = born.demo.Engine()
        for spec in born.demo.selected_trace():
            event = born.demo.choose(engine, *spec)
            expected = len(engine.vector)*(9 if event[1][0][0][0] == 'S' else 1)
            engine.apply(event)
            self.assertEqual(len(engine.vector), expected)


if __name__ == '__main__':
    unittest.main(verbosity=2)
