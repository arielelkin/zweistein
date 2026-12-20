"""Incidences at trivalent stars of the five-step sun patch."""
from collections import Counter
from penrose_vertex_expand import board, rhombs

triples = [tuple(i for i, j in p) for p in board() if len(p) == 3]
seams = Counter(tuple(sorted((s[i-1], s[i]))) for s in triples for i in range(3))
used = Counter(x for s in triples for x in s)
print(len(rhombs), len(triples), len(used), max(seams.values()))
assert len(rhombs) == 430 and len(triples) == 215
assert len(used) == 420 and max(seams.values()) == 1
assert 2*len(triples) > len(used)

from penrose_vertex_expand import rh
nbr = [set() for _ in rhombs]
for p in board():
    for k, (i, _) in enumerate(p):
        a = p[k-1][0]
        nbr[i].add(a)
        nbr[a].add(i)
cycle = [2, 45, 21, 88, 50]
assert rh[6][0] == 0 and len(nbr[6]) == 4 and all(rh[i][0] == 1 for i in nbr[6])
for j, i in enumerate(cycle):
    assert rh[i][0] == 1 and len(nbr[i]) == 4
    assert {a for a in nbr[i] if rh[a][0] == 1} == {cycle[j-1],cycle[(j+1)%5]}
print("isolated thin", 6, "closed thick cycle", cycle)
