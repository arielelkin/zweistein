"""Unrestricted ray-aligned challenge to the deepest and widest saved patches."""
from pathlib import Path
import argparse
import json
import runpy

HERE=Path(__file__).resolve().parent
E=runpy.run_path(str(HERE / 'oblique-frontier-exact-extension.py'))
P=runpy.run_path(str(HERE / 'oblique-frontier-large.py'))
ROOT=P['ROOT']


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    saved=json.loads((ROOT / 'oblique-frontier-large.json').read_text())
    tests=[]
    for row in saved['deepest'][:5]:
        unit=tuple(map(E['poly'],row['unit']))
        initial=tuple(E['poly'](p) for _,_,p in row['pieces'])
        r=E['solve'](unit,initial,100)
        tests.append(dict(pair=row['pair'],depth=row['depth'],extension=r))
        print(row['pair'],r['status'],r['counts'],flush=True)
    controls=[]
    for row in saved['periods']:
        if len(row['witness']['tiles'])<8:
            continue
        A,B=map(E['poly'],row['unit'])
        a,q,whole=row['seed']
        seed=(tuple(a),E['poly'](q),whole)
        patch,counts,_=P['growth'](A,B,seed,180,1200,(),3)
        d=P['inside'](patch)
        controls.append(dict(pair=row['pair'],depth=len(patch),inside_squared=str(d),counts=counts,
                             unit=[A,B],seed=seed,pieces=P['data'](patch)))
        print(row['pair'],len(patch),d,flush=True)
    result=dict(unrestricted_extension=tests,positive_controls=controls)
    blob=json.dumps(result,sort_keys=True,separators=(',',':'))+'\n'
    if args.output:
        args.output.write_text(blob)
    else:
        assert blob==(ROOT / 'oblique-frontier-shortlist.json').read_text()


if __name__=='__main__':
    main()
