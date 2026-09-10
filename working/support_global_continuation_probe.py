"""Free-boundary necessary cone for the global balanced continuation problem.

Finite positivity is NOT global existence. LP uses the saved center only as
a proposal; a separate rational perturbation certificate is attempted.
"""
from collections import deque
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import sys
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, eye
import support_coupled_activity_gate as previous

old,gate,cp = previous.old,previous.gate,previous.cp
HERE = Path(__file__).resolve().parent


def extinction_control():
    # B_n=B_(n+1), A_n=A_(n+1)+B_(n+1). Root A_0=1.
    samples = []
    for n in (1,2,4,8,16,32):
        b = Q(1,2*(n+1)); aa = [1-k*b for k in range(n+1)]
        assert all(x > 0 for x in aa) and b > 0 and aa[0] == 1
        assert all(aa[k] == aa[k+1]+b for k in range(n))
        extremal = [1-Q(k,n) for k in range(n+1)]
        assert extremal[-1] == 0 and all(x >= 0 for x in extremal)
        assert all(extremal[k] == extremal[k+1]+Q(1,n) for k in range(n))
        samples.append({'depth':n,'B':str(b),'A_last':str(aa[-1])})
    return {'finite_positive_examples':samples,
            'global_obstruction':'B_n=b>0 and A_n=1-n*b are incompatible with nonnegativity for all n',
            'finite_coordinate_supremum':'sup B_1 = 1/N for rows through A_(N-1); tends to zero',
            'scope':'Independent mathematical countercontrol, not a counterexample in the causet model'}


def build(lift,st,units,depth=3):
    candidate = gate.Candidate(lift,'seed_only')
    base_n = len(st[0]); initial_keys = tuple(('base',i) for i in range(base_n))
    def key(s,us,keys):
        return frozenset(keys[base_n:]),us,tuple((n,keys[o]) for n,o in s[1])
    reps = [(st,units,initial_keys,0)]; ids = {key(st,units,initial_keys):0}
    rows = []; balances = []; edge_count = 0; contact_count = 0; merges = 0
    cursor = 0
    while cursor < len(reps):
        s,us,keys,d = reps[cursor]
        if d == depth:
            cursor += 1; continue
        oldrow = lift.row(s,us); full = candidate.row(s,us); row = []
        active_groups = {}
        for a,nu in full.items():
            ns = cp.step(s,a)
            ev = (a[0],tuple((n,keys[o]) for n,o in zip(a[1],a[2])))
            nk = keys+(ev,); kk = key(ns,nu,nk)
            if kk not in ids:
                ids[kk] = len(reps); reps.append((ns,nu,nk,d+1))
            else:
                merges += 1
            j = ids[kk]
            if a in oldrow:
                mass,wi,_,active,mode = oldrow[a]
                if active:
                    unit = next(u for u in us if set(a[1]) <= set(old.names(u)))
                    active_groups.setdefault(unit,{})[a[0]] = j
            else:
                # Fixed diagnostic reference kappa=1, not a selected law rate.
                mass = np.prod([u[2] for n in a[1] for u in us if n in old.names(u)])
                wi = None; contact_count += 1
            row.append((j,Q(mass),wi)); edge_count += 1
        for group in active_groups.values():
            assert set(group) == {'Ki','F'}
            balances.append((group['Ki'],group['F']))
        rows.append((cursor,row)); cursor += 1
    parent = list(range(len(reps)))
    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    for a,b in balances:
        parent[root(a)] = root(b)
    groups = {r:i for i,r in enumerate(sorted({root(i) for i in range(len(reps))}))}
    columns = [groups[root(i)] for i in range(len(reps))]
    return rows,columns,{'structural_states':len(reps),'variables_after_balance':len(groups),
                         'row_equations':len(rows),'profile_equalities':len(balances),
                         'edges':edge_count,'contact_edges':contact_count,'commuting_path_merges':merges,
                         'maximum_appended_events':depth}


def main():
    prior = json.loads((HERE/'support_coupled_activity_gate.json').read_text())
    assert prior['all_diagnostic_checks_pass']
    assert all(hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f,h in prior['source_sha256'].items())
    cert = json.loads(old.interval.CERT.read_text())
    assert cert['all_checks_pass'] and all(hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h
          for f,h in cert['source_sha256'].items())
    lift = old.Lift(old.law.system())
    history = [(k,tuple(ns)) for k,ns in prior['patch']['source_history']]
    st,us = gate.replay(lift,history)
    rows,cols,counts = build(lift,st,us)
    center = [Q(n,cert['center_denominator']) for n in cert['center_numerators']]
    n = counts['variables_after_balance']; m = len(rows)+1
    exact = [[Q(0) for j in range(n)] for i in range(m)]
    # Entrywise coefficient uncertainty, sufficient for a robust certificate.
    error = [[Q(0) for j in range(n)] for i in range(m)]
    rad = Q(cert['radius'])
    for i,(src,edges) in enumerate(rows):
        exact[i][cols[src]] -= 1
        for dst,mass,wi in edges:
            exact[i][cols[dst]] += mass*(1 if wi is None else center[wi])
            if wi is not None:
                error[i][cols[dst]] += mass*rad
    exact[-1][cols[0]] = 1
    A = np.array(exact,dtype=float); b = np.zeros(m); b[-1] = 1
    verifying = '--verify' in sys.argv
    if verifying:
        saved = json.loads((HERE/'support_global_continuation_probe.json').read_text())
        assert all(hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f,h in saved['source_sha256'].items())
        assert saved['counts'] == counts and saved['finite_certificate']['certified']
        proposal = saved['numerical_proposal']; rank = m
    else:
        lp = linprog(np.r_[np.zeros(n),-1.],A_ub=hstack([-eye(n),np.ones((n,1))]).tocsr(),
                     b_ub=np.zeros(n),A_eq=hstack([csr_matrix(A),csr_matrix((m,1))]).tocsr(),b_eq=b,
                     bounds=[(0,None)]*(n+1),method='highs')
        assert lp.success,lp.message
        _,R,pivots = qr(A,pivoting=True,mode='economic')
        rank = int(np.sum(abs(np.diag(R)) > 1e-9))
        print('cone',counts,'margin',lp.x[-1],'rank',rank,'rows',m,flush=True)
        proposal = {'status':'NUMERICAL PROPOSAL ONLY','minimum_h':float(min(lp.x[:-1])),
                    'residual':float(np.max(abs(A@lp.x[:-1]-b))),'row_rank':rank}
    verified = {'status':'not_attempted_rank_deficient','certified':False}
    if rank == m:
        # Rational right-inverse correction on m pivot coordinates, all others fixed.
        if verifying:
            vc = saved['finite_certificate']
            chosen = vc['pivot_columns']; denom = vc['fixed_denominator']; invden = vc['inverse_denominator']
            x0 = [Q(v,denom) for v in vc['proposal_numerators']]
            N = [[Q(v,invden) for v in row] for row in vc['inverse_numerators']]
            assert len(chosen) == len(set(chosen)) == m and all(0 <= j < n for j in chosen)
            assert len(x0) == n and len(N) == m and all(len(row) == m for row in N)
        else:
            chosen = [int(i) for i in pivots[:m]]
            denom = 2**32
            x0 = [Q(int(round(v*denom)),denom) for v in lp.x[:-1]]
            inv0 = np.linalg.inv(A[:,chosen]); invden = 2**36
            N = [[Q(int(round(v*invden)),invden) for v in row] for row in inv0]
        B0 = [[exact[i][j] for j in chosen] for i in range(m)]
        Berr = [[error[i][j] for j in chosen] for i in range(m)]
        eta = Q(0)
        for i in range(m):
            rowbound = Q(0)
            for j in range(m):
                defect = (1 if i == j else 0)-sum(N[i][k]*B0[k][j] for k in range(m))
                perturb = sum(abs(N[i][k])*Berr[k][j] for k in range(m))
                rowbound += abs(defect)+perturb
            eta = max(eta,rowbound)
        residual = [sum(exact[i][j]*x0[j] for j in range(n))-Q(int(b[i])) for i in range(m)]
        residual_error = [sum(error[i][j]*abs(x0[j]) for j in range(n)) for i in range(m)]
        beta = max(abs(sum(N[i][k]*residual[k] for k in range(m)))+
                   sum(abs(N[i][k])*residual_error[k] for k in range(m)) for i in range(m))
        assert eta < 1
        correction = beta/(1-eta)
        lower = min(x0)-correction
        assert lower > 0
        verified = {'status':'CERTIFIED finite cone, uniformly over saved root box','certified':True,
                    'inverse_defect_bound':str(eta),'correction_bound':str(correction),'positive_lower_bound':str(lower),
                    'readable_lower_bound':float(lower),'fixed_denominator':denom,'proposal_numerators':[int(x*denom) for x in x0],
                    'pivot_columns':chosen,'inverse_denominator':invden,
                    'inverse_numerators':[[int(x*invden) for x in row] for row in N]}
    if verifying:
        assert verified == saved['finite_certificate']
        assert extinction_control() == saved['extinction_countercontrol']
        print(json.dumps({'status':'READ-ONLY EXACT VERIFICATION PASS; no LP or fit rerun',
                          'finite_positive_lower_bound':verified['readable_lower_bound'],
                          'global_existence_proved':False},indent=2))
        return
    out = {'status':'Finite free-boundary probe; global strict positivity not established',
           'source_preserved':True,'counts':counts,'kappa_reference':1,
           'numerical_proposal':proposal,'finite_certificate':verified,'extinction_countercontrol':extinction_control(),
           'global_existence_criterion':{
               'coordinate_bounds':'Normalize h(root)=1; h(s)<=1/W(path root to s) for each chosen positive path',
               'nonnegative_existence':'Nonempty nested finite cones in these coordinate bounds yield a nonnegative global solution',
               'strict_positive_existence':'For every state s, lim_N max_{h in cone_N} h(s) > 0 is necessary and sufficient',
               'proof_outline':'Nested compactness gives a global solution positive at each separately protected state; a countable positive convex mixture is positive at every state',
               'status':'Criterion established analytically; required model-specific limiting bounds not proved'},
           'scope':['Terminal h values are free, not fixed to a chosen evaluation state',
                    'All rows through two appended events and all their profile balances; successors through three events',
                    'Only actual event-order equivalences merged; further symmetries omitted, so this is a necessary finite relaxation',
                    'Finite positivity, even if rigorously certified, is not global existence',
                    'No global positive h or adopted coupled growth law'],
           'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
                            ('support_global_continuation_probe.py','support_coupled_activity_gate.json',
                             'support_coupled_activity_gate.py','support_guarded_exchange_interval.json')}}
    (HERE/'support_global_continuation_probe.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':out['status'],'counts':counts,'proposal':proposal,
                      'certificate':{k:v for k,v in verified.items() if not isinstance(v,list)}},indent=2),flush=True)


if __name__ == '__main__':
    main()
