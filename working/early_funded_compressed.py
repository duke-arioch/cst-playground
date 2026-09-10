"""Exact linear-charge/retained-record compression for the one-shot law.

This is a symbolic PURE STATE with fixed positive-root amplitudes, not a
classical marginal-state replacement. Expectation queries contract the joint
image of the retained filter inputs over F3; records remain recoverable.
"""
import argparse
from copy import deepcopy
from fractions import Fraction as Q
import hashlib
from itertools import product
import json
from pathlib import Path
import sys

import early_funded_born as born

demo, law, cp = born.demo, born.demo.law, born.demo.law.cp
HERE = Path(__file__).resolve().parent
SCHEMA = 'early-funded-linear-record-state-v1'


def expression(coefficients):
    values = [c % 3 for c in coefficients]
    while values and values[-1] == 0:
        values.pop()
    return tuple(values)


def linear(a, b, sign=1):
    return expression((a[i] if i < len(a) else 0)+sign*(b[i] if i < len(b) else 0)
                      for i in range(max(len(a), len(b))))


def evaluate(expr, variables):
    return 3*(sum(c*(q//3) for c, q in zip(expr, variables)) % 3) + \
        sum(c*(q % 3) for c, q in zip(expr, variables)) % 3


def image_basis(forms, variables):
    """Independent ORIGINAL columns spanning the joint F3 image (not marginals)."""
    pivots, basis = {}, []
    for i in range(1, variables+1):
        column = tuple(f[i] if i < len(f) else 0 for f in forms)
        reduced = list(column)
        for p in sorted(pivots):
            factor = reduced[p]
            reduced = [(a-factor*b) % 3 for a, b in zip(reduced, pivots[p])]
        nonzero = next((j for j, x in enumerate(reduced) if x), None)
        if nonzero is not None:
            inverse = 1 if reduced[nonzero] == 1 else 2
            pivots[nonzero] = tuple(x*inverse % 3 for x in reduced)
            basis.append(column)
    return tuple(basis)


class Circuit:
    def __init__(self, rank_limit=2):
        self.variables = 0
        self.live = {'A0': (1,), 'A1': (), 'C0': (2,), 'C1': ()}
        self.archive = []
        self.filters = []
        self.norm = Q(1)
        self.rank_limit = rank_limit

    @property
    def terms(self):
        return 2*9**self.variables

    def integral(self, extra=()):
        filters = tuple(self.filters)+tuple(extra)
        forms = tuple(f for _, inputs in filters for f in inputs)
        basis = image_basis(forms, self.variables)
        rank = len(basis)
        demo.require(rank <= self.rank_limit, 'Joint contraction rank exceeds supported limit; no factorization approximation')
        total = Q(0)
        for initial in (0, 1):
            for xs in product(range(9), repeat=rank):
                charges = []
                for j, form in enumerate(forms):
                    coeff = (form[0] if form else 0,)+tuple(col[j] for col in basis)
                    charges.append(evaluate(coeff, (initial,)+xs))
                value = Q(1)
                for i, (kind, _) in enumerate(filters):
                    value *= cp.profile(kind, tuple(charges[2*i:2*i+2]), True)
                total += value
        return total/Q(2*9**rank), rank

    def expectation(self, kind, names):
        if kind in ('S', 'T'):
            return Q(1)
        demo.require(kind in ('Ki', 'F') and len(names) == 2, 'Unsupported quantum query')
        value, _ = self.integral(((kind, tuple(self.live[n] for n in names)),))
        return value/self.norm

    def apply(self, kind, names, event_id):
        demo.require(kind in ('S', 'T', 'Ki', 'F'), 'Unsupported quantum operation')
        inputs = tuple(self.live[n] for n in names)
        demo.require(len(inputs) == (1 if kind in ('S', 'T') else 2), 'Wrong native input arity')
        new = deepcopy(self)
        new.archive.append((event_id, kind, inputs))
        if kind == 'S':
            new.variables += 1
            fresh = (0,)*new.variables+(1,)
            del new.live[names[0]]
            new.live['S0('+names[0]+')'] = fresh
            new.live['S1('+names[0]+')'] = linear(inputs[0], fresh, -1)
        elif kind in ('Ki', 'F'):
            new.filters.append((kind, inputs))
            new.norm, _ = new.integral()
            if kind == 'F':
                for name in names:
                    del new.live[name]
                new.live['F('+','.join(names)+')'] = linear(*inputs)
        return new, new.norm/self.norm

    def descriptor(self):
        return demo.packed(dict(schema=SCHEMA, field='F3', charge_group='F3 x F3',
            variable_zero='coherent branches q0=0 and q0=1, each base squared amplitude 1/2',
            split_variables=self.variables, split_base_weight='1/9 each',
            phases='positive square roots', live=sorted(self.live.items()),
            retained_records=self.archive, filters=self.filters, filter_normalizer=self.norm,
            represented_terms=str(self.terms), rank_limit=self.rank_limit))

    def expand(self, max_terms=20000):
        demo.require(self.terms <= max_terms, 'Explicit expansion limit exceeded; symbolic state unchanged')
        result = {}
        for initial in (0, 1):
            for xs in product(range(9), repeat=self.variables):
                assignment = (initial,)+xs
                live = tuple(sorted((name, evaluate(expr, assignment)) for name, expr in self.live.items()))
                archive = tuple(sorted((event, kind, tuple(evaluate(e, assignment) for e in inputs))
                                       for event, kind, inputs in self.archive))
                weight = Q(1, self.terms)/self.norm
                for kind, inputs in self.filters:
                    weight *= cp.profile(kind, tuple(evaluate(e, assignment) for e in inputs), True)
                demo.require((live, archive) not in result, 'Noninjective decoder: coherent paths cannot be probability-summed')
                result[(live, archive)] = weight
        demo.require(sum(result.values()) == 1, 'Decoded pure state is not normalized')
        return result


class Engine:
    def __init__(self):
        self.state, self.quantum = law.initial(), Circuit()
        self.count, self.probability = 0, Q(1)

    def alternatives(self):
        result = []
        for event, coefficient in law.menu(self.state, demo.R, demo.C).items():
            kind, names, _ = event[1][0][0]
            result.append(dict(event=event, label=demo.title(event), coefficient=coefficient,
                               born_probability=coefficient*self.quantum.expectation(kind, names)))
        demo.require(sum(a['born_probability'] for a in result) == 1, 'Compressed Born row incomplete')
        return result

    def snapshot(self):
        base, pending, certs = self.state
        return demo.packed(dict(step=self.count, state_sha256=demo.digest(law.key(self.state)),
            circuit_descriptor_sha256=demo.digest(self.quantum.descriptor()),
            represented_coherent_terms=str(self.quantum.terms), split_variables=self.quantum.variables,
            retained_record_blocks=len(self.quantum.archive), filter_factors=len(self.quantum.filters),
            contraction_rank=self.quantum.integral()[1], conditional_norm='1',
            trace_born_probability=self.probability, pending=pending,
            holders=dict(zip(law.LABELS, base[2])), certificates=dict(zip(law.LABELS, certs)),
            carriers=[dict(name=n, owner=o, site=base[3][n], budget=base[1][n]) for n, o in base[0][1]],
            permissions_consumed=base[2] == law.enc.custody.previous.EMPTY))

    def apply(self, event):
        row = law.menu(self.state, demo.R, demo.C)
        demo.require(event in row, 'Event is not currently legal: stale version or unmet dependency')
        alternatives = self.alternatives()
        kind, names, _ = event[1][0][0]
        nxt = law.step(self.state, event, demo.R, demo.C)
        quantum, effect = self.quantum.apply(kind, names, len(self.state[0][0][0]))
        probability = row[event]*effect
        demo.require(probability == next(a['born_probability'] for a in alternatives if a['event'] == event),
                     'Compressed norm update differs from Born probability')
        intrinsic = dict(zip(demo.RECORD_FIELDS, demo.records.log_record(self.state, event, nxt, row[event])))
        before = self.snapshot()
        self.state, self.quantum = nxt, quantum
        self.count += 1
        self.probability *= probability
        return demo.packed(dict(type='event', sequence=self.count, event=event, label=demo.title(event),
            intrinsic=intrinsic, diagnostics=dict(normalized_coefficient=row[event], born_probability=probability,
                                                 alternatives=alternatives, before=before, after=self.snapshot())))


def manifest():
    prior = json.loads((HERE/'early_funded_born_batch/summary.json').read_text(encoding='utf-8'))['source_sha256']
    for name, expected in prior.items():
        demo.require(hashlib.sha256((HERE/name).read_bytes()).hexdigest() == expected, 'Prior sampler source changed: '+name)
    return dict(prior, **{'early_funded_compressed.py': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})


def settings(seed, max_events):
    born.config(seed, max_events)
    demo.require(max_events <= 128, 'Compressed pilot is bounded to at most 128 events per run')
    return dict(seed=str(seed), max_events=max_events, rng=born.ALGORITHM,
                quantum_backend=SCHEMA, stop_at_contact=True, contraction_rank_limit=2)


def advance(engine, rng, cfg):
    if born.contact(engine) or engine.count >= cfg['max_events']:
        reason = 'contact' if born.contact(engine) else 'event_limit'
        return dict(type='stop', reason=reason, contact_completed=born.contact(engine),
                    censored=reason != 'contact', final=engine.snapshot(), rng_counter=rng.counter)
    event, draw = born.select(engine, rng)
    row = engine.apply(event)
    row['diagnostics']['rng_draw'] = draw
    return row


def header(cfg):
    demo.verify_certified_sources()
    return dict(type='header', schema=SCHEMA, config=cfg, source_sha256=manifest(), initial=Engine().snapshot())


def replay(path, allow_prefix=False):
    previous = termination = engine = rng = cfg = None
    with Path(path).open(encoding='utf-8') as stream:
        for number, line in enumerate(stream, 1):
            demo.require(line.endswith('\n'), f'Incomplete JSONL line {number}')
            row = json.loads(line)
            demo.require(termination is None, 'Data after stop record')
            payload = {k: v for k, v in row.items() if k not in ('sha256', 'previous_sha256')}
            demo.require(row.get('previous_sha256') == previous and
                         row.get('sha256') == demo.digest(dict(payload, previous_sha256=previous)), 'Hash chain mismatch')
            previous = row['sha256']
            if engine is None:
                cfg = payload['config']
                demo.require(cfg == settings(int(cfg['seed']), cfg['max_events']) and payload == header(cfg), 'Header or source mismatch')
                engine, rng = Engine(), born.RandomStream(int(cfg['seed']))
            else:
                actual = demo.packed(advance(engine, rng, cfg))
                demo.require(payload == actual, f'Compressed replay mismatch at line {number}')
                if actual['type'] == 'stop':
                    termination = actual
    demo.require(engine is not None, 'Empty log')
    demo.require(termination is not None or allow_prefix, 'Missing stop record')
    return engine, termination


def sample(output, seed, max_events=24):
    cfg = settings(seed, max_events)
    first = header(cfg)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    engine, rng, previous = Engine(), born.RandomStream(seed), None
    with (output/'events.jsonl').open('x', encoding='utf-8', newline='\n') as stream:
        def append(payload):
            nonlocal previous
            row = demo.seal(payload, previous)
            stream.write(demo.canonical(row)+'\n')
            stream.flush()
            previous = row['sha256']
        append(first)
        while True:
            row = advance(engine, rng, cfg)
            append(row)
            if row['type'] == 'stop':
                break
    rebuilt, termination = replay(output/'events.jsonl')
    demo.require(rebuilt.snapshot() == engine.snapshot(), 'Generated compressed log did not replay')
    with (output/'quantum_circuit.json').open('x', encoding='utf-8') as stream:
        stream.write(demo.canonical(rebuilt.quantum.descriptor())+'\n')
    result = dict(seed=seed, reason=termination['reason'], censored=termination['censored'],
                  events=rebuilt.count, represented_terms=str(rebuilt.quantum.terms),
                  circuit_json_bytes=(output/'quantum_circuit.json').stat().st_size,
                  final=rebuilt.snapshot(), replay_verified=True)
    with (output/'summary.json').open('x', encoding='utf-8') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    run = sub.add_parser('sample')
    run.add_argument('--seed', type=int, required=True)
    run.add_argument('--max-events', type=int, default=24)
    run.add_argument('--output', required=True)
    read = sub.add_parser('replay')
    read.add_argument('trace')
    read.add_argument('--prefix', action='store_true')
    args = parser.parse_args()
    try:
        if args.command == 'sample':
            result = sample(args.output, args.seed, args.max_events)
        else:
            engine, termination = replay(args.trace, args.prefix)
            result = dict(status=termination['reason'] if termination else 'unfinished prefix',
                          replay_verified=True, final=engine.snapshot())
        print(json.dumps(result, indent=2))
    except (ValueError, KeyError, TypeError, OSError, AssertionError) as exc:
        print(f'STOPPED: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
