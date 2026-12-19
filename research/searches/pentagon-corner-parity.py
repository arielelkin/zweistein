"""All binary two-planes of label discrepancies for AXBCD / XCABD."""
from itertools import product, combinations
from collections import defaultdict, Counter

words = ("AXBCD", "XCABD")
groups = defaultdict(list)
for i,j in product(range(5),repeat=2):
    # Unique agreement occurs at gap before the indicated side.
    x,y = [{w[(t+k)%5]:k%2 for k in range(5)}
           for w,t in zip(words,(i,j))]
    bit = {a:x[a]^y[a] for a in words[0]}
    key = sum((bit[a]^bit["D"])<<k for k,a in enumerate(words[0]))
    groups[key].append((i,j))
assert set(groups)==set(range(1,16))
planes = {tuple(sorted((i,j,i^j))) for i,j in combinations(range(1,16),2)}
assert len(planes)==35
counts = Counter()
for plane in sorted(planes):
    tests = [t for key in plane for t in groups[key]]
    assert len(tests)<=6
    interior = []
    for r in range(2):
        used = {t[r] for t in tests}
        interior.append({k for k in range(5) if k not in used and (k+1)%5 not in used})
    assert not all(interior)
    for body in interior:
        assert len(body)<=2
        if len(body)==2:
            a,b=body
            assert (b-a)%5 in (1,4)
        for i in body:
            # One flank's far corner agrees on a test.
            assert any(t[r] in ((i-1)%5,(i+2)%5)
                       for t in tests for r in range(2) if i in interior[r])
    counts[(len(tests),len(interior[0]),len(interior[1]))]+=1
print(sorted(counts.items()))
