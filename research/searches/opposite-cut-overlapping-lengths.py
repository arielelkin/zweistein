"""Replay the exact mixed-contact pruning and four-tile witness."""
from pathlib import Path
from runpy import run_path
import json

from research.discovery.clipped_boxes import polygon
from research.discovery.smith_period import verify_witness, witness_for

ROOT = Path(__file__).resolve().parents[2]
SEARCHES = ROOT / "research/searches"
CERTIFICATE = ROOT / "research/certificates/opposite-cut-overlapping-lengths.json"
ID = "opposite-cut-overlapping-lengths"
METRICS = ((8, 9, 3, 4, 5, 6), (10, 11, 3, 4, 5, 6))


def poses():
    result = []
    for w, h, u, v, s, t in METRICS:
        result.extend(((w, h, u, v, s, t), (w, h, s, t, u, v),
                       (h, w, v, u, t, s), (h, w, t, s, v, u)))
    return result


def build():
    filter_stars = run_path(str(SEARCHES / "opposite-cut-mixed-contact-filter.py"))["filter_stars"]
    history = filter_stars(METRICS)
    assert history == [(72, 24), (48, 0)]
    candidate = {"id": ID, "polygons": [polygon(*metric) for metric in METRICS]}

    states = (0, 1, 5, 4)
    native = poses()
    origin = (0, 0)
    tiles = []
    for a, b in zip(states, states[1:] + states[:1]):
        tiles.append((a // 4, tuple((x + origin[0], y + origin[1])
                                   for x, y in polygon(*native[a]))))
        origin = origin[0] + native[a][0], origin[1] - native[b][3]
    # The upper step from site (-1,0) reaches site (-1,1), whose
    # state is zero. Site (-1,0) has the inverse of its right step to zero.
    last = native[states[-1]]
    first = native[states[0]]
    second = (-last[0] - first[2], first[3] + last[1])
    period = witness_for(candidate, tiles, (origin, second), "opposite-cut axis swap")["witness"]
    return json.loads(json.dumps({"candidate": candidate, "pruning": history, "witness": period}))


if __name__ == "__main__":
    certificate = build()
    assert certificate == json.loads(CERTIFICATE.read_text())
    print(verify_witness(certificate["candidate"], certificate["witness"], {0, 1}))
