"""Audit the corrected binary-flow axes, local stars and quotient blocks."""
from collections import Counter
from itertools import product
from unittest.mock import patch

from obtuse_binary_flow import count_stars
from verify_obtuse_three_balance import CERT, quotient

import importlib.util
spec = importlib.util.spec_from_file_location("binary_flow_subject",
                                              CERT.parent / "searches" / "obtuse_binary_flow.py")
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)
z = subject.z


def fixed_vertices(word):
    # Reflect about each candidate vertex by matching outward sides
    # at equal offsets from the vertex.
    return [v for v in range(len(word))
            if all(word[(v + j) % len(word)] == word[(v - 1 - j) % len(word)]
                   for j in range(len(word)))]


def quotient_triples(words, code):
    from base64 import b64decode
    hands, blob = code.split(".")
    mate = tuple(b64decode(blob, validate=True))
    end = []
    corners = []
    for i, hand in enumerate(hands):
        k = int(i >= len(hands) // 2)
        n = len(words[k])
        p = list(range(n))
        if hand == "-":
            p = p[:1] + p[:0:-1]
        tilesides = list(range(len(corners), len(corners) + n))
        end.extend(tilesides[-1:] + tilesides[:-1])
        corners.extend(j + 5 * k for j in p)
    unseen = set(range(len(mate)))
    result = set()
    while unseen:
        a = next(iter(unseen))
        b = mate[end[a]]
        c = mate[end[b]]
        assert a == mate[end[c]]
        # mate∘previous is inverse to next∘mate, the subject's walk.
        unseen.difference_update((a, b, c))
        result.add(tuple(sorted((corners[a], corners[b], corners[c]))))
    return sorted(result)


def verify_axis(i, capture, word):
    x = z.Reals(" ".join(f"x{j}" for j in range(12)))
    if len(set(word)) == 1:
        assert len(fixed_vertices(word)) == 5
        a, d, c, b, e = x[:5]
        expected = [z.Or(z.And(a == b, d == c), z.And(a < b, b - a < d - c)),
                    z.Or(z.And(e == d, c == b), z.And(d < e, e - d < c - b)), a < e]
    else:
        vertex, = fixed_vertices(word)
        a, b, c, e, f = [x[(vertex + j) % 5] for j in range(5)]
        expected = [z.Or(z.And(f > b, c - e > f - b), z.And(f == b, c == e))]
        if i in (13, 14, 16):
            assert vertex == 2

    from z3.z3util import get_vars
    captured = []
    for constraint in capture.assertions():
        names = {str(v) for v in get_vars(constraint)}
        if not names or not names <= {f"x{j}" for j in range(5)}:
            continue
        if z.is_or(constraint) and all(z.is_and(c) for c in constraint.children()):
            captured.append(constraint)
        elif z.is_lt(constraint) and all(z.is_const(c) and not z.is_rational_value(c)
                                        for c in constraint.children()):
            captured.append(constraint)
    assert sorted(f.sexpr() for f in captured) == sorted(f.sexpr() for f in expected)


def main():
    for index, stars, sizes in ((13, 278, {4: 3}), (14, 278, {6: 2}),
                                (16, 322, {}), (53, 460, {4: 22, 8: 2})):
        row = subject.records[index]
        words = row["words"]
        assert count_stars(words) == stars
        assert Counter(quotient(words, code, False) for code in row["quotients"]) == sizes
        for code in row["quotients"]:
            assert subject.verify(words, code) == quotient_triples(words, code)
        solver = z.SolverFor("QF_LRA")
        with patch.object(z, "SolverFor", return_value=solver):
            subject.solve(index, 0)
        verify_axis(index, solver, words[0])
        assert solver.check() == z.unsat
    reflected = {word for word in map("".join, product("01", repeat=5))
                 if len(set(word)) == 2}
    assert all(len(fixed_vertices(word)) == 1 for word in reflected)
    print("verified angles at the unique axis and all quotient corner triples", flush=True)


if __name__ == "__main__":
    main()
