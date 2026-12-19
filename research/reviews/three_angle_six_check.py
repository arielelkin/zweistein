"""Recheck the published cones with independent endpoint and cycle tests."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'searches'))
import three_angle_six_cones as src
from itertools import product
from functools import lru_cache

def next_corner(i,d):return i-i%5+(i+d)%5
R=[(i,d) for i in range(10) for d in (-1,1)]
def back(r):
    i,d=r
    return next_corner(i,d),-d
def across(r):return r[0],-r[1]
def angle(r):return [3,3,5,5,5,4,4,4,4,5][r[0]]
def side(r):return r[0] if r[1]==1 else back(r)[0]
def check(w):
    s=[v*w for v in (src.A,src.L,src.C,src.D,src.l,*src.Q[1:],src.u)]
    size={r:s[side(r)] for r in R}
    good=set(product(R,repeat=2))
    while True:
        @lru_cache(None)
        def can(a,b,left):
            if not left:return (a,b) in good
            return any((a,c) in good and angle(c)<=left and can(across(c),b,left-angle(c)) for c in R)
        def walk(a,b,dist):
            if dist==0:return (back(a),back(b)) in good
            if angle(back(b))==5:return False
            for c in R:
                if angle(c)+angle(back(b))!=7 or (across(back(b)),across(c)) not in good:continue
                if angle(back(a))!=5 or (dist>=size[c] and walk(a,c,dist-size[c])):return True
            return False
        keep=set()
        for a,b in good:
            if angle(a)+angle(b)!=7 and not can(across(a),across(b),14-angle(a)-angle(b)):continue
            if size[a]<size[b]:a,b=b,a
            if walk(a,b,size[a]-size[b]):keep.update(((a,b),(b,a)))
        if len({a[0] for a,b in keep})!=10:return False
        if good==keep:break
        good=keep
    def legs(r):return {p for p in [(0,-1),(1,1)] if (p,across(r)) in good}
    lengths={}
    for i in range(5,8):
        for a,b in product(legs((i,1)),legs((i+1,-1))):
            lengths.setdefault((a,b),set()).add(s[i])
    return len(set().union(*(v for (a,b),v in lengths.items() if a!=b or len(lengths.get(((1-a[0],-a[1]),)*2,())))))>1

if __name__=='__main__':
    pts=src.test()
    assert not any(check(w) for w in pts)
    print('independent endpoint check passed')
