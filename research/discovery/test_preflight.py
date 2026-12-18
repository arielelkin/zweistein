"""Regression cases for exact Cartesian preflight decisions."""

from copy import deepcopy
from fractions import Fraction
import json

from research.discovery.preflight import SMITH_RUN, known_periods, normalized_candidate, pair_signature, preflight
from research.discovery.smith_refinement_run import frozen_pairs
from research.discovery.smith_transfer_control import transfer_control


def test_frozen_fourteen():
    rows = preflight(frozen_pairs(), known={})["results"]
    assert len(rows) == 14
    assert {row["status"] for row in rows} == {"UNTILEABLE_BY_NECESSARY_TESTS"}
    ordinary = [row for row in rows if any(row["side_rounds"][0]["uncovered_sides"].values())]
    assert len(ordinary) == 13
    cyclic, = [row for row in rows if row not in ordinary]
    assert cyclic["id"] == "free-0-2743"
    assert all(r["closing_endpoint_pairs"] == 0 for r in cyclic["side_rounds"][0]["cyclic"].values())


def test_known_repeat_across_similarity_and_species_swap():
    control = transfer_control()
    shifted = deepcopy(control)
    shifted["id"] = "scaled-reflected-swap"
    shifted["polygons"] = [
        [[str(Fraction(y, 3) + shift), str(Fraction(x, 3) - shift)] for x, y in reversed(poly)]
        for shift, poly in enumerate(reversed(control["polygons"]))
    ]
    match, = preflight([shifted], known=known_periods())["results"]
    assert match["status"] == "KNOWN_PERIODIC_EQUIVALENT"
    assert match["known_period"]["candidate"]["id"] == control["id"]

    # Stretch only one species. Its new relative size must prevent a match.
    shifted["polygons"][0] = [[str(2 * Fraction(v)) for v in p] for p in shifted["polygons"][0]]
    candidate, _ = normalized_candidate(shifted)
    assert pair_signature(candidate["polygons"]) not in known_periods()


def test_patch_recovers_period_without_builtin_match():
    control = transfer_control()
    ref = json.loads((SMITH_RUN / "transfer-reference.json").read_text())
    control["patches"] = ref["patches"][:1]
    result, = preflight([control], known={}, period_triples=0)["results"]
    assert result["status"] == "PERIODIC_WITNESS"
    assert result["witness"]["method"] == "periods from observed patch"
    assert result["verification"]["placements"] == 4


def test_caps_and_nonrational_frames_remain_unresolved_or_invalid():
    survivor = next(c for c in frozen_pairs() if c["id"] == "free-0-2743")
    result, = preflight([survivor], known={}, star_nodes=1, period_triples=0)["results"]
    assert result["status"] == "UNRESOLVED"
    assert result["side_rounds"][0]["unknown"] == "angle multiset node budget"
    wrong_frame = {**survivor, "frame": "sqrt3"}
    result, = preflight([wrong_frame], known={})["results"]
    assert result["status"] == "INVALID_INPUT"
