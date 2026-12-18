"""Replacement for row 217. Never impose a particular AAA equation."""
import json
import sys
import obtuse_three_order as O

TARGET=O.TARGET.with_name('obtuse-three-217.json')
Original=O.Order


class Revised(Original):
    def __init__(self,w):
        super().__init__(w)
        assert w==O.F.word_pair('00000','0012221')
        assert len(self.covers)==16
        assert self.covers[-1]==self.eq[1,1,4]
        self.covers.pop()
        assert self.covers[-1]==O.F.either(m for e,m in self.eq.items() if e[-1]<5)


if __name__=='__main__':
    O.verify_order()
    affected=[]
    batch=O.read()
    assert len(batch)==11
    for i,rec in batch.items():
        a,b=rec['words']
        assert a=='00000'
        h=sum(b[j-1]==b[j]=='0' for j in range(len(b)))
        if b.count('0')+h<=3: affected.append(i)
    assert affected==[217] and batch[217]['words']==['00000','0012221']
    O.Order=Revised
    r=O.job((217,['00000','0012221']))
    assert r['status']=='finished' and not r['pending'] and not r['quotients']
    if '--write' in sys.argv: TARGET.write_text(json.dumps(r,indent=2)+'\n')
    assert r==json.loads(TARGET.read_text())
    print(r['index'],r['status'],r['counts'],r['largest'],len(r['pending']))
