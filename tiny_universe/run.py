"""Audited restricted CST baseline: exact conditional weights, retained amplitudes.

Run from the project root: python tiny_universe/run.py --serve
No unproved cross-unit coupling, selected physical rate or spatial geometry.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import http.server
import json
import math
from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / 'working'
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(WORK))
import support_atomic_exchange_branching as base

cp = base.cp


class ResourceLimit(RuntimeError):
    pass


class AmbiguousDraw(RuntimeError):
    pass


@dataclass(frozen=True)
class Component:
    weight: Q
    phase: complex = 1 + 0j

    @property
    def amplitude(self):
        return self.phase * math.sqrt(float(self.weight))


@lru_cache(None)
def context():
    cert = json.loads(base.interval.CERT.read_text())
    verification = base.interval.verify(cert)  # Exact, read-only. Never fit.
    if not verification['all_checks_pass']:
        raise RuntimeError('Reference certificate failed')
    prior = json.loads((WORK / 'support_atomic_exchange_branching.json').read_text())
    if not prior['all_checks_pass'] or not all(
            hashlib.sha256((WORK / f).read_bytes()).hexdigest() == digest
            for f, digest in prior['source_sha256'].items()):
        raise RuntimeError('Branching baseline provenance changed')
    center = tuple(Q(n, cert['center_denominator']) for n in cert['center_numerators'])
    return base.Lift(base.law.system()), center, Q(cert['radius'])


def charge_sum(charges):
    value = 0
    for charge in charges:
        value = cp.add(value, charge)
    return value


def sector_weights(vector):
    out = defaultdict(Q)
    for (live, archive), component in vector.items():
        out[charge_sum(q for name, q in live)] += component.weight
    return dict(out)


class Universe:
    def __init__(self, max_terms=20000):
        self.lift, self.center, self.radius = context()
        self.structure = ((0,), (('R', 0),))
        self.units = base.canonical([('seed', (('R',),), Q(1))])
        self.vector = {((('R', 0),), ()): Component(Q(1))}
        self.max_terms = max_terms
        self.log = []

    def effect(self, action, active):
        if not active:
            return Q(1)
        return sum((v.weight * cp.profile(action[0], tuple(dict(live)[n] for n in action[1]), True)
                    for (live, archive), v in self.vector.items()), Q(0))

    def menu(self):
        result = []
        for action, (mass, index, units, active, mode) in self.lift.row(self.structure, self.units).items():
            effect = self.effect(action, active)
            center = Q(1) if index is None else self.center[index]
            radius = Q(0) if index is None else self.radius
            result.append({'action': action, 'mass': mass, 'index': index,
                           'active': active, 'mode': mode, 'effect': effect,
                           'center': mass * center * effect,
                           'lower': mass * (center-radius) * effect,
                           'upper': mass * (center+radius) * effect})
        result.sort(key=lambda row: row['action'])
        if not all(row['lower'] > 0 for row in result):
            raise RuntimeError('Nonpositive certified event bound')
        return result

    @staticmethod
    def select(menu, draw):
        """Certify one inverse-CDF choice. Never redraw an ambiguous number."""
        lower = upper = Q(0)
        for i, row in enumerate(menu):
            next_lower, next_upper = lower+row['lower'], upper+row['upper']
            if i == len(menu)-1:
                # Exact completeness is inherited from certified full rows and
                # Ki/F cancellation, not numerical rescaling of the center.
                next_lower = next_upper = Q(1)
            if upper <= draw < next_lower:
                return row
            if lower <= draw < upper or next_lower <= draw < next_upper:
                raise AmbiguousDraw('Random draw intersects a certified CDF boundary interval; refine the certificate before continuing.')
            lower, upper = next_lower, next_upper
        raise AmbiguousDraw('No uniquely certified inverse-CDF interval')

    def apply(self, action, tag=None):
        row = next(r for r in self.menu() if r['action'] == action)
        if len(self.vector) * (9 if action[0] == 'S' else 1) > self.max_terms:
            raise ResourceLimit('Stopped before the selected event: exact support would exceed max_terms. No alternatives removed or renormalized.')
        info = self.lift.row(self.structure, self.units)[action]
        kind, inputs, owners = action
        tag = tag or f'e{len(self.structure[0]):04d}'
        if any(record[0] == tag for record in next(iter(self.vector))[1]):
            raise ValueError('A retained event tag cannot be reused')
        outputs = (tuple(f'S{i}({inputs[0]})' for i in range(2)) if kind == 'S'
                   else ('F('+','.join(inputs)+')',) if kind == 'F' else inputs)
        updated = {}
        before_sectors = sector_weights(self.vector)
        for (live_tuple, archive), value in self.vector.items():
            live = dict(live_tuple)
            charges = tuple(live[n] for n in inputs)
            factor = cp.profile(kind, charges, row['active'])
            for edges, outgoing, native_weight in cp.native(kind, charges):
                live_next = {n: q for n, q in live.items() if n not in inputs}
                live_next.update(zip(outputs, outgoing))
                records = tuple((tag, owner, q) for owner, q in zip(dict.fromkeys(owners), edges))
                destination = tuple(sorted(live_next.items())), tuple(sorted(archive+records))
                if destination in updated:
                    raise RuntimeError('Unexpected colliding Kraus columns: exact-weight representation is not valid')
                updated[destination] = Component(value.weight * factor * native_weight / row['effect'], value.phase)
                if charge_sum(live.values()) != charge_sum(live_next.values()):
                    raise RuntimeError('Native live-charge conservation failed')
        if sum((v.weight for v in updated.values()), Q(0)) != 1:
            raise RuntimeError('Exact conditional normalization failed')
        # The default has one total-charge sector. A conditioned filter may
        # reweight a supplied multi-sector superposition but cannot create sectors.
        if set(sector_weights(updated)) - set(before_sectors):
            raise RuntimeError('New total-charge sector created')
        self.vector = updated
        event_id = len(self.structure[0])
        self.structure = cp.step(self.structure, action)
        self.units = info[2]
        self.lift.validate(self.structure, self.units)
        event = {'id': event_id, 'kind': kind, 'inputs': list(inputs),
                 'owners': list(dict.fromkeys(owners)), 'outputs': list(outputs),
                 'mode': row['mode'], 'active': row['active'],
                 'effect': str(row['effect']), 'probability': float(row['center']),
                 'probability_interval': [str(row['lower']), str(row['upper'])],
                 'record_slots_added': len(set(owners)), 'tag': tag}
        self.log.append(event)
        return event

    def summary(self):
        marginals = {name: [Q(0)] * 9 for name, owner in self.structure[1]}
        archives = defaultdict(list)
        records = defaultdict(lambda: [Q(0)] * 9)
        for (live, archive), value in self.vector.items():
            for name, charge in live:
                marginals[name][charge] += value.weight
            for tag, owner, charge in archive:
                records[(tag, owner)][charge] += value.weight
            archives[archive].append((live, value.amplitude))
        # Only a diagnostic partial trace. The full vector is never replaced
        # by this reduced state or by its diagonal.
        work = sum(len(group)**2 for group in archives.values())
        purity = diagonal_purity = None
        if work <= 2_000_000:
            rho = defaultdict(complex)
            for group in archives.values():
                for a, va in group:
                    for b, vb in group:
                        rho[(a, b)] += va * vb.conjugate()
            purity = float(sum(abs(v)**2 for v in rho.values()))
            diagonal_purity = float(sum(abs(v)**2 for (a, b), v in rho.items() if a == b))
        row = self.menu()
        sample = []
        for (live, archive), value in sorted(self.vector.items(), key=lambda kv: -kv[1].weight)[:6]:
            amp = value.amplitude
            sample.append({'live': [[n, list(cp.G[q])] for n, q in live],
                           'weight': str(value.weight), 'amplitude': [amp.real, amp.imag],
                           'archive_slots': len(archive)})
        return {
            'step': len(self.log), 'event_count': len(self.structure[0]),
            'unit_count': len(self.units), 'support_terms': len(self.vector),
            'live_count': len(self.structure[1]), 'record_slots': len(next(iter(self.vector))[1]),
            'global_norm_exact': '1', 'global_state_pure': True,
            'charge_sectors': {str(cp.G[q]): str(w) for q, w in sector_weights(self.vector).items()},
            'live_purity': purity, 'live_diagonal_purity': diagonal_purity,
            'purity_status': 'numeric partial-trace diagnostic' if purity is not None else 'not computed: diagnostic work cap',
            'marginals': [{'name': n, 'owner': dict(self.structure[1])[n],
                           'probabilities': list(map(float, probabilities))} for n, probabilities in marginals.items()],
            'record_marginals': [{'tag': t, 'owner': o, 'probabilities': list(map(float, p))}
                                 for (t, o), p in sorted(records.items())],
            'units': [{'kind': k, 'roles': [list(r) for r in roles], 'budget': str(m)} for k, roles, m in self.units],
            'menu': [{'kind': r['action'][0], 'inputs': list(r['action'][1]), 'owners': list(r['action'][2]),
                      'mode': r['mode'], 'active': r['active'], 'effect': str(r['effect']),
                      'probability': float(r['center']), 'interval': [str(r['lower']), str(r['upper'])]} for r in row],
            'center_row_residual': float(sum((r['center'] for r in row), Q(0))-1),
            'amplitude_preview': sample,
        }


def guided_actions(universe):
    yield cp.pick(universe.structure, 'S', ('R',))
    unit = universe.units[0]
    word = base.find_word(base.project(universe.structure, base.names(unit)), unit[1],
                          lambda s, r, a: base.is_fork(r, a))
    for kind, names in word:
        yield cp.pick(universe.structure, kind, names)
    seed = next(u for u in universe.units if u[0] == 'seed')
    yield cp.pick(universe.structure, 'S', base.names(seed))


def make_trace(mode='guided', seed=7, steps=8, max_terms=20000):
    universe = Universe(max_terms)
    rng = random.Random(seed)
    snapshots = [universe.summary()]
    status = 'completed requested events'
    pending = None
    plan = guided_actions(universe) if mode == 'guided' else None
    for _ in range(9 if mode == 'guided' else steps):
        draw = None
        action = None
        try:
            if plan is not None:
                action = next(plan)
            else:
                draw = Q(rng.getrandbits(64), 2**64)
                action = universe.select(universe.menu(), draw)['action']
            event = universe.apply(action)
        except (ResourceLimit, AmbiguousDraw) as exc:
            status = str(exc)
            pending = {'kind': None if action is None else action[0],
                       'inputs': None if action is None else list(action[1]),
                       'draw': None if draw is None else str(draw)}
            break
        event['selection'] = 'guided legal event; not sampled' if plan is not None else 'certified interval inverse-CDF'
        event['draw'] = None if draw is None else str(draw)
        snapshots.append(universe.summary())
    history_lower = history_upper = Q(1)
    for event in universe.log:
        lo, hi = map(Q, event['probability_interval'])
        history_lower *= lo
        history_upper *= hi
    return {'mode': mode, 'seed': seed, 'requested_steps': 9 if mode == 'guided' else steps,
            'max_terms': max_terms, 'status': status, 'snapshots': snapshots,
            'stopped_before': pending,
            'events': [{'id': 0, 'kind': 'root', 'owners': [], 'mode': 'supplied neutral seed'}]+universe.log,
            'ordered_history_probability_interval': [str(history_lower), str(history_upper)],
            'final_state_sha256': hashlib.sha256(repr((universe.structure, universe.units,
                        sorted(universe.vector.items()))).encode()).hexdigest()}


def manifest():
    sources = {str(Path(module.__file__).resolve().relative_to(ROOT)): hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()
               for module in list(sys.modules.values()) if getattr(module, '__file__', None)
               and Path(module.__file__).resolve().parent == WORK}
    for p in (Path(__file__), HERE / 'viewer.html', base.interval.CERT):
        sources[str(p.resolve().relative_to(ROOT))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return {'python': sys.version, 'source_sha256': sources,
            'model': 'restricted atomic exchange branching; no inter-unit contacts',
            'charge_group': 'Z3 x Z3', 'initial_state': 'one seed R with total charge (0,0)',
            'amplitude_convention': 'positive native square roots; input phases retained',
            'event_semantics': 'conditioned instrument trajectories; not coherent superposition of distinct geometries',
            'record_semantics': 'coherent retained registers; displaying a marginal is not publication or measurement',
            'probability_method': 'exact rational conditional basis weights and certified root intervals; no center-law renormalization',
            'randomness': 'Python seeded PRNG, one 64-bit grid deviate per sampled event; certified interval comparison, not an ideal continuous-randomness sampler',
            'not_implemented': ['cross-unit coupling', 'observer access or publication',
                                'coherent superposition of distinct event histories', 'physical geometry'],
            'display_approximations': 'amplitudes, marginal displays and reduced purity use floating point',
            'not_derived': ['event menu and core/spectator roles', 'unit grouping and fork choice',
                            'half-budget allocation', 'five pinned law coordinates', 'initial state',
                            'physical metric, dimension or continuum', 'internal observer publication mechanism']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=7)
    parser.add_argument('--steps', type=int, default=8)
    parser.add_argument('--max-terms', type=int, default=20000)
    parser.add_argument('--mode', choices=['guided', 'sampled', 'both'], default='both')
    parser.add_argument('--serve', action='store_true')
    parser.add_argument('--port', type=int, default=8765)
    args = parser.parse_args()
    if args.steps < 0 or args.max_terms < 1:
        parser.error('steps must be nonnegative and max-terms positive')
    modes = ['guided', 'sampled'] if args.mode == 'both' else [args.mode]
    traces = []
    for mode in modes:
        trace = make_trace(mode, args.seed, args.steps, args.max_terms)
        traces.append(trace)
        print(f"{mode}: {len(trace['snapshots'])-1} events; {trace['status']}", flush=True)
    bundle = {'manifest': manifest(), 'traces': traces}
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    serialized = json.dumps(bundle, indent=2, allow_nan=False)
    (output / 'traces.json').write_text(serialized+'\n', encoding='utf-8')
    (output / 'traces.js').write_text('window.TINY_UNIVERSE = '+serialized.replace('<', '\\u003c')+';\n', encoding='utf-8')
    print('Open '+str(HERE / 'viewer.html'), flush=True)
    if args.serve:
        from functools import partial
        handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(HERE))
        server = http.server.ThreadingHTTPServer(('127.0.0.1', args.port), handler)
        print(f'Viewer: http://127.0.0.1:{args.port}/viewer.html (Ctrl+C to stop)', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            server.server_close()


if __name__ == '__main__':
    main()
