"""Reciprocal crowns for the five-length family without a four-face torus."""
from collections import defaultdict
from itertools import combinations_with_replacement
import json
from pathlib import Path
import sys

from sage.all import QQ

from mirror_heptagon_sweep import CERT, corner_sets, equation, rings

WORDS = ('00123', '0422240')
TARGET = CERT.with_name('mirror-heptagon-reciprocal.json')


def corner_values(x):
    return (x, 300-2*x, x, 120, 120, 360-2*x, 30+x, 120, 120)


def strata():
    breakpoints = {QQ(90), QQ(105)}
    for triple in combinations_with_replacement(range(9), 3):
        constant = sum(corner_values(0)[j] for j in triple)-360
        slope = sum(corner_values(1)[j] for j in triple)-360-constant
        if slope:
            x = -QQ(constant)/slope
            if 90 < x < 105:
                breakpoints.add(x)
    grid = sorted(breakpoints)
    for a, b in zip(grid, grid[1:]):
        if a != QQ(90):
            yield str(a), a
        yield f'({a},{b})', (a+b)/2


def requirements(words, host, ring, i):
    neighbor, j, sign = ring[i]
    result = [(j, (host, i, sign))]
    for delta in (-1, 1):
        via, k, sense = ring[(i+delta) % len(ring)]
        remote_j = (j+delta*sign) % len(words[neighbor])
        remote_k = (k-delta*sense) % len(words[via])
        result.append((remote_j, (via, remote_k, -sense*sign)))
    return neighbor, tuple(sorted(result))


def prune(words, crowns):
    history = [list(map(len, crowns))]
    while True:
        support = [defaultdict(int), defaultdict(int)]
        for host, ring_set in enumerate(crowns):
            for ring in ring_set:
                for j in range(len(ring)):
                    support[host][tuple(sorted(((j, ring[j]), ((j-1) % len(ring), ring[j-1]),
                                                ((j+1) % len(ring), ring[(j+1) % len(ring)]))))] += 1
        keep = [[], []]
        for host, ring_set in enumerate(crowns):
            for ring in ring_set:
                for j in range(len(ring)):
                    neighbor, needed = requirements(words, host, ring, j)
                    if support[neighbor][needed] == 0:
                        break
                else:
                    keep[host].append(ring)
        n = list(map(len, keep))
        if history[-1] == n:
            return history, keep
        history.append(n)
        crowns = keep


def run():
    certificate = json.loads(CERT.with_name('mirror-heptagon-five-length-sweep.json').read_text())
    remaining = [row for row in certificate['entries'] if 'partners' not in row]
    assert len(remaining) == 1 and tuple(remaining[0]['words']) == WORDS
    space = equation(frozenset(tuple(map(int, s)) for s in remaining[0]['stars']))
    assert space.dimension() == 8
    for p in (0, 1):
        assert all(sum(a*b for a, b in zip(row[:-1], corner_values(p), strict=True)) == row[-1]
                   for row in space.basis_matrix())
    for left, right in zip(corner_values(90), corner_values(105), strict=True):
        assert all(90 < (1-t)*left+t*right < 180 for t in (QQ(1)/3, QQ(2)/3))
        assert 90 <= left <= 180 and 90 <= right <= 180
    assert corner_values(90)[0] == 90 and corner_values(105)[1] == 90
    index = []
    for host in (0, 1):
        index.append([(ring, corner_sets(WORDS, host, ring)) for ring in rings(WORDS, host)])
    rows = []
    for name, x in strata():
        angles = corner_values(x)
        legal = [[ring for ring, stars in root if all(sum(angles[j] for j in star) == 360
                                                       for star in stars)] for root in index]
        history, keep = prune(WORDS, legal)
        mixed = [sum(any(t != h for t, _, _ in ring) for ring in root) for h, root in enumerate(keep)]
        rows.append({'stratum': name, 'test_x': str(x), 'crown_counts': history, 'final_mixed': mixed})
    return {'words': list(WORDS), 'records': rows}


if __name__ == '__main__':
    data = run()
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data, indent=2)+'\n')
    assert data == json.loads(TARGET.read_text())
    print(data)
