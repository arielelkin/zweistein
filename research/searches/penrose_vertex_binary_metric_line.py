"""Exact metric gate for rational affine lines of native angles."""
from fractions import Fraction
from math import lcm

from sage.all import AA, QQbar, CyclotomicField, LaurentPolynomialRing, PolynomialRing

from penrose_vertex_binary_rank import escapes


def affine_angles(kernel):
    x, y = kernel
    j = next(i for i in range(10) if x[-1] * y[i] != y[-1] * x[i])
    det = x[-1] * y[j] - y[-1] * x[j]
    origin = (y[j] * x - x[j] * y) / det
    slope = (x[-1] * y - y[-1] * x) / det
    return tuple(tuple(Fraction(z) for z in vector[:-1]) for vector in (origin, slope))


def angle_interval(origin, slope):
    lower, upper = Fraction(0), Fraction(1)
    for a, b in zip(origin, slope):
        if not b:
            if not 0 < a < 1:
                return None
            continue
        left, right = sorted((-a / b, (1 - a) / b))
        lower, upper = max(lower, left), min(upper, right)
        if lower >= upper:
            return None
    return lower, upper


def direction_sums(word, origin, slope, denominator, zeta, x):
    directions = [x.parent().zero(), x.parent().zero()]
    constant = variable = 0
    for i, label in enumerate(word):
        if i:
            constant += int(denominator * (1 - origin[i]))
            variable -= int(denominator * slope[i])
        directions[int(label)] += zeta ** constant * x ** variable
    return directions


def endpoint_exponential(t, denominator):
    return QQbar.zeta(2 * denominator * t.denominator) ** t.numerator


def metric_line(w, v, kernel):
    """Return a rejection reason or None if an affine line still allows closure."""
    origin, slope = affine_angles(kernel)
    interval = angle_interval(origin, slope)
    if interval is None:
        return "line angle bounds"

    denominator = lcm(*(coefficient.denominator for coefficient in origin + slope))
    field = CyclotomicField(2 * denominator)
    zeta = field.gen()
    ring = LaurentPolynomialRing(field, "x")
    x = ring.gen()
    a, b = direction_sums(w, origin[:5], slope[:5], denominator, zeta, x)
    c, d = direction_sums(v, origin[5:], slope[5:], denominator, zeta, x)

    def conjugate(polynomial):
        return sum(coefficient.conjugate() * x ** (-exponent)
                   for exponent, coefficient in polynomial.dict().items())

    polynomial_ring = PolynomialRing(field, "X")
    X = polynomial_ring.gen()
    common = polynomial_ring.zero()
    for equation in (a * conjugate(b) - conjugate(a) * b,
                     c * conjugate(d) - conjugate(c) * d,
                     a * d - c * b):
        if equation:
            offset = min(equation.dict())
            ordinary = sum(coefficient * X ** (exponent - offset)
                           for exponent, coefficient in equation.dict().items())
            common = common.gcd(ordinary)
            if common.degree() == 0:
                return "line closure polynomials"
    if not common:
        return None

    embed = field.hom([QQbar.zeta(2 * denominator)], QQbar)
    complex_ring = PolynomialRing(QQbar, "X")
    roots = complex_ring([embed(coefficient) for coefficient in common.list()]).roots(multiplicities=False)
    left, right = (endpoint_exponential(t, denominator) for t in interval)
    supplements = []
    for word, offset in ((w, 0), (v, 5)):
        for i, j in escapes(word):
            s = slope[offset + i] + slope[offset + j]
            r = 1 - origin[offset + i] - origin[offset + j]
            if not s:
                if not r:
                    return "line supplementary escape"
            elif interval[0] < r / s < interval[1]:
                supplements.append(endpoint_exponential(r / s, denominator))

    def evaluate(poly, root):
        return sum(embed(coefficient) * root ** exponent
                   for exponent, coefficient in poly.dict().items())

    for root in roots:
        if root * root.conjugate() != 1:
            continue
        if AA((root * left.conjugate()).imag()) <= 0 or AA((root * right.conjugate()).imag()) >= 0:
            continue
        if root in supplements:
            continue
        ratios = []
        rejected = False
        for A, B in ((a, b), (c, d)):
            u, t = evaluate(A, root), evaluate(B, root)
            if not t:
                if u:
                    rejected = True
                    break
            else:
                r = -u / t
                if r.imag() or AA(r.real()) <= 0 or r == 1:
                    rejected = True
                    break
                ratios.append(r)
        if not rejected and (len(ratios) < 2 or ratios[0] == ratios[1]):
            return None
    return "line closure roots"
