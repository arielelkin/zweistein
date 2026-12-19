"""Endpoint-supported vertex stars for opposite-cut hexagons."""
from fractions import Fraction
from itertools import product


def filter_stars(tiles):
    sides = {}
    tangents = {}
    for species, metric in enumerate(tiles):
        width, height, u, v, s, t = map(Fraction, metric)
        assert 0 < min(u, s) <= max(u, s) < width
        assert 0 < min(v, t) <= max(v, t) < height
        squared = ((width - u)**2, (height - t)**2, s*s + t*t,
                   (width - s)**2, (height - v)**2, u*u + v*v)
        native = (v/u, None, s/t, t/s, None, u/v)
        for corner, hand in product(range(6), (1, -1)):
            label = (species, corner, hand)
            tangents[label] = native[corner]
            sides[label] = squared[(corner-1) % 6], squared[corner]
            if hand == -1:
                sides[label] = sides[label][::-1]

    def rotated_pairs(star):
        return zip(star, star[1:] + star[:1])

    def other_endpoint(pair):
        a, b = pair
        sa, ca, ha = a
        sb, cb, hb = b
        return (sb, (cb - hb) % 6, hb), (sa, (ca + ha) % 6, ha)

    def is_mixed(pair):
        a, b = pair
        _, ca, ha = a
        _, cb, hb = b
        outgoing = ca if ha == 1 else (ca - 1) % 6
        incoming = (cb - 1) % 6 if hb == 1 else cb
        return (outgoing in (2, 5)) != (incoming in (2, 5))

    stars = set()
    for star in product(sides, repeat=3):
        angles = [tangents[label] for label in star if tangents[label] is not None]
        if len(angles) != 2 or angles[0] * angles[1] != 1:
            continue
        if all(sides[a][1] == sides[b][0] for a, b in rotated_pairs(star)):
            stars.add(star)

    def counts(stars):
        mixed = sum(any(map(is_mixed, rotated_pairs(star))) for star in stars)
        return len(stars), mixed

    history = [counts(stars)]
    while stars:
        pairs = {pair for star in stars for pair in rotated_pairs(star)}
        kept = {star for star in stars
                if all(other_endpoint(pair) in pairs for pair in rotated_pairs(star))}
        if stars == kept:
            break
        stars = kept
        history.append(counts(stars))
    return history


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metric", type=Fraction, nargs=12,
                        metavar="Q", help="W H u v s t for each tile")
    args = parser.parse_args()
    print(filter_stars([args.metric[:6], args.metric[6:]]))
