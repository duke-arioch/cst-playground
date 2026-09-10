"""Finite entrance-cone envelopes on the active ownership/stamp quotient.

Endpoint extrema classify finite central extensions. Horizon trends are
diagnostics only; no infinite boundary limit is inferred from them.
"""
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from support_grade_active_continuation_gate import ONE
from support_provenance_recurrence_gate import tagged_step
from support_split_occurrence_normalization_gate import menu, pick
from support_stamped_coupled_spectral_gate import canonical

HERE = Path(__file__).resolve().parent
MODE = 'exact_merge_depth'


def advance(stamped, action):
    state, tags = stamped
    nxt, vals = tagged_step(state, dict(tags), action, MODE)
    return nxt, tuple(sorted(vals.items()))


def take(stamped, kind, names):
    return advance(stamped, pick(stamped[0], kind, sorted(names)))


def transitions(stamped):
    out = Counter()
    representative = {}
    for action in menu(stamped[0]):
        nxt = advance(stamped, action)
        key = canonical(nxt)
        out[key] += 1
        representative.setdefault(key, nxt)
    return out, representative


def propagate(counts, representatives):
    fresh = Counter()
    fresh_reps = {}
    for key, mass in counts.items():
        row, targets = transitions(representatives[key])
        for target, multiplicity in row.items():
            fresh[target] += mass*multiplicity
            fresh_reps.setdefault(target, targets[target])
    return fresh, fresh_reps


def build_prefixes(root):
    t = take(root, 'T', ['A'])
    s = take(root, 'S', ['A'])
    children = [name for name, _ in s[0][1]]
    kc = take(s, 'Kc', children)
    sep = take(take(s, 'T', [children[0]]), 'T', [children[1]])
    f = take(sep, 'F', children)
    ki = take(sep, 'Ki', children)
    return {
        'source_transport': (1, t),
        'source_split': (1, s),
        'split_then_colocated_retention': (2, kc),
        'split_separate_then_fusion': (4, f),
        'split_separate_then_incomparable_retention': (4, ki),
    }


def main():
    max_depth = 7
    root = (ONE, (('A', 0),))
    dimensions = [Counter({canonical(root): 1})]
    representatives = [{canonical(root): root}]
    for _ in range(max_depth):
        counts, reps = propagate(dimensions[-1], representatives[-1])
        dimensions.append(counts)
        representatives.append(reps)

    prefixes = build_prefixes(root)
    fusion_spine = {4: prefixes['split_separate_then_fusion'][1]}
    for horizon in range(5, max_depth+1):
        current = fusion_spine[horizon-1]
        fusion_spine[horizon] = take(current, 'S', [current[0][1][0][0]])
    envelopes = {}
    monotone = exact_bounds = terminal_partition = True
    for name, (birth, endpoint) in prefixes.items():
        counts = Counter({canonical(endpoint): 1})
        reps = {canonical(endpoint): endpoint}
        rows = []
        previous = Fraction(1)
        for horizon in range(birth, max_depth+1):
            if horizon > birth:
                counts, reps = propagate(counts, reps)
            ratios = {target: Fraction(mass, dimensions[horizon][target])
                      for target, mass in counts.items() if dimensions[horizon][target]}
            maximum = max(ratios.values())
            maximizers = sum(value == maximum for value in ratios.values())
            uniform = Fraction(sum(counts.values()), sum(dimensions[horizon].values()))
            monotone &= maximum <= previous
            exact_bounds &= 0 <= uniform <= maximum <= 1
            previous = maximum
            rows.append({'horizon': horizon, 'reachable_terminal_classes': len(counts),
                         'maximum_cylinder_probability': str(maximum),
                         'maximum_cylinder_probability_float': float(maximum),
                         'maximizing_terminal_classes': maximizers,
                         'explicit_fusion_split_spine_probability':
                             (str(ratios[canonical(fusion_spine[horizon])])
                              if name == 'split_separate_then_fusion' else None),
                         'flat_terminal_cylinder_probability': str(uniform),
                         'flat_terminal_cylinder_probability_float': float(uniform)})
        envelopes[name] = rows

    # A probability distribution q_N on terminal active classes pulls back by
    # fixed cotransitions. Single endpoints are the vertices of that simplex,
    # so the preceding ratios are exactly (not heuristically) its extrema.
    # Check cotransition columns and a nontrivial mixture explicitly.
    cotransition_ok = True
    for depth in range(1, max_depth+1):
        incoming = Counter()
        for key, dim in dimensions[depth-1].items():
            row, _ = transitions(representatives[depth-1][key])
            for target, multiplicity in row.items():
                incoming[target] += dim*multiplicity
        cotransition_ok &= incoming == dimensions[depth]
        for target, total in dimensions[depth].items():
            column = sum(Fraction(dim*transitions(representatives[depth-1][key])[0][target], total)
                         for key, dim in dimensions[depth-1].items())
            cotransition_ok &= column == 1

    # Equal mixture of all terminal quotient classes at depth seven. Its
    # pulled-back root mass must be one and every finite column contribution
    # is nonnegative. This is a cone-map control, not a proposed state.
    terminal_count = len(dimensions[max_depth])
    distribution = {key: Fraction(1, terminal_count) for key in dimensions[max_depth]}
    mixture_masses = [sum(distribution.values())]
    for depth in range(max_depth, 0, -1):
        earlier = Counter()
        for x, dim in dimensions[depth-1].items():
            row, _ = transitions(representatives[depth-1][x])
            for y, multiplicity in row.items():
                earlier[x] += distribution[y]*Fraction(dim*multiplicity, dimensions[depth][y])
        distribution = earlier
        mixture_masses.append(sum(distribution.values()))
    terminal_partition &= all(mass == 1 for mass in mixture_masses)

    checks = {
        'weighted_dimensions_sum_to_ordered_history_counts': [sum(x.values()) for x in dimensions] == [1, 2, 7, 34, 249, 2594, 35709, 620476],
        'all_endpoint_extrema_are_exact_probabilities': exact_bounds,
        'maximum_cylinder_envelopes_are_nonincreasing_with_horizon': monotone,
        'cotransition_columns_normalize_exactly': cotransition_ok,
        'explicit_terminal_mixture_pulls_back_with_unit_mass': terminal_partition,
        'fusion_and_retention_prefixes_are_both_represented': all(envelopes[name][0]['maximum_cylinder_probability_float'] > 0 for name in ('split_separate_then_fusion', 'split_separate_then_incomparable_retention')),
        'finite_data_do_not_mark_fusion_cylinder_as_exactly_forbidden': all(row['maximum_cylinder_probability_float'] > 0 for row in envelopes['split_separate_then_fusion']),
        'explicit_fusion_then_split_spine_keeps_probability_one_half': all(row['explicit_fusion_split_spine_probability'] == '1/2' for row in envelopes['split_separate_then_fusion']),
    }
    sources = ['support_stamped_coupled_spectral_gate.json', 'support_stamped_return_capacity_gate.json',
               'support_provenance_recurrence_gate.py', 'support_split_occurrence_normalization_gate.py']
    checks['upstream_coupled_and_capacity_certificates_pass'] = all(json.loads((HERE/f).read_text())['all_checks_pass'] for f in sources[:2])
    result = {
        'status': 'finite entrance cone exact; fusion spine supports an analytic central boundary measure, while full support and spectator locality remain unresolved',
        'checks': {k: bool(v) for k, v in checks.items()}, 'all_checks_pass': bool(all(checks.values())),
        'max_depth': max_depth, 'quotient_state_counts_by_depth': [len(x) for x in dimensions],
        'ordered_history_counts_by_depth': [sum(x.values()) for x in dimensions],
        'prefix_envelopes': envelopes,
        'equal_terminal_class_mixture_pullback_masses': list(map(str, mixture_masses)),
        'source_sha256': {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
        'scope': [
            'unit primitive weights and the active ownership/stamp quotient define the tested centrality relation',
            'endpoint envelopes are exact finite convex-cone extrema, not Monte Carlo estimates',
            'finite positive values alone do not prove an infinite limit; the fusion-spine limit uses the separate analytic compactness argument in the report',
            'decay trends over three post-fusion horizons do not establish asymptotics',
            'spectator consistency and coherent quantum boundary states are not tested in this scalar finite cone',
            'no terminal distribution, boundary state, occurrence law, support restriction or geometry prediction is adopted',
        ],
    }
    (HERE/'support_stamped_entrance_cone_gate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
