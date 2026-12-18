"""Expand selected survivors with side-interior seeds at later open gaps."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import argparse
import json
import runpy

HERE=Path(__file__).resolve().parent
P=runpy.run_path(str(HERE / 'oblique-frontier-large.py'))
ROOT=P['ROOT']
M=P['M']
read=lambda name:json.loads((ROOT / ('oblique-frontier-'+name+'.json')).read_text())


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    saved=read('large')['deepest']
    historical=read('early-period')['deepest']
    historical['inside_squared']='49'
    cases=[*saved,historical]
    result=[]
    for row in cases:
        A,B=map(P['V']['poly'],row['unit'])
        a,q,whole=row['seed']
        first=(tuple(a),P['V']['poly'](q),whole)
        joints=list(dict.fromkeys([first,*M['native_joints'](A,B)]))
        best={}
        counts=Counter()
        for seed in joints:
            patch,c,period=P['growth'](A,B,seed,240,600,P['DEPTHS'],4,True,True)
            counts.update(c)
            counts['joints']+=1
            if not patch:
                continue
            d=P['inside'](patch)
            if period or (d,len(patch))>(Fraction(best.get('inside_squared','-1')),best.get('depth',0)):
                best=dict(seed=seed,depth=len(patch),inside_squared=str(d),pieces=P['data'](patch))
            if period:
                best['witness']=period
                break
        result.append(dict(pair=row['pair'],unit=[A,B],earlier_depth=row['depth'],
                           earlier_inside_squared=row['inside_squared'],counts=counts,**best))
        print(row['pair'],best.get('depth'),best.get('inside_squared'),bool(best.get('witness')),dict(counts),flush=True)
    blob=json.dumps(result,sort_keys=True,separators=(',',':'))+'\n'
    if args.output:
        args.output.write_text(blob)
    else:
        assert blob==(ROOT / 'oblique-frontier-branching.json').read_text()


if __name__=='__main__':
    main()
