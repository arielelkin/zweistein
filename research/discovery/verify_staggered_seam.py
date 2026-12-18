"""Recheck staggered patch placements, native stars and all positive periods."""

from collections import Counter
from fractions import Fraction
import json

from . import preflight, smith_growth, smith_period, verify
from .staggered_seam_closure import CERT, gaps, sector


def check():
    saved = json.loads(CERT.read_text())
    counts = Counter()
    for row in saved["candidates"]:
        polygons = row["polygons"]
        placed = row["patches"][0]["placements"]
        metrics = smith_growth.verify_patch(polygons, placed, frame="cartesian")
        if metrics != row["measurements"]:
            raise ValueError(f"{row['id']}: recorded patch metrics differ")
        tile_points = [tuple(tuple(map(Fraction,p)) for p in t["polygon"]) for t in placed]
        d = Fraction(row["offset"])
        length_p, length_q = [Fraction(ls[0]) for ls in row["lengths"]]
        if not 0 < d < length_p < d+length_q:
            raise ValueError(f"{row['id']}: central intervals do not interleave")
        points = [(d, 0), (length_p, 0)]
        if len(placed) == 6:
            points.extend((tile_points[1][2],tile_points[0][2]))
        for i, point in enumerate(points):
            incident = [k for k,p in enumerate(tile_points) if sector(p, point)]
            if len(incident) != 3 or list(gaps(tile_points, point, proper_only=False)):
                raise ValueError(f"{row['id']}: prescribed vertex {i} is not closed")
            native = [k for k in incident if point in tile_points[k]]
            if i < 2:
                if [k for k in incident if k not in native] != [i]:
                    raise ValueError(f"{row['id']}: wrong straight host at junction {i}")
            elif len(native) != 3:
                raise ValueError(f"{row['id']}: remote star is not native trivalent")
        counts[len(placed)] += 1
        if row["strip_periods"]["status"] == "PERIODIC_WITNESS":
            candidate, _ = preflight.normalized_candidate(row)
            witness = row["strip_periods"]["witness"]
            smith_period.verify_witness(candidate, witness, {p["species"] for p in witness["placements"]})
    repeats = []
    for row in saved["preflight"]["results"]:
        if row["status"] == "PERIODIC_WITNESS":
            witness = row["witness"]
            smith_period.verify_witness(row["candidate"], witness,
                                        {p["species"] for p in witness["placements"]})
            repeats.append(row["id"])
    if counts != {4:16,6:8} or repeats != ["staggered-011"]:
        raise ValueError(f"unexpected witness counts: {counts}, {repeats}")
    print("Verified 24 exact staggered patches, 16 remote stars and the two-tile hexagon repeat.")


if __name__ == "__main__":
    check()
