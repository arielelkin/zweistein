"""Compulsory trivalent-ring filter using Python arbitrary integers."""
from functools import cache
from itertools import product


def ring_filter(thick, thin, projections):
    if not projections:
        return []
    bound = max(abs(value) for row in projections for value in row)
    # Reserve one guard bit above every possible nonnegative lane value.
    width = ((14 * bound).bit_length() + 8) // 8
    stride = 8 * width
    guard = 1 << (stride - 1)
    repeat = ((1 << (stride * len(projections))) - 1) // ((1 << stride) - 1)
    full = repeat * guard

    def pack(values):
        lanes = (value.to_bytes(width, "little") for value in values)
        return int.from_bytes(b"".join(lanes), "little")

    columns = [pack(row[i] + bound for row in projections) for i in range(10)]
    straight = pack(2 * (bound - row[-1]) for row in projections)

    @cache
    def support(indices):
        total = straight + sum(columns[i] for i in indices)
        target = (len(indices) + 2) * bound
        above = total + repeat * (guard - target)
        below = repeat * (guard + target) - total
        return full & above & below

    def side(corner, sense):
        return thick[(corner - (sense == -1)) % 5]

    @cache
    def seam(position, first, second):
        a, sign = first
        b, step = second
        a += sign * (position in (0, 2))
        if side(a, sign) != side(b, -step):
            return 0
        a += sign
        b -= step
        left = side(a, sign)
        right = side(b, -step)
        mask = 0
        for i in range(5):
            if (thin[i - 1], thin[i]) in ((left, right), (right, left)):
                mask |= support((a % 5, b % 5, i + 5))
        return mask

    states = tuple(product(range(5), (-1, 1)))

    def visit(path, allowed):
        i = len(path)
        if i == 5:
            a = path[0][0]
            c = sum(path[2]) % 5
            quad = (a, c, path[3][0], path[4][0])
            return allowed & seam(4, path[-1], path[0]) & support(quad)
        survivors = 0
        for state in states:
            remaining = allowed
            if i:
                remaining &= seam(i - 1, path[-1], state)
            if i == 2:
                if side(*path[0]) != side(*state):
                    continue
                triangle = (sum(path[0]) % 5, path[1][0], state[0])
                remaining &= support(triangle)
            if remaining:
                survivors |= visit(path + (state,), remaining)
        return survivors

    result = visit((), full).to_bytes(width * len(projections), "little")
    return [row for i, row in enumerate(projections) if result[width * (i + 1) - 1] & 128]
