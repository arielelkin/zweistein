"""Independent finite-domain checks for the binary contact review."""
from collections import Counter
from itertools import product
import json

from verify_obtuse_three_balance import CERT, quotient


def native_sides(words):
    corners = []
    for word in words:
        base = len(corners)
        corners.extend(
            (base + (index - 1) % len(word), base + index)
            for index in range(len(word))
        )
    return corners


def count_stars(words):
    corners = native_sides(words)
    labels = "".join(words)
    # Represent each oriented sector by the pair of its bounding native sides.
    sectors = [pair for left, right in corners for pair in ((left, right), (right, left))]
    pentagon = {frozenset(pair) for pair in corners[:5]}
    stars = set()
    for triple in product(sectors, repeat=3):
        if any(labels[triple[i][1]] != labels[triple[(i + 1) % 3][0]]
               for i in range(3)):
            continue
        unoriented = {frozenset(pair) for pair in triple}
        if len(unoriented) == 3 and unoriented <= pentagon:
            continue
        reverse = tuple((right, left) for left, right in reversed(triple))
        rotations = [cycle[i:] + cycle[:i] for cycle in (triple, reverse) for i in range(3)]
        stars.add(min(rotations))
    return len(stars)


def main():
    records = {row["index"]: row for row in map(
        json.loads, (CERT / "obtuse-binary-axis.jsonl").read_text().splitlines())}
    for index, expected in ((16, 322), (53, 460)):
        row = records[index]
        assert count_stars(row["words"]) == expected
        sizes = Counter(quotient(row["words"], code, False) for code in row["quotients"])
        assert sizes == ({} if index == 16 else {4: 22, 8: 2})
        print(index, expected, dict(sizes))
    for index in (22, 34, 35):
        words = records[index]["words"]
        labels = "".join(words)
        corners = native_sides(words)
        assert Counter("".join(sorted(labels[i] for i in pair)) for pair in corners) == {
            "00": 4, "01": 8
        }
        homogeneous = Counter(side for pair in corners if all(labels[i] == "0" for i in pair)
                              for side in pair)
        inventory = Counter(homogeneous[i] for i, label in enumerate(labels) if label == "0")
        assert inventory[1] and inventory[0] + inventory[2]
        print(index, dict(sorted(inventory.items())))


if __name__ == "__main__":
    main()
