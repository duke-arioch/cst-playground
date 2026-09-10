"""Prescribed split composition; full sparse outputs, no occurrence law.

Semantic event names identify the same birth in independent orderings.
Every edge, live carrier and optional pointer remains in the output key.
"""
from collections import defaultdict
from copy import deepcopy
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
from support_charged_delivery_protocol_gate import birth, canonical, coefficients
from support_vertex_intertwiner_signature_gate import G, gid
from support_decoration_extension_fiber_gate import hasse_edges

HERE = Path(__file__).resolve().parent
TOL = 1e-10


def sub(t, a):
    return int(gid(G[t]-G[a]))


def source(charges):
    return {'past': {'s': frozenset()}, 'edges': {},
            'live': {name: ('s', q) for name, q in zip('ABC', charges)},
            'pointer': 'blank'}


def apply(terms, op, c):
    """Op=(kind, input names, required owners, event, output names)."""
    kind, tokens, owners, event, outputs = op
    result = []
    for amp, state in terms:
        if any(t not in state['live'] or state['live'][t][0] != u
               for t, u in zip(tokens, owners)):
            raise ValueError('consumed or stale input version')
        if kind == 'F' and len(set(owners)) != 2:
            raise ValueError('full-input compact fusion needs two distinct parents')
        if kind == 'S':
            assert len(tokens) == 1 and len(outputs) == 2 and outputs[0] != outputs[1]
            t = state['live'][tokens[0]][1]
            moved = birth(state, tokens, event, True)
            del moved['live'][tokens[0]]
            assert not set(outputs) & set(moved['live'])
            for a in range(9):
                if abs(c[t, a]) > 0:
                    out = deepcopy(moved)
                    out['live'][outputs[0]] = (event, a)
                    out['live'][outputs[1]] = (event, sub(t, a))
                    result.append((amp*c[t, a], out))
        else:
            assert kind in ('T', 'K', 'F')
            if kind == 'F':
                assert 'T' not in state['live']  # inherited helper's fusion output name
            result.append((amp, birth(state, tokens, event, kind != 'F')))
    return result


def vector(terms):
    result = defaultdict(complex)
    for amp, state in terms:
        result[canonical(state)] += amp
    return dict(result)


def distance(a, b):
    return max((abs(a.get(k, 0)-b.get(k, 0)) for k in a.keys() | b.keys()), default=0)


def gram_residual(columns):
    rows = defaultdict(list)
    for j, col in enumerate(columns):
        for key, amp in col.items():
            rows[key].append((j, amp))
    gram = np.zeros((len(columns), len(columns)), dtype=complex)
    for entries in rows.values():
        for i, a in entries:
            for j, b in entries:
                gram[i, j] += a.conjugate()*b
    return float(np.max(abs(gram-np.eye(len(columns)))))


def op(kind, tokens, owners, event, outputs=()):
    return kind, tuple(tokens), tuple(owners), event, tuple(outputs)


def valid(state, total):
    gauge = all(q == tuple(G[total] if v == 's' else G[0])
                for v, q in coefficients(state).items())
    names = list(state['past'])
    past = tuple(sum(1 << names.index(u) for u in state['past'][v]) for v in names)
    edges = {(names[u], names[v]) for u, v in hasse_edges(past)}
    return gauge and edges == set(state['edges'])


def loop(c, t, retained=False, read=False, reverse=False):
    terms = [(1, source([t]))]
    schedule = [op('S', ['A'], ['s'], 'x', ['L', 'R'])]
    arms = [op('T', ['L'], ['x'], 'u'), op('T', ['R'], ['x'], 'v')]
    schedule += arms[::-1] if reverse else arms
    schedule += [op('K' if retained else 'F', ['L', 'R'], ['u', 'v'], 'z')]
    schedule += [op('K', ['L', 'R'], ['z', 'z'], 'w') if retained
                 else op('T', ['T'], ['z'], 'w')]
    valid_all = archive_all = True
    for index, operation in enumerate(schedule):
        for amp, before in terms:
            for _, after in apply([(amp, before)], operation, c):
                valid_all &= valid(after, t)
                archive_all &= all(after['edges'][e] == q for e, q in before['edges'].items())
        terms = apply(terms, operation, c)
        if index == 0 and read:
            # A supplied complete coherent copy of one child's character.
            for _, state in terms:
                state['pointer'] = state['live']['L'][1]
    return terms, valid_all, archive_all


def main():
    uniform = np.ones((9, 9), dtype=complex)/3
    half = np.zeros((9, 9), dtype=complex)
    for t in range(9):
        half[t, int(gid(2*G[t]))] = 1
    rng = np.random.default_rng(9042602)
    generic = rng.normal(size=(9, 9))+1j*rng.normal(size=(9, 9))
    generic /= np.linalg.norm(generic, axis=1)[:, None]
    families = {'uniform': uniform, 'equal_half': half, 'generic_complex': generic}

    cases = {
        'split_transport': (2, [], op('S', ['A'], ['s'], 'x', ['L', 'R']), op('T', ['B'], ['s'], 'y')),
        'split_split': (2, [], op('S', ['A'], ['s'], 'x', ['L', 'R']), op('S', ['B'], ['s'], 'y', ['M', 'N'])),
        'split_fusion': (3, [op('T', ['A'], ['s'], 'u'), op('T', ['B'], ['s'], 'v')],
                         op('S', ['C'], ['s'], 'x', ['L', 'R']), op('F', ['A', 'B'], ['u', 'v'], 'y')),
    }
    squares = {}
    all_gauge = True
    for name, (arity, prep, first, second) in cases.items():
        squares[name] = {}
        for family, c in families.items():
            cols, residual = [], 0.0
            for charges in itertools.product(range(9), repeat=arity):
                initial = [(1, source(charges))]
                for action in prep:
                    initial = apply(initial, action, c)
                forward = apply(apply(initial, first, c), second, c)
                reverse = apply(apply(initial, second, c), first, c)
                residual = max(residual, distance(vector(forward), vector(reverse)))
                cols.append(vector(forward))
                total = int(gid(sum((G[q] for q in charges), np.zeros(2, dtype=int))))
                all_gauge &= all(valid(s, total) for _, s in forward)
            squares[name][family] = {'input_columns': len(cols), 'order_residual': residual,
                                      'isometry_residual': gram_residual(cols)}

    loop_results = {}
    loop_gauge = loop_archive = schemas = True
    ref_residual = 0.0
    compact_live_residual = 0.0
    raw = rng.normal(size=(9, 9))+1j*rng.normal(size=(9, 9))
    density = raw @ raw.conj().T
    density /= np.trace(density)
    for family, c in families.items():
        for retained, read in itertools.product((False, True), repeat=2):
            cols = []
            for t in range(9):
                terms, ok, old = loop(c, t, retained, read)
                reverse, _, _ = loop(c, t, retained, read, True)
                loop_gauge &= ok
                loop_archive &= old
                schemas &= distance(vector(terms), vector(reverse)) < TOL
                for amp, state in terms:
                    a = state['edges']['x', 'u']
                    b = sub(t, a)
                    schemas &= state['edges'] == {('s', 'x'): t, ('x', 'u'): a, ('x', 'v'): b,
                                                    ('u', 'z'): a, ('v', 'z'): b, ('z', 'w'): t}
                    schemas &= state['live'] == ({'L': ('w', a), 'R': ('w', b)} if retained else {'T': ('w', t)})
                    schemas &= abs(amp-c[t, a]) < TOL
                cols.append(vector(terms))
            residual = gram_residual(cols)
            if not retained:
                reduced_live = np.zeros((9, 9), dtype=complex)
                for i, col_i in enumerate(cols):
                    for j, col_j in enumerate(cols):
                        for ki, ai in col_i.items():
                            for kj, aj in col_j.items():
                                # Keep live (canonical slot 2), trace edges and pointer.
                                if (ki[0], ki[1], ki[3]) == (kj[0], kj[1], kj[3]):
                                    reduced_live[i, j] += density[i, j]*ai*aj.conjugate()
                compact_live_residual = max(compact_live_residual,
                                            float(np.max(abs(reduced_live-np.diag(np.diag(density))))))
            # Recover an actual complex reference through the full sparse map.
            ref = rng.normal(size=(3, 9))+1j*rng.normal(size=(3, 9))
            ref /= np.linalg.norm(ref)
            output = defaultdict(lambda: np.zeros(3, dtype=complex))
            for j, col in enumerate(cols):
                for k, a in col.items():
                    output[k] += a*ref[:, j]
            recovered = np.column_stack([sum((a.conjugate()*output[k] for k, a in col.items()),
                                              np.zeros(3, dtype=complex)) for col in cols])
            ref_residual = max(ref_residual, float(np.max(abs(recovered-ref))))
            # Neutral input: compute archive reduced density from actual full outputs.
            terms, _, _ = loop(c, 0, retained, read)
            archive_rho = np.zeros((9, 9), dtype=complex)
            for a_amp, sa in terms:
                for b_amp, sb in terms:
                    if sa['live'] == sb['live'] and sa['pointer'] == sb['pointer']:
                        archive_rho[sa['edges']['x', 'u'], sb['edges']['x', 'u']] += a_amp*b_amp.conjugate()
            f = np.exp(2j*np.pi*(G @ G.T)/3)/3
            holonomy = np.diag(f @ archive_rho @ f.conj().T).real
            loop_results[f'{family}_keep{int(retained)}_read{int(read)}'] = {
                'isometry_residual': residual,
                'neutral_archive_purity': float(np.trace(archive_rho @ archive_rho).real),
                'neutral_archive_holonomy_probabilities': holonomy.tolist(),
                'live_dimension': 9**len(terms[0][1]['live']),
                'native_edges': len(terms[0][1]['edges']),
                'pointer_support_dimension': 9 if read else 1,
                'pointer_register_dimension_including_blank': 10,
            }

    # Conflicts and resource controls are representation-wide, not state-conditioned.
    seed = [(1, source([0]))]
    split = op('S', ['A'], ['s'], 'x', ['L', 'R'])
    after = apply(seed, split, uniform)
    rejected = 0
    for bad in [split, op('F', ['L', 'R'], ['x', 'x'], 'z')]:
        try:
            apply(after, bad, uniform)
        except ValueError:
            rejected += 1
    # Different ancestor assignments are different marked endpoints, not a square.
    left_nested = apply(after, op('S', ['L'], ['x'], 'y', ['L0', 'L1']), uniform)
    right_nested = apply(after, op('S', ['R'], ['x'], 'y', ['R0', 'R1']), uniform)
    nested_endpoint_distinct = {tuple(sorted(s['live'])) for _, s in left_nested} != {tuple(sorted(s['live'])) for _, s in right_nested}
    def value(key, field):
        return loop_results[key][field]
    clean = value('uniform_keep0_read0', 'neutral_archive_holonomy_probabilities')
    read = value('uniform_keep0_read1', 'neutral_archive_holonomy_probabilities')
    checks = {
        'three_disjoint_operation_squares_match_complete_complex_maps': all(r['order_residual'] < TOL for v in squares.values() for r in v.values()),
        'all_square_maps_are_isometries_on_full_source_spaces': all(r['isometry_residual'] < TOL for v in squares.values() for r in v.values()),
        'all_square_output_hasse_edges_and_boundary_charges_match': all_gauge,
        'all_twelve_loop_settings_are_isometries': all(r['isometry_residual'] < TOL for r in loop_results.values()),
        'every_loop_stage_matches_boundary_charge_and_hasse_edges': loop_gauge,
        'no_loop_stage_overwrites_old_edges': loop_archive,
        'both_arm_orders_match_exact_analytic_archive_and_live_schema': schemas,
        'complete_composed_map_recovers_complex_reference': ref_residual < TOL,
        'compact_final_live_channel_is_charge_dephasing_not_identity': compact_live_residual < TOL and np.max(abs(density-np.diag(np.diag(density)))) > 1e-3,
        'compact_uniform_loop_archive_is_pure': abs(value('uniform_keep0_read0', 'neutral_archive_purity')-1) < TOL,
        'compact_uniform_loop_has_sharp_zero_holonomy': max(abs(np.array(clean)-np.eye(9)[0])) < TOL,
        'equal_half_neutral_loop_has_uniform_holonomy': max(abs(np.array(value('equal_half_keep0_read0', 'neutral_archive_holonomy_probabilities'))-1/9)) < TOL,
        'retained_pair_keeps_explicit_archive_entanglement': abs(value('uniform_keep1_read0', 'neutral_archive_purity')-1/9) < TOL,
        'optional_early_pointer_prevents_pure_archive_after_compact_fusion': abs(value('uniform_keep0_read1', 'neutral_archive_purity')-1/9) < TOL and max(abs(np.array(read)-1/9)) < TOL,
        'stale_split_and_colocated_full_input_fusion_are_rejected': rejected == 2,
        'nested_splits_are_not_equated_with_fixed_carrier_identity_contract': nested_endpoint_distinct,
        'regular_split_capacity_and_fusion_reduction_are_explicit': all(r['live_dimension'] == (81 if '_keep1_' in k else 9) and r['native_edges'] == 6 for k, r in loop_results.items()),
    }
    paths = ['support_one_to_two_split_gate.json', 'support_charged_delivery_protocol_gate.json',
             'support_charged_delivery_protocol_gate.py', 'support_vertex_intertwiner_signature_gate.py',
             'support_decoration_extension_fiber_gate.py']
    checks['upstream_split_and_delivery_certificates_pass'] = all(json.loads((HERE/f).read_text())['all_checks_pass'] for f in paths[:2])
    result = {'status': 'prescribed split composition passes; no split coefficients or event probabilities selected',
              'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
              'disjoint_squares': squares, 'loop_settings': loop_results,
              'reference_recovery_residual': ref_residual,
              'compact_live_dephasing_residual': compact_live_residual,
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in paths},
              'scope': ['coefficient arrays fixed across compared schedules; no dependence on spectators or birth index',
                        'generic complex control need not respect GL2 or swap symmetry',
                        'global archived holonomy diagnostic is not automatically readable at the final live interface',
                        'fixed marked endpoint comparison; no claim about arbitrary identifications of nested splits',
                        'complete coherent pointers retained, no postselection or physical erasure',
                        'unweighted composition is not a normalized refoliation-covariant occurrence law']}
    (HERE/'support_split_composition_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
