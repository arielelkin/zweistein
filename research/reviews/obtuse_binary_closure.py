"""Independent 13-variable Arb contraction proof for two side involutions."""
import json
from base64 import b64decode
from pathlib import Path
from sage.all import QQ, RealBallField, matrix, vector, identity_matrix

B = RealBallField(160)
DATA = Path(__file__).resolve().parents[1] / 'certificates/obtuse-binary-axis.jsonl'
CASES = {
    7: (['00101', '0010111'], 'LTIpNwc5',
        [4683693824300554, 3377400034440946, 4989163118008066, 5163483625730265]),
    45: (['00001', '0001011'], 'LDM4BkM9',
         [2687103570636353, 5084283239973502, 3172618843842728, 5251709548824921]),
}


def constraints(index, words, prefix):
    row, = [r for r in map(json.loads, DATA.read_text().splitlines()) if r['index'] == index]
    assert row['words'] == words
    code, = [c for c in row['quotients'] if c.split('.')[1].startswith(prefix)]
    hands, raw = code.split('.')
    mate = b64decode(raw, validate=True)
    assert len(hands) == 16 and len(mate) == 96 and set(hands) == set('+-')
    vertices, labels, pred, owner = [], [], [], []
    for face, sign in enumerate(hands):
        w = words[face // 8]
        start, n = len(vertices), len(w)
        order = list(range(n))
        if sign == '-':
            order[1:] = reversed(order[1:])
            w = w[::-1]
        vertices += [k + (5 if face >= 8 else 0) for k in order]
        labels.extend(w)
        pred.extend(start + (k-1) % n for k in range(n))
        owner.extend([face]*n)
    reached = {0}
    for _ in hands:
        for i, j in enumerate(mate):
            assert i != j and mate[j] == i and labels[i] == labels[j]
            if owner[i] in reached:
                reached.add(owner[j])
    assert len(reached) == 16
    equations = []

    def add(indices, value):
        equations.append([indices.count(k) for k in range(12)] + [value])

    add(range(5), 1)
    add(range(5, 12), 3)
    if index == 45:
        add([8], QQ(5214589329344661)/10**16)
    unseen = set(range(96))
    while unseen:
        start = i = min(unseen)
        link = []
        while i in unseen:
            unseen.remove(i)
            link.append(vertices[i])
            i = mate[pred[i]]
        assert i == start and len(link) == 3
        add(link, 1)
    M = matrix(QQ, equations)
    assert M.rank() == M[:, :12].rank() == 9
    return M.matrix_from_rows(M.transpose().pivots())


def evaluate(words, linear, z):
    # Work in the full coordinate space. Each edge k contributes to all
    # angle derivatives indexed 1 through k inclusive on the same polygon.
    values = [sum(B(row[i])*z[i] for i in range(12))-B(row[12]) for row in linear]
    rows = [[B(v) for v in row[:12]]+[B(0)] for row in linear]
    for offset, word in zip((0, 5), words):
        edges = []
        for k, label in enumerate(word):
            t = (k-sum(z[offset+1:offset+k+1]))*(B.pi()/2)
            length = z[-1] if label == '1' else 1-z[-1]
            edges.append((t.cos(), t.sin(), length, 1 if label == '1' else -1))
        for axis in (0, 1):
            values.append(sum(e[axis]*e[2] for e in edges))
            derivative = [B(0)]*13
            for k in range(1, len(word)):
                derivative[offset+k] = ((1-2*axis)*B.pi()/2 *
                                        sum(e[1-axis]*e[2] for e in edges[k:]))
            derivative[-1] = sum(e[axis]*e[3] for e in edges)
            rows.append(derivative)
    return vector(B, values), matrix(B, rows)


def verify(index, words, prefix, digits):
    linear = constraints(index, words, prefix)
    yz = vector(QQ, digits)/10**16
    first = linear[:, :9].solve_right(linear.column(12)-linear[:, 9:12]*yz[:3])
    center = [B(v) for v in list(first)+list(yz)]
    radius = QQ(1)/10**8
    assert all(sum(map(abs, row)) <= 100 for row in
               linear[:, :9].solve_right(linear[:, 9:12]))
    box = [v.add_error(B(radius)) for v in center]
    assert all(0 < v < 1 for v in box) and box[-1] > B(1)/2
    f, j = evaluate(words, linear, center)
    _, whole = evaluate(words, linear, box)
    a = matrix(QQ, 13, [v.mid().exact_rational() for v in j.list()]).inverse().change_ring(B)
    assert all(abs(v) < B(1)/10**13 for v in a*f)
    assert all(sum(map(abs, row)) < B(1)/1000 for row in identity_matrix(B, 13)-a*whole)
    if index == 45:
        rigidity(words, prefix, box)
    print(index, 'verified')



def rigidity(words, prefix, box):
    # All four signed polygons traversed counterclockwise, corner zero fixed.
    lengths = [w for word in words for w in (word, word[::-1])]
    angles = [box[:5], box[:1]+box[1:5][::-1], box[5:12], box[5:6]+box[6:12][::-1]]
    for a in angles:
        assert all(0 not in a[j]-a[k] for j in range(len(a)) for k in range(j))
    sides = [(t, k) for t, w in enumerate(lengths) for k in range(len(w))]

    def turn(side, d):
        t, k = side
        return t, (k+d) % len(lengths[t])

    def joins(h, j, prev, curr):
        t, k = prev
        u, l = turn(curr, 1)
        return (lengths[t][k-1] == lengths[u][l] and
                1 in angles[h][j]+angles[t][k]+angles[u][l])

    states = set()
    for h, w in enumerate(lengths):
        paths = [()]
        for j, label in enumerate(w):
            paths = [p+(s,) for p in paths for s in sides
                     if lengths[s[0]][s[1]] == label and (not p or joins(h,j,p[-1],s))]
        states.update((h,p) for p in paths if joins(h,0,p[-1],p[0]))

    def candidates(h, p, j):
        t, k = p[j]
        return [(u,q) for u,q in states if t == u and q[k] == (h,j)
                and q[k-1] == turn(p[(j+1)%len(p)], 1)
                and q[(k+1)%len(q)] == turn(p[j-1], -1)]

    while True:
        keep = {(h,p) for h,p in states if all(candidates(h,p,j) for j in range(len(p)))}
        if keep == states:
            break
        states = keep
    assert len(states) == 8
    for h,p in states:
        assert all(len(candidates(h,p,j)) == 1 for j in range(len(p)))

    row, = [r for r in map(json.loads, DATA.read_text().splitlines()) if r['index'] == 45]
    code, = [c for c in row['quotients'] if c.split('.')[1].startswith(prefix)]
    hands, raw = code.split('.')
    mate = b64decode(raw)
    types = [2*(i//8)+int(sign == '-') for i,sign in enumerate(hands)]
    darts = [(i,j) for i,h in enumerate(types) for j in range(len(lengths[h]))]
    heading = {0:B(0)}
    rings = [[] for _ in types]
    for a,(i,j) in enumerate(darts):
        t,k = darts[mate[a]]
        rings[i].append((types[t],k))
    # Headings in quarter turns, measured from each signed side zero.
    def delta(i,j):
        return sum(1-x for x in angles[types[i]][1:j+1])
    for _ in types:
        for a,(i,j) in enumerate(darts):
            t,k = darts[mate[a]]
            if i in heading and t not in heading:
                heading[t] = heading[i]+delta(i,j)+2-delta(t,k)
    for h,p in states:
        a,b = [heading[i] for i,t in enumerate(types) if t == h and tuple(rings[i]) == p]
        assert ((a-b)*B.pi()/2).cos() < 0

if __name__ == '__main__':
    assert __debug__
    for key, case in CASES.items():
        verify(key, *case)
