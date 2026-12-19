"""Independent indexed-star check. See closed-side-stripe-lift.md."""
from itertools import product
import z3 as z

H = range(4)
S = z.Solver()
A, C, alpha, beta, gamma = [[z.Real(name + str(i)) for i in H]
                            for name in ('A','C','a','b','g')]
u, v = z.Reals('u v')
turn = []
length = []
for i in H:
    j = i ^ 1
    w = u if i < 2 else v
    S.add(alpha[i]+beta[i]+gamma[i]==1, alpha[i]>0, beta[i]>0, gamma[i]>0)
    # Triangle opposite A,1,C has angles alpha,beta,gamma.
    length.append([A[i],1,C[j],C[i],1,A[j]])
    turn.append([w,1-gamma[i],gamma[i]-w-beta[j],w+beta[i]+beta[j],
                 gamma[j]-w-beta[i],1-gamma[j]])
    for k in H:
        S.add(z.Implies(z.And(A[i]==A[k],C[i]==C[k]),
                        z.And(alpha[i]==alpha[k],beta[i]==beta[k])))
        S.add(z.Implies(z.And(A[i]==C[k],C[i]==A[k]),
                        z.And(alpha[i]==gamma[k],beta[i]==beta[k])))
        S.add(z.Implies(z.And(alpha[i]==alpha[k],beta[i]==beta[k]),
                        z.And(A[i]==A[k],C[i]==C[k])))
        S.add(z.Implies(z.And(A[i]==A[k],gamma[i]==gamma[k]),C[i]==C[k]))
        S.add(z.Implies(z.And(C[i]==C[k],alpha[i]==alpha[k]),A[i]==A[k]))
for j in [2,3]:
    S.add(z.Not(z.And(u==v,*(length[0][k]==length[j][k] for k in range(6)))))

def seam(l,r,h,b,I):
    # Top and bottom cells have same phase index as left here.
    t = 1 if I else 4
    def at(arr,i,d):
        return arr[i][(d+t)%6]
    return z.And(at(length,l,1)==at(length,h,4),at(length,r,5)==at(length,h,5),
                 at(length,l,5)==at(length,b,2),at(length,r,1)==at(length,b,1),
                 at(turn,l,1)+at(turn,r,0)+at(turn,h,5)==1,
                 at(turn,l,0)+at(turn,r,1)+at(turn,b,2)==1)

for i in H:
    j = i ^ 1
    S.push()
    S.add(A[i]==C[j],gamma[i]-gamma[j]==beta[j],
          z.Not(z.And(seam(i,j,j,j,True),seam(j,i,i,i,False))))
    assert S.check()==z.unsat
    S.pop()
    S.add(z.Or(A[i]!=C[j],gamma[i]-gamma[j]!=beta[j]))

E = {}
for i,j in product(range(8),repeat=2):
    if i//4==j//4 or i%4==j%4:
        continue
    l,r = i%4,j%4
    E[i,j] = z.Bool(f'e{i}_{j}')
    S.add(z.Implies(E[i,j],z.Or(*(seam(l,r,h,b,i<4) for h,b in product(H,repeat=2)))))
    for k in (l,r):
        if k%2:
            S.add(z.Implies(E[i,j],z.Or(A[k]!=A[k-1],C[k]!=C[k-1])))
for (i,j),e in E.items():
    S.add(z.Implies(e,z.Or(*(f for (a,b),f in E.items() if b==i))))
    S.add(z.Implies(e,z.Or(*(f for (a,b),f in E.items() if a==j))))
S.add(z.Or(*(z.And(e,f) for (a,b),e in E.items() for (c,d),f in E.items()
             if a==c and b<d)))
result = S.check()
print(z.get_version_string(),result)
assert result==z.unsat
