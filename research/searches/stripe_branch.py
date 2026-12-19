"""Marked-row branching test. See ../lemmas/closed-side-stripe-lift.md."""
from itertools import product
import z3 as Z

solver = Z.Solver()
states = range(4)
A, C, p, a = [[Z.Real(f"{letter}{i}") for i in states] for letter in "ACpa"]
d = Z.Real("d")
u = [0, 0, d, d]
S = [u[i] + a[i] + a[i ^ 1] for i in states]
for i in states:
    solver.add(a[i] > 0, p[i] > a[i], p[i] < 1)
    for j in range(i + 1):
        solver.add(Z.Implies(
            Z.And(A[i] == A[j], C[i] == C[j]),
            Z.And(a[i] == a[j], p[i] == p[j])))
        solver.add(Z.Implies(
            Z.And(A[i] == C[j], C[i] == A[j]),
            Z.And(a[i] == a[j], p[i] + p[j] == 1 + a[i])))

for i in [2,3]:
    solver.add(Z.Or(d != 0, A[0] != A[i], C[0] != C[i], A[1] != A[i^1], C[1] != C[i^1]))
for i in states:
    solver.add(a[i]+a[i^1]<1)
    for j in range(i):
        solver.add(Z.Implies(Z.And(p[i]==p[j],a[i]==a[j]),Z.And(A[i]==A[j],C[i]==C[j])))
        solver.add(Z.Implies(A[i]==A[j], (C[i]==C[j])==(p[i]==p[j])), Z.Implies(C[i]==C[j], (A[i]==A[j])==(p[i]-a[i]==p[j]-a[j])))
    solver.add(Z.Or(A[i] != C[i ^ 1], p[i ^ 1] != p[i] + a[i ^ 1]))
edges = {}
for x, y, k in product(states, states, range(2)):
    if x == y:
        continue
    choices = []
    for z, t in product(states, repeat=2):
        choices.append(Z.And(
            A[z] == (C[y] if k else A[y]),
            A[z ^ 1] == (A[x ^ 1] if k else C[x ^ 1]),
            C[t] == (C[x] if k else A[x]),
            C[t ^ 1] == (A[y ^ 1] if k else C[y ^ 1]),
            (S[t] if k else u[z]) - u[x] == a[x ^ 1 ^ k] + p[x ^ k] - p[y ^ k],
            (u[z] if k else S[t]) - u[y] == a[y ^ 1 ^ k] - p[x ^ k] + p[y ^ k]))
    i, j = (x, y + 4) if not k else (y + 4, x)
    edge = edges[i, j] = Z.Bool(f"edge_{i}_{j}")
    solver.add(Z.Implies(edge, Z.Or(*choices)))
    for h in (x, y):
        if h % 2:
            solver.add(Z.Implies(edge, Z.Or(A[h] != A[h ^ 1], C[h] != C[h ^ 1])))

branches = []
for i in range(8):
    outgoing = [e for (j, h), e in edges.items() if j == i]
    incoming = [e for (j, h), e in edges.items() if h == i]
    solver.add(Z.Or(*outgoing) == Z.Or(*incoming))
    branches.append(Z.AtLeast(*outgoing, 2))
solver.add(Z.Or(*branches))
result = solver.check()
print(Z.get_version_string(), result)
assert result == Z.unsat
