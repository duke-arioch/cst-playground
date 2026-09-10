"""Branching lift of the certified finite exchange law at a full-front event.

No optimization and no rounded weights used as probabilities. Scalar square
checks are monomial identities in the previously certified exact root. Units
contain the old two distinct context roles; different units never exchange.
"""
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import support_guarded_exchange_law as law
import support_guarded_exchange_interval as interval

HERE = Path(__file__).resolve().parent
model = law.model
cp = model.cp


def names(unit):
    return sum(unit[1],())


def canonical(units):
    return tuple(sorted((kind,tuple(tuple(sorted(g)) for g in roles),Q(m)) for kind,roles,m in units))


def project(st, selected):
    selected = set(selected)
    return st[0],tuple((n,o) for n,o in st[1] if n in selected)


def is_fork(roles, act):
    return tuple(map(len,roles)) == (1,1) and act[0] == 'Ki'


class Lift:
    def __init__(self, system):
        self.system = system
        self.ids = {model.raw.key(s,r):i for i,(s,r,prefix) in enumerate(system['reps'])}
        self.weight_ids = {k:i for i,k in enumerate(system['keys'])}
        self.squares = {frozenset((tuple(sorted((a,b))),tuple(sorted((c,d)))))
                        for a,b,c,d in system['squares']}

    def validate(self, st, units):
        used = [n for u in units for n in names(u)]
        assert sorted(used) == [n for n,o in st[1]] and len(used) == len(set(used))
        assert sum(u[2] for u in units) == 1 and all(u[2] > 0 for u in units)
        for kind,roles,m in units:
            if kind == 'seed':
                assert tuple(map(len,roles)) == (1,)
            else:
                assert kind == 'exchange'
                assert model.raw.key(project(st,sum(roles,())),roles) in self.ids

    def row(self, st, units):
        self.validate(st,units); out = {}
        for u in units:
            kind,roles,m = u; rest = [v for v in units if v != u]
            local = project(st,names(u))
            if kind == 'seed':
                n = roles[0][0]; act = cp.pick(st,'S',(n,))
                nr = (('S0('+n+')',),('S1('+n+')',))
                nxt = canonical(rest+[('exchange',nr,m)])
                out[act] = (m,None,nxt,False,'prepare')
                continue
            rr = model.support(local,roles)
            row_ids = []
            for act,nr in rr.items():
                wid = self.weight_ids[law.action_key(local,roles,act)]; row_ids.append(wid)
                if is_fork(roles,act):
                    assert set(act[1]) == set(names(u))
                    nxt = canonical(rest+[('seed',((n,),),m/2) for n in act[1]])
                    mode = 'fork'
                else:
                    nxt = canonical(rest+[('exchange',nr,m)])
                    mode = 'exchange' if not any(set(act[1]) <= set(r) for r in roles) else 'ordinary'
                out[act] = (m,wid,nxt,model.base.active(roles,act),mode)
            i = self.ids[model.raw.key(local,roles)]
            assert Counter(row_ids) == Counter(self.system['rows'][i])
        return out

    def equal_products(self, left, right):
        ca,ia = left; cb,ib = right
        if ca != cb:
            return False
        return ca == 0 or ia == ib or frozenset((ia,ib)) in self.squares


def audit(lift, st, units, counts):
    rr = lift.row(st,units)
    for act,(m,w,nxt,active,mode) in rr.items():
        lift.validate(cp.step(st,act),nxt)
        counts['positive_edges'] += 1
        counts['edges_'+mode] += 1
    for a,b in combinations(cp.menu(st),2):
        if set(a[1]) & set(b[1]):
            continue
        paths = []
        for x,y in ((a,b),(b,a)):
            if x not in rr:
                paths.append(((Q(0),()),None)); continue
            mx,ix,nx,ax,mode = rr[x]
            ry = lift.row(cp.step(st,x),nx)
            if y not in ry:
                paths.append(((Q(0),()),None)); continue
            my,iy,ny,ay,mode_y = ry[y]
            assert y in rr and rr[y][3] == ay
            paths.append(((mx*my,tuple(sorted(i for i in (ix,iy) if i is not None))),ny))
        assert lift.equal_products(paths[0][0],paths[1][0]),(st,units,a,b,paths)
        if paths[0][0][0]:
            assert paths[0][1] == paths[1][1]
            counts['positive_squares'] += 1
            if 'fork' in (rr[a][4],rr[b][4]):
                counts['positive_fork_spectator_squares'] += 1
            if set(a[2]) & set(b[2]):
                counts['positive_shared_owner_squares'] += 1
        else:
            counts['zero_squares'] += 1
        n = len(st[0]); rename = dict(enumerate(range(n+2))); rename[n],rename[n+1] = n+1,n
        assert cp.shape(cp.step(cp.step(st,a),b)) == cp.shape(cp.step(cp.step(st,b),a),rename)
        counts['native_squares'] += 1
    counts['fixtures'] += 1


def combine(st1,u1,st2,u2):
    # Independent pasts share one root. This is a diagnostic product boundary,
    # not a claim that all these products occur before a chosen global time.
    n1 = len(st1[0]); remap = {0:0,**{i:n1+i-1 for i in range(1,len(st2[0]))}}
    past = list(st1[0])
    for mask in st2[0][1:]:
        past.append(sum(1<<remap[i] for i in range(len(st2[0])) if mask>>i&1))
    def relabel(unit,prefix,m):
        kind,roles,_ = unit
        return kind,tuple(tuple(prefix+n for n in g) for g in roles),m
    entries = tuple(sorted([('L'+n,o) for n,o in st1[1]]+[('R'+n,remap[o]) for n,o in st2[1]]))
    return (tuple(past),entries),canonical([relabel(u1,'L',Q(2,5)),relabel(u2,'R',Q(3,5))])


def find_word(st,roles,predicate):
    todo = deque([(st,roles,())]); seen = set()
    while todo:
        s,r,word = todo.popleft(); key = model.raw.key(s,r)
        if key in seen:
            continue
        seen.add(key)
        for a,nr in model.support(s,r).items():
            if predicate(s,r,a):
                return word+((a[0],a[1]),)
            if not is_fork(r,a):
                todo.append((cp.step(s,a),nr,word+((a[0],a[1]),)))
    raise AssertionError('Requested witness unreachable before fork')


def evolve(lift,st,units,act,vector,tag):
    mass,wid,nxt,active,mode = lift.row(st,units)[act]
    kind,inputs,owners = act; result = {}
    for (live0,archive),(coef,indices) in vector.items():
        live = dict(live0); qs = tuple(live[n] for n in inputs)
        for edges,outs,v2 in cp.native(kind,qs):
            nn = (tuple('S'+str(i)+'('+inputs[0]+')' for i in range(2)) if kind == 'S'
                  else ('F('+','.join(inputs)+')',) if kind == 'F' else inputs)
            nl = {n:q for n,q in live.items() if n not in inputs}; nl.update(zip(nn,outs))
            rec = tuple((tag,o,q) for o,q in zip(dict.fromkeys(owners),edges))
            dest = tuple(sorted(nl.items())),tuple(sorted(archive+rec))
            assert dest not in result
            ii = tuple(sorted(indices+(() if wid is None else (wid,))))
            result[dest] = coef*mass*v2*cp.profile(kind,qs,active),ii
    return cp.step(st,act),nxt,result


def direct_square(lift,st,units,a,b):
    ports = tuple(n for n,o in st[1]); counts = Counter()
    for qs in product(range(9),repeat=len(ports)):
        vec = {(tuple(zip(ports,qs)),(('old',-1,0),)):(Q(1),())}
        sx,ux,vx = evolve(lift,st,units,a,vec,'a')
        _,_,ab = evolve(lift,sx,ux,b,vx,'b')
        sx,ux,vx = evolve(lift,st,units,b,vec,'b')
        _,_,ba = evolve(lift,sx,ux,a,vx,'a')
        assert ab.keys() == ba.keys()
        assert all(lift.equal_products(ab[k],ba[k]) for k in ab)
        assert all(('old',-1,0) in archive for live,archive in ab)
        counts['columns'] += 1; counts['entries'] += len(ab)
    return dict(counts)


def main():
    checks = {}
    def check(name,value):
        checks[name] = bool(value); assert value,name
    last = json.loads((HERE/'support_native_contact_renewal.json').read_text())
    check('previous_renewal_result_and_sources_preserved',last['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f,h in last['source_sha256'].items()))
    cert = json.loads(interval.CERT.read_text())
    verified = interval.verify(cert)  # Read-only, exact verifier; never build/optimize.
    check('frozen_exact_root_and_all_native_contracts_reverified',verified['all_checks_pass'])
    system = law.system(); lift = Lift(system)
    seed_st = ((0,),(('R',0),)); seed_u = ('seed',(('R',),),Q(1))
    units = canonical([seed_u]); setup = cp.pick(seed_st,'S',('R',))
    boot_units = lift.row(seed_st,units)[setup][2]; boot_st = cp.step(seed_st,setup)
    boot_id = lift.ids[model.raw.key(boot_st,boot_units[0][1])]
    check('single_seed_native_split_prepares_certified_interface',boot_id == 9)
    forks = [(i,j,a,v) for i,j,a,r,v in system['edges'] if is_fork(system['reps'][i][1],a)]
    check('unique_fork_interface_consumes_whole_unit_front',len(forks) == 1 and forks[0][0:2] == (2,9))
    adj = {i:[] for i in range(58)}; rev = {i:[] for i in range(58)}
    for i,j,a,r,v in system['edges']:
        if is_fork(system['reps'][i][1],a):
            continue
        adj[i].append(j); rev[j].append(i)
    seen = {boot_id}; todo = deque([boot_id])
    while todo:
        i = todo.popleft()
        for j in adj[i]:
            if j not in seen:
                seen.add(j); todo.append(j)
    distance = {forks[0][0]:1}; todo = deque(distance)
    while todo:
        j = todo.popleft()
        for i in rev[j]:
            if i not in distance:
                distance[i] = distance[j]+1; todo.append(i)
    check('all_old_interfaces_reachable_without_previous_fork',len(seen) == 58)
    check('uniform_seven_selection_path_to_fork',len(distance) == 58 and max(distance.values()) == 7)
    counts = Counter(); fixtures = [(seed_st,seed_u)]+[(s,('exchange',r,Q(1))) for s,r,_ in system['reps']]
    for s,u in fixtures:
        audit(lift,s,canonical([u]),counts)
    # Every old interface against seed, fork-ready unit, and a four-port unit.
    four = next(i for i,(s,r,p) in enumerate(system['reps']) if tuple(map(len,r)) == (2,2))
    for s,u in fixtures:
        for index in (0,forks[0][0]+1,four+1):
            ss,uu = combine(s,u,*fixtures[index]); audit(lift,ss,uu,counts)
    check('local_and_product_boundary_native_squares',counts['positive_squares'] > 0 and counts['zero_squares'] > 0)
    check('fork_has_nonvacuous_external_spectator_comparisons',counts['positive_fork_spectator_squares'] > 0)
    # Actual history: grow both context groups and cross their memberships.
    st,us = seed_st,units; history = []
    def take(k,ns):
        nonlocal st,us
        a = cp.pick(st,k,tuple(sorted(ns))); m,w,nxt,active,mode = lift.row(st,us)[a]
        before = us
        st,us = cp.step(st,a),nxt
        history.append({'kind':k,'inputs':ns,'root_weight_index':w,'budget':str(m),
                        'active':active,'mode':mode,'before':before,'after':us})
    take('S',('R',))
    exchange_word = find_word(st,us[0][1],lambda s,r,a:tuple(map(len,r)) == (2,2) and
                             not any(set(a[1]) <= set(g) for g in r))
    for k,ns in exchange_word:
        take(k,ns)
    check('actual_cross_group_exchange_after_both_groups_develop',history[-1]['mode'] == 'exchange' and
          tuple(map(len,history[-1]['before'][0][1])) == (2,2) and history[-1]['before'] != history[-1]['after'])
    fork_word = find_word(st,us[0][1],lambda s,r,a:is_fork(r,a))
    for k,ns in fork_word:
        take(k,ns)
    check('same_single_seed_history_contains_exchange_and_unit_birth',len(us) == 2 and all(u[0] == 'seed' for u in us))
    audit(lift,st,us,counts)
    a,b = [cp.pick(st,'S',(u[1][0][0],)) for u in us]
    direct = {'shared_owner_newborn_preparations':direct_square(lift,st,us,a,b)}
    fs,fu = fixtures[forks[0][0]+1]
    ds,du = combine(fs,fu,seed_st,seed_u)
    dr = lift.row(ds,du)
    a = next(a for a,v in dr.items() if v[4] == 'fork')
    b = next(a for a,v in dr.items() if v[4] == 'prepare')
    direct['full_front_fork_and_remote_preparation'] = direct_square(lift,ds,du,a,b)
    check('new_fork_and_seed_full_record_quantum_columns',sum(v['columns'] for v in direct.values()) == 810)
    newborn = us[0][1][0][0]
    take('S',(newborn,))
    target = next(u for u in us if u[0] == 'exchange')
    child_word = find_word(project(st,names(target)),target[1],lambda s,r,a:tuple(map(len,r)) == (2,2) and
                           not any(set(a[1]) <= set(g) for g in r))
    for k,ns in child_word:
        take(k,ns)
    check('newborn_unit_grows_and_exchanges_without_a_new_activation_law',history[-1]['mode'] == 'exchange')
    # General scope: no event ever consumes two different unit fronts.
    other = next(u for u in us if u[0] == 'seed')
    take('S',(other[1][0][0],))
    missing = next(a for a in cp.menu(st) if a[0] == 'Ki' and
                   not any(set(a[1]) <= set(names(u)) for u in us))
    check('cross_unit_contact_remains_a_native_legal_zero',missing not in lift.row(st,us))
    # Countercontrol: a partial exchange cannot simply restart a unit and
    # freeze its untouched carriers while retaining the old earlier weights.
    bad = None
    for s,r,_ in system['reps']:
        rr = model.support(s,r)
        for a in rr:
            if any(set(a[1]) <= set(g) for g in r) or is_fork(r,a):
                continue
            for b in rr:
                if set(a[1]) & set(b[1]):
                    continue
                after_a = model.support(cp.step(s,a),rr[a])
                after_b = model.support(cp.step(s,b),rr[b])
                if b in after_a and a in after_b:
                    bad = {'state':s,'roles':r,'partial_exchange':a,'untouched_action':b,
                           'defect':'freezing the untouched action after exchange gives zero versus a strictly positive certified product'}
                    break
            if bad:break
        if bad:break
    check('partial_front_restart_countercontrol_is_nonvacuous',bad is not None)
    eps = Q(verified['exact_bounds']['physical_branch_lower_bound'])
    check('positive_state_uniform_absorption_and_exchange_bound_available',eps > 0 and len(exchange_word) > 0)
    out = {'status':'Conditional all-length birth plus genuine cross-context exchange from one native seed; cross-unit interaction still excluded',
           'all_checks_pass':all(checks.values()),'checks':checks,'counts':dict(counts),
           'exact_probability_method':'m times the prior certified exact root coordinate; no rounded center treated as a law',
           'bootstrap_interface':boot_id,'fork_interface':forks[0][0],
           'distance_to_fork':dict(Counter(distance.values())),
           'direct_quantum_columns':direct,
           'single_seed_history':history,'nonterminal_exchange_word_length':len(exchange_word),
           'missing_legal_cross_unit_action':missing,'partial_restart_countercontrol':bad,
           'general_theorem':{'scope':'normalized coherent-record finite unit law with reset only at a full-front-consuming event, prepared children, conserved positive unit budgets',
             'composition':'inside-unit squares inherited; between-unit factors commute; reset has no untouched same-unit carrier',
             'growth':'each born unit forks almost surely, every finite genealogical address appears, population unbounded',
             'nonterminal_exchange':'uniform positive pre-fork exchange witness repeated along a genealogical line gives infinitely many actual cross-context exchanges almost surely',
             'expected_unit_lifetime_bound':'(1 + 7/epsilon^7)/m global events from seed; conservative, no physical time interpretation',
             'epsilon':str(eps)},
           'scope':['Separate lifted process; old finite unit probabilities reused exactly, but the fork continuation and single-seed preparation are supplied',
                    'Each exchange unit retains two distinct inherited context types and the owner guard',
                    'At two-singleton cross Ki the whole unit is replaced by two seed units of half its budget',
                    'Child quantum states are native outputs; no reset to a chosen state, record erasure, or added contact draw',
                    'Cross-context exchange within a unit is genuine; cross-unit contacts remain forbidden',
                    'No unique rates, general growing interaction network, Bell-causality theorem, continuum, geometry or QG'],
           'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
             ('support_atomic_exchange_branching.py','support_native_contact_renewal.json',
              'support_guarded_exchange_interval.json','support_guarded_exchange_interval.py','support_guarded_exchange_law.py')}}
    (HERE/'support_atomic_exchange_branching.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps(out,indent=2,default=str))


if __name__ == '__main__':
    main()
