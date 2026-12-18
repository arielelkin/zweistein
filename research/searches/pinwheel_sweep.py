"""Reproduce the fixed collection of pinwheel clipping and fusion tests."""
import json
from pathlib import Path
from collections import Counter
import platform
from sage.version import version as sage_version
from .pinwheel_closure import run,hull
from .pinwheel_cover import screen,cover

def diagnostic(data,pair):
    atoms=data['atoms']
    rows=data['shapes']
    need={i for i,n in enumerate(data['layers']) if n>=11}
    occ=[(a,set(s)) for a in pair for s in rows[a]['occurrences'] if need.intersection(s)]
    assert all(any(i in s for a,s in occ) for i in need)
    for i in sorted(need):
        subset=need-{i}
        if cover([s for a,s in occ],subset)[1] is None:
            need=subset
    def poly(s):
        return hull([tuple(p) for i in s for p in atoms[i]])
    return dict(classes=pair,required=[atoms[i] for i in sorted(need)],
                choices=[dict(shape=a,polygon=poly(s),covers=sorted(need&s)) for a,s in occ if need&s],
                indices=sorted(need))

def record(data,spin=False):
    answer=screen(data)
    if 'pairs' in answer:
        answer['totals']=Counter(r[2] for r in answer['pairs'])
        assert not answer['totals']['survives']
        answer['max_nodes']=max((r[3] for r in answer.pop('pairs') if r[2]=='clash'),default=0)
    out={k:data[k] for k in ('depth','cut','limit','unit','counts')}
    out.update(atoms=len(data['atoms']),result=answer,
               shapes=[dict(polygon=r['polygon'],omitted=bool(r['omission']),count=len(r['occurrences']))
                       for r in data['shapes']])
    if data['depth']==4:
        if data['cut']=='long' and not spin:
            out['diagnostic']=diagnostic(data,[13,24])
        if data['cut']=='fan111' and spin:
            out['diagnostic']=diagnostic(data,[13,67])
    return out

DOMAINS=[(4,name,12) for name in ['long','median','altitude','allmed','fan111','fan211','fan121','fan112','fan122','fan212','fan221']]+[(5,'long',20),(6,'native',25)]
if __name__=='__main__':
    import sys
    spin="--spin" in sys.argv
    out=dict(python=platform.python_version(),sage=sage_version,results=[record(run(*arg,spin=spin),spin=spin) for arg in DOMAINS])
    if spin:
        out["spin"]=True
    Path(sys.argv[1]).write_text(json.dumps(out)+'\n')
