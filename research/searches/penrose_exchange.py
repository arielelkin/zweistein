"""Penrose dual dissections allowing removal of same-type seams at triples."""
from collections import Counter, defaultdict
from penrose_vertex_expand import board, rh, cp_model

kind=[int(t) for t,_ in rh]

def merged(mode):
    # CCW stars. Splice across the unique monochrome link edge of a triple.
    links=[[i for i,j in s] for s in board()]
    known={(x,s[j-1]) for s in links for j,x in enumerate(s)}
    cores={}
    for s in links:
        if len(s)==3:
            j,=[j for j,x in enumerate(s) if kind[x]==kind[s[j-1]]]
            a,b,c=s[j-1],s[j],s[j-2]
            if str(kind[a]) in mode:
                assert (a,b) not in cores
                cores[a,b]=c
    deg=[4]*len(kind)
    polygons=[]
    for s in links:
        if len(s)==3 and any((s[j-1],x) in cores for j,x in enumerate(s)):
            continue
        if any((s[j-1],x) not in known and kind[s[j-1]]==kind[x]
               and str(kind[x]) in mode for j,x in enumerate(s)):
            continue
        row=[]
        for j,x in enumerate(s):
            y=s[j-1]
            if (x,y) in cores:
                row.append(cores[x,y])
                deg[x]-=1
                deg[y]-=1
            row.append(x)
        assert len(row)==len(set(row))
        polygons.append(tuple(row))
    # If the other endpoint is incomplete, the triple lies in a boundary hole.
    inside=Counter(i for p in polygons for i in p)
    assert all(inside[i]<=d for i,d in enumerate(deg))
    return polygons,deg,{i for i,d in enumerate(deg) if d==inside[i]}

def diagonals(n):
    return [(i,j) for i in range(n) for j in range(i+2,n) if (i,j)!=(0,n-1)]

def model(mode,targets):
    polys,deg,full=merged(mode)
    m=cp_model.CpModel()
    inc=defaultdict(list)
    choices=[]
    for p in polys:
        opts={e:m.new_bool_var('') for e in diagonals(len(p))}
        for (i,j),var in opts.items():
            inc[p[i]].append(var)
            inc[p[j]].append(var)
            for (a,b),u in opts.items():
                if i<a<j<b:m.add(var+u<=1)
        m.add(sum(opts.values())<=len(p)-3)
        choices.append(opts)
    for i,t in enumerate(kind):
        gain=targets[t]-deg[i]
        if i in full: m.add(sum(inc[i])==gain)
    return m,polys,deg,full,choices

def run():
    for mode in ('0','1','01'):
        polys,deg,full=merged(mode)
        print(mode,len(full),Counter(map(len,polys)),Counter((kind[i],deg[i]) for i in full))
        for targets in ((5,5),(5,6),(6,5),(7,5),(6,6)):
            m,*_=model(mode,targets)
            s=cp_model.CpSolver()
            s.parameters.num_search_workers=1
            s.parameters.max_deterministic_time=10
            print(mode,targets,s.status_name(s.solve(m)))
if __name__=='__main__':run()
