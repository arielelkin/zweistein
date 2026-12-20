"""Optional witness discovery. The separate integer checker needs no solver."""
import json
from itertools import product, permutations
from math import lcm
from pathlib import Path
import runpy

import z3

L = 39


def find(p, order):
    n = p[-1]
    a = [p[i] for i in order]
    val = {}
    solver = z3.Solver()
    add = solver.add
    m = z3.Real("m")
    u = [z3.Real("u%d" % i) for i in range(5)]
    add(sum(u) == 3*L)
    add(m >= 0)
    for x in u:
        add(x >= 3*m + 2)

    def score(i, j, k, h):
        pair = tuple(sorted([i*5 + j, k*5 + h]))
        rev = tuple(sorted([j*5 + i, h*5 + k]))
        if pair == rev:
            return 0
        if pair not in val:
            z = z3.Real("z%d" % len(val))
            add(z >= -m)
            add(z <= m)
            val[pair] = z
            val[rev] = -z
        return val[pair]

    def hand(i):
        return [((i-1) % 5, (i+1) % 5), ((i+1) % 5, (i-1) % 5)]

    def test(seq, kind):
        if kind == "pure" and seq != min(seq[k:]+seq[:k] for k in range(len(seq))):
            return
        if kind == "flat" and seq > seq[::-1]:
            return
        for hands in product(*(hand(i) for i in seq)):
            left, right = zip(*hands)
            z = sum(u[i] for i in seq)
            z += sum(score(i, j, k, h)
                     for i, j, k, h in zip(seq, right, seq[1:], left[1:]))
            if kind == "pure":
                z += score(seq[0], left[0], seq[-1], right[-1])
                add(z >= 2*L)
            elif kind == "flat":
                add(z >= L+2*m)
            else:
                z += score(seq[0], left[0], 5, 5) + score(seq[-1], right[-1], 5, 5)
                add(z >= L+1)

    def rec(seq, b, mixed):
        if not mixed and b == 2*n:
            test(seq, "pure")
        if not mixed and b == n:
            test(seq, "flat")
        if mixed and b > n:
            # Appending a corner increases the score by at least u_i - 3m.
            test(seq, "mixed")
            return
        for i in range(5):
            if b + a[i] <= 2*n:
                rec(seq + (i,), b + a[i], mixed)

    rec((), 0, False)
    assert solver.check() == z3.sat
    rec((), 0, True)
    assert solver.check() == z3.sat
    model = solver.model()
    entries = [(key, model.eval(x).as_fraction()) for key, x in sorted(val.items())
               if model.eval(x).as_fraction()]
    base = [model.eval(x).as_fraction() for x in [m]+u]
    d = lcm(*(x.denominator for x in base + [x for _, x in entries]))
    return [d, [int(x*d) for x in base], [[i, j, int(x*d)] for (i, j), x in entries]]


if __name__ == "__main__":
    path = Path(__file__).with_name("partner-bound-stars.py")
    for p in runpy.run_path(str(path))["exceptions"](L):
        for t in permutations(range(1, 5)):
            if t[0] < t[-1]:
                order = (0,) + t
                print(json.dumps([p, order, find(p, order)], separators=(",", ":")), flush=True)
