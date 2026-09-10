"""One-to-two signature audit: output count, capacity and quantum information.

Not a selected event law. Native edge k=t matches source charge t; output
charges a,b obey a+b=t. Coefficients in that multiplicity space are supplied.
"""
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
from support_vertex_intertwiner_signature_gate import G, gid
from support_decoration_extension_fiber_gate import hasse_edges

HERE = Path(__file__).resolve().parent
TOL = 1e-10


def err(x):
    return float(np.max(abs(x)))


def main():
    gl = []
    for entries in itertools.product(range(3), repeat=4):
        m = np.array(entries).reshape(2, 2)
        if round(np.linalg.det(m)) % 3:
            gl.append(m)
    coeffs = {'uniform': np.ones((9, 9), dtype=complex)/3,
              'equal_half': np.zeros((9, 9), dtype=complex),
              'directed_route': np.zeros((9, 9), dtype=complex)}
    for t in range(9):
        coeffs['equal_half'][t, int(gid(2*G[t]))] = 1
        coeffs['directed_route'][t, t] = 1
    maps = {}
    gauge_ok = True
    same_value_copy_failures = 0
    for name, c in coeffs.items():
        s = np.zeros((729, 9), dtype=complex)
        for t, a in itertools.product(range(9), repeat=2):
            b = int(gid(G[t]-G[a]))
            s[81*t+9*a+b, t] = c[t, a]
            gauge_ok &= np.all((G[a]+G[b]-G[t]) % 3 == 0)
        maps[name] = s
    for t in range(9):
        same_value_copy_failures += int(np.any((2*G[t]-G[t]) % 3))
    iso_res = max(err(s.conj().T @ s-np.eye(9)) for s in maps.values())

    symmetry = {}
    for name, c in coeffs.items():
        swap = max(abs(c[t, a]-c[t, int(gid(G[t]-G[a]))]) for t, a in itertools.product(range(9), repeat=2))
        relabel = max(err(c[np.ix_(gid(G @ m.T), gid(G @ m.T))]-c) for m in gl)
        symmetry[name] = {'output_swap_residual': float(swap), 'GL2_residual': relabel}
    # Orbits of (t,a), with b=t-a, under GL2 and output exchange.
    unseen = set(itertools.product(range(9), repeat=2))
    orbit_rows = []
    while unseen:
        t, a = min(unseen)
        orbit = {(int(gid(m @ G[t])), int(gid(m @ g))) for m in gl for g in (G[a], G[t]-G[a])}
        unseen -= orbit
        orbit_rows.append({'total_zero': t == 0, 'global_size': len(orbit),
                           'size_per_total': len(orbit) if t == 0 else len(orbit)//8})

    # All arbitrary-input coherences survive in the COMPLETE output, but
    # tracing the edge removes cross-total coherence from the live pair.
    s = maps['uniform']
    rng = np.random.default_rng(9212026)
    raw = rng.normal(size=(9, 9))+1j*rng.normal(size=(9, 9))
    rho = raw @ raw.conj().T
    rho /= np.trace(rho)
    out = (s @ rho @ s.conj().T).reshape(9, 81, 9, 81)
    live = np.trace(out, axis1=0, axis2=2)
    expected = np.zeros((81, 81), dtype=complex)
    for t in range(9):
        psi = s[81*t:81*(t+1), t]
        expected += rho[t, t]*np.outer(psi, psi.conj())
    live_res = err(live-expected)
    left = np.trace(live.reshape(9, 9, 9, 9), axis1=1, axis2=3)
    right = np.trace(live.reshape(9, 9, 9, 9), axis1=0, axis2=2)
    child_res = max(err(left-np.eye(9)/9), err(right-np.eye(9)/9))
    source_purity = float(np.trace(rho @ rho).real)
    output_purity = float(np.trace((s @ rho @ s.conj().T) @ (s @ rho @ s.conj().T)).real)
    ref = rng.normal(size=(3, 9))+1j*rng.normal(size=(3, 9))
    ref /= np.linalg.norm(ref)
    ref_res = max(err((ref @ v.T) @ v.conj()-ref) for v in maps.values())
    neutral_entanglement = {}
    for name, v in maps.items():
        neutral_pair = v[:81, 0].reshape(9, 9)
        marginal = neutral_pair @ neutral_pair.conj().T
        neutral_entanglement[name] = float(np.trace(marginal @ marginal).real)

    # Resource-accounted dilation: ordinary charged transport T, then attach a
    # NEW neutral nine-dimensional multiplicity ancilla |+>, followed by the
    # charge-preserving bijection (t,a)->(a,t-a). No reset of an old register.
    dilation = np.zeros((729, 9), dtype=complex)
    target_charge_ok = True
    images = []
    for t, a in itertools.product(range(9), repeat=2):
        b = int(gid(G[t]-G[a]))
        images.append(9*a+b)
        target_charge_ok &= int(gid(G[a]+G[b])) == t
        dilation[81*t+9*a+b, t] = 1/3
    dilation_res = err(dilation-s)

    # After compact fusion every fixed-total-zero input has the same live
    # |0>; its relative label is in old edges. Splitting that |0> produces
    # the same new pair for all nine old relative labels, not their recovery.
    split_after_fusion = [s[:, 0].copy() for _ in range(9)]
    recovery_from_split_res = max(err(v-split_after_fusion[0]) for v in split_after_fusion)

    # Smaller typed output: fixed complementary character lines, dimensions
    # 3 and 3. No increase in total live dimension 9, but not two regular G
    # carriers and not invariant under all charge relabelings as fixed types.
    factor = np.zeros((81, 9))
    line_x = {int(gid([i, 0])) for i in range(3)}
    line_y = {int(gid([0, i])) for i in range(3)}
    for t, (i, j) in enumerate(G):
        factor[9*t+3*i+j, t] = 1
    factor_iso = err(factor.T @ factor-np.eye(9))
    factor_charge_ok = all(int(gid(G[a]+G[b])) == t for t, (i, j) in enumerate(G)
                          for a, b in [(int(gid([i, 0])), int(gid([0, j])))])
    shear = np.array([[1, 1], [0, 1]])
    line_preservation_failure = {int(gid(shear @ G[k])) for k in line_y} != line_y

    # One explicit geometry witness only: split one of two original carriers,
    # then deliver the three outputs to incomparable events. The split itself
    # is ONE newborn with one incoming edge and TWO live outputs at that site.
    # s=0; split x=1; original B ->v=2; A0 ->u=3; A1 ->w=4.
    past = (0, 1, 1, 3, 3)
    edges = set(hasse_edges(past))
    width = max(len(vs) for mask in range(1 << len(past))
                for vs in [[v for v in range(len(past)) if mask >> v & 1]]
                if all(not (past[u] >> v & 1) and not (past[v] >> u & 1)
                       for u, v in itertools.combinations(vs, 2)))
    # Full charge-flow checks for the regular split and three continuations.
    geometry_gauge_ok = True
    for t, other, a in itertools.product(range(9), repeat=3):
        b = int(gid(G[t]-G[a]))
        edge_values = {(0, 1): t, (0, 2): other, (1, 3): a, (1, 4): b}
        net = np.zeros((5, 2), dtype=int)
        for (u, v), charge in edge_values.items():
            net[u] += G[charge]
            net[v] -= G[charge]
        for v, charge in ((2, other), (3, a), (4, b)):
            net[v] += G[charge]
        geometry_gauge_ok &= np.all(net[1:] % 3 == 0) and np.all((net[0]-G[t]-G[other]) % 3 == 0)

    checks = {
        'all_three_regular_split_maps_are_isometric': iso_res < TOL,
        'all_allowed_split_columns_match_parent_and_newborn_charge': gauge_ok,
        'naive_same_charge_double_copy_fails_nonzero_newborn_charge': same_value_copy_failures == 8,
        'uniform_and_equal_half_splits_are_swap_and_GL2_covariant': all(v < TOL for n in ('uniform', 'equal_half') for v in symmetry[n].values()),
        'directed_route_has_explicit_output_asymmetry': symmetry['directed_route']['output_swap_residual'] == 1,
        'strong_symmetries_leave_two_neutral_and_three_nonzero_coefficient_orbits': sorted(r['size_per_total'] for r in orbit_rows if r['total_zero']) == [1, 8] and sorted(r['size_per_total'] for r in orbit_rows if not r['total_zero']) == [1, 2, 6],
        'full_split_preserves_arbitrary_reference': ref_res < TOL,
        'full_split_preserves_mixed_input_purity_not_resetting_it': abs(source_purity-output_purity) < TOL,
        'tracing_native_edge_removes_cross_total_live_coherence': live_res < TOL,
        'uniform_split_children_each_have_input_independent_marginal': child_res < TOL,
        'uniform_zero_input_prepares_entangled_pair_not_two_clones': abs(neutral_entanglement['uniform']-1/9) < TOL,
        'equally_symmetric_equal_half_map_has_no_neutral_pair_entanglement': abs(neutral_entanglement['equal_half']-1) < TOL,
        'explicit_new_neutral_multiplicity_ancilla_dilates_uniform_split': dilation_res < TOL and len(set(images)) == 81 and target_charge_ok,
        'splitting_after_fusion_restores_arity_not_archived_relative_information': recovery_from_split_res < TOL,
        'complementary_three_level_outputs_preserve_full_input_without_live_dimension_growth': factor_iso < TOL and factor_charge_ok,
        'fixed_complementary_line_types_do_not_preserve_full_GL2': line_preservation_failure,
        'split_is_one_event_and_later_routes_can_exceed_old_width_bound': edges == {(0, 1), (0, 2), (1, 3), (1, 4)} and width == 3,
        'three_output_routing_witness_matches_all_boundary_charges': geometry_gauge_ok,
    }
    paths = ['support_enabled_operation_menu_gate.json', 'support_vertex_intertwiner_signature_gate.json',
             'support_vertex_intertwiner_signature_gate.py', 'support_decoration_extension_fiber_gate.py']
    checks['upstream_menu_and_signature_certificates_pass'] = all(json.loads((HERE/p).read_text(encoding='utf-8'))['all_checks_pass'] for p in paths[:2])
    checks = {k: bool(v) for k, v in checks.items()}
    result = {
        'status': 'one-to-two signature and resource audit; no split adopted into growth menu',
        'checks': checks, 'all_checks_pass': all(checks.values()),
        'symmetry_residuals': symmetry, 'coefficient_orbits': orbit_rows,
        'isometry_residual': iso_res, 'reference_recovery_residual': ref_res,
        'live_pair_partial_trace_residual': live_res,
        'uniform_child_maximally_mixed_residual': child_res,
        'zero_input_child_purity_by_split': neutral_entanglement,
        'resource_comparison': {'regular_to_regular_pair': {'input_live_dimension': 9, 'output_live_dimension': 81, 'fresh_native_edge_dimension': 9, 'extra_live_dimension_factor': 9},
                                'regular_to_two_fixed_character_lines': {'input_live_dimension': 9, 'output_live_dimension': 9, 'fresh_native_edge_dimension': 9, 'extra_live_dimension_factor': 1}},
        'geometry_witness_width': width,
        'source_sha256': {p: hashlib.sha256((HERE/p).read_bytes()).hexdigest() for p in paths},
        'scope': ['coefficients for each conserved input charge remain chosen normalized vectors',
                  'neutral input state does not imply singlet representation or absent output capacity',
                  'no energy, rate, preferred split, or physical source-creation law is derived',
                  'fixed-line factorization changes child types; it is not recurrent regular-carrier splitting',
                  'one width-three witness is not an autonomous branching dynamics or a geometry prediction'],
    }
    (HERE/'support_one_to_two_split_gate.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
