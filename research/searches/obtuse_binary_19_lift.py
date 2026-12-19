"""One conditional quotient for the eight-star support in the projected pass."""
from base64 import b64encode
from obtuse_binary_flow import verify, records

# Four base faces P,P,Q,Q. Third coordinate is sheet change.
pairs = [(0,0,1),(1,21,0),(4,22,1),(5,19,0),(6,12,0),(18,13,0),(7,10,1),
         (11,11,1),(2,14,0),(20,15,0),(8,8,1),(16,9,0),(3,17,0),(23,23,1)]

def index(i, sheet):
    return i + 10*sheet if i < 10 else i + 10 + 14*sheet

mate = [None]*48
for i,j,b in pairs:
    for d in (0,1):
        a,c = index(i,d),index(j,d^b)
        mate[a],mate[c] = c,a
code = '++++++++.' + b64encode(bytes(mate)).decode()
triples = verify(records[19]['words'],code)
assert triples == [(0,1,10),(0,8,11),(1,7,8),(2,6,7),(2,9,10),(3,4,5),(3,6,9),(4,5,11)]
assert all(any(t not in triples for t in verify(records[19]['words'],old))
           for old in records[19]['quotients'])
print(code, triples)
