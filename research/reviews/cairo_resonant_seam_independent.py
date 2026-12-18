"""Check the exact Cairo contacts using cyclotomic directions and separation."""
from itertools import combinations

from sage.all import ComplexBallField, CyclotomicField, PolynomialRing, QQbar


K = CyclotomicField(240)
zeta = K.gen()
R = PolynomialRing(K, 'u')
E = R.quotient(R.gen()**5-2, 't')
t = E.gen()
balls = ComplexBallField(128)
zeta_ball = balls(QQbar.zeta(240))
t_ball = (balls(2).log()/5).exp()


def conjugate(v):
    return E([a.conjugate() for a in v.lift().list()])


def real(v):
    return (v+conjugate(v))/2


def imag(v):
    return (v-conjugate(v))/(2*unit(90))


def real_ball(v):
    assert conjugate(v) == v
    result = balls(0)
    for a in reversed(v.lift().list()):
        coefficient = balls(0)
        for b in reversed(a.list()):
            coefficient = coefficient*zeta_ball+b
        result = result*t_ball+coefficient
    return result.real()


def positive(v):
    return real_ball(v) > 0


def nonnegative(v):
    return not v or positive(v)


def polygon(lengths, directions):
    vertices = [E(0)]
    for angle, length in zip(directions, lengths):
        vertices.append(vertices[-1] + length*unit(angle))
    assert vertices[-1] == 0
    P = vertices[:-1]
    assert all(positive(cross(v-u, p-u)) for u, v in edges(P) for p in P if p not in (u, v))
    return P


def unit(degrees):
    multiples = int(2*degrees)
    assert multiples == 2*degrees and multiples % 15 == 0
    return E(zeta**(multiples//3))


def edges(P):
    return zip(P, P[1:] + P[:1])


def cross(u, v):
    return imag(conjugate(u)*v)


def separated(P, Q):
    for u, v in [*edges(P), *edges(Q)]:
        bounds = [cross(v-u, q-p) for p in P for q in Q]
        if all(map(nonnegative, bounds)) or all(nonnegative(-b) for b in bounds):
            return True
    return False


def pose(P, i, direction, reflect=False):
    vertices = [(p-P[i])*unit(-direction) for p in P]
    if reflect:
        vertices = list(map(conjugate, vertices))
    return vertices


def turn(P, i, angle):
    i %= len(P)
    outgoing = P[(i+1) % len(P)]-P[i]
    incoming = P[i]-P[i-1]
    product = outgoing*conjugate(unit(angle)*incoming)
    assert imag(product) == 0 and positive(real(product))


w = (12+E(zeta**48+zeta**-48)*2)/10
r = unit(30)+unit(-30)
x, y, z = E(1), 3-r*w, 2*r-2*w
L = 2*w
A = polygon([x, x, y, w, z], [0, 60, 120, 210, 270])
angles = [0, 90, 97.5, 127.5, 187.5, 217.5, 225, 240]
known = [L, 0, t/1000, w, w, t**2/1000, t**3/1000, 0]
v = sum(length*unit(angle) for length, angle in zip(known, angles))
ell = 2*real(v)
h = r*ell/2-imag(v)
lengths = known.copy()
lengths[1], lengths[-1] = h, ell
assert all(map(positive, lengths)) and len({x, y, w, z}) == 4
B = polygon(lengths, angles)
assert all(all(map(nonnegative, (real(p), L-real(p), imag(p)))) for p in B)
turn(B, 0, 120)
turn(B, 1, 90)
turn(B, 3, 30)
turn(B, 4, 60)
turn(B, 5, 30)

arms = [(0, 1, 0, False, x, x/2), (3, 2, 300, True, y, x/2),
        (3, 4, 210, False, w, z/2), (0, 4, 90, True, z, w/2)]
for i, j, direction, reflect, width, overhang in arms:
    turn(A, i, 90)
    turn(A, j, 60)
    P = pose(A, i, direction, reflect)
    assert P[i] == 0 and P[j] == width
    assert all(all(map(nonnegative, (imag(p), real(p), width+overhang-real(p)))) for p in P)
    assert any(real(p) == width+overhang for p in P) and positive(L-overhang)
    assert separated(P, [p+width for p in B])
    assert separated(B, [p+L for p in P])

H = pose(A, 4, 30)
assert H[3] == w and H[4] == 0
assert H[2]-H[3] == -y*unit(90)
assert all(all(map(nonnegative, (w-real(p), -imag(p)))) for p in H)
hosted = [B, H, [L-conjugate(p) for p in H]]
assert all(separated(P, Q) for P, Q in combinations(hosted, 2))
assert hosted[1][2] == hosted[2][2] and hosted[1][3] == hosted[2][3]

star = [[p-B[4] for p in B],
        [conjugate(p)*unit(307.5) for p in H],
        [p*unit(187.5) for p in H]]
assert all(separated(P, Q) for P, Q in combinations(star, 2))
assert star[0][3] == star[1][3] and star[0][5] == star[2][3]
assert star[1][0] == star[2][0] == z*unit(67.5)
turn(A, 4, 60)
print('Four exact bank boundary types and both local contact triples passed')
