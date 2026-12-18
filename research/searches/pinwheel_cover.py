"""Protect an interior by graph distance and test disjoint coverage there."""
from collections import Counter
import json
from itertools import combinations
from pathlib import Path
import sys

def cover(sets,need):
    by_atom={i:[] for i in need}
    for j,s in enumerate(sets):
        for i in s&need:
            by_atom[i].append(j)
    nodes=0
    def search(remaining,used):
        nonlocal nodes
        nodes+=1
        if not remaining:
            return []
        best=None
        for i in sorted(remaining):
            choices=[j for j in by_atom[i] if sets[j].isdisjoint(used)]
            if not choices:
                return None
            if best is None or len(choices)<len(best):
                best=choices
        for j in best:
            child=search(remaining-sets[j],used|sets[j])
            if child is not None:
                return [j]+child
    solution=search(need,set())
    return nodes,solution

def screen(data):
    shapes=data['shapes']
    need={i for i,n in enumerate(data['layers']) if n>=data['limit']-1}
    assert need
    candidates=[j for j,r in enumerate(shapes) if not r['omission']]
    sets={j:[set(s) for s in shapes[j]['occurrences'] if need.intersection(s)] for j in candidates}
    masks={j:set().union(*sets[j]) for j in candidates}
    failures=need-set().union(*masks.values())
    print(data['cut'],len(candidates),len(need),len(failures),flush=True)
    if failures:
        return {'need':len(need),'uncovered':max((data['layers'][i],i) for i in failures)}
    results=[]
    target=sum(1<<j for j in need)
    bitmasks={i:sum(1<<j for j in masks[i] & need) for i in candidates}
    for a,b in combinations(candidates,2):
        missing=target & ~(bitmasks[a]|bitmasks[b])
        if missing:
            results.append([a,b,'missing',missing.bit_count()])
            continue
        nodes,sol=cover(sets[a]+sets[b],need)
        results.append([a,b,'survives' if sol is not None else 'clash',nodes])
        if sol is not None:
            print('survives',a,b,nodes,flush=True)
    print(Counter(r[2] for r in results),'max_nodes',max((r[3] for r in results if r[2]=='clash'),default=0),flush=True)
    return {'need':len(need),'pairs':results}

if __name__=='__main__':
    for p in sys.argv[1:]:
        data=json.loads(Path(p).read_text())
        result=screen(data)
