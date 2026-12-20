"""Check the torus examples and the local obstruction in rainbow.md."""

from itertools import permutations, product


COLORS = (0, 1, 2)
DIRECTIONS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
# Two periods (m,0), (k,n). Three outgoing colors at each vertex.
TORI = (
    (1, 1, 0, "102"),
    (1, 2, 0, "102 120"),
    (3, 1, 1, "010 202 121"),
    (2, 2, 1, "010 212 021 201"),
    (3, 2, 2, "021 101 202 212 120 010"),
    (4, 2, 3, "102 212 120 010 020 101 202 121"),
)


def cyclic(word):
    return min(word[i:] + word[:i] for i in range(6))


def support(m, n, k, strings):
    data = [tuple(map(int, s)) for s in strings.split()]
    assert len(data) == m * n and all(len(w) == 3 for w in data)

    def edge(x, y, d):
        if d >= 3:
            dx, dy = DIRECTIONS[d]
            x, y = x + dx, y + dy
            d -= 3
        q, r = divmod(y, n)
        return data[r * m + (x - q * k) % m][d]

    stars = set()
    for x, y in product(range(m), range(n)):
        star = tuple(edge(x, y, i) for i in range(6))
        for i, (dx, dy) in enumerate(DIRECTIONS):
            opposite = edge(x + dx, y + dy, (i + 2) % 6)
            assert sorted([star[i], star[(i + 1) % 6], opposite]) == list(COLORS)
        stars.add(cyclic(star))
    return frozenset(stars)


def relabelings(stars):
    for p in permutations(COLORS):
        yield frozenset(cyclic(tuple(p[c] for c in w)) for w in stars)


def compatible(w, i, v):
    """Vertex with word w looks in direction i toward one with word v."""
    return (
        v[(i + 3) % 6] == w[i]
        and w[i] + w[i - 1] + v[(i + 4) % 6] == 3
        and w[i] + w[(i + 1) % 6] + v[(i + 2) % 6] == 3
    )


def prune(stars):
    """Keep centers that have six compatible neighbors in cyclic order."""
    choices = {v for v in WORDS if cyclic(v) in stars}

    def extends(w, ring):
        i = len(ring)
        if i == 6:
            return compatible(ring[5], 1, ring[0])
        return any(
            compatible(w, i, v)
            and (not i or compatible(ring[-1], (i + 1) % 6, v))
            and extends(w, ring + [v])
            for v in choices
        )

    return frozenset(w for w in stars if extends(w, []))


def show(stars):
    return " ".join("".join(map(str, w)) for w in sorted(stars)) or "empty"


WORDS = [w for w in product(COLORS, repeat=6) if all(w[i] != w[i-1] for i in range(6))]
TYPES = sorted(set(map(cyclic, WORDS)))


def main():
    assert __debug__ and len(TYPES) == 14
    witnesses = set()
    for torus in TORI:
        stars = support(*torus)
        print("Index", torus[0] * torus[1], show(stars))
        witnesses.update(relabelings(stars))
    exceptions = set()
    for strings in ("020202 010101 010202 010102 010121",
                    "020202 010101 010102 012121 020212"):
        stars = frozenset(tuple(map(int, w)) for w in strings.split())
        survivors = prune(stars)
        print(show(stars), "->", show(survivors), "->", show(prune(survivors)))
        assert not prune(survivors)
        exceptions.update(relabelings(stars))

    count = 0
    for flags in product((False, True), repeat=len(TYPES)):
        allowed = {w for w, flag in zip(TYPES, flags) if flag}
        periodic = any(s <= allowed for s in witnesses)
        impossible = any(allowed <= s for s in exceptions)
        assert periodic != impossible
        count += periodic
    print(count, "periodic lists out of", 2 ** len(TYPES))


if __name__ == "__main__":
    main()
