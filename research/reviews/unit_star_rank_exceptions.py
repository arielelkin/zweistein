"""Verify the exceptional m=4 cases and quotient vertex links independently."""
from base64 import b64decode
from itertools import combinations_with_replacement, permutations, product
import json
from pathlib import Path

from sage.all import QQ, matrix, vector


N = range(12)
LABELS = '0123456789ab'
TRIPLES = tuple(combinations_with_replacement(N, 3))


def weights(triple):
    return [triple.count(i) for i in N]


def quotient(encoded):
    hands, partner = encoded.split('.')
    assert len(hands) in (4, 6, 8) and set(hands) <= {'+', '-'}
    following, labels = [], []
    for i, hand in enumerate(hands):
        face = list(range(5) if 2*i < len(hands) else range(5, 12))
        if hand == '-':
            face.reverse()
            face.insert(0, face.pop())
        indices = list(range(len(labels), len(labels) + len(face)))
        following.extend(indices[1:] + indices[:1])
        labels.extend(face)
    mate = list(b64decode(partner, validate=True))
    assert sorted(mate) == list(range(len(labels)))
    assert all(i != j and mate[j] == i for i, j in enumerate(mate))
    reached = {0}
    frontier = [0]
    while frontier:
        i = frontier.pop()
        for j in (following[i], mate[i]):
            if j not in reached:
                reached.add(j)
                frontier.append(j)
    assert len(reached) == len(labels)
    # Crossing an adjacent face and continuing at that vertex gives its link.
    corners = set()
    for i in range(len(labels)):
        j = following[mate[i]]
        k = following[mate[j]]
        assert len({i, j, k}) == 3 and following[mate[k]] == i
        corners.add(tuple(sorted((labels[i], labels[j], labels[k]))))
    return corners


def next_corner(ray):
    i, d = ray
    j = (i+d) % 5 if i < 5 else 5 + (i-5+d) % 7
    return j, -d


def sectors(allowed):
    for triple in allowed:
        for slots in set(permutations(triple)):
            for hands in product((-1, 1), repeat=3):
                configuration = tuple(zip(slots, hands))
                rays = tuple(frozenset((configuration[i], (slots[i-1], -hands[i-1])))
                             for i in range(3))
                yield configuration, rays


def surviving(allowed):
    configurations = list(sectors(allowed))
    while True:
        rays = {ray for _, entries in configurations for ray in entries}
        keep = [(config, entries) for config, entries in configurations
                if all(frozenset(map(next_corner, ray)) in rays for ray in entries)]
        if len(keep) == len(configurations):
            return [config for config, _ in keep]
        configurations = keep


def transition(config, i):
    _, hand = config[i]
    # The sign in the configuration points to the preceding sector.
    previous, preceding_hand = config[(i+1) % 3]
    following, following_hand = config[(i-1) % 3]
    a = (previous, preceding_hand)
    b = (following, -following_hand)
    if hand == -1:
        a, b = b, a
    return a, next_corner(b)


def check(word, quotients):
    required = {tuple(LABELS.index(c) for c in s) for s in word.split()}
    span = matrix(QQ, [weights(t) for t in required]).row_space()
    allowed = {t for t in TRIPLES if vector(QQ, weights(t)) in span}
    assert all(not q <= allowed for q in quotients)
    configurations = surviving(allowed)
    assert required <= {tuple(sorted(i for i, _ in c)) for c in configurations}
    return required, configurations


def main():
    path = Path(__file__).resolve().parents[1] / 'certificates' / 'unit-star-rank.json'
    quotients = [quotient(w) for entry in json.loads(path.read_text()).values()
                 for w in entry['quotients']]
    assert len(quotients) == 50
    required, _ = check('012 356 47b 89a 046 135 27b', quotients)
    assert (0, 1, 2) in required
    # Reduce the homogeneous angle coordinates after adding the P angle sum.
    augmented = matrix(QQ, [weights(t) + [1] for t in sorted(required)]
                       + [[1]*5 + [0]*7 + [1]])
    reduced = augmented.echelon_form()
    assert any(not row for row in reduced)
    assert vector(QQ, [0, 0, 0, 1, 1] + [0]*8) in augmented.row_space()
    # This nonzero combination says x_3+x_4=0 from the two sums.

    required, configurations = check('015 267 38b 49a 04a 18b 359', quotients)
    excess = vector(QQ, [1, 1, 1, 1, 1, 3, 2, 2, 2, 1, 3, 2])/5
    assert all(0 < x < 1 for x in excess) and sum(excess[:5]) == 1
    assert all(vector(QQ, weights(t))*excess == 1 for t in required)

    transitions = [set() for _ in range(5)]
    start = set()
    for config in configurations:
        triple = tuple(sorted(i for i, _ in config))
        for index, (i, _) in enumerate(config):
            if i < 5:
                pair = transition(config, index)
                transitions[i].add(pair)
                if i == 0 and triple == (0, 1, 5):
                    start.add(pair)
    paths = start
    counts = [len(paths)]
    for choices in transitions[1:]:
        paths = {(a, d) for a, b in paths for c, d in choices if b == c}
        counts.append(len(paths))
    assert start and all(a != b for a, b in paths)
    print('50 quotient links checked; strict-box contradiction and crown counts', counts)


if __name__ == '__main__':
    main()
