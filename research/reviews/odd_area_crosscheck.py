"""Recompute the odd-area example by signed image areas and polarization."""
from itertools import product

from sage.all import AA, CyclotomicField, QQ, QQbar, matrix, vector

F = CyclotomicField(24)
u = F.gen()
i = u**6
real = F.hom([QQbar.zeta(24)])
assert i**2 == -1
angles = ((105, 105, 105, 105, 120), (150, 150, 120, 120, 120, 120, 120))
slots = ((0, 1, 2, 3, 4), (1, 3, 0, 5, 0, 6, 4))


def re(z):
    return (z + z.conjugate()) / 2


def im(z):
    return (z - z.conjugate()) / (2*i)


def edges(k, lengths, species):
    heading = F.one()
    result = []
    word = angles[species]
    for j, slot in enumerate(slots[species]):
        result.append((heading**k, lengths[slot]))
        heading *= u**((180-word[(j+1) % len(word)]) // 15)
    assert heading == 1
    return result


def basis(k, fixed):
    def residual(lengths):
        v = []
        for species in (0, 1):
            z = sum(a*b for a, b in edges(k, lengths, species))
            v.extend((re(z), im(z)))
        return v + [lengths[j] for j in fixed]

    m = matrix([residual(x) for x in matrix.identity(F, 7)])
    assert m.det() != 0
    return m.inverse()[4:]


def area(k, lengths, species, reverse):
    # Reflect the unit vectors only, then traverse the reflected tile positively.
    path = edges(k, lengths, species)
    if reverse:
        path = [(-a.conjugate(), b) for a, b in reversed(path)]
    z, twice = F.zero(), F.zero()
    for unit, length in path:
        w = z + unit*length
        twice += im(w*z.conjugate())
        z = w
    assert z == 0
    return twice * 2  # four times area


def form(k, w, s, t):
    def value(x):
        lengths = x*w
        return sum(((1+hand)*area(k, lengths, species, False) +
                    (1-hand)*area(k, lengths, species, True))/2
                   for species, hand in enumerate((s, t)))

    e = matrix.identity(F, 3)
    m = matrix.diagonal([value(x) for x in e])
    for a, b in ((0, 1), (0, 2), (1, 2)):
        r = value(e[a] + e[b]) - m[a, a] - m[b, b]
        y = value(e[a] + i*e[b]) - m[a, a] - m[b, b]
        m[a, b] = (r - i*y)/2
        m[b, a] = m[a, b].conjugate()
    return m


def endpoints(species):
    # Directly enumerate the endpoint choices visible in each length class.
    options = {j: set() for j in range(7)}
    for w, labels in zip(angles, slots, strict=True):
        for j, label in enumerate(labels):
            x, y = w[j], w[(j+1) % len(w)]
            options[label].update(((x, y), (y, x)))
    return {poses for poses in product(*(options[j] for j in slots[species]))
            if all(poses[j-1][1] + x + poses[j][0] == 360
                   for j, x in enumerate(angles[species]))}


def main():
    lens = vector(F, [10, 11, 13]) * basis(1, [1, 4, 5])/10
    assert len(set(lens)) == 7 and all(AA(real(x)) > 0 for x in lens)
    assert [len(endpoints(t)) for t in (0, 1)] == [1, 1]
    for species in (0, 1):
        assert AA(real(area(1, lens, species, False))) > 0
        # The headings rotate strictly through one complete turn.
        assert sum(180-x for x in angles[species]) == 360
        assert all(90 < x < 180 for x in angles[species])

    rows = []
    for k in (1, 5, 7, 11):
        w = basis(k, [0, 1, 2])
        h = form(k, w, 0, 0)
        if k == 1:
            val = h[1, 2]**2 - h[1, 1]*h[2, 2]
            assert AA(real(val)) == ((9*AA(2).sqrt()+7*AA(6).sqrt())/6)**2
            assert h[1, 1]
        d = h.det()
        assert d != 0
        a, b, both = (d - form(k, w, s, t).det() for s, t in ((1, 0), (0, 1), (1, 1)))
        rows.append((a, both-a-b, b, d))
    det = matrix(rows).det()
    assert det == -QQ(188416)/27
    print("Signed-area cross-check", det)


if __name__ == "__main__":
    main()
