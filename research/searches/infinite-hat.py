"""Audit the explorer's displacement rules using exact Hat substitution data.

Run with assertions enabled. The drawing is not a premise of either theorem.
For each address level used by the browser, compare its frames to the original
construction at b=sqrt(3), then check an actual spanning tree of shared
marked vertices between the children, with b symbolic. This determines
the offsets after a change of lengths without expanding entire supertiles.
"""
from functools import cache
from itertools import combinations
import json
from pathlib import Path
import runpy

here = Path(__file__).resolve().parent
reference = runpy.run_path(str(here / 'source-decoration-hat-patch.py'))
js = (here / 'infinite-hat.js').read_text()
seeds = json.loads(js.split('const seeds = ', 1)[1].split(';', 1)[0])
assert len(seeds) == 4
# ceil(log(32*2**41) / log((3+sqrt(5))/2)) = 34. Verify with Lucas numbers.
u, v = 2, 3
for _ in range(33):
    u, v = v, 3*v-u
assert u < 2**46 < v-1
last = 34


def rotate(x, y, k, mirrored=0):
    if mirrored:
        y = -y
    for _ in range(k):
        assert (x-y) % 2 == 0
        x, y = (x-3*y)//2, (x+y)//2
    return x, y


def orient(z, k, m=0):
    return rotate(*z[:2], k, m) + rotate(*z[2:], k, m)


def add(a, b):
    return tuple(i+j for i,j in zip(a,b,strict=True))


def sub(a, b):
    return tuple(i-j for i,j in zip(a,b,strict=True))


def original(z):
    return add(z[:2], z[2:])


# The coordinate pair for b=√3 is (i+p, j+q). For arbitrary b replace this
# by (i+w*p, j+w*q), w=b/√3. Units are (1/2, √3/2) in either case.
zero = (0,0,0,0)
marks = [zero]
for d in (-5,-2,0,0,2,-1,1,4,6,3,5,-4,6,-3):
    marks.append(add(marks[-1], orient((0,0,3,1) if d % 2 else (2,0,0,0), d//2 % 6)))
assert marks.pop() == zero

# Use the common origin adjustment a=(3,1,-3,-1) for every child after
# level 1. In these coordinates the displacement vectors are multiplied by
# one matrix M with M²=3M-I. Reversing the change gives the JS recurrence.
def inflate(z):
    i,j,p,q = z
    numerators = 9*i+9*j-12*q, -3*i+9*j+4*p, 18*j+9*p-9*q, -6*i+3*p+9*q
    assert all(v % 6 == 0 for v in numerators)
    return tuple(v//6 for v in numerators)


def advance(row, prior=None):
    k,m,t,*d = row
    a = (3,1,-3,-1)
    delta = sub(orient(a,k),a)
    current = add(d,delta)
    nxt = inflate(current)
    assert inflate(nxt) == tuple(3*y-x for x,y in zip(current,nxt))
    actual = sub(nxt,delta)
    if prior is not None:
        assert [k,m,t] == prior[:3]
        assert actual == tuple(3*y-x+c for x,y,c in zip(prior[3:],d,delta))
    return [k,m,t,*actual]


layers = seeds[:]
assert layers[3] == [[advance(r) for r in rows] for rows in layers[2]]
for n in range(4,last+1):
    layers.append([[advance(a,b) for a,b in zip(row,prev,strict=True)]
                   for row,prev in zip(layers[n-1],layers[n-2],strict=True)])


# Anchor a metatile at the reference frame of an unreflected descendant.
# H and T select their first child. P and F select the H at index 1 above
# level 0. There are just four frames to maintain for each substitution.
@cache
def anchor(g):
    if isinstance(g, reference['Hat']):
        return reference['IDENT']
    transform, child = g.children[1 if len(g.children) in (5,6) else 0]
    return reference['mul'](transform, anchor(child))


def compare(g, previous, rows):
    inv = reference['inv'](anchor(g))
    for (transform,child), (k,m,t,*d) in zip(g.children,rows,strict=True):
        if previous is None:
            assert t == -1 and bool(m) == (child.label == 'H1')
        else:
            assert not m and previous[t] is child
        actual = reference['mul'](inv,reference['mul'](transform,anchor(child)))
        wanted = reference['trot_k60'](k)
        if m:
            wanted[1],wanted[4] = -wanted[1],-wanted[4]
        x,y = original(d)
        wanted[2],wanted[5] = x*reference['HALF'],y*reference['HR3']
        assert actual == wanted


# A shape is (layer, type, rotation, reflection). A pose adds four integer
# coordinates to the frame. All pruning uses only exact enclosing boxes.
@cache
def children(shape):
    level,t,k,m = shape
    assert level >= 0 and not m
    return [((level-1,h,(k+u)%6,f),orient(d,k)) for u,f,h,*d in layers[level][t]]


@cache
def vertices(shape):
    level,t,k,m = shape
    assert level == t == -1
    return {orient(z,k,m) for z in marks}


@cache
def bounds(shape):
    if shape[0] == -1:
        points = list(map(original,vertices(shape)))
    else:
        points = [add(original(p),end) for child,p in children(shape) for end in bounds(child)]
    x,y = zip(*points)
    return (min(x),min(y)),(max(x),max(y))


def adjacent(left,right,d):
    (l,b),(r,t) = bounds(left)
    (u,v),(x,y) = bounds(right)
    i,j = original(d)
    return u+i <= r and v+j <= t and x+i >= l and y+j >= b


@cache
def touch(left,right,shift):
    if left[0] == -1:
        return any(add(a,shift) in vertices(left) for a in vertices(right))
    for u,p in children(left):
        for v,q in children(right):
            delta = add(shift,sub(q,p))
            if adjacent(u,v,delta) and touch(u,v,delta):
                return True
    return False


def connected(shape):
    placed = children(shape)
    components = list(range(len(placed)))
    for i,j in combinations(range(len(placed)),2):
        a,b = components[i],components[j]
        if a == b:
            continue
        u,p = placed[i]
        v,q = placed[j]
        d = sub(q,p)
        if adjacent(u,v,d) and touch(u,v,d):
            components = [a if c==b else c for c in components]
    assert len(set(components)) == 1, (shape,components)
    return len(placed)-1


def check():
    metas = reference['init']()
    old = None
    links = 0
    for n,layer in enumerate(layers):
        for t,g in enumerate(metas):
            compare(g,old,layer[t])
            links += connected((n,t,0,0))
        old = metas
        metas = reference['constructMetatiles'](reference['constructPatch'](*metas))
    print(len(layers),'exact levels,',links,'symbolic contacts in spanning trees')


# Relative neighbors in the same level. At a descent a child only
# needs siblings and children of neighbors of its parent.
@cache
def nearby(subject,other,delta):
    if not adjacent(subject,other,delta):
        return ()
    out = []
    for shape,p in children(other):
        d = add(p,delta)
        if adjacent(subject,shape,d):
            out.append((shape,d))
    return tuple(out)


@cache
def descend(shape,context):
    row = children(shape)
    result = []
    for child,p in row:
        seen = [(other,sub(q,p)) for other,q in row if other!=child or q!=p]
        seen = [item for item in seen if adjacent(child,*item)]
        for other,delta in context:
            seen.extend(nearby(child,other,sub(delta,p)))
        result.append((child,p,tuple(sorted(seen))))
    return tuple(result)


@cache
def lines(shape):
    _,_,k,m = shape
    row = [orient(z,k,m) for z in marks]
    if m:
        row.reverse()
    return tuple(zip(row,row[1:]+row[:1]))


@cache
def mates(a,b,delta):
    same = set(lines(a))
    return frozenset((add(v,delta),add(u,delta)) for u,v in lines(b)
                      if (add(v,delta),add(u,delta)) in same)


@cache
def surrounded(shape,context):
    if shape[0] == -1:
        left = set(lines(shape))
        for other,delta in context:
            left.difference_update(mates(shape,other,delta))
        return not left
    return all(surrounded(child,ctx) for child,p,ctx in descend(shape,context))


def projected(v,factor):
    # Physical coordinates at w=1/6 and w=4/6, in units (1,√3)/12.
    return (6*v[0]+factor*v[2],6*v[1]+factor*v[3])


@cache
def enclosure(shape,factor):
    if shape[0] == -1:
        pts = [projected(v,factor) for v in vertices(shape)]
    else:
        pts = [add(projected(p,factor),q) for child,p in children(shape)
               for q in enclosure(child,factor)]
    x,y = zip(*pts)
    return (min(x),min(y)),(max(x),max(y))


def safe(shape,z,context,radius):
    # Endpoints at every w lie inside this same rectangle. An exposed
    # edge farther from the origin cannot intrude on any camera frame.
    limits = [add(projected(z,w),p) for w in (1,4) for p in enclosure(shape,w)]
    for axis in (0,1):
        a,b = min(v[axis] for v in limits),max(v[axis] for v in limits)
        if a>radius or b < -radius:
            return
    if surrounded(shape,context):
        return
    assert shape[0] >= 0,(shape,z,radius,limits)
    for child,p,ctx in descend(shape,context):
        safe(child,add(p,z),ctx,radius)


def camera():
    u,v = 2,3
    k = 4
    z = zero
    for level in range(last+1):
        if level>=4:
            k = (k+2)%6
            root = (level,0,k,0)
            child,p = children(root)[2]
            assert child == (level-1,0,(k+4)%6,0)
            z = sub(z,p)
            if level>=5:
                safe(root,z,(),(12*u+31)//32)

        u,v=v,3*v-u

    print('All camera boxes at levels 5 through',last,'are clear of outer edges.',
          surrounded.cache_info().currsize,'neighborhoods checked.')


def arithmetic():
    # Bound every integer and every intermediate product, including
    # rotations evaluated via (x-3y)/2 and both accumulated path sums.
    ceiling = 2**53
    running = 0
    for level,layer in enumerate(layers):
        biggest = 0
        for row in layer:
            for k,m,t,*d in row:
                assert 3*max(map(abs,d))+10 < ceiling
                for j in range(6):
                    a,b,c,e = orient(d,j)
                    assert max(abs(a)+3*abs(b),abs(c)+3*abs(e)) < ceiling
                    biggest = max(biggest,abs(a),abs(b),abs(c),abs(e))
        running += biggest
    assert 2*running < ceiling
    print('Two full displacement paths bounded by',2*running,'< 2^53.')


if __name__ == '__main__':
    check()
    arithmetic()
    camera()
