"""Recompute the complete connector classification using only integer arithmetic."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path


def rank(rows):
    a = [list(row) for row in rows]
    k = 0
    for j in range(8):
        pivot = next((i for i in range(k, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        for i in range(k+1, len(a)):
            if a[i][j]:
                a[i] = [a[k][j]*x - a[i][j]*y for x,y in zip(a[i], a[k])]
        k += 1
    return k


# Four times cos(15° t) in basis 1, sqrt(2), sqrt(3), sqrt(6).
QUADRANT = [(4,0,0,0), (0,1,0,1), (0,0,2,0), (0,2,0,0),
            (2,0,0,0), (0,-1,0,1), (0,0,0,0)]


def cosine(t):
    t = min(t%24, (-t)%24)
    if t <= 6:
        return QUADRANT[t]
    return tuple(-x for x in QUADRANT[12-t])


def product_row(v, k):
    # Coefficient of basis element k in alpha*v as a row acting on alpha.
    return [v[i^k] * (1,2,3,6)[i & (i^k)] for i in range(4)]


def classify(directions, j):
    rows = []
    for i, t in enumerate(directions):
        for k in (1,2,3):
            if k != 2 or i != j:
                rows.append(product_row(cosine(t),k)+product_row(cosine(6-t),k))
    if rank(rows) < 8:
        return "forced lower rank"
    rem = list(directions)
    rem.pop(j)
    # A gap >= 12 is equivalent to containment in a closed semicircle.
    if any(all((v-u)%24 <= 12 for v in rem) for u in rem):
        return "deletion fails"
    if any((v-u)%24 == 12 for u,v in combinations(rem,2)):
        return "parallel after deletion"
    return "excluded by deletion"


def main():
    saved = Path(__file__).resolve().parents[1]/"certificates"/"cairo-shared-connectors.json"
    data = json.loads(saved.read_text())
    rows = []
    for triple in combinations(range(7,16), 3):
        directions = (0,6,*triple,16)
        for j in range(6):
            rows.append([*triple, j, classify(directions,j)])
    assert len(rows) == 504
    assert rows == data["catalog"]
    counts = Counter(row[-1] for row in rows for _ in range(4))
    assert counts == data["counts"]
    print(dict(counts))


if __name__ == "__main__":
    main()
