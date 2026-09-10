"""Prescribed neutral-pair delivery protocol; no growth selection law.

Sparse basis maps keep every edge and live output. A later pointer copy is
an isometry; tracing that pointer is only a reduced-channel diagnostic.
"""
from copy import deepcopy
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
from support_vertex_intertwiner_signature_gate import G, gid
from support_decoration_extension_fiber_gate import hasse_edges

HERE = Path(__file__).resolve().parent
TOL = 1e-10


def add(a, b):
    return int(gid(G[a]+G[b]))


def start(a, b):
    return {'past': {'s': frozenset()}, 'edges': {},
            'live': {'A': ('s', a), 'B': ('s', b)}, 'pointer': 'blank'}


def birth(state, tokens, event, keep):
    """Only consume named delivered live inputs and create fresh factors."""
    out = deepcopy(state)
    assert event not in out['past']
    owners = {out['live'][t][0] for t in tokens}
    assert len(owners) == 1 or all(u not in out['past'][v] for u in owners for v in owners if u != v)
    # Each distinct owner here really is a maximal parent; no skipped-owner
    # transport is silently covered by this protocol.
    out['past'][event] = frozenset(owners | set().union(*(out['past'][u] for u in owners)))
    by_owner = {u: 0 for u in owners}
    total = 0
    consumed = {t: out['live'].pop(t) for t in tokens}
    for _, (u, q) in consumed.items():
        by_owner[u] = add(by_owner[u], q)
        total = add(total, q)
    for u in owners:
        assert (u, event) not in out['edges']
        out['edges'][u, event] = by_owner[u]
    if keep:
        for t, (_, q) in consumed.items():
            out['live'][t] = (event, q)
    else:
        out['live']['T'] = (event, total)
    return out


def canonical(state):
    return (tuple(sorted((v, tuple(sorted(p))) for v, p in state['past'].items())),
            tuple(sorted(state['edges'].items())), tuple(sorted(state['live'].items())), state['pointer'])


def coefficients(state):
    result = {v: np.zeros(2, dtype=int) for v in state['past']}
    for (u, v), q in state['edges'].items():
        result[u] += G[q]
        result[v] -= G[q]
    for v, q in state['live'].values():
        result[v] += G[q]
    return {v: tuple(k % 3) for v, k in result.items()}


def run(a, b, retained, read, reverse=False):
    s = start(a, b)
    stages = [s]
    arms = [('B', 'v'), ('A', 'u')] if reverse else [('A', 'u'), ('B', 'v')]
    for token, event in arms:
        s = birth(s, [token], event, True)
        stages.append(s)
    s = birth(s, ['A', 'B'], 'x', retained)
    stages.append(s)
    # Final z is a transport-plus-optional-read event with parent x in both
    # protocols. No operation here reads old diamond edge factors.
    s = birth(s, ['A', 'B'] if retained else ['T'], 'z', retained)
    stages.append(s)
    if read:
        s = deepcopy(s)
        s['pointer'] = s['live']['A' if retained else 'T'][1]
        stages.append(s)
    return s, stages


def reduced_code(rho, labels):
    """Trace complementary factors whose basis columns are labeled here.

    The retained orthonormal output code has the same logical input indices;
    its matrix entries acquire the exact complementary-label Gram matrix.
    """
    overlap = np.array([[a == b for b in labels] for a in labels], dtype=int)
    return rho * overlap


def err(v):
    return float(np.max(abs(v)))


def main():
    square_ok = True
    gauge_ok = True
    archive_ok = True
    geometry_ok = True
    schemas_ok = True
    isometries_ok = True
    source_columns = list(itertools.product(range(9), repeat=2))
    edge_order = (('s', 'u'), ('s', 'v'), ('u', 'x'), ('v', 'x'), ('x', 'z'))
    for retained, read in itertools.product((False, True), repeat=2):
        outputs = []
        for a, b in source_columns:
            end, stages = run(a, b, retained, read)
            reversed_end, _ = run(a, b, retained, read, True)
            square_ok &= canonical(end) == canonical(reversed_end)
            outputs.append(canonical(end))
            for stage in stages:
                coeff = coefficients(stage)
                gauge_ok &= all(c == tuple(G[add(a, b)] if v == 's' else G[0]) for v, c in coeff.items())
            for before, after in zip(stages, stages[1:]):
                archive_ok &= all(after['edges'][e] == k for e, k in before['edges'].items())
            geometry_ok &= set(end['edges']) == set(edge_order) and end['past']['z'] == frozenset(('s', 'u', 'v', 'x'))
            names = ('s', 'u', 'v', 'x', 'z')
            past = tuple(sum(1 << names.index(u) for u in end['past'][v]) for v in names)
            geometry_ok &= {(names[u], names[v]) for u, v in hasse_edges(past)} == set(edge_order)
            schemas_ok &= tuple(end['edges'][e] for e in edge_order) == (a, b, a, b, add(a, b))
        # Sparse map sends all 81 orthonormal columns to distinct unit basis
        # columns, certifying isometry on arbitrary inputs/references.
        isometries_ok &= len(set(outputs)) == 81

    # The neutral pair code is globally gauge invariant already at s.
    neutral = [(q, int(gid(-G[q]))) for q in range(9)]
    accessible_labels = {}
    archive_labels = {}
    pointer_labels = {}
    for retained in (False, True):
        ends = [run(a, b, retained, False)[0] for a, b in neutral]
        accessible_labels[retained] = [(e['edges']['x', 'z'], tuple(sorted(e['live'].items()))) for e in ends]
        archive_labels[retained] = [tuple(sorted(e['edges'].items())) for e in ends]
        pointer_labels[retained] = [run(a, b, retained, True)[0]['pointer'] for a, b in neutral]

    plus = np.ones(9)/3
    vacuum = np.eye(9)[0]
    states = {'coherent_neutral': np.outer(plus, plus),
              'incoherent_neutral': np.eye(9)/9,
              'trivial_neutral': np.outer(vacuum, vacuum)}
    fourier = np.exp(2j*np.pi*(G @ G.T)/3)/3
    results = {}
    archive_read_residual = 0.0
    pointer_tp_residual = 0.0
    for name, rho in states.items():
        results[name] = {}
        for retained in (False, True):
            # Old diamond Fourier code |q,-q,q,-q>, last edge is Haar.
            # Compact live labels coincide; retained labels distinguish q.
            edge_rho = reduced_code(rho, accessible_labels[retained])
            h_prob = np.diag(fourier @ edge_rho @ fourier.conj().T).real
            outcome = np.zeros(9)
            for q, r in enumerate(pointer_labels[retained]):
                outcome[r] += float(rho[q, q].real)
            pointer_tp_residual = max(pointer_tp_residual, abs(float(outcome.sum())-1))
            after_ignoring_pointer = reduced_code(rho, pointer_labels[retained])
            edge_after = reduced_code(after_ignoring_pointer, accessible_labels[retained])
            archive_read_residual = max(archive_read_residual, err(edge_after-edge_rho))
            results[name]['retained' if retained else 'compact'] = {
                'archive_purity': float(np.trace(edge_rho @ edge_rho).real),
                'archive_holonomy_zero_probability': float(h_prob[0]),
                'record_probabilities': outcome.tolist(),
                'full_state_purity_with_coherent_pointer_retained': float(np.trace(rho @ rho).real),
                'nonpointer_state_purity_if_pointer_ignored': float(np.trace(after_ignoring_pointer @ after_ignoring_pointer).real),
            }

    # Outcome effects pulled back to the entire neutral code. Complete
    # instruments, no postselection: retained reads q, compact reads total 0.
    complete_effect_residual = 0.0
    for retained in (False, True):
        effects = [np.diag([int(p == r) for p in pointer_labels[retained]]) for r in range(9)]
        complete_effect_residual = max(complete_effect_residual, err(sum(effects)-np.eye(9)))
        full_labels = [run(a, b, retained, True)[0]['pointer'] for a, b in source_columns]
        full_effects = [np.diag([int(p == r) for p in full_labels]) for r in range(9)]
        complete_effect_residual = max(complete_effect_residual, err(sum(full_effects)-np.eye(81)))

    # Arbitrary complex reference state in the neutral code: sparse column
    # map followed by its left inverse recovers every coefficient, including
    # when the pointer is retained. No dense exponential tensor is required.
    rng = np.random.default_rng(9042026)
    ref = rng.normal(size=(3, 9)) + 1j*rng.normal(size=(3, 9))
    ref /= np.linalg.norm(ref)
    reference_residual = 0.0
    for retained, read in itertools.product((False, True), repeat=2):
        labels = [canonical(run(a, b, retained, read)[0]) for a, b in neutral]
        out = {label: ref[:, q].copy() for q, label in enumerate(labels)}
        recovered = np.column_stack([out[label] for label in labels])
        reference_residual = max(reference_residual, err(recovered-ref))

    paths = ['support_vertex_intertwiner_signature_gate.json',
             'support_vertex_intertwiner_signature_gate.py',
             'support_newborn_native_interface_gate.json',
             'support_decoration_extension_fiber_gate.py']
    upstream = [json.loads((HERE/f).read_text(encoding='utf-8')) for f in (paths[0], paths[2])]
    coherent = results['coherent_neutral']
    mixture = results['incoherent_neutral']
    trivial = results['trivial_neutral']
    checks = {
        'upstream_signature_and_interface_certificates_pass': all(p['all_checks_pass'] for p in upstream),
        'independent_arm_orders_agree_in_all_81_columns_and_settings': square_ok,
        'every_stage_matches_all_boundary_gauge_characters': gauge_ok,
        'older_edge_factors_are_never_overwritten': archive_ok,
        'both_protocols_have_the_same_five_event_hasse_geometry': geometry_ok,
        'sequential_maps_produce_the_predicted_edge_characters': schemas_ok,
        'all_four_complete_endpoint_maps_are_isometric': isometries_ok,
        'compact_late_interface_identical_for_nine_neutral_charge_inputs': len(set(accessible_labels[False])) == 1,
        'retained_late_interface_distinguishes_all_nine_charge_inputs': len(set(accessible_labels[True])) == 9,
        'complete_archive_columns_distinguish_inputs_in_both_protocols': all(len(set(v)) == 9 for v in archive_labels.values()),
        'later_read_uses_delivered_live_values_with_complete_effects': complete_effect_residual < TOL and pointer_tp_residual < TOL,
        'coherent_compact_join_yields_pure_flat_loop_archive': abs(coherent['compact']['archive_purity']-1) < TOL and abs(coherent['compact']['archive_holonomy_zero_probability']-1) < TOL,
        'retained_live_record_changes_reduced_archive_not_complete_information': abs(coherent['retained']['archive_purity']-1/9) < TOL and abs(coherent['retained']['archive_holonomy_zero_probability']-1/9) < TOL,
        'coherent_and_mixed_sources_have_identical_charge_record_statistics': coherent['retained']['record_probabilities'] == mixture['retained']['record_probabilities'],
        'incoherent_source_does_not_produce_flat_compact_archive': abs(mixture['compact']['archive_holonomy_zero_probability']-1/9) < TOL,
        'trivial_pair_stays_haar_and_gives_trivial_read_in_both_protocols': all(abs(v['archive_holonomy_zero_probability']-1/9) < TOL and v['record_probabilities'][0] == 1 for v in trivial.values()),
        'optional_read_leaves_archive_marginal_unchanged': archive_read_residual < TOL,
        'ignoring_retained_pointer_has_explicit_coherence_cost': abs(coherent['retained']['nonpointer_state_purity_if_pointer_ignored']-1/9) < TOL and abs(coherent['retained']['full_state_purity_with_coherent_pointer_retained']-1) < TOL,
        'arbitrary_complex_reference_recovers_when_all_outputs_retained': reference_residual < TOL,
    }
    checks = {k: bool(v) for k, v in checks.items()}
    result = {'status': 'prescribed charged-delivery benchmark; state and geometry supplied',
              'checks': checks, 'all_checks_pass': all(checks.values()),
              'basis_columns_per_protocol_setting': 81, 'protocol_settings': 4,
              'edge_order': edge_order, 'source_controls': results,
              'archive_optional_read_residual': archive_read_residual,
              'reference_recovery_residual': reference_residual,
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in paths},
              'scope': ['five prescribed events, not a chosen number of fundamental event types',
                        'two regular charged carriers and neutral source state supplied',
                        'coherent pointer is retained; pointer trace is diagnostic, not physical erasure',
                        'archived loop holonomy is a global diagnostic, not an observable delivered to z',
                        'zero-phase representatives chosen; no amplitudes or growth selector derived',
                        'no independent Haar append, old four-port process, or native loop-publication claim imported']}
    (HERE/'support_charged_delivery_protocol_gate.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
