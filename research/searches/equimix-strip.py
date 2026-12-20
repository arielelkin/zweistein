"""Aligned stacks with at most one two-tip hexagon per cell."""
from collections import defaultdict
from functools import cache
from itertools import product

# A word is the sequence of chains in the cell facing this seam.
# 0 is a P base, 1 a P roof, and 2 a Q roof.
def words():
    for n in range(1, 12):
        for slot in range(-1, n):
            q = int(slot >= 0)
            for letters in product("01", repeat=n - q):
                bank = "".join(letters)
                if q:
                    bank = bank[:slot] + "2" + bank[slot:]
                t = bank.count("0")
                if 4*n - 3*min(t, n - q - t) <= 29:
                    yield bank


def masks(bank):
    # Mark internal seam vertices, bit zero denoting the first.
    p = h = mixed = 0
    i = 0
    for j, a in enumerate(bank):
        if j:
            if {bank[j-1], a} == {"0", "1"}:
                mixed |= 1 << i
            i += 1
        if a != "0":
            if a == "1":
                p |= 1 << i
            else:
                h |= 1 << i
            i += 1
    return i, (bank, p, p | h, p | h | mixed)


@cache
def across(bank):
    return bank.translate(str.maketrans("01", "10"))


def initial():
    groups = defaultdict(list)
    for bank in words():
        key, data = masks(bank)
        groups[key].append(data)
    print("bank words", sum(map(len, groups.values())))
    print("pairs", sum(len(g)**2 for g in groups.values()))
    for group in groups.values():
        for u, p, tips, forbid in group:
            for v, r, other, banned in group:
                if tips & other or p & banned or r & forbid:
                    continue
                x = p | r
                if x & (x >> 1) & (x >> 2) & (x >> 3) & (x >> 4):
                    continue
                yield u, v


def joins(u, v):
    # Encode the positions of P tips on v by the index of the X join on u.
    bank = "0".join("" if a == "0" else a for a in u)
    other = "0".join("" if a == "0" else a for a in v)
    assert len(bank) == len(other)
    return sum(1 << bank[:i].count("0") for i, t in enumerate(other) if t == "1")


def prune(pairs):
    bits = {(u, v): joins(u, v) for u, v in pairs}
    masks_by_bank = defaultdict(set)
    for (u, v), m in bits.items():
        masks_by_bank[across(u)].add(m)

    def valid(u, v):
        same = sum(1 << i for i in range(len(u)-1) if "2" not in u[i:i+2])
        return any(not (m & bits[u, v] & same) for m in masks_by_bank[u])

    return [(u, v) for u, v in pairs if valid(u, v) and valid(v, u)]


def main():
    pairs = list(initial())
    while True:
        print("links", len(pairs))
        new = prune(pairs)
        if len(new) == len(pairs):
            break
        pairs = new
    for u, v in sorted(pairs):
        assert {u[0], v[0]} == {u[-1], v[-1]} == {"0", "1"}
        print(u, v)


if __name__ == "__main__":
    main()
