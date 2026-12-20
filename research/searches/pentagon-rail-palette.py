"""Enumerate equality patterns for 10 native slots with at least 5 lengths."""
from itertools import product
from collections import Counter


def partitions(w=(), q=0):
    if 10 - len(w) + q < 5:
        return
    if len(w) == 10:
        yield w
        return
    for i in range(q + 1):
        yield from partitions(w + (i,), max(q, i + 1))


def normalize(w):
    labels = {}
    return tuple(labels.setdefault(x, len(labels)) for x in w)


def dihedral(w):
    for i in range(5):
        yield w[i:] + w[:i]
        yield (w[i:] + w[:i])[::-1]


def canonical(w):
    for s, t in ((w[:5], w[5:]), (w[5:], w[:5])):
        for a, b in product(dihedral(s), dihedral(t)):
            if normalize(a + b) < w:
                return False
    return True


def rails(s):
    for i in range(5):
        a, b, c, d, e = s[i:] + s[:i]
        if {a, c}.isdisjoint({b, d, e}):
            yield {a, c}, {b, d, e}


def test(s, t):
    if set(s).isdisjoint(t):
        return "apart"
    if max(len(set(s) - set(t)), len(set(t) - set(s))) == 4:
        return "private"
    for (x, y), (u, v) in product(rails(s), rails(t)):
        if x.isdisjoint(v) and y.isdisjoint(u):
            if len(y) == len(v) == 3:
                return "distinct"
            if x.isdisjoint(u) and max(len(y), len(v)) == 3:
                return "monochrome"
            if y.isdisjoint(v) and max(len(y), len(v)) == 3:
                return "tip"
    corners = [tuple(sorted((v, w))) for word in (s, t)
               for v, w in zip(word, word[1:] + word[:1])]
    possible = [any(tuple(sorted((v, m))) in corners and
                    tuple(sorted((m, w))) in corners for m in set(s + t))
                for v, w in corners]
    if max(sum(possible[:5]), sum(possible[5:])) <= 3 and sum(possible) < 6:
        return "triple"
    return "open"


def main():
    counts = Counter()
    residual = []
    for w in partitions():
        if not canonical(w):
            continue
        a, b = w[:5], w[5:]
        q = len(set(w))
        key = test(a, b)
        counts[q, key] += 1
        if key == "open" and (q >= 7 or 5 == min(len(set(a)), len(set(b)))):
            residual.append((q, ''.join(map(str, a)), ''.join(map(str, b))))
    stages = "apart private distinct monochrome tip triple open".split()
    print("q total", *stages)
    for q in range(5, 11):
        row = [counts[q, stage] for stage in stages]
        print(q, sum(row), *row)
    print("Residual with q >= 7 or each species five-distinct")
    for item in sorted(residual):
        print(*item)


if __name__ == "__main__":
    main()
