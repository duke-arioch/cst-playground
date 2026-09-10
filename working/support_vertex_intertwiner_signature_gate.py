"""Finite abelian vertex signatures; no charged model or amplitudes adopted.

Character convention: matter at v has phase +q.phi_v; an edge Fourier
character k on u->v has phase k.(phi_u-phi_v). All arithmetic is F3^2.
"""
from collections import Counter
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
import support_port_consuming_marked_core_growth_gate as ports

HERE = Path(__file__).resolve().parent
TOL = 1e-10
G = np.array(list(itertools.product(range(3), repeat=2)), dtype=int)


def gid(v):
    v = np.asarray(v) % 3
    return 3*v[..., 0] + v[..., 1]


def key(*charges):
    return tuple(int(gid(q)) for q in charges)


def err(v):
    return float(np.max(abs(v)))


def main():
    # At independent parents u,v: input characters (q,r,0). Output with
    # two new edges and one x-carrier: (kc,kd,t-kc-kd).
    zero = G[0]
    output = Counter(key(G[c], G[d], G[t]-G[c]-G[d])
                     for c, d, t in itertools.product(range(9), repeat=3))
    input_independent = Counter(key(G[q], G[r], zero)
                                for q, r in itertools.product(range(9), repeat=2))
    join_multiplicities = [output[k] for k in input_independent]
    # Explicit canonical representative: all allowed scalar phases set to 1.
    join = np.zeros((729, 81), dtype=complex)
    for q, r in itertools.product(range(9), repeat=2):
        t = int(gid(G[q]+G[r]))
        join[81*q+9*r+t, 9*q+r] = 1
    join_iso = err(join.conj().T @ join-np.eye(81))
    # Full group phase intertwining, evaluated on every nonzero column.
    gauge_residual = 0.0
    for pu, pv, px in itertools.product(G, repeat=3):
        for q, r in itertools.product(range(9), repeat=2):
            t = G[int(gid(G[q]+G[r]))]
            in_exp = (G[q] @ pu + G[r] @ pv) % 3
            out_exp = (G[q] @ (pu-px) + G[r] @ (pv-px) + t @ px) % 3
            gauge_residual = max(gauge_residual, abs(int(in_exp)-int(out_exp)))

    # A neutral or newborn-only charged input cannot generate nonzero edge
    # character while matching the independent parent gauges.
    newborn_only_allowed = []
    for incoming_x in range(9):
        entries = [(c, d, t) for c, d, t in itertools.product(range(9), repeat=3)
                   if key(G[c], G[d], G[t]-G[c]-G[d]) == (0, 0, incoming_x)]
        newborn_only_allowed.append(entries)

    # Same-owner input pair has only total character t, with multiplicity 9.
    # One new edge and a minimal outgoing regular carrier: multiplicity 1.
    same_input = Counter(key(G[q]+G[r], zero) for q, r in itertools.product(range(9), repeat=2))
    same_output = Counter(key(G[c], G[t]-G[c]) for c, t in itertools.product(range(9), repeat=2))
    same_deficits = [same_input[k]-same_output[k] for k in same_input]
    # Bad sum-only compression explicitly loses orthogonality.
    bad = np.zeros((81, 81))
    for q, r in itertools.product(range(9), repeat=2):
        t = int(gid(G[q]+G[r]))
        bad[9*t+t, 9*q+r] = 1
    bad_iso = err(bad.T @ bad-np.eye(81))
    # Retaining both charged factors fixes the same-owner map. Fresh k=q+r,
    # both outputs now at x. No old archive/control or hidden sink involved.
    keep = np.zeros((729, 81))
    for q, r in itertools.product(range(9), repeat=2):
        t = int(gid(G[q]+G[r]))
        keep[81*t+9*q+r, 9*q+r] = 1
    keep_iso = err(keep.T @ keep-np.eye(81))
    keep_charge_ok = all(key(G[q]+G[r], zero) == key(G[t], G[q]+G[r]-G[t])
                         for q, r in itertools.product(range(9), repeat=2)
                         for t in [int(gid(G[q]+G[r]))])

    # One-input transport to a successor is independently a closed isometry.
    transport = np.zeros((81, 9))
    for q in range(9):
        transport[9*q+q, q] = 1
    transport_iso = err(transport.T @ transport-np.eye(9))
    # An actual old-fixture repeat illustrates geometry only, not adoption of
    # its four qutrit carrier dimensions for these regular-representation tests.
    source = ports.append_pair(ports.append_pair(ports.genesis_state(), (0, 1)), (2, 3))
    cap = ports.append_pair(source, (0, 2))
    repeat = ports.append_pair(cap, (0, 2))
    two_edges = ports.hasse_edges(cap['ancestors'])-ports.hasse_edges(source['ancestors'])
    one_edge = ports.hasse_edges(repeat['ancestors'])-ports.hasse_edges(cap['ancestors'])

    # Boundary-charge conservation need not mean live subsystem quantum
    # information retention. Join on fixed-total input entangled with reference.
    reference_input = np.zeros((9, 81), dtype=complex)
    for q in range(9):
        r = int(gid(-G[q]))
        reference_input[q, 9*q+r] = 1/3
    state = reference_input @ join.T
    norm = float(np.vdot(state, state).real)
    # Shape: reference, fresh c,d pair, outgoing total-charge carrier.
    state = state.reshape(9, 81, 9)
    live = np.einsum('ret,reu->tu', state, state.conj())
    reference = np.einsum('ret,set->rs', state, state.conj())
    live_blank_residual = err(live-np.diag([1]+[0]*8))
    reference_residual = err(reference-np.eye(9)/9)
    # Left inverse on the image certifies preservation of the full reference
    # state, although the live output alone carries no relative-charge qudit.
    recovery_residual = err((reference_input @ join.T) @ join.conj()-reference_input)

    # Representation-support examples (multiplicity-free), no dimension chosen
    # as fundamental. For independent parents outgoing support must contain A+B.
    def sumset(a, b):
        return sorted({int(gid(G[q]+G[r])) for q in a for r in b})

    examples = []
    for name, a, b in [('singlet', [0], [0]),
                       ('chosen_two_level_neutral_pair', [0, 1], [0, 2]),
                       ('chosen_character_line', [0, 1, 2], [0, 1, 2]),
                       ('full_regular', list(range(9)), list(range(9)))]:
        examples.append({'name': name, 'input_supports': [a, b],
                         'minimal_outgoing_support': sumset(a, b),
                         'input_dimensions': [len(a), len(b)],
                         'outgoing_dimension': len(sumset(a, b))})
    # All 48 invertible F3 matrices, acting on character coordinates. GL2
    # covariance here is a diagnostic optional symmetry, not a selected axiom.
    gl = []
    for values in itertools.product(range(3), repeat=4):
        m = np.array(values).reshape(2, 2)
        if round(np.linalg.det(m)) % 3:
            gl.append(m)
    nonzero_orbit = {int(gid(m @ G[1])) for m in gl}
    gl_intertwiner_ok = all(int(gid(m @ ((G[q]+G[r]) % 3))) ==
                            int(gid((m @ G[q]) + (m @ G[r])))
                            for m in gl for q, r in itertools.product(range(9), repeat=2))
    swap_ok = all(int(gid(G[q]+G[r])) == int(gid(G[r]+G[q]))
                  for q, r in itertools.product(range(9), repeat=2))
    # There are still gauge-allowed independent phases per (q,r). Exhibit
    # a nonconstant one, not a second selected law.
    phases = np.exp(2j*np.pi*np.arange(81)/81)
    phase_join = join*phases[None, :]
    phase_iso = err(phase_join.conj().T @ phase_join-np.eye(81))

    source_paths = ['support_newborn_native_interface_gate.json',
                    'support_port_consuming_marked_core_growth_gate.py',
                    'operational_system_specification.md']
    cert = json.loads((HERE/source_paths[0]).read_text(encoding='utf-8'))
    checks = {
        'upstream_interface_certificate_passes': cert['all_checks_pass'],
        'newborn_only_charging_leaves_both_edge_characters_zero': all(e == [(0, 0, q)] for q, e in enumerate(newborn_only_allowed)),
        'independent_parent_input_blocks_have_unique_minimal_target': join_multiplicities == [1]*81,
        'join_representative_is_isometric': join_iso < TOL,
        'join_matches_every_independent_boundary_gauge': gauge_residual == 0,
        'same_owner_pair_has_ninefold_input_multiplicity': list(same_input.values()) == [9]*9,
        'same_owner_minimal_output_has_deficit_eight_per_sector': same_deficits == [8]*9,
        'bad_same_owner_compression_is_not_isometric': bad_iso > .5,
        'same_owner_pair_retention_is_isometric_and_intertwines': keep_iso < TOL and keep_charge_ok,
        'one_input_transport_is_isometric': transport_iso < TOL,
        'actual_marked_fixture_exhibits_two_then_one_new_edges': len(two_edges) == 2 and one_edge == {(3, 4)},
        'join_preserves_full_reference_information': abs(norm-1) < TOL and recovery_residual < TOL and reference_residual < TOL,
        'fixed_total_join_outputs_blank_live_charge_not_the_relative_qudit': live_blank_residual < TOL,
        'two_level_and_line_and_regular_support_prices_are_explicit': [e['outgoing_dimension'] for e in examples] == [1, 3, 3, 9],
        'all_nonzero_characters_form_one_gl2_orbit': len(gl) == 48 and nonzero_orbit == set(range(1, 9)),
        'canonical_join_is_parent_exchange_and_character_gl2_covariant': swap_ok and gl_intertwiner_ok,
        'gauge_symmetry_does_not_fix_join_phases': phase_iso < TOL and err(phases-phases[0]) > 1,
    }
    checks = {k: bool(v) for k, v in checks.items()}
    result = {
        'status': 'representation signature classification with finite witness maps; not an adopted growth model',
        'checks': checks, 'all_checks_pass': all(checks.values()),
        'independent_parent_blocks': len(input_independent),
        'independent_parent_block_target_multiplicity': sorted(set(join_multiplicities)),
        'same_owner_input_multiplicity_per_total': 9,
        'same_owner_minimal_output_multiplicity_per_total': 1,
        'same_owner_minimal_retained_live_dimension': 81,
        'join_isometry_residual': join_iso, 'gauge_residual': gauge_residual,
        'bad_compression_gram_residual': bad_iso,
        'retaining_pair_isometry_residual': keep_iso,
        'full_reference_recovery_residual': recovery_residual,
        'fixed_total_live_blank_residual': live_blank_residual,
        'support_examples': examples,
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in source_paths},
        'scope': ['G=F3^2 character charges are not the unsigned native incidence views',
                  'regular charged carriers have dimension nine each, unlike the old qutrit ports',
                  'transport changes ownership and fresh-edge preparation, not older archive factors',
                  'join representative chooses allowed phases; amplitudes and occurrence rules remain open',
                  'two-to-one fusion and two-output retention are different capability signatures',
                  'no source preparation, full multi-event protocol, record trigger, or geometry law installed'],
    }
    (HERE/'support_vertex_intertwiner_signature_gate.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
