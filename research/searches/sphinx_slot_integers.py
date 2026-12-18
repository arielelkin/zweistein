"""Independent integer checks for a torus cell and two gap triples."""
from itertools import combinations, product
from pathlib import Path
import json


def norm(v):
    x, y = v
    return x*x + x*y + y*y


def move(p, d):
    return p[0]+d[0], p[1]+d[1]


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def vec(p, q):
    return q[0]-p[0], q[1]-p[1]


def signature(p):
    assert len(p) == 5
    ds = []
    for i, u in enumerate(p):
        j = (i+1) % 5
        v = vec(u, p[j])
        assert all(det(v, vec(u, z)) > 0 for k,z in enumerate(p) if k not in (i, j))
        ds.append((norm(v), norm(vec(p[i-1], p[j]))))
    return min(tuple((ds[(k+h*i) % 5][0], ds[(k+h*i+(h == -1)) % 5][1])
                     for i in range(5)) for h,k in product((1,-1), range(5)))


def verify_torus():
    cell = json.loads(Path('research/certificates/sphinx-sliding-slot.json').read_text())
    assert cell['basis'] == [[84,0],[0,168]]
    H, G = cell['hub'], cell['gap']
    patterns = [signature(H), signature(G)]
    assert patterns[0] != patterns[1]
    shapes = cell['faces']
    assert len(shapes) == len(cell['kinds']) == 6
    assert [signature(u) for u in shapes] == [patterns[k] for k in cell['kinds']]
    assert sum(det(u[i-1], p) for u in shapes for i,p in enumerate(u)) == 2*84*168
    # The only translated copies whose open coordinate boxes can meet
    # a cell copy have horizontal index <= 1 and vertical index <= 1.
    for i, w in enumerate((84,168)):
        vals = [v[i] for u in shapes for v in u]
        assert max(vals)-min(vals) < 2*w
    for a,b,i,j in product(shapes, shapes, range(-1,2), range(-1,2)):
        if a is b and not i and not j:
            continue
        moved = [move(v, (84*i,168*j)) for v in b]
        assert any(all(det(vec(p[k-1],x), vec(x,y)) <= 0 for y in q)
                   for p,q in ((a,moved),(moved,a)) for k,x in enumerate(p))
    for f, v in zip((19,23),cell['slots']):
        assert tuple(42*x for x in v) == tuple((42-f)*x+f*y for x,y in zip(H[3],H[4]))
    print('Exact torus check passed')


def gap_triples():
    groups = [
        ((3,0),(2,-1),[(2,2,-3,-3,-3,3),(2,2,-3,2,2,-3),(2,2,-3,2,3,2)]),
        ((0,0),(3,2),[(-3,3,2,-3,-3,2),(-3,3,2,3,2,-3),(3,-3,-3,2,-3,2)])]
    for width,(L,(x,y),words) in zip((6,8),groups):
        z = {2:L, 3:(x,y), -3:(x+y,-y)}
        shapes = []
        for u in words:
            a,d,c,f,e,b = [z[i] for i in u]
            assert move(a,d) == (width,0)
            shapes.append([a,(width-c[0]-c[1],c[0]),(f[0]+f[1],width-f[0]),
                           (e[1],width-e[0]-e[1]),(-b[1], b[0]+b[1])])
        sig, = set(signature(p) for p in shapes)
        print(width, sig)


def long_masks():
    src = Path('research/certificates/sphinx-sector-subsets.json')
    counts = [0, 0]
    pure = []
    for item in json.loads(src.read_text())['cases']:
        t = item['template']
        n = len({v for v in t if v % 2 == 0})
        k = len({abs(v) for v in t if v % 2})
        if n == 2 and k == 0:
            for mask, _, array in item['yes']:
                if len(array) <= 4:
                    continue
                if t == [2,2,2,4,4,4]:
                    continue
                assert t == [2,2,4,2,4,4]
                used = [h for i,h in enumerate(item['hubs']) if mask & (1 << i)]
                assert {len(set(h)) for h in used} == {1,2}
                pure.append(mask)
            continue
        if not (n <= 1 and n+k <= 2 or n == 2 and k == 1):
            continue
        for mask, _, array in item['yes']:
            if len(array) <= 4:
                continue
            q,p = [h for i,h in enumerate(item['hubs']) if mask & (1 << i)]
            print(t, mask, q, p)
            counts[n == 2] += 1
    assert counts == [7,1]
    assert sorted(pure) == [97,134,165]


if __name__ == '__main__':
    verify_torus()
    gap_triples()
    long_masks()
