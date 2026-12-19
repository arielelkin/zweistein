"""Joint oriented-block and corner marginal test, with optional metric aliases."""

import argparse
from collections import defaultdict
from itertools import combinations, product

import z3


WORDS = ((0, 1, 0, 2, 2), (0, 1, 2, 0, 2))


def solve(profile, aliases, timeout, closure=False, both=False, incidence_only=False):
    if aliases is not None:
        aliases = frozenset(aliases)
        right_slots = profile_right_slots(profile)
        if any(not (i < j and i in right_slots and j in right_slots) for i, j in aliases):
            raise ValueError("Alias endpoints must be two distinct right-incident slots.")
    words = [WORDS[int(index)] for index in profile]
    corners = {5 * species + i: label for species, word in enumerate(words)
               for i, label in enumerate(word)}

    def next_corner(corner, hand):
        return corner // 5 * 5 + (corner % 5 + hand) % 5

    def far(side):
        return next_corner(*side)

    def reverse(side):
        return far(side), -side[1]

    def native(side):
        return side[0] if side[1] == 1 else far(side)

    def companion(side):
        assert corners[side[0]] == 0
        return side[0], -side[1]

    def labels(side):
        return corners[side[0]], corners[far(side)]

    def end_reverse(block):
        left, right = block
        return tuple(map(reverse, right[::-1])), tuple(map(reverse, left[::-1]))

    def variable(name):
        result = z3.Real(name)
        solver.add(result >= 0)
        return result

    solver = z3.Solver()
    solver.set(timeout=timeout, random_seed=0)
    lengths = [z3.Real(f"l{i}") for i in corners]
    solver.add(*(length > 0 for length in lengths))
    if closure:
        # Fixed b with cos(b)=3/5, sin(b)=4/5. Avoid approximate geometry.
        turns = {0: (0, 25), 1: (7, 24), 2: (15, 20)}
        for species_index, word in enumerate(words):
            x, y = 1, 0
            x_terms, y_terms = [], []
            for slot in range(5):
                x_terms.append(x * 25 ** (4 - slot) * lengths[species_index * 5 + slot])
                y_terms.append(y * 25 ** (4 - slot) * lengths[species_index * 5 + slot])
                cos_turn, sin_turn = turns[word[(slot + 1) % 5]]
                x, y = x * cos_turn - y * sin_turn, y * cos_turn + x * sin_turn
            solver.add(z3.Sum(x_terms) == 0, z3.Sum(y_terms) == 0)
    sides = tuple(product(corners, (-1, 1)))
    right_out = [side for side in sides if labels(side)[0] == 0]
    if aliases is not None:
        for i, j in combinations(sorted(map(native, right_out)), 2):
            solver.add((lengths[i] == lengths[j]) if (i, j) in aliases
                       else (lengths[i] != lengths[j]))

    def matching(first, second):
        a, b = sorted((native(first), native(second)))
        return a == b or aliases is None or (a, b) in aliases

    def join_pair(bank, bank_index):
        pair = companion(reverse(bank[0])), companion(bank[1])
        return pair if bank_index == 0 else pair[::-1]

    banks = [(side,) for side in sides]
    for first, last in product(map(reverse, right_out), right_out):
        pair = join_pair((first, last), 0)
        if matching(*pair) and tuple(sorted(labels(side)[1] for side in pair)) != (1, 1):
            banks.append((first, last))
    local = defaultdict(list)
    transverse = defaultdict(list)
    joins = defaultdict(list)
    for left, right in product(banks, repeat=2):
        block = left, right
        reverse_block = end_reverse(block)
        if block > reverse_block:
            continue
        start = corners[left[0][0]], corners[right[0][0]]
        end = corners[far(left[-1])], corners[far(right[-1])]
        if any(0 in pair and pair != (0, 0) or pair == (1, 1)
               for pair in (start, end)):
            continue
        if start == end == (0, 0):
            continue
        if (0, 0) in (start, end) and len(left) + len(right) != 2:
            continue
        if (0, 0) in (start, end) and not matching(left[0], right[0]):
            continue
        if len(left) == len(right) == 2 and matching(left[0], right[0]) and aliases is not None:
            continue
        if len(left) == len(right) == 2 and native(left[0]) == native(right[0]):
            continue
        block_weight = variable(f"block{block}")
        eqs = [sum(lengths[native(side)] for side in left) ==
               sum(lengths[native(side)] for side in right)]
        if len(left) == len(right) == 2:
            eqs.append(lengths[native(left[0])] != lengths[native(right[0])])
        for bank_index, bank in enumerate(block):
            if len(bank) == 2:
                joins[join_pair(bank, bank_index)].append(block_weight)
        if not incidence_only:
            solver.add(z3.Implies(block_weight > 0, z3.And(*eqs)))
        # Count both endpoints, including two occurrences of a self-reverse key.
        for first_bank, second_bank in (block, reverse_block):
            key = first_bank[0], second_bank[0]
            if corners[key[0][0]] == 0:
                transverse[key].append(block_weight)
            else:
                local[key].append(block_weight)

    for key in joins.keys() | transverse.keys():
        solver.add(z3.Sum(joins[key]) == z3.Sum(transverse[key]))

    full = defaultdict(list)
    corner_counts = defaultdict(list)
    alpha = [corner for corner, label in corners.items() if label == 1]
    beta = [corner for corner, label in corners.items() if label == 2]
    for triple in product(alpha, beta, beta):
        for hands in product((-1, 1), repeat=3):
            weight = variable(f"triple{triple}{hands}")
            for i, corner in enumerate(triple):
                following = (i + 1) % 3
                # Clockwise corner sequence. The preceding corner lies to
                # the left of the outward ray between these two corners.
                key = (corner, hands[i]), (triple[following], -hands[following])
                full[key].append(weight)
                corner_counts[corner].append(weight)
    for key in full.keys() | local.keys():
        solver.add(z3.Sum(full[key]) == z3.Sum(local[key]))
    species = [variable(f"species{i}") for i in range(2)]
    solver.add(z3.Sum(species) == 1)
    if both:
        solver.add(*(weight > 0 for weight in species))
    for corner, weights in corner_counts.items():
        solver.add(z3.Sum(weights) == species[corner // 5])
    for corner, label in corners.items():
        if label == 0:
            solver.add(z3.Sum([weight for key, weights in transverse.items()
                              for side in key if side[0] == corner
                              for weight in weights]) == species[corner // 5])
    result = solver.check()
    print(profile, None if aliases is None else sorted(aliases), result, flush=True)
    if result == z3.sat:
        model = solver.model()
        print("lengths", [model.eval(length) for length in lengths], flush=True)
        print("species", [model.eval(weight) for weight in species], flush=True)
    if result == z3.unknown:
        print(solver.reason_unknown(), flush=True)
    return result


def profile_right_slots(profile):
    words = [WORDS[int(index)] for index in profile]
    return tuple(5 * species + slot for species, word in enumerate(words)
                 for slot, label in enumerate(word)
                 if 0 in (label, word[(slot + 1) % 5]))


def sweep(profile, rank, timeout, closure, both, incidence_only):
    right_slots = profile_right_slots(profile)
    candidates = [(pair,) for pair in combinations(right_slots, 2)]
    if rank == 2:
        pairs = candidates
        candidates = [tuple(combinations(triple, 2)) for triple in combinations(right_slots, 3)]
        candidates.extend(tuple(sorted((pair, other))) for (pair,), (other,) in combinations(pairs, 2)
                          if set(pair).isdisjoint(other))
    counts = defaultdict(int)
    for aliases in candidates:
        swapped = tuple(sorted(tuple(sorted((i + 5) % 10 for i in pair)) for pair in aliases))
        if profile != "01" and aliases > swapped:
            continue
        result = solve(profile, aliases, timeout, closure, both, incidence_only)
        counts[str(result)] += 1
    print(profile, rank, dict(counts), flush=True)


if __name__ == "__main__":
    assert profile_right_slots("00") == (0, 1, 2, 4, 5, 6, 7, 9)
    assert profile_right_slots("01") == (0, 1, 2, 4, 5, 7, 8, 9)
    assert profile_right_slots("11") == (0, 2, 3, 4, 5, 7, 8, 9)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=["00", "01", "11"])
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--alias", nargs=2, type=int)
    selection.add_argument("--sweep", type=int, choices=[1, 2])
    parser.add_argument("--timeout", type=int, default=20000)
    parser.add_argument("--closure", action="store_true")
    parser.add_argument("--both", action="store_true")
    parser.add_argument("--incidence-only", action="store_true")
    args = parser.parse_args()
    if args.sweep is None:
        aliases = None if args.alias is None else [tuple(sorted(args.alias))]
        solve(args.profile, aliases, args.timeout, args.closure, args.both, args.incidence_only)
    else:
        sweep(args.profile, args.sweep, args.timeout, args.closure, args.both, args.incidence_only)
