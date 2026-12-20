"""Checker for fan-variable cells and open obstructions. No producer imports."""
from collections import defaultdict
from itertools import product, combinations, combinations_with_replacement
from pathlib import Path
import json
from concurrent.futures import ProcessPoolExecutor
import z3

certs=Path(__file__).resolve().parents[1]/'certificates'

def records(key):
    if key[1]=="p":
        result=[]
        for code in map(int,"0"+key[2:]):
            result.append(tuple((code+(i if code<5 else -i))%5 for i in range(5)))
        return result+[tuple(range(5,10))]
    result=[]
    for base,digit in zip((0,5),key[1:]):
        x=int(digit)
        result.append(tuple(range(base,base+5)))
        if x:
            result.append(tuple(base+((x+t) if x<=2 else (x-3-t))%5 for t in range(5)))
    return result

def check_coverage(keys):
    """Enumerate all role sets directly, allowing arbitrary native numberings."""
    def dual(record):
        return tuple(record[i] for i in [2,1,0,4,3])

    def canon(species):
        return min(tuple(sorted(tuple((f+d*k)%5 for k in role) for role in species))
                   for f in range(5) for d in (-1,1))

    def pair(p,q):
        return tuple(sorted((canon(p),canon(q))))

    def orbit(p,q,n):
        if n==3:return pair(p,q)
        return min(pair(p,q),pair(list(map(dual,p)),list(map(dual,q))))

    poses=[tuple((f+d*k)%5 for k in range(5)) for d in (1,-1) for f in range(5)]
    for n in (3,4):
        expected={orbit(p,q,n) for i,j in [(2,1),(3,1),(2,2)]
                  for p in combinations(poses,i) for q in combinations(poses,j)}
        actual=set()
        for key in keys:
            if key[0]!=str(n):continue
            roles=records(key)
            actual.add(orbit([v for v in roles if v[0]<5],[v for v in roles if v[0]>=5],n))
        assert expected==actual
        print(n,len(actual),"orbits",flush=True)


def checked_cell(cell):
    faces,partner=cell
    corners=[]
    sides=[]
    for f in faces:
        assert f in {1,-1,2,-2}
        base=(abs(f)-1)*5
        corners.extend(base+i for i in ([0,1,2,3,4] if f>0 else [0,4,3,2,1]))
        sides.extend(base+i for i in (range(5) if f>0 else reversed(range(5))))
    size=len(sides)
    assert size==len(partner)>0
    edge_equalities=set()
    for i,j in enumerate(partner):
        assert 0<=j<size and i!=j and partner[j]==i
        edge_equalities.add(tuple(sorted((sides[i],sides[j]))))
    # Enter the outgoing dart at a corner from its predecessor edge.
    unvisited=set(range(size))
    stars=set()
    while unvisited:
        i=start=next(iter(unvisited))
        u=[]
        while i in unvisited:
            unvisited.remove(i)
            u.append(corners[i])
            i=partner[i-1 if i%5 else i+4]
        assert i==start
        stars.add(tuple(sorted(u)))
    return edge_equalities,stars

def joint_data(roles,indices):
    def side(r,t):
        i,j=roles[r][t],roles[r][(t+1)%5]
        return i if (j-i)%5==1 else j
    i,j,k,l=indices
    stars={tuple(sorted((roles[i][4],roles[j][1],roles[k][3]))),
           tuple(sorted((roles[k][4],roles[l][1],roles[i][3])))}
    pairs={tuple(sorted((side(i,4),side(j,0)))),
           tuple(sorted((side(k,4),side(l,0))))}
    left=[side(i,2),side(i,3),side(j,1)]
    right=[side(l,1),side(k,3),side(k,2)]
    pairs.update(tuple(sorted(p)) for p in zip(left,right))
    return stars,pairs

def board(n,L):
    # Triangles use U=(x,y,0), D=(x,y,1). Square boards have only orientation 0.
    grid=list(product(range(L),range(L),range(2 if n==3 else 1)))
    labels={(f,d):i for i,(f,d) in enumerate(product(grid,range(n)))}
    hubs=[tuple(labels[f,d] for d in range(n)) for f in grid]
    pairs=[]
    step={}
    for x,y,z in grid:
        f=(x,y,z)
        if z:continue
        for d,(p,q) in enumerate(((0,0),(1,0),(0,1)) if n==3 else ((1,0),(0,1))):
            g=(x+p,y+q,int(n==3))
            if g not in grid:continue
            u=d if n==3 else d+2
            i,j=labels[f,d],labels[f,(d+1)%n]
            k,l=labels[g,u],labels[g,(u+1)%n]
            pairs.append((i,j,k,l))
            step[i]=l
            step[k]=j
    corners=[]
    for i in step:
        ring=[i]
        while ring[-1] in step and step[ring[-1]]!=i:
            ring.append(step[ring[-1]])
        if ring[-1] in step and i==min(ring):
            assert len(ring)==(6 if n==3 else 4)
            corners.append(tuple(ring))
    assert len(corners)==(L-1)**2
    return hubs,pairs,corners,labels[(L//2,L//2,0),0],len(labels)

def impossible(relations,root,domain,count):
    # Boolean masks on individual sectors. The producer uses whole face words.
    def dfs(state):
        changed=True
        while changed:
            changed=False
            for ids,rows in relations:
                choices=[state[i] for i in ids]
                unions=[0]*len(ids)
                for row in rows:
                    if all(a&b for a,b in zip(row,choices)):
                        for p,mask in enumerate(row):unions[p]|=mask
                if not unions[0]:return False
                if choices!=unions:
                    changed=True
                    for i,u in zip(ids,unions):state[i]=u
        left=[i for i,a in enumerate(state) if a.bit_count()>1]
        if not left:return True
        i=min(left,key=lambda j:state[j].bit_count())
        for r in domain:
            if state[i]&(1<<r):
                child=state.copy()
                child[i]=1<<r
                if dfs(child):return True
        return False

    for r in domain:
        state=[(1<<len(domain))-1]*count
        state[root]=1<<r
        if not dfs(state):return True
    return False

def check_open(key,record,joints,word_lists):
    n=int(key[0])
    L,word,allowed=record
    permitted={tuple(t) for t in allowed}
    hubs,sides,corners,root,count=board(n,L)
    matches=[p for p,(triples,pairs) in joints.items()
             if triples<=permitted and all(word[i]==word[j] for i,j in pairs)]
    tokens={p[:2] for p in matches}
    def valid(t):
        return all((t[i-1],t[i]) in tokens for i in range(len(t)))
    discs=[t for t,angles in word_lists[0] if angles in permitted and valid(t)]
    vertices=[t for t,angles in word_lists[1] if angles in permitted]
    relations=[]
    for entries,opts in [(hubs,discs),(sides,matches),(corners,vertices)]:
        rows=[tuple(1<<x for x in t) for t in opts]
        relations.extend((ids,rows) for ids in entries)
    assert impossible(relations,root,range(len(records(key))),count), (key,record)
    return word,permitted

def verify(key,data):
    n=int(key[0])
    roles=records(key)
    R=range(len(roles))
    joints={p:joint_data(roles,p) for p in product(R,repeat=4)}
    words=[[(t,tuple(sorted(roles[i][a] for i in t))) for t in product(R,repeat=count)]
           for a,count in ((0,n),(2,6 if n==3 else 4))]
    cells,bad=data
    extra=key[-1]!='0' and key[-2:]!='55'
    s=z3.Solver()
    a=[z3.Real(f'A{i}') for i in range(10)]
    e=[z3.Real(f'E{i}') for i in range(10)]
    for b in (0,5):
        s.add(z3.Sum(a[b:b+5])==3)
        for k in range(5):
            i,j,h,m,l=[b+(k+d)%5 for d in range(5)]
            s.add(a[i]>0,a[i]<1,a[i]+a[j]!=1)
            s.add(z3.Or(e[i]!=e[h],a[i]+a[h]!=1),z3.Or(e[i]!=e[h],a[j]+a[m]!=1))
            s.add(z3.Or(e[i]!=e[l],e[j]!=e[h],a[i]+a[h]!=1,
                        z3.And(a[i]*2!=1,a[i]*3!=2,a[h]*3!=2)))
            s.add(z3.Or(e[i]!=e[l],e[j]!=e[m],(a[j]==a[l])==(a[h]==a[m])))
    if extra:
        for t in range(5):
            for d in (-1,1):
                faces=[5+(t+d*j)%5 for j in range(5)]
                sides=faces if d==1 else faces[1:]+faces[:1]
                s.add(z3.Or(*[e[i]!=e[k] for i,k in enumerate(sides)],
                            z3.AtMost(*[a[i]==a[k] for i,k in enumerate(faces)],1)))

    if key=="3p29":
        for b in (0,5):
            for f in range(5):
                i,j,h,m,l=[b+(f+d)%5 for d in range(5)]
                s.add(z3.Or(*[e[b]!=e[t] for t in range(b+1,b+5)],
                            z3.And(3*a[i]>1,a[h]+a[m]>1),
                            z3.And(3*a[i]<1,a[h]+a[m]<1)))
    used_stars=defaultdict(list)
    used_edges=defaultdict(list)
    transitions=defaultdict(list)
    listed=defaultdict(list)
    for p,(triples,pairs) in joints.items():
        i,j,k,l=p
        if p>(k,l,i,j):continue
        v=z3.Bool(f'joint{p}')
        for t in triples:used_stars[t].append(v)
        for t in pairs:used_edges[t].append(v)
        for d,u,w in ((0,i,j),(0,k,l),(1,i,l),(1,k,j)):
            transitions[d,u,w].append(v)
    for d,options in enumerate(words):
        # Merge words giving the same set of transitions and the same angles.
        seen=set()
        for w,t in options:
            pairs=frozenset((w[i-1],w[i]) for i in range(len(w)))
            if (t,pairs) in seen:continue
            seen.add((t,pairs))
            v=z3.Bool(f'ring{d}_{len(seen)}')
            used_stars[t].append(v)
            for i,j in pairs:listed[d,i,j].append(v)
    assert set(transitions)==set(listed)
    for t,vs in listed.items():s.add(z3.Or(vs)==z3.Or(transitions[t]))
    for i in R:s.add(z3.Or([v for j in R for v in transitions[0,i,j]]))

    active={t:z3.Or(vs) for t,vs in used_stars.items()}
    joined={t:z3.Or(vs) for t,vs in used_edges.items()}
    for t,v in active.items():s.add(z3.Implies(v,z3.Sum([a[i] for i in t])==2))
    for (i,j),v in joined.items():s.add(z3.Implies(v,e[i]==e[j]))
    for cell in cells:
        matches,cycles=checked_cell(cell)
        s.add(z3.Or(*[e[i]!=e[j] for i,j in sorted(matches)],
                    *[z3.Sum([a[i] for i in t])!=2 for t in sorted(cycles)]))
    for record in bad:
        labels,permitted=check_open(key,record,joints,words)
        s.add(z3.Or(*[v for t,v in active.items() if t not in permitted],
                    *[v for (i,j),v in joined.items() if labels[i]!=labels[j]]))
    assert s.check()==z3.unsat,key
    print(key,len(cells),len(bad),flush=True)

def check_case(item):
    verify(*item)

if __name__=="__main__":
    data=json.loads((certs/'fan-variable.json').read_text())
    additional=json.loads((certs/'fan-variable-extra.json').read_text())
    assert set(data)=={n+t for n in "34" for t in ("10","20","30","40","50","60","70","55")}
    split={n+"p"+t for n,parameters in [("3","12 13 15 16 17 18 19 25 26 27 28 29"),
                                             ("4","12 13 15 16 17 25 27 28")] for t in parameters.split()}
    assert set(additional)==split | {"3"+i+j for i,j in combinations_with_replacement("1234567",2) if i+j!="55"} | {
        "4"+t for t in "11 12 13 14 15 22 23 24 25 33 34 35 36 37 44 45 46".split()}
    check_coverage(data|additional)
    with ProcessPoolExecutor(max_workers=3,max_tasks_per_child=1) as pool:
        list(pool.map(check_case,sorted((data|additional).items())))
