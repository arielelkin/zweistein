"""Independent checks for the last four completed rows and both 24-face branches."""
from base64 import b64decode
from pathlib import Path
import json
from sage.all import QQ,matrix
from verify_obtuse_three_balance import quotient

CERT=Path(__file__).resolve().parents[1]/'certificates'
CELLS={
    140:'++--++--.FSUqCCIcLCMDKRoQIBcnIQsZHi4mACgNHxEKLQUvEhgMDwQHKwEUDhYJAiQGGxMd',
    144:'++--++--.BRsZJRUAFCAsHCcXIy8TLh4qKA4GBCQLJgIhAQkrEC0HGikMFgMYChIiER0IHw8N'
}
e=list(matrix.identity(QQ,13).rows())
one=e[-1]
e=e[:12]


def relation(digits):
    return sum(e[int(c,16)] for c in digits)-90*one


def equations(path):
    return matrix(QQ,[sum(e[:5])-90*one,sum(e[5:])-270*one]+[relation(p) for p in path])


def triples(words,code):
    n=quotient(words,code,False)
    signs,tokens=code.split('.')
    mate=b64decode(tokens)
    vertex=[]
    nxt=[]
    for i,sign in enumerate(signs):
        h=int(2*i>=n)
        k=len(words[h])
        offset=len(vertex)
        for t in range(k):
            nxt.append(offset+(t+1)%k)
            vertex.append(5*h+((1 if sign=='+' else -1)*t)%k)
    def orbit(i):
        j=nxt[mate[i]]
        return i,j,nxt[mate[j]]
    return {''.join(format(t,'x') for t in sorted(vertex[j] for j in orbit(i)))
            for i in range(len(vertex))}


def check_path(index,r,p):
    rows=equations(p)
    span=rows.row_space()
    if index==140:
        d=e[0]-e[2]
        f=e[3]-e[4]
        assert d-f in span or d+f in span
        span=matrix(QQ,list(rows.rows())+[d,f]).row_space()
    if index==144:
        assert e[7]-e[9] in span and e[5]+e[6]-e[10]-e[11] in span
        span=matrix(QQ,list(rows.rows())+[e[5]-e[11]]).row_space()
    if index in CELLS:
        assert all(relation(t) in span for t in triples(r['words'],CELLS[index]))
    elif index==141:
        def form(a,b,c,d,v):
            u=a+30*one
            return all(x in span for x in [b+2*u-90*one,c-u+v,d-30*one])
        assert form(*e[:5]) or form(*reversed(e[:5]))
    elif index==198:
        d=e[11]-60*one
        a,b,c=30*one,30*one+2*d,30*one-2*d
        assert e[5]-e[11] in span
        def matches(t):
            return all(x-y in span for x,y in zip(e[6:11],t,strict=True))
        assert any((matches(t) or matches(t[::-1])) and test in span for t,test in (
            ((a,c,a,b,c),e[0]-d),((c,b,c,a,a),e[0]-d),((a-d,a,a,a+d,c),e[0]+d)))
    else:
        raise AssertionError(index)


def read(name):
    lines=(CERT/f'obtuse-three-{name}.jsonl').read_text().splitlines()
    return {r['index']:r for r in map(json.loads,lines)}


def check24(records):
    found=[]
    for i,r in sorted(records.items()):
        for code in r['quotients']:
            if code.index('.')!=24:
                continue
            t=triples(r['words'],code)
            found.append(i)
            if i==201:
                assert '123' in t
            else:
                assert i==268 and r['words']==['00001','0000022']
                span=equations(t).row_space()
                assert all(x-q*one in span for x,q in zip(e[5:],[40,50,50,30,50,20,30],strict=True))
    return found


if __name__=='__main__':
    data=read('chain')
    for index,words,n in [(140,'00121/0000111',20),(141,'00001/0111102',135),
                          (144,'00011/0111102',4),(198,'00112/0000002',12)]:
        r=data[index]
        assert words.split('/')==r['words']
        assert r['status']=='finished' and len(r['pending'])==n
        for p in r['pending']:
            check_path(index,r,p)
        print(index,n,sorted(triples(r['words'],CELLS[index])) if index in CELLS else 'impossible')
    for name in ('balance','chain'):
        print('24-face records in',name,check24(read(name)))
