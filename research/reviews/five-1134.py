"""Audit charges using endpoint flags of all matching cyclic lists."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import runpy

checker = runpy.run_path(str(Path(__file__).with_name("pentagons-five-more.py")))
w, move = checker["special"], checker["move"]


def corner(flag):
    return move(flag//2, flag%2)


good = set("0055 028 111 1111 126 337 4444 4499".split())
obs = defaultdict(set)
seeds = set()
for events in checker["links"](w):
    name = "".join(str(i) for i, x, y in events)
    if name in good:
        if name == "337":
            seeds.add(events)
        for e in events:
            obs[e].add(name)

# Two tiles sharing their sides 3. Both their 2 and 0 must be good
# low corners if no primary charge is available.
for flag in range(20):
    if corner(flag) in (0, 2, 6, 9):
        label = "3" if corner(flag) == 9 else "0"
        assert sum(corner(f) == corner(flag) and w[f//2] == label for f in range(20)) == 1

attempts = 0
for seed in sorted(seeds):
    assert [(i, y) for i, x, y in seed if i == 3] == [(3, 6), (3, 6)]
    options = []
    for i, x, y in seed:
        if i == 3:
            at_two = [e for e in obs if e[0] == 2 and e[2] == (x^1)]
            at_zero = [e for e in obs if e[0] == 0]
            options.append(list(product(at_zero, at_two)))
            assert options[-1]
    for pair in product(*options):
        attempts += 1
        four = []
        charged = False
        for (_, a, b), (_, c, d) in pair:
            # At 1, the flags seen at the two shared edges are determined.
            if (1, b^1, c^1) not in obs:
                if any(corner(f) in (0, 2, 6) and w[f//2] == "0" for f in (b^1, c^1)):
                    charged = True
            # At 4 the other P ends at flag 7 of side 3.
            four.append((4, 7, a^1))
        if not (obs.get(four[0], set()) & obs.get(four[1], set())):
            if any(corner(f) == 9 and w[f//2] == "3" for _, _, f in four):
                charged = True
        assert charged, (seed, pair)

assert attempts > 0
print("337 seed multisets", len(seeds), "pairs checked", attempts)
