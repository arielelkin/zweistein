"""Independent partition, end-state, and vertex-union check for the reverse mirror."""
from itertools import product
import json
from pathlib import Path

from sage.all import QQ, SetPartitions, matrix

DIR = Path(__file__).resolve().parents[1] / 'certificates'
PENTAGON, HEPTAGON = '01234', '5678876'


def canonical_word(a, b):
    arrangements = []
    for native in (a, a[::-1]):
        for pivot in range(5):
            symbols = {}
            arrangements.append(''.join(str(symbols.setdefault(c, len(symbols)))
                                        for c in native[pivot:]+native[:pivot]+b))
    return min(arrangements)


def partitions(count):
    for partition in SetPartitions(9, count):
        entries = [None]*9
        for i, block in enumerate(partition):
            for j in block:
                entries[j-1] = str(i)
        a, b = entries[:5], entries[5:]
        if set(a) & set(b):
            yield canonical_word(a, b+b[2::-1])


def scripts(a, b, require_cross):
    actions = {symbol: set() for symbol in a+b}
    for phase, (word, names) in enumerate(((a, PENTAGON), (b, HEPTAGON))):
        for j, symbol in enumerate(word):
            k = (j+1) % len(word)
            before, after = (word[j-1], names[j]), (word[k], names[k])
            actions[symbol].add((before, after, phase))
            actions[symbol].add((after, before, phase))
    root_scripts = []
    for root, (word, names) in enumerate(((a, PENTAGON), (b, HEPTAGON))):
        chains = {(first, last, frozenset(), source != root)
                  for first, last, source in actions[word[0]]}
        for edge, angle in zip(word[1:], names[1:], strict=True):
            chains = {(first, following, found | {''.join(sorted(previous[1]+angle+start[1]))},
                       cross or source != root)
                      for first, previous, found, cross in chains
                      for start, following, source in actions[edge] if previous[0] == start[0]}
        root_scripts.append({found | {''.join(sorted(first[1]+last[1]+names[0]))}
                             for first, last, found, cross in chains
                             if first[0] == last[0] and (cross or not require_cross)})
    return product(*root_scripts)


def equations(stars):
    assignments = [(PENTAGON, 540), (HEPTAGON, 900)] + [(s, 360) for s in sorted(stars)]
    return matrix(QQ, [[word.count(str(k)) for k in range(9)] + [rhs]
                       for word, rhs in assignments])


def survivors(certificate):
    entries = certificate['entries']
    minimum = certificate['minimum_lengths']
    passes = set()
    for count in range(minimum, 9):
        words = set(partitions(count))
        assert len(words) == certificate['counts'][f'palettes_{count}']
        for w in words:
            covered_by = [equations(row['stars']) for row in entries if ''.join(row['words']) == w]
            for a, b in scripts(w[:5], w[5:], minimum == 5):
                system = equations(a | b).echelon_form()
                if 9 in system.pivots():
                    continue
                if any(sum(v != 0 for v in row[:-1]) == 1 and not 90 < row[-1] < 180
                       for row in system):
                    continue
                assert any(system.stack(c).rank() == system.rank() for c in covered_by)
                passes.add(w)
    assert passes == {''.join(row['words']) for row in entries}


def verify_surface(entry):
    a, b = entry['words']
    slots = [a if sign == 1 else a[::-1] for sign in entry['hands']] + [b, b]
    angles = [PENTAGON if sign == 1 else PENTAGON[0]+PENTAGON[:0:-1]
              for sign in entry['hands']] + [HEPTAGON, HEPTAGON]
    parent = {(t, j): (t, j) for t, w in enumerate(slots) for j in range(len(w))}
    adjacent = {(t, t) for t in range(4)}

    def root(v):
        while v != parent[v]:
            v = parent[v]
        return v

    for t, seams in enumerate(entry['partners']):
        assert len(seams) == len(slots[t])
        for j, (u, k) in enumerate(seams):
            assert (t, j) != (u, k) and entry['partners'][u][k] == [t, j]
            assert slots[t][j] == slots[u][k]
            parent[root((t, j))] = root((u, (k+1) % len(slots[u])))
            parent[root((u, k))] = root((t, (j+1) % len(slots[t])))
            adjacent.add((t, u))
    reachable = {0}
    for _ in range(3):
        reachable = {b for a, b in adjacent if a in reachable}
    assert reachable == set(range(4))
    groups = {r: [] for r in set(map(root, parent))}
    for t, j in parent:
        groups[root((t, j))].append(angles[t][j])
    assert all(len(triple) == 3 for triple in groups.values())
    assert len(groups) == 8
    system = equations(entry['stars'])
    assert system.stack(equations(''.join(sorted(v)) for v in groups.values())).rank() == system.rank()


if __name__ == '__main__':
    for filename in ('mirror-heptagon-sweep.json', 'mirror-heptagon-five-length-sweep.json'):
        doc = json.loads((DIR/filename).read_text())
        survivors(doc)
        count = 0
        for row in doc['entries']:
            if 'partners' in row:
                verify_surface(row)
                count += 1
            else:
                assert row['words'] == ['00123', '0422240']
                assert row['stars'] == ['005', '166', '225', '338', '448', '778', '888']
        assert count == doc['counts']['four_face_tori']
        print(doc['minimum_lengths'], 'minimum lengths;', count, 'flat quotients independently checked')
