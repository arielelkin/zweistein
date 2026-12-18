"""Independent arithmetic checks for the row junction and binary (5,7) notes."""
from base64 import b64decode
from collections import Counter
import json
from pathlib import Path
from sage.all import AA, GF, QQ, PolynomialRing, matrix, vector


def junctions(k):
    # Tabulate each row by walking its two remainders, including at negative i.
    cells = {}
    u, v = 12, 11
    for j in range(70):
        p, q = (2,1) if k*u < 3*v else (k,3)
        w, d = u*p, v*q
        r, s = -40*u % v, -40*w % d
        for i in range(-40,40):
            before = (s-p*r)//v
            a, r = divmod(r+u, v)
            b, s = divmod(s+w, d)
            after = (s-p*r)//v
            assert p*a+before == q*b+after
            cells[i,j] = (q,a,b,before,after)
        u,v = w,d
    # Bit t of a table selects assignment t in base three. Store an entire
    # table for the q=3 labels. Iterate over assignments of q=1 labels.
    keys = sorted(set(cells.values()),reverse=True)
    words = {tuple(keys.index(cells[x,y]) for y in (j,j+1) for x in (i,i+1))
             for i in range(-40,39) for j in range(69)}
    n = sum(q==3 for q,*_ in keys)
    N = 3**n
    allbits = (1<<N)-1
    signs = []
    for i in range(n):
        size = 3**i
        base = (1<<size)-1
        for j in range(i+1,n):
            base |= base << 3**j | base << (2*3**j)
        signs.append([base << (m*size) for m in range(3)])
    # Always order sites SW, SE, NW, NE. Signs 0,1,2 denote unsplit,+,-.
    def keep(indices, bits):
        for i,j,r,s in indices:
            a,b,c,d = [signs[t] for t in (i,j,r,s)]
            bits &= a[1] | b[2] | c[2] | d[1]
            for m in range(3):
                bits &= ~(a[m] & b[m] & c[m] & d[m])
            if not bits:
                break
        return bits

    fixed = keep([w for w in words if max(w)<n], allbits)
    tests = sorted([w for w in words if max(w)>=n],key=min,reverse=True)
    count = 0
    for t in range(3**(len(keys)-n)):
        del signs[n:]
        for i in range(len(keys)-n):
            signs.append([-int(m==t//3**i%3) for m in range(3)])
        bits = keep(tests,fixed)
        while bits:
            a = (bits & -bits).bit_length()-1
            bits ^= 1<<a
            z = a+N*t
            runs = set()
            for word in words:
                sw,se,nw,ne = (z//3**i%3 for i in word)
                if sw==se and nw==ne:
                    runs.add((sw,nw))
            assert any(x!=y and (y,x) in runs for x,y in runs)
            count += 1
    print(k,len(keys),len(words),count)
    assert (len(keys),len(words),count) == {1:(22,142,952),2:(17,160,10)}[k]


def links(mates,succ,corner):
    assert set(mates)==set(succ)==set(corner)
    pending=set(mates)
    triples=Counter()
    while pending:
        start=t=min(pending)
        path=[]
        for _ in range(3):
            assert mates[mates[t]]==t!=mates[t]
            pending.remove(t)
            path.append(corner[t])
            t=succ[mates[t]]
        assert t==start
        triples[tuple(sorted(path))]+=1
    return triples


def six():
    # Build directed edges from the headings rather than turning by angles.
    root=AA(3).sqrt()
    cb=(1-root)/2
    sb=(1-cb*cb).sqrt()
    ca=-(root*cb+sb)/2
    sa=(root*sb-cb)/2
    r=(2*sa-1)/root
    assert 0<r<1
    p=[(root/2,-1/AA(2)),(root/2,1/AA(2)),(cb,sb),(-1,0),(cb,-sb)]
    q=[(sa,ca),(sa,-ca),(0,r),(-root*r/2,r/2),(-1,0),(-root*r/2,-r/2),(0,-r)]
    for edges,angles in ((p,[ca,-AA(1)/2,ca,cb,cb]),(q,[ca,2*ca**2-1,ca,-AA(1)/2,-root/2,-root/2,-AA(1)/2])):
        v=[vector(AA,e) for e in edges]
        assert sum(v)==0
        for i,w in enumerate(v):
            u=v[i-1]
            assert u[0]*w[1]>u[1]*w[0]
            assert -u.dot_product(w)==angles[i]*u.norm()*w.norm()
    # Corner IDs 0 through 4 are P and 5 through 11 are Q.
    succ={(i,j):(i,(j+1)%5 if j<5 else 5+(j-4)%7) for i in range(3) for j in range(12)}
    mates={}
    for i in range(3):
        j=(i+1)%3
        for a,b in [((i,0),(j,1)),((i,2),(i,5)),((j,3),(i,9)),
                    ((i,4),(j,6)),((i,7),(j,8)),((i,10),(j,11))]:
            mates[a],mates[b]=b,a
    assert links(mates,succ,{k:k[1] for k in succ})=={
        (1,1,1):1,(8,8,8):1,(11,11,11):1,(0,2,6):3,(3,5,10):3,(4,7,9):3}
    print('Six-face directions and links verified')


def binary():
    path=Path(__file__).resolve().parents[1]/'certificates'/'obtuse-binary-axis.jsonl'
    rows=list(map(json.loads,path.read_text().splitlines()))
    assert sorted(row['index'] for row in rows)==list(range(7,70))
    assert sum(len(row['pending']) for row in rows)==56
    assert sorted(row['index'] for row in rows if row['status']=='crowns')==[46,55,56,69]
    big=[]
    for row in rows:
        for code in row['quotients']:
            hands,raw=code.split('.')
            mate=dict(enumerate(b64decode(raw)))
            corner,succ={},{}
            for i,h in enumerate(hands):
                p=len(corner)
                offset=0 if 2*i<len(hands) else 5
                n=5 if not offset else 7
                for j in range(n):
                    corner[p+j]=offset+(j if h=='+' else -j)%n
                    succ[p+j]=p+(j+1)%n
            stars=links(mate,succ,corner)
            assert sum(stars.values())==2*len(hands)
            if len(hands)==24:
                big.append(row['index'])
                equations=list(stars)+[tuple(range(5)),tuple(range(5,12))]
                m=matrix(QQ,[[e.count(i) for i in range(12)] for e in equations])
                assert m.rank()==11
                rhs=vector(QQ,[360]*len(stars)+[540,900])
                # Sample the affine solution at t=0 and t=6.
                vals=[]
                for t in (0,6):
                    a=m.stack(matrix(QQ,[[0]*11+[1]]))
                    assert a.rank()==12
                    vals.append(a.solve_right(vector(QQ,list(rhs)+[t]))[5:])
                assert list(vals[0])==[360,60,180,0,120,180,0]
                assert list(vals[1]-vals[0])==[-8,3,-3,4,0,-2,6]
    assert big==[68]
    # Reduce the two Q closure equations at zeta -> 3 mod 7.
    z=PolynomialRing(GF(7),'z').gen()
    assert (3**2-3+1)%7==0
    f=GF(7)(3)
    a,b=[sum(f**(sign*p)*z**(8+sign*q) for p,q in
             [(0,0),(2,-3),(2,0),(5,-4),(6,-4),(6,-2),(9,-8)]) for sign in (1,-1)]
    assert (a.degree(),b.degree())==(8,16) and a.gcd(b)==1
    print('Formal links and modular obstruction verified')


if __name__=='__main__':
    junctions(2)
    junctions(1)
    six()
    binary()
