"""Find exact separating corner charges for the fourteen frozen Smith pairs."""
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
import sys

import z3

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from research.discovery.smith_angles import _primitive
from research.discovery.smith_generate import corner_angles, multiply_angles
from research.discovery.smith_refinement_run import frozen_pairs


def star_counts(angles, node_cap=None):
    """Enumerate all half/full angle multisets or report a node cutoff."""
    # Adding one interior angle advances by less than pi. The full turn
    # crosses from the lower to the upper half, including the positive ray.
    def lower(z):
        return z[1] < 0 or (z[1] == 0 and z[0] < 0)

    result = []
    stack = [((1, 0), (), 0)]
    nodes = 0
    while stack:
        phase, path, index = stack.pop()
        if index == len(angles):
            continue
        if nodes == node_cap:
            raise TimeoutError("angle multiset node budget")
        nodes += 1
        stack.append((phase, path, index + 1))
        value = _primitive(multiply_angles(phase, angles[index]))
        new = path + (index,)
        if not value[1]:
            result.append(new)
        if not (lower(phase) and not lower(value)):
            stack.append((value, new, index))
    return sorted(result)


def analyze(record):
    words = [[_primitive(z) for z in corner_angles(p)] for p in record["polygons"]]
    angles = sorted(set(words[0]+words[1]))
    stars = star_counts(angles)
    y = [z3.Real(f"charge_{i}") for i in range(len(angles))]
    solver = z3.Solver()
    for star in stars:
        solver.add(sum(y[j] for j in star) >= 0)
    for word in words:
        solver.add(sum(y[angles.index(a)] for a in word) <= -1)
    status = solver.check()
    out = {"id":record["id"], "angle_types":angles, "num_stars":len(stars), "separated":status == z3.sat}
    if status == z3.sat:
        m = solver.model()
        weights = [Fraction(str(m.eval(v,model_completion=True))) for v in y]
        assert all(sum(weights[j] for j in star) >= 0 for star in stars)
        assert all(sum(weights[angles.index(a)] for a in word) <= -1 for word in words)
        out["charges"] = list(map(str,weights))
    else:
        assert status == z3.unsat
    return out


if __name__ == "__main__":
    print(json.dumps([analyze(c) for c in frozen_pairs()], indent=2))
