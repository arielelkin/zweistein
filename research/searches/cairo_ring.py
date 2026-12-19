from pathlib import Path
import json
from collections import defaultdict

def run(data):
    variants=data['variant_inventory']
    A=[]; C=[]; N=[]; P=[]; faces=[]; labels=[]
    for i,rec in enumerate(variants):
        w=[(a['angle_at_start'],tuple(a['length_form'])) for a in rec['atoms']]
        for h in range(2):
            f=list(range(len(A),len(A)+len(w)))
            faces.append(f)
            labels.extend([i]*len(f))
            N.extend(f[1:]+f[:1]);P.extend(f[-1:]+f[:-1])
            for j in range(len(f)):
                A.append(w[j][0]);C.append(w[j+h if j+h<len(w) else 0][1])
            w.reverse()
    def key(i):
        return C[i], A[i]==120,A[N[i]]==120,A[i],A[N[i]]
    groups=defaultdict(set)
    for i in range(len(A)):groups[key(i)].add(i)
    M=[]
    for i in range(len(A)):
        x,y,z,u,v=key(i)
        M.append(set().union(*(groups[x,z,y,a,b] for a in (90,120,180) for b in (90,120,180)
                                if v+a<=270 and u+b<=270)))
    while True:
        print(data['flat_id'],len(faces),sum(map(len,M)),flush=True)
        changed=False
        for f in faces[:]:
            if any(not M[i] for i in f):
                faces.remove(f)
                for i in f:
                    for j in M[i].copy():M[j].discard(i)
                    M[i].clear()
                changed=True
        if changed:continue
        bridge={}
        def step(i,q):
            # i starts at vertex. q is opposite to previous edge
            k=(A[i],q)
            if k not in bridge:
                b={P[t] for t in M[P[q]] if A[t]+A[i]+A[q]==360}
                if A[i]==A[q]==90:
                    for t in M[P[q]]:
                        if A[t]==90:
                            b.update(P[u] for u in M[P[t]] if A[u]==90)
                bridge[k]=b
            return bridge[k]&M[i]
        removed=[]
        for f in faces:
            k=min(range(len(f)),key=lambda i:len(M[f[i]]))
            path=f[k+1:]+f[:k+1]
            support={i:set() for i in f}
            for x in M[f[k]]:
                chain=[{x}]
                for i in path:
                    chain.append(set().union(*(step(i,q) for q in chain[-1])))
                    if not chain[-1]:break
                if x not in chain[-1]:continue
                last={x}
                for j in reversed(range(len(path))):
                    i=path[j];support[i]|=last
                    last={q for q in chain[j] if step(i,q)&last}
            for i in f:removed.extend((i,q) for q in M[i]-support[i])
        if not removed:break
        for i,j in removed:M[i].discard(j);M[j].discard(i)
    for f in faces[::2]:print(labels[f[0]],[len(M[i]) for i in f])
    return faces,A,N,P,M,labels
if __name__=='__main__':
    for file in sorted(Path('research/certificates').glob('partial-contact-cairo-first-corona-*.json')):
        run(json.loads(file.read_text()))
def necklaces(obj):
    faces,A,N,P,M,labels=obj
    rings=[]
    def extend(f,r):
        if len(r)==len(f):
            rings.append((tuple(f),tuple(r)));return
        for q in sorted(M[f[len(r)]]):
            s=r+[q]
            valid=True
            for i in ([0,-1] if len(s)==len(f) else [len(r)] if r else []):
                a=A[f[i]]+A[s[i-1]]+A[N[s[i]]]
                if a==360 and N[s[i]] in M[P[s[i-1]]]:continue
                if a==270 and any(A[t]==90 and N[s[i]] in M[P[t]] for t in M[P[s[i-1]]]):continue
                valid=False
            if valid:extend(f,s)
    for f in faces:extend(f,[])
    return rings
