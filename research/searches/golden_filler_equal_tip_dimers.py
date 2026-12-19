"""Exact closure check for equal-tip all-dimer candidates, up to reversal."""
from itertools import permutations, product

from sage.all import AA, QuadraticField, matrix, vector

field = QuadraticField(5, "r")
r = field.gen()
phi = (1 + r) / 2
# Represent plane vectors in the basis (1, exp(i*pi/5)).
directions = [vector(field, (1, 0)), vector(field, (0, 1))]
for exponent in range(2, 8):
    directions.append(phi * directions[-1] - directions[-2])

def positive(value):
    return AA(value) > 0

def closure(row, b, h):
    lengths = {"x": field.one(), "b": b, "c": 1 + (1 - b) / phi, "h": h}
    return sum((lengths[label] * direction for label, direction in zip(row, headings)),
               vector(field, (0, 0)))

headings = [direction for exponent, direction in enumerate(directions) if exponent != 3]
survivors = set()
for qq_slot in (2, 3):
    ends = (qq_slot - 1, qq_slot + 1)
    middle = [slot for slot in range(1, 6) if slot not in (*ends, qq_slot)]
    for kind, (first, last, single) in {
        "xx": ("x", "x", "c"), "xb": ("x", "b", "b"), "bc": ("b", "c", "x")
    }.items():
        for end_labels in set(permutations((first, last))):
            for middle_labels in set(permutations(("c", single))):
                row = ["x"] * 7
                row[qq_slot] = "h"
                for slot, label in zip((*ends, *middle), (*end_labels, *middle_labels)):
                    row[slot] = label
                constant = closure(row, field.zero(), field.zero())
                b_column = closure(row, field.one(), field.zero()) - constant
                h_column = headings[qq_slot]
                system = matrix(field, [b_column, h_column]).transpose()
                if system.det() == 0:
                    if system.augment(matrix(field, 2, 1, list(constant))).rank() == 1:
                        survivors.add((kind, qq_slot, "".join(row)))
                    continue
                b, h = system.solve_right(-constant)
                if all(map(positive, (b, h, 1 + (1 - b) / phi))):
                    survivors.add((kind, qq_slot, "".join(row)))

assert survivors == {
    ("xb", 2, "xxhbbcx"),
    ("bc", 2, "xbhccxx"),
    ("xx", 3, "xcxhxcx"),
}, sorted(survivors)
for survivor in sorted(survivors):
    print(*survivor)

# When both registrations occur, every slot is used in a whole PQ seam.
mixed_survivors = set()
for inside in product("xbc", repeat=5):
    row = ("x", *inside, "x")
    constant = closure(row, field.zero(), field.zero())
    column = closure(row, field.one(), field.zero()) - constant
    if not column:
        if not constant:
            mixed_survivors.add("".join(row))
        continue
    index = 0 if column[0] else 1
    b = -constant[index] / column[index]
    if b != 1 and positive(b) and positive(1 + (1 - b) / phi) and not constant + b * column:
        mixed_survivors.add("".join(row))
assert mixed_survivors == {"xxbbxbx", "xxccxcx", "xxxbbcx"}, sorted(mixed_survivors)
print("Mixed registrations:", sorted(mixed_survivors))
