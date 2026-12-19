"""Finite heading-extremum pruning using nonright triple stars."""
from itertools import product

WORDS = {"0": ("01022", (0, -2, -2, -1, 0)),
         "1": ("01202", (0, -2, -1, -1, 0))}
ANGLE_HEIGHT = {"0": 0, "1": 2, "2": -1}

def prune(profile, sign):
    tiles = {(species, hand) for species in range(2) for hand in (-1, 1)}
    corners = []
    for species, word in enumerate(profile):
        labels, heights = WORDS[word]
        for vertex, label in enumerate(labels):
            for hand in (-1, 1):
                lower = heights[vertex] if hand == 1 else -heights[vertex-1]
                corners.append(((species, hand), vertex, label, lower))
    triples = [star for star in product(corners, repeat=3)
               if sorted(c[2] for c in star) == ["1", "2", "2"]]
    while tiles:
        survivors = set()
        for tile in tiles:
            own_corners = [c for c in corners if c[0] == tile and c[2] != "0"]
            for corner in own_corners:
                options = []
                for root, first, second in triples:
                    if corner != root:
                        continue
                    ray = root[3] + ANGLE_HEIGHT[root[2]]
                    heights = (ray-first[3], ray+ANGLE_HEIGHT[first[2]]-second[3])
                    options.append(all(sign*h < 0 or (h == 0 and c[0] in tiles)
                                       for h, c in zip(heights, (first, second))))
                if not any(options):
                    break
            else:
                survivors.add(tile)
        if survivors == tiles:
            return sorted(tiles)
        tiles = survivors
    return []

if __name__ == "__main__":
    for profile in ("00", "01", "11"):
        for sign in (-1, 1):
            print(profile, sign, prune(profile, sign))
