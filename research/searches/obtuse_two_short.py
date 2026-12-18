"""Short two-length words. Exact incidence sweep with no quotient search."""
from itertools import product
from pathlib import Path
import json
import sys

from obtuse_three import Tri
from unrestricted_obtuse import count, orbit, normalize

TARGET=Path(__file__).resolve().parents[1]/'certificates'/'obtuse-two-short.json'


class Short(Tri):
    def settle(self,space,path,keep):
        raise AssertionError(('surviving angular support', self.words, path))


def cases():
    palettes=set()
    for labels in product(range(2),repeat=12):
        a,b=labels[:5],labels[5:]
        if len(set(labels))!=2 or set(a).isdisjoint(b):
            continue
        key=min(normalize(x+y) for x in orbit(a) for y in orbit(b))
        palettes.add((key[:5],key[5:]))
    assert len(palettes)==70
    for words in sorted(palettes):
        n=count(words,0)*count(words,1)
        if n<=105000000:
            yield n,words


def run():
    data=[]
    for n,w in sorted(cases()):
        t=Short(w)
        t.run()
        assert not t.known and not t.pending
        data.append(dict(words=[''.join(map(str,x)) for x in w],pairs=n,
                         counts=dict(sorted(t.counts.items()))))
        print(data[-1],flush=True)
    assert len(data)==7
    return data


if __name__=='__main__':
    data=run()
    if '--write' in sys.argv:
        TARGET.write_text(json.dumps(data,indent=2)+'\n')
    assert data==json.loads(TARGET.read_text())
