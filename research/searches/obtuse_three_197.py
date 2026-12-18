"""Exact periodic members at tail indices 197 and 267."""
from base64 import b64decode
from itertools import product
from pathlib import Path
import json
import sys
from sage.all import AA, QQ, CyclotomicField

ROOT=Path(__file__).resolve().parents[2]
K=CyclotomicField(180)
w=K.gen()
ii=w**45


def real(z): return (z+z.conjugate())/2
def imag(z): return (z-z.conjugate())/(2*ii)
def area(a,b): return imag(a.conjugate()*b)
def xy(z): return [float(AA(real(z))),float(AA(imag(z)))]


def develop(index):
    root3=2*real(w**15)
    if index==197:
        n=4
        CODE='++++.BQ0SEBUAFAsXDhEHEwEJFgMKAgwGBA8I'
        WORDS=('00011','0000121')
        EXCESS=([6,30,30,6,18],[54,30,30,30,54,36,36])
        lengths=[K.one(),1/real(w**18),root3-2*imag(w**18)/real(w**18)]
        title='Three lengths · Four tiles'
        details='The side words are 00011 and 0000121. The pentagon has angles 96°, 120°, 120°, 96° and 108°. The two 126° corners of the heptagon vary together in a periodic family.'
    else:
        assert index==267
        n=12
        CODE='++++++++++++.HiotCQ0sODsOAzpGHwQIIjMxGBwwQT8dEj4lIxMXAAxFNA8bKxo9NkMuASQFAilCFBE5ECFEJzwGMgoHNyYZFkcVLyg1IAtA'
        WORDS=('00011','0000002')
        EXCESS=([20,10,10,20,30],[40,50,30,30,30,50,40])
        lengths=[K.one(),(1+2*real(w**40))/root3,root3-2*imag(w**20)]
        title='Three lengths · Twelve tiles'
        details='The side words are 00011 and 0000002. Pentagons meet in threes, and heptagons pair across their short edges. Each species count in a lattice cell must be a multiple of six.'
    assert len(set(lengths))==3 and all(AA(z)>0 for z in lengths)
    raw=[]
    for word,e in zip(WORDS,EXCESS,strict=True):
        u=K.one()
        z=K.zero()
        ring=[]
        for i,k in enumerate(word):
            assert 0<e[i]<90 and (90-e[i])%2==0
            if i: u*=w**((90-e[i])//2)
            ring.append(z)
            z+=u*lengths[int(k)]
        assert not z and u*w**((90-e[0])//2)==1
        assert len(set(ring))==len(word)
        for a,b in zip(ring,ring[1:]+ring[:1],strict=True):
            assert all(AA(area(b-a,p-a))>0 for p in ring if p not in (a,b))
        raw.append(ring)
    labels=[(t,j) for t in range(n) for j in range(len(raw[t//(n//2)]))]
    mate={a:labels[b] for a,b in zip(labels,b64decode(CODE[n+1:]),strict=True)}
    def nxt(s):
        t,j=s
        return t,(j+1)%len(raw[t//(n//2)])
    for a,b in mate.items():
        assert a!=b and mate[b]==a
        j=nxt(b)
        k=nxt(mate[j])
        assert nxt(mate[k])==a and len({a,j,k})==3
        assert sum(EXCESS[t//(n//2)][l] for t,l in (a,j,k))==90
    faces={0:raw[0]}
    for _ in range(n):
        for a,b in mate.items():
            t,j=a
            g,k=b
            if t not in faces or g in faces: continue
            p=faces[t][j]
            q=faces[t][nxt(a)[1]]
            v=raw[g//(n//2)]
            s=v[nxt(b)[1]]
            rot=(q-p)/(v[k]-s)
            assert rot*rot.conjugate()==1
            faces[g]=[p+rot*(x-s) for x in v]
    rings=[faces[i] for i in range(n)]
    offsets=[]
    for a,b in mate.items():
        t,j=a
        g,k=b
        v=faces[t][j]-faces[g][nxt(b)[1]]
        assert v==faces[t][nxt(a)[1]]-faces[g][k]
        offsets.append(v)
    total=sum(area(p[j-1],z) for p in rings for j,z in enumerate(p))/2
    assert AA(total)>0
    a,b=next((x,y) for x,y in product(offsets,repeat=2) if area(x,y)==total)
    for z in offsets:
        assert all(QQ(v).denominator()==1 for v in (area(z,b)/total,area(a,z)/total))
    return dict(id=f'obtuse-three-{index}',name=title,
                group='Obtuse pentagon and heptagon',doc='research/lemmas/obtuse-three-completion.md',
                details=details,basis=[xy(a),xy(b)],kinds=[0]*(n//2)+[1]*(n//2),faces=[list(map(xy,p)) for p in rings])


def catalog(d):
    # This catalog comparison uses decimal display geometry only.
    from math import dist
    def signature(ring):
        d=sorted(dist(x,y) for i,x in enumerate(ring) for y in ring[:i])
        return [v/d[-1] for v in d]
    a=signature(d['faces'][0])
    records=[]
    for f in [*sorted((ROOT/'atlas/catalog').glob('*.json')),ROOT/'research/certificates/oblique-frontier-atlas.json']:
        records.extend(json.loads(f.read_text()))
    match=[]
    for r in records:
        if r['id']==d['id'] or set(map(len,r['faces']))!={5,7}: continue
        b=signature(next(p for p in r['faces'] if len(p)==5))
        if max(abs(x-y) for x,y in zip(a,b,strict=True))<1e-5:
            match.append(r['id'])
    print('compared',len(records),'display records, matching pentagon signatures',match)


if __name__=='__main__':
    for i in [197,267]:
        target=ROOT/f'research/certificates/obtuse-three-{i}.json'
        data=[develop(i)]
        if '--write' in sys.argv: target.write_text(json.dumps(data,indent=2)+'\n')
        assert data==json.loads(target.read_text())
        if '--catalog' in sys.argv: catalog(data[0])
        print(i,'checked lattice, strict convexity and exact closure')
