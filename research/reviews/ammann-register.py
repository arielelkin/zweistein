"""Reconstruct the register incidences with exact angular ordering and check links."""
from collections import Counter, defaultdict
from functools import cmp_to_key
from itertools import combinations
import json
from pathlib import Path
import runpy

import networkx as nx

ROOT = Path(__file__).resolve().parents[1]
CERT = ROOT / 'certificates'


def exact_source():
    rec = runpy.run_path(str(ROOT / 'searches' / 'ammann-two-class-reconstruct.py'))
    j = json.loads((CERT / 'ammann-forcing-angles.json').read_text())['J0']
    s, t = rec['QQ'](j['s']), rec['QQ'](j['t'])
    tri = rec['sun']()
    for _ in range(3):
        tri = rec['subdivide'](tri)
    rh = rec['rhombs'](tri)
    sides = Counter()
    arcs = []
    for r in rh:
        for i, v in enumerate(r[1]):
            sides[frozenset((r[1][i-1], v))] += 1
        arcs.extend(rec['place'](r, 'B', 'B', s, t)[3])
    assert set(sides.values()) == {1, 2}
    boundary = {e for e in sides if sides[e] == 1}
    arcs.extend(map(tuple, boundary))
    adj = defaultdict(list)
    for a, b in arcs:
        assert a != b and b not in adj[a]
        adj[a].append(b)
        adj[b].append(a)

    # Exact coordinate order, with y scaled by the positive 1/sin(pi/5).
    turn = rec['turn']
    X = {z: rec['real_K'](z + z.conjugate()) / 2 for z in adj}
    Y = {z: turn(rec['K'](1), z) for z in adj}
    for (a, b), (c, d) in combinations(arcs, 2):
        if len({a, b, c, d}) < 4:
            continue
        if any(max(f[a], f[b]) < min(f[c], f[d]) or
               min(f[a], f[b]) > max(f[c], f[d]) for f in (X, Y)):
            continue
        assert (turn(b-a, c-a)*turn(b-a, d-a) > 0 or
                turn(d-c, a-c)*turn(d-c, b-c) > 0)
    step = {}
    for z, ns in adj.items():
        def half(a):
            return int(Y[a] < Y[z] or Y[a] == Y[z] and X[a] < X[z])

        def cmp(a, b):
            if a == b:
                return 0
            if half(a) != half(b):
                return half(a) - half(b)
            cross = turn(a-z, b-z)
            assert cross != 0
            return -1 if cross > 0 else 1

        for a, b in combinations(ns, 2):
            assert cmp(a, b) != 0
        order = sorted(ns, key=cmp_to_key(cmp))
        for i, a in enumerate(order):
            step[a, z] = (z, order[i-1])
    refs = {tag: [p*rec['iphi']**3 for p in vs]
            for tag, vs in rec['reference_tiles'](s, t).items()}
    output = []
    while step:
        start = cur = next(iter(step))
        walk = []
        while True:
            walk.append(cur)
            cur = step.pop(cur)
            if cur == start:
                break
        if any(frozenset(e) in boundary for e in walk):
            continue
        face = [z for z, _ in walk]
        assert rec['strict_convex_ccw'](face)
        matches = []
        for tag, poly in refs.items():
            if len(poly) != len(face):
                continue
            for i in range(len(face)):
                f = face[i:] + face[:i]
                u = (f[1]-f[0])/(poly[1]-poly[0])
                if u*u.conjugate() == 1 and all(
                    z-f[0] == u*(v-poly[0]) for v, z in zip(poly, f)
                ):
                    matches.append((tag, f))
        assert len(matches) == 1
        output.extend(matches)
    return output


def graph(cells):
    g = nx.DiGraph()
    for j, (role, ring) in enumerate(cells):
        assert len(set(ring)) == len(ring) == (6 if role == 'H6' else 5)
        for k, v in enumerate(ring):
            g.add_edge((role, j), ('v', v), mark=(role, k))
    return g


def stars(cells):
    successor = defaultdict(dict)
    for _, ring in cells:
        for k, v in enumerate(ring):
            assert ring[k-1] not in successor[v]
            successor[v][ring[k-1]] = ring[(k+1) % len(ring)]
    count = Counter()
    for nxt in successor.values():
        assert len(nxt) == len(set(nxt.values()))
        if set(nxt) == set(nxt.values()):
            x = start = next(iter(nxt))
            n = len(nxt)
            for _ in range(n):
                x = nxt.pop(x)
            assert x == start
            count[n] += 1
    return count


def small_solver(cells):
    """No fixed first hand, no slot symmetry on the hexagons."""
    import z3
    solver = z3.Solver()
    angles, sides = {}, {}
    for n in (5, 6):
        angles[n] = [z3.Real(f"p{n}_{j}") for j in range(n)]
        sides[n] = [z3.Real(f"l{n}_{j}") for j in range(n)]
        solver.add(sum(angles[n]) == (n-2)*180)
        for a in angles[n]:
            solver.add(a > 0, a < 180)
    for i in range(5):
        a, b, c, d, _ = angles[5][i:] + angles[5][:i]
        neq = sides[5][i] != sides[5][(i+2)%5]
        solver.add(a+b != 180, z3.Or(neq, a+c != 180), z3.Or(neq, b+d != 180))
    links = defaultdict(list)
    left = Counter()
    for j, (role, ring) in enumerate(cells):
        n = len(ring)
        native = list(range(n))
        cases = []
        sectors = [z3.Real(f"f{j}_{k}") for k in native]
        edges = []
        for k, v in enumerate(ring):
            w = ring[(k+1)%n]
            left[v, w] += 1
            links[v].append((sectors[k], w))
            edges.append(z3.Real(f"e{min(v,w)}_{max(v,w)}"))
        for order in (native, native[::-1]):
            for offset in range(n):
                read = order[offset:] + order[:offset]
                if n == 5 and read[{'P1':1, 'P2':3}[role]] != 0:
                    continue
                required = []
                for k, a in enumerate(read):
                    b = read[(k+1)%n]
                    i, = [i for i in native if {i, (i+1)%n} == {a, b}]
                    required.extend((sectors[k] == angles[n][a], edges[k] == sides[n][i]))
                cases.append(z3.And(required))
        solver.add(z3.Or(cases))
    for v, incident in links.items():
        if all(left[w, v] for a, w in incident):
            solver.add(sum(a for a, w in incident) == 360)
    assert solver.check() == z3.unsat


if __name__ == '__main__':
    cells = json.loads((CERT / 'ammann-register.json').read_text())
    assert nx.is_isomorphic(graph(cells), graph(exact_source()), edge_match=lambda a, b: a == b)
    small = [cells[i] for i in (1, 8, 9, 10, 13, 14, 15, 16, 22, 24)]
    for patch, counts in [(cells, {3: 80, 4: 15, 5: 6}), (small, {3: 6, 4: 1})]:
        assert stars(patch) == counts
        assert next(q for q, _ in patch if q != 'H6') == 'P1'
    print('Exact source, incidence and link checks passed')
    small_solver(small)
    print('Ten-face test with both first hands UNSAT')
