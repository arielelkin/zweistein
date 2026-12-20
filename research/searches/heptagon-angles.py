"""Enumerate the possible corner sums in the two-parameter dissection."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path
import json
import sys

# A tile corner with label L has angle offset[L] + slope[L] * t degrees.
angle = dict(A=(30, 1), B=(180, -1), C=(300, -2), D=(0, 1),
             E=(240, -1), F=(0, 2), R=(90, 0), U=(120, 0))
common = defaultdict(list)
extra = defaultdict(list)
seen = 0
for n in range(2, 6):
    for letters in combinations_with_replacement(angle, n):
        seen += 1
        word = ''.join(letters)
        offset, slope = map(sum, zip(*(angle[k] for k in letters)))
        for target in (180, 360):
            if slope == 0:
                if offset == target:
                    common[str(target)].append(word)
            else:
                t = Fraction(target - offset, slope)
                if 60 < t < 90:
                    extra[t].append([target, word, slope])
assert seen == 1278
data = dict(multisets=seen, common=common,
            extra={str(t): extra[t] for t in sorted(extra)})
out = Path(__file__).resolve().parents[1] / 'certificates/heptagon-angles.json'
if sys.argv[1:] == ['--write']:
    out.write_text(json.dumps(data, indent=2) + '\n')
else:
    assert not sys.argv[1:]
assert data == json.loads(out.read_text())
print(seen, 'multisets, ordinary stars:', dict(common))
for t, special in data['extra'].items():
    print(t, *(('%s%s(%+d)' % ('*' if a == 180 else '', w, k))
               for a, w, k in special))
