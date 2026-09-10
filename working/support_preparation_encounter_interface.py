"""Preparation interface: inherited boundary works, late funding does not.

This is a diagnostic adapter and a two-event counterexample, not a grafted law.
Sites and permission provenance remain supplied, not derived by source maps.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json

import support_family_contact_obligation as prep
import support_obligation_funded_recovery as encounter

cp, HERE = prep.cp, Path(__file__).resolve().parent
R = C = Q(1, 4)
P = R+C


def adapter(data, holders):
    # Immediate source-decision outputs only: all of each family is supplied
    # at its own site. This must not be used to reset already moving carriers.
    st, budgets, labels, _, _ = data
    sites = {name: 0 if label == 'A' else 1 for name, label in labels.items()}
    owners = dict(st[1])
    cells = {i: (owners[holders[i]], (lab,)) for i, lab in enumerate(('A', 'C'))}
    slots = {lab: (owners[name], name) for lab, name in zip(('A', 'C'), holders)}
    result = st, dict(budgets), holders, sites, cells, {0: (), 1: ()}, slots, {'A': (), 'C': ()}
    encounter.custody.validate(result)
    assert result[0] is st
    return result


def prepare(ka, kc, order):
    data, weight = prep.initial(), Q(1)
    for family in order:
        kind = ka if family == 'A' else kc
        names = (family+'0', family+'1')
        event = cp.pick(data[0], kind, names)
        w, data = prep.take(data, event, P)
        weight *= w
    return weight, data


def source_event(data):
    # Remaining C preparation F. This is NOT a cross-contact F: it updates
    # only C's permission, and preserves the pending pair's total budget.
    native = cp.pick(data[0], 'F', ('C0', 'C1'))
    s = data[3]['C0']
    return ((native, None, (), ((s, data[4][s][0], data[5][s]),)), (),
            (('C', data[6]['C'][0], data[7]['C']),))


def source_step(data, event):
    base, reads, writes = event
    action, route, site_reads, site_writes = base
    assert not reads and not site_reads and route is None
    native = cp.step(data[0], action)
    new, past = len(data[0][0]), native[0][-1]
    for _, writer, frontier in site_writes + writes:
        for owner in (writer,) + frontier:
            past |= data[0][0][owner] | (1 << owner)
    st = data[0][0] + (past,), native[1]
    names, output = action[1], 'F(C0,C1)'
    budgets = {n: m for n, m in data[1].items() if n not in names}
    budgets[output] = sum(data[1][n] for n in names)
    sites = {n: s for n, s in data[3].items() if n not in names}
    sites[output] = data[3]['C0']
    holders = data[2][0], output
    cells, sr, slots, cr = dict(data[4]), dict(data[5]), dict(data[6]), dict(data[7])
    for site, _, _ in site_writes:
        cells[site] = new, encounter.custody.previous.content(holders, sites, site)
        sr[site] = ()
    slots['C'], cr['C'] = (new, output), ()
    result = st, budgets, holders, sites, cells, sr, slots, cr
    encounter.custody.validate(result)
    return result


def main():
    checks, counts = {}, Counter()
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    for certname in ('support_family_contact_obligation.json', 'support_factored_permission_custody.json',
                     'support_obligation_order_certificate.json'):
        old = json.loads((HERE/certname).read_text(encoding='utf-8'))
        assert old['all_checks_pass'] and all(hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h
                                            for f, h in old['source_sha256'].items())
    check('preparation_custody_and_encounter_sources_preserved', True)
    prepared_summary = {}
    for ka, kc in product(('Ki', 'F'), repeat=2):
        wa, da = prepare(ka, kc, ('A', 'C'))
        wc, dc = prepare(ka, kc, ('C', 'A'))
        rename = dict(enumerate(range(7)))
        rename[5], rename[6] = 6, 5
        assert wa == wc
        a_names = sorted(n for n, label in da[2].items() if label == 'A')
        c_names = sorted(n for n, label in da[2].items() if label == 'C')
        total_prior = Q(0)
        for holders in product(a_names, c_names):
            prior = Q(1, len(a_names)*len(c_names))
            total_prior += prior
            aa, cc = adapter(da, holders), adapter(dc, holders)
            assert encounter.key(aa) == encounter.key(cc, rename)
            assert len(set(dict(aa[0][1]).values())) == 2
            for boundary in (aa, cc):
                encounter.audit(boundary, R, C, counts)
                counts['prepared_boundary_fixtures'] += 1
        assert total_prior == 1
        prepared_summary[ka+'/'+kc] = dict(carriers=len(da[1]), distinct_current_owners=2,
                                          holder_choices=len(a_names)*len(c_names),
                                          each_holder_prior=str(Q(1, len(a_names)*len(c_names))),
                                          immediate_source_order_scalar=str(wa))
    check('all_four_outcomes_and_nine_holder_pairs_embed_with_ancestry', counts['prepared_boundary_fixtures'] == 18)
    check('adapted_boundaries_pass_existing_encounter_and_recovery_checks', counts['uniform_recovery_probes'] == 18)
    check('Ki_Ki_is_not_the_four_independent_owner_fixture', prepared_summary['Ki/Ki']['carriers'] == 4
          and prepared_summary['Ki/Ki']['distinct_current_owners'] == 2
          and len(set(dict(encounter.initial()[0][1]).values())) == 4)

    # Freeze a valid first-F boundary, then compare the last source F with a
    # staying S on the ready A family. Both branches retain actual site data.
    first = prep.initial()
    _, first = prep.take(first, cp.pick(first[0], 'F', ('A0', 'A1')), P)
    data = adapter(first, ('F(A0,A1)', 'C0'))
    split = encounter.pick(data, 'S', ('F(A0,A1)',), 0)
    source = source_event(data)
    assert encounter.independent(data, split, source)
    after_source, after_split = source_step(data, source), encounter.step(data, split, R, C)
    assert source_event(after_split) == source
    ab = encounter.step(after_source, split, R, C)
    ba = source_step(after_split, source)
    n = len(data[0][0])
    rename = dict(enumerate(range(n+2)))
    rename[n], rename[n+1] = n+1, n
    check('late_activation_orders_share_identical_supported_endpoint', encounter.key(ab) == encounter.key(ba, rename))
    source_weight = prep.row(first, P)[source[0][0]][0]
    split_before = prep.row(first, P)[split[0][0]][0]/2
    split_after = encounter.menu(after_source, R, C)[split]
    _, first_split = prep.take(first, split[0][0], P)
    source_after_split = prep.row(first_split, P)[source[0][0]][0]
    forward, reverse = source_weight*split_after, split_before*source_after_split
    check('late_activation_changes_independent_order_weight', forward == Q(3, 64) and reverse == Q(1, 32))
    check('gap_is_exact_missing_permission_allowance', split_after-split_before == R/4 and forward-reverse == source_weight*R/4)
    check('both_individual_phase_rows_are_normalized', sum(w for w, _ in prep.row(first, P).values()) == 1
          and sum(encounter.menu(after_source, R, C).values()) == 1)
    # For a complete future, total continuation effect is I. It cannot
    # compensate this already unequal finite cylinder coefficient.
    source_total = sum(w for a, (w, _) in prep.row(first, P).items() if a[0] in ('Ki', 'F'))
    waiting_total = sum(w for a, (w, _) in prep.row(first, P).items() if a[0] == 'S')
    check('normalized_suffix_does_not_bias_source_choice_but_does_not_fix_square',
          source_total/(1-waiting_total) == 1 and source_total == Q(3, 4) and forward != reverse)
    # Explicit quantum witness: neutral inputs, final retained records and
    # split charge outputs fixed. Same native map; coefficient ratio 3/2.
    native_entry = cp.profile('F', (0, 0), True)*Q(1, 9)
    check('retained_quantum_branch_also_differs', forward*native_entry == Q(1, 384)
          and reverse*native_entry == Q(1, 576))
    # Prefunding is a different preparation unless the old parameter is c.
    b = 1-R-C
    funded_family_total = b/2+R/2
    new_source_total = 1-funded_family_total
    check('early_funding_changes_old_preparation_clock_at_fixed_parameters',
          funded_family_total == Q(3, 8) and new_source_total == Q(5, 8) and new_source_total != source_total)
    # Even matching that total with p_old=c does not recover the old native
    # carrier-by-carrier law: observing S biases permission custody.
    selected_given_split = (Q(1, 2)*(b/4+R/2))/(b/4+R/4)
    check('matching_total_hazard_does_not_preserve_old_custody_posterior', selected_given_split == Q(2, 3)
          and selected_given_split != Q(1, 2))
    next_other_split = b/4+(R/2)*(1-selected_given_split)
    old_other_split = (1-C)/4
    check('retuned_preparation_still_changes_next_native_split', next_other_split == Q(1, 6)
          and old_other_split == Q(3, 16) and next_other_split != old_other_split)
    cp.local_audit()
    check('native_maps_and_record_contract_unchanged', all(cp.checks.values()))
    out = dict(status='Prepared boundary embeds without reset; transparent late-activation graft fails an independent split/source square',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts), prepared_outcomes=prepared_summary,
               witness=dict(r='1/4', c='1/4', old_p='1/2', split_before=str(split_before), split_after=str(split_after),
                            source_coefficient=str(source_weight), order_coefficients=[str(forward), str(reverse)],
                            retained_quantum_entry=[str(forward*native_entry), str(reverse*native_entry)],
                            early_funding_source_hazard=str(new_source_total), old_source_hazard=str(source_total),
                            selected_holder_posterior=str(selected_given_split),
                            next_other_split=[str(next_other_split), str(old_other_split)]),
               scope=['Adapter covers immediate Ki/F source decisions with supplied family sites and complementary holder priors; actual native ancestry is retained.',
                      'No reset of charges, records, owners, or post-split locations; no actual delivery of permissions or registry protocol derived.',
                      'Two-event late-activation counterexample uses a staying split and disjoint last source F with explicit own-family record writes.',
                      'Normalized suffixes preserve source-outcome marginal probabilities absent postselection, but do not repair unequal finite history maps.',
                      'Early funding is diagnosed as a new preparation law; it is not implemented or assumed compatible here.',
                      'No complete preparation/encounter graft, autonomous permission birth, physical geometry, or baseline adoption.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_preparation_encounter_interface.py', 'support_family_contact_obligation.py',
                   'support_factored_permission_custody.py', 'support_obligation_funded_recovery.py',
                   'support_obligation_order_certificate.json', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_preparation_encounter_interface.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
