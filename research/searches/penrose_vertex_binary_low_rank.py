"""Deterministic shards of the remaining binary-angle subspace cover."""
import argparse
from collections import Counter
from contextlib import redirect_stdout
from functools import cache
from itertools import groupby, islice
from math import gcd
from pathlib import Path

import numpy as np

from penrose_vertex_binary_rank import invalid, pairs, spaces
from penrose_vertex_binary_ring_exact import ring_filter
from penrose_vertex_lines import isolated, prim, propagate, rel, signatures, test, thin, trips


def cut(basis, values):
    """Intersect the given integer basis with one homogeneous equation."""
    p = next(i for i, value in enumerate(values) if value)
    if p == len(basis) - 1:
        return ()
    pivot = basis[p]
    return tuple(
        prim(tuple(values[p] * x - value * y for x, y in zip(row, pivot)))
        for i, (row, value) in enumerate(zip(basis, values)) if i != p
    )


def automorphisms(word):
    for shift in range(5):
        for step in (1, -1):
            if all(word[i] == word[(shift + step * i - (step == -1)) % 5] for i in range(5)):
                yield tuple((shift + step * i) % 5 for i in range(5))


def roots(w, v, full):
    coronas = sorted(set(isolated(w, v)))
    kernels = list(spaces(w))
    if full:
        return kernels, coronas
    from sympy import Matrix

    syms = list(automorphisms(w))
    seen = set()
    reduced = []
    for kernel in kernels:
        key = tuple(Matrix(kernel).rref()[0])
        if key in seen:
            continue
        reduced.append(kernel)
        for perm in syms:
            rotated = [[row[i] for i in perm] + [row[-1]] for row in kernel]
            seen.add(tuple(Matrix(rotated).rref()[0]))
    thin_syms = list(automorphisms(v))
    coronas = [corona for corona in coronas
               if all(corona <= tuple(corona[i] for i in p) for p in thin_syms)]
    return reduced, coronas



def mixed_events(origin, direction, mixed):
    """Return the finite events allowed by both mixed triple requirements.

    None means both groups already have an identity throughout the line.
    """
    allowed = None
    h2 = 2 * origin[-1]
    for group in mixed:
        events = set()
        for i, j, k in group:
            a = origin[i] + origin[j] + origin[k] - h2
            b = direction[i] + direction[j] + direction[k]
            if not b:
                if not a:
                    break
                continue
            common = gcd(a, b)
            if b < 0:
                common = -common
            events.add((a // common, b // common))
        else:
            allowed = events if allowed is None else allowed & events
            if not allowed:
                break
    return allowed


def fast_rank_two(kernel, coronas, mixed):
    """Enumerate the two-dimensional thin-sum restrictions in one integer batch.

    Return the exceptional root indices for the general recursive procedure.
    The emitted points still need the exact singleton exclusions.
    """
    restrictions = np.array(
        [[[2 * int(i == 5) - corners.count(i) for i in range(6)] for corners in corona]
         for corona in coronas], dtype=np.int64)
    native = np.array(kernel, dtype=np.int64)
    size = len(coronas)
    extended = np.concatenate((
        np.broadcast_to(native[None, :, :5], (size, 3, 5)),
        (restrictions @ native.T).transpose((0, 2, 1)),
        np.broadcast_to(native[None, :, 5:], (size, 3, 1)),
    ), axis=2)
    thin_sum = extended[:, :, 5:10].sum(axis=2) - 3 * extended[:, :, -1]
    variable = (thin_sum[:, :2] != 0).any(axis=1)
    fallback = list(np.flatnonzero(~variable & (thin_sum[:, 2] == 0)))
    selected = np.flatnonzero(variable)
    extended = extended[selected]
    thin_sum = thin_sum[selected]
    pivot = (thin_sum[:, 0] == 0).astype(np.int64)
    index = np.arange(len(selected))
    base = extended[index, pivot]
    scale = thin_sum[index, pivot, None]
    direction = scale * extended[index, 1 - pivot] - thin_sum[index, 1 - pivot, None] * base
    origin = scale * extended[:, 2] - thin_sum[:, 2, None] * base

    def evaluate(rows, subscripts):
        return rows[:, subscripts].sum(axis=2) - 2 * rows[:, -1, None]

    tr = [np.array(group, dtype=np.int64) for group in mixed]
    a = [evaluate(origin, group) for group in tr]
    b = [evaluate(direction, group) for group in tr]
    identities = [((u == 0) & (v == 0)).any(axis=1) for u, v in zip(a, b)]
    fallback.extend(selected[identities[0] & identities[1]])
    points = []
    for k, eligible in enumerate((~identities[0], identities[0] & ~identities[1])):
        root, event = np.nonzero(eligible[:, None] & (b[k] != 0))
        candidate = b[k][root, event, None] * origin[root] - a[k][root, event, None] * direction[root]
        candidate *= np.sign(candidate[:, -1, None])
        positive = ((candidate[:, :10] > 0) & (candidate[:, :10] < candidate[:, -1, None])).all(axis=1)
        candidate = candidate[positive]
        points.extend(candidate[(evaluate(candidate, tr[1 - k]) == 0).any(axis=1)])
    return fallback, points


def cases(w, v, kernels, coronas, start, stop, fast=False):
    all_signatures = signatures(w, v)
    mixed = [trips(w, v, word) for word in [(0, 0, 1), (0, 1, 1)]]
    ring_types = [mixed[1], trips(w, v, (1, 1, 1)), trips(w, v, (1, 1, 1, 1))]

    def visit(basis):
        if not basis or invalid(basis, w) or invalid(tuple(row[5:] for row in basis), v):
            return
        rank = len(basis)
        if rank == 1:
            point, = basis
            if (all(0 < angle < point[-1] for angle in point[:-1])
                    and all(any(not rel(point, sig) for sig in group) for group in mixed)):
                yield point, True
            return
        if rank == 2:
            direction, origin = basis
            events = mixed_events(origin, direction, mixed)
            if events is not None:
                for a, b in sorted(events):
                    point = tuple(b * x - a * y for x, y in zip(origin, direction))
                    if (all(0 < angle < point[-1] for angle in point[:-1])
                            and not invalid((point,), w) and not invalid((point[5:],), v)):
                        yield prim(point), True
                return
            if not test(origin, direction):
                return
        evaluations = {}

        def evaluate(sig):
            if sig not in evaluations:
                evaluations[sig] = prim(tuple(rel(row, sig) for row in basis))
            return evaluations[sig]

        groups = [mixed[0], mixed[1]]
        options = []
        for group in groups:
            values = {evaluate(sig) for sig in group}
            if not any(not any(value) for value in values):
                options.append({value for value in values if any(value[:-1])})
        if options:
            branches = min(options, key=len)
        else:
            radix = 1 + 7 * max(abs(x) for row in basis for x in row)
            generic = tuple(sum(row[i] * radix ** j for j, row in enumerate(basis)) for i in range(11))
            if not ring_filter(w, v, [generic]):
                # Some equation at the compulsory ring is nonidentical.
                branches = {evaluate(sig) for group in ring_types for sig in group}
            else:
                # The identities can coexist with extra equations at exceptional points.
                yield generic, False
                branches = {evaluate(sig) for sig in all_signatures}
        for value in sorted(branches):
            if any(value[:-1]):
                yield from visit(cut(basis, value))

    roots = ((kernel, corona) for kernel in kernels for corona in coronas)
    def visit_root(kernel, corona):
        basis = tuple(thin(row, corona) for row in kernel)
        eq = tuple(sum(row[5:10]) - 3 * row[-1] for row in basis)
        yield from visit(cut(basis, eq) if any(eq) else basis)

    for kernel, root_group in groupby(islice(roots, start, stop), key=lambda row: row[0]):
        if not fast or len(kernel) != 3:
            for _, corona in root_group:
                yield from visit_root(kernel, corona)
            continue
        assert max(abs(value) for row in kernel for value in row) <= 125
        while chunk := [corona for _, corona in islice(root_group, 512)]:
            exceptional, points = fast_rank_two(kernel, chunk, mixed)
            for i in exceptional:
                yield from visit_root(kernel, chunk[i])
            for point in points:
                row = prim(tuple(map(int, point)))
                if not invalid((row,), w) and not invalid((row[5:],), v):
                    yield row, True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("thick", choices=pairs)
    parser.add_argument("thin")
    parser.add_argument("start", type=int)
    parser.add_argument("stop", type=int)
    parser.add_argument("--full-coronas", action="store_true")
    parser.add_argument("--fast", action="store_true")
    parser.add_argument("--metric-first", action="store_true")
    parser.add_argument("--checkpoint-dir", type=Path)
    args = parser.parse_args()
    w, v = args.thick, args.thin
    assert v in pairs[w] and 0 <= args.start < args.stop
    kernels, coronas = roots(w, v, args.full_coronas)
    total = len(kernels) * len(coronas)
    assert args.stop <= total
    if args.metric_first:
        from penrose_vertex_binary_metrics import metric, rejected_metric

    @cache
    def propagate_once(z):
        return propagate(w, v, z[:5], z[5:10], z[-1])

    def shard(first, last):
        print(w, v, first, last, total, flush=True)
        status = {}
        for row, exact in cases(w, v, kernels, coronas, first, last, args.fast):
            row = prim(row)
            status[row] = status.get(row, True) and exact
        candidates = sorted(status)
        print("candidates", len(candidates), flush=True)
        counts = Counter()
        for start in range(0, len(candidates), 2048):
            window = candidates[start:start + 2048]
            batch = ring_filter(w, v, window)
            for z in batch:
                if args.metric_first and status[z]:
                    outcome = metric(w, v, z)
                    if rejected_metric(outcome):
                        counts[outcome] += 1
                        continue
                result = propagate_once(z)
                counts[result] += 1
                if not result:
                    print("survivor", z, flush=True)
            print("checked", min(start + 2048, len(candidates)), counts, flush=True)
        print("complete", counts, flush=True)

    if args.checkpoint_dir is None:
        shard(args.start, args.stop)
        return
    args.checkpoint_dir.mkdir(parents=True, exist_ok=True)
    for first in range(args.start, args.stop, 8192):
        last = min(first + 8192, args.stop)
        log = args.checkpoint_dir / f"{w}-{v}-{first}-{last}.log"
        if log.exists():
            lines = log.read_text().splitlines()
            if lines and lines[-1].startswith("complete"):
                continue
        partial = log.with_suffix(".partial")
        with partial.open("w") as stream, redirect_stdout(stream):
            shard(first, last)
        partial.replace(log)
        print(w, v, last, total, flush=True)


if __name__ == "__main__":
    main()
