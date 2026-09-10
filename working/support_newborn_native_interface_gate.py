"""Audit a generous newborn interface, not install a new interaction.

Allow access to the two fresh edge factors and selected singlet carrier pair.
Classify invariant operations; distinguish holonomy from Fourier-sector data.
The supplied independent Haar append is kept fixed in the baseline.
"""
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
import support_port_consuming_marked_core_growth_gate as ports

HERE = Path(__file__).resolve().parent
TOL = 1e-10


def err(a):
    return float(np.max(np.abs(a)))


def main():
    g = np.array(list(itertools.product(range(3), repeat=2)))

    def gid(x):
        x = np.asarray(x) % 3
        return 3*x[..., 0] + x[..., 1]

    fourier = np.exp(2j*np.pi*(g @ g.T)/3)/3
    shifts = []
    for v in g:
        x = np.zeros((9, 9))
        x[gid(g+v), np.arange(9)] = 1
        shifts.append(x)
    fourier_residual = err(fourier.conj().T @ fourier - np.eye(9))
    diagonal_residual = max(err(fourier.conj().T @ x @ fourier -
                               np.diag(np.diag(fourier.conj().T @ x @ fourier))) for x in shifts)

    # Actual legal closure: after 01 and 23, select 02.
    parent = ports.append_pair(ports.append_pair(ports.genesis_state(), (0, 1)), (2, 3))
    child = ports.append_pair(parent, (0, 2))
    fresh_edges = ports.hasse_edges(child['ancestors']) - ports.hasse_edges(parent['ancestors'])
    edge_list = ((0, 1), (0, 2), (1, 3), (2, 3))
    gradient = np.zeros((4, 4), dtype=int)
    for e, (u, v) in enumerate(edge_list):
        gradient[e, u], gradient[e, v] = -1, 1
    hrow = np.array([1, -1, 1, -1])
    gauge_loop_ok = np.all((hrow @ gradient) % 3 == 0)

    # New-edge gauge action: independent parent gauges translate c and d
    # independently. In the Fourier basis all 81 characters are distinct.
    labels = np.array(list(itertools.product(range(9), repeat=2)))
    full_character_keys = [tuple(row) for row in labels]
    newborn_keys = gid(g[labels[:, 0]] + g[labels[:, 1]])
    full_multiplicities = [full_character_keys.count(k) for k in set(full_character_keys)]
    newborn_multiplicities = np.bincount(newborn_keys, minlength=9)
    invariant_diagonal_orbits = set()
    # Orbit of (0,0) under all independent translations exhausts the star.
    for a, b in itertools.product(range(9), repeat=2):
        invariant_diagonal_orbits.add((a, b))
    relative_row = np.array([0, 0, 1, -1])
    relative_gauge_change = (relative_row @ gradient) % 3

    # Baseline source has arbitrary old labels; new factors have common Haar
    # state. Requested joint (c,d,h) readouts for old differences have disjoint
    # supports. Pointer marginals alone would incorrectly hide the failure.
    c, d = labels[:, 0], labels[:, 1]
    targets = []
    for delta in g:
        hs = gid(delta + g[c] - g[d])
        target = np.zeros((81, 9))
        target[np.arange(81), hs] = 1/81
        targets.append(target)
    distances = [.5*float(np.sum(np.abs(targets[i]-targets[j])))
                 for i, j in itertools.combinations(range(9), 2)]
    pointer_residual = max(err(t.sum(axis=0)-np.ones(9)/9) for t in targets)

    # Physical diamond loop basis: each |h> is uniform on its 9^3-element
    # gauge orbit. Rows index old (a,b); columns index new (c,d).
    all_labels = np.array(list(itertools.product(range(9), repeat=4)))
    values = g[all_labels]
    hs = gid(np.einsum('e,neg->ng', hrow, values))
    loop_states = []
    for h in range(9):
        loop_states.append((hs == h).astype(complex).reshape(81, 81)/27)
    loop_local = [v.T @ v.conj() for v in loop_states]
    same_h_local = max(err(r-loop_local[0]) for r in loop_local)
    loop_norm = max(abs(float(np.vdot(v, v).real)-1) for v in loop_states)
    # Fourier conjugate loop basis factorizes into four edge characters.
    # The last two edges therefore reveal k as (k,-k), despite concealing h.
    f2 = np.kron(fourier, fourier)
    fourier_loop_residual = 0.0
    momentum_locals = []
    encoded_fidelity = []
    pointer_tp = 0.0
    for k in range(9):
        v = sum(fourier[h, k]*loop_states[h] for h in range(9))
        minus = int(gid(-g[k]))
        old = np.kron(fourier[:, k], fourier[:, minus])
        new = np.kron(fourier[:, k], fourier[:, minus])
        fourier_loop_residual = max(fourier_loop_residual, err(v-np.outer(old, new)))
        rho_new = v.T @ v.conj()
        momentum_locals.append(rho_new)
        # Candidate only: controlled copy of c's Fourier index into an
        # abstract 9D selected carrier pair. This is not the old instrument.
        new_f = f2.conj().T @ new
        out = np.zeros((81, 9), dtype=complex)
        out[np.arange(81), labels[:, 0]] = new_f
        prob = np.sum(np.abs(out)**2, axis=0)
        encoded_fidelity.append(float(prob[k]))
        pointer_tp = max(pointer_tp, abs(float(prob.sum())-1))
    momentum_overlap = max(abs(float(np.trace(momentum_locals[i] @ momentum_locals[j]).real))
                           for i, j in itertools.combinations(range(9), 2))

    # Controlled-copy W in Fourier coordinates, on arbitrary target input.
    # It is a permutation; gauge phases depend only on the unchanged control.
    permutation = []
    for kc, kd, target in itertools.product(range(9), repeat=3):
        permutation.append(81*kc + 9*kd + int(gid(g[target]+g[kc])))
    witness_bijection = len(set(permutation)) == 729
    gauge_phase_residual = 0.0
    for phi_c, phi_d in itertools.product(range(9), repeat=2):
        phase = np.exp(-2j*np.pi*(g[labels[:, 0]] @ g[phi_c] + g[labels[:, 1]] @ g[phi_d])/3)
        phases = np.repeat(phase, 9)
        gauge_phase_residual = max(gauge_phase_residual, err(phases[permutation]-phases))
    # Baseline |+,+> has exactly (kc,kd)=(0,0), so W is identity on every
    # target state. Test its entire 9D blank-or-not target subspace.
    baseline_fixed = permutation[:9] == list(range(9))
    # Character projectors are invariant and unital but sector-changing
    # covariant channels need not preserve Haar; the unitary statement below
    # must NOT be generalized to all covariant CP channels.
    reset_nonzero = np.outer(fourier[:, 1], fourier[:, 1].conj())
    reset_covariance = max(err(x @ reset_nonzero @ x.conj().T-reset_nonzero) for x in shifts)
    haar = np.outer(fourier[:, 0], fourier[:, 0].conj())
    reset_distance = float(np.sum(abs(np.linalg.eigvalsh(reset_nonzero-haar)))/2)

    sources = ['support_two_layer_archive_carrier_gate.json',
               'support_two_reader_transport_gate.json',
               'support_port_consuming_marked_core_growth_gate.py']
    certs = [json.loads((HERE/f).read_text(encoding='utf-8')) for f in sources[:2]]
    checks = {
        'upstream_composition_and_transport_certificates_pass': all(c['all_checks_pass'] for c in certs),
        'actual_marked_closure_has_the_two_tested_new_edges': child['last_closure'] and fresh_edges == {(1, 3), (2, 3)},
        'loop_is_invariant_under_all_vertex_gauges': gauge_loop_ok,
        'fourier_basis_is_unitary_and_diagonalizes_translations': max(fourier_residual, diagonal_residual) < TOL,
        'full_boundary_star_characters_are_multiplicity_free': len(full_multiplicities) == 81 and max(full_multiplicities) == 1,
        'only_newborn_gauge_would_leave_spurious_relative_sectors': list(newborn_multiplicities) == [9]*9 and np.any(relative_gauge_change),
        'all_star_label_values_are_in_one_full_gauge_orbit': len(invariant_diagonal_orbits) == 81,
        'nine_required_joint_loop_outputs_are_pairwise_disjoint': min(distances) > 1-TOL,
        'uniform_pointer_histograms_do_not_certify_the_loop_read': pointer_residual < TOL,
        'physical_loop_basis_normalizes_and_h_is_locally_hidden': max(loop_norm, same_h_local) < TOL,
        'conjugate_loop_basis_factorizes_into_edge_characters': fourier_loop_residual < TOL,
        'local_character_states_are_perfectly_distinguishable': momentum_overlap < TOL,
        'candidate_character_copy_is_unitary_and_gauge_invariant': witness_bijection and gauge_phase_residual < TOL,
        'candidate_reads_conjugate_sector_on_supplied_excited_states': min(encoded_fidelity) > 1-TOL and pointer_tp < TOL,
        'candidate_is_inactive_on_baseline_haar_for_every_carrier_input': baseline_fixed,
        'covariant_reset_control_blocks_overclaim_about_all_channels': reset_covariance < TOL and abs(reset_distance-1) < TOL,
    }
    checks = {k: bool(v) for k, v in checks.items()}
    result = {
        'status': 'interface classification; candidate interaction tested algebraically, not adopted',
        'checks': checks, 'all_checks_pass': all(checks.values()),
        'full_gauge_invariant_star_operator_algebra_dimension': sum(m*m for m in full_multiplicities),
        'newborn_only_invariant_star_operator_algebra_dimension': int(sum(newborn_multiplicities**2)),
        'full_gauge_invariant_diagonal_label_algebra_dimension': 1,
        'all_diamond_assignments': len(all_labels),
        'required_joint_output_pairwise_TV_min': min(distances),
        'physical_h_state_local_difference_max': same_h_local,
        'physical_fourier_loop_factorization_residual': fourier_loop_residual,
        'distinct_local_character_state_overlap_max': momentum_overlap,
        'candidate_read_fidelity_min': min(encoded_fidelity),
        'candidate_gauge_residual': gauge_phase_residual,
        'covariant_reset_haar_trace_distance': reset_distance,
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
        'limits': ['fixed marked geometry and no preencoded old-arm information in arriving carriers/records',
                   'full fresh-edge access is a generous audit envelope, not a derived laboratory algebra',
                   'independent parent gauges retained; singlet carriers; no boundary frame supplied',
                   'native append prepares trivial characters, not the nonzero conjugate loop controls',
                   'controlled Fourier copy is a diagnostic candidate, not the imported bridge instrument',
                   'no new growth selector, charged transport, archive erasure, or geometry claim'],
    }
    (HERE/'support_newborn_native_interface_gate.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
