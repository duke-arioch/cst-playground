"""Bounded exact source-to-contact trace, append-only log and verified replay.

Run `python working/early_funded_demo.py --help`. No stochastic sampling:
this demo conditions on specified classical event outcomes while retaining
every native quantum alternative with the certified positive-root phases.
"""
import argparse
from copy import deepcopy
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import sys

import support_early_funded_preparation as law
import support_early_funded_order_certificate as records

HERE = Path(__file__).resolve().parent
R = C = Q(1, 4)
SCHEMA = 'early-funded-exact-trace-v1'
RECORD_FIELDS = ('event_id', 'role', 'kind', 'inputs', 'input_owners', 'route',
                 'input_ports', 'output_ports', 'site_reads', 'site_writes',
                 'custody_reads', 'custody_writes', 'certificate_reads',
                 'certificate_writes', 'full_causal_past', 'raw_coefficient')
CONFIG = dict(mode='scripted-conditioned-trace', r='1/4', c='1/4',
              initial_quantum='positive-equal-superposition-0000-and-1020',
              phases='fixed-positive-roots', native_records='retained-coherently',
              randomness='none', max_terms=4096)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True,
                      default=lambda x: str(x) if isinstance(x, Q) else _unsupported(x))


def _unsupported(value):
    raise TypeError(type(value).__name__)


def packed(value):
    return json.loads(canonical(value))


def digest(value):
    return hashlib.sha256(canonical(value).encode('utf-8')).hexdigest()


def tuples(value):
    return tuple(tuples(x) for x in value) if isinstance(value, list) else value


def source_manifest():
    paths = {Path(m.__file__).resolve() for m in tuple(sys.modules.values())
             if getattr(m, '__file__', None) and Path(m.__file__).resolve().parent == HERE
             and Path(m.__file__).suffix == '.py'}
    # Exclude test harness imports: only runtime modules and the immutable
    # proof certificate/template belong in a reproducible runtime manifest.
    paths = {p for p in paths if not p.name.startswith('test_')}
    paths |= {HERE/'early_funded_demo.py', HERE/'early_funded_demo_view.html',
              HERE/'support_early_funded_order_certificate.json'}
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}


def verify_certified_sources():
    cert = json.loads((HERE/'support_early_funded_order_certificate.json').read_text(encoding='utf-8'))
    require(cert['all_checks_pass'], 'Prior order certificate did not pass')
    for filename, expected in cert['source_sha256'].items():
        require(hashlib.sha256((HERE/filename).read_bytes()).hexdigest() == expected,
                'Certified source changed: '+filename)


def initial_quantum():
    names = ('A0', 'A1', 'C0', 'C1')
    # A pure coherent sum, NOT a mixture. Amplitudes are +sqrt(stored value).
    return {(tuple(zip(names, qs)), ()): Q(1, 2)
            for qs in ((0, 0, 0, 0), (1, 0, 2, 0))}


def quantum_entries(vector, rename=None):
    out = []
    for (live, archive), weight in vector.items():
        if rename is not None:
            archive = tuple(sorted((rename.get(e, e), kind, charges) for e, kind, charges in archive))
        out.append((live, archive, weight))
    return sorted(out)


def quantum_step(vector, event, event_id, coefficient, max_terms):
    kind, names, _ = event[1][0][0]
    outputs = ('S0('+names[0]+')', 'S1('+names[0]+')') if kind == 'S' else (
        ('F('+','.join(names)+')',) if kind == 'F' else names)
    new = {}
    for (live_items, archive), weight in vector.items():
        live = dict(live_items)
        charges = tuple(live[name] for name in names)
        profile = law.cp.profile(kind, charges, kind in ('Ki', 'F'))
        for edge_charges, output_charges, native_weight in law.cp.native(kind, charges):
            result = {name: q for name, q in live.items() if name not in names}
            result.update(zip(outputs, output_charges))
            key = tuple(sorted(result.items())), tuple(sorted(archive+((event_id, kind, edge_charges),)))
            require(key not in new, 'Coherent path collision: positive-square representation is insufficient')
            if len(new) >= max_terms:
                raise ValueError(f'Exact-state limit {max_terms} exceeded; event NOT committed, no branches discarded')
            new[key] = weight*coefficient*profile*native_weight
    probability = sum(new.values(), Q(0))
    require(probability > 0, 'Selected outcome has zero Born probability')
    return {k: w/probability for k, w in new.items()}, probability


def title(event):
    role, core, _, _ = event
    kind, names, _ = core[0][0]
    route = core[0][1]
    suffix = ''
    if role == 'source':
        suffix = f' / holder output {route}'
    elif kind == 'S' and route is not None:
        suffix = ' / permission stays' if route == 0 else ' / permission crosses'
    return f'{role} {kind}({", ".join(names)}){suffix}'


class Engine:
    def __init__(self, max_terms=4096):
        require(isinstance(max_terms, int) and not isinstance(max_terms, bool) and max_terms >= 2,
                'max_terms must be an integer >= 2')
        self.state = law.initial()
        self.vector = initial_quantum()
        self.max_terms = max_terms
        self.probability = Q(1)
        self.count = 0

    def alternatives(self):
        row = law.menu(self.state, R, C)
        result = []
        for event, coefficient in row.items():
            kind, names, _ = event[1][0][0]
            effect = sum(w*law.cp.profile(kind, tuple(dict(live)[n] for n in names), kind in ('Ki', 'F'))
                         for (live, _), w in self.vector.items())
            result.append(dict(event=event, label=title(event), coefficient=coefficient,
                               born_probability=coefficient*effect))
        require(sum(x['born_probability'] for x in result) == 1, 'Quantum outcome row is incomplete')
        return result

    def snapshot(self):
        base, pending, certs = self.state
        raw = records.ports(self.state)
        return packed(dict(step=self.count, state_sha256=digest(law.key(self.state)),
            quantum_sha256=digest(quantum_entries(self.vector)), coherent_terms=len(self.vector),
            conditional_norm=sum(self.vector.values()), trace_born_probability=self.probability,
            pending=pending, holders=dict(zip(law.LABELS, base[2])),
            certificates=dict(zip(law.LABELS, certs)),
            contact_ready=not pending and law.enc.custody.previous.ready(base[:6]),
            permissions_consumed=base[2] == law.enc.custody.previous.EMPTY,
            carriers=[dict(name=n, owner=o, site=base[3][n], nominal_budget=base[1][n],
                           pending=raw[n][0], raw_activity=raw[n][1], recovery_allowance=raw[n][2],
                           permission=next((lab for lab, holder in zip(law.LABELS, base[2]) if holder == n), None))
                      for n, o in base[0][1]],
            sites=[dict(site=s, writer=v[0], permissions=v[1], readers=base[5][s]) for s, v in sorted(base[4].items())],
            custody=[dict(permission=lab, writer=v[0], holder=v[1], readers=base[7][lab]) for lab, v in sorted(base[6].items())],
            causal_pasts=[[i for i in range(n) if past & (1 << i)] for n, past in enumerate(base[0][0])]))

    def apply(self, event):
        # All work is provisional until legality, exact expansion and records
        # succeed. A stale version or size limit leaves this engine unchanged.
        row = law.menu(self.state, R, C)
        require(event in row, 'Event is not currently legal: stale version, consumed input or unmet dependency')
        alternatives = self.alternatives()
        new_state = law.step(self.state, event, R, C)
        event_id = len(self.state[0][0][0])
        new_vector, probability = quantum_step(self.vector, event, event_id, row[event], self.max_terms)
        expected = next(a['born_probability'] for a in alternatives if a['event'] == event)
        require(probability == expected, 'Quantum state norm disagrees with selected Born probability')
        native_record = records.log_record(self.state, event, new_state, row[event])
        intrinsic = dict(zip(RECORD_FIELDS, native_record))
        before = self.snapshot()
        self.state, self.vector = new_state, new_vector
        self.probability *= probability
        self.count += 1
        return packed(dict(type='event', sequence=self.count, event=event, label=title(event),
                           intrinsic=intrinsic,
                           diagnostics=dict(normalized_coefficient=row[event], born_probability=probability,
                                            alternatives=alternatives, before=before, after=self.snapshot())))


def selected_trace():
    # An explicit illustrative cylinder, not samples from a fairness policy.
    # Names for holder actions are resolved from the actual current state.
    return (('source', 'Ki', 'A', 0), ('source', 'Ki', 'C', 0),
            ('ordinary', 'T', 'A', None), ('ordinary', 'S', 'A', 1),
            ('ordinary', 'T', 'C', None), ('ordinary', 'S', 'A', 0),
            ('ordinary', 'S', 'C', 0), ('ordinary', 'F', 'contact', None))


def choose(engine, role, kind, family, route):
    names = (family+'0', family+'1') if role == 'source' else (
        tuple(sorted(engine.state[0][2])) if family == 'contact' else (engine.state[0][2][law.LABELS.index(family)],))
    return next(e for e in law.menu(engine.state, R, C)
                if e[0] == role and e[1][0][0][:2] == (kind, names) and e[1][0][1] == route)


def seal(payload, previous):
    row = dict(payload, previous_sha256=previous)
    return dict(row, sha256=digest(row))


def new_header(max_terms):
    return dict(type='header', schema=SCHEMA, config=dict(CONFIG, max_terms=max_terms),
                source_sha256=source_manifest(), initial=Engine(max_terms).snapshot())


def replay(path, allow_prefix=False):
    verify_certified_sources()
    engine, previous, frames, footer = None, None, [], False
    with Path(path).open(encoding='utf-8') as stream:
        for lineno, line in enumerate(stream, 1):
            require(line.endswith('\n'), f'Incomplete JSONL line {lineno}')
            row = json.loads(line)
            require(not footer, 'Data after completion footer')
            payload = {k: v for k, v in row.items() if k not in ('sha256', 'previous_sha256')}
            require(row.get('previous_sha256') == previous and row.get('sha256') == digest(dict(payload, previous_sha256=previous)),
                    f'Hash chain mismatch at line {lineno}')
            previous = row['sha256']
            if engine is None:
                require(payload.get('type') == 'header' and payload.get('schema') == SCHEMA, 'Invalid trace header')
                config = payload['config']
                require(config == dict(CONFIG, max_terms=config.get('max_terms')), 'Unsupported configuration')
                require(payload['source_sha256'] == source_manifest(), 'Runtime source manifest mismatch')
                engine = Engine(config['max_terms'])
                require(payload['initial'] == engine.snapshot(), 'Initial materialization mismatch')
                frames.append(dict(label='Supplied boundary', diagnostics=dict(after=engine.snapshot()), intrinsic=None))
            elif payload['type'] == 'event':
                actual = engine.apply(tuples(payload['event']))
                require(actual == payload, f'Recomputed event/materialization mismatch at line {lineno}')
                frames.append(actual)
            elif payload['type'] == 'complete':
                require(payload == dict(type='complete', events=engine.count, final=engine.snapshot()), 'Completion footer mismatch')
                require(engine.state[0][2] == law.enc.custody.previous.EMPTY, 'Completion requires consumed permissions')
                footer = True
            else:
                raise ValueError('Unknown log record type')
    require(engine is not None, 'Empty trace')
    require(footer or allow_prefix, 'Incomplete trace: use --prefix to inspect a valid unfinished prefix')
    return engine, frames, footer


def generate(output, max_terms=4096):
    verify_certified_sources()
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    engine, previous = Engine(max_terms), None
    trace = output/'events.jsonl'
    with trace.open('x', encoding='utf-8', newline='\n') as stream:
        def append(payload):
            nonlocal previous
            record = seal(payload, previous)
            stream.write(canonical(record)+'\n')
            stream.flush()
            previous = record['sha256']
        append(new_header(max_terms))
        for spec in selected_trace():
            append(engine.apply(choose(engine, *spec)))
        require(engine.state[0][2] == law.enc.custody.previous.EMPTY, 'Trace did not consume both permissions')
        append(dict(type='complete', events=engine.count, final=engine.snapshot()))
    rebuilt, frames, complete = replay(trace)
    require(complete and rebuilt.snapshot() == engine.snapshot(), 'Generated trace did not replay')
    data = packed(dict(schema=SCHEMA, config=dict(CONFIG, max_terms=max_terms), frames=frames))
    html = (HERE/'early_funded_demo_view.html').read_text(encoding='utf-8')
    require(html.count('__TRACE_DATA__') == 1, 'Viewer template marker missing or repeated')
    with (output/'index.html').open('x', encoding='utf-8') as stream:
        stream.write(html.replace('__TRACE_DATA__', canonical(data).replace('<', '\\u003c')))
    with (output/'final_quantum.json').open('x', encoding='utf-8') as stream:
        json.dump(dict(representation='single pure state: amplitude = positive square root of amplitude_squared',
                       not_a_mixture=True, entries=[dict(live=live, retained_records=archive, amplitude_squared=str(w))
                                                   for live, archive, w in quantum_entries(rebuilt.vector)]), stream, indent=2)
        stream.write('\n')
    return rebuilt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    run = commands.add_parser('run', help='Write a new exact scripted trace and local step-through viewer')
    run.add_argument('--output', required=True, help='New directory; existing paths are never overwritten')
    run.add_argument('--max-terms', type=int, default=4096)
    read = commands.add_parser('replay', help='Reconstruct and verify from header + versioned events')
    read.add_argument('trace')
    read.add_argument('--prefix', action='store_true', help='Permit missing footer, but never claim completed contact')
    read.add_argument('--step', type=int, help='Print the reconstructed materialization at this cut (0 = boundary)')
    args = parser.parse_args()
    try:
        if args.command == 'run':
            engine = generate(args.output, args.max_terms)
            print(f'Created {args.output}: {engine.count} events, exact replay verified, {len(engine.vector)} coherent terms.')
            print(f'Conditioned trace Born probability: {engine.probability}; this is not a typical random sample.')
        else:
            engine, frames, complete = replay(args.trace, args.prefix)
            if args.step is not None:
                require(0 <= args.step < len(frames), '--step outside saved trace')
                print(json.dumps(frames[args.step], indent=2))
            else:
                print(f'Verified {engine.count} events; status={"complete" if complete else "unfinished prefix"}; coherent terms={len(engine.vector)}')
                print(json.dumps(engine.snapshot(), indent=2))
    except (ValueError, KeyError, TypeError, OSError, StopIteration, AssertionError) as exc:
        print(f'STOPPED: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
