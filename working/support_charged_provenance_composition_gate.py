"""Charged provenance candidate with all neutral fusion outputs retained.

No occurrence law or programme adoption. Basis stamps are quantum factors,
not classical arguments inspected by a selector.
"""
from collections import defaultdict
from copy import deepcopy
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
from support_split_composition_gate import apply as charge_apply, op, source, valid
from support_charged_delivery_protocol_gate import canonical

HERE = Path(__file__).resolve().parent
TOL = 1e-10


def fiber_rank(a, b, encoding):
    d = max(a, b)
    if encoding == 'lexicographic':
        return a if a < d else d+b
    assert encoding == 'diagonal_first'
    return 0 if a == b else 2*a+1 if a < b else 2*b+2


def initial(charges, stamps):
    state = source(charges)
    state['stamps'] = dict(zip('ABC', stamps))
    state['provenance'] = {}
    return state


def evolve(terms, action, c, encoding='diagonal_first'):
    out = []
    kind, tokens, _, event, outputs = action
    for amp, before in terms:
        values = [before['stamps'][t] for t in tokens]
        for next_amp, after in charge_apply([(amp, before)], action, c):
            after['stamps'] = {t: k for t, k in before['stamps'].items() if t not in tokens}
            if kind == 'S':
                after['stamps'].update({t: values[0] for t in outputs})
            elif kind == 'F':
                after['stamps']['T'] = 1+max(values)
                assert event not in before['provenance']
                after['provenance'][event] = fiber_rank(*values, encoding)
            else:
                after['stamps'].update(zip(tokens, values))
            assert set(after['stamps']) == set(after['live'])
            out.append((next_amp, after))
    return out


def key(state):
    return canonical(state), tuple(sorted(state['stamps'].items())), tuple(sorted(state['provenance'].items()))


def vector(terms):
    out = defaultdict(complex)
    for a, s in terms:
        out[key(s)] += a
    return dict(out)


def distance(a, b):
    return float(max((abs(a.get(k, 0)-b.get(k, 0)) for k in a.keys() | b.keys()), default=0))


def gram_error(columns):
    rows = defaultdict(list)
    for i, col in enumerate(columns):
        for k, a in col.items():
            rows[k].append((i, a))
    gram = defaultdict(complex)
    for entries in rows.values():
        for i, a in entries:
            for j, b in entries:
                gram[i, j] += a.conjugate()*b
    return max([abs(gram[i, i]-1) for i in range(len(columns))]+
               [abs(a) for (i, j), a in gram.items() if i != j]+[0])


def recovery_error(columns):
    rng = np.random.default_rng(9042631)
    ref = rng.normal(size=(2, len(columns)))+1j*rng.normal(size=(2, len(columns)))
    ref /= np.linalg.norm(ref)
    output = defaultdict(lambda: np.zeros(2, dtype=complex))
    for i, col in enumerate(columns):
        for k, a in col.items():
            output[k] += a*ref[:, i]
    recovered = np.column_stack([sum((a.conjugate()*output[k] for k, a in col.items()), np.zeros(2, dtype=complex)) for col in columns])
    return float(np.max(abs(recovered-ref)))


def late_labels(state):
    assert len(state['live']) == 1
    token, (owner, charge) = next(iter(state['live'].items()))
    incoming = [(e, q) for e, q in state['edges'].items() if e[1] == owner]
    assert len(incoming) == 1
    edge, q = incoming[0]
    local = (q, charge, state['stamps'][token])
    env = (tuple(sorted((e, v) for e, v in state['edges'].items() if e != edge)),
           tuple(sorted(state['provenance'].items())), state['pointer'])
    return local, env


def local_channel(columns):
    envs = defaultdict(list)
    for i, terms in enumerate(columns):
        for a, s in terms:
            local, env = late_labels(s)
            envs[env].append((i, local, a))
    result = defaultdict(complex)
    for entries in envs.values():
        for i, x, a in entries:
            for j, y, b in entries:
                result[i, j, x, y] += a*b.conjugate()
    return dict(result)


def cycles(q, k, count, c, encoding, grade=10):
    terms = [(1, initial([q], [k]))]
    token, owner = 'A', 's'
    schedule = []
    for r in range(count):
        x, u, v, z, w = [f'{n}{r}' for n in 'xuvzw']
        left, right = f'L{r}', f'R{r}'
        schedule += [op('S', [token], [owner], x, [left, right]),
                     op('T', [left], [x], u), op('T', [right], [x], v),
                     op('F', [left, right], [u, v], z), op('T', ['T'], [z], w)]
        token, owner = 'T', w
    for j in range(grade-5*count):
        new = f'tail{j}'
        schedule.append(op('T', [token], [owner], new))
        owner = new
    gauge = retained = True
    for action in schedule:
        fresh = []
        for a, before in terms:
            for b, after in evolve([(a, before)], action, c, encoding):
                gauge &= valid(after, q)
                retained &= all(after['edges'][e] == v for e, v in before['edges'].items())
                retained &= all(after['provenance'][e] == v for e, v in before['provenance'].items())
                fresh.append((b, after))
        terms = fresh
    return terms, gauge, retained


def main():
    uniform = np.ones((9, 9), dtype=complex)/3
    rng = np.random.default_rng(9042632)
    generic = rng.normal(size=(9, 9))+1j*rng.normal(size=(9, 9))
    generic /= np.linalg.norm(generic, axis=1)[:, None]
    families = {'uniform': uniform, 'generic': generic}
    fusion_errors = {}
    for encoding in ('diagonal_first', 'lexicographic'):
        cols = []
        for a, b, k, l in itertools.product(range(9), range(9), range(2), range(2)):
            terms = [(1, initial([a, b], [k, l]))]
            for action in [op('T', ['A'], ['s'], 'u'), op('T', ['B'], ['s'], 'v'),
                           op('F', ['A', 'B'], ['u', 'v'], 'z'), op('T', ['T'], ['z'], 'w')]:
                terms = evolve(terms, action, uniform, encoding)
            cols.append(vector(terms))
        fusion_errors[encoding] = {'full_input_columns': len(cols), 'gram_error': float(gram_error(cols)), 'reference_error': recovery_error(cols)}

    square_results = {}
    cases = {
        'split_transport': (2, [], op('S', ['A'], ['s'], 'x', ['L', 'R']), op('T', ['B'], ['s'], 'y')),
        'split_split': (2, [], op('S', ['A'], ['s'], 'x', ['L', 'R']), op('S', ['B'], ['s'], 'y', ['M', 'N'])),
        'split_fusion': (3, [op('T', ['A'], ['s'], 'u'), op('T', ['B'], ['s'], 'v')],
                         op('S', ['C'], ['s'], 'x', ['L', 'R']), op('F', ['A', 'B'], ['u', 'v'], 'y')),
    }
    for name, (arity, prep, first, second) in cases.items():
        square_results[name] = {}
        for family, c in families.items():
            count, error = 0, 0.0
            # All charges and all binary stamps; no state-sampling assertion.
            for charges in itertools.product(range(9), repeat=arity):
                for stamps in itertools.product(range(2), repeat=arity):
                    terms = [(1, initial(charges, stamps))]
                    for action in prep:
                        terms = evolve(terms, action, c)
                    ab = evolve(evolve(terms, first, c), second, c)
                    ba = evolve(evolve(terms, second, c), first, c)
                    error = max(error, distance(vector(ab), vector(ba)))
                    count += 1
            square_results[name][family] = {'full_input_columns': count, 'order_error': error}

    source_basis = list(itertools.product(range(9), range(2)))
    loop_results = {}
    gauge = old_factors = local_delivery = True
    for family, c in families.items():
        for count in range(3):
            terms_by_input = []
            for q, k in source_basis:
                terms, good, intact = cycles(q, k, count, c, 'diagonal_first')
                gauge &= good
                old_factors &= intact
                local_delivery &= all(late_labels(s)[0] == (q, q, k+count) for _, s in terms)
                terms_by_input.append(terms)
            cols = [vector(t) for t in terms_by_input]
            expected = {(i, j, (q, q, k+count), (u, u, l+count)): 1
                        for i, (q, k) in enumerate(source_basis) for j, (u, l) in enumerate(source_basis) if q == u}
            end = terms_by_input[0][0][1]
            loop_results[f'{family}_{count}_cycles'] = {
                'full_input_columns': len(cols), 'gram_error': float(gram_error(cols)),
                'reference_error': recovery_error(cols),
                'local_channel_error': distance(local_channel(terms_by_input), expected),
                'birth_grade': len(end['past'])-1, 'native_edges': len(end['edges']),
                'retained_fusion_environments': len(end['provenance']),
                'environment_values_on_equal_stamp_code': list(end['provenance'].values())}

    # Both encodings are globally isometric, but local stamp coherence differs.
    encoding_coherence = {}
    for encoding in ('diagonal_first', 'lexicographic'):
        terms0, _, _ = cycles(0, 0, 1, uniform, encoding)
        terms1, _, _ = cycles(0, 1, 1, uniform, encoding)
        channel = local_channel([terms0, terms1])
        density = np.zeros((2, 2), dtype=complex)
        for (i, j, x, y), a in channel.items():
            density[x[-1]-1, y[-1]-1] += a/2
        encoding_coherence[encoding] = density

    swap_ok = True
    for a, b in itertools.product(range(8), repeat=2):
        r = fiber_rank(a, b, 'diagonal_first')
        swapped = 0 if r == 0 else r+1 if r % 2 else r-1
        swap_ok &= fiber_rank(b, a, 'diagonal_first') == swapped
    # Explicit failure control on a fixed charge sector when E is omitted.
    erased_fiber = [(1+max(a, b)) for a, b in itertools.product(range(2), repeat=2)]
    checks = {
        'both_charged_fusion_encodings_are_full_input_isometries': all(r['gram_error'] < TOL for r in fusion_errors.values()),
        'both_charged_fusion_encodings_recover_arbitrary_reference': all(r['reference_error'] < TOL for r in fusion_errors.values()),
        'all_three_complete_independent_squares_match_on_full_input_columns': all(r['order_error'] < TOL for v in square_results.values() for r in v.values()),
        'all_six_repeated_cycle_maps_are_full_input_isometries': all(r['gram_error'] < TOL for r in loop_results.values()),
        'repeated_cycle_maps_recover_charge_stamp_reference_entanglement': all(r['reference_error'] < TOL for r in loop_results.values()),
        'every_repeated_cycle_stage_matches_native_hasse_and_gauge_contract': gauge,
        'old_native_edges_and_neutral_environments_are_retained_unchanged': old_factors,
        'stamp_is_delivered_on_actual_live_output_without_old_archive_read': local_delivery,
        'late_channel_preserves_stamp_blocks_while_dephasing_source_charge': all(r['local_channel_error'] < TOL for r in loop_results.values()),
        'same_grade_returns_have_distinct_delivered_stamps_and_explicit_environments': all(r['birth_grade'] == 10 and r['retained_fusion_environments'] == int(name.split('_')[1]) for name, r in loop_results.items()),
        'diagonal_first_encoding_has_constant_environment_on_split_copy_code': all(all(v == 0 for v in r['environment_values_on_equal_stamp_code']) for r in loop_results.values()),
        'diagonal_first_encoding_preserves_local_stamp_superposition': np.max(abs(encoding_coherence['diagonal_first']-np.ones((2, 2))/2)) < TOL,
        'lexicographic_control_dephases_local_stamp_superposition': np.max(abs(encoding_coherence['lexicographic']-np.eye(2)/2)) < TOL,
        'stamp_input_exchange_has_fixed_environment_permutation': swap_ok,
        'dropping_fiber_output_identifies_orthogonal_stamp_inputs': len(set(erased_fiber)) < len(erased_fiber),
    }
    paths = ['support_provenance_recurrence_gate.json', 'support_return_memory_access_gate.json',
             'support_split_composition_gate.py', 'support_charged_delivery_protocol_gate.py']
    checks['upstream_candidate_and_access_certificates_pass'] = all(json.loads((HERE/f).read_text())['all_checks_pass'] for f in paths[:2])
    result = {'status': 'charged stamped composition passes with all provenance outputs retained; candidate only, occurrence law open',
              'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
              'full_input_fusion_controls': fusion_errors, 'independent_squares': square_results,
              'same_grade_cycle_controls': loop_results,
              'local_stamp_purity_by_encoding': {name: float(np.trace(rho @ rho).real) for name, rho in encoding_coherence.items()},
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in paths},
              'scope': ['neutral stamps are supplied physical basis factors in this candidate, not the previous formal genealogy handles',
                        'diagonal-first fiber encoding is chosen; other valid dilations can change reduced coherence',
                        'environment factors are fresh at fusion, retained there, and never supplied to later transport inputs',
                        'no occurrence weight, unique stamp update, infinite-state normalizer or physical clock is derived',
                        'finite stamp input windows test the stated local maps; no fundamental finite memory cap is adopted']}
    (HERE/'support_charged_provenance_composition_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
