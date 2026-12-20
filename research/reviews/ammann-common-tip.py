"""Re-embed the stated incidences in a three-deflation decorated sun."""
from pathlib import Path
from collections import defaultdict
import json
import runpy

root = Path(__file__).resolve().parents[1]
src = runpy.run_path(str(root / 'searches/ammann-two-class-reconstruct.py'))
j0 = json.loads((root / 'certificates/ammann-forcing-angles.json').read_text())['J0']
s, t = [src['QQ'](j0[k]) for k in ('s', 't')]
references = src['reference_tiles'](s, t)
triangles = src['sun']()
for _ in range(3):
    triangles = src['subdivide'](triangles)
decorations = [src['place'](r, 'B', 'B', s, t) for r in src['rhombs'](triangles)]
links = defaultdict(set)
for _, _, _, segments in decorations:
    for a, b in segments:
        links[a].add(b)
        links[b].add(a)

# Each face is anchored directly on the source rhomb. Require every
# face edge to be drawn and no incident decoration ray in its sector.
images = defaultdict(list)
turn = src['turn']
for kind, corners, _, _ in decorations:
    a, b = corners[:2]
    for name in (['H6'] if kind == 'thin' else ['P1', 'P2']):
        vs = [a + (b-a)*z for z in references[name]]
        if not all(q in links[p] for p, q in zip(vs, vs[1:]+vs[:1])):
            continue
        for i, p in enumerate(vs):
            x, y = vs[(i+1) % len(vs)] - p, vs[i-1] - p
            assert turn(x, y) > 0
            assert all(turn(x, q-p) <= 0 or turn(q-p, y) <= 0 for q in links[p])
        for k in {'H6':range(6), 'P1':[0], 'P2':[2]}[name]:
            images[name].append(vs[k:]+vs[:k])

rows = {}
directed = {}
for line in (root / 'lemmas/ammann-common-tip.md').read_text().splitlines():
    words = line.split()
    if words and words[0] in images and words[1].isdigit():
        role, face, *nums = words
        vs = list(map(int, nums))
        rows[int(face)] = role, vs
        for i, edge in enumerate(zip(vs, vs[1:]+vs[:1])):
            assert edge not in directed
            directed[edge] = (int(face), i)
assert len(rows) == 17
full = {a for a, b in directed} - {p for a,b in directed if (b,a) not in directed for p in (a,b)}
assert full == {25,36,38,40,41,44,47,48,49,51,85}

def embed(todo, mapping):
    if not todo:
        return mapping
    f = max(sorted(todo), key=lambda f: sum(i in mapping for i in rows[f][1]))
    name, ids = rows[f]
    for vs in images[name]:
        if all(mapping.get(i, p) == p for i, p in zip(ids, vs)):
            extended = mapping | dict(zip(ids, vs, strict=True))
            if len(extended) == len(set(extended.values())):
                solution = embed(todo - {f}, extended)
                if solution:
                    return solution
    return None

result = embed(set(rows), {})
assert result
for v in full:
    assert {result[b] for a, b in directed if a == v} == links[result[v]]
print('17 faces,', len(result), 'distinct vertices, 11 full links, P1 at E and P2 at G')
