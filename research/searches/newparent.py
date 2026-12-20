"""Check the two-Hat parameter reduction on the marked first H supertile."""
from collections import defaultdict
import importlib.util
from pathlib import Path
from sympy import Matrix

path = Path(__file__).with_name("source-decoration-hat-patch.py")
spec = importlib.util.spec_from_file_location("h", path)
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)

# The marker on the long side counts as angle 180.
angs = (240, 90, 120, 180, 120, 270, 120, 90, 120, 270, 120, 90, 240, 90)
drift = (0, 1, 0, 0, 0, -1, 0, 1, 0, -1, 0, 1, 0, -1)
theta = Matrix(drift + tuple(-x for x in drift))
b = {0, 5, 6, 9, 10, 13}
edges, stars = defaultdict(list), defaultdict(list)
patch = h.build(1)
for _, reflected, polygon in patch:
    polygon.insert(3, tuple(x / 2 for x in h.padd(polygon[2], polygon[3])))
    for j, p in enumerate(polygon):
        q = polygon[(j + 1) % 14]
        idx = j + 14 * reflected
        d = h.psub(q, p)
        assert 4 * sum(x*x for x in d) == (3 if j in b else 1)
        edges[frozenset((p, q))].append(idx)
        stars[p].append(idx)

contacts = set()
for e in edges.values():
    assert 1 <= len(e) <= 2
    if len(e) == 2:
        contacts.add(tuple(sorted(e)))
lens = Matrix([[int(i == a) - int(i == c) for i in range(28)] for a, c in sorted(contacts)])
assert lens.rank() == 26 and lens * Matrix([int(i % 14 in b) for i in range(28)]) == Matrix.zeros(len(contacts), 1)
links = set()
for s in stars.values():
    total = sum(angs[i % 14] for i in s)
    assert total <= 360
    if total == 360:
        links.add(tuple(sorted(s)))
M = Matrix([[s.count(i) for i in range(28)] for s in sorted(links)])
assert M.rank() == 27 and M * theta == Matrix.zeros(len(links), 1)
print(f"faces {len(patch)}, distinct side matches {len(contacts)}, full links {len(links)}")
print("length rank 26, angle rank 27")
