"""Enumerate length patterns of strictly obtuse pentagons and heptagons."""
from collections import Counter, defaultdict
from functools import lru_cache
import json
from pathlib import Path
import sys

from sage.all import QQ, matrix

from mirror_heptagon_reciprocal import prune, rings, requirements

TARGET = Path(__file__).resolve().parents[1] / 'certificates' / 'unrestricted-obtuse.json'
ANGLES = (tuple(range(5)), tuple(range(5, 12)))


def orbit(word):
    for sense in (word, word[::-1]):
        for i in range(len(sense)):
            yield sense[i:]+sense[:i]


def normalize(word, names=()):
    d = dict(enumerate(names))
    return tuple(d.setdefault(k, len(d)) for k in word)


def partitions(n, prefix=(), count=0):
    if n == 0:
        yield prefix
        return
    for j in range(count+1):
        yield from partitions(n-1, prefix+(j,), max(j+1, count))


def palettes(minimum=5):
    """Match canonical species patterns via all partial injections of B labels into A."""
    bs = sorted({min(normalize(w) for w in orbit(p)) for p in partitions(7)})
    for a in partitions(5):
        if min(normalize(w) for w in orbit(a)) != a:
            continue
        na = len(set(a))
        relabel = set()
        for u in orbit(a):
            if normalize(u) == a:
                inv = [u.index(j) for j in range(na)]
                relabel.add(tuple(a[i] for i in inv))
        for b in bs:
            nb = len(set(b))
            names = tuple(range(na))
            matchings = set()
            def visit(i, mapping, remaining, fresh):
                if i == nb:
                    if remaining != names and fresh >= minimum:
                        matched = tuple(mapping[j] for j in b)
                        matchings.add(min(normalize(w, perm) for perm in relabel for w in orbit(matched)))
                    return
                if fresh+nb-i < minimum:
                    return
                for j in remaining:
                    visit(i+1, mapping+(j,), tuple(k for k in remaining if k != j), fresh)
                visit(i+1, mapping+(fresh,), remaining, fresh+1)
            visit(0, (), names, na)
            for w in sorted(matchings):
                yield a, w


def count(words, host):
    """Count mixed crowns before generating any individual ones."""
    adj = defaultdict(list)
    for t, w in enumerate(words):
        for j, k in enumerate(w):
            a, b = w[j-1], w[(j+1) % len(w)]
            adj[k, a].append((b, t))
            adj[k, b].append((a, t))
    root = words[host]
    k = min(range(len(root)), key=lambda i: sum(w.count(root[i]) for w in words))
    order = root[k:]+root[:k]
    chains = Counter()
    for (edge, before), choices in adj.items():
        if edge == order[0]:
            for after, species in choices:
                chains[before, after, species != host] += 1
    for edge in order[1:]:
        new = Counter()
        for (start, end, mixed), n in chains.items():
            for after, species in adj[edge, end]:
                new[start, after, mixed or species != host] += n
        chains = new
    return sum(n for (start, end, mixed), n in chains.items() if start == end and mixed)


def mixed(h, ring):
    return any(t != h for t, j, s in ring)


def survivors(minimum, counts):
    for words in palettes(minimum):
        n = len(set(sum(words, ())))
        counts[n, 'palettes'] += 1
        a = count(words, 0)
        if not a:
            continue
        counts[n, 'a'] += 1
        b = count(words, 1)
        if not b:
            continue
        counts[n, 'b'] += 1
        counts[n, 'pairs'] += a*b
        crowns = [list(rings(words, h)) for h in range(2)]
        assert [sum(mixed(h, r) for r in c) for h, c in enumerate(crowns)] == [a, b]
        _, rings_kept = prune(words, crowns)
        ma, mb = ([r for r in c if mixed(h, r)] for h, c in enumerate(rings_kept))
        if not ma:
            assert not mb
            continue
        counts[n, 'reciprocal'] += 1
        counts[n, 'reciprocal_pairs'] += len(ma)*len(mb)
        yield words, rings_kept, ma, mb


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
    space = matrix(QQ, [[s.count(j) for j in range(12)] + [rhs] for s, rhs in rules]).row_space()
    echelon = space.basis_matrix()
    if 12 in echelon.pivots():
        return None
    if any(sum(x != 0 for x in row[:12]) == 1 and not 90 < row[-1] < 180 for row in echelon):
        return None
    return space


def face_data(words, hands):
    slots, corners = [], []
    for i, hand in enumerate(hands):
        t = i // (len(hands)//2)
        slots.append(words[t] if hand == 1 else words[t][::-1])
        corners.append(ANGLES[t] if hand == 1 else ANGLES[t][:1]+ANGLES[t][:0:-1])
    return slots, corners


def find_torus(words, space, hands, rings_kept):
    """Adapted from mirror_heptagon_sweep. Only checked successes are consequential."""
    slots, corners = face_data(words, hands)
    successor, previous, label, angle = {}, {}, {}, {}
    for face, face_slots in enumerate(slots):
        for j, k in enumerate(face_slots):
            successor[face, j] = face, (j+1) % len(face_slots)
            previous[successor[face, j]] = face, j
            label[face, j] = k
            angle[face, j] = corners[face][j]

    half = len(hands)//2
    adj = {(h, i):{r[i] for r in cr} for h, cr in enumerate(rings_kept) for i in range(len(words[h]))}
    def native(f, i):
        return f//half, i if hands[f]==1 else len(slots[f])-1-i
    options = {a:{b for b in label if a!=b and (*native(*b), -hands[a[0]]*hands[b[0]]) in adj[native(*a)]}
               for a in label}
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
            if b not in options[a] or b in partner:
                return False
            partner[a], partner[b] = b, a
            for a, b in ((a, b), (b, a)):
                c = successor[b]
                if c == a:
                    return False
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
        used = {p[0] for p in partner} or {0}
        a = min((p for p in free if p[0] in used), key=lambda d: (len(options[d] - partner.keys()), d), default=None)
        if a is None:
            return None
        seen = set()
        for b in sorted(options[a] - partner.keys()):
            typ = (b[0]//half, hands[b[0]], b[1])
            if b[0] not in used:
                if typ in seen:
                    continue
                seen.add(typ)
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



def adjacent(words, a, b):
    index = defaultdict(set)
    for r in b:
        for i in range(len(r)):
            if r[i][0] == 0:
                index[tuple(sorted(((j, r[j]) for j in (i, (i+1)%7, (i-1)%7))))].add(r)
    for r in a:
        i = next(i for i, x in enumerate(r) if x[0] == 1)
        for s in sorted(index[requirements(words, 0, r, i)[1]]):
            yield r, s


def spaces(words, a, b, counts):
    systems = {}
    n = len(set(sum(words, ())))
    for r, s in adjacent(words, a, b):
        counts[n, 'adjacent'] += 1
        stars = corner_sets(words, 0, r) | corner_sets(words, 1, s)
        space = equation(stars)
        if space is not None:
            systems.setdefault(space, stars)
    counts[n, 'fixed_filter'] += len(systems)
    listed = []
    for space in sorted(systems, key=lambda w: w.dimension()):
        if not any(w.is_subspace(space) for w in listed):
            listed.append(space)
            yield space, systems[space]


def witness(words, space, stars, rings_kept):
    row = {'words':[''.join('0123456789ab'[k] for k in w) for w in words],
           'stars':[''.join('0123456789ab'[k] for k in s) for s in sorted(stars)],
           'angle_dimension':int(12-space.dimension())}
    @lru_cache(maxsize=None)
    def fits(star):
        eq = equation(frozenset((star,)))
        return eq is not None and eq.is_subspace(space)
    rings_kept = prune(words,[[r for r in cr if all(map(fits, corner_sets(words, h, r)))] for h, cr in enumerate(rings_kept)])[1]
    if not any(mixed(0, r) for r in rings_kept[0]):
        row['refine'] = True
        return row
    patterns = [(1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, 1), (1, 1, 1, -1), (1, -1, 1, -1)]
    patterns += [(1,)*6, (1,)*3+(-1,)*3]
    for n in (4, 6):
        patterns += [((1,)*(n//2)+(-1,)*(n//2))*2, (1,)*(2*n), (1,)*n+(-1,)*n]
    for hands in patterns:
        partners = find_torus(words, space, hands, rings_kept)
        if partners:
            verify_torus(words, space, hands, partners)
            row.update(hands=list(hands), partners=partners)
            break
    return row


def bad_reflection(words, space):
    for h, w in enumerate(words):
        n = len(w)
        for t in range(n):
            if sum(w[j] != w[(t-j-1)%n] for j in range(n)) != 2:
                continue
            def same(i, j):
                return matrix(QQ,[[int(k==ANGLES[h][i])-int(k==ANGLES[h][j]) for k in range(13)]]).row(0) in space
            if all(same(i, (t-i)%n) for i in range(n)):
                return [h, t]


def check(words, rings_kept, space, stars, counts, seen):
    n = len(set(sum(words, ())))
    if space in seen:
        return
    seen.add(space)
    if bad_reflection(words, space):
        counts[n, 'reflection'] += 1
        return
    row = witness(words, space, stars, rings_kept)
    if 'partners' in row:
        counts[n, len(row['hands'])] += 1
        yield row
        return
    options = [[(r, corner_sets(words, h, r)) for r in cr] for h, cr in enumerate(rings_kept)]
    compatible = [[r for r, z in opt if equation(z | stars) is not None] for opt in options]
    kept = prune(words, compatible)[1]
    if not any(mixed(0, r) for r in kept[0]):
        counts[n, 'no_support'] += 1
        return
    if row.get('refine'):
        counts[n, 'subdivide'] += 1
        for h, cr in enumerate(kept):
            for r in cr:
                z = corner_sets(words, h, r) | stars
                candidate = equation(z)
                if candidate != space:
                    yield from check(words, kept, candidate, z, counts, seen)
    else:
        raise AssertionError(('unresolved space', row))



def run():
    counts = Counter()
    rows = []
    for words, rings_kept, ma, mb in survivors(5, counts):
        n = len(set(sum(words, ())))
        seen = set()
        for space, stars in spaces(words, ma, mb, counts):
            counts[n, 'maximal'] += 1
            rows.extend(check(words, rings_kept, space, stars, counts, seen))
    summary = {str(n): {str(k):v for (j, k), v in counts.items() if j == n} for n in range(5, 12)}
    return {'counts':summary, 'quotients':rows}


if __name__ == '__main__':
    data = run()
    if '--write' in sys.argv:
        rows = [json.dumps(row, separators=(',', ':')) for row in data['quotients']]
        TARGET.write_text('{"counts":' + json.dumps(data['counts']) +
                          ', "quotients":[\n' + ',\n'.join(rows) + '\n]}\n')
    assert data == json.loads(TARGET.read_text())
    print(json.dumps(data['counts'], indent=2))
    print(len(data['quotients']), 'checked periodic quotients')
