"""Case 6 finite-ray local feasibility test."""
from three_angle_six_cones import *
angles=[3,3,5,5,5,4,4,4,4,5]
slot=[A,L,C,D,l,x,y,z,v,u]
# 2i is forward on side i, 2i+1 is reverse.
def corner(a):
    i=a//2
    return i//5*5+(i%5+a%2)%5
def other(a):
    i=corner(a)
    return 2*(i//5*5+(i%5+a%2-1)%5)+1-a%2
E=range(20)
ang=[angles[corner(a)] for a in E]
def pair(a,c):return tuple(sorted((a,c)))
def stars(path,mass):
    if mass==14:
        yield tuple(pair(other(a),c) for a,c in zip(path,path[1:]+path[:1]))
    for a in E:
        if path and a<path[0]:continue
        if mass+ang[a]<=14:yield from stars(path+[a],mass+ang[a])
full=list(stars([],0))
fans={pair(a,c) for a in E for c in E if ang[a]+ang[c]==7}
universe=set().union(*map(set,full),fans)
def check(w):
    lens=[slot[a//2]*w for a in E]
    def opposite(a,c,delta):
        if delta==0:
            yield [pair(a^1,c^1)]
        elif ang[c^1]!=5:
            for d in E:
                if ang[c^1]+ang[d]!=7:continue
                fan=pair(other(c^1),other(d))
                if ang[a^1]!=5:
                    yield [fan,None]
                elif lens[d]<=delta:
                    for tail in opposite(a,d,delta-lens[d]):yield [fan]+tail
    arcs={}
    for edge in universe:
        a,c=edge
        if lens[c]>lens[a]:a,c=c,a
        arcs[edge]=list(opposite(a,c,lens[a]-lens[c]))
    alive=set(universe)
    F=fans.copy()
    ss=full
    while True:
        valid={e for e in alive if any((bank[-1] is None or bank[-1] in alive) and all(t in F for t in bank[:-1]) for bank in arcs[e])}
        ss=[s for s in ss if all(e in valid for e in s)]
        F &=valid
        new=F.union(*(set(s) for s in ss))
        if new==alive:break
        alive=new
    if set(range(10))!={corner(a) for edge in alive for a in edge}:return set()
    def leg(a):
        return {2*1:0,2*4+1:1}.get(a)
    def options(q):
        return {leg(a) for a in E if leg(a)!=None and pair(a,other(q)) in F}
    return {(i,h,k) for i in [5,6,7] for h in options(2*i) for k in options(2*i+1)}
def need(w):
    opts=check(w)
    mixed={slot[i]*w for i,h,k in opts if h!=k}
    same=[{slot[i]*w for i,h,k in opts if h==k==j} for j in [0,1]]
    if same[0] and same[1]:mixed.update(same[0]|same[1])
    return len(mixed)>1
if __name__=='__main__':
    out=test()
    print(len(full),len(universe))
    left=list(filter(need,out))
    print(len(left))
    assert not left
