"""One targeted H5 repair and complete current sixth-budget verification."""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

import support_frontier_next_overlap_gate as nextgate
import support_frontier_load_transfer_gate as transfer

HERE = Path(__file__).resolve().parent


def main():
    data = nextgate.budget.setup()
    source = HERE/'support_frontier_joint_earlier_gate.json'
    raw = source.read_bytes()
    saved = json.loads(raw)
    linepath = HERE/'support_frontier_next_overlap_line_gate.json'
    lineraw = linepath.read_bytes()
    line = json.loads(lineraw)
    assert line['source_sha256'] == hashlib.sha256(raw).hexdigest()
    states,edges,levels = nextgate.graph.build(data['base'],depth=6)
    h = dict(data['h'])
    for grade,field in [(4,'fourth_H'),(5,'fifth_H'),(6,'sixth_H')]:
        h.update(zip(levels[grade],map(Q,saved['candidate_test'][field])))
    c5,s5,parts5,bad = nextgate.ratios.scales_for(levels[5],data['l5'],h)
    assert not bad
    z = [h[levels[5][part[0]]]/s5[part[0]] for part in parts5]
    original = list(z)
    incidence = defaultdict(set)
    rows = []
    i5 = {x:i for i,x in enumerate(levels[5])}
    for pi,p in enumerate(levels[4]):
        row = defaultdict(Q)
        for a,x in edges[p]:
            j = c5[i5[x]]
            row[j] += s5[i5[x]]
            incidence[j].add(pi)
        rows.append(dict(row))
    required = Q(line['necessary_coordinate_vs_current_harmonic_rows']['required_z357'])
    z[357] = required
    allocations = []
    for pi in sorted(incidence[357]):
        row = rows[pi]
        private = [j for j in row if len(incidence[j]) == 1]
        assert private and 357 not in private
        pool = sum(row[j]*original[j] for j in private)
        needed = row[357]*(required-original[357])
        factor = 1-needed/pool
        assert factor > 0, ('Target cannot be absorbed by this row under the selected proportional repair',pi,factor)
        for j in private:
            z[j] = original[j]*factor
        allocations.append({'fourth_parent':pi,'private_components':private,'private_pool_factor':str(factor)})
    assert min(z) > 0
    assert all(sum(c*z[j] for j,c in row.items()) == h[levels[4][pi]] for pi,row in enumerate(rows))
    repaired = dict(h)
    repaired.update({x:s5[i]*z[c5[i]] for i,x in enumerate(levels[5])})
    links = {n:nextgate.ratios.ratio_graph(states,edges,levels,n,data['size'])[2] for n in range(2,7)}
    nextgate.cube.overlap.passport.verify(repaired,edges,levels,links,5)
    # Compile using the known good original; all transfer denominators are H4.
    children = {p:{a[:2]:x for a,x in row} for p,row in edges.items()}
    layer = transfer.compile_layer(states,edges,levels,children,6,h,data['size'])
    values = [repaired[x] for x in levels[5]]
    loads = {c:transfer.evaluate(layer['forms'][pi][c],values) for c,pi in layer['representatives'].items()}
    assert all(transfer.evaluate(layer['forms'][pi][c],values) == loads[c] for pi,c in layer['core'].items())
    failed = []
    minimum = None
    for pi in layer['outside']:
        residual = 1-sum((transfer.evaluate(form,values)/loads[c] for c,form in layer['forms'][pi].items() if c in loads),Q(0))
        if residual <= 0:
            failed.append({'parent':pi,'residual_fraction':str(residual)})
        minimum = residual if minimum is None else min(minimum,residual)
    # Replay the symbolic necessary condition and both next coefficients.
    certpath = HERE/'support_frontier_next_overlap_gate.json'
    certraw = certpath.read_bytes()
    cert = json.loads(certraw)
    assert cert['source_sha256'] == hashlib.sha256(raw).hexdigest()
    ds = [nextgate.coeff(levels[6][item['parent']],states,data['size'],repaired)[0] for item in cert['obstruction']]
    ratio = Q(1)
    for i,power in cert['current_ratio_monomial']:
        ratio *= repaired[levels[5][i]]**power
    assert ds[0] == ds[1]*ratio
    assert z[357]/z[10] == Q(15039755710,1659540069)
    result = {'source_sha256':hashlib.sha256(raw).hexdigest(),
              'line_certificate_sha256':hashlib.sha256(lineraw).hexdigest(),
              'overlap_certificate_sha256':hashlib.sha256(certraw).hexdigest(),
              'repair':{'changed_shared_component':357,'old_value':str(original[357]),'new_value':str(z[357]),
                        'fourth_rows_adjusted':allocations,'changed_fifth_endpoints':sum(repaired[x]!=h[x] for x in levels[5]),
                        'minimum_H5':str(min(values))},
              'sixth_criterion':{'core_rows':len(layer['core']),'all_core_agreements_pass':True,
                                  'outside_rows_checked':len(layer['outside']),'failed_budgets':failed,
                                  'minimum_residual_fraction':str(minimum),
                                  'positive_sixth_extension_exists_by_previous_theorem':not failed},
              'selected_seventh_overlap_condition_exact':True,
              'not_a_complete_seventh_gate':True,
              'repaired_fifth_H':list(map(str,values)),
              'checks':{'all_equations_through_five_exact':True,'all_data_through_four_unchanged':all(repaired[x]==h[x] for level in levels[:5] for x in level),
                        'selected_future_relation_exact':True,'all_current_sixth_budgets_examined':True,
                        'sources_unchanged':raw==source.read_bytes() and lineraw==linepath.read_bytes() and certraw==certpath.read_bytes()},
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    assert all(result['checks'].values())
    (HERE/'support_frontier_targeted_next_repair_gate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('REPAIR',result['repair'],flush=True)
    print('SIXTH CRITERION',result['sixth_criterion'],flush=True)


if __name__ == '__main__':
    main()
