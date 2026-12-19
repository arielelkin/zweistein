"""Exact replay of golden-filler-partial.md. Requires Sage and assertions."""
import itertools as it
from sage.all import QuadraticField, matrix, vector
def patterns(j):
    corners=['DD VE EV VV WN NW','UU BV VB CC','AV VA']
    for tags in it.product(*(corners[0 if i==0 else 2 if i==j else 1].split() for i in range(7))):
        edges=[]
        for i in range(7):
            a,b=tags[i][1],tags[(i+1)%7][0]
            options=[]
            if a+b in ('UW','WU'): options.append('<')
            if a+b in ('UV','VU','NU','UN','UU'): options.append('=')
            if a in 'ABCDEU' and b in 'ABCDEU':
                options.append(''.join(sorted((a+b).replace('U','H'))))
            if not options:break
            edges.append(options)
        else:
            for e in it.product(*edges):
                if e.count('=')<=5:
                    yield tags,e

def mate(x):
    return {'A':'B','B':'A','C':'CD','D':'C','E':'H','H':'E'}[x]
def filt(p):
    while True:
        t={s for _,e in p for s in e if len(s)==2}
        ok={s for s in t if any(''.join(sorted(pair)) in t for pair in it.product(*map(mate,s)))}
        q=[(a,e) for a,e in p if all(s in ok or len(s)==1 for s in e)]
        if len(p)==len(q):return p
        p=q
def cls(e):
    return ''.join('>' if 'H' in s else s if len(s)==1 else '?' for s in e)
def groups(j):
    p=list(patterns(j))
    for u in (4,5):
        for unit in it.combinations(range(7),u):
            sub=[(a,e) for a,e in p if all((e[i] in ('=',) or i not in unit) and (i in unit or e[i]!='=') for i in range(7) if cls(e)[i]!='?')]
            sub=filt(sub)
            if sub:yield unit,sub
def score(a,e):
    return e.count('=')-3-{'VV':3,'DD':0,'WN':2,'NW':2,'VE':2,'EV':2}[a[0]]

K=QuadraticField(5,'r')
assert K.gen()>2
g=(1+K.gen())/2
dirs=[(1,0),(0,1)]
for _ in range(6):
    (x,y),(a,b)=dirs[-2:]
    dirs.append((g*a-x,g*b-y))
def metrics(j,unit):
    M=matrix(K,dirs[:j]+dirs[j+1:]).transpose().stack(matrix.identity(K,7).matrix_from_rows(list(unit)))
    b=vector(K,[0,0]+[1]*len(unit))
    try:l=M.solve_right(b)
    except ValueError:return
    ker=M.right_kernel().basis()
    if not ker:
        yield l
        return
    assert len(ker)==1
    d=ker[0]
    points=sorted(set((a-b+k)/(y-x) for a,x in zip(l,d) for b,y in list(zip(l,d))+[(0,0)] if x!=y for k in range(-2,3)))
    for t in points+[(a+b)/2 for a,b in zip(points,points[1:])]+[points[0]-1,points[-1]+1]:
        yield l+t*d
def final(sub,l):
    p=[(a,e) for a,e in sub if all((x<1 if s=='<' else x>s.count('H')) for x,s in zip(l,e))]
    while p:
        t={(s,x-s.count('H')) for _,e in p for s,x in zip(e,l) if len(s)==2}
        ok={(s,x) for s,x in t if any((''.join(sorted(pair)),x) in t for pair in it.product(*map(mate,s)))}
        q=[(a,e) for a,e in p if all((s,x-s.count('H')) in ok or len(s)==1 for s,x in zip(e,l))]
        for f in [score,lambda a,e:sum(s.count('C')-2*s.count('D') for s in e),lambda a,e:sum(s.count('B') for s in e)-1,lambda a,e:sum(s.count('H')-s.count('E') for s in e)]:
            if all(f(*r)>=0 for r in q) or all(f(*r)<=0 for r in q):
                q=[r for r in q if not f(*r)]
        if len(p)==len(q):return p
        p=q
    return []
def replay():
    for j in (1,2,3):
        groups_checked = samples = exceptions = 0
        for unit,sub in groups(j):
            if not any(a[0]!='DD' for a,e in sub):
                continue
            groups_checked += 1
            for l in metrics(j,unit):
                if min(l)<=0 or l.list().count(1)!=len(unit):
                    continue
                samples += 1
                p=final(sub,l)
                if any(a[0]!='DD' for a,e in p):
                    exceptions += 1
                    r = K.gen()
                    assert j in (2,3)
                    assert l.list() == [r if j==2 else 2,1,(3-r)/2,1,1,1,1]
                    corners = ('VE','UU','VA','BV','UU','UU','UU') if j==2 else (
                               'VE','UU','VB','AV','UU','UU','UU')
                    assert p == [(corners,('EH','=','AB','=','=','=','='))]
        assert exceptions == int(j!=1)
        print(f"j={j} patterns={len(list(patterns(j)))} groups={groups_checked} samples={samples} exceptions={exceptions}")

if __name__ == "__main__":
    replay()
