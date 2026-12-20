"""Cross-check the three-length domain and certificates, using review-side primitives."""
import json
from collections import Counter
from itertools import permutations, product
from pathlib import Path

import hexall as review


def domain():
    # Keep every named surjection on either hexagon, before any symmetry.
    alphabet = (0, 1, 2)
    words = [w for w in product(alphabet, repeat=6) if len(set(w)) == 3]
    assert len(words) == 540
    image = {w: {tuple(w[(j+d*i) % 6] for i in range(6))
                 for d in (-1, 1) for j in range(6)} for w in words}
    owner = {}
    survivors = set()
    for a, b in product(words, repeat=2):
        if (a, b) in owner:
            continue
        for perm in permutations(alphabet):
            u, v = (tuple(perm[i] for i in p) for p in (a, b))
            for x, y in product(image[u], image[v]):
                for pair in ((x, y), (y, x)):
                    assert owner.setdefault(pair, (a, b)) == (a, b)
        if review.stars(a+b):
            survivors.add((a, b))
    assert len(owner) == 540**2
    print(len(owner), 'named pairs,', len(set(owner.values())), 'orbits,',
          len(survivors), 'survivors', flush=True)
    return owner, survivors


def main():
    owner, survivors = domain()
    data = json.loads((Path(__file__).parents[1] / 'certificates/hexall-three.json').read_text())
    counts = Counter()
    for name, (cells, cuts) in data.items():
        w = tuple(map(int, name))
        survivors.remove(owner[w[:6], w[6:]])
        ll = review.stars(w)
        assert ll and ll == review.test['prune'](w)
        for t in ll:
            review.check_rays(t)
        for faces, mate in cells:
            assert review.gluing(w, faces, mate) == review.test['gluing'](w, faces, mate)
        counts['cells'] += len(cells)
        for mask, root, r in cuts:
            review.patch(ll, int(mask, 16), root, r)
            counts[r, 'species' if root < 12 else 'link'] += 1
    assert not survivors
    print(len(data), 'word pairs checked', counts)


if __name__ == '__main__':
    main()
