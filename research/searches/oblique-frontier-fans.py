"""Necessary unrestricted angular fan conditions with unequal-edge endpoint tests."""
from functools import cache
from pathlib import Path
import argparse
import json
import runpy

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent / "certificates"
M=runpy.run_path(str(HERE / "oblique-joint-frontier.py"))


def screen(A,B):
    # A corner state includes its counterclockwise first/last arms, each
    # with a squared length and the native angle at its other endpoint.
    raw=[]
    for species,P in enumerate((A,B)):
        angles,lengths=M['data'](P)
        n=len(P)
        for i,a in enumerate(angles):
            first=(M['norm'](M['sub'](P[(i+1)%n],P[i])),species,(i+1)%n)
            last=(M['norm'](M['sub'](P[i-1],P[i])),species,(i-1)%n)
            raw.append((species,i,a,first,last))
    states=tuple(dict.fromkeys((s,i,a,first,last) for s,i,a,f,l in raw for first,last in ((f,l),(l,f))))
    angles=tuple(set(a for _,_,a,_,_ in states))

    @cache
    def possible(left,n):
        if left==(0,0):
            return True
        if n==0:
            return False
        return any(possible(M['sub'](left,a),n-1) for a in angles)

    # Any corner in the catalogue is at least t, so <=13 corners sum to
    # a full turn and <=6 to a half turn. The loop only shrinks a superset.
    state_id={(s,i,first[2]):j for j,(s,i,_,first,_) in enumerate(states)}
    start_other=tuple(state_id[s,last[2],i] for s,i,_,_,last in states)
    end_other=tuple(next(j for j,(q,k,_,_,l) in enumerate(states)
                         if (q,k,l[2])==(s,first[2],i)) for s,i,_,first,_ in states)
    half_start=set(range(len(states)))
    half_end=half_start.copy()
    stages=[]
    while True:
        def adjacent(left,right):
            r=states[left][4]
            l=states[right][3]
            if r[0]==l[0]:
                return True
            if r[0]<l[0]:
                return start_other[left] in half_start
            return end_other[right] in half_end

        neighbors=tuple(tuple(j for j in range(len(states)) if adjacent(i,j)) for i in range(len(states)))
        previous=tuple(tuple(i for i,ns in enumerate(neighbors) if j in ns) for j in range(len(states)))

        @cache
        def continuation(last,left,n,end):
            if left==(0,0):
                return end==-1 or end in neighbors[last]
            if not possible(left,n):
                return False
            return any(continuation(i,M['sub'](left,states[i][2]),n-1,end) for i in neighbors[last])

        @cache
        def backward(first,left,n):
            if left==(0,0):
                return True
            if not possible(left,n):
                return False
            return any(backward(i,M['sub'](left,states[i][2]),n-1) for i in previous[first])

        @cache
        def half_support(last,left,n,site,seen):
            if left==(0,0):
                return seen
            if not possible(left,n):
                return False
            return any(half_support(j,M['sub'](left,states[j][2]),n-1,site,seen or states[j][:2]==site)
                       for j in neighbors[last])

        new_start={j for j,(_,_,a,_,_) in enumerate(states)
                   if continuation(j,M['sub']((2,0),a),5,-1)}
        new_end={j for j,(_,_,a,_,_) in enumerate(states)
                 if backward(j,M['sub']((2,0),a),5)}
        half={site for site in {(s,i) for s,i,*_ in raw} if any(
            half_support(j,M['sub']((2,0),a),5,site,(s,i)==site)
            for j,(s,i,a,_,_) in enumerate(states))}
        full={(s,i) for j,(s,i,a,_,_) in enumerate(states)
              if continuation(j,M['sub']((4,0),a),12,j)}
        absent={(s,i) for s,i,*_ in raw}-full-half
        stages.append(dict(half=sorted(half),full=sorted(full),absent=sorted(absent),
                           half_start=sorted(states[j][:2]+(states[j][3][2],) for j in new_start),
                           half_end=sorted(states[j][:2]+(states[j][4][2],) for j in new_end)))
        if absent or (new_start==half_start and new_end==half_end):
            return stages
        half_start,half_end=new_start,new_end


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    saved=json.loads((ROOT / 'oblique-frontier-early-period.json').read_text())['deepest']
    A,B=(tuple(map(tuple,p)) for p in saved['unit'])
    result=dict(pair=saved['pair'],stages=screen(A,B))
    blob=json.dumps(result,sort_keys=True,indent=2)+'\n'
    print(saved['pair'],[(len(r['half']),len(r['full']),r['absent']) for r in result['stages']],flush=True)
    if args.output:
        args.output.write_text(blob)
    else:
        assert blob==(ROOT / 'oblique-frontier-fans.json').read_text()


if __name__=='__main__':
    main()
