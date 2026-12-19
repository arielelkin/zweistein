"""Independent integer coordinate check of the two published filter replays."""
from itertools import product
from sys import argv


def check(metrics):
    # A corner is (tile, incoming neighbor, vertex, outgoing neighbor).
    corners, pools = {}, [set(), set()]
    for tile, (W,H,u,v,s,t) in enumerate(metrics):
        assert 0 < min(u,s) <= max(u,s) < W
        assert 0 < min(v,t) <= max(v,t) < H
        poly = [(u,0),(W,0),(W,H-t),(W-s,H),(0,H),(0,v)]
        for m in range(6):
            a,c = (m-1)%6, (m+1)%6
            for i,j in [(a,c),(c,a)]:
                x,y = poly[m]
                p,q = poly[i][0]-x, poly[i][1]-y
                r,h = poly[j][0]-x, poly[j][1]-y
                axial = r*h == 0
                pools[int(axial)].add(r*r+h*h)
                corners[(tile,i,m,j)] = (p*p+q*q,r*r+h*h,axial,p*r+q*h,abs(p*h-q*r))

    print("shared squared lengths", sorted(pools[0] & pools[1]))
    stars = set()
    for tri in product(corners, repeat=3):
        data = [corners[label] for label in tri]
        if any(data[i-1][1] != data[i][0] for i in range(3)):
            continue
        if sum(d[3] == 0 for d in data) != 1:
            continue
        # Multiply unnormalized complex interior angle factors.
        real, imag = 1, 0
        for _, _, _, dot, cross in data:
            real, imag = real*dot-imag*cross, real*cross+imag*dot
        if imag == 0 and real > 0:
            stars.add(tri)
    # Reverse the contact at its far endpoint using ordered native edges.
    links = {}
    for tri in stars:
        links[tri] = []
        for i in range(3):
            a,_,b,c = tri[i-1]
            d,e,f,_ = tri[i]
            links[tri].append(((a,b,c),(d,e,f)))
    while True:
        mixed = sum(any((pools_role(a,b) != pools_role(c,d))
                        for ((_,a,b),(_,c,d)) in links[t]) for t in stars)
        print(len(stars), mixed)
        available = {edge for t in stars for edge in links[t]}
        supported = {t for t in stars if all((q,p) in available for p,q in links[t])}
        if supported == stars:
            return
        stars = supported


def pools_role(a,b):
    return frozenset((a,b)) in (frozenset((2,3)), frozenset((5,0)))


if __name__ == "__main__":
    assert len(argv) == 13
    check([list(map(int,argv[1:7])), list(map(int,argv[7:]))])
