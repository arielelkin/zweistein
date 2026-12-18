"""Variable junctions at the physical seams of multiplying rows."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

START = Q(12, 11)
OFFSETS = ((0, 0), (1, 0), (1, 1), (0, 1))
ART = Path(__file__).resolve().parents[1] / "figures/multiplier-junctions.svg"


def advance(alpha, numerator=2):
    return alpha * (2 if alpha < Q(3, numerator) else Q(numerator, 3))


def sample(numerator):
    alpha = START
    labels = {}
    for j in range(70):
        beta = advance(alpha, numerator)
        n, m = (beta / alpha).as_integer_ratio()
        f = {i: (i * alpha).__floor__() for i in range(-40, 41)}
        g = {i: (i * beta).__floor__() for i in range(-40, 41)}
        c = {i: n * f[i] - m * g[i] for i in f}
        for i in range(-40, 40):
            a, b = f[i+1] - f[i], g[i+1] - g[i]
            assert n*a + c[i] == m*b + c[i+1]
            labels[i,j] = n, m, a, b, c[i], c[i+1]
        alpha = beta
    return labels


def corners(labels):
    return {(i, j): tuple(labels[i+u,j+v] for u,v in OFFSETS)
            for i,j in labels if (i+1,j+1) in labels}


def face(flags, i=0, j=0):
    poly = []
    for split,(u,v),ends in zip(flags, OFFSETS, ((-1,1), (-1,), (1,-1), (1,))):
        for d in (ends if split else (0,)):
            poly.append((10*(i+u)+d, 10*(j+v)-d))
    return poly


def signature(poly):
    def row(p):
        return tuple((a-c)**2 + (b-d)**2 for a,b in p for c,d in p)
    return min(row(q[i:]+q[:i]) for q in (poly, poly[::-1]) for i in range(len(poly)))


def check_geometry(labels):
    bits = {p: int(t[2] != 3) for p,t in labels.items()}
    blocks = corners(bits)
    assert len(blocks) == 79*69
    assert set(blocks.values()) == {w for w in product((0,1), repeat=4)
                                    if all(w[:2]) or all(w[2:])}
    classes = {}
    for w, count in sorted(Counter(blocks.values()).items()):
        p = face(w)
        for (a,b), (c,d) in zip(p,p[1:]+p[:1]):
            for x,y in p:
                if (x,y) not in ((a,b),(c,d)):
                    assert (c-a)*(y-b) > (d-b)*(x-a)
        k = signature(p)
        print(''.join(map(str,w)), count, classes.setdefault(k, len(classes)), p)
    assert len(classes) == 4
    directed = Counter()
    for (i,j),w in blocks.items():
        p = face(w,i,j)
        directed.update(zip(p,p[1:]+p[:1]))
    assert set(directed.values()) == {1}
    for (a,b),(c,d) in directed:
        if -389 <= a <= 379 and 11 <= b <= 679:
            assert ((c,d),(a,b)) in directed
    return bits, classes


def sweep(labels):
    """Prune as soon as a complete word gives an omission."""
    words = sorted(set(corners(labels).values()))
    # Place high-frequency symbols early. No symmetry reduction.
    order = [t for t,_ in Counter(t for w in words for t in w).most_common()]
    n = len(order)
    ready = [[] for _ in order]
    for w in words:
        seq = tuple(order.index(t) for t in w)
        ready[max(seq)].append(seq)

    result = Counter()
    val = [None]*n
    def visit(k):
        if k == n:
            patterns = {tuple(val[t] for t in w) for group in ready for w in group}
            assert any(a == b and c == d and (c,c,a,a) in patterns for a,b,c,d in patterns)
            result['bands'] += 1
            return
        for sign in (-1,0,1):
            val[k] = sign
            for i,j,l,r in ready[k]:
                a,b,c,d = val[i],val[j],val[l],val[r]
                if a == b == c == d or (a != 1 and b != -1 and c != 1 and d != -1):
                    result['single'] += 3**(n-k-1)
                    break
            else:
                visit(k+1)
    visit(0)
    assert sum(result.values()) == 3**n
    print(n, len(words), dict(result))


def svg(bits, classes):
    colors = ('#d88158','#f7c788','#97cabe','#347d85')
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="652" viewBox="0 0 1040 652">',
             '<rect width="1040" height="652" fill="#fcfaf5"/>',
             '<g font-family="sans-serif" fill="#173541">',
             '<text x="34" y="40" font-weight="bold" font-size="24">Multiplying rows · four convex shapes</text>',
             '<text x="34" y="68" font-size="16">A black dot replaces a diagonal at digit 3. The colors distinguish congruence classes.</text>']
    blocks = corners(bits)
    def draw(w,i,j,x,y,scale):
        p = face(w,i,j)
        points = ' '.join(f'{x+scale*a},{y-scale*b}' for a,b in p)
        color = colors[classes[signature(p)]]
        lines.append(f'<polygon fill="{color}" stroke="#173541" stroke-width="1.25" points="{points}"/>')
    for j in range(12):
        for i in range(17):
            draw(blocks[i,j],i,j,39,581,4)
    for j in range(1,12):
        for i in range(1,17):
            if bits[i,j] == 0:
                lines.append(f'<circle cx="{39+40*i}" cy="{581-40*j}" r="4" fill="#0c2032"/>')
    lines.append('<text x="762" y="125" font-size="19" font-weight="bold">Distinct shapes</text>')
    for k in range(4):
        w = next(w for w in blocks.values() if classes[signature(face(w))] == k)
        x,y = 766+130*(k%2),230+127*(k//2)
        draw(w,0,0,x,y,8)
        lines.append(f'<text x="{x}" y="{y+28}" font-size="15">{len(face(w))} sides</text>')
    lines.append('<text x="762" y="437" font-size="19" font-weight="bold">Periodic escape</text>')
    for j in range(2):
        for i in range(4):
            draw((1,1,1,1),i,j,766,572,5)
    lines += ['<text x="34" y="628" font-size="15">Diagnostic window · 17 columns by 12 rows, starting at index (0, 0). The hexagon at right tiles alone.</text>',
              '</g></svg>']
    return '\n'.join(lines)+'\n'


if __name__ == '__main__':
    data = sample(2)
    bits, classes = check_geometry(data)
    rendering = svg(bits, classes)
    if '--write' in sys.argv:
        ART.write_text(rendering)
    assert ART.read_text() == rendering
    sweep(data)
    sweep(sample(1))
