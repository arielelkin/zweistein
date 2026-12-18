from unit_census_endpoint import test
from unit_census_places import systems
from collections import Counter
import sys,json
from multiprocessing import Pool
from pathlib import Path
import zlib

def job(args):
    k,d,i,n,e=args
    s=Counter()
    w=[''.join(format(i,'x') for i in t) for t in test(n,e,d,s)]
    return k,d,i,s,''.join(w)

def target(k,d):
    return Path(__file__).resolve().parents[1]/'certificates'/f'unit-contact-{k}-{d}.json.z'

def run(pool,k,d):
    s=Counter()
    out=['']*sum(1 for _ in systems(k,d))
    jobs=[(k,d,i,n,e) for i,(n,e) in enumerate(systems(k,d))]
    for a,b,i,t,w in pool.imap_unordered(job,jobs):
        assert (a,b)==(k,d)
        s.update(t)
        out[i]=w
    print(k,d,s,flush=True)
    data=json.dumps([s,out],sort_keys=True)
    path=target(k,d)
    if '--write' in sys.argv: path.write_bytes(zlib.compress(data.encode(),9))
    assert data==zlib.decompress(path.read_bytes()).decode()

if __name__=='__main__':
    with Pool(4) as pool:
        for k in range(5,13):
            for d in (3,4):
                run(pool,k,d)
