"""Finite spoke equations for Penrose triangle/quadrilateral recomposition.

Labels a=0,1,2,3 stand for two pentagon classes and their mirrors a^1.
A unique choice of triangular ear per class is required up to symmetry.
See penrose-spoke-transfer.md for the precise scope and derivation.
"""
from collections import Counter
from itertools import product


def triangle_patterns():
    # A block contains (label, exponent shift) with Z_label=Z_base*w**(-shift)
    # for w=e^(i*pi/5). Separate blocks need not have distinct radii.
    single = lambda *xs: tuple(((x, 0),) for x in xs)
    yield "generic", single(0, 1, 2, 3)
    yield "one isosceles", (((0, 0), (1, 0)),) + single(2, 3)
    yield "two isosceles", (((0, 0), (1, 0)), ((2, 0), (3, 0)))
    yield "same scalene", (((0, 0), (2, 0)), ((1, 0), (3, 0)))
    yield "same isosceles", (((0, 0), (1, 0), (2, 0), (3, 0)),)
    for k in (-3, -2, -1, 1, 2, 3):
        yield f"shared {k}", (((0, 0), (2, k)),) + single(1, 3)
        yield f"shared isosceles {k}", (((0, 0), (1, 0), (2, k)),) + single(3)


def row_patterns(blocks):
    # A row M[a][x] is m if L_a = w**m Z_x, else zero.
    # Require at least one match because every right endpoint uses the
    # row of the reflected label of the left endpoint.
    for block in blocks:
        for t in sorted({m - shift for x, shift in block for m in range(1, 5)}):
            row = [0]*4
            for x, shift in block:
                if 1 <= t+shift <= 4:
                    row[x] = t+shift
            yield tuple(row)


def rhomb_contacts(M):
    # a,b,c,d around one CCW rhomb with a,c long, b,d short.
    # For long state m, collect the possible labels on side a and on
    # side b. Rotation by pi sends (a,b) to (c,d).
    long = [set() for _ in range(5)]
    short = [set() for _ in range(5)]
    # For a fixed m the constraints decouple into the choices (a,d)
    # matching the opposite long c and (c,b) matching a.
    choices = {}
    for a, d in product(range(4), repeat=2):
        m = M[a][d]
        if m:
            for c in range(4):
                if M[c^1][d^1] == 5-m:
                    choices.setdefault((a, c, m), []).append(d)
    for (a, c, m), ds in choices.items():
        bs = choices.get((c, a, m))
        if bs:
            long[m].add(a)
            short[m].update(bs)
    if any(not long[m] for m in range(1, 5)):
        return None
    return {(m, n) for m in range(1, 5) for n in range(1, 5)
            if long[m] & short[n]}


CONTACTS = {(m, n) for m in range(1, 5) for n in range(1, 5) if m+n != 5}


def enumerate_patterns():
    for name, blocks in triangle_patterns():
        rows = list(row_patterns(blocks))
        counts = Counter()
        survivors = []
        for M in product(rows, repeat=4):
            counts["matrices"] += 1
            if len(set(x for row in M for x in row if x)) < 4:
                continue
            counts["angles"] += 1
            contacts = rhomb_contacts(M)
            if contacts is None:
                continue
            counts["rhombs"] += 1
            if CONTACTS <= contacts:
                survivors.append(M)
        yield name, counts, survivors


if __name__ == "__main__":
    for name, counts, survivors in enumerate_patterns():
        print(name, counts, len(survivors), survivors[:1])
