import json
from pathlib import Path
import sys
from unit_census import generate

def target(k,d):
    return Path(__file__).resolve().parents[1]/'certificates'/f'unit-census-{k}-{d}.json'

def check(k,d):
    stats,rows=generate(k,d)
    print(k,d,len(rows),stats,flush=True)
    data=json.dumps([stats,rows],separators=(',',':'))+'\n'
    path=target(k,d)
    if '--write' in sys.argv: path.write_text(data)
    assert data==path.read_text()

if __name__=='__main__':
    for k in range(5,1+int(sys.argv[1])):
        for d in (3,4):
            if (k,d)!=(12,3): check(k,d)
