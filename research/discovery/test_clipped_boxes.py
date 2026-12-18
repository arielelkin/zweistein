"""Regression cases for opposite rectangle cuts, including skew periods."""
import json
from pathlib import Path

from research.discovery import clipped_boxes as boxes
from research.discovery.preflight import preflight

P = boxes.polygon(11, 20, 2, 3, 5, 4)
Q = boxes.polygon(14, 21, 5, 4, 2, 3)


def test_patterns():
    boxes.audit()


def test_catalog_witness():
    raw = {"id": "opposite-cut-skew-hexagons", "polygons": [P, Q]}
    row, = preflight([raw], known={})["results"]
    assert row["status"] == "PERIODIC_WITNESS" and row["source"] == boxes.PROOF
    atlas, = json.loads((Path(__file__).resolve().parents[2] /
                        "atlas/catalog/opposite-cut-hexagons.json").read_text())
    witness = row["witness"]
    assert atlas["id"] == raw["id"] and atlas["basis"] == witness["period_vectors"]
    assert atlas["faces"] == [a["polygon"] for a in witness["placements"]]
    assert atlas["kinds"] == [a["species"] for a in witness["placements"]]


def test_rotation_and_reflection():
    raw = {"id": "rotated", "polygons": [
        [(3*x-4*y, 4*x+3*y) for x, y in P], [(5*y, 5*x) for x, y in Q]]}
    row, = preflight([raw], known={})["results"]
    assert row["status"] == "PERIODIC_WITNESS" and row["source"] == boxes.PROOF


def test_rejection_and_outside_scope():
    raw = {"id": "changed", "polygons": [P, boxes.polygon(14, 21, 5, 4, 1, 2)]}
    row, = preflight([raw], known={})["results"]
    assert row["status"] == "UNTILEABLE_BY_NECESSARY_TESTS" and row["source"] == boxes.PROOF
    # Coincident legs or overlapping pools have no conclusion under this theorem.
    for q in (boxes.polygon(14, 21, 5, 4, 2, 4), boxes.polygon(22, 24, 5, 4, 13, 2)):
        assert boxes.screen_pair({"id": "out", "polygons": [P, q]}) is None
