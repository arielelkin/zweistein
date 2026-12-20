"""Direct integer checks for the five-piece heptagon construction."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import sys

# A pair (X,Y) represents (X + i sqrt(3) Y) / 200 as a point.
V = [(0, 0), (-123, -41), (-23, -141), (377, -141),
     (477, -41), (600, -82), (723, -41), (623, 59),
     (423, 59), (423, 141), (300, 182), (200, 82),
     (0, 82), (73, -141), (527, 59), (123, -41), (248, 34)]
P1 = (0, 1, 2, 13, 15)
P2 = (4, 5, 6, 7, 14)
P3 = (16, 8, 9, 10, 11)
P4 = (11, 12, 0, 15, 16)
Q = (15, 13, 3, 4, 14, 8, 16)
FACES = (P1, P2, P3, P4, Q)
OUTER = (0, 1, 2, 13, 3, 4, 5, 6, 7, 14, 8, 9, 10, 11, 12)
LETTERS = dict(A=(30, 1), U=(120, 0), R=(90, 0), B=(180, -1),
               C=(300, -2), D=(0, 1), E=(240, -1), F=(0, 2))
# Squared lengths multiplied by 200^2.
LEN2 = dict(b=3 * 82**2, x=96**2, s=104**2, r=13 * 50**2,
            u=200**2, y=304**2)


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def dot(u, v):
    return u[0]*v[0] + 3*u[1]*v[1]


def mul(u, v):
    return u[0]*v[0] - 3*u[1]*v[1], u[0]*v[1] + u[1]*v[0]


def ray(degrees, t=0):
    """Positive multiple of the ray at degrees + t times arctan(2 sqrt(3))."""
    assert degrees % 30 == 0
    z = (1, 0)
    for _ in range((degrees // 30) % 12):
        z = mul(z, (3, 1))
    for _ in range(abs(t)):
        z = mul(z, (1, 2 if t > 0 else -2))
    return z


def check_ray(v, degrees, t=0):
    expected = ray(degrees, t)
    assert det(v, expected) == 0 and dot(v, expected) > 0


def step(i, j):
    return V[j][0]-V[i][0], V[j][1]-V[i][1]


def length2(i, j):
    v = step(i, j)
    return dot(v, v)


def edges(f):
    return list(zip(f, f[1:]+f[:1]))


def area2(f):
    return sum(det(V[i], V[j]) for i, j in edges(f))


def piece(f, letters, lengths):
    assert len(f) == len(letters) == len(lengths)
    for index, (i, j) in enumerate(edges(f)):
        assert all(det(step(i, j), step(i, k)) > 0 for k in f if k not in (i, j))
        assert length2(i, j) == LEN2[lengths[index]]
        u, v = step(i, j), step(i, f[index-1])
        check_ray((dot(u, v), det(u, v)), *LETTERS[letters[index]])


def separated(a, b, c, d):
    return det(step(a, b), step(a, c)) * det(step(a, b), step(a, d)) > 0


def parent():
    h = tuple(range(13))
    assert area2(h) > 0
    for (a, b), (c, d) in combinations(edges(h), 2):
        if len({a, b, c, d}) < 4:
            continue
        boxed = any(max(V[a][i], V[b][i]) < min(V[c][i], V[d][i])
                    or max(V[c][i], V[d][i]) < min(V[a][i], V[b][i])
                    for i in (0, 1))
        assert boxed or separated(a, b, c, d) or separated(c, d, a, b)
    for (a, b), heading in zip(edges(h), (-5, -2, 0, 2, -1, 1, 4, 6, 3, 5, -4, 6, -3),
                               strict=True):
        check_ray(step(a, b), 30*heading)
        assert length2(a, b) == (LEN2['b'] if heading % 2 else 4*LEN2['u']
                                 if a == 2 else LEN2['u'])
    for a, b, c in ((2, 13, 3), (7, 14, 8)):
        assert det(step(a, b), step(b, c)) == 0 and dot(step(a, b), step(b, c)) > 0
    tally = Counter(e for f in FACES for e in edges(f))
    assert tally - Counter((b, a) for a, b in tally.elements()) == Counter(edges(OUTER))
    assert sum(map(area2, FACES)) == area2(h)
    for p in (P1, P2, P3, P4):
        assert len(set(edges(p)) & {(b, a) for a, b in edges(Q)}) == 1
        assert all(length2(a, b) == LEN2['r'] for a, b in edges(p) if (b, a) in edges(Q))


def stars():
    result = {180: [], 360: []}
    sizes = Counter()
    for n in range(2, 6):
        for letters in combinations_with_replacement(sorted(LETTERS), n):
            sizes[n] += 1
            base, coeff = map(sum, zip(*(LETTERS[z] for z in letters)))
            if coeff == 0 and base in result:
                result[base].append(''.join(letters))
    assert dict(sizes) == {2: 36, 3: 120, 4: 330, 5: 792}
    expected = {180: ['BD', 'RR'], 360: ['AAC', 'ARE', 'BBF', 'UUU', 'UDE',
                                        'BBDD', 'BRRD', 'RRRR']}
    for v in expected:
        assert sorted(result[v]) == sorted(''.join(sorted(s)) for s in expected[v])
    return expected


def main():
    assert LEN2['x'] < LEN2['s'] < LEN2['b'] < LEN2['r'] < 4*LEN2['x'] < LEN2['u'] < LEN2['y']
    piece(P2, 'AURUB', 'bbuxr')
    piece(P1, 'URUBA', 'buxrb')
    piece(P3, 'BAURU', 'rbbux')
    piece(P4, 'URUAB', 'ubbrx')
    piece(Q, 'CDUEDEF', 'ryursrr')
    for f, perm in ((P1, (1, 2, 3, 4, 0)), (P3, (4, 0, 1, 2, 3)),
                    (P4, (3, 2, 1, 0, 4))):
        assert all(length2(f[i], f[j]) == length2(P2[perm[i]], P2[perm[j]])
                   for i, j in combinations(range(5), 2))
    parent()
    data = dict(id='switch-heptagon', coordinates='(X/200, Y*sqrt(3)/200)',
                points=V, parent=tuple(range(13)), pieces=FACES,
                kinds=(0, 0, 0, 0, 1), letters=LETTERS, stars=stars())
    path = Path(__file__).resolve().parents[1]/'certificates/switch-heptagon.json'
    if sys.argv[1:] == ['--write']:
        path.write_text(json.dumps(data, indent=2)+'\n')
    assert json.loads(path.read_text()) == json.loads(json.dumps(data))
    print('Verified pentagon, heptagon, five-piece assembly, parent and 1,278 corner multisets.')


if __name__ == '__main__':
    main()
