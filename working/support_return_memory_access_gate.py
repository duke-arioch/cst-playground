"""Audit existing archive versus delivered memory after compact returns.

No new register, history query, occurrence selector or delivery map is added.
Same-grade supports are compared through one explicitly identified interface.
"""
from collections import defaultdict
from copy import deepcopy
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
from support_split_composition_gate import apply, op, source, valid, loop
from support_vertex_intertwiner_signature_gate import G, gid

HERE = Path(__file__).resolve().parent
TOL = 1e-10


def run(t, c, cycles, grade=10):
    terms = [(1, source([t]))]
    token, owner, births = 'A', 's', 0
    stage_valid = old_edges_intact = True
    schedule = []
    for r in range(cycles):
        x, u, v, z, w = (f'{name}{r}' for name in ('x', 'u', 'v', 'z', 'w'))
        left, right = f'L{r}', f'R{r}'
        schedule += [op('S', [token], [owner], x, [left, right]),
                     op('T', [left], [x], u), op('T', [right], [x], v),
                     op('F', [left, right], [u, v], z), op('T', ['T'], [z], w)]
        token, owner, births = 'T', w, births+5
    for i in range(grade-births):
        new = f'tail{i}'
        schedule.append(op('T', [token], [owner], new))
        owner = new
    assert len(schedule) == grade
    for operation in schedule:
        fresh = []
        for amp, before in terms:
            for out_amp, after in apply([(amp, before)], operation, c):
                stage_valid &= valid(after, t)
                old_edges_intact &= all(after['edges'][e] == q for e, q in before['edges'].items())
                fresh.append((out_amp, after))
        terms = fresh
    return terms, stage_valid, old_edges_intact


def local_labels(state, include_pair=False):
    """Return a late basis label and labels of all traced physical factors.

    Formal event and live-token names identify factors within a history;
    only their charge basis values label the compared local Hilbert space.
    """
    entries = sorted(state['live'].items())
    owners = {u for _, (u, _) in entries}
    assert len(owners) == 1
    owner = next(iter(owners))
    incoming = [(e, q) for e, q in state['edges'].items() if e[1] == owner]
    assert len(incoming) == 1
    edge, edge_q = incoming[0]
    live_q = tuple(q for _, (_, q) in entries)
    assert len(live_q) == (2 if include_pair else 1)
    local = (edge_q,)+live_q
    environment = (tuple(sorted((e, q) for e, q in state['edges'].items() if e != edge)), state['pointer'])
    return local, environment


def channel_signature(columns):
    """Sparse Choi entries from complete source-to-output columns."""
    environment_rows = defaultdict(list)
    for t, terms in enumerate(columns):
        for amp, state in terms:
            local, environment = local_labels(state)
            environment_rows[environment].append((t, local, amp))
    choi = defaultdict(complex)
    for entries in environment_rows.values():
        for t, x, a in entries:
            for u, y, b in entries:
                choi[t, u, x, y] += a*b.conjugate()
    return dict(choi)


def residual(a, b):
    return float(max((abs(a.get(k, 0)-b.get(k, 0)) for k in a.keys() | b.keys()), default=0))


def marginal(terms, label):
    out = defaultdict(float)
    for amp, state in terms:
        out[label(state)] += float(abs(amp)**2)
    return dict(out)


def tv(a, b):
    return sum(abs(a.get(k, 0)-b.get(k, 0)) for k in a.keys() | b.keys())/2


def main():
    uniform = np.ones((9, 9), dtype=complex)/3
    half = np.zeros((9, 9), dtype=complex)
    for t in range(9):
        half[t, int(gid(2*G[t]))] = 1
    rng = np.random.default_rng(9042613)
    generic = rng.normal(size=(9, 9))+1j*rng.normal(size=(9, 9))
    generic /= np.linalg.norm(generic, axis=1)[:, None]
    expected = {(t, t, (t, t), (t, t)): 1 for t in range(9)}
    channel_residuals = {}
    all_valid = archive_ok = True
    schemas = []
    neutral_locals = []
    for name, c in [('uniform', uniform), ('equal_half', half), ('generic', generic)]:
        for cycles in range(3):
            cols = []
            for t in range(9):
                terms, good, intact = run(t, c, cycles)
                all_valid &= good
                archive_ok &= intact
                cols.append(terms)
            channel_residuals[f'{name}_{cycles}_cycles'] = residual(channel_signature(cols), expected)
            neutral_locals.append(marginal(cols[0], lambda s: local_labels(s)[0]))
            if name == 'uniform':
                s = cols[0][0][1]
                vertices, edges = len(s['past']), len(s['edges'])
                owner = next(iter(s['live'].values()))[0]
                schemas.append({'cycles': cycles, 'birth_grade': vertices-1, 'native_edges': edges,
                                'cycle_rank_connected_graph': edges-vertices+1,
                                'late_live_carriers': len(s['live']),
                                'late_incoming_edges': sum(v == owner for _, v in s['edges']),
                                'late_ancestor_count': len(s['past'][owner])})

    # Formal renaming changes bookkeeping, not the local physical channel.
    relabeled = []
    for t in range(9):
        terms, _, _ = run(t, uniform, 1)
        copied = deepcopy(terms)
        for _, s in copied:
            s['live'] = {'opaque_handle': next(iter(s['live'].values()))}
        relabeled.append(copied)
    rename_residual = residual(channel_signature(relabeled), expected)

    # Existing positive controls: retain the pair, or inspect the separately
    # retained old pointer globally. Neither is the compact late interface.
    controls = {}
    for name, c in [('uniform', uniform), ('equal_half', half)]:
        compact, _, _ = loop(c, 0, False, True)
        retained, _, _ = loop(c, 0, True, False)
        controls[name] = {
            'compact_late': marginal(compact, lambda s: local_labels(s)[0]),
            'old_pointer_global': marginal(compact, lambda s: s['pointer']),
            'retained_pair_late': marginal(retained, lambda s: local_labels(s, True)[0]),
        }
    compact_tv = tv(controls['uniform']['compact_late'], controls['equal_half']['compact_late'])
    old_pointer_tv = tv(controls['uniform']['old_pointer_global'], controls['equal_half']['old_pointer_global'])
    retained_tv = tv(controls['uniform']['retained_pair_late'], controls['equal_half']['retained_pair_late'])

    # A fresh late charge read sees t, not excursion count. For neutral input
    # all three histories give the same outcome 0; formal history keys are
    # deliberately not supplied to this read.
    late_read_outputs = [{key[-1]: value for key, value in p.items()} for p in neutral_locals]
    # Physical common blank/no-read plus nine outcome alphabet has size ten.
    pointer_alphabet = ('blank',)+tuple(range(9))
    checks = {
        'all_same_grade_protocol_stages_match_boundary_charge_and_hasse_edges': all_valid,
        'no_protocol_overwrites_old_native_edges': archive_ok,
        'zero_one_two_cycles_have_equal_birth_grade_and_late_ancestor_count': all(r['birth_grade'] == 10 and r['late_ancestor_count'] == 10 for r in schemas),
        'global_native_cycle_rank_distinguishes_the_three_histories': [r['cycle_rank_connected_graph'] for r in schemas] == [0, 1, 2],
        'all_three_histories_have_one_live_and_one_fresh_incoming_edge': all(r['late_live_carriers'] == r['late_incoming_edges'] == 1 for r in schemas),
        'all_nine_complete_to_local_channels_equal_charge_dephasing': max(channel_residuals.values()) < TOL,
        'neutral_late_states_do_not_distinguish_excursion_count': all(tv(p, neutral_locals[0]) < TOL for p in neutral_locals),
        'fresh_late_charge_publication_does_not_reconstruct_excursion_count': all(abs(p.get(0, 0)-1) < TOL and sum(v for k, v in p.items() if k != 0) < TOL for p in late_read_outputs),
        'renaming_formal_live_handle_leaves_physical_channel_unchanged': rename_residual < TOL,
        'old_pointer_distinguishes_split_preparations_only_if_its_access_is_granted': abs(old_pointer_tv-8/9) < TOL and compact_tv < TOL,
        'retained_pair_is_a_real_delivered_information_positive_control': abs(retained_tv-8/9) < TOL,
        'common_blank_and_outcome_pointer_type_has_ten_states': len(set(pointer_alphabet)) == 10,
    }
    paths = ['support_grade_active_continuation_gate.json', 'support_split_composition_gate.json',
             'support_split_composition_gate.py', 'support_charged_delivery_protocol_gate.py',
             'charged_delivery_protocol.md', 'operational_system_specification.md']
    checks['upstream_obstruction_and_composition_certificates_pass'] = all(json.loads((HERE/f).read_text())['all_checks_pass'] for f in paths[:2])
    result = {'status': 'archive distinctions survive but are not delivered by compact-return interface; no memory or routing added',
              'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
              'same_grade_history_schemas': schemas, 'late_channel_residuals': channel_residuals,
              'formal_handle_renaming_residual': rename_residual,
              'uniform_vs_equal_half_total_variation': {'compact_late': compact_tv,
                  'old_pointer_with_global_access': old_pointer_tv, 'retained_pair_late': retained_tv},
              'record_capacity_accounting': {'existing_regular_charge_multiplicity_per_character': 1,
                  'distinct_exact_history_labels_in_same_grade_test': 3,
                  'neutral_multiplicity_needed_if_all_three_labels_are_perfectly_delivered': 3,
                  'regular_times_neutral_dimension_for_that_hypothetical_record': 27,
                  'common_optional_charge_pointer_dimension_including_blank': 10},
              'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in paths},
              'scope': ['global causal history is a structural variable, not a free local oracle or automatically published record',
                        'formal live handles are not orthogonal quantum memory states',
                        'old pointer control is not a new delivery protocol',
                        'retaining a pair changes the output signature and does not solve the compact-return problem',
                        'capacity bound concerns perfect delivery of the three chosen history labels, not every possible repair of dynamics',
                        'no occurrence law, genealogy counter, record-routing map or global-past access is installed']}
    (HERE/'support_return_memory_access_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
