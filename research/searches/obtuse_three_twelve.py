"""Search pending spaces using two, six or eight tiles per species."""
import obtuse_three_simplex as S
import obtuse_three_chain as C
import obtuse_three as T
import obtuse_four as F
import obtuse_three_residual as R
from unrestricted_obtuse import equation,find_torus,verify_torus
from collections import Counter


def groups(r):
    q=C.Chain(F.word_pair(*r['words']))
    u=Counter()
    for s,x in R.residuals(r).items():
        for pairs in q.axes:
            m=[t for a,b in pairs if (t:=T.residual(s,{a:1,b:-1}))]
            if len(m)==1:s=F.extend(s,m[0])
        u[s]+=x
    return q,u



def run():
    from obtuse_three_extended import read
    records=S.read()|read()
    output={}
    for i in [197,266,267,272]:
        q,u=groups(records[i])
        codes=set()
        for s,x in u.items():
            if i==197:
                for k in (1,2):
                    s=F.extend(s,T.residual(s,{k:3},1))
            eq=frozenset(e for e in q.eq if not F.substitute(s,e))
            keep=F.Sweep.crowns(q,sum(q.eq[e] for e in eq))
            plans={197:[(2,2,2)],267:[(6,6,6),(6,3,6)]}.get(i,[(8,8,4)])
            for n,a,b in plans:
                hands=[1]*a+[-1]*(n-a)+[1]*b+[-1]*(n-b)
                z=find_torus(q.words,equation(eq),hands,keep)
                if z:
                    verify_torus(q.words,equation(eq),hands,z)
                    codes.add(F.encode(hands,z))
                    break
            else:
                print(i,x,'unmatched',len(s))
        output[str(i)]=sorted(codes)
        print(i,len(u),len(codes),'distinct certificates')
    return output


if __name__=='__main__':
    import sys,json
    target=S.TARGET.with_name('obtuse-three-additional.json')
    data=run()
    if '--write' in sys.argv: target.write_text(json.dumps(data,indent=2)+'\n')
    assert data==json.loads(target.read_text())
