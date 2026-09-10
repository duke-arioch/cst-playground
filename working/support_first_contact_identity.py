"""Analytic countercontrols for the all-depth first-contact identity.

This tests exact sums, not an infinite simulation. The abstract stopped kernel
is a rejected compatibility candidate, not a native full-growth construction.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent


def main():
    # Strictly positive, normalized outside/contact choices, with almost-sure
    # contact but infinite mean: S_n=1/(n+1), P(tau=t)=1/[t(t+1)].
    birth_probability = Q(1, 2)
    rows = []
    survival = Q(1)
    for n in range(20):
        exit_probability = Q(1, n + 2)
        outside_probability = 1 - exit_probability
        rows.append({'outside_births': n, 'survival': str(survival),
                     'conditional_exit': str(exit_probability),
                     'conditional_continue': str(outside_probability)})
        assert survival == Q(1, n + 1)
        assert 0 < exit_probability < 1 and exit_probability + outside_probability == 1
        survival *= outside_probability
    stopped_masses = [birth_probability * sum((Q(1, t + 1) for t in range(1, cutoff + 1)), Q(0))
                      for cutoff in range(1, 21)]
    first_failure = next(i + 1 for i, mass in enumerate(stopped_masses) if mass > 1)
    assert first_failure == 10
    # Dyadic blocks prove divergence without extrapolating the 20 rows:
    # for t=2^j,...,2^(j+1)-1, each 1/(t+1)>=1/2^(j+1),
    # giving at least 1/2 from every block.
    dyadic_blocks = [sum((Q(1, t + 1) for t in range(2**j, 2**(j+1))), Q(0))
                     for j in range(8)]
    assert all(x >= Q(1, 2) for x in dyadic_blocks)

    finite = json.loads((HERE / 'support_pair_outside_process.json').read_text())
    insertion_controls = [v for case in finite['cases'].values()
                          for v in case['insertion_audit'].values()]
    checks = {
        'stored_finite_pair_certificate_passes': finite['all_checks_pass'],
        'every_initial_candidate_has_exact_stopped_insertion_identity': all(
            Q(v['all_positions_first_contact_by_cut']) == Q(v['first_position_lag_weighted_mass'])
            for v in insertion_controls),
        'positive_normalized_abstract_kernel_has_declared_survival': survival == Q(1, 21),
        'simple_insertion_survival_bound_does_not_reject_bad_kernel': all(
            (n + 1) * birth_probability * Q(row['survival']) <= 1 for n, row in enumerate(rows)),
        'strong_stopped_identity_rejects_it_at_lag_ten': first_failure == 10,
        'dyadic_blocks_support_analytic_infinite_mean_proof': all(x >= Q(1, 2) for x in dyadic_blocks),
        'constant_sector_reweighting_cannot_equalize_reference_ratios': Q(11, 6) / Q(18, 11) == Q(121, 108) != 1,
    }
    result = {'status': 'finite identities verified; infinite-mean outside-kernel candidate rejected analytically',
              'checks': checks, 'all_checks_pass': all(checks.values()),
              'native_first_contact_controls': len(insertion_controls),
              'abstract_countercontrol': {
                  'initial_join_probability': str(birth_probability),
                  'survival_formula': 'S_n = 1/(n+1)',
                  'lag_mass_formula': 'P(tau=t) = 1/[t(t+1)]',
                  'almost_sure_contact': 'S_n tends to zero',
                  'infinite_mean': 'each dyadic block in sum 1/(t+1) contributes at least 1/2',
                  'first_failed_contact_lag_cut': first_failure,
                  'required_disjoint_cylinder_mass_at_cut': str(stopped_masses[first_failure - 1]),
                  'rows': rows},
              'scope': ['no all-depth compatible native pair family constructed',
                        'finite mean is necessary, not sufficient',
                        'first contact with any output is not contact with every output',
                        'birth lag is not proper time; auxiliary scalar kernel is not a quantum no-steering claim'],
              'source_sha256': {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()
                                for name in ('support_first_contact_identity.py',
                                             'support_pair_outside_process.json')}}
    (HERE / 'support_first_contact_identity.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'abstract_countercontrol'}, indent=2))
    print('Bad kernel requires mass', stopped_masses[first_failure - 1], 'by contact lag', first_failure)
    assert result['all_checks_pass']


if __name__ == '__main__':
    main()
