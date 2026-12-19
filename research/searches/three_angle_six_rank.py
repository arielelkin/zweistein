"""Case 6, projected transverse basis test. See three-angle-case-six-body.md."""
from itertools import combinations_with_replacement, combinations


def rows():
    # 0..4 = u,x,y,z,v. L=u. Each row says -a*A + f*l = w.Q.
    for a in range(3):
        for start_l in (0, 1):
            for terminal_leg in range(2 if a == 0 else 1):
                for size in range(max(a, 1), a+2):
                    for q in combinations_with_replacement(range(5), size):
                        if not set(q).intersection((1, 2, 3)):
                            if q != (4,) or a or terminal_leg:
                                continue
                        f = 1 if start_l else -terminal_leg
                        c = terminal_leg if start_l else -1
                        w = tuple(q.count(i) + c*(i == 0) for i in range(5))
                        yield a, f, w, q


def survivors():
    for (a, f, w, p), (b, g, t, q) in combinations(rows(), 2):
        if not ({1, 2, 3} <= set(p+q) or
                (2 in p+q and (p == (4,) or q == (4,)))):
            continue
        d = a*g-b*f
        if not d:
            continue
        # Coefficient vectors multiplied by d.
        A = tuple(f*y-g*x for x, y in zip(w, t))
        l = tuple(a*y-b*x for x, y in zip(w, t))
        for H in ((d, 0, 0, 0, 0), l):
            if any(A[i]+H[i-1]+H[i+1] for i in (1, 2, 3)):
                continue
            r = tuple(A[i-1]+A[i+1]+2*H[i] for i in (1, 2, 3))
            if r[0]+r[2]+H[2] == r[1]:
                yield (a, f, p), (b, g, q), d, A, l, H, r


result = list(survivors())
print(len(list(rows())), result)
assert result == []
