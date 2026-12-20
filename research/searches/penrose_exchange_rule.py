"""One dissection per merged word, permitting its dihedral symmetries."""
from penrose_exchange import *
from itertools import product

def canons(p):
    seq=tuple(range(len(p)))
    maps=[q[j:]+q[:j] for q in (seq,seq[::-1]) for j in seq]
    def label(q):return tuple(kind[p[i]] for i in q)
    lab=min(map(label,maps))
    return lab,[q for q in maps if label(q)==lab]

def rule(mode,targets,rigid):
    m,polys,deg,full,choices=model(mode,targets)
    master={}
    for p,opts in zip(polys,choices):
        lab,maps=canons(p)
        if lab not in master:
            master[lab]={d:m.new_bool_var('') for d in diagonals(len(p))}
        match=[]
        for q in maps:
            b=m.new_bool_var('')
            match.append(b)
            for (i,j),v in master[lab].items():
                m.add(v==opts[tuple(sorted((q[i],q[j]))) ]).only_enforce_if(b)
        m.add(sum(match)==(len(match) if rigid else 1))
    s=cp_model.CpSolver()
    s.parameters.num_search_workers=1
    s.parameters.max_deterministic_time=10
    status=s.solve(m)
    print(mode,targets,rigid,s.status_name(status),flush=True)
    if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        print({''.join(map(str,lab)):[k for k,v in spec.items() if s.value(v)] for lab,spec in master.items()},flush=True)
if __name__=='__main__':
    for mode,t in product(('0','1','01'),((5,5),(5,6),(6,5),(7,5),(6,6))):
        for rigid in (True,False):rule(mode,t,rigid)
