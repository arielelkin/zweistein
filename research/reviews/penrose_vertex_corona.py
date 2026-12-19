"""Independent finite audit of local tables, with optional independent rank-three propagation."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "searches"))
import penrose_vertex_corona as subject
import penrose_vertex_lines as lines


def dissections(n):
    yield (), (tuple(range(n)),)
    for a, b in combinations(range(n), 2):
        if 2 <= b - a <= n - 2:
            yield (a, b), (tuple(range(a, b + 1)), tuple(range(b, n)) + tuple(range(a + 1)))


def token(word, corner, sense):
    before, after = word[(corner - 1) % 5], word[corner]
    return (before, after) if sense == 1 else (after, before)


def cycles(words):
    states = [list(product(range(5), (1, -1))) for _ in words]

    def visit(path, boundary):
        i = len(path)
        if i == len(words):
            if boundary[-1][1] == boundary[0][0]:
                yield path
            return
        for corner, sense in states[i]:
            incoming, outgoing = token(words[i], corner, sense)
            if not boundary or boundary[-1][1] == incoming:
                yield from visit(path + ((corner, sense),), boundary + ((incoming, outgoing),))

    yield from visit((), ())


def corona(word, thin=None):
    if thin is None:
        for cs in cycles([word] * 3):
            for ds in cycles([word] * 4):
                first, second = cs[:2], ds[:2]
                # Shared edge between positions 0 and 1 is seen in reverse
                # at its other endpoint, as is each faces
                if all(j == (i + direction * s) % 5 and t == s
                       for (i, s), (j, t), direction in zip(first, second[::-1], (1, -1))):
                    yield tuple(sorted(i for i, _ in cs)), tuple(sorted(i for i, _ in ds))
        return
    edges = []
    for length in thin:
        edges.append([(j, (j + s) % 5, token(word, j, s)[0],
                       token(word, (j + s) % 5, s)[1])
                      for j, s in product(range(5), (1, -1))
                      if token(word, j, s)[1] == length])
    for neighbors in product(*edges):
        options = []
        for i in range(5):
            _, a, _, left = neighbors[i - 1]
            b, _, right, _ = neighbors[i]
            rows = [(a, b)] if left == right else []
            rows.extend((a, b, j) for j in range(5)
                        if (left, right) in (token(word, j, 1), token(word, j, -1)))
            options.append([tuple(sorted(row)) for row in rows])
        for rows in product(*options):
            extras = [i for i, row in enumerate(rows) if len(row) == 3]
            if len(extras) < 2 or len(extras) == 2 and extras[1] - extras[0] in (2, 3):
                yield rows


def verify_board():
    from penrose_spoke_geometry import rhombs, sign, cross
    directed = {}
    for i, face in enumerate(rhombs):
        for j, a in enumerate(face):
            b = face[(j + 1) % 4]
            assert (a, b) not in directed
            assert sign(cross(b - a, face[(j + 2) % 4] - a)) > 0
            directed[a, b] = (i, j)
    successors = {}
    for i, face in enumerate(rhombs):
        for j, a in enumerate(face):
            twin = directed.get((a, face[(j - 1) % 4]))
            if twin is not None:
                successors[i, j] = twin

    def canonical(cycle):
        k = cycle.index(min(cycle))
        return tuple(cycle[k:] + cycle[:k])

    discovered = set()
    for start in successors:
        walk = [start]
        at = successors.get(start)
        while at is not None and at != start:
            assert at not in walk
            walk.append(at)
            at = successors.get(at)
        if at == start:
            discovered.add(canonical(walk))
    assert discovered == {canonical(star) for star in subject.stars}
    assert len(rhombs) == 430
    assert {(0, 0, 1), (0, 1, 1)} <= {
        tuple(sorted(subject.rh[i][0] for i, _ in star))
        for star in discovered if len(star) == 3
    }


def verify(word, thin):
    triples = set(corona(word))
    assert triples == set(subject.split(word)), len(triples)
    isolated = set(corona(word, thin))
    assert isolated == set(subject.isolated(word, thin)), len(isolated)
    types = set()
    for star in subject.stars:
        n = len(star)
        if n > 5:
            continue
        species = tuple(subject.rh[i][0] for i, _ in star)
        expected = set()
        for ends, regions in dissections(n):
            groups = []
            for region in regions:
                group = frozenset((p, int(p in ends and (p + 1) % n not in region))
                                  for p in region)
                groups.append(group)
                types.add(tuple(species[i] for i in region))
            expected.add((tuple(int(i in ends) for i in range(n)), frozenset(groups)))
        assert expected == {(g, frozenset(map(frozenset, rs))) for g, rs in subject.regions(n)}
    words = (thin, word)
    signatures = {tuple(sorted(j + 5 * (1 - t) for t, (j, _) in zip(spec, row)))
                  for spec in types for row in cycles(tuple(words[t] for t in spec))}
    assert signatures == set(lines.signatures(word, thin))

    reference = Counter()
    for bit, (gain, start, sense) in enumerate(product(range(4), range(5), (-1, 1))):
        remaining = iter((start + n * sense) % 5 for n in range(5))
        for k in range(4):
            corner = (gain + k) % 4
            reference[corner, not k, next(remaining), sense] |= 1 << bit
            if not k:
                next(remaining)
    for key in product(range(4), (0, 1), range(5), (-1, 1)):
        assert reference[key] == subject.masks(*key)
    print(word, len(triples), len(isolated), len(types), len(signatures))


@cache
def cached_cycles(words):
    return tuple(cycles(words))


@cache
def placement(gain, start, sense):
    corners = [(start + k * sense) % 5 for k in range(5)]
    return dict(zip(((gain + k) % 4 for k in range(4)),
                    ((corners[0], corners[1]), (corners[2],),
                     (corners[3],), (corners[4],))))


def propagate(thick, thin, T, S, h):
    # Join tables in the coordinates (gain flag, actual ordered corners,
    # native tile traversal sense). Use sets of face placements, no bit masks.
    board = [star for star in subject.stars if len(star) <= 5]
    words = (thin, thick)
    angles = (S, T)

    @cache
    def cells(types):
        rows = set()
        for row in cached_cycles(tuple(words[t] for t in types)):
            if sum(angles[t][j] for t, (j, _) in zip(types, row)) == 2 * h:
                rows.add(row)
        return rows

    @cache
    def star_rows(types):
        result = []
        n = len(types)
        for ends, regions in dissections(n):
            options = [cells(tuple(types[i] for i in region)) for region in regions]
            for rows in product(*options):
                corners = [dict() for _ in types]
                senses = [set() for _ in types]
                for region, row in zip(regions, rows):
                    for i, (j, s) in zip(region, row):
                        corners[i][int((i + 1) % n not in region)] = j
                        senses[i].add(-s)
                if any(len(s) != 1 for s in senses):
                    continue
                entries = [tuple(c[k] for k in sorted(c)) for c in corners]
                if any(cs[1] != (cs[0] + next(iter(s))) % 5
                       for cs, s in zip(entries, senses) if len(cs) == 2):
                    continue
                result.append(tuple((cs, next(iter(s))) for cs, s in zip(entries, senses)))
        return result

    full = set(product(range(4), range(5), (1, -1)))
    domains = [full.copy() for _ in subject.rh]
    changed = True
    while changed:
        changed = False
        for star in board:
            types = tuple(subject.rh[i][0] for i, _ in star)
            supported = [set() for _ in star]
            allowed = []
            for face, old in star:
                index = {}
                for state in domains[face]:
                    index.setdefault((placement(*state)[old], state[2]), set()).add(state)
                allowed.append(index)
            for row in star_rows(types):
                if all(key in values for key, values in zip(row, allowed)):
                    for support, key, values in zip(supported, row, allowed):
                        support.update(values[key])
            if not all(supported):
                return len(star)
            for (face, _), support in zip(star, supported):
                if domains[face] != support:
                    domains[face] = support
                    changed = True
    return 0


if __name__ == "__main__":
    verify_board()
    for w, v in (("00012", "00102"), ("00102", "00012")):
        verify(w, v)
        if "--propagate" in sys.argv:
            counts = Counter(propagate(w, v, *row) for row in subject.tri(w, v))
            print(w, "independent propagation", counts, flush=True)
            assert not counts[0]
        if "--all-real" in sys.argv:
            counts = Counter()
            for i, row in enumerate(lines.exhaustive(w, v), 1):
                counts[propagate(w, v, row[:5], row[5:10], row[-1])] += 1
                if i % 1000 == 0:
                    print(w, i, counts, flush=True)
            print(w, "independent all-real propagation", counts, flush=True)
            assert not counts[0]
