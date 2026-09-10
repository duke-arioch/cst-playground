"""All-finite-depth formulas plus bounded checks of the fixed-cycle model.

Classical character chains, the live CPTP channel and the coherent history
are different descriptions. A shared |U|^2 need not identify quantum maps.
"""
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
from support_vertex_intertwiner_signature_gate import G

HERE = Path(__file__).resolve().parent
TOL = 1e-10


def err(x):
    return float(np.max(abs(x)))


def main():
    plus = np.ones(9)/3
    j = np.outer(plus, plus)
    f = np.exp(2j*np.pi*(G @ G.T)/3)/3

    def family(theta):
        return np.eye(9)+(np.exp(1j*theta)-1)*j

    mixers = {'identity': np.eye(9), 'fourier': f,
              'reflection': family(np.pi), 'phase_plus': family(np.pi/2),
              'phase_minus': family(-np.pi/2)}
    rng = np.random.default_rng(9142026)
    raw = rng.normal(size=(9, 9))+1j*rng.normal(size=(9, 9))
    generic = raw @ raw.conj().T
    generic /= np.trace(generic)
    states = {'coherent': j, 'mixture': np.eye(9)/9,
              'trivial': np.diag([1]+[0]*8), 'generic': generic}
    norm_res = marginal_res = projection_res = double_res = iso_res = 0.0
    read_subset_res = 0.0
    depth_counts = {}
    for name, u in mixers.items():
        p = abs(u)**2  # column convention: destination r, source q
        double_res = max(double_res, err(p.sum(axis=0)-1), err(p.sum(axis=1)-1))
        # Histories q0,...,q_(n-1), before discarding any history variable.
        paths = np.arange(9).reshape(9, 1)
        amplitudes = np.ones(9, dtype=complex)
        for depth in range(1, 6):
            depth_counts[depth] = len(paths)
            gram_diag = np.bincount(paths[:, 0], weights=abs(amplitudes)**2, minlength=9)
            # Initial q0 is an orthogonal archived factor, so off-diagonal
            # Gram entries vanish exactly. This certifies all-input isometry.
            iso_res = max(iso_res, err(gram_diag-1))
            for rho in states.values():
                p0 = np.diag(rho).real.astype(float)
                weights = p0[paths[:, 0]]*abs(amplitudes)**2
                norm_res = max(norm_res, abs(float(weights.sum())-1))
                final = np.bincount(paths[:, -1], weights=weights, minlength=9)
                marginal_res = max(marginal_res, err(final-np.linalg.matrix_power(p, depth-1) @ p0))
                if depth > 1:
                    # Removing the final coordinate gives the shorter cylinder
                    # probability, independently of the coherent amplitudes.
                    old_paths = paths[::9, :-1]
                    old_prob = p0[old_paths[:, 0]].copy()
                    for t in range(1, depth-1):
                        old_prob *= p[old_paths[:, t], old_paths[:, t-1]]
                    projection_res = max(projection_res, err(weights.reshape(-1, 9).sum(axis=1)-old_prob))
                if depth == 3:
                    # Every predetermined subset of potential character reads
                    # is the marginal of the same full classical distribution.
                    dense = weights.reshape(9, 9, 9)
                    pair02 = dense.sum(axis=1)
                    expected = p0[:, None]*np.linalg.matrix_power(p, 2).T
                    read_subset_res = max(read_subset_res, err(pair02-expected))
                    for mask in itertools.product((False, True), repeat=3):
                        axes = tuple(i for i, keep in enumerate(mask) if not keep)
                        marginal = dense.sum(axis=axes) if axes else dense
                        read_subset_res = max(read_subset_res, abs(float(marginal.sum())-1))
            if depth < 5:
                last = paths[:, -1]
                amplitudes = (amplitudes[:, None]*u[:, last].T).reshape(-1)
                paths = np.column_stack((np.repeat(paths, 9, axis=0), np.tile(np.arange(9), len(paths))))

    # Fresh cycle isometry V_U = sum_r |r>_A |r>_L <r|U.
    # Trace only A to get Lambda(sigma)=diag(U sigma U*). This is a memoryless
    # CPTP channel on the live interface, not a claim of non-Markovian dynamics.
    channel_res = complete_res = 0.0
    for u in mixers.values():
        v = np.zeros((81, 9), dtype=complex)
        for r in range(9):
            v[9*r+r, :] = u[r, :]
        complete_res = max(complete_res, err(v.conj().T @ v-np.eye(9)))
        for rho in states.values():
            emitted = (v @ rho @ v.conj().T).reshape(9, 9, 9, 9)
            live = np.trace(emitted, axis1=0, axis2=2)
            expected = np.diag(np.diag(u @ rho @ u.conj().T))
            channel_res = max(channel_res, err(live-expected))

    # Exact phase-family transition and powers, including nonmixing endpoint.
    family_res = power_res = 0.0
    for theta in (0, np.pi/7, np.pi/2, np.pi):
        p = abs(family(theta))**2
        lam = 1-(4/9)*np.sin(theta/2)**2
        family_res = max(family_res, err(p-(lam*np.eye(9)+(1-lam)*j)))
        for n in (0, 1, 2, 7, 25):
            power_res = max(power_res, err(np.linalg.matrix_power(p, n)-(j+lam**n*(np.eye(9)-j))))

    # Same transition matrix, genuinely different maps in fixed conventions.
    up, um = mixers['phase_plus'], mixers['phase_minus']
    same_p_res = err(abs(up)**2-abs(um)**2)
    ketp, ketm = up[:, 0], um[:, 0]
    overlap2 = float(abs(np.vdot(ketp, ketm))**2)
    # These coefficients multiply orthonormal |r>_newarchive |r,-r>_live.
    pure_distance = float(np.sqrt(max(0, 1-overlap2)))
    # A fixed coherent neutral-code probe also distinguishes the live channels.
    probe = np.zeros(9, dtype=complex)
    probe[0], probe[1] = 1/np.sqrt(2), 1j/np.sqrt(2)
    pp, pm = abs(up @ probe)**2, abs(um @ probe)**2
    probe_tv = float(np.sum(abs(pp-pm))/2)

    # Potential record diagonal is unchanged by optional coherent pointers:
    # copying labels adds orthogonal labels but no change to each path weight.
    # History phases remain detectable in a joint test. They need not be in a
    # gauge-variant sector: each |Phi_r>|r,-r> is globally neutral.
    h_purity = float(np.trace(np.outer(ketp, ketp.conj()) @ np.outer(ketp, ketp.conj())).real)
    diagonal_purity = float(np.sum(abs(ketp)**4))

    checks = {
        'all_record_transition_matrices_are_doubly_stochastic': double_res < TOL,
        'history_probabilities_normalize_through_five_cycles': norm_res < TOL,
        'endpoint_character_marginals_equal_matrix_powers': marginal_res < TOL,
        'character_cylinders_are_projectively_consistent': projection_res < TOL,
        'skipped_read_statistics_equal_marginalized_markov_paths': read_subset_res < TOL,
        'complete_history_maps_preserve_all_input_columns': iso_res < TOL,
        'fresh_cycle_maps_are_isometries': complete_res < TOL,
        'live_reduced_channel_equals_dephase_after_U': channel_res < TOL,
        'phase_family_transition_formula_holds': family_res < TOL,
        'phase_family_power_formula_including_identity_holds': power_res < TOL,
        'identity_does_not_have_unique_stationary_distribution': err(abs(mixers['identity'])**2-np.eye(9)) == 0,
        'fourier_record_chain_forgets_in_one_transition': err(abs(f)**2-j) < TOL,
        'opposite_phase_mixers_have_identical_record_kernels': same_p_res < TOL,
        'same_record_kernel_does_not_determine_complete_quantum_history': abs(overlap2-49/81) < TOL and abs(pure_distance-np.sqrt(32)/9) < TOL,
        'same_record_kernel_does_not_determine_coherently_probed_live_channel': probe_tv > .1,
        'complete_pure_history_is_not_its_diagonal_record_mixture': abs(h_purity-1) < TOL and diagonal_purity < .7,
    }
    paths = ['support_retained_pair_reuse_gate.json', 'support_retained_pair_reuse_gate.py',
             'support_charged_delivery_protocol_gate.py']
    checks['upstream_reuse_certificate_passes'] = json.loads((HERE/paths[0]).read_text(encoding='utf-8'))['all_checks_pass']
    checks = {k: bool(v) for k, v in checks.items()}
    payload = {
        'status': 'all-finite-depth conditional derivation; finite checks are not the induction proof',
        'checks': checks, 'all_checks_pass': all(checks.values()),
        'depth_path_counts': depth_counts,
        'probability_normalization_residual': norm_res,
        'matrix_power_marginal_residual': marginal_res,
        'cylinder_consistency_residual': projection_res,
        'history_isometry_residual': iso_res,
        'live_channel_residual': channel_res,
        'phase_family_transition_residual': family_res,
        'phase_family_power_residual': power_res,
        'same_P_quantum_overlap_squared': overlap2,
        'same_P_complete_pure_state_trace_distance': pure_distance,
        'same_P_coherent_probe_total_variation': probe_tv,
        'same_P_coherent_probe_probabilities': {'plus': pp.tolist(), 'minus': pm.tolist()},
        'complete_history_purity': h_purity,
        'diagonal_record_mixture_purity': diagonal_purity,
        'source_sha256': {p: hashlib.sha256((HERE/p).read_bytes()).hexdigest() for p in paths},
        'scope': ['fixed supplied U, prescribed retained cycles, no feedback or joint old-archive controls',
                  'Markov refers to character statistics; live CPTP channel is also time-homogeneous',
                  'no claim that the complete quantum history must be non-Markovian',
                  'potential diagonal reads need not all have been physically published',
                  'iteration count is not derived proper time; no continuum or geometry law',
                  'same-P coherent probe is a diagnostic intervention outside passive record-only observation'],
    }
    (HERE/'support_repeated_cycle_record_gate.json').write_text(json.dumps(payload, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(payload, indent=2))
    assert payload['all_checks_pass']


if __name__ == '__main__':
    main()
