"""Stratified bound-3 joint growth with exact period tests at four depths."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import argparse
import json
import runpy

M = runpy.run_path(str(Path(__file__).with_name('oblique-joint-frontier.py')))
DEPTHS = (24,36,48,64)
QUOTA = 120
NODE_CAP = 240


def data(patch):
    return [[s,level,p] for s,level,(p,*_) in patch]


def case(A,B,seed):
    period = None
    attempts = []

    def probe(patch):
        nonlocal period
        n = len(patch)
        if n not in DEPTHS:
            return False
        attempts.append(n)
        period = M['period_attack'](patch)
        return period is not None

    patch,counts = M['expand'](A,B,seed,QUOTA,NODE_CAP,probe)
    return patch,counts,attempts,period


def calibration():
    p = Path(__file__).resolve().parents[1]/'certificates'/'oblique-joint-frontier.json'
    old = json.loads(p.read_text())['best']
    def poly(verts):
        return tuple(map(tuple,verts))
    A,B = map(poly,old['unit'])
    a,P,whole = old['joint']
    seed = tuple(a),poly(P),whole
    early,c,attempts,period = case(A,B,seed)
    assert period is not None
    late,l = M['expand'](A,B,seed,QUOTA,NODE_CAP)
    return dict(early_depth=len(early),early_nodes=c['nodes'],late_depth=len(late),
                late_nodes=l['nodes'],attempts=attempts,
                early_vectors=period['vectors'],early_area=period['area'])


def sweep():
    rows,excluded = M['shape_catalogue'](3)
    ns = sum(len(p)==5 for _,p in rows)
    n = len(rows)-ns
    selected = list(combinations(range(ns),2))
    for i in range(ns):
        selected.extend((i,ns+(k*n//16+17*i)%n) for k in range(16))
    counts = Counter()
    deepest = {}
    periods = []
    depth_histogram=Counter()
    for i,j in selected:
        A,B = rows[i][1],rows[j][1]
        if not M['parameters'](A,B):
            counts['star_reject'] += 1
            continue
        joints = list(M['native_joints'](A,B))
        if not joints:
            counts['joint_reject'] += 1
            continue
        if M['periodic_dimer'](A,B,joints):
            counts['periodic_dimer_reject'] += 1
            continue
        counts['pairs_after_gates'] += 1
        pair_best = {}
        dismissed = False
        for seed in joints:
            patch,branches,attempts,period = case(A,B,seed)
            n = len(patch)
            counts['joints'] += 1
            counts['nodes'] += branches['nodes']
            counts['period_probes'] += len(attempts)
            counts.update(f'probed_depth_{d}' for d in attempts)
            depth_histogram[n] += 1
            if period is not None:
                late,a = M['expand'](A,B,seed,QUOTA,NODE_CAP)
                periods.append(dict(pair=[i,j],unit=[A,B],seed=seed,early_depth=n,
                                    late_depth=len(late),early_nodes=branches['nodes'],
                                    late_nodes=a['nodes'],attempts=attempts,
                                    witness=period,pieces=data(patch)))
                counts['saved_growth_nodes'] += a['nodes']-branches['nodes']
                dismissed = True
                break
            if n>pair_best.get('depth',0):
                pair_best=dict(pair=[i,j],unit=[A,B],seed=seed,depth=n,
                             attempts=attempts,pieces=data(patch))
            if n==QUOTA:
                counts['quota_reached'] += 1
                break
        if not dismissed and pair_best['depth']>deepest.get('depth',0):
            deepest = pair_best
    return dict(catalogue=[ns,len(rows)-ns],selection=selected,excluded=excluded,
                quota=QUOTA,node_cap=NODE_CAP,depths=DEPTHS,
                counts=counts,depth_histogram=depth_histogram,deepest=deepest,
                periods=periods,calibration=calibration())


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=sweep()
    print({k:v for k,v in result.items() if k not in ('deepest','periods','selection')},flush=True)
    print('periodic pairs:',[(row['pair'],row['early_depth'],row['late_depth'])
                            for row in result['periods']],flush=True)
    print('best surviving patch:',result['deepest']['pair'],result['deepest']['depth'],flush=True)
    blob=json.dumps(result,sort_keys=True,separators=(',',':'))+'\n'
    if args.output:
        args.output.write_text(blob)
    else:
        file=Path(__file__).resolve().parents[1]/'certificates'/'oblique-frontier-early-period.json'
        assert file.read_text()==blob
