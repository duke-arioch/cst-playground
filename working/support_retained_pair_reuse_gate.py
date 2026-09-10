"""Two prescribed charged cycles, fixed live pair, no source reset.

Mixers act unitarily on the co-located neutral multiplicity space. Identity,
Fourier and permutation-symmetric reflection are supplied controls, not laws.
"""
from copy import deepcopy
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
import support_charged_delivery_protocol_gate as first
from support_decoration_extension_fiber_gate import hasse_edges

HERE = Path(__file__).resolve().parent
G, gid = first.G, first.gid
TOL = 1e-10


def err(x):
    return float(np.max(abs(x)))


def entropy(p):
    p = np.asarray(p)
    p = p[p > 1e-14]
    return float(-np.sum(p*np.log2(p)))


def mutual(p):
    return entropy(p.sum(axis=0))+entropy(p.sum(axis=1))-entropy(p.ravel())


def second_branch(q, r, read1, read2, reverse=False):
    state, _ = first.run(q, int(gid(-G[q])), True, read1)
    old = deepcopy(state)
    # This is one basis branch of the neutral unitary, with amplitude U[r,q].
    # Its full linear extension and unitarity are checked separately below.
    state['live']['A'] = ('z', r)
    state['live']['B'] = ('z', int(gid(-G[r])))
    state['second_pointer'] = 'blank'
    stages = [old, deepcopy(state)]
    arms = [('B', 'v2'), ('A', 'u2')] if reverse else [('A', 'u2'), ('B', 'v2')]
    for token, event in arms:
        state = first.birth(state, [token], event, True)
        stages.append(state)
    state = first.birth(state, ['A', 'B'], 'x2', True)
    stages.append(state)
    state = first.birth(state, ['A', 'B'], 'z2', True)
    stages.append(state)
    if read2:
        state = deepcopy(state)
        state['second_pointer'] = state['live']['A'][1]
        stages.append(state)
    return state, stages


def key(s):
    return first.canonical(s), s['second_pointer']


def main():
    f = np.exp(2j*np.pi*(G @ G.T)/3)/3
    plus = np.ones(9)/3
    mixers = {'identity': np.eye(9), 'fourier': f,
              'symmetric_reflection': np.eye(9)-2*np.outer(plus, plus)}
    neutral_indices = [9*q+int(gid(-G[q])) for q in range(9)]
    unitary_residual = 0.0
    gauge_residual = 0.0
    symmetry_residual = {}
    gl = []
    for entries in itertools.product(range(3), repeat=4):
        m = np.array(entries).reshape(2, 2)
        if round(np.linalg.det(m)) % 3:
            gl.append(m)
    for name, u in mixers.items():
        # Extend by identity on the other eight total-charge sectors.
        extended = np.eye(81, dtype=complex)
        extended[np.ix_(neutral_indices, neutral_indices)] = u
        unitary_residual = max(unitary_residual, err(extended.conj().T @ extended-np.eye(81)))
        for phi in G:
            phase = np.array([np.exp(2j*np.pi*((a+b) @ phi)/3) for a in G for b in G])
            gauge_residual = max(gauge_residual, err(phase[:, None]*extended-extended*phase[None, :]))
        symmetry_residual[name] = max(err(u[np.ix_(gid(G @ m.T), gid(G @ m.T))]-u) for m in gl)

    square_ok = gauge_ok = records_ok = history_ok = resources_ok = geometry_ok = True
    endpoints = {}
    nodes = ('s', 'u', 'v', 'x', 'z', 'u2', 'v2', 'x2', 'z2')
    for read1, read2 in itertools.product((False, True), repeat=2):
        labels = []
        for q, r in itertools.product(range(9), repeat=2):
            end, stages = second_branch(q, r, read1, read2)
            reverse, _ = second_branch(q, r, read1, read2, True)
            square_ok &= key(end) == key(reverse)
            labels.append(key(end))
            for stage in stages:
                resources_ok &= set(stage['live']) == {'A', 'B'}
                gauge_ok &= all(c == (0, 0) for c in first.coefficients(stage).values())
                records_ok &= stage['pointer'] == (q if read1 else 'blank')
            for before, after in zip(stages, stages[1:]):
                history_ok &= all(after['edges'][e] == k for e, k in before['edges'].items())
            past = tuple(sum(1 << nodes.index(v) for v in end['past'][n]) for n in nodes)
            geometry_ok &= len(end['edges']) == 10 and {(nodes[a], nodes[b]) for a, b in hasse_edges(past)} == set(end['edges'])
        assert len(set(labels)) == 81
        endpoints[read1, read2] = labels

    # Full endpoint basis indices (q,r) include both archives and all live
    # outputs/pointers. W maps |q> to sum_r U[r,q]|q,r,...>.
    isometry_residual = 0.0
    reference_residual = 0.0
    rng = np.random.default_rng(20260904)
    ref = rng.normal(size=(3, 9))+1j*rng.normal(size=(3, 9))
    ref /= np.linalg.norm(ref)
    for u in mixers.values():
        w = np.zeros((81, 9), dtype=complex)
        for q, r in itertools.product(range(9), repeat=2):
            w[9*q+r, q] = u[r, q]
        isometry_residual = max(isometry_residual, err(w.conj().T @ w-np.eye(9)))
        for labels in endpoints.values():
            assert len(set(labels)) == 81
            reference_residual = max(reference_residual, err((ref @ w.T) @ w.conj()-ref))

    vac = np.eye(9)[0]
    states = {'coherent': np.outer(plus, plus), 'mixture': np.eye(9)/9,
              'trivial': np.outer(vac, vac)}
    rows = {}
    old_archive_residual = 0.0
    pointer_effect_residual = 0.0
    future_read_residual = 0.0
    for name, u in mixers.items():
        rows[name] = {}
        for state_name, rho in states.items():
            prior = np.diag(rho).real
            joint_charge = prior[:, None]*abs(u.T)**2
            h_conditional = entropy(joint_charge.ravel())-entropy(prior)
            future_p = joint_charge.sum(axis=0)
            # Do not discard a record in the implementation. Partial traces
            # here classify the accessible state and global correlation reads.
            records = {}
            for read1, read2 in itertools.product((False, True), repeat=2):
                a = np.einsum('qp,rq,sp->qrps', rho, u, u.conj())
                a *= np.eye(9)[None, :, None, :]  # final live pair labels r
                if read1:
                    a *= np.eye(9)[:, None, :, None]  # retained first pointer
                # A second pointer repeats r, already present in live output;
                # tracing it has no further effect on this archive restriction.
                old_marginal = np.trace(a, axis1=1, axis2=3)
                old_archive_residual = max(old_archive_residual, err(old_marginal-np.diag(np.diag(rho))))
                mixed = np.zeros((9, 9))  # old loop holonomy h1 vs new character r
                for r in range(9):
                    mixed[:, r] = np.diag(f @ a[:, r, :, r] @ f.conj().T).real
                records[f'{int(read1)}{int(read2)}'] = {
                    'old_holonomy_new_character_MI_bits': mutual(mixed),
                    'P_old_h_equals_minus_new_character': float(sum(mixed[int(gid(-G[r])), r] for r in range(9))),
                    'joint_archive_purity': float(np.trace(a.reshape(81, 81) @ a.reshape(81, 81)).real),
                }
                future_read_residual = max(future_read_residual, err(mixed.sum(axis=0)-future_p))
            effects = [np.diag(abs(u[r, :])**2) for r in range(9)]
            pointer_effect_residual = max(pointer_effect_residual, err(sum(effects)-np.eye(9)))
            rows[name][state_name] = {
                'conditional_new_charge_entropy_bits': h_conditional,
                'charge_change_probability': float(1-np.trace(joint_charge)),
                'late_charge_probabilities': future_p.tolist(),
                'read_settings_first_then_second': records,
            }

    # No local reset: maximally mixed live input stays mixed under each unitary;
    # no preparation of a replacement pure pair is used after the first cycle.
    mixed_live_residual = max(err(u @ (np.eye(9)/9) @ u.conj().T-np.eye(9)/9) for u in mixers.values())
    max_entropy = np.log2(9)
    fc = rows['fourier']['coherent']['read_settings_first_then_second']
    checks = {
        'all_full_pair_mixers_are_unitary_without_ancilla_reset': unitary_residual < TOL,
        'all_mixers_preserve_co_located_total_gauge_charge': gauge_residual < TOL,
        'symmetric_reflection_respects_all_48_character_automorphisms': symmetry_residual['symmetric_reflection'] < TOL,
        'fourier_is_not_promoted_to_same_action_gl2_covariant_law': symmetry_residual['fourier'] > .1,
        'second_arm_orders_agree_for_all_basis_branches_and_read_settings': square_ok,
        'both_original_live_tokens_are_reused_at_every_stage': resources_ok,
        'all_stage_gauge_coefficients_are_neutral': gauge_ok,
        'first_pointer_is_retained_unchanged': records_ok,
        'no_old_edge_is_overwritten': history_ok,
        'same_nine_event_ten_edge_hasse_support_is_used': geometry_ok,
        'complete_two_cycle_maps_are_isometric': isometry_residual < TOL,
        'arbitrary_complex_reference_is_preserved_with_all_outputs': reference_residual < TOL,
        'identity_only_replays_the_old_charge': abs(rows['identity']['coherent']['conditional_new_charge_entropy_bits']) < TOL,
        'fourier_produces_nine_possible_new_labels_for_fixed_old_label': abs(rows['fourier']['trivial']['conditional_new_charge_entropy_bits']-max_entropy) < TOL,
        'symmetric_mixer_is_nontrivial_without_preferred_charge_direction': rows['symmetric_reflection']['trivial']['charge_change_probability'] > .3,
        'old_archive_marginal_unchanged_under_mixing_and_later_reads': old_archive_residual < TOL,
        'all_second_record_effects_normalize': pointer_effect_residual < TOL,
        'first_read_changes_no_future_local_charge_statistics': future_read_residual < TOL,
        'coherent_joint_witness_survives_without_first_pointer': abs(fc['00']['P_old_h_equals_minus_new_character']-1) < TOL,
        'first_pointer_removes_that_reduced_joint_interference': abs(fc['10']['old_holonomy_new_character_MI_bits']) < TOL,
        'incoherent_control_has_no_same_joint_interference': abs(rows['fourier']['mixture']['read_settings_first_then_second']['00']['old_holonomy_new_character_MI_bits']) < TOL,
        'unitary_mixing_does_not_purify_the_mixed_live_pair': mixed_live_residual < TOL,
    }
    paths = ['support_charged_delivery_protocol_gate.json', 'support_charged_delivery_protocol_gate.py',
             'support_vertex_intertwiner_signature_gate.py']
    checks['upstream_protocol_certificate_passes'] = json.loads((HERE/paths[0]).read_text(encoding='utf-8'))['all_checks_pass']
    checks = {k: bool(v) for k, v in checks.items()}
    payload = {'status': 'two-cycle resource-reuse benchmark; all mixers and support supplied',
               'checks': checks, 'all_checks_pass': all(checks.values()),
               'mixers': rows, 'same_action_GL2_commutator_residuals': symmetry_residual,
               'unitarity_residual': unitary_residual, 'complete_isometry_residual': isometry_residual,
               'old_archive_marginal_residual': old_archive_residual,
               'reference_recovery_residual': reference_residual,
               'source_sha256': {p: hashlib.sha256((HERE/p).read_bytes()).hexdigest() for p in paths},
               'scope': ['no new charged source or live carrier; retained two regular carriers reused',
                         'fresh native archive edges and optional blank pointer factors are explicit outputs',
                         'neutral-sector mixing is an added supplied operation, not derived from covariance',
                         'mixing is incorporated at the first read/continuation event z by a specified order',
                         'old holonomy is a global archive diagnostic, not available to the late local reader',
                         'no Markov claim for the complete quantum state or autonomous growth law']}
    (HERE/'support_retained_pair_reuse_gate.json').write_text(json.dumps(payload, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in payload.items() if k != 'mixers'}, indent=2))
    print(json.dumps({n: {'H_new_given_old': v['trivial']['conditional_new_charge_entropy_bits'],
                          'P_change_from_zero': v['trivial']['charge_change_probability']} for n, v in rows.items()}, indent=2))
    assert payload['all_checks_pass']


if __name__ == '__main__':
    main()
