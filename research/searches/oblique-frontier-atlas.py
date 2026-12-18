"""Verify oblique plane witnesses and export the distinct atlas records."""
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import argparse
import json
import runpy

HERE=Path(__file__).resolve().parent
P=runpy.run_path(str(HERE / 'oblique-frontier-large.py'))
ROOT=P['ROOT']
V=P['V']
ATLAS=HERE.parents[1] / 'atlas' / 'catalog'


def poly(vertices):
    return tuple(map(tuple,vertices))


def float_palette(A,B):
    """Use seven decimal places for atlas records with floating drawings."""
    def chord_rows(Q):
        n=len(Q)
        return [tuple(sum((a-b)**2 for a,b in zip(Q[(i+t*j)%n],Q[(i+t*k)%n]))
                      for j in range(n) for k in range(j))
                for i,t in product(range(n),(-1,1))]
    rows=[chord_rows(A),chord_rows(B)]
    scale=max(max(row) for polys in rows for row in polys)
    normalized=[min(tuple(round(d/scale,7) for d in row) for row in polys) for polys in rows]
    return tuple(sorted(normalized,key=lambda row:(len(row),row)))


def keys():
    catalogue={}
    for path in sorted(ATLAS.glob('*.json')):
        for row in json.loads(path.read_text()):
            if row['id'].startswith('oblique-lattice-'):
                continue
            kinds=row.get('kinds',[])
            if len(set(kinds))!=2 or len(kinds)!=len(row.get('faces',[])):
                continue
            first,second=sorted(set(kinds))
            A,B=poly(row['faces'][kinds.index(first)]),poly(row['faces'][kinds.index(second)])
            catalogue.setdefault(float_palette(A,B),[]).append(row['id'])
    return catalogue


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    known=keys()
    matched={}
    records=[]
    for name in ('large','branching'):
        path=ROOT / f'oblique-frontier-{name}.json'
        data=json.loads(path.read_text())
        rows=data['periods'] if name=='large' else [r for r in data if 'witness' in r]
        for row in rows:
            unit=tuple(map(poly,row['unit']))
            witness=row['witness']
            n,area=V['check_period'](witness,unit)
            sig=P['palette'](*unit)
            dig=sha256(json.dumps(sig,separators=(',',':')).encode()).hexdigest()[:12]
            ref=f'oblique-lattice-{dig}'
            key=float_palette(*unit)
            if key in known:
                matched[f'{name} {row["pair"]}']=known[key]
                continue
            known[key]=[ref]
            kinds,faces=map(list,zip(*witness['tiles']))
            i,j=row['pair']
            records.append(dict(id=ref,name=f'Oblique lattice · {name} {i}/{j}',group='Oblique frontier tilings',
                                doc=path.relative_to(HERE.parents[1]).as_posix(),basis=witness['vectors'],
                                faces=faces,kinds=kinds,
                                details=f'An exact {n}-tile repeat of two shapes with lattice area {area}. The recovered repeat appeared during frontier growth with rotations and partial side contacts.'))
    print(dict(atlas_palettes=len(known)-len(records),matches=matched,
               records=len(records),sizes=dict(Counter(len(row['faces']) for row in records))),flush=True)
    blob=json.dumps(records,ensure_ascii=False,indent=2)+'\n'
    if args.output:
        args.output.write_text(blob)
    else:
        assert blob==(ROOT / 'oblique-frontier-atlas.json').read_text()


if __name__=='__main__':
    main()
