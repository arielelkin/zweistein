"""Author cross-check by direct four-edge state enumeration, no row generator."""
from itertools import product
from pathlib import Path
import json


def candidate_rows(name):
    # For each possible h and m let L = w^m Z_h. Generate all row entries
    # directly from the equalities among Z_i w^k, using a directed relation.
    relation = {(x,x): 0 for x in range(4)}
    def relate(i,j,shift=0):
        relation[i,j] = shift
        relation[j,i] = -shift
    if name in ("one isosceles","two isosceles") or name.startswith("shared isosceles"):
        relate(0,1)
    if name == "two isosceles":
        relate(2,3)
    if name == "same isosceles":
        relation = dict.fromkeys(product(range(4),repeat=2),0)
    if name == "same scalene":
        relate(0,2)
        relate(1,3)
    if name.startswith("shared"):
        k = int(name.split()[-1])
        relate(0,2,k)
        if "isosceles" in name:
            relate(1,2,k)
    return {tuple(frozenset(i for i in range(4) if relation.get((h,i))==n-m)
                  for n in range(1,5))
            for h in range(4) for m in range(1,5)}


def direct(name):
    stats = dict(matrices=0,angles=0,rhombs=0)
    passes = 0
    for M in product(candidate_rows(name),repeat=4):
        stats["matrices"] += 1
        if not all(any(row) for row in zip(*M)):
            continue
        stats["angles"] += 1
        states = []
        for m in range(4):
            allowed = []
            for a,c in product(range(4),repeat=2):
                for b in M[c][m]:
                    if b^1 not in M[a^1][3-m]:
                        continue
                    for d in M[a][m]:
                        if d^1 in M[c^1][3-m]:
                            allowed.append((a,b,c,d))
            if not allowed:
                break
            states.append(allowed)
        if len(states)<4:
            continue
        stats["rhombs"] += 1
        if all(any(s[0]==t[1] for s in states[m] for t in states[n])
               for m,n in product(range(4),repeat=2) if m+n!=3):
            passes += 1
    return stats,passes


if __name__ == "__main__":
    data = json.loads(Path("research/certificates/penrose-spoke-transfer.json").read_text())
    assert len(data["enumeration"]) == 17
    for name,stats,count in data["enumeration"]:
        assert direct(name) == (stats,count)
        assert count == (8 if name == "same isosceles" else 0)
    print("All 17 triangle patterns reproduce the counts by direct rhomb enumeration.")
