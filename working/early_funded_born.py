"""Seeded rational Born sampling over the unchanged exact coherent engine.

Examples: sample --seed 0 --output NEW_DIRECTORY; replay DIRECTORY/events.jsonl;
batch --seed-start 0 --runs 8 --output NEW_DIRECTORY. No outcome redrawing at
the coherent-term limit, no branch pruning, and no fixed float-grid CDF.
"""
import argparse
from fractions import Fraction as Q
import hashlib
import html
import json
from math import lcm
from pathlib import Path
import sys

import early_funded_demo as demo

HERE = Path(__file__).resolve().parent
SCHEMA = 'early-funded-seeded-born-v1'
ALGORITHM = 'sha256-counter-msb-rejection-v1'
DOMAIN = b'early-funded-born-v1:'


def integer(value, label, lower=0, upper=None):
    demo.require(type(value) is int and value >= lower and (upper is None or value <= upper),
                 f'{label} must be an integer in [{lower}, {upper if upper is not None else "unbounded"}]')
    return value


def config(seed, max_events=24, max_terms=4096):
    integer(seed, 'seed', upper=2**256-1)
    integer(max_events, 'max_events', upper=1000)
    integer(max_terms, 'max_terms', lower=2, upper=100000)
    return dict(mode='seeded-born', seed=str(seed), rng=ALGORITHM,
                max_events=max_events, max_terms=max_terms, r='1/4', c='1/4',
                initial_quantum=demo.CONFIG['initial_quantum'], phases='fixed-positive-roots',
                native_records='retained-coherently', stop_at_contact=True,
                overflow_policy='stop-with-selected-outcome-uncommitted-no-redraw')


def manifest():
    # Freeze the original demo's dependency set, not ambient sys.modules.
    # Importing this extension must not change the archived scripted manifest.
    header = json.loads((HERE/'early_funded_demo_run/events.jsonl').read_text(encoding='utf-8').splitlines()[0])
    prior = header['source_sha256']
    for name, expected in prior.items():
        demo.require(Path(name).name == name, 'Invalid archived source filename')
        demo.require(hashlib.sha256((HERE/name).read_bytes()).hexdigest() == expected,
                     'Archived demo source changed: '+name)
    names = set(prior) | {'early_funded_born.py', 'early_funded_demo_run/events.jsonl'}
    return {name: hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in sorted(names)}


class RandomStream:
    """Portable deterministic pseudorandom bits, explicitly not physical noise.

    Block n = SHA256(domain || canonical decimal seed || ':' || decimal n).
    Each getbits call consumes whole blocks and takes their leading k bits.
    """
    def __init__(self, seed):
        integer(seed, 'seed', upper=2**256-1)
        self.seed, self.counter = seed, 0

    def getbits(self, k):
        value, blocks = 0, (k+255)//256
        for _ in range(blocks):
            block = hashlib.sha256(DOMAIN+str(self.seed).encode('ascii')+b':'+str(self.counter).encode('ascii')).digest()
            self.counter += 1
            value = (value << 256) | int.from_bytes(block, 'big')
        return value >> (blocks*256-k) if k else 0

    def below(self, total):
        integer(total, 'ticket denominator', lower=1)
        start, k, attempts = self.counter, (total-1).bit_length(), []
        while True:
            ticket = self.getbits(k)
            attempts.append(str(ticket))
            if ticket < total:
                return ticket, dict(algorithm=ALGORITHM, counter_before=start,
                                    counter_after=self.counter, bits_per_attempt=k,
                                    denominator=str(total), attempts=attempts, ticket=str(ticket))


def ticket_table(alternatives):
    ordered = sorted(alternatives, key=lambda x: demo.canonical(x['event']))
    probabilities = [x['born_probability'] for x in ordered]
    demo.require(probabilities and all(type(p) is Q and p > 0 for p in probabilities)
                 and sum(probabilities) == 1, 'Born row must contain positive exact rationals summing to one')
    total = lcm(*(p.denominator for p in probabilities))
    weights = [p.numerator*(total//p.denominator) for p in probabilities]
    demo.require(sum(weights) == total, 'Integer ticket row incomplete')
    return ordered, weights, total


def locate(weights, ticket):
    demo.require(type(ticket) is int and 0 <= ticket < sum(weights), 'Ticket outside distribution')
    end = 0
    for i, weight in enumerate(weights):
        end += weight
        if ticket < end:
            return i, end-weight, end
    raise ValueError('Ticket row incomplete')


def select(engine, rng):
    ordered, weights, total = ticket_table(engine.alternatives())
    ticket, draw = rng.below(total)
    index, low, high = locate(weights, ticket)
    choice = ordered[index]
    draw.update(candidate_index=index, interval=[str(low), str(high)],
                born_row_sha256=demo.digest(ordered))
    return choice['event'], draw


def contact(engine):
    return engine.state[0][2] == demo.law.enc.custody.previous.EMPTY


def advance(engine, rng, settings):
    """Return one committed event or a verifiable terminal/censoring record."""
    if contact(engine):
        return stop(engine, rng, 'contact')
    if engine.count >= settings['max_events']:
        return stop(engine, rng, 'event_limit')
    event, draw = select(engine, rng)
    kind = event[1][0][0][0]
    # In this fixed, retained-record model S has nine disjoint outputs per
    # input term; all other offered native operations have exactly one.
    projected = len(engine.vector)*(9 if kind == 'S' else 1)
    if projected > settings['max_terms']:
        return stop(engine, rng, 'term_limit', attempted_event=event,
                    attempted_label=demo.title(event), rng_draw=draw,
                    projected_terms=projected)
    row = engine.apply(event)
    row['diagnostics']['rng_draw'] = draw
    return row


def stop(engine, rng, reason, **extra):
    return demo.packed(dict(type='stop', reason=reason, contact_completed=contact(engine),
                           censored=reason != 'contact', events=engine.count,
                           rng_counter=rng.counter, final=engine.snapshot(), **extra))


def header(settings):
    return dict(type='header', schema=SCHEMA, config=settings, source_sha256=manifest(),
                initial=demo.Engine(settings['max_terms']).snapshot())


def replay(path, allow_prefix=False):
    demo.verify_certified_sources()
    engine = rng = settings = termination = None
    previous, frames = None, []
    with Path(path).open(encoding='utf-8') as stream:
        for line_number, line in enumerate(stream, 1):
            demo.require(line.endswith('\n'), f'Incomplete JSONL line {line_number}')
            row = json.loads(line)
            demo.require(termination is None, 'Data after stop record')
            payload = {k: v for k, v in row.items() if k not in ('sha256', 'previous_sha256')}
            demo.require(row.get('previous_sha256') == previous and
                         row.get('sha256') == demo.digest(dict(payload, previous_sha256=previous)),
                         f'Hash chain mismatch at line {line_number}')
            previous = row['sha256']
            if engine is None:
                demo.require(payload.get('type') == 'header' and payload.get('schema') == SCHEMA, 'Invalid sampler header')
                settings = payload['config']
                expected = config(int(settings['seed']), settings['max_events'], settings['max_terms'])
                demo.require(settings == expected, 'Unsupported sampler configuration')
                demo.require(payload == header(expected), 'Sampler header or source manifest mismatch')
                engine, rng = demo.Engine(settings['max_terms']), RandomStream(int(settings['seed']))
                frames.append(dict(label='Supplied boundary', intrinsic=None, diagnostics=dict(after=engine.snapshot())))
            else:
                actual = demo.packed(advance(engine, rng, settings))
                demo.require(actual == payload, f'Seeded selection or materialization mismatch at line {line_number}')
                if actual['type'] == 'stop':
                    termination = actual
                else:
                    frames.append(actual)
    demo.require(engine is not None, 'Empty sampler trace')
    demo.require(termination is not None or allow_prefix, 'Missing stop record: use --prefix for an unfinished log')
    return engine, frames, termination


def summary(settings, termination):
    final = termination['final']
    return dict(seed=settings['seed'], reason=termination['reason'],
                contact_completed=termination['contact_completed'], censored=termination['censored'],
                events=termination['events'], coherent_terms=final['coherent_terms'],
                committed_prefix_born_probability=final['trace_born_probability'],
                state_sha256=final['state_sha256'], quantum_sha256=final['quantum_sha256'])


def artifacts(output, settings, engine, frames, termination):
    data = dict(schema=SCHEMA, config=settings, frames=frames, termination=termination)
    page = (HERE/'early_funded_demo_view.html').read_text(encoding='utf-8')
    page = page.replace('A chosen legal eight-event trace, not a random sample.',
                        'A seeded Born-sampled trace. Computational stops are retained, not redrawn.')
    page = page.replace('Source to contact — exact replay', 'Seeded Born sampling — exact replay')
    page = page.replace('Bounded demonstrator · r = c = 1/4 · verified replay',
                        f'Seed {settings["seed"]} · r = c = 1/4 · random draws and replay verified')
    note = f'Run stopped: {termination["reason"]}. {engine.count} committed events. '
    note += ('Both permissions consumed.' if termination['contact_completed'] else
             'CENSORED: contact outcome remains unknown beyond this computational stop.')
    if termination['reason'] == 'term_limit':
        note += f' Selected but NOT applied: {termination["attempted_label"]}; needs {termination["projected_terms"]} terms.'
    page = page.replace('<nav aria-label="Replay controls">',
                        '<p class="status">'+html.escape(note)+'</p><nav aria-label="Replay controls">')
    demo.require(page.count('__TRACE_DATA__') == 1, 'Viewer template marker missing or repeated')
    with (output/'index.html').open('x', encoding='utf-8') as stream:
        stream.write(page.replace('__TRACE_DATA__', demo.canonical(data).replace('<', '\\u003c')))
    with (output/'final_quantum.json').open('x', encoding='utf-8') as stream:
        stream.write(demo.canonical(dict(representation='pure state; amplitudes are positive square roots, not a mixture',
            entries=[dict(live=live, retained_records=archive, amplitude_squared=w)
                     for live, archive, w in demo.quantum_entries(engine.vector)]))+'\n')
    with (output/'summary.json').open('x', encoding='utf-8') as stream:
        json.dump(summary(settings, termination), stream, indent=2)
        stream.write('\n')


def generate(output, seed, max_events=24, max_terms=4096):
    settings = config(seed, max_events, max_terms)
    demo.verify_certified_sources()
    first = header(settings)
    engine, rng = demo.Engine(max_terms), RandomStream(seed)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    previous = None
    with (output/'events.jsonl').open('x', encoding='utf-8', newline='\n') as stream:
        def append(payload):
            nonlocal previous
            row = demo.seal(payload, previous)
            stream.write(demo.canonical(row)+'\n')
            stream.flush()
            previous = row['sha256']
        append(first)
        while True:
            row = advance(engine, rng, settings)
            append(row)
            if row['type'] == 'stop':
                break
    rebuilt, frames, termination = replay(output/'events.jsonl')
    demo.require(rebuilt.snapshot() == engine.snapshot(), 'Generated sampler trace failed replay')
    artifacts(output, settings, rebuilt, frames, termination)
    return summary(settings, termination)


def batch(output, seed_start, runs, max_events=24, max_terms=4096):
    integer(runs, 'runs', lower=1, upper=100)
    config(seed_start+runs-1, max_events, max_terms)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    results = []
    for seed in range(seed_start, seed_start+runs):
        result = generate(output/f'seed-{seed}', seed, max_events, max_terms)
        results.append(result)
        print(f'Seed {seed}: {result["reason"]}, {result["events"]} events, {result["coherent_terms"]} terms.', flush=True)
    counts = {reason: sum(r['reason'] == reason for r in results) for reason in ('contact', 'event_limit', 'term_limit')}
    report = dict(status='bounded consecutive-seed demonstration, not a contact-rate estimate',
                  seeds=list(range(seed_start, seed_start+runs)), max_events=max_events, max_terms=max_terms,
                  counts=counts, all_runs_retained=True, results=results, source_sha256=manifest(),
                  limitations=['Censoring depends on trajectory complexity; do not treat stopped runs as failed contacts.',
                               'Do not estimate a completion-time mean from completed runs alone.',
                               'A seed fixes a pseudorandom trajectory, not a causal invariant across scheduler permutations.'])
    with (output/'summary.json').open('x', encoding='utf-8') as stream:
        json.dump(report, stream, indent=2)
        stream.write('\n')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for command in ('sample', 'batch'):
        sub = commands.add_parser(command)
        sub.add_argument('--output', required=True)
        sub.add_argument('--max-events', type=int, default=24)
        sub.add_argument('--max-terms', type=int, default=4096)
        if command == 'sample':
            sub.add_argument('--seed', type=int, required=True)
        else:
            sub.add_argument('--seed-start', type=int, default=0)
            sub.add_argument('--runs', type=int, default=8)
    read = commands.add_parser('replay')
    read.add_argument('trace')
    read.add_argument('--prefix', action='store_true')
    read.add_argument('--step', type=int)
    args = parser.parse_args()
    try:
        if args.command == 'sample':
            out = generate(args.output, args.seed, args.max_events, args.max_terms)
        elif args.command == 'batch':
            out = batch(args.output, args.seed_start, args.runs, args.max_events, args.max_terms)
        else:
            engine, frames, termination = replay(args.trace, args.prefix)
            if args.step is not None:
                demo.require(0 <= args.step < len(frames), '--step outside committed trace')
                out = frames[args.step]
            else:
                out = dict(status=termination['reason'] if termination else 'unfinished prefix',
                           events=engine.count, coherent_terms=len(engine.vector), replay_verified=True)
        print(json.dumps(out, indent=2))
    except (ValueError, KeyError, TypeError, OSError, StopIteration, AssertionError) as exc:
        print(f'STOPPED: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
