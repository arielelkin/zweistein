from cairo_ring import *
import z3
def quotient(obj):
    faces,A,N,P,M,labels=obj
    rings=necklaces(obj)
    print('rings',len(rings))
    S=z3.Solver()
    use=[z3.Bool('r%d'%i) for i in range(len(rings))]
    S.add(z3.Or(use))
    darts=[(i,x,y) for i,(f,r) in enumerate(rings) for x,y in zip(f,r)]
    B={}
    for i,x,y in darts:
        for j,t,z in darts:
            if x==z and y==t:
                B[i,x,j]=z3.Bool(str(sorted(((i,x),(j,y)))))
    for i,x,y in darts:
        S.add(z3.Sum([z3.If(B[i,x,j],1,0) for j in range(len(rings)) if (i,x,j) in B])==z3.If(use[i],1,0))
    def star(i,x,start,path,total):
        if total>=360:
            if total!=360 or start!=(i,x):S.add(z3.Not(z3.And(path)))
            return
        y=rings[i][1][rings[i][0].index(x)]
        for j in range(len(rings)):
            if (i,x,j) in B:star(j,N[y],start,path+[B[i,x,j]],total+A[x])
    for i,x,y in darts:star(i,x,(i,x),[],0)
    if S.check()==z3.sat:
        m=S.model()
        print('sat',[i for i in range(len(rings)) if m.eval(use[i])])
        return [(i,x,j,rings[i][1][rings[i][0].index(x)]) for (i,x,j),v in B.items() if m.eval(v)]
    print('no')
if __name__=='__main__':
    for file in sorted(Path('research/certificates').glob('partial-contact-cairo-first-corona-orbit*.json')):
        obj=run(json.loads(file.read_text()))
        print(quotient(obj))
