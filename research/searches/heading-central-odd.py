"""Exact 14-bit local test. See heading-central-odd.md for geometry."""
from itertools import product


def steps(bits, h, d, wrap):
    n = len(bits)
    for mode in range(4):  # copy, complement, opposite e on first or second base
        new = list(bits)
        mask = 0
        for i in range(h, n, 2):
            new[i] ^= mode if mode < 2 else int(i % 4 != h + 2 * (mode - 2))
        for i in range(h, n if wrap else n - 2, 2):
            x, z, t = (bits[(i + j) % n] for j in range(3))
            if mode == 0:
                if x == t == z:
                    break
                index = 6 + z if x != t else 8 + x
            elif mode == 1:
                if x == t:
                    break
                index = 10 + z + 2 * (t if d else x)
            else:
                b = int(i % 4 != h + 2 * (mode - 2))
                e, o = (t, x) if b else (x, t)
                if z + e > 1:
                    break
                new[(i + 1) % n] = 1 - z - e
                index = 3 * (b ^ d) + (2 if e else z ^ o)
            mask |= 1 << index
        else:
            # At an open edge an intervening bit may be unconstrained.
            free = [] if wrap else [i for i in (0, n - 1) if i % 2 != h]
            for values in product(range(2), repeat=len(free)):
                for i, bit in zip(free, values):
                    new[i] = bit
                yield (tuple(new), 1 - h, d ^ int(mode >= 2)), mask


def graph(n, wrap):
    nodes = product(product(range(2), repeat=n), range(2), range(2))
    return {s: edges for s in nodes if (edges := list(steps(*s, wrap)))}


def cycle(edges, mask):
    live = set(edges)
    while live:
        remaining = {s for s in live if any(not label & ~mask and t in live
                                            for t, label in edges[s])}
        if len(remaining) == len(live):
            return True
        live = remaining
    return False


masks = [m for m in range(1 << 14) if m & 7 and m & 56]
print(len(masks), flush=True)
for width, periodic in ((4, True), (7, False), (8, True), (12, True), (9, False)):
    edges = graph(width, periodic)
    masks = [m for m in masks if cycle(edges, m) != periodic]
    print(width, periodic, len(masks), flush=True)
assert not masks
