"""Replay the symbolic row domain with an independent constraint solver."""
from collections import defaultdict, deque
from itertools import product
from pathlib import Path
import importlib
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "searches"))
rows = importlib.import_module("opposite-cut-rows")
states = range(16)
directions = ((1, 0), (0, 1), (-1, 1))


def solve(relations, width, height, twist=None):
    """Arc consistency followed by exhaustive minimum-domain branching."""
    size = width * height
    adjacency = defaultdict(dict)
    domains = [(1 << len(states)) - 1] * size
    for (x, y), (d, (dx, dy)) in product(
        product(range(width), range(height)), enumerate(directions)
    ):
        xx, yy = x + dx, y + dy
        if twist is None and not (0 <= xx < width and 0 <= yy < height):
            continue
        quotient, yy = divmod(yy, height)
        xx = (xx + quotient * (twist or 0)) % width
        a, b = y * width + x, yy * width + xx
        matrix = tuple(
            sum(1 << j for j in states if relations[d][i] & (1 << (j ^ 1)))
            for i in states
        )
        if a == b:
            domains[a] &= sum(1 << i for i in states if matrix[i] & (1 << i))
            continue
        transpose = tuple(
            sum(1 << i for i in states if matrix[i] & (1 << j)) for j in states
        )
        for first, second, relation in ((a, b, matrix), (b, a, transpose)):
            if second in adjacency[first]:
                relation = tuple(
                    u & v for u, v in zip(relation, adjacency[first][second])
                )
            adjacency[first][second] = relation

    def search(current, changed):
        pending = deque(changed)
        while pending:
            b = pending.popleft()
            if not current[b]:
                return None
            for a in adjacency[b]:
                support = adjacency[a][b]
                reduced = sum(
                    1 << i for i in states
                    if current[a] & (1 << i) and support[i] & current[b]
                )
                if reduced != current[a]:
                    current[a] = reduced
                    pending.append(a)
        undecided = [i for i in range(size) if current[i].bit_count() > 1]
        if not undecided:
            return tuple(value.bit_length() - 1 for value in current)
        a = min(undecided, key=lambda i: current[i].bit_count())
        for i in states:
            if current[a] & (1 << i):
                trial = current[:]
                trial[a] = 1 << i
                result = search(trial, [a])
                if result is not None:
                    return result
        return None

    return search(domains, range(size))


if __name__ == "__main__":
    rows.solve = solve
    rows.run()
