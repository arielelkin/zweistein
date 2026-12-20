"""Generate an exact finite illustration for the forced pentagon-heptagon pair."""
from collections import defaultdict, deque
import json
from pathlib import Path
import runpy
import sys

here = Path(__file__).resolve().parent
cert = here.parent / "certificates"
model = json.loads((cert / "switch-heptagon.json").read_text())
points = [tuple(p) for p in model["points"]]
marks = points[:3] + [(177, -141)] + points[3:13]
assert marks[3] == tuple((u+v)//2 for u, v in zip(points[2], points[3]))


def orient(p, k, mirror):
    """Integer coordinates in units of (1/200, sqrt(3)/200)."""
    u, v = p
    if mirror:
        v = -v
    for _ in range(k):
        assert (u-v) % 2 == 0
        u, v = (u-3*v)//2, (u+v)//2
    return u, v


def place(p, pose):
    x, y, k, m = pose
    u, v = orient(p, k, m)
    return u+x, v+y


def transport():
    # The earlier atlas window has the same 14 boundary indices, but a
    # different edge ratio and a different dissection. Use only its incidence.
    old = runpy.run_path(str(here / "switch-drawing.py"))
    seed = json.loads((cert / "switch-drawing.json").read_text())
    assert seed["level"] == 3 and seed["poses"] == old["pose_list"](3)
    records = [[old["place"](p, pose) for p in seed["points"][:14]]
               for pose in seed["poses"]]
    incidence = defaultdict(list)
    for i, row in enumerate(records):
        for j, p in enumerate(row):
            incidence[p].append((i, j))
    locations, poses = {}, {}
    pending = deque([(0, 0, (0, 0))])
    while pending:
        i, j, (x, y) = pending.popleft()
        k, m = seed["poses"][i][2:]
        a, b = orient(marks[j], k, m)
        pose = [x-a, y-b, k, m]
        if i in poses:
            assert poses[i] == pose
            continue
        poses[i] = pose
        for t, old_point in enumerate(records[i]):
            new_point = place(marks[t], pose)
            if old_point in locations:
                assert locations[old_point] == new_point
            else:
                locations[old_point] = new_point
                for ii, jj in incidence[old_point]:
                    pending.append((ii, jj, new_point))
    assert len(poses) == len(records) == 1156
    assert len(set(locations.values())) == len(locations)
    return [poses[i] for i in range(len(records))]


def separates(p, q):
    """Test support lines of the counterclockwise convex face p."""
    for (x,y),(u,v) in zip(p,p[1:]+p[:1]):
        if all((u-x)*(b-y) <= (v-y)*(a-x) for a,b in q):
            return True
    return False


def check(poses):
    bins = defaultdict(list)
    comparisons = 0
    count = 0
    for pose in poses:
        row = [place(p, pose) for p in points]
        for face in model["pieces"]:
            poly = tuple(row[j] for j in (face[::-1] if pose[3] else face))
            xs, ys = zip(*poly)
            keys = [(x,y) for x in range(min(xs)//200, max(xs)//200+1)
                          for y in range(min(ys)//125, max(ys)//125+1)]
            for other in {p for key in keys for p in bins[key]}:
                assert separates(poly, other) or separates(other, poly)
                comparisons += 1
            for key in keys:
                bins[key].append(poly)
            count += 1
    print(len(poses), "parents,", sum(p[3] for p in poses), "mirrored,",
          count, "pieces,", comparisons, "candidate pairs separated")


if __name__ == "__main__":
    poses = transport()
    check(poses)
    data = dict(level=3, points=model["points"], pieces=model["pieces"], poses=poses)
    path = cert / "heptagon-window.json"
    if "--write" in sys.argv:
        path.write_text(json.dumps(data, separators=(",", ":"))+"\n")
    assert json.loads(path.read_text()) == data
