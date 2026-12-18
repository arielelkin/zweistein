"""Finite check of the short-root and exceptional vertex cases."""
from itertools import combinations, product
import json
from pathlib import Path
import sys

from sage.all import CyclotomicField

TARGET = Path(__file__).resolve().parents[1] / 'certificates' / 'rational-equilateral-heptagons.json'


def small_roots():
    """Enumerate all distinct-term sums in the 30th roots with 1 present.

    In a vanishing sum of weight 5 or 7, a nontrivial decomposition must
    include a minimal subsum of length 2 or 3 (no minimum length 4).
    These are antipodal pairs or equilateral triangles.
    """
    z = CyclotomicField(30).gen()
    powers = [z**j for j in range(30)]
    out = {}
    for size in (5,7):
        total = count = 0
        minimal = []
        for tail in combinations(range(1,30),size-1):
            total += 1
            if sum((powers[j] for j in tail),powers[0]) != 0:
                continue
            count += 1
            slots = {0,*tail}
            if any((j+15)%30 in slots or ((j+10)%30 in slots and (j+20)%30 in slots)
                   for j in slots):
                continue
            if size == 5:
                assert tail == (6,12,18,24)
            else:
                assert not any((j+3)%30 in slots for j in slots)
            minimal.append([0,*tail])
        out[str(size)] = dict(total=total,vanishing=count,minimal=minimal)
    return out


def exceptional():
    q = [156,108,156,96,144,144,96]
    # The two entries are the angles seen at the start and end of
    # a counterclockwise host side, hence reversed on the neighbor.
    slots = {str(j):(q[(j+1)%7],q[j]) for j in range(7)}
    slots["P"] = (108,108)

    def complete(host,seq=""):
        if len(seq)==len(host):
            if slots[seq[-1]][1]+slots[seq[0]][0]+host[0]==360:
                yield seq
            return
        for edge,(start,_) in slots.items():
            if seq and slots[seq[-1]][1]+start+host[len(seq)]!=360:
                continue
            yield from complete(host,seq+edge)

    pwords = list(complete([108]*5))
    qwords = list(complete(q))
    assert sorted(qwords)==sorted(("P3P1PP6","P30PPP6","5P2PPP1","5P2PP0P"))
    for w in qwords:
        i = w.index("P")
        left = str((int(w[i+1])+1)%7)
        right = str((int(w[i-1])-1)%7)
        forced = left+str(i)+right
        assert forced in ("405","314")
        assert not any(forced in p+p for p in pwords)
    return dict(p=pwords,q=qwords)


if __name__ == '__main__':
    data = dict(short=small_roots(),exceptional=exceptional())
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data,indent=2)+'\n')
    assert data == json.loads(TARGET.read_text())
    for size,row in data['short'].items():
        print(size,row['total'],row['vanishing'],len(row['minimal']))
    print(data['exceptional'])
