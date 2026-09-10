"""Exact one-dimensional test of the new overlap obstruction, no optimizer."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import sympy as sy
import support_frontier_next_overlap_gate as gate

HERE = Path(__file__).resolve().parent


def main():
    data = gate.budget.setup()
    source = HERE/'support_frontier_joint_earlier_gate.json'
    raw = source.read_bytes()
    saved = json.loads(raw)
    certpath = HERE/'support_frontier_next_overlap_gate.json'
    certraw = certpath.read_bytes()
    cert = json.loads(certraw)
    assert cert['source_sha256'] == hashlib.sha256(raw).hexdigest()
    old = list(map(Q, saved['pre_fifth_reallocation_candidate']['fifth_H']))
    new = list(map(Q, saved['candidate_test']['fifth_H']))
    h4 = list(map(Q, saved['candidate_test']['fourth_H']))
    t = sy.Symbol('t', real=True)
    h5 = [sy.Rational(a)+t*sy.Rational(b-a) for a,b in zip(old,new)]
    def value(location):
        g,i = location
        if g == 5:
            return h5[i]
        if g == 4:
            return sy.Rational(h4[i])
        return sy.Rational(data['h'][data['levels'][g][i]])
    ds = []
    for item in cert['obstruction']:
        x,a,b,ab,ac = map(value,item['older_vertices'])
        ds.append(sy.cancel((3-x*ab/(a*b))*a/(ab*ac)))
    ratio = sy.prod(h5[i]**power for i,power in cert['current_ratio_monomial'])
    residual = sy.cancel(ds[0]-ds[1]*ratio)
    num,den = sy.fraction(residual)
    polynomial = sy.Poly(num,t)
    assert polynomial.degree() >= 0 and not polynomial.is_zero
    # Full positivity interval of this affine H5 line, not merely [0,1].
    lo,hi = None,None
    low_i,high_i = None,None
    for i,(a,b) in enumerate(zip(old,new)):
        delta = b-a
        if delta > 0:
            bound = -a/delta
            if lo is None or bound > lo:
                lo,low_i = bound,i
        elif delta < 0:
            bound = -a/delta
            if hi is None or bound < hi:
                hi,high_i = bound,i
        else:
            assert a > 0
    assert lo is not None and hi is not None and lo < 0 < 1 < hi
    roots_positive_domain = int(polynomial.count_roots(sy.Rational(lo),sy.Rational(hi)))
    endpoint_roots = sum(polynomial.eval(sy.Rational(v)) == 0 for v in (lo,hi))
    roots_open = roots_positive_domain-endpoint_roots
    threshold = Q(4117619,4447926)
    roots_saved_viable = int(polynomial.count_roots(sy.Rational(threshold),sy.S.One))
    roots_saved_viable -= polynomial.eval(sy.Rational(threshold)) == 0
    assert den.subs(t,0) != 0 and den.subs(t,1) != 0
    # Cross-check both endpoint obstruction values against direct scalar data.
    finalratio = sy.cancel(ratio.subs(t,1))
    A,B = cert['obstruction']
    assert ds[0].subs(t,1) == sy.Rational(A['d'])
    assert ds[1].subs(t,1) == sy.Rational(B['d'])
    assert sy.cancel(ds[0].subs(t,1)/(ds[1].subs(t,1)*finalratio)) == sy.Rational(A['a'])/sy.Rational(B['a'])
    # Expose the condition in the full current H5 ratio family, rather than
    # infer a full-family exclusion from the one-dimensional control.
    fixed = dict(data['h'])
    fixed.update(zip(data['fourth'],h4))
    comp5, scale5, parts5, conflicts = gate.ratios.scales_for(data['fifth'],data['l5'],fixed)
    assert not conflicts
    symbols = {}
    def general_value(location):
        g,i = location
        if g != 5:
            return value(location)
        j = comp5[i]
        symbols.setdefault(j,sy.Symbol('z'+str(j),positive=True))
        return sy.Rational(scale5[i])*symbols[j]
    general_ds = []
    for item in cert['obstruction']:
        x,a,b,ab,ac = map(general_value,item['older_vertices'])
        general_ds.append((3-x*ab/(a*b))*a/(ab*ac))
    general_ratio = sy.prod(general_value((5,i))**power for i,power in cert['current_ratio_monomial'])
    general_residual = sy.factor(sy.cancel(general_ds[0]-general_ds[1]*general_ratio))
    gn,gd = sy.fraction(general_residual)
    gp = sy.Poly(gn,*symbols.values())
    point = {s:sy.Rational(new[data['parts5'][j][0]])/sy.Rational(scale5[data['parts5'][j][0]])
             for j,s in symbols.items()}
    assert sy.cancel(general_residual.subs(point)-residual.subs(t,1)) == 0
    # The two-variable condition can be tested against existing H5 row budgets.
    assert set(symbols) == {10,357}
    required_ratio = Q(15039755710,1659540069)
    assert sy.cancel(general_residual.subs(symbols[357],sy.Rational(required_ratio)*symbols[10])) == 0
    forced_values = []
    for pi in data['core']:
        parent = data['fourth'][pi]
        assert {comp5[data['i5'][x]] for a,x in data['edges'][parent]} == {10}
        forced_values.append(fixed[parent]/sum(scale5[data['i5'][x]] for a,x in data['edges'][parent]))
    assert len(set(forced_values)) == 1
    z10 = forced_values[0]
    required = required_ratio*z10
    incident = []
    for pi,parent in enumerate(data['fourth']):
        c357 = sum((scale5[data['i5'][x]] for a,x in data['edges'][parent] if comp5[data['i5'][x]] == 357),Q(0))
        if not c357:
            continue
        c10 = sum((scale5[data['i5'][x]] for a,x in data['edges'][parent] if comp5[data['i5'][x]] == 10),Q(0))
        available = fixed[parent]-c10*z10
        bound = available/c357
        other_terms = sum(comp5[data['i5'][x]] not in (10,357) for a,x in data['edges'][parent])
        incident.append({'fourth_parent':pi,'parent_H':str(fixed[parent]),'coefficient_357':str(c357),
                         'coefficient_10':str(c10),'remaining_available_H':str(available),
                         'upper_bound_z357':str(bound),'other_positive_action_terms':other_terms,
                         'required_exceeds_or_saturates_bound':required>=bound})
    result = {'source_sha256':hashlib.sha256(raw).hexdigest(),
              'overlap_certificate_sha256':hashlib.sha256(certraw).hexdigest(),
              'line':'H5(t)=(1-t)*pre_reallocation+t*final',
              'necessary_condition':'d_A(t)-d_B(t)*[H6(B)/H6(A)](t)=0',
              'ratio_monomial':cert['current_ratio_monomial'],
              'factored_residual':str(sy.factor(residual)),
              'numerator_degree':polynomial.degree(),
              'numerator_coefficients_descending':list(map(str,polynomial.all_coeffs())),
              'denominator':str(sy.factor(den)),
              'full_strict_H5_positivity_interval':{'lower':str(lo),'upper':str(hi),
                                                 'lower_endpoint_index':low_i,'upper_endpoint_index':high_i},
              'roots_in_full_open_positive_line':roots_open,
              'roots_in_previously_verified_viable_segment':int(roots_saved_viable),
              'real_root_isolation':str(polynomial.intervals()),
              'full_H5_ratio_coordinate_condition':{'factored_residual':str(general_residual),
                  'involved_components':sorted(symbols), 'numerator_total_degree':gp.total_degree(),
                  'coefficient_signs':sorted({int(sy.sign(c)) for c in gp.coeffs()}),
                  'normalization_constraints_not_yet_eliminated':True,
                  'not_a_full_family_exclusion_or_repair':True},
              'necessary_coordinate_vs_current_harmonic_rows':{'z10_forced_by_sixteen_fourth_core_rows':str(z10),
                  'required_z357_over_z10':str(required_ratio),'required_z357':str(required),
                  'incident_rows':incident,
                  'full_positive_H5_family_excluded_by_a_row':any(required>Q(r['upper_bound_z357']) or
                      (required==Q(r['upper_bound_z357']) and r['other_positive_action_terms']>0) for r in incident)},
              'checks':{'obstruction_endpoint_matches_exact_certificate':True,
                        'all_line_coordinate_positivity_bounds_exact':True,
                        'exact_polynomial_root_count_not_float_search':True,
                        'sources_unchanged':raw==source.read_bytes() and certraw==certpath.read_bytes()},
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE/'support_frontier_next_overlap_line_gate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2),flush=True)


if __name__ == '__main__':
    main()
