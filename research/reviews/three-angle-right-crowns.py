"""Audit the endpoint tables, independent of formula construction or solving."""
from ast import literal_eval
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import runpy
import sys

root = Path(__file__).resolve().parents[1]
gate = runpy.run_path(str(root/'searches/three-angle-right-crown-gate.py'))['add_crowns']


def tables(profile, aliases):
    class Captured(Exception):
        pass

    def hook(frame, event, arg):
        if frame.f_code is gate.__code__ and event == 'call':
            # Capture before compatibility queries populate missing keys.
            nonlocal outer
            outer = frame
        if event == 'call' and frame.f_code.co_name == 'equations' and frame.f_back == outer:
            raise Captured()

    outer = None
    sys.setprofile(hook)
    try:
        gate(None, None, profile, aliases)
    except Captured:
        return outer.f_locals['options'], outer.f_locals['rays']
    finally:
        sys.setprofile(None)
    raise AssertionError


def audit(profile, aliases, sizes):
    labels = ''.join(('RARBB', 'RABRB')[int(s)]
                     for s in profile)
    edge = [(i, i//5*5+(i+1)%5) for i in range(10)]
    atoms = [(i,u,v) for i,(a,b) in enumerate(edge) for u,v in [(a,b),(b,a)]]

    def equal(i,j):
        return i==j or tuple(sorted([i,j])) in aliases

    def companion(e,v):
        (q,) = (i for i in range(10) if v in edge[i] and i!=e)
        (far,) = (w for w in edge[q] if w!=v)
        return q,far

    banks = [(a,) for a in atoms]
    for a,b in product(atoms, repeat=2):
        if labels[a[2]]==labels[b[1]]=='R':
            i,x = companion(a[0],a[2])
            j,y = companion(b[0],b[1])
            if equal(i,j) and not labels[x]==labels[y]=='A':
                banks.append((a,b))

    opts = defaultdict(lambda: defaultdict(set))
    rays = defaultdict(set)
    for l,r in product(banks, repeat=2):
        def end(u,v):
            if 'R' in [labels[u], labels[v]]:
                return labels[u]==labels[v] and len(l)==len(r)==1 and equal(l[0][0],r[0][0])
            return not labels[u]==labels[v]=='A'

        if not (end(l[0][1],r[0][1]) and end(l[-1][2],r[-1][2])):
            continue
        if len(l)==len(r)==2 and equal(l[0][0],r[0][0]):
            continue
        row = tuple(tuple(a[0] for a in b) for b in (l,r))
        if labels[l[0][1]]!='R':
            rays[l[0][:2],r[0][:2]].add(row)
        for k,(i,u,v) in enumerate(l):
            if u!=i:
                continue
            desc=[]
            for j,pos in [(k-1,2),(k+1,1)]:
                if 0<=j<len(l):
                    w=l[j][pos]
                    desc.append(('join',w,companion(l[j][0],w)[0]))
                else:
                    a = r[0] if j<0 else r[-1]
                    w=a[3-pos]
                    desc.append(('across' if labels[w]=='R' else 'full',w,a[0]))
            opts[i][tuple(desc)].add(row)
    actual, found = tables(profile,aliases)
    assert opts==actual and rays==found
    assert sizes==[len(opts[i]) for i in range(10)]
    return sum(len(rows) for rows in rays.values()),sum(sizes)


cert = root/'certificates'
expected = {('01', ((1,7),(4,9)))}
for line in (cert/'three-angle-right-reduced-sweep.txt').read_text().splitlines():
    p,tail=line.split(' ',1)
    aliases,status,_=tail.rsplit(' ',2)
    if status=='sat':
        expected.add((p,literal_eval(aliases)))
summary=Counter()
for p in ('00','01','11'):
    lines=(cert/f'three-angle-right-crown-gate-{p}.txt').read_text().splitlines()
    for line,status in zip(lines[::2],lines[1::2],strict=True):
        assert line.startswith(p+' ')
        a,s=line[3:].split(' [')
        aliases = literal_eval(a)
        expected.remove((p,aliases))
        rays,options=audit(p,aliases,literal_eval('['+s))
        summary.update({'rays':rays,'options':options,status.split()[0]:1})
assert not expected
print(summary)
