"""Support-first diagnostic for carrier exchange across branching units.

No probability law is fitted or asserted. Replays actual baseline histories;
all fresh cross edges are hypothetical positive support, not certified rates.
"""
from collections import Counter, deque
from itertools import combinations
from pathlib import Path
import hashlib
import json
import support_atomic_exchange_branching as old

HERE = Path(__file__).resolve().parent
cp, model, Q = old.cp, old.model, old.Q


def swapped(units, a):
    x, y = a[1]
    ux = next(u for u in units if x in old.names(u))
    uy = next(u for u in units if y in old.names(u))
    assert ux != uy
    def change(u, before, after):
        return u[0], tuple(tuple(after if n == before else n for n in r) for r in u[1]), u[2]
    return old.canonical([u for u in units if u not in (ux, uy)] +
                         [change(ux, x, y), change(uy, y, x)])


class Candidate:
    def __init__(self, lift, mode):
        self.lift, self.mode = lift, mode

    def cross(self, st, units):
        out = {}
        for a in cp.menu(st):
            if a[0] != 'Ki':
                continue
            ux, uy = [next(u for u in units if n in old.names(u)) for n in a[1]]
            if ux == uy:
                continue
            # Developed-unit swap is the target; seed contacts are a separate control.
            if self.mode == 'seed_only':
                if ux[0] != 'seed' or uy[0] != 'seed':
                    continue
            elif ux[0] != 'exchange' or uy[0] != 'exchange':
                continue
            nu = swapped(units, a)
            if self.mode == 'certified_successors':
                try:
                    self.lift.validate(cp.step(st, a), nu)
                except AssertionError:
                    continue
            out[a] = nu
        return out

    def row(self, st, units):
        out = {a:v[2] for a,v in self.lift.row(st, units).items()}
        out.update(self.cross(st, units))
        return out


def joint_key(st, units):
    """Only deduplicates the search, never used to verify a counterexample."""
    ns = tuple(n for u in units for r in u[1] for n in r)
    owners = dict(st[1])
    rel = tuple(0 if owners[x] == owners[y] else
                1 if st[0][owners[y]] >> owners[x] & 1 else
                -1 if st[0][owners[x]] >> owners[y] & 1 else 2
                for x in ns for y in ns)
    return tuple((u[0],tuple(map(len,u[1])),u[2]) for u in units), rel


def audit(candidate, st, units, counts):
    rr = candidate.row(st, units)
    cross = candidate.cross(st, units)
    counts['fixtures'] += 1
    counts['cross_edges'] += len(cross)
    for a, nu in cross.items():
        try:
            candidate.lift.validate(cp.step(st, a), nu)
        except AssertionError:
            return {'failure':'outside_certified_unit_domain','action':a,'next_units':nu}
    for a,b in combinations(cp.menu(st),2):
        def potential_cross(x):
            return x[0] == 'Ki' and not any(set(x[1]) <= set(old.names(u)) for u in units)
        if set(a[1]) & set(b[1]) or not (potential_cross(a) or potential_cross(b)):
            continue
        paths = []
        for x,y in ((a,b),(b,a)):
            nx = rr.get(x)
            ny = None if nx is None else candidate.row(cp.step(st,x),nx).get(y)
            paths.append({'first_supported':nx is not None, 'second_supported':ny is not None,
                          'positive':ny is not None,'after_first':nx,'endpoint_units':ny})
        counts['cross_disjoint_squares'] += 1
        n = len(st[0]); rename = dict(enumerate(range(n+2)))
        rename[n],rename[n+1] = n+1,n
        assert cp.shape(cp.step(cp.step(st,a),b)) == cp.shape(cp.step(cp.step(st,b),a),rename)
        counts['native_endpoint_matches'] += 1
        if paths[0]['positive'] != paths[1]['positive']:
            return {'failure':'one_sided_positive_square','a':a,'b':b,'paths':paths}
        if paths[0]['positive'] and paths[0]['endpoint_units'] != paths[1]['endpoint_units']:
            return {'failure':'unit_routing_mismatch','a':a,'b':b,'paths':paths}
        counts['positive_squares' if paths[0]['positive'] else 'zero_squares'] += 1
    return None


def replay(lift, history):
    st = ((0,), (('R',0),)); units = old.canonical([('seed',(('R',),),Q(1))])
    for kind, inputs in history:
        a = cp.pick(st,kind,tuple(inputs))
        units = lift.row(st,units)[a][2]; st = cp.step(st,a)
    return st, units


def search(lift, prior, mode, limit=1200):
    prefix = []
    for h in prior['single_seed_history']:
        prefix.append((h['kind'], tuple(h['inputs'])))
        if h['mode'] == 'fork':
            break
    st, units = replay(lift,prefix)
    assert len(units) == 2 and all(u[0] == 'seed' for u in units)
    todo = deque([(st,units,tuple(prefix))]); seen = {joint_key(st,units)}
    counts = Counter(); candidate = Candidate(lift, mode)
    while todo and counts['fixtures'] < limit:
        st,units,hist = todo.popleft()
        failure = audit(candidate,st,units,counts)
        if failure:
            sr,ur = replay(lift,hist)
            assert (sr,ur) == (st,units)
            assert audit(candidate,sr,ur,Counter()) == failure
            return {'candidate_passes':False,'counts':dict(counts),'witness':
                    {'baseline_history':hist,'state':st,'units':units,**failure},
                    'actual_single_seed_history_replayed':True}
        for a,v in lift.row(st,units).items():
            if v[4] == 'fork':
                continue  # Restricts search only, NOT rows or comparisons.
            ns,nu = cp.step(st,a),v[2]; k = joint_key(ns,nu)
            if k not in seen:
                seen.add(k); todo.append((ns,nu,hist+((a[0],a[1]),)))
    return {'candidate_passes':None,'counts':dict(counts),'witness':None,
            'search_exhausted':not todo,'scope':'No failure found in this search; not a law certificate'}


def seed_control(lift, prior):
    prefix = []
    for h in prior['single_seed_history']:
        prefix.append((h['kind'], tuple(h['inputs'])))
        if h['mode'] == 'fork':
            break
    st, units = replay(lift,prefix)
    parents = [old.names(u)[0] for u in units]
    def take(kind,inputs):
        nonlocal st,units
        a = cp.pick(st,kind,tuple(inputs))
        units = lift.row(st,units)[a][2]; st = cp.step(st,a)
        prefix.append((kind,inputs))
    for p in parents:
        take('S',(p,))
        u = next(u for u in units if u[0] == 'exchange')
        word = old.find_word(old.project(st,old.names(u)),u[1],
                             lambda s,r,a:old.is_fork(r,a))
        for k,ns in word:
            take(k,ns)
    assert len(units) == 4 and all(u[0] == 'seed' for u in units)
    assert replay(lift,prefix) == (st,units)
    candidate = Candidate(lift,'seed_only'); counts = Counter()
    assert audit(candidate,st,units,counts) is None
    cross = candidate.cross(st,units)
    assert cross
    a,b = next((a,b) for a,b in combinations(cross,2) if not set(a[1]) & set(b[1]))
    # Check an actual contact successor, including pairs legal only after it.
    assert audit(candidate,cp.step(st,a),cross[a],counts) is None
    # Complete first-step baseline preparation controls, not population scans.
    for x,v in lift.row(st,units).items():
        assert audit(candidate,cp.step(st,x),v[2],counts) is None
    c = next(x for x in lift.row(st,units) if not set(x[1]) & set(a[1]))
    after_a = cp.step(st,a); ua = cross[a]
    after_c = cp.step(st,c); uc = lift.row(st,units)[c][2]
    k0,ka,kc = len(cross),len(candidate.cross(after_a,ua)),len(candidate.cross(after_c,uc))
    assert (k0,ka,kc) == (4,1,2)
    assert c in candidate.row(after_a,ua) and a in candidate.row(after_c,uc)
    m = lift.row(st,units)[c][0]
    assert lift.row(after_a,ua)[c][0] == m
    # The mixture is normalized: (1-lambda)*old + lambda*uniform contacts,
    # with old alone when no contact exists. No numeric lambda is selected.
    mix = {'a':a,'c':c,'contacts_before':k0,'contacts_after_a':ka,'contacts_after_c':kc,
           'seed_preparation_budget':str(m),'common_factor':'lambda*(1-lambda)',
           'a_then_c_coefficient':str(m/k0),'c_then_a_coefficient':str(m/kc),
           'reverse_over_forward':str(Q(k0,kc)),
           'conclusion':'Fails for every 0 < lambda < 1; only this uniform contact-pool mixture is excluded'}
    assert m/k0 != m/kc
    class NativeControl:
        def row(self,s,us):
            # Deliberate unit-coefficient native-map comparison, NOT a normalized row.
            return {x:(Q(1),None,nu,False,'native_shape_control') for x,nu in candidate.row(s,us).items()}
        equal_products = staticmethod(lambda x,y:x == y)
    direct = {'two_disjoint_contacts':old.direct_square(NativeControl(),st,units,a,b),
              'contact_and_remote_preparation':old.direct_square(NativeControl(),st,units,a,c)}
    return {'support_control_passes':True,'counts':dict(counts),
            'single_seed_history':prefix,'state':st,'units':units,
            'two_disjoint_cross_contacts':[a,b],
            'unit_coefficient_native_map_checks':direct,'uniform_contact_pool_obstruction':mix,
            'scope':'Whole-front seed swaps only; no rates or normalized extension certified'}


def compact_witness(lift,result):
    w = result['witness']
    if not w or w['failure'] != 'one_sided_positive_square':
        return None
    st,units = replay(lift,w['baseline_history'])
    mapping = {}
    for i,u in enumerate(units):
        for j,r in enumerate(u[1]):
            for k,n in enumerate(r):
                mapping[n] = f'U{i+1}{"C" if j == 0 else "S"}{k+1}'
    def keys(s,us):
        return [lift.ids.get(model.raw.key(old.project(s,old.names(u)),u[1]),'outside')
                for u in us]
    a,b = w['a'],w['b']; na = swapped(units,a)
    nr = Candidate(lift,'certified_successors').row(st,units)[b]
    assert b in lift.row(st,units)  # Stronger witness: the enabling event is old internal dynamics.
    return {'names':mapping,'owners':{mapping[n]:o for n,o in st[1]},
            'a':[mapping[n] for n in a[1]],'b':[mapping[n] for n in b[1]],
            'source_unit_interfaces':keys(st,units),
            'after_forbidden_a_unit_interfaces':keys(cp.step(st,a),na),
            'after_permitted_b_unit_interfaces':keys(cp.step(st,b),nr),
            'after_b_then_a_unit_interfaces':keys(cp.step(cp.step(st,b),a),swapped(nr,a))}


def main():
    prior = json.loads((HERE/'support_atomic_exchange_branching.json').read_text())
    assert prior['all_checks_pass']
    assert all(hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h
               for f,h in prior['source_sha256'].items())
    lift = old.Lift(old.law.system())
    results = {}
    for mode in ('developed_unrestricted','certified_successors'):
        results[mode] = search(lift,prior,mode)
        print(mode, results[mode]['counts'],
              None if results[mode]['witness'] is None else results[mode]['witness']['failure'],flush=True)
    control = seed_control(lift,prior)
    compact = compact_witness(lift,results['certified_successors'])
    assert results['developed_unrestricted']['witness']['failure'] == 'outside_certified_unit_domain'
    assert results['certified_successors']['witness']['failure'] == 'one_sided_positive_square'
    print('seed_control', control['counts'],flush=True)
    out = {'status':'Support-first cross-unit diagnostic; no probabilities assigned',
           'results':results,'prior_sources_preserved':True,
           'seed_whole_front_control':control,'compact_obstruction':compact,
           'scope':['Finite counterexamples reject these declared support extensions only',
                    'Old local support, native maps and unit routing retained except cross-unit carrier swap',
                    'Seed-only swaps keep seed types and budgets, not a merger into an exchange unit',
                    'No fit; no claim that every possible inter-unit law is excluded'],
           'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
                            ('support_cross_unit_exchange_gate.py','support_atomic_exchange_branching.py',
                             'support_atomic_exchange_branching.json')}}
    (HERE/'support_cross_unit_exchange_gate.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print('saved support_cross_unit_exchange_gate.json',flush=True)


if __name__ == '__main__':
    main()
