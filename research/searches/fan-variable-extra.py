"""Additional four-role cases with changing bases."""
from itertools import combinations, combinations_with_replacement
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import z3
import runpy
import json

root=Path(__file__).resolve().parents[1]
solve=runpy.run_path(str(root/'searches'/'fan-variable.py'))['solve']

def geometry(s,a,e):
    # With all lengths and two indexed angles fixed the pentagon is rigid.
    for f in range(5):
        for d in (1,-1):
            sides=[e[j]==e[5+(f+j*d-(d<0))%5] for j in range(5)]
            angles=[a[j]==a[5+(f+j*d)%5] for j in range(5)]
            s.add(z3.Implies(z3.And(sides),z3.AtMost(*angles,1)))

def strengthened(s,a,e):
    geometry(s,a,e)
    # Equilateral pentagon diagonal comparison.
    for b in (0,5):
        equal=z3.And([e[b]==e[b+i] for i in range(1,5)])
        for k in range(5):
            i,j,h,m,l=[b+(k+d)%5 for d in range(5)]
            s.add(z3.Implies(equal,(3*a[i]>1)==(a[h]+a[m]>1)))
            s.add(z3.Implies(equal,3*a[i]!=1))

def keys():
    def dual(t):return t if t<3 else 10-t
    for i,j in combinations_with_replacement(range(1,8),2):
        if i==j==5:continue
        yield f'3{i}{j}'
        if (i,j)<=tuple(sorted((dual(i),dual(j)))):
            yield f'4{i}{j}'

def split_keys():
    def unpack(k):return k%5,1 if k<5 else -1
    def pack(f,d):return f%5+5*(d<0)
    def canon(w):
        return min(sorted(pack((f-h)*e,d*e) for f,d in map(unpack,w)) for h,e in map(unpack,w))
    for p,q in combinations(range(1,10),2):
        poses=[0,p,q]
        if poses!=canon(poses):continue
        yield f'3p{p}{q}'
        if poses<=canon([pack(f+2*d,-d) for f,d in map(unpack,poses)]):
            yield f'4p{p}{q}'

def run(key):
    if key[1]=="p":
        rule=strengthened if key=="3p29" else geometry
        return solve(int(key[0]),0,0,extra=rule,third=tuple(map(int,key[2:])))

    return solve(*map(int,key),extra=geometry)

if __name__=="__main__":
    with ProcessPoolExecutor(max_workers=3,max_tasks_per_child=1) as pool:
        cases=list(keys())+list(split_keys())
        results=dict(zip(cases,pool.map(run,cases),strict=True))
    path=root/'certificates'/'fan-variable-extra.json'
    path.write_text(json.dumps(results,sort_keys=True,separators=(',',':'))+'\n')
