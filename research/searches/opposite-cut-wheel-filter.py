"""Check compatibility of complete seven-cell wheels in the hexagonal grid."""
from fractions import Fraction
from itertools import product


def wheel_domains(tiles):
    length = []
    tangent = []
    mixed = []
    for metric in tiles:
        w, h, u, v, s, t = map(Fraction, metric)
        sides = ((w-u)**2, (h-t)**2, s*s+t*t, (w-s)**2, (h-v)**2, u*u+v*v)
        corners = (v/u, None, s/t, t/s, None, u/v)
        for start, hand in product(range(6), (1, -1)):
            native_corners = [(start + hand*i) % 6 for i in range(6)]
            native_edges = [(i - (hand == -1)) % 6 for i in native_corners]
            length.append(tuple(sides[i] for i in native_edges))
            tangent.append(tuple(corners[i] for i in native_corners))
            mixed.append(tuple(i in (2, 5) for i in native_edges))

    states = range(len(length))
    wheels = set()
    for center in states:
        # Edges are numbered in CCW order. Neighbor e lies across edge e.
        choices = [[n for n in states if length[n][(e+3) % 6] == length[center][e]]
                   for e in range(6)]

        def compatible(e, left, right):
            # Vertex e adjoins edges e-1 and e of the central tile.
            if length[left][(e+1) % 6] != length[right][(e+4) % 6]:
                return False
            corners = (tangent[center][e], tangent[left][(e+2) % 6],
                       tangent[right][(e+4) % 6])
            obtuse = [value for value in corners if value is not None]
            return len(obtuse) == 2 and obtuse[0] * obtuse[1] == 1

        def extend(wheel):
            i = len(wheel)
            if i == 6:
                if compatible(0, wheel[-1], wheel[0]):
                    wheels.add((center,) + wheel)
                return
            for neighbor in choices[i]:
                if i == 0 or compatible(i, wheel[-1], neighbor):
                    extend(wheel + (neighbor,))

        extend(())
    directions = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
    offsets = ((0, 0),) + directions
    overlap = []
    for dx, dy in directions:
        left, right = zip(*[(i, j) for i, (x, y) in enumerate(offsets)
                            for j, (u, v) in enumerate(offsets)
                            if (x, y) == (dx+u, dy+v)])
        overlap.append((left, right))

    def signature(wheel, indices):
        return tuple(wheel[i] for i in indices)

    def counts():
        has_mixed = sum(any(mixed[wheel[0]][e] != mixed[n][(e+3) % 6]
                            for e, n in enumerate(wheel[1:]))
                        for wheel in wheels)
        return len(wheels), has_mixed

    history = [counts()]
    while wheels:
        supported = [{signature(wheel, right) for wheel in wheels}
                     for _, right in overlap]
        kept = {wheel for wheel in wheels
                if all(signature(wheel, left) in signatures
                       for (left, _), signatures in zip(overlap, supported))}
        if kept == wheels:
            break
        wheels = kept
        history.append(counts())
    return history


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metric", type=Fraction, nargs=12,
                        metavar="Q", help="W H u v s t for each tile")
    args = parser.parse_args()
    print(wheel_domains([args.metric[:6], args.metric[6:]]))
