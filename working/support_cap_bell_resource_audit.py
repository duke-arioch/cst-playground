"""Bell-readiness audit, not a Bell experiment or new measurement law.

The cap's live-only reduced channel is diagonal/separable. A native split
control distinguishes this from the false claim that all retained states
or all native operations are classical.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
import support_side_rejoin_cp_assembly as cp

HERE = Path(__file__).resolve().parent


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    previous = json.loads((HERE/'support_reunion_stopping_boundary.json').read_text())
    check('stopping_result_and_all_dependencies_current', previous['all_checks_pass'] and all(
        hashlib.sha256((HERE.parent/p).read_bytes()).hexdigest() == h
        for p, h in previous['source_sha256'].items()))
    pairs = list(product(range(9), repeat=2))
    check('all_cap_columns_copy_both_charges_to_orthogonal_fresh_records',
          all(cp.native('Ki', q) == ((q, q, Q(1)),) for q in pairs))
    diagonal, killed = 0, 0
    for q, p in product(pairs, repeat=2):
        edges_q, live_q, wq = cp.native('Ki', q)[0]
        edges_p, live_p, wp = cp.native('Ki', p)[0]
        if edges_q == edges_p:
            assert q == p and live_q == live_p == q and wq == wp == 1
            diagonal += 1
        else:
            assert q != p
            killed += 1
    check('reduced_cap_channel_preserves_81_diagonal_matrix_units', diagonal == 81)
    check('reduced_cap_channel_kills_all_6480_off_diagonal_matrix_units', killed == 6480)
    # Elementary proof check for the local CHSH bound, not observed settings.
    values = [a0*b0+a0*b1+a1*b0-a1*b1
              for a0, a1, b0, b1 in product((-1, 1), repeat=4)]
    check('all_16_deterministic_local_CHSH_vertices_have_absolute_value_two',
          all(abs(v) == 2 for v in values))
    # Countercontrol: a neutral seed S has a genuine Schmidt-rank-nine output
    # before either charge is separately copied to an inaccessible register.
    split = cp.native('S', (0,))
    check('native_split_has_one_common_record_and_nine_equal_Schmidt_terms',
          len(split) == 9 and {edge for edge, live, w in split} == {(0,)} and
          {live[0] for edge, live, w in split} == set(range(9)) and
          {live[1] for edge, live, w in split} == set(range(9)) and
          all(w == Q(1, 9) and cp.add(*live) == 0 for edge, live, w in split))
    # Applying the native local T isometry to each port retains those Schmidt
    # terms in (live + local fresh record) factors. This is a map-level control,
    # NOT an assertion that an arbitrary T,T word is legal at the seed boundary.
    expanded = []
    for edge, (a, b), weight in split:
        ra, oa, wa = cp.native('T', (a,))[0]
        rb, ob, wb = cp.native('T', (b,))[0]
        expanded.append(((oa, ra), (ob, rb), weight*wa*wb))
    check('local_copy_isometries_preserve_nine_Schmidt_terms_when_records_retained',
          len({a for a, b, w in expanded}) == len({b for a, b, w in expanded}) == 9 and
          all(w == Q(1, 9) for a, b, w in expanded))
    check('tracing_the_copy_records_makes_that_split_live_pair_diagonal',
          len({(a[1], b[1]) for a, b, w in expanded}) == 9)
    sources = {Path(__file__).resolve(), Path(cp.__file__).resolve(),
               HERE/'support_reunion_stopping_boundary.json'}
    out = {'all_checks_pass': all(checks.values()), 'checks': checks,
           'cap_matrix_units_checked': diagonal+killed,
           'live_only_cap_channel': 'rho -> sum_ab rho_ab,ab |a><a| tensor |b><b|',
           'live_only_cap_Bell_status': 'Separable for every input after tracing all records; local independent-setting measurements cannot violate CHSH.',
           'native_split_Schmidt_rank': 9,
           'native_split_control_scope': 'Native isometries only; no new settings, locality assignment, or supported measurement word supplied.',
           'missing_Bell_protocol': ['two causally incomparable measurement regions',
                                     'two justified local settings per party with noncommuting accessible effects',
                                     'setting independence from the source',
                                     'complete durable outcomes and no outcome-dependent sample selection',
                                     'causally available comparison of the records'],
           'source_sha256': {str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(sources)}}
    (HERE/'support_cap_bell_resource_audit.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps({k: out[k] for k in ('all_checks_pass', 'checks', 'cap_matrix_units_checked',
                                        'live_only_cap_Bell_status', 'native_split_Schmidt_rank')}, indent=2))


if __name__ == '__main__':
    main()
