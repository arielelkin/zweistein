"""Counts before rank, positivity or angular filtering at larger support sizes."""
from math import comb
from functools import lru_cache
from unit_star_rank import maps


@lru_cache(None)
def marked(b,h,n):
    # b distinguished labels used once, in exactly h rows. n unrestricted
    # labels may occupy other positions. Start with the least marked label.
    if not b:
        return int(not h)
    if not h:
        return 0
    if not n:
        return comb(b-1,2)*marked(b-3,h-1,n) if b>=3 else 0
    return sum(comb(b-1,t-1)*comb(n+2-t,3-t)*marked(b-t,h-1,n)
               for t in range(1,min(3,b)+1))


def residual(k,r):
    total = 0
    for j in range(k+1):
        n = k-j
        count = sum(comb(j,b)*marked(b,h,n)*comb(comb(n+2,3),r-h)
                    for b in range(j+1) for h in range(r+1))
        total += (-1)**j*comb(k,j)*count
    return total


if __name__=='__main__':
    for m in (5,6,7,8):
        for r in range(1,m+1):
            k = 12-3*(m-r)
            if 0<k<=3*r//2:
                p = residual(k,r)
                print(m,r,k,p,len(maps(k)),p*len(maps(k)))
