"""Independently verify the ten-slot pentagon palette certificate."""

from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path


SIDE_COUNT = 5
SLOT_COUNT = 2 * SIDE_COUNT
ALL_SLOTS = (1 << SLOT_COUNT) - 1
STAGES = "apart private distinct monochrome tip triple open".split()


def set_partitions(remaining, blocks_left):
    """Consume the block containing the least unassigned slot first."""
    if blocks_left == 1:
        if remaining:
            yield (remaining,)
        return

    first = remaining & -remaining
    rest = remaining ^ first
    submask = rest
    while True:
        leftover = rest ^ submask
        if leftover.bit_count() >= blocks_left - 1:
            for later in set_partitions(leftover, blocks_left - 1):
                yield (first | submask, *later)
        if not submask:
            break
        submask = (submask - 1) & rest


def stirling_second_kind(size, block_count):
    counts = [1] + [0] * block_count
    for _ in range(size):
        counts = [0] + [counts[k - 1] + k * counts[k]
                        for k in range(1, block_count + 1)]
    return counts[block_count]


def slot_actions():
    cycles = [tuple((start + direction * i) % SIDE_COUNT
                    for i in range(SIDE_COUNT))
              for start, direction in product(range(SIDE_COUNT), (1, -1))]
    for first, second in product(cycles, repeat=2):
        second = tuple(i + SIDE_COUNT for i in second)
        yield first + second
        yield second + first


def move_partition(partition, bit_action):
    moved = [sum(bit_action[i] for i in range(SLOT_COUNT) if block >> i & 1)
             for block in partition]
    return tuple(sorted(moved, key=lambda block: block & -block))


def word(partition):
    letters = [0] * SLOT_COUNT
    for label, block in enumerate(partition):
        for i in range(SLOT_COUNT):
            if block >> i & 1:
                letters[i] = label
    return tuple(letters)


def orbit_words(block_count):
    actions = [tuple(1 << i for i in action) for action in slot_actions()]
    assert len(set(actions)) == 200
    partitions = set(set_partitions(ALL_SLOTS, block_count))
    assert len(partitions) == stirling_second_kind(SLOT_COUNT, block_count)
    while partitions:
        initial = next(iter(partitions))
        orbit = {move_partition(initial, action) for action in actions}
        assert len(actions) % len(orbit) == 0
        assert orbit <= partitions
        partitions.difference_update(orbit)
        yield min(map(word, orbit))


def selections():
    pairs = [pair for pair in combinations(range(SIDE_COUNT), 2)
             if (pair[1] - pair[0]) % SIDE_COUNT in (2, 3)]
    # Each nonadjacent pair has one forward cyclic starting slot at distance two.
    return sorted(pairs, key=lambda pair: pair[0] if pair[1] - pair[0] == 2 else pair[1])


def rail_tests(words):
    for first, second in product(selections(), repeat=2):
        x_a, y_a, x_b, y_b = (set() for _ in range(4))
        for word_a, pair, x, y in ((words[0], first, x_a, y_a),
                                  (words[1], second, x_b, y_b)):
            for i, label in enumerate(word_a):
                (x if i in pair else y).add(label)
        if (x_a | x_b) & (y_a | y_b):
            continue
        if len(y_a) == len(y_b) == 3:
            yield "distinct"
        elif 3 in (len(y_a), len(y_b)):
            if not (x_a & x_b):
                yield "monochrome"
            elif not (y_a & y_b):
                yield "tip"


def available_counts(words):
    corners = [[(word_a[i - 1], word_a[i]) for i in range(SIDE_COUNT)]
               for word_a in words]
    graph = defaultdict(set)
    for start, end in corners[0] + corners[1]:
        graph[start].add(end)
        graph[end].add(start)
    return [sum(bool(graph[start] & graph[end]) for start, end in species)
            for species in corners]


def classify(words):
    first, second = map(Counter, words)
    if not first.keys() & second.keys():
        return "apart", ()
    if any(sum(count == 1 and label not in other for label, count in own.items()) == 4
           for own, other in ((first, second), (second, first))):
        return "private", ()
    matches = tuple(rail_tests(words))
    if matches:
        return matches[0], tuple(sorted(set(matches)))
    counts = available_counts(words)
    return ("triple" if max(counts) <= 3 and min(counts) < 3 else "open"), ()


def run():
    stage_counts = Counter()
    competing = Counter()
    residual = []
    for q in range(5, SLOT_COUNT + 1):
        for w in orbit_words(q):
            words = (w[:SIDE_COUNT], w[SIDE_COUNT:])
            stage, matches = classify(words)
            stage_counts[q, stage] += 1
            if len(matches) > 1:
                competing[q, matches] += 1
            if stage != "open":
                continue
            if q >= 7:
                assert q == 7
                assert any(sorted(Counter(w).values()) == [1, 1, 1, 2]
                           and any(w[i - 1] == w[i] for i in range(SIDE_COUNT))
                           for w in words)
            if q >= 7 or all(len(set(w)) == SIDE_COUNT for w in words):
                residual.append((q, *("".join(map(str, w)) for w in words)))

    lines = ["q total " + " ".join(STAGES)]
    for q in range(5, SLOT_COUNT + 1):
        row = [stage_counts[q, stage] for stage in STAGES]
        lines.append(" ".join(map(str, (q, sum(row), *row))))
    lines.append("Residual with q >= 7 or each species five-distinct")
    lines.extend(" ".join(map(str, item)) for item in sorted(residual))
    certificate = Path(__file__).resolve().parents[1] / "certificates" / "pentagon-rail-palette.txt"
    assert certificate.read_text().splitlines() == lines
    assert competing == {
        (7, ("distinct", "monochrome")): 4,
        (7, ("distinct", "tip")): 1,
        (7, ("monochrome", "tip")): 2,
    }
    print("Verified every palette count and residual word in the certificate.")
    print("Verified seven seven-length palettes with competing rail tests.")


if __name__ == "__main__":
    run()
