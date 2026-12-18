"""A nine-length pair passing corner balance and cyclic side endpoints."""
from itertools import product
from pathlib import Path
import runpy
from sage.all import AA, QQ, CyclotomicField, QQbar, matrix, vector


K = CyclotomicField(24)
z = K.gen()
emb = K.hom([QQbar.zeta(24)])


def step(k):
    assert k % 15 == 0
    u = z**(k//15)
    return vector(K, [(u+1/u)/2, (u-1/u)/(2*z**6)])


def directions(angles):
    return [step(sum(180-a for a in angles[1:i+1])) for i in range(len(angles))]


words = [[105]*4+[120], [150]*2+[120]*5]
slots = [[0,1,2,3,4], [1,3,5,6,7,8,4]]
closure = matrix(K,4,9)
for k,(angles,row) in enumerate(zip(words,slots)):
    for i,d in zip(row,directions(angles)):
        closure[2*k:2*k+2,i] = matrix([d]).transpose()
unknown = [0,1,3,6]
free = sorted(set(range(9))-set(unknown))
coeff = -closure.matrix_from_columns(unknown).inverse()*closure.matrix_from_columns(free)
lengths = vector(K,9)
for j,k in enumerate(free):
    lengths[k] = QQ(10+j)/10
for k,t in zip(unknown,coeff*vector(K,[lengths[i] for i in free])):
    lengths[k] = t
assert all(AA(emb(t))>0 for t in lengths)
assert not any(closure*lengths)
assert closure.rank()==4 and len(set(lengths))==9
print("Distinct positive lengths:",len(set(lengths)))
print("Closed deformation space dimension:",9-closure.rank())
for w,row in zip(words,slots):
    v = [vector(K,[0,0])]
    for k,d in zip(row,directions(w)):
        v.append(v[-1]+lengths[k]*d)
    assert v.pop()==v[0]
    for a,b in zip(v,v[1:]+v[:1]):
        assert all(AA(emb(matrix([b-a,t-a]).det()))>0 for t in v if t!=a and t!=b)
cyclic = runpy.run_path(str(Path(__file__).with_name('cyclic-side-cover-2026-12-01.py')))
corners = set(words[0]+words[1])
triples = {s for s in product(corners,repeat=3) if sum(s)==360}
assert {tuple(sorted(s)) for s in triples} == {(105,105,150),(120,120,120)}
together = {(a,b) for a,b,c in triples}
sides = [[(AA(emb(lengths[k])),word[i],word[(i+1)%len(word)]) for i,k in enumerate(row)]
         for row,word in zip(slots,words)]
result = cyclic['examine_sides'](sides,together,set(),set(),triples)
print("Exact cyclic endpoint test:",result)
assert [r["closing_endpoint_pairs"] for r in result] == [1,1]
