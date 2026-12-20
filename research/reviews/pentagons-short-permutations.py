"""Compare actual labelled cycles with all relabelings of the cited cases."""

from collections import Counter
from itertools import combinations, permutations


def cycle(word):
    return frozenset(frozenset((u, v)) for u, v in zip(word, word[1:] + word[:1]))


def pair(p, q):
    return frozenset((cycle(p), cycle(q)))


def images(p, q):
    alphabet = sorted(set(p + q))
    for perm in permutations(alphabet):
        names = str.maketrans("".join(alphabet), "".join(perm))
        yield pair(p.translate(names), q.translate(names))


def gaps(word, shared):
    marked = [i for i in range(5) if word[i] in shared]
    return {frozenset((word[i], word[j])): (j-i) % 5
            for i, j in zip(marked, marked[1:] + marked[:1])}


p = "01234"
parity_cases = [("01234", "01526"), ("01234", "02516"), ("03142", "05126")]
shift_case = ("01456", "01234")
cases = {}
for rep in parity_cases + [shift_case]:
    for key in images(*rep):
        assert cases.setdefault(key, rep) == rep

three = Counter()
for anchors in combinations(p, 3):
    shared = set(anchors)
    left = gaps(p, shared)
    for perm in permutations("".join(anchors) + "56"):
        q = "".join(perm)
        right = gaps(q, shared)
        key = pair(p, q)
        if left == right:
            # Complete common labels to identical cycles by identifying private slots.
            assert any(cycle(q.translate(str.maketrans("56", "".join(letters)))) == cycle(p)
                       for letters in permutations(sorted(set(p) - shared)))
            assert key not in cases
            three["aligned"] += 1
        else:
            rep = cases[key]
            if any((left[g] - right[g]) % 2 for g in left):
                assert rep in parity_cases
            else:
                assert rep == shift_case
            three[" ".join(rep)] += 1

assert sum(three.values()) == 1200 and len(three) == 5
print("3", sorted(three.items()))

for s, expected in [
    (4, {"01235": 10, "01245": 20, "01325": 20, "01345": 10,
         "01352": 40, "01452": 10, "02415": 10}),
    (5, {"01234": 10, "01243": 50, "01342": 50, "02413": 10}),
]:
    least = {}
    letters = "012345"[:10-s]
    # Generate every second word, retaining precisely the required alphabet.
    for perm in permutations(letters, 5):
        if set(perm) | set(p) != set(letters):
            continue
        q = "".join(perm)
        for key in images(p, q):
            least.setdefault(key, q)
    raw = "01235" if s == 4 else "01234"
    counts = Counter(least[pair(p, "".join(perm))] for perm in permutations(raw))
    assert counts == expected
    print(s, sorted(counts.items()))
