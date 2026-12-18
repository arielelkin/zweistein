"""Exact corona reduction and flat quotient search for a mirrored heptagon."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

from sage.all import QQ, matrix

from odd_area_coronas import rings

CERT = Path(__file__).resolve().parents[1] / 'certificates' / 'mirror-heptagon-sweep.json'
ANGLES = ((0, 1, 2, 3, 4), (5, 6, 7, 8, 8, 7, 6))


def canonical(a, b):
    options = []
    for sense in (a, a[::-1]):
        for j in range(len(sense)):
            labels = {}
            options.append(tuple(labels.setdefault(x, len(labels))
                                 for x in sense[j:] + sense[:j] + b))
    return min(options)


def palettes(minimum):
    def partitions(prefix, used):
        if used + 9 - len(prefix) < minimum:
            return
        if len(prefix) < 9:
            for k in range(used + 1):
                yield from partitions(prefix + (k,), max(used, k+1))
        elif set(prefix[:5]) & set(prefix[5:]):
            yield canonical(prefix[:5], tuple(prefix[5+j] for j in (0, 1, 2, 3, 2, 1, 0)))

    return sorted(set(partitions((), 0)))


def cross_rings(words, host):
    """Anchor at the first unlike neighbor to avoid enumerating uniform rings."""
    options = defaultdict(list)
    for t, w in enumerate(words):
        for j, label in enumerate(w):
            prev, nxt = w[j-1], w[(j+1) % len(w)]
            options[label].append((prev, nxt, (t, j, 1)))
            options[label].append((nxt, prev, (t, j, -1)))
    word = words[host]
    for anchor, label in enumerate(word):
        order = tuple((anchor+i) % len(word) for i in range(len(word)))

        def visit(first, last, chain):
            if len(chain) == len(word):
                if first == last:
                    yield chain[-anchor:] + chain[:-anchor] if anchor else chain
                return
            position = order[len(chain)]
            for a, b, record in options[word[position]]:
                if a == last and (position > anchor or record[0] == host):
                    yield from visit(first, b, chain + (record,))

        for a, b, record in options[label]:
            if record[0] != host:
                yield from visit(a, b, (record,))


def corner_sets(words, host, ring):
    stars = set()
    for index, center in enumerate(ANGLES[host]):
        p, j, sign_p = ring[index-1]
        q, k, sign_q = ring[index]
        end = ANGLES[p][(j + (sign_p == 1)) % len(words[p])]
        start = ANGLES[q][(k + (sign_q == -1)) % len(words[q])]
        stars.add(tuple(sorted((center, end, start))))
    return frozenset(stars)


@lru_cache(maxsize=16384)
def equation(stars):
    rules = [(ANGLES[0], 540), (ANGLES[1], 900)] + [(s, 360) for s in sorted(stars)]
    space = matrix(QQ, [[s.count(j) for j in range(9)] + [rhs] for s, rhs in rules]).row_space()
    echelon = space.basis_matrix()
    if 9 in echelon.pivots():
        return None
    if any(sum(x != 0 for x in row[:9]) == 1 and not 90 < row[-1] < 180 for row in echelon):
        return None
    return space


def face_data(words, hands):
    """Starts at vertex zero. Reverse the pentagon's order for hand −1."""
    kinds = [0]*len(hands) + [1]*len(hands)
    slots, corners = [], []
    for kind, hand in zip(kinds, tuple(hands) + (1,)*len(hands), strict=True):
        if hand == 1:
            slots.append(words[kind])
            corners.append(ANGLES[kind])
        else:
            slots.append(words[kind][::-1])
            corners.append((ANGLES[kind][0],) + ANGLES[kind][:0:-1])
    return slots, corners


def find_torus(words, space, hands):
    slots, corners = face_data(words, hands)
    successor, previous, label, angle = {}, {}, {}, {}
    for face, face_slots in enumerate(slots):
        for j, k in enumerate(face_slots):
            successor[face, j] = face, (j+1) % len(face_slots)
            previous[successor[face, j]] = face, j
            label[face, j] = k
            angle[face, j] = corners[face][j]

    @lru_cache(maxsize=None)
    def allowed(star):
        eq = equation(frozenset((star,)))
        return eq is not None and eq.is_subspace(space)

    def fill(partner, pending):
        while pending:
            a, b = pending.pop()
            if a in partner:
                if partner[a] != b:
                    return False
                continue
            if a == b or b in partner or label[a] != label[b]:
                return False
            partner[a], partner[b] = b, a
            for a, b in ((a, b), (b, a)):
                c = successor[b]
                if c in partner:
                    d = successor[partner[c]]
                    if not allowed(tuple(sorted((angle[a], angle[c], angle[d])))):
                        return False
                    pending.append((d, previous[a]))
                if previous[a] in partner:
                    d = partner[previous[a]]
                    if not allowed(tuple(sorted((angle[d], angle[a], angle[c])))):
                        return False
                    pending.append((c, previous[d]))
        return True

    def search(partner):
        free = sorted(set(label) - set(partner))
        if not free:
            connected = {0}
            while True:
                expanded = connected | {q[0] for p, q in partner.items() if p[0] in connected}
                if expanded == connected:
                    break
                connected = expanded
            if len(connected) == len(slots):
                return partner
            return None
        counts = Counter(label[d] for d in free)
        a = min(free, key=lambda d: (counts[label[d]], d))
        for b in free:
            candidate = dict(partner)
            if fill(candidate, [(a, b)]):
                result = search(candidate)
                if result is not None:
                    return result
        return None

    result = search({})
    if result is not None:
        return [[list(result[t, j]) for j in range(len(w))] for t, w in enumerate(slots)]
    return None


def verify_torus(words, space, hands, partners):
    slots, corners = face_data(words, hands)
    pairing = {(t, j): tuple(p) for t, row in enumerate(partners) for j, p in enumerate(row)}
    assert set(pairing) == {(t, j) for t, w in enumerate(slots) for j in range(len(w))}
    for (a, j), (b, k) in pairing.items():
        assert (a, j) != (b, k) and pairing[b, k] == (a, j)
        assert slots[a][j] == slots[b][k]
    seen = {0}
    for _ in slots:
        seen.update(b for (a, _), (b, _) in pairing.items() if a in seen)
    assert len(seen) == len(slots)
    rotate = {p: (t, (j+1) % len(slots[t])) for p, (t, j) in pairing.items()}
    for a in rotate:
        b, c = rotate[a], rotate[rotate[a]]
        assert len({a, b, c}) == 3 and rotate[c] == a
        star = tuple(sorted(corners[t][j] for t, j in (a, b, c)))
        assert equation(frozenset((star,))).is_subspace(space)


def sweep(minimum):
    counts = Counter()
    entries = []
    for palette in palettes(minimum):
        words = palette[:5], palette[5:]
        count = len(set(palette))
        counts[f'palettes_{count}'] += 1
        generator = rings if minimum == 6 else cross_rings
        numerators, stars = [], []
        for h in (0, 1):
            n = 0
            sets = set()
            for ring in generator(words, h):
                sets.add(corner_sets(words, h, ring))
                n += 1
            if not n:
                break
            numerators.append(n)
            stars.append(sorted(sets, key=lambda s: sorted(s)))
        if len(stars) != 2:
            continue
        counts['both_rings'] += 1
        counts['indexed_ring_pairs'] += numerators[0]*numerators[1]
        systems = {}
        for a, b in product(*stars):
            counts['star_set_pairs'] += 1
            space = equation(a | b)
            if space is not None:
                systems.setdefault(space, a | b)
        counts['passing_fixed_angles'] += len(systems)
        for space, stars_union in systems.items():
            if any(other != space and other.is_subspace(space) for other in systems):
                continue
            counts['maximal_spaces'] += 1
            row = {'words': [''.join(map(str, w)) for w in words],
                   'stars': [''.join(map(str, s)) for s in sorted(stars_union)],
                   'angle_dimension': int(9 - space.dimension())}
            for hands in ((1, 1), (1, -1)):
                partners = find_torus(words, space, hands)
                if partners is not None:
                    verify_torus(words, space, hands, partners)
                    row.update(hands=list(hands), partners=partners)
                    counts['four_face_tori'] += 1
                    break
            entries.append(row)
    return {'minimum_lengths': minimum, 'counts': dict(sorted(counts.items())), 'entries': entries}


if __name__ == '__main__':
    minimum = 5 if '--five' in sys.argv else 6
    target = CERT.with_name('mirror-heptagon-five-length-sweep.json') if minimum == 5 else CERT
    data = sweep(minimum)
    if '--write' in sys.argv:
        target.write_text(json.dumps(data, indent=2) + '\n')
    assert data == json.loads(target.read_text())
    print(data['counts'])
