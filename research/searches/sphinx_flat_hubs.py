"""Supplementary algebraic check for the seven-wedge bound in sphinx-flat-hubs.md."""
import z3


def main():
    x, t, z = z3.Reals("x t z")
    p, k = x*t, 1+t
    B = (1+t+t*x)/z
    L = (1+x+t*x)/z
    r = x*(L-B)
    q = [1, k, x, k*x, p, p/(1+p), B, L, x*B, x*L, r, B*r/(B+r)]
    S = z3.SolverFor("QF_NRA")
    S.add(x > 0, t > 0, z > 1, z*z == 1+x+x*x, 1+t+t*x < z)
    wedges = [(q[i], q[i-1 if i % 6 else i+5]) for i in range(12)]

    def equal(u, v):
        (a, b), (c, d) = u, v
        return z3.Or(z3.And(a == c, b == d), z3.And(a == d, b == c))

    count = 0
    for i, w in enumerate(wedges):
        count += z3.If(z3.Or([equal(w, v) for v in wedges[:i]]), 0, 1)
    S.add(count <= 6)
    ans = S.check()
    print(ans)
    assert ans == z3.unsat


if __name__ == "__main__":
    main()
