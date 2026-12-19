"""Exhaust the prefix orders and count the forced pentagon costs."""

from collections import Counter
from itertools import combinations, product


words = ("P", "Q", "PQ", "QP", "QPQ")
survivors = Counter()
prefix_orders = 0
for left, right in product(words, repeat=2):
    banks = (left, right)
    n_left = len(left) - 1
    internal_count = n_left + len(right) - 1
    for left_steps in combinations(range(internal_count), n_left):
        prefix_orders += 1
        indices = [0, 0]
        costs = Counter()
        for step in range(internal_count):
            bank = int(step not in left_steps)
            opposite = 1 - bank
            if banks[opposite][indices[opposite]] == "P":
                costs[opposite, indices[opposite]] += 1
            else:
                pentagon = indices[bank] + int(banks[bank][indices[bank]] == "Q")
                costs[bank, pentagon] += 1
            indices[bank] += 1
        if max(costs.values(), default=0) > 1:
            continue
        key = min(
            (left, right), (right, left),
            (left[::-1], right[::-1]), (right[::-1], left[::-1]),
        )
        survivors[key] += 1

assert prefix_orders == 42
assert survivors == {
    ("P", "P"): 1,
    ("P", "Q"): 2,
    ("Q", "Q"): 1,
    ("P", "PQ"): 4,
    ("PQ", "Q"): 4,
    ("PQ", "QP"): 4,
}
print(f"{prefix_orders} prefix orders, {sum(survivors.values())} survive")
