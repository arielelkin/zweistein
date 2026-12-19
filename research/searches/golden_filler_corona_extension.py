"""Exact consistency between adjacent golden filler side coronas."""

from functools import lru_cache
from itertools import product
import json
from pathlib import Path

from sage.all import vector

from golden_filler_corona import (
    D, K, P, Q, advance, bank_data, choices, compatible_star, corner_filter,
    disjoint, edges, exact_values, line_strata, metric_directions, tile,
)


def check(j, p, q, witness=None):
    length = p, q
    angles = (3,) * 5, tuple(2 if i == 0 else 3 if i == j else 4 for i in range(7))
    data, totals = bank_data(length, angles)
    origin = K(0), K(0)

    @lru_cache(maxsize=1024)
    def layers_for(root):
        species, polygon = root
        # Recover an arbitrary compatible registration, including either hand.
        for a, b in edges(polygon):
            for direction, d in enumerate(D):
                for i, hand in product(range(len(polygon)), (1, -1)):
                    if advance(a, length[species][i], direction) != b:
                        continue
                    if tile((species, i, hand), a, direction, length, angles)[0] == root:
                        break
                else:
                    continue
                break
            else:
                continue
            break
        else:
            raise AssertionError(root)
        points = polygon[polygon.index(a):] + polygon[:polygon.index(a)]
        layers = []
        for a, b in edges(points):
            assert advance(a, length[species][i], direction) == b
            candidates = choices((species, i, hand), a, direction, length, angles, data, totals)
            layers.append(candidates)
            i = (i + hand) % len(polygon)
            direction = D.index(tuple((y - x) / length[species][i]
                                      for x, y in zip(b, points[(len(layers) + 1) % len(points)])))
        return points, layers

    def covers(root, patch):
        species = root[0]
        points, layers = layers_for(root)
        candidates = [
            [(layer, labels) for layer, labels in options
             if all(pose in patch or all(disjoint(pose[1], other[1]) for other in patch)
                    for pose, _ in layer)]
            for options in layers
        ]

        def extend(i, current, words, cost):
            if i == len(points):
                yield current
                return
            for layer, labels in candidates[i]:
                new_cost = cost + len(labels) - 1 + (i > 0 and words[-1][-1] == labels[0])
                if i == len(points) - 1:
                    new_cost += labels[-1] == words[0][0]
                if species == P and (new_cost > 1 or i == len(points) - 1 and new_cost != 1):
                    continue
                added = {}
                for pose, angle_map in layer:
                    if pose in current or pose in added:
                        continue
                    if any(not disjoint(pose[1], other[1]) for other in current | added):
                        break
                    added[pose] = angle_map
                else:
                    merged = current | added
                    if i and not compatible_star(points[i], merged):
                        continue
                    if i == len(points) - 1 and not compatible_star(points[0], merged):
                        continue
                    # At Q3 the two flanking, distinct, positive-contact tiles
                    # must contribute a P3 and Q4, in either order. The
                    # completed-side multiset check already requires this.
                    yield from extend(i + 1, merged, words + (labels,), new_cost)
        yield from extend(0, patch, (), 0)

    root, native = tile((Q, 0, 1), origin, 0, length, angles)
    counts = [0, 0]

    def joint(neighbors, patch):
        if not neighbors:
            yield patch
            return
        neighbor, *rest = neighbors
        for enlarged in covers(neighbor, patch):
            yield from joint(rest, enlarged)

    for patch in covers(root, {root: native}):
        counts[0] += 1
        neighbors = tuple(neighbor for neighbor in patch if neighbor != root)
        if all(next(covers(neighbor, patch), None) is not None for neighbor in neighbors):
            counts[1] += 1
            for second in joint(neighbors, patch):
                new_frontier = tuple(tile for tile in second if tile not in patch)
                for third in joint(new_frontier, second):
                    if witness is None or witness(third):
                        return *counts, True
    return *counts, False


def replay():
    rows = json.loads(Path("research/certificates/golden-filler-deformed.json").read_text())
    for j in (2, 3):
        values = exact_values(rows[j - 2])
        p, q = values[7:], values[:7]
        metrics = {profile for delta in metric_directions(j, p, q)
                   for is_point, profile in line_strata(p, q, delta)
                   if is_point and corner_filter(j, tuple(p), profile)}
        for index, profile in enumerate(sorted(metrics)):
            result = check(j, tuple(p), profile)
            print(j, index, "control" if profile == tuple(q) else "candidate",
                  result, profile, flush=True)
            if profile == tuple(q):
                assert result[-1]


if __name__ == "__main__":
    replay()
