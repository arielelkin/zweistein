"""Verify all exceptional ray potentials by integer minimum-cost walks."""
import json
from itertools import permutations
from pathlib import Path
import runpy

L = 39
HERE = Path(__file__).resolve().parent
CERT = HERE.parent / "certificates/partner-bound-rays.jsonl"


def verify(p, order, record):
    scale, weights, rows = record
    assert type(scale) is int and scale > 0
    assert len(weights) == 6 and all(type(x) is int for x in weights)
    cap, *u = weights
    assert 0 <= 2 * cap <= (L - 3) * scale
    assert min(u) >= 3 * cap + 2 * scale
    assert sum(u) == 3 * L * scale
    # Code 5*i+j represents a ray at P corner i directed towards j.
    # Q uses code 30. The default potential is zero.
    phi = {}
    for a, b, x in rows:
        assert all(type(y) is int for y in (a, b, x))
        assert (a, b) not in phi and a <= b and abs(x) <= cap
        phi[a, b] = phi[b, a] = x
    codes = [5 * i + j for i in range(5) for j in range(5)
             if (i - j) % 5 in (1, 4)] + [30]
    reverse = {c: 5 * (c % 5) + c // 5 for c in codes}
    reverse[30] = 30
    for (a, b), x in phi.items():
        assert phi[reverse[a], reverse[b]] == -x
    # All words in cyclic order, both possible hands per P sector.
    # A walk is indexed by total native angle in units of pi/p[5]
    # and by the left and right exposed ray codes.
    n = p[5]
    moves = [(p[order[i]], u[i], 5*i+(i-h)%5, 5*i+(i+h)%5)
             for h in (-1, 1) for i in range(5)]
    best = [{} for _ in range(2*n + 1)]
    for angle, cost, left, right in moves:
        best[angle][left, right] = cost
    for total, states in enumerate(best):
        for (left, right), cost in states.items():
            if total == 2*n:
                assert cost + phi.get((left, right), 0) >= 2*L*scale
            if total == n:
                assert cost - 2*cap >= L*scale
            if n < total < 2*n:
                assert cost + phi.get((left, 30), 0) + phi.get((right, 30), 0) >= (L+1)*scale
            for angle, price, a, b in moves:
                if angle + total <= 2*n:
                    d = best[angle+total]
                    value = cost + price + phi.get((right, a), 0)
                    d[left, b] = min(value, d.get((left, b), value))


def main():
    assert __debug__
    namespace = runpy.run_path(str(HERE / "partner-bound-stars.py"))
    failures = namespace["exceptions"](L)
    print("Exceptional sorted lists", len(failures))
    needed = {(p, (0,) + tail) for p in failures
              for tail in permutations(range(1, 5)) if tail[0] < tail[-1]}
    count = len(needed)
    for line in CERT.read_text().splitlines():
        p, order, record = json.loads(line)
        needed.remove((tuple(p), tuple(order)))
        verify(p, order, record)
    assert not needed
    print("Verified cyclic cases", count)
    print("Maximum side count", 2*L)


if __name__ == "__main__":
    main()
