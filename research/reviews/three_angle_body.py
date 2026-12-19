"""Independent rank check using directed lists and 3x3 matrix inversion."""
from itertools import product, combinations
from sympy import Matrix

def generate():
    for length in range(1,6):
        for q in product(range(5), repeat=(length+1)//2):
            # Keep all orientations including impossible u/v positions.
            for start in [1,2]:
                for terminal in ([False,True] if length==2 else [False]):
                    a = length//2 - terminal
                    if set(q).isdisjoint({1,2,3}) and (q!=(4,) or length!=1):
                        continue
                    p = (-a, int(start==1)-int(terminal and start==2),
                         int(start==2)-int(terminal and start==1))
                    yield p, tuple(q.count(j) for j in range(5))

R=set(generate())
assert len(R)==130
base=((0,1,0),(1,0,0,0,0))
answers=[]
for row,col in combinations(sorted(R),2):
    ix={i for i in range(5) if row[1][i]+col[1][i]}
    if not ({1,2,3} <= ix or (2 in ix and (base[1][::-1] in (row[1],col[1])))):
        continue
    P,Q=map(Matrix,zip(base,row,col))
    if not P.det():
        continue
    A,L,l=(P.inv()*Q).tolist()
    for H in (L,l):
        # Encode f=A-bH-Tr in basis 1,b,b^2. Then enforce f_-+f_+=b f.
        # Multiplication by b sends (x,y,z) to (-z,x+2z,y+z).
        # f=(A-2r,-H,r). Thus r_i determined by neighboring f quadratics.
        # Solve from the linear term in b: -H_- -H_+=A.
        if any(-H[i-1]-H[i+1]!=A[i] for i in (1,2,3)):
            continue
        # r_-+r_+=-H+r and A_-+A_+-2(r_-+r_+)=-r
        x,y,z=[A[i-1]+A[i+1]+2*H[i] for i in (1,2,3)]
        if x+z==y-H[2]:
            answers.append((A,L,l,H,(x,y,z)))
print(answers)
assert answers == []
