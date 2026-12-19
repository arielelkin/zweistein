"""Rebuild six-pentagon wheel constraints clockwise around each sector."""
import itertools as it
import json
import z3

angles = z3.Reals(" ".join("t%d" % i for i in range(10)))
lengths = z3.Reals(" ".join("x%d" % i for i in range(10)))
test = z3.SolverFor("QF_LRA")
words = []
edge = {}
for offset in (0, 5):
    cycle = list(range(offset, offset+5))
    test.add(sum(angles[i] for i in cycle) == 540)
    perimeter = sum(lengths[i] for i in cycle)
    for i, j in zip(cycle, cycle[1:] + cycle[:1]):
        edge[i,j] = edge[j,i] = lengths[i]
        test.add(angles[i] > 0, angles[i] < 180, angles[i]+angles[j] != 180,
                 lengths[i] > 0, 2*lengths[i] < perimeter)
    for order in (cycle, cycle[::-1]):
        words.extend(tuple(order[i:]+order[:i]) for i in range(5))


def constraints(hub, previous, current, i):
    # i is the corner of current, visiting from the preceding side.
    apex, split, left, right, _ = current
    yield angles[apex] == angles[i]
    yield edge[left,right] == edge[hub[i],hub[(i+1)%5]]
    if previous:
        other, _, _, inside, flat = previous
        yield angles[split]+angles[flat] == 180
        yield angles[left]+angles[inside]+angles[hub[i]] == 360
        yield edge[split,left] == edge[inside,flat]
        yield edge[apex,split]+edge[other,flat] > 2*lengths[(i-1)%5]


def visit(hub, ring):
    i = len(ring)
    for w in words if i else [(5,9,8,7,6)]:
        test.push()
        test.add(*constraints(hub, ring[-1] if ring else None, w, i))
        if i == 4:
            test.add(*constraints(hub,w,ring[0],0))
        result = test.check()
        assert result != z3.unknown
        if result == z3.sat:
            counts[i] += 1
            if i == 4:
                output.add((hub, *(x[:1]+x[:0:-1] for x in ring+[w])))
            else:
                visit(hub,ring+[w])
        test.pop()


counts = [0]*5
output = set()
for hub in words:
    visit(hub,[])
data = json.load(open("research/certificates/wheel-pair.json"))
assert len(data) == len(output) == 460
assert output == {tuple(map(tuple,row)) for row in data}
f = (5,6,7,8,9)
assert output == {(hub,f,*r) for hub in words[:10]
                  for g in ((5,9,8,7,6),(7,6,5,9,8),(8,7,6,5,9))
                  for r in it.product([f,g], repeat=4)}
print(counts)
