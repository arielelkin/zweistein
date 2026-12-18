"""Integer-translation torus attack on the saved [1,7] palette."""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import argparse
import json
import runpy

from ortools.sat.python import cp_model

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent / "certificates"
M=runpy.run_path(str(HERE / "oblique-joint-frontier.py"))
V=runpy.run_path(str(HERE.parent / "reviews" / "oblique-frontier-verify.py"))


def geometry(unit):
    p = [(s,Q) for s,P in enumerate(unit) for Q in M['orientations'](P)]
    collisions = {}
    for i,(_, P) in enumerate(p):
        px,py=zip(*P)
        for j in range(i,len(p)):
            _,Q=p[j]
            qx,qy=zip(*Q)
            b=M['projections'](P)
            collisions[i,j]=tuple((a,c)
                for a,c in product(range(min(px)-max(qx)+1,max(px)-min(qx)),
                                   range(min(py)-max(qy)+1,max(py)-min(qy)))
                if not M['miss'](b,M['projections'](M['shift'](Q,(a,c)))))
    return p,collisions


def solve(w,h,b, p,collisions, allowed):
    residue = lambda x,y: ((x-(y//h)*b)%w, y%h)
    ims = [i for i in range(len(p))
           if not any((dx,dy)!=(0,0) and residue(dx,dy)==(0,0)
                      for dx,dy in collisions[i,i])]
    if {p[i][0] for i in ims}!={0,1}:
        return 'no-orientations', None
    locs=tuple(product(range(w),range(h)))
    model=cp_model.CpModel()
    v = {(i,x,y):model.new_bool_var(f'{i}/{x}/{y}') for i in ims for x,y in locs}
    # Translation permits one first-species tile to have anchor (0,0).
    model.add_bool_or(v[i,0,0] for i in ims if p[i][0]==0)
    # A finite set of feasible species counts at the given determinant.
    a=[sum(v[i,x,y] for i in ims if p[i][0]==s for x,y in locs) for s in (0,1)]
    model.add_allowed_assignments(a,allowed)
    for k,i in enumerate(ims):
        for j in ims[k:]:
            mods=set(residue(x,y) for x,y in collisions[i,j])
            if i==j:
                mods.discard((0,0))
            for x,y in locs:
                v1=v[i,x,y]
                for a,b1 in mods:
                    r,s=residue(x+a,y+b1)
                    v2=v[j,r,s]
                    if i!=j or v1.index<v2.index:
                        model.add_bool_or((~v1,~v2))
    solver=cp_model.CpSolver()
    solver.parameters.num_search_workers=1
    solver.parameters.random_seed=0
    solver.parameters.max_number_of_conflicts=4000
    status=solver.solve(model)
    if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        return 'witness',dict(vectors=[(w,0),(b,h)],area=w*h,
                tiles=[(p[i][0],M['shift'](p[i][1],(x,y))) for (i,x,y),var in v.items() if solver.value(var)])
    return solver.status_name(status),None


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    saved=json.loads((ROOT / 'oblique-frontier-early-period.json').read_text())['deepest']
    unit=tuple(map(V['poly'],saved['unit']))
    p,collisions=geometry(unit)
    counts=defaultdict(list)
    witness=None
    for D in (25,34,41,43,50,52):
        possible=[(a,b) for a,b in product(range(1,D//16+1),range(1,D//9+1)) if 16*a+9*b==D]
        for w in range(1,D+1):
            if D%w:
                continue
            for b in range(w):
                status,witness=solve(w,D//w,b,p,collisions,possible)
                counts[status].append((w,D//w,b))
                if witness:
                    break
            if witness:
                break
        print(D,{k:len(v) for k,v in counts.items()},flush=True)
        if witness:
            V['check_period'](witness,unit)
            break
    result=dict(pair=saved['pair'],area2=[M['area2'](P) for P in unit],counts=counts,witness=witness)
    blob=json.dumps(result,sort_keys=True,separators=(',',':'))+'\n'
    if args.output:
        args.output.write_text(blob)
    else:
        assert blob==(ROOT / 'oblique-frontier-quotient.json').read_text()


if __name__=='__main__':
    main()
